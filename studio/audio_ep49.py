from sound_walk import *
from sound_tent import blizzard, rustle
from sound_booth import pickup5
from sound_boots import diesel44
from sound_lake import frostgrow
from sound_plumb import slip47
from sound_rattle import blownup
from sound_rhyme import warn9
from sound_leap import cloth
from sound_river import woodblock, plopp
from sound_rollbed import barefoot
from sound_ash import bigair39
from sound_bat import ZIP48
import ep49 as E
# A twelve-bar blues, one bar for each streetlight. The bass is alone until he knocks. Then the harmonica comes in with the man in the pink robe, the drums with the girl and the piano with the old man, always when their door opens. The last two lights are broken, so the band loses its electricity after bar ten and nobody plays bars eleven and twelve. Out there one hears only the wind, his steps and the six notes of the light. In the morning everybody plays, and bar eleven comes when light number eleven goes on.
R0 = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
ROOM['soft'] = ROOM['narrator']; EFFECT['soft'] = R0; GAIN['soft'] = 1.05
for k_, g_ in (('bear', 1.12), ('drums', 1.05), ('ladder', 1.10)): ROOM[k_] = ROOM['narrator']; GAIN[k_] = g_
EFFECT['bear'] = lambda x: x + .40 * filt(x, 2600, 'high'); EFFECT['drums'] = lambda x: x + .15 * filt(x, 3400, 'high'); EFFECT['ladder'] = lambda x: x + .35 * filt(x, 2800, 'high')
K = Kit(E); X, M, B, at, L, song, chord = K.X, K.M, K.B, K.at, E.L, K.song, K.chord; TOT = K.TOT; clamp, lerp, ramp = E.clamp, E.lerp, E.ramp
hook, bus, lamps, nose, knock_, one, scarf, two_, head_, three, mitts, light, home, morn, end = [L[k] for k, _, _ in E.PLAN]; we = lambda l, i: l.words[i][2]
def loop(x): x = two(x); n = int(TOT * SR); f = int(.4 * SR); y = x[:-f].copy(); w = np.linspace(0, 1, f)[:, None]; y[:f] = y[:f] * w + x[-f:] * (1 - w); return y[np.arange(n) % len(y)]
def env(x, a, pts): t = np.arange(len(x)) / SR + a; e = np.interp(t, [q[0] for q in pts], [q[1] for q in pts]); return x * (e[:, None] if x.ndim == 2 else e)
def steps_(l): out_ = []; [out_.extend(((t0, v0), (t1 - .012, v1))) for t0, t1, v0, v1 in l]; return out_
S = lambda k: at['s_' + k + '49']; BAR = 52.29 / 22; Q = BAR / 4
# ---- the wind, and what the rooms sound like ----
wd = unit(loop(blizzard(11.0, 31, .5))); wd = wd - .5 * np.stack([filt(wd[:, i], 140) for i in (0, 1)], 1); OUT = dict(first=.12, ten=.06, lastbus=.11, sign=.19, bare=.16, fly=.12, minute=.11, title=.10, three=.12, four=.14, warn=.06, white=.0, tell=.18, next=.06, years=0, never=.11, opens=.10, red1=.045, on7=.09, red2=.045, red3=.040, dark=.22, nobody=.25, waits=.13, nod=.08, nobodycalled=.17, home=.07, bulb=.04, last=.055); OUT['on7'] = .07
B.b += env(wd, 0, steps_([(p, q, OUT.get(k[2:-2], 0), OUT.get(k[2:-2], 0)) for k, (p, q) in at.items()]))
p, q = S('on7'); B.b += env(wd, 0, [(0, 0), (p - .01, 0), (p, .0), (q, .0), (q + .01, 0)])
def morningbirds(d=8.0):
    m = Mix(d); [m.add(two(chirps(3 + i % 4, 3100 + 420 * (i % 3), 5 + i)), .35 + 1.05 * i + .2 * (i % 3), .5 + .2 * (i % 2), (-.5, .4, 0)[i % 3]) for i in range(int(d / 1.05) - 1)]; return m.b
