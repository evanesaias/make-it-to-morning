from sound_more import *
import ep23 as E
# Night 23. The elevator brings its own bossa nova, and it is only there while the doors are open; through a shut door it is just the bass. Everything in the tune goes down, and on every floor the whole band stands a half step lower. Two dings mean down. On two there is no ding and no band. At sunrise a flute plays the same tune slowly, because the key is still in his pocket. In the woods it starts again exactly where the film starts.
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, call, count, e1, no, title, f8, f7, f6, f5, f4, f3, f2, f1, ans, out, sun, woods, end = [E.L[k] for k, _, _ in E.PLAN]
for w in ('lift', 'lift2'): ROOM[w] = (.7, .14, 5200, .13); GAIN[w] = 1.02
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; shot = lambda k: st[k]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]; tt = np.arange(n) / SR
KE = .19; fl = lambda f: 2 ** (-(9 - f) / 12); PH = TOT - 64 * KE * 7      # the last note runs into the first
def cut(y, d, fin=.010, fout=.045): y = y[:int(d * SR)].copy(); m = len(y); e = np.ones(m); a, b = max(2, int(fin * SR)), max(2, int(fout * SR)); e[:a] = np.linspace(0, 1, a); e[-b:] *= np.linspace(1, 0, b); return y * (e[:, None] if y.ndim == 2 else e)
def lift(t0, t1, f, g=.42, shut=0, ph=0.0, lead='flute', pan=0.0, **k):
    """The band behind its doors, from t0 to t1, on floor f. shut: how much of it the door keeps back."""
    k0 = int(np.floor((t0 - ph) / KE)); y = bossa(k0, int(np.ceil((t1 - ph) / KE)) + 1, KE, lead=lead, shift=fl(f)); y = y[int((t0 - ph - k0 * KE) * SR):]
    if shut: y = (1 - shut) * y + shut * np.stack([under(y[:, j], 330) for j in (0, 1)], 1)
    M.add(cut(y, t1 - t0, **k) * np.array([min(1, 1 - pan), min(1, 1 + pan)]), t0, g)
def pad_(t0, t1, notes, g=.17, c=760, a=.3, r=.3, det=.005): M.add(pad(notes, t1 - t0, a, r, c, det), t0, g)
def pizz(t, f, g=.36, pan=-.05): M.add(upright(f, .42), t, g, pan)
def st_(t, notes, g=.20, pan=-.2): [M.add(string(f, .34, .45, .984, 3), t + .008 * i, g, pan) for i, f in enumerate(notes)]
def walk(t0, t1, seed=1, g=.26, rate=3.9, low=1.0, pan=0.0): X.add(footsteps(t1 - t0, rate, seed, .08, low), t0, g, pan)
def down(t0, k, f, g=.34, step_=.19):      # the walking bass: he goes down too
    N = (146.8, 130.8, 116.5, 110.0, 98.0, 87.3, 77.8, 73.4); [pizz(t0 + i * step_, N[(i * 2) % 8] * fl(f), g * (1 if i % 2 == 0 else .7)) for i in range(k)]
