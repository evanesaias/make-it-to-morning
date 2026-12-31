from sound_frog import *
from sound_tent import blizzard
from sound_eye import wah
from sound_bees import onebee42
import ep52 as E
# Kyle's teeth are the shaker of the tune. They shut eleven times a second in the picture, and four of them are one beat of everything that plays here. When he stops shivering, the beat is missing, and the tune goes on without it until it freezes itself, two notes before its end. In April the teeth come back, and the tune gets its last note.
R0 = lambda x: x + .40 * filt(x, 3000, 'high') - .15 * filt(x, 170)
SMALL = (.35, .07, 5200, .05)
for w in ('frog', 'frogask', 'frogcold', 'frogice'): ROOM[w] = SMALL; EFFECT[w] = R0; GAIN[w] = 1.04
def slur(x): x = np.asarray(x); n = len(x); q = np.arange(n) + 210 * np.sin(2 * np.pi * 2.6 * np.arange(n) / SR); y = np.interp(q, np.arange(n), x); return filt(y, 2300) + .30 * filt(y, [250, 900], 'band')
ROOM['kyle'] = (.5, .10, 5000, .06); EFFECT['kyle'] = lambda x: x + .30 * filt(x, 2800, 'high'); GAIN['kyle'] = 1.02; ROOM['kyleslur'] = ROOM['kyle']; EFFECT['kyleslur'] = slur; GAIN['kyleslur'] = 1.02; GAIN['dispatcher'] = .95
K = Kit(E); X, M, B, at, L, song, chord = K.X, K.M, K.B, K.at, E.L, K.song, K.chord; TOT = K.TOT
hook, title, solid, came, grum, k1, fum, k2, ten, friend, wrap, call, worse, once, come, lights, what, april, know, knees, end = [L[k] for k, _, _ in E.PLAN]; we = lambda l, i: l.words[i][2]; S = lambda k: at['s_' + k + '52']; STOP, FREEZE = E.STOP, E.FREEZE
def loop(x): x = two(x); n = int(TOT * SR); f = int(.4 * SR); y = x[:-f].copy(); w = np.linspace(0, 1, f)[:, None]; y[:f] = y[:f] * w + x[-f:] * (1 - w); return y[np.arange(n) % len(y)]
def env(x, pts): t = np.arange(len(x)) / SR; return x * np.interp(t, [q[0] for q in pts], [q[1] for q in pts])[:, None]
def levels(D, z=0.0): out_ = []; [out_.extend(((p, D.get(k[2:-2], z)), (q - .012, D.get(k[2:-2], z)))) for k, (p, q) in at.items()]; return out_
grid = lambda a: np.ceil(a / Q52 - 1e-6) * Q52
def tune(a, b, db, pos=0, **k): p = grid(a); song(tune52(pos, pos + (b - p) / Q52 + .01, **k), p, b, db, cut=True); return p      # on the beat of his teeth, wherever they are
def dg(m, t, g=.10, pan=0.0): X.add(p49(ding(m2(m))), t, g, pan)
def swell(t, g=.10, d=.5, m=74): X.add(two(reverse_swell(ding(m2(m)), d)), max(0, t - d), g, 0)
# ---- the night, the winter, the spring ----
wd = unit(loop(blizzard(11.0, 52, .28))); wd = wd - .5 * np.stack([filt(wd[:, i], 160) for i in (0, 1)], 1); NIGHT_ = dict(teeth=.05, friend=.07, ten=.04, title=.09, shorts=.05, prof=.04, grum=.07, stum=.05, mum=.05, stop=.05, points=.03, light=.06, ruin=.05, wet=.05, dry=.04, hug=.03, never=.04, call=.045, warm=.035, worse=.06, once=.05, come=.07, legs=.10, quack=.07, trees=.10, he=.12)
p, q = S('winter'); B.b += env(wd, levels(NIGHT_)); B.b += env(wd, [(0, 0), (p + .30, 0), (p + 1.2, .22), (p + 1.7, .30), (p + 2.0, .16), (p + 2.6, .28), (p + 3.2, .05), (q, 0), (TOT, 0)])
lf = unit(loop(leaves(6.0, 252, 16))); B.b += env(lf, levels({k: .020 for k in NIGHT_}))
br = Mix(TOT + 1)      # birds, wherever it is spring
for a, b in ((S('thaw')[0], S('thaw')[1]), (p + 3.0, TOT)):
    t = a + .10; i = 0
    while t < b - .3: br.add(chirps(3 + i % 5, 3100 + 330 * (i * 7 % 5), 40 + i), t, .5, (-.6, .5, .1, -.2)[i % 4]); t += (.62, .95, .48, 1.2)[i % 4]; i += 1
