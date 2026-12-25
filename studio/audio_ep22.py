from sound_more import *
import ep22 as E
# Night 22. A bassoon on tiptoe in E minor and an egg shaker (it is a clue). Every hour of the night the tune stands a half step higher, because the hill does too; at sunrise it is in E major with a flute. Before each punch line everything stops. The hill breathes once in 2.6 seconds, in the picture and in the sound.
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, call, gas, spark, title, go, far, hill, pam, hours, sun, p1, n1, p2, n2, p3, p4, n3, end = [E.L[k] for k, _, _ in E.PLAN]
ROOM['pam'] = (.4, .06, 5200, .05); GAIN['pam'] = 1.04
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; shot = lambda k: st[k]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]; tt = np.arange(n) / SR; K = .205
def pad_(t0, t1, notes, g=.17, cut=760, a=.3, r=.3, det=.005): M.add(pad(notes, t1 - t0, a, r, cut, det), t0, g)
def tune(t0, t1, k0, g=.34, **k):
    """The tune from eighth k0 on, cut off cleanly at t1."""
    m = int(np.ceil((t1 - t0) / K)); y = sneaktune(k0, k0 + m, K, **k); L_ = int((t1 - t0) * SR); f = int(.05 * SR); e = np.zeros(len(y)); e[:max(0, L_ - f)] = 1; e[max(0, L_ - f):L_] = np.linspace(1, 0, L_ - max(0, L_ - f)); M.add(y * e[:, None], t0, g)
def pizz(t, f, g=.34): M.add(upright(f, .36), t, g, -.05)
def st_(t, notes, g=.20, pan=-.2): [M.add(string(f, .34, .45, .984, 3), t + .008 * i, g, pan) for i, f in enumerate(notes)]
def bsn(t, seq, g=.40, sh=1.0): [M.add(bassoon(f * sh, d), t + dt, g, .08) for f, dt, d in seq]
def puffs(a, b, g=.10, pan=0.0):   # in step with the steam
    k = int(np.ceil(a / 2.6))
    while k * 2.6 < b - .2: X.add(filt(breath_out(1.05), 2000), k * 2.6 + .05, g, pan); k += 1