bd = unit(loop(morningbirds())); B.b += env(bd, 0, steps_([(p, q, v, v) for k, (p, q) in at.items() for v in [{'s_morning49': .05, 's_twelve49': .045, 's_bring149': .02, 's_bring249': .02, 's_bring349': .02, 's_years49': .06}.get(k, 0)]]))
# ---- the blues: ten bars, and two that are missing ----
def bars(a, b, db, **k): song(blues49(a, b, BAR, **k), a * BAR, min(b * BAR, TOT), db, cut=True)
T1, T2 = S('opens')[0], S('red2')[0]; T3 = S('red3')[0]; STOP = 52.29
song(blues49(0, 14, BAR, snap_=0, brush_=0), 0, 14.24, -26.5, cut=True)      # up to the title: one bass, alone
g0 = 14.24 / BAR; song(blues49(g0, T1 / BAR, BAR, snap_=1, brush_=.8), 14.24, T1, -27.5, cut=True)      # his nose: somebody snaps his fingers
song(blues49(T1 / BAR, T2 / BAR, BAR, snap_=1, brush_=1), T1, T2, -28.0, cut=True)      # the first door
song(blues49(T2 / BAR, T3 / BAR, BAR, drums=1), T2, T3, -28.0, cut=True); lastbars = blues49(T3 / BAR, 22, BAR, drums=1, keys=1.1, tail=0)[:int((STOP - T3) * SR)]; NS = int(.62 * SR); ks = np.cumsum(np.linspace(1, .04, NS) ** 1.25); base = len(lastbars) - NS; lastbars[base:] = np.stack([np.interp(base + ks, np.arange(len(lastbars)), lastbars[:, i]) for i in (0, 1)], 1) * np.linspace(1, .25, NS)[:, None]; song(lastbars, T3, STOP, -27.5, cut=True)      # the drums, and then the piano
Hb = lambda t, notes, db=-27.0, q_=Q, who='harp', cut_=False: song(riff49(notes, who, q_), t, t + max(b + d for b, d, _ in notes) * q_ + .1, db, cut=cut_)
# ---- twelve and ten ----
p, q = S('first'); [X.add(p49(glock(m2(k), .7)), E.C0 + E.C1 * i, .055 + .004 * i, -.3 + .05 * i) for i, k in enumerate((67, 70, 72, 74, 77, 79, 82, 84, 86, 89, 91, 94))]; [X.add(breath_out(.7), t, .03, 0) for t in (.25,)]
p, q = S('ten'); z = hook.at(8) + .02; n = int((z - p) / .115); [X.add(snowwalk49(i + 1), p + .115 * i, .07 + .006 * i, (-.2, .2)[i % 2]) for i in range(n)]; X.add(two(frostgrow(z - p + .1)), p, .10, 0); X.add(crackle_ice(.5, 3), z, .28, 0); X.add(p49(glass(m2(91), 1.6)), z + .01, .16, .1); X.add(p49(glass(m2(98), 1.3)), z + .05, .09, -.2); X.add(knock(160, .2), z, .24, 0); K.dip(z + .10, z + .52, .75)
p, q = S('lastbus'); e = p49(diesel44(q - p + .2, 31.0, 4)); X.add(airbrake(.55), p + .02, .13, -.2); X.add(two(e) * np.interp(np.arange(len(e)) / SR, [0, .3, q - p], [.6, 1, .12])[:, None], p, .24, 0); X.add(cloth(.2), p + .95, .04, .2)
p, q = S('sign'); [X.add(two(tone(f, .05, (1, .3)) * adsr(.05, .003, .02)), p + .16 + v, .05, .2) for v, f in ((0, 1250), (bus.at(7) - p - .22, 1250), (bus.at(11) - .30 - p - .16, 1250))]; X.add(two(gust41(1.5, 5, .4)), bus.at(7) - .15, .26, -.2); z = bus.at(11); X.add(boom(.9, 58), z, .24, 0); X.add(crackle_ice(.6, 5), z + .02, .16, .2); [X.add(p49(glass(m2(86 + 5 * i), 1.0)), z + .06 + .05 * i, .04, .3) for i in range(3)]
p, q = S('bare'); [X.add(ding(m2(k)), p + t, .055, x_) for t, k, x_ in ((.10, 79, -.1), (.32, 83, 0), (.54, 86, -.4), (.62, 86, .4))]; z = bus.at(16) + .06; X.add(two(buzz()), z, .12, .2); X.add(two(gust41(.9, 7, .3)), z - .1, .12, .2)
p, q = S('fly'); [X.add(pass_by(.34, 200, 1500, i + 1, 1 if i % 2 else -1), p + .10 + .125 * i, .10, (-.6, .6)[i % 2]) for i in range(10)]; X.add(p49(mains(.4)) * np.linspace(1, 0, int(.4 * SR)), q - .50, .07, 0); [X.add(blip(420 - 90 * i, .06), q - .52 + .14 * i, .07, (-.5, .4)[i]) for i in (0, 1)]
p, q = S('minute'); [X.add(snowwalk49(i + 3), p + .02 + .24 * i, .10, (-.1, .1)[i % 2]) for i in range(int((q - p) / .24))]; [X.add(pop(560), t, .07, 0) or X.add(ding(m2(k)), t + .02, .07, 0) for t, k in ((p + .35, 79), (p + .94, 82)) if t < q - .05]
p, q = S('title'); M.add(bassdrum(1.2, 1.3, 3), p + .06, .30); chord([31, 43, 50, 53, 58], p + .05, q - p - .1, -31.0, 13, .8, att=.03, rel=.5); [X.add(snowwalk49(i + 9), p + .15 + .42 * i, .05, 0) for i in range(4)]
# ---- a nose ----
p, q = S('three'); z = nose.at(4) - .06; [X.add(snowwalk49(i + 5), p + .03 + .24 * i, .10, -.3 + .1 * i) for i in range(max(1, int((z - p - .1) / .24)))]; X.add(p49(boing(230, .35)), z, .06, .1); [X.add(two(squeaky(.09, 1500, i + 3)), z + .02 + .30 * i, .045, .1) for i in range(4) if z + .3 * i < q - .1]
p, q = S('four'); z = nose.at(10) - .06; X.add(two(gust41(.8, 9, .4)), p, .12, .3); X.add(nosehonk49(.34), z, .13, 0); X.add(pop(300), z, .10, 0)
p, q = S('warn'); z = nose.at(13) - .08; X.add(p49(clank(250, .7)), z, .16, 0); X.add(two(warn9(2)), z + .06, .055, 0); [X.add(two(beeper(.09, 1180)), p + .10 + .39 * i, .05, 0) for i in range(2)]
p, q = S('white'); z = nose.at(17) - .10; b = nose.at(20) - .16; chord([62, 69, 74, 78], p, q - p - .05, -34.0, 15, .5, att=.2, rel=.3); X.add(crackle_ice(.4, 7), z, .14, 0); X.add(p49(glass(m2(93), 1.2)), z + .05, .08, 0); X.add(flutter(.34, 19), b, .11, .4); X.add(two(chirps(2, 4300, 5)), b + .32, .08, .1); [X.add(woodblock(980, .10), b + .43 + .11 * i, .12, 0) for i in range(3)]
p, q = S('tell'); X.add(two(gust41(1.4, 11, .5)), p, .16, -.2); [X.add(blip(300 - 50 * i, .08), t, .09, (-.4, .4)[i]) for i, t in enumerate((p + .20, p + (q - p) * .42 + .20))]; X.add(owl(380), q - .62, .05, .6)
# ---- the next door ----
p, q = S('next'); z1, z2 = knock_.at(4) + .06, knock_.at(10) - .02; [X.add(tick(1500), p + .14 + .10 * i, .05, 0) for i in range(int((z1 - p - .2) / .10))]; X.add(two(buzz()), z1, .12, 0); [X.add(tick(1900), knock_.at(6) - .04 + .08 * i, .05, .2) for i in range(4)]; X.add(ding(m2(83)), z2, .11, .4); X.add(ding(m2(88)), z2 + .07, .11, .4); [X.add(snowwalk49(i + 11), knock_.at(6) + .25 + .22 * i, .10, .1 * i) for i in range(int((q - knock_.at(6) - .3) / .22))]
p, q = S('years'); [X.add(shutter(), p + (q - p) / 6 * i, .13, (-.3, .3)[i % 2]) for i in range(6)]; [X.add(blip(520, .05), p + (q - p) / 6 * i + .13, .025, .2) for i in range(6)]
p, q = S('never'); z = knock_.t1 + .12; X.add(p49(creak(.5, 120, 160, 4)), p + .06, .06, -.2); [X.add(heartbeat(), p + .45 + .42 * i, .07, 0) for i in range(2)]; KNOCKS = (p49(knocks(3, .24)), z + E.KN[0])
p, q = S('opens'); X.add(doorcreak49(), p + .04, .17, .1); M.add(p49(tuba(m2(31), .6)), p + .18, .22, 0); X.add(two(cloth(.2)), p + .2, .04, 0)
p, q = S('red1'); a_, b_ = one.at(0), one.at(2); chord([58, 59], p, a_ - p, -31.0, 17, 1.0, trem=12.0, att=.05, rel=.05); X.add(p49(bear_breath(.5, False)), p + .02, .07, .3); X.add(breath_out(.5), we(one, 1) + .06, .05, -.4); Hb(we(one, 1) + .14, ((0, .7, 74), (.7, .5, 70), (1.2, 1.0, 67)), -26.0, .30); Hb(we(one, 3) + .06, ((0, .5, 74), (.5, .8, 77)), -26.0, .28)
# ---- number four ----
p, q = S('wrap'); [X.add(whoosh(.26), p + .05 + .34 * i, .08, (-.4, .4)[i % 2]) for i in range(4) if p + .3 + .34 * i < q]; X.add(two(cloth(.5)), p + .1, .05, 0); X.add(two(slip47(.8)) if False else p49(pop(420)), q - .12, .05, 0)
p, q = S('himself'); X.add(two(needles49(q - p)), p, .11, .1); X.add(p49(purr(q - p)), p, .05, .5); Hb(p + .05, ((0, .5, 70), (.5, .5, 72), (1, 1.2, 74), (2.4, 1.4, 77)), -29.0, Q)
p, q = S('phone'); z = scarf.at(12) - .05; chord([43, 49, 55, 58], p, q - p, -30.0, 19, .7, trem=7.0, att=.1, rel=.2); X.add(p49(pickup5()), z, .16, .4); X.add(two(under(mumble(.7, 105, 4), 900)), we(scarf, 15) + .06, .13, .1); [X.add(two(filt(pop(300 + 40 * i), 1800)), z + .25 + .09 * i, .03, .4) for i in range(3)]
p, q = S('on7') if 's_on749' not in at else at['s_on749']; z = scarf.at(21); [X.add(snowwalk49(i + 21), p + .05 + .42 * i, .09, .2) for i in range(int((z - p - .1) / .42) + 1)]; X.add(p49(lampclick()), z - .01, .26, -.3); X.add(two(shimmer([m2(k) for k in (67, 71, 74, 79, 83, 86)], .05, 1.6)), z + .02, .15, -.3); X.add(p49(whoof(.5)), z + .02, .06, -.3); B.b += env(wd, 0, [(0, 0), (p - .012, 0), (p, .11), (q - .012, .11), (q, 0)])
# ---- number seven ----
p, q = S('red2'); a_ = two_.at(0); X.add(p49(rub(.18, 400, 2600)), a_ - .34, .08, .3); X.add(p49(pop(360)), a_ - .10, .16, .3); X.add(p49(blownup(.34, 500)) if True else 0, a_ + .34, .05, -.3); X.add(p49(clap()), min(q - .06, a_ + .98), .0, -.3); t_ = we(two_, 1) + .05; [M.add(p49(snare(.12, 9 + i)), t_ + .11 * i, .22, 0) for i in range(2)]; M.add(p49(cymbals(.6, 2)), t_ + .24, .16, .1); M.add(p49(bassdrum(.8, .5)), t_ + .24, .30, 0)
p, q = S('notes'); z = head_.at(4); X.add(p49(cymbals(1.2, 3)), z, .24, -.4); M.add(p49(bassdrum(1.0, .6, 2)), z, .32, -.2); [X.add(p49(rustle(.18, 60 + i)), p + .10 + .14 * i, .05, .2) for i in range(4)]; X.add(p49(slide_whistle(620, 300, .42)), p + .52, .035, .5)
p, q = S('gives'); z = head_.at(9) - .02; X.add(p49(knock(210, .12)), z, .14, .2); [M.add(p49(y), z + .05 + t, g, x_) for y, t, g, x_ in ((snare(.10, 3), 0, .20, -.1), (snare(.10, 4), .12, .22, .1), (bassdrum(.8, .5), .26, .34, 0), (cymbals(.8, 5), .27, .18, .1))]; ph = z + .62; [X.add(two(blip(900 + 160 * i, .05)), ph + .02 + .09 * i, .05, -.2) for i in range(3)]; (X.add(p49(lampclick()), ph + .28, .16, .5), X.add(two(shimmer([m2(k) for k in (67, 72, 76, 79, 84)], .045, 1.3)), ph + .30, .10, .5))
# ---- number ten ----
p, q = S('red3'); a_ = three.at(0); chord([54, 60, 62], p, a_ - p, -31.0, 21, 1.0, trem=13.0, att=.05, rel=.05); X.add(two(squeak(.2, 1400)), p + .06, .05, -.2); X.add(p49(ding(m2(93))), p + .26, .05, -.3); [X.add(tick(1700 - 500 * (i % 2)), p + .16 + .20 * i, .07, .2) for i in range(3)]; X.add(breath_out(.5), we(three, 1) + .02, .05, -.4)
p, q = S('ladder'); [X.add(p49(chomp()), t, .10, .1) for t in (p + .30,)]; X.add(p49(slide_whistle(700, 260, .5)), three.at(7) + .10, .05, .5); Hb(we(three, 7) + .02, ((0, .5, 74), (.5, .5, 73), (1.0, .8, 72)), -27.0, .20, 'keys')
p, q = S('mitts'); a_, b_, e_ = mitts.at(3) - .06, mitts.at(4) - .02, we(mitts, 4); [X.add(p49(pop(420 + 120 * i)), t, .15, (-.4, .4)[i]) for i, t in enumerate((a_, b_))]; [X.add(p49(chomp()), e_ + z, .24, (-.4, .4, 0)[i]) for i, z in enumerate((.05, .25, .45)) if e_ + z < q - .04]
# ---- where no lights are ----
p, q = S('dark'); [X.add(p49(static(.09, 300)), p + t, .06, (-.4, .4)[i]) for i, t in enumerate((.18, .34))]; X.add(p49(mains(.45)) * np.linspace(1, 0, int(.45 * SR)), STOP - .40, .06, 0); [X.add(snowwalk49(i + 31), p + .10 + .50 * i, .12, 0) for i in range(3)]
p, q = S('nobody'); [X.add(snowwalk49(i + 35), p + .08 + .50 * i, .14, 0) for i in range(3)]; X.add(two(gust41(1.6, 15, .5)), p, .20, .3); X.add(p49(whoof(.4)), q - .22, .10, -.4)
p, q = S('waits'); lt = lighttune(.40, 'glass', 2.0); M.add(lt[:int(5.0 * SR)], p + .30, .19, -.2); chord([31, 43, 50, 57, 62], p, S('nod')[1] - p + .3, -34, 22, .4, att=1.0, rel=.6); [X.add(snowwalk49(i + 41), p + .10 + .55 * i, .09, .3) for i in range(2)]
p, q = S('nod'); z = light.at(18); X.add(two(cloth(.35)), z - .12, .08, -.1); X.add(p49(whoosh(.4)), p + .02, .05, .5); n_ = light.at(23) - .04; [X.add(two(squeaky(.11, 1000 - 120 * i, i + 6)), n_ + .30 * i, .05, .4) for i in (0, 1)]; [M.add(p49(glass(m2(k), 2.0)), n_ + .02 + .30 * i, .11, .3) for i, k in enumerate((86, 81))]
p, q = S('nobodycalled'); [X.add(barefoot(i + 1, .25), p + .10 + .34 * i, .085 * (1 - .13 * i), .1 - .14 * i) for i in range(5)]
# ---- home, and back ----
p, q = S('home'); X.add(doorcreak49(.32, 5), p + .02, .08, -.3); X.add(p49(cork()), p + .34, .34, 0); X.add(thump(70), p + .40, .16, 0)
p, q = S('hours'); d = q - p; [(X.add(ding(m2(k)), p + .05 + (d - .5) * f, .085, x_), X.add(two(pop(500)), p + .05 + (d - .5) * f, .05, x_)) for k, f, x_ in ((79, .24, .3), (83, .52, -.3), (86, .80, .3))]; X.add(p49(clap()), q - .60, .08, 0); song(blues49(10, 12, .62, bass_=1), p, q, -29.5, cut=True)
p, q = S('mirror'); X.add(two(cloth(.3)), p + .24, .05, 0); z = home.at(12) - .10; X.add(nosehonk49(.30), z, .09, 0); M.add(two(fill49(.18, 5)), q - .92, .24, 0)
T0 = S('morning')[0]; MB = (TOT - T0) / 12; BE = lambda b: T0 + MB * b
song(blues49(0, 10, MB, drums=1, keys=1, lead=('trumpet', 'clar'), major=True), T0, BE(10), -26.0, cut=True)      # everybody
song(blues49(10, 12, MB, drums=1.2, keys=1.2, lead=('trumpet', 'clar', 'keys'), major=True, bass_=1.1), BE(10), TOT, -24.0, cut=True)      # and here are the two bars that were missing
X.add(p49(cymbals(1.6, 7)), T0, .15, 0); p, q = S('morning'); [X.add(p49(knock(420 + 60 * (i % 2), .10)), p + .28 + .285 * i, .05, .1) for i in range(5)]
[X.add(p49(y), S(k)[0] + t, g, 0) for k, y, t, g in (('bring1', pop(420), .10, .06), ('bring1', meow(620, .4), .30, .045), ('bring2', cymbals(.5, 4), .12, .07), ('bring3', chomp(), .14, .13), ('bring3', chomp(), .42, .11))]
p, q = S('bring4'); z = morn.at(16) + .12; X.add(p49(knock(190, .22)), z, .34, .2); X.add(p49(clank(420, .4)), z + .005, .10, .2)
p, q = S('twelve'); [X.add(snowwalk49(i + 51), p + .10 + .34 * i, .09, 0) for i in range(4)]; z = q - .42; X.add(p49(slide_whistle(300, 900, .30)), z + .06, .10, .2); X.add(whoosh(.32), z + .08, .14, .5)
p, q = S('knits'); X.add(two(needles49(q - p, .11, 4)), p, .10, 0)
p, q = S('drums'); r_ = np.random.default_rng(4); [X.add(p49(snare(.10, i + 20)), p + .055 * i + r_.uniform(0, .02), .20, (-.3, .3)[i % 2]) for i in range(int((q - p) / .055) - 1)]; [X.add(p49(cymbals(.5, i + 9)), p + t, .20, .2) for i, t in enumerate((.02, .20))]; X.add(p49(bassdrum(1.0, .4)), p + .1, .3, 0)
p, q = S('bakes'); [X.add(p49(thump(96)), p + .06 + .26 * i, .20, -.2) for i in range(2)]; X.add(p49(poof(.4)), p + .10, .06, -.2)
p, q = S('bulb'); [X.add(two(squeak(.12, 1250 + 160 * i)), p + .04 + .14 * i, .07, -.3) for i in range(2)]; z = p + .34; X.add(p49(ding(m2(91))), z, .14, -.3); X.add(p49(lampclick()), z - .01, .20, -.3); X.add(two(shimmer([m2(k) for k in (74, 79, 83, 86, 91)], .04, 1.6)), z + .02, .12, -.2)
p, q = S('last'); X.add(shouting('ep49', 1.2), p + .02, .085, 0); X.add(two(squeaky(.10, 900, 8)), p + .50, .035, .6); X.add(pop(620), TOT - .93, .07, 0)
K.dip(light.at(14) - .10, we(light, 14) + .24, .14); K.dip(KNOCKS[1] - .08, KNOCKS[1] + .74, .16); X.add(KNOCKS[0], KNOCKS[1], .46, 0)      # after the dip, so that nothing else is in the way
if __name__ == '__main__': K.finish('ep49', {'hook': 12, 'lamps': 10, 'one': 12, 'two': 11, 'three': 12, 'light': 12, 'end': 13}, ((end, 7, .4), (end, 8, .25), (scarf, 0, .35), (scarf, 16, .35)))
