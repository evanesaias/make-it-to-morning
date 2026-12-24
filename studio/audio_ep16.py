from sound_more import *
import ep16 as E
# Four times we hear the yard through a paper tube: everything outside is dull then, and something small has a heart that beats too fast.
ROOM['kyle'] = (.6, .10, 5000, .06); GAIN['kyle'] = 1.05; ROOM['rocket'] = (.4, .06, 5000, .05); GAIN['rocket'] = 1.08
EFFECT['rocket'] = lambda x: cardboard(x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160), .55)      # the narrator, from closer than we thought
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B, I = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, call, rules, back, title, label, wait, spark, buck, soak, torch, two, three, sleep_, sun, ask, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; vox = put_voices(E, V); tt = np.arange(n) / SR; shot = lambda k: st[k]; FIZZ, TIP, WET, ACHOO, DAWN = E.FIZZ, E.TIP, E.WET, E.ACHOO, E.DAWN
# ---- beds: a cold yard, a party that ends, birds ----
wind = by_shot(E, dict(s_dud=.35, s_dont=.3, s_stare=.3, s_kyle=.25, s_take=.25, s_pick=.3, s_shake=.25, s_face=.3, s_back=.35, s_title=.3, s_label=.3, s_far=.15, s_up=.7, s_wait=.35, s_nobody=.35, s_spark=.2, s_no=.4, s_ring=.2, s_get=.3, s_lower=.5, s_plop=.4, s_soak=1.0, s_jan=1.3, s_torch=1.0, s_glare=.8, s_blanket=.8, s_nice=.6, s_sneeze=1.0, s_excuse=.7, s_just=.8, s_sleep=.9, s_sun=.35, s_made=.25, s_ask=.25, s_end=.16))
for ch in (0, 1): w = white(TOT)[:n]; B.b[:, ch] += wind * (.70 + .30 * np.sin(tt * .7 + 2 * ch)) * (filt(w, [130, 520], 'band') * .27 + filt(w, [1400, 4200], 'band') * .028)
murmur = filt(crowd(16, 4), 1400) * np.clip(1 - T(16) / 16, 0, 1) ** .7; B.add(murmur, 0, .045)
for k, (q, x, y, r, i, j) in enumerate(E.SHOW16):      # the neighbours' fireworks, each a little later than its light
    X.add(firework(k + 1, far=.25 + .5 * (k % 3) / 2), q + .30, .30 * float(E.night_sky(q)) * r / 220, (x - 540) / 620)
def pad_(t0, t1, notes, g=.17, cut=760, a=.3, r=.3, det=.006): M.add(pad(notes, t1 - t0, a, r, cut, det), t0, g)
def song(t0, beat=.2, g=.13, until=None, stop=0.0, wet=.2, **q):
    x = moontune(beat, **q)
    if until: L_ = int((until - t0) * SR); x = tape_stop(x[:L_], stop) if stop else x[:L_] * np.clip((L_ - np.arange(min(L_, len(x)))) / (.03 * SR), 0, 1)
    M.add(reverb(x, 1.1, .3, 5600, wet), t0, g)