# ---- beds: a burning hallway, a stairwell, a street in the snow, the woods ----
hall = by_shot(E, {k: 1.0 for k in ('s_hook', 's_inside', 's_wink', 's_radio', 's_key', 's_low', 's_six', 's_e1', 's_no')} | {'s_ninth': .3, 's_burns': 1.5, 's_warm': 1.5}); well = by_shot(E, {k: 1.0 for k in ('s_8a', 's_8d', 's_7a', 's_7c', 's_7d', 's_6a', 's_6b', 's_5a', 's_5d', 's_4a', 's_4d', 's_3', 's_1a', 's_ab')} | {'s_2a': 1.3, 's_2b': 1.3, 's_1b': .6, 's_1c': .6}); street = by_shot(E, {'s_ninth': 1.0, 's_out': 1.0, 's_noback': .8, 's_trolley': .7, 's_cold': 1.3, 's_1b': .8, 's_dawn': .25, 's_made': .2, 's_woods': .35, 's_nofloors': .15, 's_trees': .55, 's_end': .3})
fire = np.resize(housefire(6.0, near=.6), n); w0, w1 = doorwind(TOT)[:n], doorwind(TOT, 9)[:n]; room = filt(np.random.default_rng(3).normal(0, 1, n), 260) * .5
for ch, w in ((0, w0), (1, w1)): B.b[:, ch] += hall * (fire if fire.ndim == 1 else fire[:, ch]) * .050 + well * room * .030 + street * w * .55
B.add(cut(hotelalarm(4.0), 1.9, .02, .05) * 1.0, 0.0, .020); a, z = shot('s_radio')[0], shot('s_yest')[0]; y = hotelalarm(z - a + 1.0); B.add(cut(y, shot('s_ninth')[0] - a), a, .034); B.add(cut(hotelalarm(z - shot('s_key')[0] + 1), z - shot('s_key')[0]), shot('s_key')[0], .030); B.add(cut(hotelalarm(3), shot('s_shaft')[0] - shot('s_e1')[0]), shot('s_e1')[0], .024)
# ---- nine ----
a, b = shot('s_hook'); X.add(liftding(2), .01, .24, .05); X.add(boom(1.4, 46), .01, .34); lift(0, b, 9, .44); X.add(whoof(.7), .30, .12, -.7)
a, b = shot('s_inside'); lift(a, b, 9, .50); X.add(filt(brush(.62, 16), 3600), a + .27, .15); X.add(under(thump(92), 800), a + .90, .34); X.add(squeaky(.12, 940, 3), a + .84, .045); X.add(click(1500), a + .10, .16, .5)
a, b = shot('s_wink'); lift(a, b, 9, .36); [X.add(liftdoor(.10, .9), a + q, .17) for q in (.21, .53)]; [X.add(mbox(f, .5), a + .60 + .06 * i, .06, .1) for i, f in enumerate((1480, 1976))]; pad_(a, b, (36.7, 55.0), .30, 300, .1, .1)
a, b = shot('s_radio'); [X.add(np.concatenate([beeper(.055, 1980), np.zeros(int(.03 * SR))] * 3), a + .32 + .40 * i, .11, .15) for i in range(3)]; X.add(tick(1700), a + .30, .10); pad_(a, b + .1, (73.4, 110.0, 155.6), .17, 560, .2, .1); [pizz(a + .32 + .20 * i, f, .30) for i, f in enumerate((73.4, 77.8, 73.4, 69.3, 73.4, 77.8))]
a, b = shot('s_ninth'); X.add(whoosh(.8), a - .02, .20); X.add(siren(b - a + .3, 520, 980, 1.6), a, .020, .6); X.add(whoof(.8), a + .72, .22); pad_(a, b, (73.4, 116.5, 155.6, 233.1), .22, 900, .5, .05); X.add(gasp(.22, 6), a + .92, .06)
a, b = shot('s_key'); X.add(keyring(.6, 3), a + .14, .15, .1); X.add(whoosh(.24), a + .16, .10, .3); [M.add(mbox(f, 1.6), a + .74 + dt, .15, -.1) for f, dt in ((1480.0, 0), (1318.5, .285), (1108.7, .57))]; pad_(a + .3, b, (73.4, 110.0, 164.8), .16, 620, .3, .15); X.add(keyring(.5, 8, 10), a + 1.30, .06, -.1); [pizz(a + .74 + .38 * i, f, .28) for i, f in enumerate((73.4, 65.4, 58.3, 55.0))]
a, b = shot('s_low'); X.add(under(rub(.30, 200, 1500), 1400), a + .06, .22); X.add(under(rub(.30, 200, 1500), 1400), a + .52, .22); X.add(smallcough(), a + .30, .15, -.1); pad_(a, b, (69.3, 73.4, 110.0), .20, 480, .1, .1); down(a + .05, 5, 9, .32)
a, b = shot('s_six'); X.add(under(footsteps(b - a, 5.6, 4, .06, .9, .06), 1500), a, .24)
for i in range(1, 7):      # each door is one step up a scale
    t = next((a + u for u in np.arange(0, b - a, .01) if (E.lerp(-90, 1990, E.clamp(u / (b - a)) ** .92) + 420 - 270) / 340 >= i), b - .05); X.add(pop(420 * 2 ** (i / 7)), t, .15, .1); f = (146.8, 164.8, 185.0, 220.0, 246.9, 293.7)[i - 1]; pizz(t, f, .40); M.add(vibes(f * 4, .8), t, .10, .2)