br = unit(br.b[:int(TOT * SR)]); B.b += env(br, [(0, .11), (S('know')[0], .11), (S('know')[0] + .2, .16), (S('knees')[0], .16), (S('knees')[0] + .3, .09), (TOT, .08)])
bk = unit(loop(np.asarray(E.__dict__.get('_none', None) or filt(white(7.0), [700, 3600], 'band') * (1 + .5 * np.sin(np.arange(int(7.0 * SR)) / SR * 5.1)) * (1 + .4 * np.sin(np.arange(int(7.0 * SR)) / SR * 1.7 + 1))))); B.b += env(bk, levels(dict(thaw=.012, what=.010, april=.014, mitten=.012, know=.018, knees=.012, end=.008)))      # melt water, far off
# ---- his teeth ----
X.add(teeth52(0, STOP), 0, .95, .2); tune(0, STOP, -24.0, 0, lead=(), comp=.9, gu=0); X.add(two(under(knock(190, .2), 900)), STOP, .16, .2); X.add(breath_out(.8), STOP + .12, .10, .3)
p, q = S('friend'); chord([38, 45, 53], p, q - p, -31.0, 3, .6, trem=8.0, att=.10, rel=.10); X.add(p49(squeaky(.14, 900, 4)), p + .10, .05, .4); X.add(two(heartbeat()), p + .20, .10, 0); X.add(two(heartbeat()), p + .85, .10, 0)
p, q = S('ten'); X.add(guiro52(.20), p + .01, .10, -.2); a = hook.at(14) - .04; X.add(two(whoosh(.16)), a - .14, .07, .2); dg(86, a + .04, .15, .3); dg(93, a + .09, .07, .3); X.add(p49(boing(230, .4)), a + .02, .035, .3)
p, q = S('title'); X.add(boom(1.6, 46), p + .06, .30, 0); M.add(two(bell(m2(50), 3.0)), p + .06, .11, 0); M.add(lighttune(.36, 'glass', 2.0)[:int((title.at(6) - p - .1) * SR)], p + .14, .070, 0); b = title.at(10) - .10; X.add(guiro52(.12), title.at(6) - .16, .07, 0); X.add(two(whoosh(.16)), b - .12, .07, .2); dg(86, b + .04, .14, .2); X.add(p49(boing(230, .4)), b + .02, .035, .2)
# ---- how it does winter ----
p, q = S('solid'); b1, b2 = solid.at(6) + .10, solid.at(8) + .12; tune(p, b2 - .10, -29.5, 0, lead=('marimba',), comp=.7); t = p + .02; e0 = solid.at(2)
while t < b2 - .08: X.add(two(heartbeat()), t, .15, 0); t += .46 + (1.1 - .46) * E.ramp(t, e0, b2)
X.add(needles52(b1 - e0 + .1, 4), e0, .10, 0); [(X.add(two(buzz()), z, .11, x_), X.add(p49(clink(2600 + 500 * i)), z + .04, .12, x_)) for i, (z, x_) in enumerate(((b1 + .02, -.4), (b2 + .02, .4)))]; X.add(p49(glass(m2(98), 1.4)), b2 + .42, .16, 0); X.add(p49(clink(3400)), b2 + .42, .30, 0); X.add(p49(clink(2900)), b2 + .54, .16, .2)
p, q = S('thaw'); a, b = solid.at(13) - .05, solid.at(18) - .10; tune(p, b - .04, -29.0, 32, major=True, comp=.8, lead=('pizz',)); [X.add(p49(plip(820 + 130 * (i * 3 % 5))), a - .2 + .085 * i, .085, (-.5, .5, 0)[i % 3]) for i in range(8)]; X.add(fly52(b + .05 - p), p, .055, .55); X.add(tongue52(), b, .46, .3); X.add(p49(plop_ := pop(300)), b + .52, .10, 0)
# ---- a professional ----
p, q = S('shorts'); a, b, e = came.at(2) + .02, came.at(4) + .06, came.at(5) - .06; X.add(bigstep52(1), a, .55, .3); X.add(bigstep52(2), b, .55, -.3); [X.add(p49(tok_ := woodblock(620 + 90 * (i % 2), .09)), e + .46 + .11 * i, .10, (-.2, .2)[i % 2]) for i in range(5)]; chord([38, 45], p, a - p, -32.0, 5, .5, trem=7.0, att=.05, rel=.02)
p, q = S('prof'); chord([50, 57, 62, 66, 69], p + .02, q - p, -31.0, 7, .7, att=.12, rel=.10); a = came.at(9); [X.add(norm(filt(clap(), 700, 'high')), a + .0 + .2417 * i, .13, 0) for i in range(4) if a + .2417 * i < q - .05]; X.add(guiro52(.16), came.at(7) - .12, .08, -.2)
# ---- grumble, fumble, stumble, mumble ----
G0 = tune(S('grum')[0], fum.at(3) + .28, -28.5, 0, lead=('clar',), gu=.8); [(dg(m, t, .13, -.5), X.add(p49(pop(430)), t - .03, .08, -.5)) for m, t in ((81, grum.at(2) + .32), (83, fum.at(1) + .08))]; X.add(two(steps52(3, .42, 4)), grum.t0 - .05, .035, .3)
p, q = S('fum'); [X.add(p49(np.asarray(zipper(.10, i % 2 == 0))), p + .08 + .17 * i, .10, .2) for i in range(3)]; X.add(p49(np.asarray(keyring(.45, 3, 22))), p + .06, .06, .2)
p, q = S('stum'); a = fum.at(3) + .30; X.add(p49(slide_whistle(900, 260, .32)), a - .32, .07, .2); X.add(bigstep52(3), a, .70, 0); X.add(two(thump(58)), a, .34, 0); X.add(two(leaves(.9, 260, 170)), a + .04, .16, 0); X.add(p49(boing(170, .5)), a + .16, .07, -.6); X.add(quack52(1, 5, 1.3), a + .20, .10, -.6)
p, q = S('mum'); chord([38, 44, 50], p, q - p, -34.0, 9, .5, att=.2, rel=.1); X.add(p49(bubbling(.7, 9, 240, 600, 3)), k2.t0 + .1, .035, .3); t = k2.t0 + 1.10; dg(85, t + .02, .12, -.5); X.add(p49(pop(430)), t, .08, -.5)
p, q = S('stop'); z = ten.at(4) + .10; X.add(teeth52(p, z - p), p, .62, .2); tune(p, z, -26.0, 16, lead=('clar',)); X.add(two(under(knock(190, .2), 900)), z, .16, .2); X.add(breath_out(.6), z + .12, .08, .3)
p, q = S('points'); [(dg(m, ten.at(i) - .04, .15, x_), X.add(p49(pop(420 + 60 * j)), ten.at(i) - .06, .10, x_)) for j, (i, m, x_) in enumerate(((5, 86, -.5), (6, 90, .5), (8, 93, 0)))]; X.add(applause52(1.0, 4, 30), ten.at(8) + .20, .11, 0); chord([50, 57, 62, 66, 69, 74], ten.at(8), q - ten.at(8), -28.0, 11, .8, att=.03, rel=.12)
# ---- and ruins everything ----
p, q = S('light'); a = friend.at(3) + .04; X.add(bigstep52(4), a, .50, .4); X.add(p49(clank(430, .6)), a + .12, .04, .6); LT = Mix(q - p + 2.5); tt = .0
for f, bt in LIGHT[:4]: LT.add(glass(f * 2, 2.2), tt, .8, 0); LT.add(norm(epiano(f, 2.0)), tt, .3, 0); tt += bt * .42
song(reverb(LT.b, 2.0, .6, 5200, .4, 23), p + .10, S('ruin')[0] + .02, -28.5, cut=True); chord([38, 50, 57, 62], p, q - p, -33.0, 13, .6, att=.35, rel=.05)
p, q = S('ruin'); t = friend.at(8) + .02
for i, (m_, d_) in enumerate(((62, .20), (61, .20), (60, .62))): X.add(p49(np.asarray(wah(hz32(m_ - 7), d_))), friend.at(9) - .04 + .30 * i, .085, -.1) if False else None
[X.add(norm(clar(hz32(m_), d_, bright=.7, vib=.012)), friend.t1 - .30 + g_, .085, -.1) for m_, d_, g_ in ((57, .18, 0), (56, .18, .20), (55, .50, .40))]
p, q = S('wet'); a = wrap.at(2) + .06; X.add(two(whoosh(.36)), p, .12, .5); X.add(two(np.asarray(splat(.9))), a, .62, -.4); X.add(two(thump(82)), a, .16, -.4); [X.add(p49(plip(700 + 110 * i)), a + .26 + .10 * i, .05, -.4) for i in range(3)]
p, q = S('dry'); a, b = wrap.at(5) - .02, wrap.at(7) - .04; X.add(two(poof(.35)), a - .03, .12, .3); X.add(two(under(poof(.3), 2200)), b, .12, .3); X.add(p49(pop(520)), b + .02, .10, .3); chord([50, 57, 62, 66], p, q - p, -32.0, 15, .7, att=.12, rel=.06)
p, q = S('hug'); chord([43, 50, 59, 62, 67], p, q - p + .06, -28.5, 17, .8, att=.04, rel=.10); X.add(two(zipper(.30, True)), p + .02, .08, .1)
p, q = S('never'); X.add(quack52(2, 7, 1.18), wrap.at(10) - .10, .05, -.3) if False else None; X.add(guiro52(.22, False, 4), p + .02, .11, -.3); chord([38, 44, 50, 56], wrap.at(11), .40, -31.0, 19, .9, trem=12.0, att=.02, rel=.06); [X.add(p49(plip(900 - 140 * i)), p + .55 + .46 * i, .05, .5) for i in range(3)]
# ---- 911 ----
p, q = S('call'); X.add(two(dtmf(350, 440, .18)), p, .035, .4); z = call.at(7); chord([38, 45, 50], p, z - p, -35.0, 21, .4, att=.3, rel=.05); chord([32, 38, 44, 50], z - .02, q - z, -28.5, 23, .8, trem=9.0, att=.02, rel=.10); X.add(two(boom(1.2, 50)), z, .22, 0)
p, q = S('warm'); T3 = [call.at(10) + .06, call.at(12) + .04, call.at(15) + .02]; [(dg(m, t, .12, -.4), X.add(p49(pop(520 + 60 * i)), t - .02, .08, -.4)) for i, (m, t) in enumerate(zip((79, 83, 86), T3))]; [chord(c_, a, b - a, -32.0, 25 + i, .7, att=.12, rel=.08) for i, (c_, a, b) in enumerate((([43, 50, 55], p, T3[0]), ([43, 50, 55, 59], T3[0], T3[1]), ([43, 50, 55, 59, 62], T3[1], T3[2]), ([43, 50, 55, 59, 62, 67], T3[2], q)))]
# ---- only once ----
p, q = S('worse'); X.add(p49(np.asarray(upright(m2(38), .9))), once.t0 + .02, .14, 0); X.add(two(leaves(.3, 251, 60)), once.t0 + .30, .04, .5); X.add(two(heartbeat()), once.t0 + .50, .16, 0)
p, q = S('once'); song(tune52(0, 4, lead=('glass',), bass_=0, comp=0, when=lambda b: b * .62), p + .04, q, -29.0, cut=True); X.add(two(heartbeat()), p + .15, .17, 0); X.add(two(heartbeat()), p + 1.35, .15, 0)
# ---- come on, Kyle: the tune without its beat, and it gets slower ----
C0 = S('come')[0]; W_ = lambda b, z0=32: (lambda v: .42 * v + .0105 * v * v)(b - z0); n = 0
while W_(32 + n) < FREEZE - C0: n += .5
Y = tune52(32, 32 + n, lead=('clar',), bass_=1.0, comp=.55, when=W_, tail=.1); Y2 = tune52(32, 32 + n, lead=('glass',), bass_=0, comp=0, when=W_, tail=.1); song(Y, C0, FREEZE, -30.0, cut=True); mid = S('legs')[0]; i = int((mid - C0) * SR); Z = Y2.copy(); Z[:i] *= np.linspace(0, .4, i)[:, None]; song(Z, C0, FREEZE, -31.5, cut=True)
p, q = S('come'); per = (q - p) / 3.3; [(X.add(p49(clink(2700 + 300 * i)), p + i * per + .40, .16, -.4 + .15 * i), X.add(two(leaves(.18, 270 + i, 90)), p + i * per + .40, .05, -.4)) for i in range(3)]
p, q = S('legs'); X.add(needles52(q - p, 6), p, .15, 0); [X.add(p49(glass(m2(k_), 1.6)), p + .3 + .5 * i, .035, (-.6, .6)[i % 2]) for i, k_ in enumerate((86, 89, 93, 98, 101))]; [X.add(p49(creak(.25, 900, 700, 5 + i)), p + .55 + .9 * i, .03, .2) for i in range(2)]
p, q = S('quack'); a, b = come.at(13), come.at(14); X.add(quack52(1, 3, 1.25), a - .30, .24, -.6); X.add(quack52(1, 4, 1.32), we(come, 14) + .03, .42, -.5)
p, q = S('trees'); a = lights.at(2) - .05; [(dg(m, a + dl, .06, x_), ) for m, dl, x_ in ((74, 0, -.5), (77, .10, .2), (81, .18, -.1), (86, .34, -.7))]; X.add(two(under(steps52(5, .30, 9), 2200)), p + .3, .08, -.3); X.add(needles52(q - p, 8, 80), p, .15, 0)
p, q = S('he'); X.add(needles52(FREEZE - p + .02, 9, 130) * np.linspace(.2, 1, int((FREEZE - p + .02) * SR)), p, .30, 0); X.add(two(heartbeat()), p + .10, .15, 0); chord([38, 45, 50, 57, 62, 69], p, FREEZE - p, -29.0, 31, .9, trem=11.0, att=.35, rel=.01)
X.add(freeze52(), FREEZE - .01, .62, 0)
# ---- five months ----
p, q = S('winter'); P_, V0, V1, S0, S1 = p + .60, p + 1.72, p + 2.62, p + 2.80, p + 3.25; X.add(two(under(poof(.35), 1900)), P_, .22, -.4); X.add(two(cloth52 := leaves(.2, 280, 50)), P_ - .22, .05, 0); M0_ = p + .70; M6 = S1 + .15
for i in range(1, 7): t = M0_ + (M6 - M0_) * (i - .5) / 6; X.add(p49(woodblock(700 + 60 * i, .10)), t, .13, 0)
g = 0
for f, bt in LIGHT: M.add(two(mbox(f * 2, 1.7)), V0 - .02 + g, .085, .2); g += bt * .145
[X.add(two(filt(np.asarray(rub(.10)), 1400, 'high')), V0 + .24 + .115 * i, .060, -.2) for i in range(3)]; [X.add(p49(plip(720 + 120 * (i * 3 % 5))), S0 + .05 + .075 * i * (1 - .02 * i), .05 + .008 * i, (-.5, .5, 0)[i % 3]) for i in range(11)]; chord([50, 57, 62, 66, 69], S0 + .1, q - S0 - .1, -31.0, 35, .8, att=.4, rel=.2)
# ---- April ----
p, q = S('what'); X.add(two(crackle_ice(.35, 9)), p + .04, .14, 0); X.add(two(heartbeat()), p + .02, .16, 0); X.add(two(heartbeat()), p + .20 + .34, .0, 0); X.add(p49(pop(760)), what.t0 - .02, .12, 0); [X.add(p49(plip(900 + 90 * i)), what.at(0) + .42 + .11 * i, .06, (-.4, .4)[i % 2]) for i in range(3)]
p, q = S('april'); chord([50, 57, 62, 66], p, q - p, -34.0, 37, .6, att=.5, rel=.1); X.add(p49(squeaky(.12, 700, 6)), april.at(3) - .22, .03, -.3)
p, q = S('mitten'); X.add(guiro52(.10, True, 8), april.at(4) - .10, .06, -.2); z = april.at(9) - .10; [M.add(norm(clar(hz32(m_), d_, bright=.45)), april.at(8) + .42 + g_, .075, .1) for m_, d_, g_ in ((69, .15, 0), (66, .15, .17), (62, .26, .34))]; chord([43, 50, 57, 59, 66], z, q - z, -31.0, 39, .8, att=.4, rel=.3)
p, q = S('know'); X.add(p49(glass(m2(74), 2.4)), know.t1 + .05, .035, 0)
p, q = S('knees'); a = knees.at(0) + .02; st = steps52(3, .27, 12); X.add(st, p + .02, .34, .4); X.add(two(under(thump(64), 700)), a - .04, .26, .2); X.add(two(np.asarray(woodcreak(.5))), a - .02, .06, .3); b = knees.at(2); [M.add(pizz(k_, .5), b - .08 + .10 * i, .10, .2) for i, k_ in enumerate((62, 66, 69, 74))]; [X.add(p49(woodblock(620 + 90 * i, .09)), knees.at(4) + .10 + .12 * i, .06, (-.1, .3)[i]) for i in range(2)]
p, q = S('end'); T0 = grid(p); X.add(teeth52(p, TOT - p), p, .46, .1); g_ = end.at(3); G1 = grid(g_ - .02); song(tune52(48, 48 + (G1 - T0) / Q52 + .01, lead=('clar',), major=True, gu=.8), T0, G1, -28.0, cut=True)
song(tune52(0, (TOT - G1) / Q52 + .02, lead=('clar', 'pizz'), major=True, gu=.0), G1, TOT, -25.5, cut=True); dg(86, g_ + .16, .14, -.3); dg(93, g_ + .22, .07, -.3); X.add(guiro52(.20, True, 9), TOT - .62, .13, -.3); X.add(p49(pop(620)), TOT - .93, .07, 0)
b_ = B.b; i = int((TOT - .20) * SR); b_[i:] *= np.linspace(1, .5, len(b_) - i)[:, None]
if __name__ == '__main__': K.finish('ep52', {'hook': 12, 'solid': 11.5, 'k2': 12, 'call': 11, 'once': 13, 'lights': 12, 'mitten': 12, 'april': 12, 'knees': 12, 'end': 11, 'worse': 13}, ())