def kyle(t0, g=.26, beat=.16, k=3): [(M.add(tuba(f, beat * 1.5), t0 + beat * i, g), M.add(pluck(f * 2, .3, 900), t0 + beat * i, g * .6)) for i, f in enumerate((73.4, 77.8, 55.0)[:k])]      # two steps and a hole: that is Kyle
def pizz(t0, notes, step_=.12, g=.15, cut=1900): [M.add(pluck(f, .4, cut), t0 + i * step_, g, .25 * (-1) ** i) for i, f in enumerate(notes) if f]
def lid_(t, g=.12, f=1150, M_=None): (M_ or X).add(reverb(plip(f), .5, .12, 5200, .3, 7), t - .01, g)
def hearts(a, b, gap=.46, g=.34): [I.add(heartbeat(1.25, i, .20), a + .04 + gap * i, g) for i in range(int((b - a - .1) / gap) + 1)]
DM, DMAJ = (73.4, 110.0, 146.8, 174.6), (73.4, 110.0, 146.8, 185.0, 220.0)
# ---- it does not go off ----
a, b = shot('s_dud'); X.add(fuse_(FIZZ + .02) * np.linspace(1, .8, int((FIZZ + .02) * SR)), 0, .26, .2); pad_(0, FIZZ, (73.4, 110.0, 146.8, 220.0, 293.7), .30, 1400, .05, .02); r_ = np.concatenate([filt(white(.05), [160, 2600], 'band') * decay(.05, .014) for _ in range(int(FIZZ / .05))]); M.add(r_ * np.linspace(.25, 1, len(r_)), 0, .16); [M.add(pluck(f, .3, 2600), .10 + .15 * i, .13) for i, f in enumerate((293.7, 329.6, 370.0, 440.0, 493.9, 554.4, 554.4, 554.4)) if .10 + .15 * i < FIZZ - .05]
X.add(filt(white(.30), [500, 2600], 'band') * decay(.30, .07, .01), FIZZ + .01, .26, .1); X.add(slide_whistle(420, 250, .26), FIZZ + .03, .05); M.add(tuba(73.4, .34), FIZZ + .46, .28); M.add(tuba(69.3, .50), FIZZ + .76, .26)
a, b = shot('s_dont'); q = hook.at(9) - .04; X.add(flint(), a + .02, .34, .4); M.add(tuba(36.7, .7), a + .06, .30); X.add(buzz(), q, .14, .3); X.add(boom(1.0, 50), q, .30); X.add(filt(white(.2), [900, 5000], 'band') * decay(.2, .05), q + .08, .10, .3); pad_(a, b, DM, .15, 520, .1, .1)
# ---- the first look through the two O's ----
a, b = shot('s_stare'); lid_(a + .10, .20, 900, I); lid_(a + 1.62, .10, 900, I); hearts(a + .2, b, .50, .32); q = call.at(3); X.add(partyhorn(1.15, 300), q, .20, .45); pad_(a, b, (73.4, 103.8, 146.8), .16, 420, .2, .1, .010)
a, b = shot('s_kyle'); X.add(flint(), a + .02, .32, .3); X.add(pop(520), call.at(7) + .02, .26); kyle(call.at(7) + .06, .30, .19); X.add(flare_burn(b - a) * .5, a + .1, .025, .3)
a, b = shot('s_take'); T0 = call.at(11) + .02
for i in range(4): X.add(flint(.5), T0 + .47 * i, .26, .15); X.add(pop(430 + 90 * i), T0 + .47 * i + .25, .20, -.1); X.add(whoosh(.18), T0 + .47 * i + .22, .07, -.2)
pizz(a + .06, (146.8, 0, 174.6, 0, 220.0, 0, 174.6, 0, 146.8, 0, 185.0, 0, 220.0, 0, 293.7), .122, .15)
# ---- rules ----
a, b = shot('s_pick'); X.add(whoosh(.26), a + .02, .16, -.5); q = rules.at(1) + .10; X.add(buzz(), q, .13, -.3); X.add(boom(.7, 56), q, .24); X.add(creak(.4, 230, 260, 3), a + .1, .05, .3)
a, b = shot('s_shake'); q = rules.at(6) - .02; X.add(shaker(q - a - .02, .075, (1, .8)), a + .02, .30); X.add(squeaky(.3, 900, 4), a + .10, .05); X.add(boing(260, .4), a + .08, .10); X.add(buzz(), q, .13); X.add(boom(.7, 56), q, .24)
a, b = shot('s_face'); hearts(a, rules.at(16) - .1, .42, .36); hearts(rules.at(17), b, .30, .30); pad_(a, b, (73.4, 77.8, 110.0), .17, 420, .4, .1, .012); q = rules.at(16) - .30; I.add(filt(breath_out(1.15), 2400), q, .50); I.add(growl(.9, 60, 44, .2, 3), q + .2, .045); X.add(pop(460), rules.at(16) - .10, .22, .4); I.add(slide_whistle(300, 170, .5), rules.at(17) + .15, .030)      # haaah
a, b = shot('s_back'); hearts(a, back.at(4), .52, .30)
for q, k in ((back.at(1), 6), (back.at(3) + .04, 5), (back.at(4) + .04, 4)): [X.add(step(), q + .055 * i, .34 - .05 * i) for i in range(k)]
[M.add(tuba(f, .22), q + .24, .16) for q, f in ((back.at(2), 110.0), (back.at(3), 98.0), (back.at(4), 87.3))]; [I.add(reverb(mbox(f, 1.0), 1.0, .3, 6000, .4), back.at(5) + .38 + .10 * i, .060) for i, f in enumerate((587.3, 740.0, 880.0))]; I.add(breath_out(.7), back.t1 + .02, .12)
X.add(whoosh(.3), title.t0 - .26, .14); X.add(boom(1.9, 46), title.t0 - .04, .62); pad_(title.t0 - .02, title.t0 + 1.8, DMAJ, .26, 900, .04, .5); song(title.t0 + .02, .21, .085, None, wet=.5, voice='mbox', low=False, k=6); M.add(tuba(36.7, .9), title.t0, .22)
# ---- to the moon ----
a, b = shot('s_label'); [X.add(click(1700), a + .02 + .05 * i, .16) for i in range(3)]; song(a + .08, .20, .13, b, k=6); q = label.at(5); I.add(ping(1174.7, .9), q - .02, .050)
a, b = shot('s_far'); k = b - a - .42; X.add(whoosh(.5), a - .05, .14); s_ = slide_whistle(180, 1500, k + .1); X.add(s_ * np.linspace(.4, 1, len(s_)), a + .02, .045); i, q = 0, .06
while q < k: M.add(mbox(293.7 * 2 ** ((i % 7) * 2 / 12 + q / k * 1.6), .5), a + q, .030, .5 * (-1) ** i); X.add(tick(1800 + 900 * q / k), a + q, .07); i += 1; q += .125 - .06 * q / k
pad_(a, b, (146.8, 220.0, 293.7, 440.0), .15, 1500, .8, .25); M.add(glass(2349.3, 1.6), a + k, .030); X.add(filt(pass_by(.6, 200, 1500, 4), 1800), a + .42, .10)
a, b = shot('s_up'); [M.add(mbox(f, .6), a + .06 + .10 * i, .045) for i, f in enumerate((587.3, 659.3, 740.0, 880.0, 987.8, 1108.7))]; X.add(gulps(1), label.t1 + .05, .42); [X.add(knock(520 + 60 * (i % 3), .05), a + .30 + .062 * i, .10) for i in range(int((b - a - .36) / .062))]; pad_(a + .1, b + .05, (73.4, 77.8, 103.8, 146.8), .20, 640, .3, .05, .012); X.add(filt(white(b - a), [300, 1200], 'band') * np.linspace(.2, 1, int((b - a) * SR)), a, .05)
# ---- twenty minutes ----
a, b = shot('s_wait'); [X.add(tick(2300 if i % 2 else 1900), a + .06 + .125 * i, .20, .4) for i in range(int((b - a) / .125))]; pizz(a + .06, (146.8, 0, 220.0, 0, 185.0, 0, 220.0, 0, 146.8, 0, 220.0, 0), .125, .13); [X.add(knock(180, .05), a + .20 + .13 * i, .08, -.1) for i in range(10)]
a, b = shot('s_nobody'); q = wait.at(8) - .02; pizz(a + .04, (110.0, 0, 116.5, 0, 123.5, 0, 130.8, 0, 138.6, 0, 146.8), .155, .19, 1300); [X.add(under(crunch(.12), 2200), a + .12 + .35 * i, .20, -.4 + .15 * i) for i in range(int((q - a) / .35))]; X.add(whoosh(.14), q - .06, .22, -.4); X.add(squeaky(.26, 1300, 2), q + .03, .10, -.2); X.add(rub(.25, 500, 3000), q + .02, .14, -.2); M.add(tuba(73.4, .3), q + .02, .24)
a, b = shot('s_spark'); hit = spark.at(9) + .10; X.add(flint(), a - .02, .20, .3); X.add(sparkle(hit - a), a + .04, .20, .35); M.add(reverb(shimmer((587.3, 740.0, 880.0, 1108.7, 1174.7), .09), 1.6, .5, 9000, .6), a + .10, .035); kyle(a + .55, .20, .19); q = spark.at(6) - .06; X.add(boom(.9, 60), q, .30); M.add(orch_hit(146.8, .4), q, .09)
a, b = shot('s_no'); X.add(whoosh(.34), hit - .32, .28, -.3); X.add(snow_thud(1.2), hit, .60, .1); X.add(filt(crunch(.25), 3000), hit, .40); X.add(filt(white(.5), [2500, 9000], 'band') * decay(.5, .13), hit + .01, .13, .4); M.add(tuba(73.4, .25), hit + .30, .20); M.add(tuba(55.0, .40), hit + .52, .22)
a, b = shot('s_ring'); X.add(eggring(b - a + .02), a, .40); [X.add(knock(300, .06), a + .047 * i, .08) for i in range(int((b - a) / .047))]
a, b = shot('s_get'); q = buck.at(3) - .06; X.add(clank(420, .8), q, .24, -.4); X.add(filt(plunge(.8, 5, .3), 2600), q + .10, .14, -.4); q = buck.at(8) - .06; X.add(ping(1900, .6), q, .10, .4); X.add(scrape_snow(.25, 4), q, .16, .4); song(a + .06, .14, .13, b, k=8)
a, b = shot('s_lower'); [M.add(pluck(f, .16, 1500), a + .04 + .072 * i, .10 + .004 * i) for i, f in enumerate((110.0, 116.5) * 11)]; X.add(creak(1.2, 150, 190, 6), a + .1, .10); X.add(squeak(.2, 760), a + .9, .05)
a, b = shot('s_plop'); X.add(slide_whistle(1100, 300, WET - TIP + .12), TIP - .10, .08); X.add(reverb(plunge(1.5, 2), .8, .2, 5000, .2), WET - .01, .74); X.add(clunk(210, .7), WET, .18); X.add(bubbling(.9, 14, 220, 700, 5), WET + .16, .16); [X.add(cavedrip(1100 + 160 * i, .1, 1.0, .2, i + 2), WET + .55 + .24 * i, .16, (-.3, .3, 0)[i]) for i in range(3)]
# ---- all night ----
a, b = shot('s_soak'); [X.add(click(1300 + 90 * i), a + .35 + .11 * i, .20, -.6 + .2 * i) for i in range(6)]; X.add(power_down(.5, 130), a + 1.0, .10); song(a + .10, .33, .13, b + .1, stop=.5, voice='reed', low=False, k=6, minor=True)
a, b = shot('s_jan'); X.add(crackle_ice(.5, 2, .5), a + .18, .16); X.add(crackle_ice(.4, 5, .35), a + .80, .12, .3); q = soak.at(7); pad_(a, b, (73.4, 103.8, 146.8, 155.6), .16, 480, .3, .2, .012); X.add(chatter(9, .07, 2), soak.t1 + .06, .20); [M.add(glass(f, 1.2), a + .1 + .25 * i, .012) for i, f in enumerate((2349.3, 2217.5, 2093.0))]
# ---- one, two ----
a, b = shot('s_torch'); up = torch.at(2) - .10; [X.add(tick(2600), a - .10 + .034 * i, .08) for i in range(7)]; X.add(filt(torchroar(up - a, False), 700), a, .30, np.interp(.5, (0, 1), (-.4, .4))); X.add(torchroar(b - up), up, .16, .35); kyle(up + .04, .34, .22); q = torch.at(5); X.add(clunk(320, .5), q + .08, .22, .2); pad_(a, b, (55.0, 73.4, 77.8), .20, 420, .5, .1, .012); [X.add(under(crunch(.12), 900), a + .10 + .19 * i, .30, -.5 + .15 * i) for i in range(5)]
a, b = shot('s_glare'); X.add(torchroar(b - a, False) * np.linspace(1, .3, int((b - a) * SR)), a, .05, .8); M.add(tuba(55.0, .5), a + .02, .28); M.add(tuba(51.9, .7), a + .42, .26); X.add(growl(.7, 40, 34, .3, 6), torch.t1 + .04, .20)
a, b = shot('s_blanket'); [X.add(tick(2600), a - .10 + .034 * i, .08) for i in range(7)]; q = two.at(3) - .1; X.add(rub(1.0, 300, 2600), q, .13, -.1); X.add(flutter(.4, 12), q + .1, .08); song(a + .30, .30, .070, None, wet=.5, voice='mbox', low=False); pad_(a + .3, b, DMAJ, .20, 700, .9, .2)
a, b = shot('s_nice'); pad_(a, b + .15, (73.4, 110.0, 146.8, 185.0, 277.2), .22, 760, .2, .4); song(a + .04, .32, .060, None, wet=.6, voice='mbox', low=False, pos0=5, k=5); M.add(flute(293.7, 1.6), a + .2, .035)
# ---- three ----
a, b = shot('s_sneeze'); [X.add(tick(2600), a - .10 + .034 * i, .08) for i in range(7)]; [X.add(snoring(.60, i + 1), a + .06 + 1.25 * i, .15, -.35) for i in range(2) if a + .7 + 1.25 * i < ACHOO - .7]; pad_(a, ACHOO - .1, (73.4, 77.8, 110.0), .15, 380, .4, .1, .012); s_, c_ = sneeze('ep16'); s_ = cardboard(s_, .5); X.add(reverb(s_, .5, .10, 5200, .12, 9), ACHOO - c_, 1.15, .12)
X.add(reverb(plunge(1.2, 7), .7, .2, 5000, .2), ACHOO + .20, .30, .25); X.add(clank(260, .7), ACHOO + .24, .14, .2); [X.add(thump(80), ACHOO + q, g, .2) for q, g in ((.36, .36), (.70, .22))]; X.add(under(boom(.8, 58), 160), ACHOO + .02, .20)
a, b = shot('s_excuse'); [X.add(cavedrip(1200 - 130 * i, .1, 1.0, .2, i + 5), a + .62 + .33 * i, .15, .3) for i in range(3)]; lid_(a + .37, .15, 1300); M.add(tuba(73.4, .22), three.t1 + .10, .12)
a, b = shot('s_just'); hearts(a, b, .34, .36); pad_(a, b, (73.4, 77.8, 116.5), .15, 380, .2, .1, .012); [I.add(plip(900 + 200 * i), a + .3 + .37 * i, .10) for i in range(3)]
a, b = shot('s_sleep'); [X.add(snoring(.60, i + 3), sleep_.at(7) + .34 + 1.2 * i, .15, -.35) for i in range(1)]; q = sleep_.t1; lid_(q + .06, .26, 1500); lid_(q + .20, .26, 1700); [M.add(mbox(f, .8), q + .52 + .07 * i, .040) for i, f in enumerate((554.4, 1108.7))]; lid_(q + .85, .16, 1000); pad_(a, b, (73.4, 110.0, 138.6), .14, 420, .2, .1)
# ---- morning ----
k = 1.0; M.add(reverse_swell(shimmer((587.3, 740.0, 880.0, 1174.7), .01, .8), k, .5), DAWN - k, .08); X.add(boom(1.7, 52), DAWN, .40); M.add(reverb(shimmer((587.3, 740.0, 880.0, 1174.7, 1480.0, 1760.0, 2349.3), .08, 1.2), 1.8, .6, 9000, .5), DAWN, .045); a, b = shot('s_sun'); pad_(DAWN, b + .2, (146.8, 220.0, 293.7, 370.0, 440.0), .25, 2100, .5, .3); [X.add(reverb(chirps(i + 2, 3400 + 170 * i, 4 + i % 3), .9, .2, 6500, .12, 44), DAWN + .4 + .55 * i, .060, (-.7, .6, -.2, .4)[i % 4]) for i in range(9) if DAWN + .4 + .55 * i < ask.t1]
a, b = shot('s_made'); song(a - .56, .105, .15, None, top=True, k=6); [M.add(horn(.12) if i < 2 else horn(.42), sun.at(7) - .02 + .12 * i, .030 + .008 * i) for i in range(3)]; [X.add(pop(700 + 120 * i), a + .04 + .06 * i, .16, (-.5, .5, 0)[i]) for i in range(3)]; X.add(filt(plunge(.7, 9, .2), 5000), a, .16); X.add(clap(), a + .5, .07)
a, b = shot('s_ask'); kyle(a + .02, .24, .17); pizz(a + .55, (146.8, 0, 174.6, 0, 220.0, 0, 174.6), .15, .12); q = ask.t1; lid_(q + .30, .40, 1500); M.add(tuba(36.7, .8), q + .32, .30); X.add(whoosh(.2), q + .20, .08); lid_(q + .60, .22, 1700); pad_(q + .3, b + .1, (73.4, 77.8, 146.8), .16, 500, .1, .1, .012)
a, b = shot('s_end'); q = end.t1; pad_(end.at(2) - .1, q + .1, (73.4, 110.0, 138.6), .12, 520, .3, .2); X.add(gulps(1), q + .06, .40); [M.add(mbox(f * 2, .7), q + .26 + .085 * i, .050) for i, f in enumerate((293.7, 329.6, 370.0, 440.0, 493.9, 554.4))]; X.add(slide_whistle(1100, 420, .26), q + .82, .050); lid_(q + 1.06, .22, 900)
# ---- what the paper keeps out ----
for k in ('s_stare', 's_face', 's_back', 's_just'):
    a, b = shot(k); i, j = int((a - .01) * SR), int((b + .01) * SR); w = np.clip(np.minimum(np.arange(j - i), np.arange(j - i)[::-1]) / (.02 * SR), 0, 1)[:, None]
    for Q, f, g in ((X, 650, 1.35), (B, 420, 1.2), (M, 900, 1.05)): y = np.stack([filt(filt(Q.b[max(0, i - SR):j, c_], f), f) for c_ in (0, 1)], 1)[-(j - i):] * g; Q.b[i:j] = Q.b[i:j] * (1 - w) + y * w
X.b += I.b
for Q in (M, X, B): f0 = np.ones(n); f0[int((TOT - .05) * SR):] = 0; Q.b *= smooth(f0, .008)[:, None]
M.b *= 1.22; X.b *= 1.08
clear_words(E, V, M, X, B, more={'hook': 11, 'title': 9, 'end': 12, 'three': 9, 'label': 9, 'ask': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'ep16', V, M, X, B)
