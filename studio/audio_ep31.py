from sound_ridge import *
import ep31 as E
# The tune is the wait: a guitar plays sixteen steps, and the sixteenth is home. Every thunder cuts it off, each time a little later, and at 2:31 it is cut off exactly where the last note should come. The light has played these last three notes before. At zero they come, and the morning plays the whole tune, with a mouth organ.
# The rain is outside until the windows are up. From then on everything outside is dull, thunder too.
TOT = E.TOTAL; n = int(TOT * SR)
class PeakMix(Mix):
    """Everything is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = Mix(TOT), PeakMix(TOT), PeakMix(TOT), Mix(TOT); L = E.L; hook, run, sat, title, who, no, car, t1, s1, t2, s2, light, want, s3, calm, open_, call, name, walt, you, end = [L[k] for k, _, _ in E.PLAN]
ROOM['call'] = (1.6, .30, 4200, .12); GAIN['call'] = 1.0; EFFECT['call'] = lambda x: filt(x, 220, 'high') + .4 * filt(x, 2200, 'high'); ROOM['walt'] = (.5, .09, 5000, .05); GAIN['walt'] = 1.06; ROOM['soft'] = ROOM['narrator']; EFFECT['soft'] = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]
def pad_(a, b, notes, g=.17, cut=700, at_=.3, r=.35, det=.005): Mix.add(M, pad(notes, b - a, at_, r, cut, det), a, g)
def level(x, db, d): r = np.sqrt((x[:int(d * SR)] ** 2).mean()) + 1e-9; return 10 ** (db / 20) / .62 / r
def song(t0, t1, db=-30.0, k0=0, k1=16, choke=False, **k):
    """Steps k0 to k1 of the tune from t0 on. choke: it is cut off at t1, otherwise it rings out. db: how loud it is on average in the finished mix."""
    x = ridgetune(k0, k1, **k); m = int((t1 - t0 + (0 if choke else 1.2)) * SR); x = x[:m].copy(); f = min(len(x), int((.018 if choke else 1.0) * SR)); x[-f:] *= np.linspace(1, 0, f)[:, None]; Mix.add(M, x, t0, level(x, db, t1 - t0))
def curve(keys): return np.interp(np.arange(n) / SR, [k[0] for k in keys], [k[1] for k in keys])
def dull(x, k=.30): return (np.stack([filt(x[:, i], 900) for i in (0, 1)], 1) if x.ndim == 2 else filt(x, 900)) * 1.1 + k * x
S0 = lambda k: at(k)[0]; S1 = lambda k: at(k)[1]
# ---- rain, outside and inside ----
W0, W1 = car.at(3) - .05, car.at(3) + .62; RO, RI = rainfall(TOT + .1)[:n], rain_in(TOT + .1)[:n]
B.b += RO * curve([(0, 0), (S0('s_title'), 0), (S0('s_title') + .5, .45), (S0('s_alone') - .01, .60), (S0('s_alone') + .02, 0), (S1('s_alone') - .02, 0), (S1('s_alone'), .55), (S0('s_tree'), .7), (S0('s_noplace'), .9), (W0, .95), (W1, 0), (B1_ := E.B1, 0), (B1_ + .01, .8), (S1('s_boom1') - .01, .7), (S1('s_boom1'), 0), (TOT, 0)])[:, None] * .20
B.b += RI * curve([(0, 0), (W0, 0), (W1, .95), (S0('s_thirty'), .7), (S0('s_nineteen'), .8), (E.B1 - .3, .40), (E.B1, 0), (S0('s_back1') - .01, 0), (S0('s_back1'), .75), (S0('s_eleven'), .8), (E.B2 - .1, .38), (E.B2 + .1, .85), (S0('s_again'), .9), (S1('s_again') - .01, .9), (S0('s_2am'), .38), (S0('s_light'), .24), (S0('s_go'), .32), (E.B3 - .05, .26), (E.B3 + .1, .8), (S0('s_calm'), .62), (S0('s_calm') + 1.3, .10), (S0('s_count') + .4, 0), (TOT, 0)])[:, None] * .17
r_ = np.random.default_rng(3); rm = np.stack([filt(r_.normal(0, 1, n), [90, 620], 'band') for _ in (0, 1)], 1); B.b += rm / rm.std() * .0032 * curve([(0, .8), (S1('s_off'), .8), (S0('s_title'), 0), (W1, 1), (S0('s_door'), .9), (S0('s_door') + .4, .3), (TOT, .3)])[:, None]
w = norm(st2(doorwind(TOT, 14))[:n]); B.b += w * curve([(0, 0), (S0('s_door') + .1, 0), (S0('s_door') + .7, .22), (open_.at(5), .20), (open_.at(7), .06), (S0('s_call'), .06), (S0('s_name'), .20), (TOT, .20)])[:, None] * .30
cr = crickets(4.0, 4, 4); cr = cr / np.abs(cr).max(); k_ = int((S0('s_calm') + .5) * SR); m_ = min(len(cr), int(2.6 * SR)); B.b[k_:k_ + m_] += cr[:m_] * np.interp(np.arange(m_) / SR, [0, .6, 1.8, 2.6], [0, .020, .016, 0])[:, None]
# ---- no wind ----
a, b = at('s_hair'); X.add(fwump(), a + .09, .52); X.add(stelmo(S1('s_nowind') - .30), .32, .060); M.add(guitar(82.41, 2.0, 3, .5), a + .10, .40); M.add(guitar(123.47, 1.8, 4, .5), a + .11, .22); X.add(flick(300), a + .16, .05); X.add(gasp(.28, 5, .12), hook.at(3) - .30, .04)
a, b = at('s_nowind'); X.add(slide_whistle(420, 860, .30), a + .16, .040, .2); X.add(cork(), a + .18, .12, .2); M.add(glass(G5_, 2.6), hook.at(11) + .02, .08, .3); M.add(guitar(329.63, 1.6, 5, .3), hook.at(10) - .02, .14, .3)
a, b = at('s_above'); [X.add(thunder(1.9, 726 + 2 * i, .10, .8), a + q + .02, g, p) for i, (q, g, p) in enumerate(((.42, .20, -.5), (1.04, .26, .5), (1.52, .30, -.2), (1.86, .30, .2)))]; X.add(stelmo(S1('s_strike') - 1.20 - a + .02, 8, 70) * np.linspace(.35, 1, int((S1('s_strike') - 1.20 - a + .02) * SR)), a, .15); pad_(a, S1('s_off'), (82.41, 116.54, 174.61), .20, 520, 1.2, .02, .008)
a, b = at('s_here'); [M.add(guitar(f, .30, i, .35 + .05 * i), a + .02 + .088 * i, .13 + .018 * i, -.2 + .05 * i) for i, f in enumerate((329.63, 349.23) * 4)]; X.add(flick(520), a + .37, .07, -.3); X.add(flick(600, 2), a + .40, .06, .3)
a, b = at('s_off'); X.add(whoosh(.40), a + .18, .22, .1); X.add(under(rub(.20, 300, 2600), 3000), a + .19, .16); X.add(whoosh(.40), a + .32, .20, -.3); X.add(gallop(.42, 3.4), a + .34, .20, .2); [M.add(guitar(f, .4, i, .55), a + .20 + .09 * i, .24, .1) for i, f in enumerate((82.41, 98.0, 110.0, 123.47, 146.83, 164.81, 196.0, 220.0, 233.08, 246.94, 261.63)) if a + .2 + .09 * i < b - .04]
# ---- the strike ----
a, b = at('s_strike'); Mix.add(X, cutoff(strike31(3.4, 726, 1.0), .75, .26, .06), a, .74); [X.add(knock(300 + 50 * (i % 4), .06), a + .42 + .085 * i * (1 + .05 * i), .10 - .008 * i, -.6 + .15 * i) for i in range(9)]; X.add(sizzle(1.6), a + .30, .10, .3); X.add(sizzle(1.4), S0('s_sat'), .055)
a, b = at('s_sat'); M.add(guitar(82.41, 1.6, 2, .4), sat.at(3) + .02, .34); M.add(guitar(233.08, 1.4, 3, .4), sat.at(3) + .03, .16); X.add(pop(300), sat.at(2) - .02, .09, -.3); X.add(pop(260), sat.at(2) + .16, .09, .3)
a, b = at('s_title'); X.add(boom(1.8, 42), a + .02, .42); X.add(whoosh(.22), a - .14, .10); M.add(strum((82.41, 123.47, 164.81, 196.0, 246.94, 329.63), .014, 1.9), a + .04, .55); X.add(cutoff(thunder(2.4, 728, .3), .3, .35, .08), a + .66, .30, .4)
def chase_(t0, t1, k0=0, db=-30.0, **k): c_ = chase31(k0, k0 + int((t1 - t0) / .125 + .6), .125, **k); m = int((t1 - t0 + .05) * SR); c_ = c_[:m].copy(); f = int(.05 * SR); c_[-f:] *= np.linspace(1, 0, f)[:, None]; Mix.add(M, c_, t0, level(c_, db, t1 - t0))
chase_(S0('s_title') + .30, S0('s_alone') - .02, 0, -30); X.add(gallop(S0('s_alone') - S0('s_title') - .1, 2.9, 3), S0('s_title') + .1, .085); X.add(panting(1.2, 4.6, 2), S0('s_dog') + .1, .060, .4)
# ---- who he is ----
a, b = at('s_alone'); X.add(shutter(), a, .20); [M.add(guitar(f, 1.6, i, .32), a + .12 + .20 * i, .24, -.2 + .1 * i) for i, f in enumerate((G3_, D4_, G4_, B4s, D5_)) if a + .12 + .2 * i < b - .1]; X.add(chirps(4, 3300), a + .3, .022, .5)
a, b = at('s_tag'); chase_(a + .02, who.at(15) - .04, 0, -31, stab=0); q1, q2, q3 = who.at(11) - .05, who.at(14) + .20, who.at(18); [X.add(jingle(.35, 5 + i), t_, g, .1) for i, (t_, g) in enumerate(((a + .04, .10), (q1 + .02, .12), (q2 + .02, .12)))]; [X.add(clink(2300 + 300 * i, i), t_ + .10, .06, .2) for i, t_ in enumerate((q1, q2))]; X.add(shimmer((783.99, 987.77, 1174.7, 1568.0), .045, 1.2), we(who, 18) + .01, .10)
# ---- not there ----
for k, i, c0 in (('s_tree', 3, 0), ('s_rocks', 7, 10)): a, b = at(k); q = no.at(i) + .06; X.add(buzz(), q + .02, .22); X.add(stamp_(), q + .02, .40)
chase_(S0('s_tree') + .02, S0('s_car'), 0, -30); X.add(gallop(S0('s_car') - S0('s_tree'), 2.9, 5), S0('s_tree'), .07, -.2)
a, b = at('s_noplace'); [X.add(cutoff(strike31(1.7, 726 + 2 * (i % 2), .7), .20, .22, .08), a + q, g, p) for i, (q, g, p) in enumerate(((.16, .34, -.7), (.62, .46, .3), (1.10, .34, -.8), (1.36, .36, -.1)))]
a, b = at('s_car'); X.add(whoosh(.34), a + .02, .18, -.5); X.add(under(thump(70), 500), a + .33, .40, -.2); X.add(whoosh(.32), a + .22, .16, -.5); X.add(under(thump(62), 500), a + .53, .42, -.1); X.add(doorslam(.8), a + .63, .52); X.add(ding(1174.7), a + .66, .16, .4); X.add(ding(1568.0), a + .74, .14, .4); M.add(strum((98.0, 146.83, 196.0, 293.66), .012, 1.0), a + .66, .34)
X.add(winmotor(.62), W0 + .02, .13, -.1); X.add(flick(260), W0 + .30, .05, -.4); X.add(under(thump(110), 700), W1 + .02, .14)
# ---- one rule ----
a, b = at('s_rule'); X.add(pop(620), car.at(8) - .04, .16, .1); Mix.add(X, cutoff(dull(strike31(3.0, 726, .7)), .25, .22, .10), E.T0, .44); X.add(rustle(.3, 9), E.T0 + .03, .06, -.3); [X.add(blip(700 + 300 * i, .06), E.T0 + .46 + .07 * i, .09) for i in range(2)]; pad_(E.T0 + .5, S0('s_nineteen'), (82.41, 123.47, 185.0), .13, 480, .5, .3)
a, b = at('s_thirty'); [X.add(tick(1500 if i % 2 else 1900), a + .10 + .5 * i, .075, .1 * (-1) ** i) for i in range(5) if a + .1 + .5 * i < b]; M.add(guitar(82.41, 1.6, 7, .3), a + .02, .26); M.add(guitar(82.41, 1.6, 8, .3), car.at(19) - .02, .26)
def count(t0, t1, k, g=.055): [X.add(tick(1700 + 14 * i), t0 + (t1 - t0) * i / k, g, .15 * (-1) ** i) for i in range(k)]
def back(t, d=.34, g=.20): X.add(rewind(ridgetune(0, 12, .10).mean(1), d, 3.0), t, g); X.add(sweep(300, 1200, d) * adsr(d, .02, .05), t, .022)
def bang(t, g=.6, d=3.0, near=1.0, inside=False, hold=.38, rel=.20): x = cutoff(strike31(d, 726, near), hold, rel, .04); Mix.add(X, dull(x, .42) if inside else x, t, g)
# ---- the wait, three times ----
a, b = at('s_nineteen'); count(car.t1 + .25, t1.t0, 11); song(a + .06, E.B1, -28.5, 0, 14, True, e=.172, comp=.25); X.add(tailthump(4, .24), t1.at(1), .07, -.4); bang(E.B1, .56); back(s1.t0 - .02)
a, b = at('s_back1'); X.add(dogwhine(.70), s1.at(1) + .22, .075, -.5)
a, b = at('s_eleven'); T2 = s1.t1 + .10; count(s1.t1 + .05, t2.t0, 19, .045); song(T2 + .02, E.B2, -28.0, 0, 16, True, e=(E.B2 - T2) / 13.2, comp=.4); bang(E.B2, .56, inside=True); back(s2.t0 - .02, .22, .16)
a, b = at('s_back2'); X.add(cavedrip(1400, .3, 1.0), a + .42, .06, .2); X.add(blip(520), s2.at(1) + .12, .05, -.2)
a, b = at('s_again'); FK = (0, 4, 8)
for i, (q, *_r) in enumerate(E.AG):
    X.add(whoosh(.14), a + q - .04, .10, (-.5, .5)[i % 2]); [M.add(guitar((D4_, G4_, B4s)[j], .5, j + i, .5), a + q + .02 + .066 * j, .26) for j in range(3)]; x = cutoff(dull(strike31(1.1 if i < 2 else 2.0, 726 + 2 * (i % 2), .8), .40), .22, .14, .04); m = int((.24 if i < 2 else 2.0) * SR); x = x[:m].copy(); f = int(.02 * SR); x[-f:] *= np.linspace(1, 0, f); Mix.add(X, x, a + q + .19, .40 + .03 * i); X.add(blip(900, .05), a + q + .31, .05)
# ---- two in the morning ----
a, b = at('s_2am'); TD = a + .30; ED = (E.B3 - TD) / 16; song(TD, E.B3, -31.5, 0, 16, True, e=ED, low=.8, wet=.30); pad_(a, E.B3 - .02, (98.0, 146.83, 196.0), .075, 420, .8, .02); [X.add(snoring(.52, 2 + i, 118.0), a + .35 + 1.15 * i, .040, .4) for i in range(2)]; X.add(jingle(.3, 8), light.at(3) + .05, .025, -.4)
a, b = at('s_light'); y = lighttune(.40, 'glass', 2.0, g=1.0, notes=LIGHT[:3]); y = y[:int(2.6 * SR)].copy(); y[-int(1.0 * SR):] *= np.linspace(1, 0, int(1.0 * SR))[:, None]; M.add(y, light.at(7) - .02, .24, .3); X.add(flick(320), a + .10, .035, .4)
a, b = at('s_go'); X.add(under(thump(120), 900), a + .14, .26, -.4); X.add(rub(.20, 400, 3200), a + .16, .06, -.4); X.add(dogwhine(.62, 900), a + .30, .070, -.4); q = want.at(4) - .10; X.add(whoosh(.18), q, .09, .4); X.add(under(rub(.14, 300, 2000), 2200), q + .10, .06, .4); X.add(clink(1500, 3), q + .30, .10, .3); X.add(woodcreak(.25, 160, 210, 8, .3, 5), q + .30, .05, .3)
a, b = at('s_four'); [X.add(heartbeat(1.0, i, .25), a + .02 + .44 * i, .22) for i in range(2)]; bang(E.B3, .60, 3.2, inside=True, hold=.45); back(s3.t0 - .02, .30, .13)
a, b = at('s_back3'); X.add(animal_breath(.7, True, 3, .3), s3.at(1) + .30, .070, -.2); X.add(rustle(.4, 41, dens=160), s3.at(1) + .25, .045, -.2); M.add(guitar(98.0, 2.0, 11, .25), s3.at(1) + .02, .22); M.add(guitar(146.83, 1.8, 12, .25), s3.at(1) + .22, .16)
# ---- nothing. twenty, ten, zero ----
X.add(thunder(3.2, 726, .05, .95), E.RUM, .13, .5); Z0 = calm.at(7) + .02; TE = E.RUM + .42; EE = (Z0 - TE) / 16; song(TE, Z0, -29.5, 0, 16, False, e=EE, comp=.35, wet=.22); [X.add(ding(f), calm.at(i) - .01, .085, .1) for i, f in ((5, 1174.7), (6, 1318.5))]; count(calm.at(5) + .45, calm.at(6), 9, .03); count(calm.at(6) + .40, Z0, 9, .03)
M.add(strum(), Z0 - .03, .95); M.add(guitar(G4_, 2.4, 77, .5), Z0, .50); X.add(shimmer((783.99, 987.77, 1174.7, 1568.0, 1975.5), .05, 1.7), Z0 + .02, .13); X.add(tailthump(5, .20), Z0 + .16, .15, -.4)
a, b = at('s_door'); q = open_.at(1); X.add(click(900), q - .02, .24); X.add(under(knock(210), 1500), q, .22); X.add(whoosh(.7), q + .02, .08); Q = open_.at(6) - .06
for i, (sd, f, t_, p) in enumerate(((3, 3300, .35, .5), (7, 3900, .62, -.6), (4, 3000, 1.05, -.2), (8, 4200, 1.30, .6), (2, 3500, 1.62, -.5))):
    if q + t_ < Q - .2: y = chirps(sd, f); m = int(min(len(y), (Q - q - t_) * SR)); y = y[:m].copy(); fz = min(m, int(.03 * SR)); y[-fz:] *= np.linspace(1, 0, fz); X.add(y, q + t_, .050, p)
a, b = at('s_more'); X.add(rustle(.35, 51, 1500, 5200, 260), a + .10, .07); X.add(heartbeat(.95, 4, .2), open_.t1 + .04, .12)
# ---- Thunder ----
y = vox['call']; [X.add(filt(y, c_), call.t0 + t_, g, p) for t_, g, p, c_ in ((.80, .15, -.6, 1500), (1.42, .05, .6, 900))]
a, b = at('s_name'); X.add(flick(420), a + .03, .16, -.4); X.add(flick(520, 2), a + .10, .16, -.1); [X.add(reverb(bark(seed=3), .7, .15, 5200, .18), name.t1 + t_, g, -.3) for t_, g in ((-.02, .24), (.30, .22))]; X.add(panting(.5, 5.0, 4), name.at(1) + .1, .04, -.4); X.add(whoosh(.3), b - .24, .10, -.3); M.add(guitar(98.0, 1.2, 21, .4), a + .02, .22)
F0 = S0('s_reunion') + .02; FE = end.t1 + .42; EF = (FE - F0) / 48; a, b = at('s_reunion'); q = a + (b - a) * .52; X.add(gallop(.50, 3.6, 7), a + .02, .20, -.3); X.add(panting(.5, 5.0, 5), a + .05, .05, -.3); X.add(under(thump(66), 500), q + .02, .34); X.add(poof(.5), q + .03, .14); X.add(jingle(.35, 6), q + .04, .10); X.add(rustle(.5, 61, 1500, 5200, 260), q + .06, .05); X.add(bark(seed=5, f0=262), q + .34, .11)
# the whole tune, three times: guitar, a quieter middle, everybody
song(F0, F0 + 16 * EF, -29.5, 0, 16, False, e=EF, comp=.55, brush=.7); song(F0 + 16 * EF, F0 + 32 * EF, -31.5, 16, 32, False, e=EF, form=(0, 1), comp=.22, reed_=.45); song(F0 + 32 * EF, FE, -28.5, 0, 16, False, e=EF, comp=.60, reed_=.80, brush=.9); M.add(strum((98.0, 146.83, 196.0, 246.94, 293.66, 392.0), .030, 2.2), FE, .72); Mix.add(M, filt(reed(G4_, .55), 2600), FE + .01, .045)
a, b = at('s_walt'); X.add(panting(b - a, 4.2, 6), a, .035, .4); [X.add(chirps(sd, f), a + t_, .028, p) for sd, f, t_, p in ((5, 3400, .3, -.6), (9, 3900, 1.2, .6))]
a, b = at('s_said'); [X.add(under(thump(96), 700), a + .85 + .36 * i, .060 - .010 * i, .1 + .2 * i) for i in range(4)]; X.add(chirps(3, 3100), a + .1, .022, .6)
a, b = at('s_you'); y = lighttune(.36, 'glass', 2.0, g=1.0, notes=LIGHT[:3]); y = y[:int(2.3 * SR)].copy(); y[-int(.9 * SR):] *= np.linspace(1, 0, int(.9 * SR))[:, None]; M.add(y, you.at(3) + .02, .22, .4)
a, b = at('s_set'); q1 = end.at(0) + .06; [X.add(blip(620 + 60 * i, .05), q1 + .07 * i, .055, .1) for i in range(6)]; X.add(ding(1174.7), q1 + .46, .06, .1); X.add(clink(2600, 4), a + .06, .06, -.5); X.add(clink(3000, 6), end.at(7) + .1, .05, .5); X.add(tick(1700), end.at(5) + .3, .04)
a, b = at('s_last'); X.add(tailthump(5, .2417), a + .14, .10); q = end.t1 + .12; X.add(filt(white(.26), [900, 5200], 'band') * adsr(.26, .10, .06), q, .055, -.4); X.add(breath_out(.7), q + .46, .060, -.4); X.add(chirps(4, 3500), a + .6, .024, .6)
for q in (X, M, B): q.b[-int(.012 * SR):] *= np.linspace(1, 0, int(.012 * SR))[:, None]
clear_words(E, V, M, X, B, more={'hook': 10, 'run': 9.5, 'who': 9, 'no': 9.5, 'car': 9.5, 't1': 9.5, 's1': 10, 't2': 10, 's2': 10, 'light': 9.5, 'want': 9.5, 'calm': 9.5, 'open': 10, 'call': 9, 'name': 9.5, 'walt': 10.5, 'you': 10, 'end': 9.5}); shot_levels(E, V, M, X, B); mixdown(E, 'ep31', V, M, X, B)
