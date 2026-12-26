from sound_more import *
import ep25 as E
# Night 25. A lullaby of our own, in three, D minor. The wind howls it from the first second; when the moonlight goes from window to window every window is one note of it on a music box, and somebody very large hums along; in the morning it is in D major. The film ends on its last four notes, and the thunder after them is the thunder of the first picture.
ROOM['ask'] = ROOM['slow'] = ROOM['narrator']; EFFECT['ask'] = EFFECT['slow'] = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, call, title, left, good, no, room, train, light, siren_, sun, one, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; shot = lambda k: st[k]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]
def cut(y, d, fin=.010, fout=.045): y = y[:int(d * SR)].copy(); m = len(y); e = np.ones(m); a, b = max(2, int(fin * SR)), max(2, int(fout * SR)); e[:a] = np.linspace(0, 1, a); e[-b:] *= np.linspace(1, 0, b); return y * (e[:, None] if y.ndim == 2 else e)
def pan_(y, p): y = np.asarray(y); return (np.stack([y, y], 1) if y.ndim == 1 else y) * np.array([min(1, 1 - p), min(1, 1 + p)])
def pad_(t0, t1, notes, g=.17, c=760, a=.3, r=.3, det=.005): M.add(pad(notes, t1 - t0, a, r, c, det), t0, g)
def low(t, f, g=.36): M.add(upright(f, .55), t, g, -.05)
def cross(t, g=.2): X.add(buzz(), t, g); X.add(stamp_(), t, g * 1.3)
def ok(t, g=.13, f=1318.5): X.add(ding(f), t, g)
def crack(t, g=.22, seed=3, d=1.6, far=0.0, p=0.0): X.add(pan_(cut(thunder(d + .4, seed, .44, far), d, .004, d * .5), p), t, g)
def tine(t, f, g=.22, p=0.0, d=1.6): M.add(reverb(mbox(f * 2, d), 1.6, .5, 6000, .30, 4), t, g); M.add(glass(f, d), t, g * .25, p)
Dm, D_ = (73.4, 110.0, 146.8, 174.6), (73.4, 110.0, 146.8, 185.0)
# ---- rain, wind that sings, and the siren of the town ----
OUT = dict(s_hook=1, s_side=1, s_noup=.8, s_gnome=1, s_siren=.8, s_night=.35, s_nobody=.6, s_title=.7, s_left=.9, s_right=.9, s_fine=.55, s_beam=.25, s_taken=.18, s_stop=.18, s_not=.9, s_low=.5); INN = dict(s_dark=.8, s_flash1=.8, s_flash2=.9, s_good=.5, s_no=.9, s_three=.3, s_away=.9, s_low=.4, s_helmet=.4, s_train=.0, s_jolt1=.5, s_jolt2=.5, s_stripes=.25, s_found=.14, s_clear=.10, s_stay=.06)
B.b += rainfall(TOT + .1)[:n] * by_shot(E, OUT)[:, None] * .30; B.b += rain_in(TOT + .1)[:n] * by_shot(E, INN)[:, None] * .26
w0, w1 = doorwind(TOT + .1)[:n], doorwind(TOT + .1, 9)[:n]; wl = by_shot(E, {**{k: .9 * v for k, v in OUT.items()}, **{k: .6 * v for k, v in INN.items()}, 's_day': .10, 's_houses': .06, 's_circles': .16, 's_each': .12, 's_up': .16, 's_moon': .14, 's_last': .14}); B.b += np.stack([w0, w1], 1) * wl[:, None] * .9
song = lambda t0, k0, k1, beat, g, up=.5, bw=52, air=.9, seed=1: B.add(reverb(windsing25([(f * up, b * beat) for f, b in LULL[k0:k1]], bw, .18, seed, air), 1.6, .5, 3200, .35, seed), t0, g)
song(.02, 0, 8, .42, .34); song(4.75, 8, 12, .36, .26); song(shot('s_flash1')[0], 0, 8, .40, .22, seed=2); song(shot('s_away')[0], 8, 13, .36, .24, seed=3); song(shot('s_not')[0], 0, 5, .30, .34, seed=4)
sl = by_shot(E, dict(s_hook=.75, s_side=.8, s_noup=.6, s_gnome=.8, s_siren=1.1, s_night=.5, s_nobody=.55, s_dark=.40, s_title=.45, s_flash1=.38, s_flash2=.38, s_good=.30, s_no=.3, s_three=.25, s_sight=.25, s_away=.38, s_low=.38, s_helmet=.25, s_train=.10, s_left=.35, s_jolt1=.2, s_right=.35, s_jolt2=.2, s_fine=.55, s_stripes=.34, s_beam=.42, s_taken=.40, s_found=.30, s_stop=1.5, s_clear=1.0))
sir = stormsiren25(46.66, up=.01, down=1.30, far=.62); sir = np.pad(sir, ((0, max(0, n - len(sir))), (0, 0)))[:n]; B.b += sir * sl[:, None] * .085
a, b = shot('s_siren'); y = stormsiren25(b - a + .1, up=.5, far=.05, phase=2.1 * a); X.add(cut(y, b - a + .08, .02, .12), a, .20)
# ---- 1:52 ----
a, b = shot('s_hook'); crack(0, .46, 3, 2.2); crack(.60, .20, 5, 1.6, 0, -.3); crack(1.34, .24, 7, 1.6, 0, .3); pad_(0, shot('s_gnome')[0], Dm, .20, 380, .05, .3); tine(.10, 587.3, .16); tine(.92, 440.0, .12); tine(1.70, 523.3, .13)
a, b = shot('s_side'); X.add(whoosh(.5), a - .08, .20); crack(a + .02, .16, 9, 1.0); X.add(squeaky(.20, 1250, 4), a + .12, .035, -.4); X.add(squeaky(.18, 1100, 5), a + .62, .030, -.4); tine(a + .10, 440.0, .13)
a, b = shot('s_noup'); X.add(woodcreak(.5), a + .02, .10); tine(a + .20, 466.2, .12); [X.add(thump(150), a + .52 + .02 * i, .24, (-.2, .2)[i]) for i in range(2)]; X.add(squeaky(.12, 1500, 6), a + .54, .045); crack(a + .70, .14, 11, .9)
a, b = shot('s_gnome'); low(a + .04, 73.4, .5); crack(a + .10, .18, 13, .9, 0, -.3); crack(a + 1.02, .28, 15, 1.3, 0, -.3); X.add(rub(.16, 240, 1700), a + .86, .26, -.1); X.add(stone(420, .16, 3), a + .99, .30, -.1); X.add(clink(1900, 2), a + 1.01, .10, -.1); M.add(vibes(622.3, 1.0), a + 1.04, .16); M.add(vibes(880.0, 1.0), a + 1.10, .13); X.add(pop(620), a + 1.04, .16)
# ---- by day, and by night ----
a, b = shot('s_day'); [M.add(strum(UKE[h], .8, d_, .014), a + dt, .30, -.2) for h, dt, d_ in (('C', .04, True), ('C', .40, False), ('F', .58, True), ('C', .94, True), ('G7', 1.20, False))]; [X.add(reverb(chirps(i + 3, 3500 + 200 * i, 5), .8, .2, 6500, .10, 44), a + .08 + .7 * i, .07, (-.5, .5)[i]) for i in range(2)]; X.add(cut(under(blow(1.6, 5, 60, 700, .8)), b - a, .05, .1), a, .10, .5)
a, b = shot('s_night'); X.add(clunk(120, .7), a + .02, .30); X.add(under(doorslam(.6), 900), a + .02, .26); X.add(cut(crickets(1.4, 8), b - a, .15, .1), a, .09); [X.add(plip(1500), a + .26 + .34 * i, .08, -.3) for i in range(2)]; M.add(pluck(220.0, .5), a + .42, .20, .2); M.add(pluck(293.7, .6), a + .50, .18, .2)
a, b = shot('s_nobody'); X.add(lampsout25(9, .17), a + .10, .16); y = pass_by(b - a + .3, 60, 420, 3); X.add(cut(y, b - a + .2, .1, .15), a, .42); pad_(a, b, (55.0, 58.3), .30, 300, .3, .1); crack(call.at(16) + .10, .40, 17, 1.6)
a, b = shot('s_dark'); X.add(cut(reverb(heartbeat(1.0, 3), .5, .12, 600, .2), .8), a + .16, .30); w_ = (we(call, 21) + .02, we(call, 24) + .02); crack(call.at(21) - .02, .20, 19, .9); crack(call.at(24) + .02, .20, 21, 1.4); [X.add(plip(1250 + 200 * i), t_, .08, p) for i, (t_, p) in enumerate(((w_[0], -.2), (w_[0] + .05, .2)))]; pad_(a, b, (73.4, 77.8, 110.0), .18, 340, .3, .1)
a, b = shot('s_title'); X.add(boom(1.8, 40), a + .06, .34); crack(a, .20, 23, 1.6, .7); [tine(a + .08 + .13 * i, f, .16) for i, f in enumerate((293.7, 349.2, 440.0, 587.3))]; pad_(a, b, Dm, .20, 460, .05, .3)
# ---- left, right ----
def pulse(t0, t1, f, gap=.41, g=.34): [low(t0 + gap * i, f * (1, 1, 1.0595, 1)[i % 4], g) for i in range(int((t1 - t0) / gap))]
def felt(t, f, g=.05): X.add(squeaky(.20, f, int(f) % 9 + 1), t, g); X.add(rub(.20, 1500, 5200), t, g * .9)
def arrow_(t, up): X.add(pop(420 if up else 330), t, .16, .3 if up else -.3); X.add(whoosh(.18), t - .02, .12, .3 if up else -.3)
a, b = shot('s_flash1'); X.add(zap(.22, 3), a + .04, .05); crack(a + .05, .22, 25, 1.4, .3); [felt(a + .36 + .25 * i, 1900 + 130 * i) for i in range(4)]; arrow_(left.at(4) - .70, False); cross(left.at(4) - .02, .15); pulse(a + .05, b, 73.4)
a, b = shot('s_flash2'); X.add(zap(.22, 4), a + .04, .06); crack(a + .05, .36, 27, 1.7, .15); arrow_(left.at(9) - .70, True); cross(left.at(9) - .02, .15); pulse(a + .05, b, 77.8); X.add(dishes(.5, 8, 3), a + .10, .05)
a, b = shot('s_good'); [M.add(strum(UKE[h], .8, d_, .012), a + dt, .34, -.15) for h, dt, d_ in (('C', .04, True), ('F', .30, True), ('C', .56, True))]; ok(a + .12, .07, 1568.0)
a, b = shot('s_no'); X.add(blow(.8, 7, 60, 2200, .12), a + .02, .34); crack(a + .02, .44, 29, 1.8); [M.add(tuba(f, .42), a + .03, .30) for f in (73.4, 77.8)]; X.add(dishes(.5, 14, 5), a + .06, .09)
a, b = shot('s_three'); [(X.add(thump(130 - 32 * i), a + q + .02, .26 + .10 * i), X.add(under(blow(.6, 3 + i, 60, 700 + 500 * i, .06 + .05 * i), 600 + 600 * i), a + q + .03, .16 + .11 * i), M.add(vibes(f, 1.2), a + q + .02, .15)) for i, (q, f) in enumerate(((.02, 293.7), (.36, 311.1), (.72, 415.3)))]; pad_(a, shot('s_sight')[1], (73.4, 110.0, 155.6), .16, 420, .2, .1)
a, b = shot('s_sight'); t_ = 0.0; gap = .26
while a + t_ < no.at(12) - .04: (X.add(thump(104), a + .04 + t_, .20 + .22 * t_ / (b - a)), X.add(tick(1250), a + .04 + t_, .05 + .05 * t_ / (b - a))); t_ += gap; gap = max(.065, gap * .84)
X.add(cut(windsing25([(196, .1), (220, .7), (330, .9)], 90, .5, 5, 1.6), b - a, .2, .30), a, .20); X.add(thump(70), b - .06, .40)
# ---- where one goes ----
a, b = shot('s_away'); crack(a + .12, .24, 31, 1.2); X.add(cut(chain(.6, 4, 16), .5), a + .02, .04, -.4); X.add(gasp(.24, 5), a + .06, .10); X.add(dishes(.4, 9, 7), a + .03, .05, -.4); [X.add(steps(1, .2, 700)[:int(.2 * SR)], a + .30 + .165 * i, .26, -.1 + .1 * i) for i in range(8)]; X.add(whoosh(.5), a + .30, .18, .3); [low(a + .03 + .205 * i, f, .34) for i, f in enumerate((146.8, 138.6, 130.8, 123.5, 116.5, 110.0, 103.8, 98.0))]
a, b = shot('s_low'); t8 = room.at(8); k_ = 9; [(X.add(floorboard(.30, .8), a + .10 + (t8 - a - .25) * i / k_, .20, .3 - .06 * i), M.add(pluck(f, .35, 2200), a + .10 + (t8 - a - .25) * i / k_, .24, .3 - .06 * i)) for i, f in enumerate((587.3, 523.3, 466.2, 440.0, 392.0, 349.2, 329.6, 293.7, 261.6))]; X.add(creak(.34, 420, 610, 3), t8 + .06, .07, .1); X.add(under(doorslam(.6), 1500), t8 + .44, .26, .1); low(t8 + .44, 73.4, .5); crack(a + 1.50, .16, 33, .9, .6)
a, b = shot('s_helmet'); q = room.at(11); X.add(thump(210), q + .07, .36); X.add(clink(1500, 3), q + .08, .10); X.add(buckle(509, .7), q + .20, .16); X.add(boing(330, .22), q + .09, .045); q = room.at(12); [X.add(poof(.18), q + .16 + .05 * i, .20, (-.2, .2)[i]) for i in range(2)]; low(a + .03, 73.4, .4); X.add(breath_in(.4), room.at(14) + .22, .05); pad_(a, b, (73.4, 110.0, 116.5), .15, 340, .2, .1)
# ---- here it comes ----
a, b = shot('s_train'); d = shot('s_left')[0] + .9 - a; y = ftrain25(d); e = np.interp(np.arange(len(y)) / SR, [0, .4, b - a - .15, d], [.35, .85, 1.0, 0]); X.add(y * e, a, .62); [X.add(dishes(.5, 7, 11 + i), a + .12 + .42 * i, .05, (-.4, .4)[i % 2]) for i in range(4)]; X.add(chain(1.2, 6, 26), a + .1, .035, .5); pad_(a, b + .5, (55.0, 58.3, 82.4), .26, 380, .8, .5)
def fall_(t0, t1, p): X.add(pan_(cut(windsing25([(330, .05), (300, (t1 - t0) * .5), (92, (t1 - t0) * .5 + .05)], 70, .35, 6, 1.0), t1 - t0, .25, .02), p), t0, .55)
def foot_(t, p, seed, g=.95): X.add(pan_(giantstep25(2.2, seed), p), t, g); X.add(dishes(.9, 26, seed + 2, .9), t + .05, .10, -p); X.add(pan_(under(blow(1.0, seed + 5, 40, 900, .16), 900), p), t, .40)
a, b = shot('s_left'); fall_(train.at(10) - .55, E.BOOM1, -.5); foot_(E.BOOM1, -.35, 3)
a, b = shot('s_jolt1'); X.add(toy_squeak(), a + .04, .13, .4); X.add(rings(.3, 9, 5), a + .02, .10, .3)
a, b = shot('s_right'); fall_(train.at(16) - .50, E.BOOM2, .5); foot_(E.BOOM2, .35, 5, .88)
a, b = shot('s_jolt2'); X.add(toy_squeak(), a + .02, .13, .4); X.add(poof(.2), a + .24, .22, .4)
a, b = shot('s_fine'); X.add(drip(1250), a + .55, .09, .4); ok(train.at(22), .16); X.add(drip(1400), a + 1.30, .07, -.4); pad_(a, b + .4, (73.4, 146.8), .10, 300, .5, .5)
# ---- somebody looks for something ----
hm = lambda notes, beat, nm='hm': reverb(hummed('ep25', notes, beat, 1.0, 'am_onyx', 'Hmmm.', nm), 2.4, .65, 1500, .55, 33)
a, b = shot('s_stripes'); [X.add(knock(620 + 34 * i, .05), a + .34 + .072 * i, .07, -.2) for i in range(13)]; pad_(a, shot('s_found')[1], (146.8, 220.0, 329.6), .085, 900, 1.2, .4); X.add(breath_in(.4), a + .10, .04); M.add(glass(880.0, 1.6), a + .9, .05); M.add(glass(1174.7, 1.6), a + 1.1, .04)
a, b = shot('s_beam'); T5 = (.10, .50, .90, 1.26, 1.60); [(tine(a + q, f, .30, p), X.add(whoosh(.16), a + q - .10, .05, p)) for q, f, p in zip(T5, (587.3, 440.0, 523.3, 440.0, 466.2), (.35, .3, 0, -.3, -.35))]; X.add(cut(hm([(f / 4, d) for f, d in zip((587.3, 440.0, 523.3, 440.0, 466.2), (.40, .40, .36, .34, .50))], 1.0, 'hm1'), 2.6, .05, .5), a + T5[0], .20)
a, b = shot('s_taken'); tine(a + .06, 440.0, .26, -.2); tine(a + .40, 392.0, .20, -.1); tine(a + .72, 440.0, .24); X.add(clink(1700, 5), a + .20, .07, -.2); X.add(shimmer([880.0 * 2 ** (i / 7) for i in range(9)], .065, .9), a + .16, .055, -.1); X.add(cut(windsing25([(220, .2), (660, .7)], 40, .4, 8, .5), .85, .1, .1), a + .1, .10, -.1)
a, b = shot('s_found'); X.add(cut(reverb(heartbeat(1.2, 5), .5, .12, 600, .2), .8), a + .02, .38); [X.add(under(flaps(2, .05, 420), 900), a + q - .05, .28) for q in (.34, .60)]; [X.add(plip(q_), a + q, .07) for q, q_ in ((.36, 520), (.62, 620))]
# ---- not yet ----
a, b = shot('s_stop'); q = siren_.at(2); y = stormsiren25(1.28, down=1.0, far=.10, phase=2.1 * a); X.add(cut(y, 1.30, .03, .10), a, .28); X.add(poof(.5), q - .02, .22, .2); X.add(shh25(.85), q + .22, .13, .2); X.add(pan_(windsing25([(300, .3), (210, .5)], 60, .3, 9, .8), .3), a + .05, .16)
a, b = shot('s_clear'); X.add(floorboard(.36, 1), a + .06, .14, -.2); q = siren_.at(6); X.add(click(900), q - .10, .28, .3); cross(q - .02, .15); X.add(whoosh(.2, False), q + .22, .12); low(a + .04, 73.4, .34)
a, b = shot('s_stay'); [X.add(tick(1500 if i % 2 else 1900), a + (b - a) * (i / 16) ** .8, .07, .2) for i in range(17)]; M.add(lull25(.17, 8, 13, 'mbox', ring=1.2), a + .06, .15); X.add(snore(.9), a + .62, .045, .4); 
# ---- 6:52 ----
a, b = shot('s_sun'); q = sun.at(1); M.add(lull25(.33, 0, 8, 'epiano', True, comp=.55), q - .02, .24); M.add(lull25(.33, 0, 8, 'mbox', True), q - .02, .085); [X.add(reverb(chirps(i + 5, 3300 + 190 * i, 5), .9, .2, 6500, .12, 44), a + .2 + .85 * i, .065, (-.6, .5, -.2)[i]) for i in range(3)]; X.add(reverse_swell(ding(1568.0), .8), q + .25, .035); pad_(q, shot('s_circles')[0], D_, .13, 820, .5, .4)
a, b = shot('s_houses'); [ok(a + .14 + .22 * i, .085, 1174.7 * 2 ** (s_ / 12)) for i, s_ in enumerate((0, 2, 4, 5, 7, 9)) if a + .14 + .22 * i < b - .1]; X.add(reverb(chirps(9, 3700, 6), .9, .2, 6500, .12, 44), a + 1.0, .06, .5)
a, b = shot('s_circles'); X.add(whoosh(1.0), a + .20, .20); [M.add(vibes(f, 1.4), a + .04 + .26 * i, .13, -.2 + .1 * i) for i, f in enumerate((293.7, 415.3, 349.2, 493.9, 587.3))]; [felt(t_ + .02, f_, .06) for t_, f_ in ((sun.at(18), 1500), (sun.at(18) + .22, 1750))]; pad_(a, shot('s_each')[1], (73.4, 146.8, 207.7), .15, 560, .4, .3)
a, b = shot('s_each'); [(X.add(pan_(under(giantstep25(1.2, 7 + i), 260), p), t_, .42), M.add(vibes(f, 1.2), t_, .15, p)) for i, (t_, p, f) in enumerate(((sun.at(22) + .04, -.5, 293.7), (sun.at(25), .5, 311.1)))]; X.add(crunch(.12), a + .30, .10, -.2); X.add(crunch(.12), sun.at(25) - .06, .10, .2)
# ---- one step ----
a, b = shot('s_not'); crack(a, .42, 35, 1.8); crack(a + .72, .20, 37, 1.2, 0, .3); crack(a + 1.40, .28, 39, 1.2); pad_(a, b, (55.0, 82.4, 110.0, 116.5), .30, 700, 1.6, .06); y = reverse_swell(boom(1.2, 48), 1.1); X.add(y, b - len(y) / SR, .10); [X.add(squeaky(.16, 1100, 8), a + .3, .02, -.3)]
a, b = shot('s_step'); T_ = [0, .24, .46, .66, .84, 1.00, 1.15, 1.29, 1.42]; [(X.add(pan_(under(giantstep25(1.0, 3 + i % 4, .7), 420 + 500 * .8 ** i), (-.45, .45)[i % 2]), a + .10 + q, .62 * .82 ** i), low(a + .10 + q, (73.4, 110.0)[i % 2], .42 * .92 ** i)) for i, q in enumerate(T_) if a + .1 + q < b + .15]
a, b = shot('s_up'); [X.add(reverb(chirps(i + 12, 3400 + 150 * i, 4), .9, .2, 6500, .12, 44), a + .15 + .8 * i, .05, (-.5, .5)[i]) for i in range(2)]; q = end.at(3); X.add(slide_whistle(392, 587, .22), q - .16, .035); X.add(whoosh(.26), q - .14, .12); tine(q + .12, 587.3, .12); tine(a + .10, 440.0, .10); pad_(a, b, (146.8, 220.0), .10, 700, .4, .2)
a, b = shot('s_moon'); q = end.at(7) - .26; [X.add(plip(f_), q + dt, .17, p) for f_, dt, p in ((760, 0, -.2), (820, .05, .2))]; X.add(shimmer((587.3, 740.0, 880.0, 1174.7, 1480.0), .05, 1.4), q, .085); [X.add(pop(500), end.at(7) + dt, .07) for dt in (.18, .27)]; pad_(a, E.TOTAL, D_, .16, 900, .3, .25)
a, b = shot('s_last'); X.add(cut(hm(((98.0, .34), (146.8, .80)), 1.0, 'hm2'), 1.7, .02, .4), a + .16, .46); k = lull25(.29, 12, 16, 'epiano', True, comp=.5); M.add(k, a + .30, .26); M.add(lull25(.29, 12, 16, 'mbox', True), a + .30, .15); [X.add(poof(.4), a + .02, .16)]; crack(b - .11, .40, 3, 1.0)
clear_words(E, V, M, X, B, more={k: 9.5 for k, _, _ in E.PLAN} | {'hook': 12, 'title': 10, 'call': 11, 'left': 11, 'train': 11, 'light': 11, 'one': 12, 'end': 12}); shot_levels(E, V, M, X, B); mixdown(E, 'ep25', V, M, X, B)