a, b = shot('s_yest'); X.add(reverb(chirps(5, 3600, 5), .9, .2, 6500, .12, 44), a + .10, .05, .5); X.add(filt(toymotor(b - a, 60, 62), 1100), a, .030, -.4); X.add(under(footsteps(b - a, 3.0, 7, .05, 1.0, .04), 1500), a, .16); [M.add(string(f, .5, .7, .994, 3), a + .02 + .19 * i, .30, -.2 + .1 * (i % 4)) for i, f in enumerate((293.7, 370.0, 440.0, 370.0, 493.9, 440.0, 370.0, 587.3))]
a, b = shot('s_e1'); X.add(liftding(2, 1), a - .02, .26, .3); X.add(liftdoor(.28), a + .08, .22, .3); lift(a + .12, b, 9, .42, pan=.12)
a, b = shot('s_no'); X.add(stamp_(), a + .04, .36); M.add(tuba(73.4, .24), a + .04, .30); X.add(whoosh(.2), a + .10, .10)
a, b = shot('s_shaft'); d = b - a; y = lift_hum(d, 52, .5); X.add(cut(y * np.linspace(.5, 1, len(y)), d * .80, .05, .1), a, .13, .3); X.add(clunk(120, .8), a + d * .74, .30, .2); X.add(liftding(1), a + d * .76, .22, .3); lift(a + .02, a + d * .78, 5, .20, .6, lead='vib'); [pizz(a + .06 + .19 * i, 73.4 * 2 ** (i / 12), .30) for i in range(7)]
a, b = shot('s_burns'); X.add(liftdoor(.28), a, .24); X.add(whoof(.9), a + .10, .50); X.add(housefire(2.0, near=1.0)[:int((b - a) * SR)], a + .1, .24); X.add(slide_whistle(420, 1250, .62), a + .42, .055, .2); X.add(sizzle(.5), a + .85, .10); X.add(poof(.4), a + 1.03, .12); y = tape_stop(bossa(0, 8, KE, shift=fl(9)), .7) if 0 else bossa(0, 6, KE, shift=fl(9)); M.add(cut(y, .60, .01, .2), a, .28); pad_(a + .3, b, (69.3, 103.8, 146.8, 196.0), .26, 700, .1, .06); X.add(smallcough(), a + 1.36, .10)
a, b = shot('s_title'); X.add(liftdoor(.22, 1.6), a - .02, .34); X.add(boom(1.7, 44), a + .18, .44); [M.add(epiano(f, 1.7, .7), a + .24 + .012 * i, .15, -.1) for i, f in enumerate((146.8, 220.0, 277.2, 329.6, 370.0))]; pizz(a + .24, 73.4, .44); M.add(flute(740.0, .22) * .5, a + .62, .26); M.add(flute(659.3, .22) * .5, a + .905, .26); M.add(flute(554.4, .62) * .5, a + 1.19, .28)
# ---- the stairs: his shoes, a bass that walks down, two dings, and the band behind the door ----
def landing_(k, f, seed, pan=.25): a, b = shot(k); walk(a, a + .56, seed, .30); down(a + .02, 3, f, .36); X.add(liftding(2, fl(f)), a + .52, .25, pan); lift(a + .60, b, f, .36, .85, pan=.2); return a, b
def open_(k, f, g=.46, **q): a, b = shot(k); X.add(liftdoor(.24), a + .02, .22); lift(a + .05, b, f, g, **q); return a, b
landing_('s_8a', 8, 11); a, b = open_('s_8b', 8)
a, b = shot('s_8c'); lift(a, b, 8, .34); X.add(shimmer([f * fl(8) for f in (587.3, 740.0, 880.0, 1174.7, 1480.0)], .045, 1.2), a + .02, .10, .1); X.add(under(thump(88), 700), a + .02, .24)
a, b = shot('s_8d'); X.add(squeaky(.42, 760, 9), a + .18, .050); lift(a, b, 8, .32, .85, fout=.4); X.add(liftdoor(.3), a + .30, .10, .3)
a, b = landing_('s_7a', 7, 12); X.add(sniff(2, 6), a + .74, .16, -.1); a, b = open_('s_7b', 7); X.add(sizzle(.6), a + .1, .06)
a, b = shot('s_7c'); lift(a, b, 7, .30); X.add(slide_whistle(330, 700, .42), a + .01, .06); X.add(shimmer([f * fl(7) for f in (740.0, 880.0, 1108.7, 1480.0)], .05, 1.0), a, .09)
a, b = shot('s_7d'); X.add(boing(150, .4), a - .01, .10); walk(a + .08, b, 13, .32, 4.4); X.add(honk(330, .10, 3), a + .06, .05); down(a + .06, 5, 7, .38); lift(a, b, 7, .20, .9, pan=.25)
a, b = shot('s_6a'); X.add(footsteps(b - a + .2, 4.2, 21, .25, .72, .30, 4), a, .20); X.add(static(.22, 160), a + .30, .055, -.4); pad_(a, b, (61.7, 92.5, 123.5), .20, 520, .2, .1); down(a + .02, 7, 6, .34); M.add(tuba(92.5, .22), f6.at(1) - .02, .22); M.add(tuba(123.5, .30), f6.at(1) + .24, .22)
a, b = shot('s_6b'); y = footsteps(b - a, 4.8, 22, .25, .68, .30, 5); e = np.linspace(.6, 1.3, len(y))[:, None]; X.add(y * e * np.array([1.0, .45]), a, .26); X.add(footsteps(b - a, 3.6, 5, .06, 1.1, .2) * np.array([.4, 1.0]), a, .12); [X.add(pop(q), a + dt, .15, p) for q, dt, p in ((520, .12, .4), (390, .30, -.4))]; down(a + .02, 10, 6, .32); [st_(a + .02 + .38 * i, [f * fl(6) for f in (293.7, 440.0)], .16) for i in range(5)]
# ---- five and four ----
a, b = landing_('s_5a', 5, 14); X.add(behind_door(bark(.19, 260, 4)) if 0 else filt(bark(.19, 300, 4), 2600), a + .72, .30, .3); X.add(filt(bark(.17, 320, 5), 2600), a + .94, .22, .3)
a, b = open_('s_5b', 5); X.add(panting(.5, 5.2), a + .06, .12)
a, b = shot('s_5c'); lift(a, b, 5, .26); X.add(whine(.44, 740), a + .10, .26)
a, b = shot('s_5d'); lift(a, b, 5, .16, .9, pan=.3); [M.add(flute(f * fl(5), d) * .42, a + dt, .26, -.1) for f, dt, d in ((587.3, .10, .42), (554.4, .52, .36), (440.0, .90, .55))]; X.add(whine(.36, 660, 3) if 0 else filt(whine(.40, 700, 2), 2200), a + .72, .10, .5); X.add(plip(900), a + .36, .12); X.add(plip(760), a + 1.02, .10)
a, b = landing_('s_4a', 4, 15); X.add(squeaky(.16, 1080, 6), a + .84, .045, .4)
a, b = open_('s_4b', 4, .40, lead='vib'); pad_(a + .1, b, [f * fl(4) for f in (73.4, 110.0, 138.6, 220.0)], .20, 620, .4, .05)
a, b = shot('s_4c'); X.add(lampclick(), a + .15, .34); X.add(tape_zip(.30), a + .16, .20); X.add(clank(230, .5), a + .20, .12, -.3); X.add(squeaky(.14, 1240, 8), a + .42, .055, .4); X.add(squeaky(.14, 1130, 9), a + .62, .055, -.4); M.add(tuba(82.4, .18), a + .70, .26); M.add(tuba(77.8, .34), a + .90, .28)
a, b = shot('s_4d'); X.add(pop(500), a + .05, .15, .3); X.add(flaps(5, .33, 700), a + .10, .16, .3); [st_(a + .03 + .19 * i, (f,), .30, .1) for i, f in enumerate((220.0, 277.2, 329.6, 277.2, 220.0, 246.9, 293.7, 329.6))]; [pizz(a + .03 + .38 * i, f, .36) for i, f in enumerate((110.0, 82.4, 110.0, 73.4))]; M.add(whistle(880.0, .3, 2), a + 1.10, .05, .2)
# ---- three: clunk, clunk, clunk ----
a, b = shot('s_3'); q = f3.at(4) - .10; X.add(cut(lift_hum(b - a, 40, .5), b - a, .1, .2), a, .10, .35); lift(a, q + .34, 3, .26, .6, lead='vib', pan=.3, fout=.3); walk(a, q + .2, 16, .22, 4.4, pan=-.3); [X.add(breaker(120 - 14 * i, 3 + i), q + .17 * i, .46, (-.2, .1, 0)[i]) for i in range(3)]; X.add(power_down(.8, 110), q + .34, .20); X.add(boom(1.2, 40), q + .34, .26)
# ---- two: nothing. That is the point ----
a, b = shot('s_2a'); X.add(neonhum(b - a, False), a, .020, .5); X.add(breath_in(.6), a + .62, .07); X.add(cavedrip(1100, .5), a + 1.62, .07, -.4); X.add(under(heartbeat(1.0, 3), 600), a + 1.30, .14)
a, b = shot('s_2b'); X.add(woodcreak(.6, 90, 200, 12, .4, 8), a + .16, .08); X.add(tick(900), a + .24, .12); X.add(tick(820), a + .64, .14); pad_(a, b, (34.6, 51.9, 73.4), .34, 260, .15, .1, .008); X.add(deep_groan(1.1, 60, 44, 4), a + .1, .15)
# ---- one ----
a, b = shot('s_1a'); lift(a, b, 1, .24, .75, pan=.45, lead='ep'); pad_(a, b, (36.7, 55.0, 77.8), .24, 380, .4, .1); X.add(whistle(740, .9, 4), a + .1, .018, -.7)
a, b = shot('s_1b'); X.add(crackle_ice(.5, 3), a + .04, .16, -.1); X.add(under(chatter(12, .055, 4), 2600), a + .36, .11); X.add(blow(b - a, 4, 200, 1500, .6), a, .06, -.4); [M.add(mbox(f, 1.0), a + .10 + .19 * i, .07, -.3) for i, f in enumerate((1760, 1661, 1568, 1480))]
a, b = shot('s_1c'); lift(a, b, 1, .40, .45, pan=.25); X.add(sniff(2, 8), a + .30, .18); X.add(sizzle(1.4), a + .2, .05, .4); [X.add(under(knock(260, .05), 1200), a + q, .13, .5) for q in (.70, .82, 1.30, 1.42, 1.54)]; X.add(filt(whine(.30, 690, 5), 1600), a + 1.62, .10, .6)
a, b = shot('s_ab'); T0 = f1.t1 + .02; X.add(pop(560), a + .05, .16, -.4); X.add(pop(430), a + .11, .16, .4); lift(a, T0, 1, .24, .8, pan=.4); S = (ans.t0 - .06 - T0) / 3; [(X.add(tick(1500 if i < 3 else 1900), T0 + S * i, .22), X.add(under(heartbeat(1.0, 3 + i), 600), T0 + S * i + .04, .26)) for i in range(3)]; pad_(T0, b, (61.7, 73.4, 87.3), .26, 420, .2, .04)
a, b = shot('s_cold'); X.add(pushbar(), a + .02, .40, -.2); X.add(blow(1.2, 6, 160, 2400, .5), a + .10, .34, -.2); X.add(whoosh(.4), a + .12, .20); X.add(footsteps(.8, 5.4, 9, .06, 1.0, .1), a + .30, .20); [M.add(epiano(f, 1.4, .6), a + .14, .14) for f in (146.8, 220.0, 293.7, 370.0)]; pizz(a + .14, 73.4, .42)
a, b = shot('s_warm'); X.add(housefire(3.0, near=1.0)[:int((b - a) * SR)], a, .26, .35); X.add(whoof(.9), a - .02, .32, .35); lift(a, b, 1, .22, .25, pan=.4, lead='vib'); q = ans.at(8) - .05; X.add(buzz(), q, .22); X.add(stamp_(), q, .30); pad_(a, b, (55.0, 77.8, 110.0), .20, 520, .1, .1)
# ---- out ----
a, b = shot('s_out'); X.add(firesiren(1.2, .6), a, .035, -.6); X.add(cut(babble('ep23', 4.0), shot('s_dawn')[0] - a, .1, .3), a, .060); X.add(airbrake(.5), a + .05, .05, -.6); [M.add(epiano(f, 1.6, .7), a + .02, .13) for f in (146.8, 185.0, 220.0, 277.2)]; pizz(a + .02, 73.4, .38)
a, b = shot('s_noback'); X.add(liftding(2, 1, .24), a + .02, .17, .2); lift(a + .06, b, 9, .26, .35, pan=.15, lead='vib'); X.add(whoosh(.2), a - .04, .08)
a, b = shot('s_trolley'); X.add(squeaky(.18, 1500, 4), a + .06, .07, .2); X.add(squeaky(.18, 1380, 5), a + .28, .07, .2); X.add(clink(2300, 4), a + .40, .10, .2); X.add(sizzle(.8), a + .3, .06, .2); X.add(honk(330, .10, 3), a + .62, .05, -.3); lift(a, b, 9, .32, .2, pan=.1); X.add(under(thump(90), 700), a + .38, .20)
# ---- 7:20 ----
a, b = shot('s_dawn'); z = shot('s_woods')[0]; pad_(a, z, (73.4, 110.0, 146.8, 185.0, 220.0), .24, 1300, .4, .4, .004); [M.add(flute(f, d) * .50, a + dt, .30, .08) for f, dt, d in ((740.0, .20, .50), (659.3, .72, .50), (554.4, 1.24, .95), (740.0, 2.24, .30), (880.0, 2.52, .60))]; [pizz(a + dt, f, .32) for dt, f in ((.05, 73.4), (1.24, 98.0), (2.24, 73.4))]; [X.add(reverb(chirps(i + 5, 3500 + 170 * i, 5), .9, .2, 6500, .12, 44), t_, .065, (-.6, .6, -.2)[i]) for i, t_ in enumerate((a + .15, a + 1.15, a + 2.15))]
a, b = shot('s_made'); X.add(keyring(.6, 3), a + .10, .13, .3); [M.add(mbox(f, 1.2), a + .22 + dt, .12, .2) for f, dt in ((1480.0, 0), (1318.5, .19), (1108.7, .38))]
# ---- the next night ----
a, b = shot('s_woods'); z = E.DING; X.add(crackle(b - a, 46) * .8, a, .055, .4); X.add(owl(392), a + 1.05, .10, -.5); pad_(a, shot('s_trees')[0] + .2, (73.4, 110.0, 164.8, 220.0), .18, 700, .4, .3, .004); [M.add(string(f, .9, .5, .9955, 5), a + .10 + .285 * i, .24, -.1 + .1 * (i % 3)) for i, f in enumerate((146.8, 220.0, 277.2, 329.6, 277.2, 220.0))]
a, b = shot('s_nofloors'); w8, w10 = woods.at(8), woods.at(10); [(X.add(pop(q), t_ - .02, .18, p), X.add(whoosh(.14), t_ + .18, .14, p), st_(t_ - .02, (g_,), .30, p)) for q, t_, p, g_ in ((520, w8, -.3, 220.0), (430, w10, .3, 196.0))]; X.add(under(rub(.4, 300, 2600), 2200), a + .05, .10)
a, b = shot('s_trees'); X.add(leaves(.7, 249), a + .20, .07, .5); X.add(owl(370), a + .72 if z - a > 1.9 else a + .3, .05, .6)
X.add(liftding(2), z, .30, .05); X.add(boom(1.6, 42), z, .30); X.add(keyring(.8, 3, 12), z + .02, .12, -.35); X.add(gasp(.26, 2), z + .34, .09, -.4)
a, b = shot('s_end'); X.add(liftdoor(.38), a + .02, .26, .05); lift(a + .06, TOT, 9, .46, ph=PH, fin=.12, fout=.004); X.add(panting(.6, 5.0), a + .5, .06, .1); X.add(keyring(.6, 8, 8), a + .30, .05, -.35)
clear_words(E, V, M, X, B, more={k: 9.5 for k, _, _ in E.PLAN} | {'hook': 11, 'call': 11, 'title': 10, 'e1': 13, 'end': 13, 'f8': 11, 'f7': 11, 'f6': 11, 'f5': 11, 'f4': 11, 'f3': 11, 'f2': 14, 'f1': 11, 'ans': 11, 'sun': 11, 'woods': 11}); shot_levels(E, V, M, X, B); mixdown(E, 'ep23', V, M, X, B)
