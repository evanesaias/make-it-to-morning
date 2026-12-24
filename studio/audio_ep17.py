from sound_more import *
import ep17 as E
# Two worlds that take turns. Morning: birds, a double bass that walks around the car, and somebody who snaps the fingers. It goes on where it stopped, question after question, and it stops for the jokes. Night: no music at all, only what happened.
ROOM['deputy'] = (.35, .06, 5000, .04); GAIN['deputy'] = 1.06
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, made, d1, a1, d2, a2, d3, a3, d4, a4, d5, a5, d6, a6, d7, a7, d8, d9, a9, d10, a10, d11, a11, d12, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; shot = lambda k: st[k]; vox = put_voices(E, V); tt = np.arange(n) / SR
HIT, BANG, FALL, LAND, LAST, DIE, FFWD = E.HIT, E.BANG, E.FALL, E.LAND, E.LAST, E.DIE, E.FFWD
# ---- beds ----
night = by_shot(E, {k: 1.0 for k in E.NIGHT} | dict(s_18=.2, s_board=.0, s_pizza=.12, s_sight=1.5, s_left=1.1)); day = by_shot(E, {f.__name__: 1.0 for _, f in E.SHOTS if f.__name__ not in E.NIGHT} | dict(s_d11=2.6, s_d7=1.5, s_d8=1.3))
for ch in (0, 1): w = white(TOT)[:n]; B.b[:, ch] += (.7 + .3 * np.sin(tt * .8 + 2 * ch)) * (night * filt(w, [110, 480], 'band') * .20 + day * (filt(w, [180, 900], 'band') * .040 + filt(w, [2500, 6500], 'band') * .010))
i = 0
for a, f in E.SHOTS:
    if f.__name__ in E.NIGHT or f is E.s_which: continue
    b = E.STARTS[E.STARTS.index(a) + 1]; q = a + .12
    while q < b - .5: X.add(reverb(chirps(i + 3, 3300 + 140 * (i * 5 % 7), 3 + i % 4), .9, .2, 6500, .12, 44), q, .040, (-.7, .6, -.3, .4, .8)[i % 5]); i += 1; q += .75 + .4 * (i % 3)
# ---- the tape: back for an answer, on for the next question ----
for (a, f), b, (_, g_) in zip(E.SHOTS[1:], E.STARTS[1:], E.SHOTS):
    was, now = g_.__name__ in E.NIGHT, f.__name__ in E.NIGHT
    if was != now and a > 3: k = int((a - .02) * SR); x = V.b[max(0, k - int(.75 * SR)):k].mean(1); X.add(tapejump(x if np.abs(x).max() > .02 else white(.7) * .1, .20, -1 if now else 1), a - .07, .13, .2 if now else -.2)
POS = 0
def bass(t0, until, beat=.30, g=.215, cool=True, n_=None):
    """The walk goes on where it stopped."""
    global POS
    k = n_ or max(1, int((until - t0) / beat + .3)); x, POS = walking(POS, k, beat, cool); L_ = int((until - t0 + .30) * SR); x = x[:L_] * np.clip((L_ - np.arange(min(L_, len(x)))) / (.18 * SR), 0, 1)[:, None]; M.add(x, t0, g)