E2, G2, A2, B2, E3, G3, Gs3, A3, B3, Eb3, C4, D4, Ds4, E4, Fs4, G4, Gs4, A4, B4, E5 = 82.4, 98.0, 110.0, 123.5, 164.8, 196.0, 207.7, 220.0, 246.9, 155.6, 261.6, 293.7, 311.1, 329.6, 370.0, 392.0, 415.3, 440.0, 493.9, 659.3
# ---- beds: a cellar that hums, a snowy street, a house at dawn ----
cel = by_shot(E, {k: 1.0 for k in ('s_switch', 's_dont', 's_foot', 's_hand', 's_leak', 's_title')} | {'s_time': .5, 's_up': .7, 's_two': .9, 's_spark': .5, 's_big': .35, 's_rim': .25}); out = by_shot(E, {k: 1.0 for k in ('s_out', 's_far', 's_cold', 's_hill', 's_seat', 's_van', 's_machine', 's_nobody', 's_grow')} | {'s_time': .6, 's_warm': .5, 's_one': .5, 's_cold': 1.5}); day = by_shot(E, {k: 1.0 for k in ('s_sunup', 's_first', 's_high', 's_nogas', 's_then', 's_oneegg', 's_running', 's_match', 's_eyes')} | {'s_anegg': .5, 's_left': .5, 's_notdoor': .3})
hum = mains(TOT, 60, .6)[:n] * .55 + motor(TOT, 23, 23, .25)[:n] * .30; w = doorwind(TOT)[:n]; w2 = doorwind(TOT, 9)[:n]
for ch, q in ((0, w), (1, w2)): B.b[:, ch] += cel * hum * .040 + out * q * .62 + day * filt(q, 700) * .22
# ---- in the dark ----
a, b = shot('s_switch'); X.add(boom(1.5, 44), .02, .30); X.add(sniff(3), .10, .26, -.2); pad_(0, b + .2, (E2, B2, G3), .20, 480, .08, .3, .006); tune(.02, shot('s_dont')[0] + .01, 0, .32, lead='bsn'); X.add(under(bubbling(1.6, 7, 180, 420, 5), 900), .3, .16, .3)
a, b = shot('s_dont'); X.add(boom(1.7, 40), hook.at(6) - .03, .46); pad_(a, b, (41.2, 61.7, 77.8, E3), .30, 430, .15, .1, .009); X.add(under(heartbeat(1.0, 3, .2), 700), hook.at(8), .30); X.add(under(heartbeat(1.0, 4, .2), 700), hook.at(11), .30)
a, b = shot('s_time'); tune(a + .02, b, 16, .34); X.add(owl(370), a + .95, .09, .5)
a, b = shot('s_foot'); tune(a, call.at(10) - .02, 28, .30); q = call.at(10); X.add(power_down(.5, 96), q - .04, .11); pad_(q, b + .1, (41.2, 61.7, 65.4), .30, 380, .1, .1, .010); [X.add(reverb(steps(1, .2, 700), 1.2, .3, 2600, .4), a + .15 + .34 * i, .10, -.2) for i in range(3)]
a, b = shot('s_hand'); pad_(a, b, (41.2, 61.7, 77.8, B2), .26, 460, .2, .1, .009); [X.add(under(heartbeat(1.0, 3 + i, .2), 700), a + .10 + .62 * i, .30) for i in range(3)]; X.add(plip(1250), a + 1.0, .12, .2); X.add(eggcrack(.22, 4, 5), we(call, 19) + .02, .13, .6)
a, b = shot('s_leak'); tune(a, b, 34, .30, shake_=.6); X.add(slide_whistle(420, 980, .50), a + .04, .040, .2); X.add(plip(900), a + .62, .14, .2); X.add(under(bubbling(1.0, 8, 190, 460, 8), 900), a + .1, .18, .2)
# ---- the lesson: a pipe, a bottle, a nose ----
a, b = shot('s_clear'); q = shot('s_spark')[0]; X.add(hiss(b - a + 1.2)[:int((b - a + 1.2) * SR)] * .5, a, .045, -.5); tune(a, shot('s_notice')[0] + .22, 40, .30, lead='vib'); X.add(sniff(2, 5), gas.at(7) + .02, .17, .1); X.add(pop(560), gas.at(8), .13, .1)
a, b = shot('s_bottle'); s_ = gas.at(16) - .05; X.add(squeaky(.14, 900, 4), s_ - .10, .055); X.add(filt(white(.34), [2200, 9000], 'band') * decay(.34, .09, .01), s_, .15, -.1); X.add(under(bubbling(.8, 10, 200, 620, 9), 1300), s_ + .1, .22)
a, b = shot('s_notice'); X.add(under(whoosh(.5), 1500), a - .05, .26, -.4); bsn(a + .30, ((E3, 0, .12), (Eb3, .13, .12), (D4 / 2, .26, .34)), .42); X.add(squeaky(.20, 420, 7), a + .30, .05)
# ---- one little spark ----
a, b = shot('s_spark'); q1, q2 = spark.at(3) - .04, spark.at(7) - .02; pad_(a, q2, (61.7, B2, Eb3, A3), .24, 700, .4, .02, .007); X.add(zap(.22, 4), q1, .12); X.add(filt(mbox(E5 * 2, 1.0), 5200), q1 + .05, .12, .1); [X.add(zap(.07, 5 + i), q1 + .26 + .19 * i, .05, .3 * (-1) ** i) for i in range(4)]
X.add(blow(.9, 3, 45, 1700, .15), q2, .66); X.add(boom(1.8, 41), q2, .66); X.add(crackle(.8, 120) * adsr(.8, .02, .5), q2 + .06, .16)
a, b = shot('s_three')
for i, k in enumerate((9, 11, 12)): t = spark.at(k) - (.10 if i < 2 else .06); X.add(whoosh(.18), t - .04, .14, (-.4, .4, -.4)[i]); X.add(zap(.10, 8 + i), t + .16, .075, -.1); X.add(stamp_(), t + .21, .24, .25); st_(t + .16, ((E3, B3), (E3 * 1.06, B3 * 1.06), (E3 * 1.12, B3 * 1.12))[i], .26)
X.add(filt(ding(1318.5) + np.pad(ding(1046.5), (int(.26 * SR), 0))[:len(ding())], 5200), spark.at(14) + .28, .07, .1)
a, b = shot('s_title'); X.add(whoosh(.24), a - .20, .14); X.add(boom(1.7, 46), a + .02, .42); pad_(a, b + .1, (E2, B2, G3, B3), .26, 1000, .02, .25, .005); st_(a + .03, (E3, G3, B3, E4), .26); [bsn(title.t1 + d_, ((f, 0, .16),), .34) for f, d_ in ((B3, .02), (A3, .17), (G3, .32))]
# ---- up, past the stove, out ----
a, b = shot('s_up'); z = shot('s_out')[0]; tune(a, z - .01, 0, .36, shake_=1.3); [X.add(under(knock(190, .10), 900), a + .10 + .2417 * i, .17, -.1) for i in range(6)]; X.add(eggcrack(.34, 9, 8), a + (b - a) * .42, .20, .55); X.add(woodcreak(.30, 170, 330, 11, .3, 9), a + (b - a) * .62, .07, .55)
a, b = shot('s_kitchen'); [X.add(under(knock(260, .07), 1200), a + .08 + .2417 * i, .12, .1) for i in range(5)]; X.add(filt(flutter(.42, 13), 3600), go.at(7) + .04, .09, -.2); X.add(clink(2100, 5), go.at(7) + .50, .13, -.5)
a, b = shot('s_out'); X.add(doorslam(.7), a - .02, .42); X.add(boom(1.0, 50), a, .30); [X.add(scrape_snow(.16, 3 + i), a + .16 + .15 * i, .22, .3 * (-1) ** i) for i in range(5)]; X.add(whoosh(.5), a + .05, .16)
# ---- way down the street ----
a, b = shot('s_far'); tune(a + .02, b, 32, .30, lead='mbox', shake_=.5); [X.add(dtmf(f1, f2, .09), far.at(4) - .03 + .13 * i, .11, .2) for i, (f1, f2) in enumerate(((852, 1477), (697, 1209), (697, 1209)))]
y = burrow(b - a - .5); e = np.linspace(.10, 1, len(y)) ** 1.6; p = np.linspace(0, .45, len(y)); X.add(np.stack([y * e * (1 - p), y * e], 1), a + .5, .34)
a, b = shot('s_cold'); q = a + (b - a) * .52; y = burrow(q - a + .02, 31); X.add(y, a, .34, .5); X.add(snow_thud(.7), q - .02, .34, .5); X.add(under(chatter(14, .055, 4), 2600), a + .2, .10, -.3); X.add(breath_out(.6), a + .5, .08, -.3); pad_(a, b, (E2, B2, Eb3), .20, 460, .2, .15, .007)
a, b = shot('s_hill'); X.add(poof(.5), a + .14, .22, .2); X.add(boing(150, .5), a + .16, .10, .2); tune(a + .45, shot('s_seat')[0] - .02, 4, .30); puffs(a, b, .10, .3)
a, b = shot('s_warm'); puffs(a - .4, b, .20); X.add(filt(breath_out(1.1), 1500), a + .05, .13); X.add(mbox(E5, 1.2), hill.at(12), .06, .2)
a, b = shot('s_seat'); X.add(sweep(500, 240, .28) * adsr(.28, .02, .05), a + .02, .06); X.add(squeaky(.18, 640, 5), a + .30, .08); X.add(under(thump(96), 800), a + .30, .30); X.add(filt(huff(), 900), a + .36, .30); tune(a + .45, b - .02, 56, .32)
# ---- Pam: the same bassoon with its hands in its pockets ----
a, b = shot('s_van'); X.add(pickup(.9, 36, 26), a, .20, .4); X.add(squeal(.32, 83, 1500.0) * np.linspace(1, 0, len(squeal(.32, 83, 1500.0))), a + .42, .05, .4); q = pam.at(3); X.add(pop(380), q - .06, .16, -.2); X.add(tuba(82.4, .20), q - .02, .30); X.add(tuba(61.7, .30), q + .24, .30); st_(q + .24, (G3, B3), .22)
bsn(a + .10, ((E3, 0, .15), (G3, .31, .15), (B3, .62, .15)), .36)
a, b = shot('s_machine'); tune(a + .02, pam.at(10) + .10, 8, .27); [X.add(sniff(2, 11 + i), a + .16 + .34 * i, .23, .2) for i in range(4)]; q = pam.at(10) + .18; X.add(slide_whistle(880, 260, .42), q, .07, -.2); X.add(buzz(), q + .40, .10, -.2); X.add(gasp(.24, 4), q + .48, .10, .4); [M.add(tuba(f, .16), q + .66 + .20 * i, .24) for i, f in enumerate((98.0, 92.5, 82.4))]
a, b = shot('s_nobody'); X.add(tape_zip(.55), a + .02, .17, -.3); X.add(whoosh(.2), a - .04, .12); X.add(stamp_(), a + .16, .26, .3); tune(a + .30, b - .04, 24, .28); [st_(t_, (E3, B3), .20) for t_ in (we(pam, 17), we(pam, 18))]
# ---- one, two, three: each hour a half step up ----
H = (1.0595, 1.1225, 1.1892)
for i, (s0, s1, ok) in enumerate((('s_one', 's_two', 4), ('s_two', 's_grow', 9), ('s_grow', 's_sunup', None))):
    a, z = shot(s0)[0], shot(s1)[0]; X.add(filt(bell(B2 * 2 * H[i], 1.6), 2400), a + .02, .10, -.3); tune(a + .02, z - (.02 if i < 2 else .30), (0, 16, 32)[i], .31, shift=H[i])
    if ok: q = hours.at(ok) - .05; X.add(sniff(2, 21 + i), a + .55, .15, .3); X.add(ding(1568 * H[i] / 1.06), q + .16, .13, .2); X.add(pop(700), q, .10, .2)
a, b = shot('s_two'); X.add(whoof(.6), a + .05, .12, -.6); X.add(housefire(1.7, near=.5)[:int(1.6 * SR)], a + .1, .06, -.6)
a, b = shot('s_grow'); y = woodcreak(1.5, 120, 260, 11, .4, 16); X.add(y, a + .25, .06); X.add(slide_whistle(260, 560, 1.7), a + .20, .038, .1); puffs(a, b, .13); X.add(slurp(.55), a + .55, .10, -.2); X.add(gasp(.22, 6), hours.at(14) + .05, .08)
# ---- 7:41 AM: the same tune in the light ----
a, b = shot('s_sunup'); pad_(a, shot('s_nogas')[0] + .2, (E2, B2, E3, Gs3, B3), .24, 1300, .5, .5, .004); tune(a + .30, shot('s_nogas')[0] - .30, 0, .30, lead='flute', major=True, shake_=.7); [X.add(reverb(chirps(i + 5, 3500 + 170 * i, 5), .9, .2, 6500, .12, 44), t_, .065, (-.6, .6, -.2, .4)[i % 4]) for i, t_ in enumerate((a + .25, a + 1.1, a + 2.1, shot('s_first')[0] + .9, shot('s_high')[0] + .3, shot('s_then')[0] + .4, shot('s_running')[0] + .3, shot('s_running')[0] + 1.2, shot('s_match')[0] + .1))]
a, b = shot('s_first'); [M.add(vibes(f, 1.3), a + .12 + .10 * i, .13, .2) for i, f in enumerate((E4, Gs4, B4, E5))]
a, b = shot('s_high'); puffs(a, b, .13); X.add(whistle(E5 * 1.5, .3, 3), sun.at(14) + .1, .025, .5)
a, b = shot('s_nogas'); X.add(pop(500), a + .04, .13); [pizz(a + d_, f, .30) for d_, f in ((.02, E2), (.62, B2 / 2), (1.24, E2))]; X.add(doorwind(b - a, 12) * adsr(b - a, .2, .2), a, .30)
a, b = shot('s_then'); [pizz(a + d_, f, .30) for d_, f in ((.10, A2), (.72, B2), (1.34, Eb3))]; bsn(we(n1, 5) + .06, ((B2, 0, .11), (E3, .12, .11)), .30)
a, b = shot('s_anegg'); pizz(we(p2, 1) + .27, E2, .36)
a, b = shot('s_oneegg'); X.add(pop(820), a + .05, .13); X.add(clink(2600, 3), a + .10, .05)
# ---- one egg ----
a, b = shot('s_big'); X.add(tape_zip(.62), a + .06, .19, -.2); X.add(boom(2.0, 38), we(p3, 1) + .06, .46); M.add(tuba(41.2 * 1.0, .9), we(p3, 1) + .08, .34); pad_(we(p3, 1), b, (E2, B2, Eb3, G3), .26, 640, .3, .12, .007); X.add(reverb(drip(980), 1.6, .4, 3000, .5), b - .42, .10, .3)
a, b = shot('s_left'); pad_(a, b, (E2, 87.3), .14, 380, .2, .15, .007); [X.add(tick(1500 - 200 * (i % 2)), a + .15 + .5 * i, .035, -.4) for i in range(3)]
a, b = shot('s_running'); X.add(woodcreak(.55, 210, 480, 11, .3, 9), a + .10, .09, -.1); X.add(doorwind(b - a, 14) * adsr(b - a, .1, .2), a, .38); tune(a + .02, we(n3, 6) + .05, 56, .26, major=True, shake_=0)
a, b = shot('s_notdoor')      # nothing at all
# ---- the lid ----
a, b = shot('s_rim'); X.add(boom(1.9, 39), a - .01, .46); X.add(under(whoosh(.7, False), 900), a - .05, .30); pad_(a, b, (41.2, 61.7, 77.8, Eb3), .30, 420, .1, .08, .010); X.add(reverb(eggcrack(.16, 6, 3), 1.8, .5, 3600, .6), a + .50, .12, .2)
a, b = shot('s_match'); bsn(a + .02, ((E3, 0, .12), (G3, .14, .12), (B3, .28, .12)), .42); X.add(squeaky(.12, 700, 5), a + .10, .05); X.add(gasp(.30, 2), a + .44, .18); st_(a + .44, (E3 * 1.0, 233.1, B3), .26)
a, b = shot('s_eyes'); X.add(deep_groan(1.4, 58, 44, 3, .4), a - .02, .24); X.add(snowslide(.8), a + .20, .20); X.add(plip(330, 1.4), a + .30, .40, -.3); X.add(plip(390, 1.4), a + .38, .40, .3); X.add(bigbaby(), a + .70, .62); pad_(a, b, (E2, B2, 185.0), .18, 460, .1, .3, .006)
clear_words(E, V, M, X, B, more={k: 9.5 for k, _, _ in E.PLAN} | {'hook': 11, 'call': 11, 'title': 10, 'pam': 11, 'hours': 11, 'p1': 11, 'p2': 13, 'n2': 12, 'p3': 13, 'p4': 13, 'n3': 12, 'end': 15, 'sun': 11}); shot_levels(E, V, M, X, B); mixdown(E, 'ep22', V, M, X, B)