SPY = (311.1, 392.0, 493.9, 587.3)
def spy(t0, g=.060): [M.add(reverb(vibes(f, 1.6), 1.2, .4, 6000, .25), t0 + .012 * i, g, -.3 + .2 * i) for i, f in enumerate(SPY)]
def pad_(t0, t1, notes, g=.17, cut=760, a=.3, r=.3, det=.006): M.add(pad(notes, t1 - t0, a, r, cut, det), t0, g)
def crashin(t, g=1.0, **k): x = carcrash(**k); X.add(x, t, g); return x
def runs(t0, t1, gap, g=.20, pan=0.0, f=2600): [X.add(filt(crunch(.10), f) + .5 * np.pad(thump(70), (0, 0))[:int(.10 * SR)], t0 + gap * i, g * (1 if i % 2 else .8), pan) for i in range(int((t1 - t0) / gap))]
# ---- 12:41 ----
a, b = shot('s_hit'); X.add(trainhorn(HIT + .05), 0, .50); X.add(rails(b + .1, (1, 1, .9, .8, .6, .5)), 0, .30); X.add(squeal(1.7) * np.linspace(1, .3, int(1.7 * SR)), 0, .20); X.add(brakes(1.4) * np.linspace(1, .2, int(1.4 * SR)), 0, .05); X.add(clack(1.6, 2.2, 1.2), 0, .10); crashin(HIT, .88); X.add(hubcap(.95), HIT + .72, .16, .5); [X.add(knock(300 + 90 * i, .1), HIT + .42 + .17 * i, .16, (-.5, .4, -.1, .6)[i]) for i in range(4)]
a, b = shot('s_her'); X.add(scrape_snow(.16, 4), a + .38, .10, .3); X.add(ping(2600, .5), a + .46, .035, .3); X.add(click(1900), a + .74, .16, .2); q = hook.at(10) - .02; bass(a + .04, q - .05, .30, .23); X.add(boom(1.1, 50), q, .34); spy(q, .070)
# ---- a new day ----
a, b = shot('s_made'); F_ = Mix(b - a + .1); F_.add(reverb(shimmer((523.3, 659.3, 784.0, 1046.5, 1318.5, 1568.0), .05, 1.0), 1.4, .5, 9000, .4), .03, .055); F_.add(pad((130.8, 196.0, 261.6, 329.6, 392.0, 523.3), b - a + .1, .02, .05, 2300, .004), 0, .30); [F_.add(reverb(mbox(f, 1.0), 1.0, .3, 6500, .3), .06 + .15 * i, .07, -.3 + .15 * i) for i, f in enumerate((523.3, 659.3, 784.0, 1046.5, 1318.5, 1046.5, 1568.0))]; M.add(np.stack([tape_stop(F_.b[:, c_], .34) for c_ in (0, 1)], 1), a, 1.0); X.add(boom(1.7, 52), a + .02, .40); X.add(whoosh(.22), a - .18, .16); [X.add(reverb(chirps(i + 9, 3500 + 200 * i, 6), .9, .2, 6500, .12, 44), a + .12 + .33 * i, .05, (-.6, .6, 0)[i]) for i in range(2)]
a, b = shot('s_explain'); q = a + .80; X.add(slide_whistle(900, 300, .42), a + .36, .035, .2); X.add(clank(520, .6), q, .16, .2); X.add(hubcap(.95), q + .20, .10, .3); X.add(gulps(1), made.t1 + .02, .40, -.4); M.add(upright(98.0), made.at(7), .22); M.add(upright(65.4), made.at(7) + .42, .24)
# ---- the walk begins ----
a, b = shot('s_sir'); c_, e_ = a, shot('s_tree')[1]; bass(a + .02, e_ - .05); X.add(creak(1.1, 150, 175, 3), shot('s_tree')[0] + .15, .09); q = shot('s_tree')[0] + .55 + .9; X.add(thump(100), q, .20, .3); X.add(rub(.14, 300, 2600), q, .16, .3)
a, b = shot('s_undo'); x = np.flip(carcrash(1.7)); x = x[-int(.72 * SR):] * np.linspace(.25, 1, int(.72 * SR)); X.add(x, a + .02, .62); h = trainhorn(.6, far=.35); h = np.flip(h, 0)[-int(.62 * SR):]; X.add(h * np.linspace(1, .0, len(h))[:, None] ** 1.5, a + .74, .26); r_ = np.flip(rails(.7)); X.add(r_ * np.linspace(1, 0, len(r_)), a + .70, .16); X.add(whoosh(.5), a + .62, .14)
a, b = shot('s_d2'); X.add(scribble(.5, 4), a + .03, .17, .2); bass(a + .06, b - .04)
# ---- one mile ----
a, b = shot('s_brake'); e_ = shot('s_mile')[1]; d_ = e_ - a - .22; t_ = np.linspace(0, 1, int(d_ * SR)); soft_ = np.interp(t_ * d_ + a - .02, (a, a2.at(0) - .02, a2.at(0) + .05, a2.at(2) - .14, a2.at(2) - .06, a2.at(2) + .02), (1, .9, .30, .30, 1, .85)); br = brakes(d_, 2050, 8) * (1 - .6 * t_); X.add(br * soft_, a - .02, .060); X.add(squeal(d_) * (1 - .5 * t_) * soft_, a - .02, .22); X.add(clack(d_, 2.2, .15), a, .20); X.add(rails(d_ + .1, (1, .8, .55, .3, .12)), a, .26); X.add(airbrake(.9), e_ - .30, .15, -.1); X.add(clunk(150, .5), e_ - .24, .16); X.add(clunk(120, .3), a - .10, .20)
a = shot('s_mile')[0]; [X.add(whoosh(.22), a + q, .12, .3) for q in (.16, .44, .90)]
a, b = shot('s_18'); e_ = a2.at(13) + .15 - a - .02; PENT = (261.6, 293.7, 329.6, 392.0, 440.0); [X.add(pluck(PENT[i % 5] * 2 ** (i // 5) / (2 if i > 14 else 1) * (2 if i > 14 else 1), .22, 3400), a + .02 + e_ * (i + 1) / 18, .15, -.4 + .4 * (i % 3)) for i in range(18)]; q = a + .06 + e_; X.add(reverb(peawhistle(.30), .7, .2, 6000, .2), q + .12, .10, .3); X.add(filt(crowd(.9, 4), 2600) * adsr(.9, .15, .4), q + .10, .10)
a, b = shot('s_d3'); bass(a + .06, b - .04)
a, b = shot('s_ran'); runs(a + .05, b - .02, .1496, .34); [X.add(animal_breath(.13, bool(i % 2), i + 1), a + .06 + .1496 * i, .16) for i in range(int((b - a - .1) / .1496))]; X.add(rails(b - a), a, .20); X.add(trainhorn(.7, far=.25), a + .28, .16, -.3); X.add(clack(b - a, 1.8, 1.8), a, .14)
# ---- which way? ----
a, b = shot('s_which'); X.add(flutter(.22, 14), a - .02, .12); [X.add(scribble(.24, 3 + i), d4.at(1) + .02 + .28 * i, .20, .3) for i in (0, 1)]; g_ = (a4.t0 - d4.t1) / 3; q0 = d4.t1
for i in range(3): X.add(tick(1900), q0 + g_ * i, .30); X.add(tick(1500), q0 + g_ * (i + .5), .12); M.add(upright((98.0, 92.5, 87.3)[i]), q0 + g_ * i, .32)
q = a4.t0; X.add(ding(1046.5), q + .06, .12); X.add(ding(1568.0), q + .16, .07); X.add(buzz(), q, .06, .3); [X.add(knock(620 + 40 * (i % 2), .05), q + .36 + .155 * i, .13, .3) for i in range(9)]; X.add(scribble(.30, 9), q + .76, .16, .3); POS = 8; bass(q + .55, b - .05, .30, .18)
# ---- from the side ----
a, b = shot('s_fly'); go = a4.at(15) + .02; x = rails(BANG - a + .5, (.7, 1.0, 1.0, .5)); X.add(x, a, .30, -.3); X.add(trainhorn(BANG - a - .02), a - .05, .30, -.3); x = carcrash(1.4, 7); q = int(.30 * SR); y = np.concatenate([x[:q], np.interp(np.arange(0, len(x) - q - 1, .30), np.arange(len(x) - q), x[q:])]); L_ = int((go - BANG + .1) * SR); y = y[:L_] * np.clip((L_ - np.arange(min(L_, len(y)))) / (.1 * SR), 0, 1); w_ = np.clip((np.arange(len(y)) / SR - .22) / .15, 0, 1); y = y * (1 - w_) + filt(filt(y, 1500), 1500) * 1.5 * w_; X.add(y, BANG, .85, .15)      # the second half three times slower
k = go - BANG - .1; X.add(filt(white(k), [45, 210], 'band') * adsr(k, .25, .25) * (.7 + .3 * np.sin(2 * np.pi * 3.1 * T(k))), BANG + .2, .55); X.add(whoosh(.5), go - .08, .30, .3); [X.add(clank(330 + 140 * (i * 3 % 5), .4), go + .10 + .13 * i, .09, .1 + .15 * i) for i in range(6)]; [X.add(thump(95), go + .30 + .21 * i, .22, .4) for i in range(4)]; X.add(hubcap(.7), go + .55, .07, .6); X.add(rails(.9, (.5, .3)), go, .14)
a, b = shot('s_other'); q = a4.at(24) - .04; runs(a + .04, q - .02, .157, .28); X.add(rails(b - a, (.8, .7)), a, .18, -.6); [X.add(whoosh(.24), a + .10 + .27 * i, .11, (-.4, .5, -.2, .4, 0)[i % 5]) for i in range(int((b - a - .2) / .27))]; [(X.add(thump(92), q - .748 + .374 * i, .34, -.3 + .1 * i), X.add(boing(190 + 40 * i, .22), q - .748 + .374 * i, .10, -.3 + .1 * i)) for i in range(2)]
X.add(knock(340, .12), q, .34); X.add(boing(300, .5), q, .16); X.add(thump(78), q, .40); X.add(rub(.18, 260, 2200), q + .03, .30, .1); X.add(gasp(.3), q + .02, .20); q = a4.at(27) - .10; X.add(buzz(), q, .12, .3); X.add(boom(.7, 56), q, .22)
# ---- the phone ----
a, b = shot('s_d5'); bass(a + .06, b - .04)
a, b = shot('s_sign'); [X.add(filt(dtmf((697, 770, 852, 941)[i % 4], (1209, 1336, 1477)[i % 3], .065), 3400), a + .05 + .085 * i, .10, .4) for i in range(8)]; [X.add((tone(440, .42) + tone(480, .42)) * adsr(.42, .01, .03) * filt(np.ones(int(.42 * SR)), 8000), a + .92 + .75 * i, .030, .5) for i in range(2)]; X.add(click(1500), a5.at(9) - .1, .12, .4); X.add(filt(mumble(b - a5.at(9) - .1, 230, 5), [500, 3000], 'band') * 2.2, a5.at(9), .06, .5)
a, b = shot('s_board'); q = a5.at(17) - .15; B.add(mains(b - a, 60, .6) * adsr(b - a, .03, .05), a, .030); [X.add(beeper(.05, 1500 + 200 * (i % 2)), a + .08 + .21 * i, .035, -.4 + .2 * (i % 4)) for i in range(int((q - a - .1) / .21))]; X.add(clunk(230, .5), q, .32); X.add(thump(80), q, .30); [(X.add(beeper(.16, (1174.7, 987.8, 784.0, 587.3)[i]), q + .10 + .25 * i, .075, (.5, -.2, -.4, .2)[i]), X.add(knock(200, .10), q + .10 + .25 * i, .22, (.5, -.2, -.4, .2)[i])) for i in range(4)]; X.add(airbrake(.7), q + .95, .06, .3)
a, b = shot('s_d6'); X.add(flutter(.26, 11), a + .03, .18); bass(a + .06, b - .04)
# ---- 12:32 ----
a, b = shot('s_out'); X.add(clunk(260, .3), a, .26, -.2); X.add(creak(.3, 260, 320, 4), a + .02, .10, -.2); X.add(rub(.3, 300, 2400), a + .08, .14); runs(a + .14, b - .22, .14, .30, .2)
a, b = shot('s_sight'); [X.add(plip(900 + 150 * i), a + .45 + .2 * i, .10) for i in range(3)]; X.add(reverb(owl(392), 1.4, .5, 3000, .6), a + 1.02, .075, -.6)
a, b = shot('s_left'); [M.add(reverb(mbox(f / 2, 1.3), 1.4, .5, 5200, .5), a + .05 + .27 * i, .080, .2 * (-1) ** i) for i, f in enumerate((784.0, 659.3, 587.3, 523.3, 587.3, 392.0))]; M.add(flute(261.6, b - a), a, .030)
a, b = shot('s_pizza'); X.add(click(1400), a + .02, .22); X.add(clunk(720, .12), a + .04, .14); pad_(a + .02, b + .12, (130.8, 196.0, 261.6, 329.6, 392.0, 523.3, 659.3), .34, 2600, .10, .3, .005); M.add(reverb(shimmer((1046.5, 1318.5, 1568.0, 2093.0), .07, 1.2), 1.8, .6, 9000, .5), a + .12, .035)
# ---- a moment for the pizza ----
a, b = shot('s_a7'); X.add(slide_whistle(1000, 420, .32), a + .29, .035, .3); X.add(rub(.16, 300, 2600), a + .61, .26, .2); X.add(thump(105), a + .61, .24, .2); M.add(flute(311.1, .5), a + .10, .05); M.add(flute(261.6, .7), a + .58, .05)
a, b = shot('s_d8'); [M.add(reverb(reed(f, b - a - .15), 1.2, .4, 2600, .4), a + .04, .030) for f in (130.8, 155.6, 196.0, 261.6)]; pad_(a, b, (65.4, 130.8, 196.0), .12, 420, .2, .2)
a, b = shot('s_d9'); X.add(scribble(.7, 6), a + .05, .15, .3); X.add(scribble(.55, 7), a + .85, .15, .3); bass(a + .06, b - .04)
a, b = shot('s_a9'); [M.add(reverb(vibes(f, 1.0), 1.0, .3, 7000, .2), a9.at(i) + .02, .07) for i in (0, 1) for f in ((523.3, 659.3), (587.3, 784.0))[i]]; X.add(zipper(a9.at(4) + .22 - a9.at(3)), a9.at(3), .13, .1); M.add(upright(65.4), a9.t1 + .12, .22)
a, b = shot('s_d10'); q = d10.at(3) - .02; pad_(a, b, (65.4, 69.3, 98.0, 130.8), .20, 460, .5, .08, .012); [M.add(upright(f, .3), a + .05 + .21 * i, .16 + .02 * i) for i, f in enumerate((65.4, 69.3, 73.4, 77.8))]; X.add(boom(1.0, 48), q, .30); spy(q + .02, .035)
# ---- what a sunrise ----
a, b = shot('s_look'); F_ = Mix(LAND - a + .05); F_.add(pad((130.8, 196.0, 261.6, 329.6, 392.0, 523.3), LAND - a + .05, .10, .04, 2300, .004), 0, .30); F_.add(reverb(shimmer(tuple(261.6 * 2 ** (k / 12) for k in (0, 4, 7, 11, 12, 16, 19, 23, 24, 28, 31, 36)), .045, 1.1), 1.6, .5, 9000, .4), .04, .040); M.add(F_.b[:int((LAND - a) * SR)], a, 1.0); [X.add(reverb(chirps(i + 12, 3500 + 150 * i, 6), .9, .2, 6500, .12, 44), a + .15 + .32 * i, .07, (-.6, .6, 0, .3)[i % 4]) for i in range(4)]
X.add(creak(.75, 130, 210, 6), FALL - .55, .22, .1); X.add(crackle_ice(.3, 3, .5), FALL - .06, .24, .1); X.add(whoosh(.40), FALL + .02, .16, .1); crashin(LAND, .74, d=1.4, seed=7); [X.add(knock(230, .1), LAND + .22 + .13 * i, .18 - .03 * i, -.2 - .15 * i) for i in range(4)]
X.add(hubcap(1.45), LAND + .30, .15, .2)      # and it goes on and on, right through her next word
a, b = shot('s_d11'); X.add(knock(700, .06), LAND + 1.78, .06, .2)
a, b = shot('s_fine'); X.add(breath_out(.55), a + .08, .16); M.add(upright(98.0), a + .10, .22); M.add(upright(87.3), a11.at(1) - .18, .20); M.add(upright(77.8), a11.at(1) + .22, .19); M.add(upright(73.4), a11.t1 + .10, .19)
a, b = shot('s_d12'); X.add(scribble(.45, 11), a + .02, .13, .3); X.add(scribble(.40, 12), a + .50, .11, .3); X.add(knock(900, .05), d12.t1 + .04, .16, .3); [M.add(upright(f), a + .06 + .30 * i, .22) for i, f in enumerate((65.4, 77.8, 87.3, 92.5))]; M.add(upright(123.5, .8), d12.t1 + .08, .26); [X.add(snap(), d12.t1 + .08 + .30 * i, .10) for i in range(1)]
# ---- 12:31 ----
a, b = shot('s_end'); X.add(motor(DIE - a, 21, 21, .35) * adsr(DIE - a, .1, .05) * np.where((tt[:int((DIE - a) * SR)] > DIE - a - .22) & (tt[:int((DIE - a) * SR)] < DIE - a - .12), .2, 1), a, .20); pad_(a, LAST + .1, (65.4, 98.0, 138.6), .16, 460, .4, .1, .010); q = LAST + .40; X.add(whoosh(.34), LAST + .08, .24); M.add(upright(98.0), q - .20, .24); M.add(upright(65.4, .9), q, .33); X.add(boom(1.0, 50), q, .30); spy(q, .085); [X.add(snap(), q + .30 * (i + 1), .11) for i in range(2)]; X.add(whoosh(.26), LAST + 1.08, .16)
X.add(power_down(.42, 90), DIE - .04, .26); X.add(clunk(150, .4), DIE, .14); [X.add(motor(.11, 15, 12, .8) * adsr(.11, .01, .03), DIE + .13 + .13 * i, .28) for i in range(2)]
k = TOT - FFWD; u = np.linspace(0, 1, int(k * SR)); X.add(tapejump(V.b[int((LAST - 1.7) * SR):int(LAST * SR)].mean(1), .45, 1, 3.6), FFWD, .16); X.add(clunk(260, .2), FFWD + .10, .16); runs(FFWD + .12, FFWD + .52, .075, .26, .3); X.add(rails(k) * u ** 1.4, FFWD, .34); X.add(clack(k, 1.0, 3.4)[:len(u)] * u, FFWD, .16); X.add(squeal(k)[:len(u)] * u ** 2, FFWD, .16); h = trainhorn(k - .30)[:int((k - .30) * SR)]; X.add(h * np.linspace(.12, 1, len(h))[:, None] ** 1.3, FFWD + .30, .50)      # ten minutes, and there it is again
M.b *= 1.25; X.b *= 1.05
clear_words(E, V, M, X, B, more={'hook': 10, 'made': 13, 'a1': 9, 'a2': 9.5, 'a4': 9, 'd12': 12, 'end': 12, 'a10': 9, 'd8': 12, 'd1': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'ep17', V, M, X, B)
