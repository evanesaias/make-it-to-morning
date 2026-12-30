from sound_elbert import *
from sound_run import LIGHT, lighttune
from sound_fjord import pebblestep
from sound_tent import blizzard, rustle
from sound_booth import pickup5
from sound_leap import cloth
from sound_boots import diesel44
from sound_plumb import slip47
from sound_cave import knock11
from sound_rollbed import barefoot
import ep50 as E
# The ringtone of his phone is the tune of the light, so whoever has seen the other nights hears who it really is that calls. The film has one tune, plucked eighths under everything: in minor at night, in major when he sees who stands at the door. It never plays while the unknown number speaks. When the lights on the mountain stop, the music stops too, and it goes on when they go on.
R0 = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
ROOM['soft'] = ROOM['narrator']; EFFECT['soft'] = R0; GAIN['soft'] = 1.05
ROOM['unknown'] = (1.9, .55, 3600, .26); EFFECT['unknown'] = lambda x: whispered(x, .13); GAIN['unknown'] = 1.12
ROOM['ruth'] = (.5, .09, 4500, .05); EFFECT['ruth'] = lambda x: x + .25 * filt(x, 3000, 'high') - .10 * filt(x, 170); GAIN['ruth'] = 1.08
K = Kit(E); X, M, B, at, L, song, chord = K.X, K.M, K.B, K.at, E.L, K.song, K.chord; TOT = K.TOT; clamp, lerp, ramp = E.clamp, E.lerp, E.ramp
hook, t1, title, nine, ring, t2a, t2, wrong, t3, lights, t4, dont, three, knock_, her, number, true, rule, end = [L[k] for k, _, _ in E.PLAN]; we = lambda l, i: l.words[i][2]; S = lambda k: at['s_' + k + '50']
def loop(x): x = two(x); n = int(TOT * SR); f = int(.4 * SR); y = x[:-f].copy(); w = np.linspace(0, 1, f)[:, None]; y[:f] = y[:f] * w + x[-f:] * (1 - w); return y[np.arange(n) % len(y)]
def env(x, a, pts): t = np.arange(len(x)) / SR + a; e = np.interp(t, [q[0] for q in pts], [q[1] for q in pts]); return x * (e[:, None] if x.ndim == 2 else e)
def steps_(l): out_ = []; [out_.extend(((t0, v0), (t1 - .012, v1))) for t0, t1, v0, v1 in l]; return out_
def part(f, a, b, beat, t0, db, **k): song(f(a / beat, b / beat, beat, **k), t0, t0 + b - a, db, cut=True)      # seconds a to b of a tune
def walk(p, q, gap=.24, g=.09, pan=0.0, s0=0, at0=.04): [X.add(snowwalk49(i + s0), p + at0 + gap * i, g, pan + (-.12, .12)[i % 2]) for i in range(max(0, int((q - p - at0 - .04) / gap) + 1))]
def bzz(t, g=.30, d=.40, pan=0.0, seed=1): X.add(two(vibe50(d, seed=seed)), t, g, pan)
# ---- the mountain ----
wd = unit(loop(blizzard(11.0, 50, .45))); wd = wd - .5 * np.stack([filt(wd[:, i], 150) for i in (0, 1)], 1); OUT = dict(first=.045, face=.075, where=.16, title=.13, nine=.0, top=.03, dark=.10, gone=.20, ring=.06, know=.06, decline=.05, again=.08, car=.10, trail=.06, wrong=.05, come=.09, lights=.11, stay=.07, dont=.10, three=.15, sunrise=.02, her1=.07, her2=.08, her3=.13, rule=.045, pick=.04, last=.06)
B.b += env(wd, 0, steps_([(p, q, OUT.get(k[2:-2], 0), OUT.get(k[2:-2], 0)) for k, (p, q) in at.items()]))
def birds(d=8.0): m = Mix(d); [m.add(two(chirps(3 + i % 4, 3000 + 420 * (i % 3), 15 + i)), .30 + 1.0 * i + .2 * (i % 3), .5 + .2 * (i % 2), (-.5, .4, 0)[i % 3]) for i in range(int(d) - 1)]; return m.b
B.b += env(unit(loop(birds())), 0, steps_([(p, q, v, v) for k, (p, q) in at.items() for v in [{'s_nine50': .055, 's_top50': .05, 's_sunrise50': .055, 's_mycar50': .05, 's_24h50': .02, 's_us50': .02, 's_number50': .012, 's_true50': .012}.get(k, 0)]]))
# ---- the tune ----
BT = .44; T0 = S('face')[0]
def night(a, b, db, t0=None, **k): part(elb50, a - T0, b - T0, BT, a if t0 is None else t0, db, tail=0, **k)
def day(a, b, db, z0, beat=.40, **k): part(elb50, a - z0, b - z0, beat, a, db, tail=0, major=True, **k)
LT = lighttune
# ---- the first picture ----
p, q = S('first'); bzz(.0, .62, .46); X.add(boom(1.0, 50), .0, .20, 0); chord([38, 45, 50], .05, q - .05, -33.0, 2, .5, att=.5, rel=.1); [X.add(heartbeat(), .55 + .50 * i, .10 + .03 * i, 0) for i in range(2)]
p, q = S('face'); a = hook.at(9); X.add(two(reverse_swell(ding(m2(74)), .7)), max(0, a - .75), .10, 0); chord([50, 57, 58, 64], p, S('where')[0] - p - .05, -31.5, 3, .9, trem=9.0, att=.8, rel=.06); night(p, S('where')[0], -30.0, tk=.8); X.add(two(blip(330, .06)), a + .02, .06, -.4); X.add(two(blip(300, .06)), a + .44, .06, .4)
p, q = S('where'); X.add(two(whoosh(.7, False)), p, .10, 0); [X.add(two(under(ping(740 - 60 * i, .8), 1200)), p + .10 + .22 * i, .085 * .72 ** i, (-.4, .4)[i % 2]) for i in range(4)]; chord([26, 38], p, S('title')[1] - p, -33.0, 5, .4, att=.05, rel=.3)
p, q = S('title'); X.add(boom(1.6, 46), p + .06, .30, 0); M.add(two(bell(m2(50), 3.0)), p + .06, .12, 0); M.add(LT(.52, 'glass', 2.0)[:int((q - p + .6) * SR)], p + .16, .085, 0)
# ---- this morning ----
p, q = S('nine'); DB = .40; dy = day50(0, (S('dark')[1] - p) / DB, DB, tail=0); n0, n1 = int((S('dark')[0] - p + .10) * SR), int((S('dark')[1] - p - .02) * SR); ks = np.cumsum(np.linspace(1, .0, n1 - n0) ** 1.4); dy = dy[:n1].copy(); dy[n0:] = np.stack([np.interp(n0 + ks, np.arange(len(dy)), dy[:, i]) for i in (0, 1)], 1) * np.linspace(1, .15, n1 - n0)[:, None]; song(dy, p, p + n1 / SR, -28.5, cut=True)      # and when it gets dark, somebody takes his finger off the record
[X.add(two(pebblestep(i + 1)), p + .06 + .242 * i, .075, .3 - .05 * i) for i in range(int((q - p) / .242))]
p, q = S('top'); d = q - p; z = q - .74; X.add(p49(slide_whistle(420, 980, d - .75)), p + .02, .030, -.2); X.add(p49(pop(620)), z, .12, 0); X.add(two(cloth(.18)), z + .06, .06, .2); X.add(p49(ding(m2(86))), z + .04, .07, .1)
p, q = S('gone'); X.add(two(whoof(.9)), p, .10, -.3); X.add(two(filt(white(q - p), [700, 3800], 'band') * adsr(q - p, .3, .5)), p, .035, .2); chord([38, 44], p, q - p - .05, -31.5, 7, .6, trem=6.0, att=.2, rel=.1); [X.add(two(filt(pop(420 - 30 * i), 1600)), p + .10 + .11 * i, .06 * .9 ** i, (-.15, .15)[i % 2]) for i in range(7)]
# ---- it rings ----
p, q = S('ring'); z = ring.at(12) + .02; rt = ringt50(.31, 3); song(rt, p + .04, z, -29.5, cut=True); [bzz(t, g, .40, 0, 2 + i) for i, (t, g) in enumerate(((p, .46), (p + .62, .30), (p + 1.24, .26), (p + 1.86, .20), (S('decline')[0], .24)))]
p, q = S('know'); X.add(p49(pop(420)), ring.at(7) - .04, .12, -.4); X.add(two(blip(500, .12)), ring.at(7) + .06, .06, -.4)
p, q = S('decline'); X.add(p49(click(1300)), z, .20, -.2); [X.add(two(filt(tone(f, .11, (1, .25)) * adsr(.11, .004, .05), 3600)), z + .03 + .12 * i, .10, 0) for i, f in enumerate((m2(74), m2(69), m2(62)))]
p, q = S('nobody'); [X.add(two(filt(tone(m2(74 + (i * 5) % 9 - 2 * j), .05, (1, .3)) * adsr(.05, .003, .03), 4200)), p + .30 + .030 * i + .05 * j, .050, -.7 + 1.4 * ((i * 5) % 18) / 17) for i in range(18) for j in (0, 1)]; [X.add(p49(pop(300 + 34 * ((i * 7) % 18))), p + .02 + .014 * i, .030, -.6 + 1.2 * (i % 6) / 5) for i in range(18)]; z = p + .30 + .030 * 18 + .06; X.add(p49(knock(220, .12)), z, .09, 0)
# ---- we can see your car ----
p, q = S('again'); [bzz(p + .5 * i, .34, .32, .1, 7 + i) for i in range(3) if p + .5 * i + .3 < q + .05]; walk(p, q, .285, .10, 0, 3); night(p, q, -30.5, tk=1.0)
p, q = S('car'); chord([38, 39, 45], p, q - p - .06, -31.0, 9, .5, trem=5.0, att=.25, rel=.1); X.add(two(owl(350)), q - .66, .045, .7); [X.add(two(filt(rub(.16, 900, 5200), 4600)), p + .10 + .36 * i, .035, (-.3, .5)[i % 2]) for i in range(4)]      # something scrapes over there
# ---- wrong, and wrong ----
W0 = S('trail')[0]; night(W0, S('come')[0] - .05, -27.5, tk=1.2, kick=.5, lead=None, comp=.5)
p, q = S('trail'); walk(p, q, .242, .10, -.1, 7); X.add(p49(ding(m2(81))), wrong.at(3) - .04, .07, .4)
p, q = S('wrong'); a, b = wrong.at(7) - .02, wrong.at(12) - .02; [X.add(two(buzz()), t, .13, x_) or X.add(two(thump(90)), t, .12, x_) for t, x_ in ((a, .3), (b, -.4))]; [X.add(p49(tick(1300 + 22 * i)), p + .04 + .105 * i, .030, .2) for i in range(int((q - p - .1) / .105)) if min(abs(p + .04 + .105 * i - a), abs(p + .04 + .105 * i - b)) > .09]
# ---- the lights ----
p, q = S('come'); [X.add(two(under(glass(m2(k), 1.6), 5200)), p + .16 + t, .075 + .012 * i, x_) for i, (k, t, x_) in enumerate(((74, 0, -.7), (75, .16, -.4), (80, .30, .4), (81, .42, .7), (86, .52, -.2)))]; chord([26, 38, 44], p, q - p - .05, -31.0, 11, .7, trem=8.0, att=.4, rel=.08)
p, q = S('lights'); st, rg, mv = lights.at(12) - .02, lights.at(13) + .02, lights.at(16) - .05; night(p, st, -28.5, tk=1.0, kick=.35); night(mv + .02, q, -27.5, tk=1.2, kick=.6)
X.add(two(boom(1.2, 44)), st, .20, 0); chord([38, 45, 51], st + .04, mv - st - .05, -36.0, 13, .5, att=1.2, rel=.05); [X.add(two(under(crunch(.16), 2600)), p + .20 + .19 * i, .030, (.6, .3, .7)[i % 3]) for i in range(int((st - p - .25) / .19))]; [X.add(two(under(crunch(.16), 2600)), mv + .08 + .19 * i, .040, (.5, .2, .4)[i % 3]) for i in range(int((q - mv - .1) / .19))]
RG = [rg + .02 + .62 * i for i in range(4) if rg + .62 * i < mv - .1]; far = far50(ringt50(.31, 2, phone=False), 2600, .55); song(far, RG[0], mv - .02, -28.0, cut=True); [bzz(t, .26 - .02 * i, .40, -.25, 11 + i) for i, t in enumerate(RG)]
p, q = S('stay'); X.add(boom(1.8, 42), p + .01, .40, 0); X.add(two(orch_hit(m2(38), .5)), p + .01, .07, 0); chord([26, 38, 44, 50], p + .05, q - p - .1, -33.0, 15, .5, trem=11.0, att=.02, rel=.08); X.add(breath_in(.5), t4.t1 + .02, .09, 0)
p, q = S('dont'); [X.add(two(crunch(.10)), p + .04 + .122 * i, .20 - .014 * i, (-.2, .2)[i % 2]) for i in range(10)]; X.add(two(leaves(q - p, 7)), p, .16, 0); part(elb50, 0, q - p, .22, p, -26.0, tail=0, tk=1.4, kick=.6, seed=3); [X.add(p49(boing(300 - 40 * i, .22)), p + .24 + .26 * i, .035, .3) for i in range(3)]
p, q = S('three'); e = p49(diesel44(q - p + .2, 26.0, 4)); X.add(two(under(e, 700)) * np.interp(np.arange(len(e)) / SR, [0, .3, q - p], [.9, .8, .06])[:, None], p, .16, .4); lt_ = LT(.46, 'glass', 2.0); M.add(lt_[:int((q - p + .1) * SR)], p + .06, .11, .2); [X.add(two(lampclick()), three.at(3) - .02, .05, .4) for _ in (0,)]; chord([38, 45], p, q - p - .05, -34.0, 17, .4, att=.3, rel=.1)
# ---- morning ----
p, q = S('sunrise'); a = three.at(11) - .06; F0 = S('24h')[0] + .16; day(p, F0, -26.0, p, .40, comp=1.0, kick=.6, clap_=.8, lead='marimba', tk=1.0); X.add(two(cymbals(1.4, 5)) if 'cymbals' in globals() else two(shimmer([m2(k) for k in (62, 66, 69, 74, 78)], .05, 1.2)), p, .12, 0); X.add(p49(ding(m2(90))), a, .16, .4); X.add(shouting('ep50', .9, 5, n=3, name='alone'), a + .02, .035, -.2)
p, q = S('mycar'); [X.add(two(filt(rub(.10, 1100, 6800), 6200)), p + .02 + .121 * i, .11, .2 * (-1) ** i) for i in range(int((q - p) / .121))]
p, q = S('24h'); X.add(two(thump(60)), F0, .40, -.1); X.add(two(under(poof(.4), 1800)), F0, .20, -.1); X.add(two(twang(150, .5)), F0 + .02, .05, -.1); [X.add(two(snoring(.61, 3 + i)), t, .070, -.3) for i, t in enumerate((F0 + .40, F0 + 1.38)) if t + .5 < q + .2]; [X.add(tick(1500 - 300 * (i % 2)), F0 + .22 + .42 * i, .035, -.7) for i in range(4)]
KN = [p49(knock11(i, .10)) for i in range(3)]
# ---- and who it is ----
p, q = S('open'); lt = p + .48; X.add(doorcreak49(.50, 6), p + .04, .16, .3); chord([38, 45, 51, 56], p, lt - p + .05, -28.0, 19, .9, trem=13.0, att=.03, rel=.05); chord([46, 53, 58, 62, 65], lt, q - lt + .1, -28.0, 21, .9, att=.05, rel=.2); X.add(two(shimmer([m2(k) for k in (70, 74, 77, 82)], .045, 1.2)), lt, .09, .3)
HB = .90; H0 = her.t0 - .06; H1 = number.at(3) - .05; m_ = Mix(H1 - H0 + .3); tt = 0.0
for f, b in LIGHT: m_.add(norm(epiano(f * 2, 2.4)), tt, .50, 0); m_.add(glass(f * 4, 2.0), tt, .10, .2); tt += b * HB
song(reverb(m_.b, 1.8, .6, 5200, .30, 23), H0, H1, -29.0, cut=False, fade=.05)      # the six notes, and this time one hears that they are kind
[chord(c_, H0 + b0 * HB, (b1 - b0) * HB, -31.5, 23 + i, .8, att=.18, rel=.25) for i, (c_, b0, b1) in enumerate((((46, 53, 58, 62), 0, 2), ((48, 55, 60, 64), 2, 3), ((41, 53, 57, 60), 3, 4), ((46, 53, 58, 62), 4, 5), ((43, 50, 58, 62), 5, 6)))]
p, q = S('her1'); X.add(two(type50(7, .10, 3)), p + .10, .08, 0); p, q = S('her2'); [X.add(two(filt(rub(.12, 1100, 6800), 6200)), p + .05 + .24 * i, .10, (-.4, .5, .1)[i % 3]) for i in range(int((q - p) / .24))]; p, q = S('her3'); walk(p, q, .205, .10, 0, 21); X.add(two(peawhistle(.34, 2900.0, 30.0, 4)), her.at(10), .022, .6); [X.add(two(far50(hp, 2600, .5)), p + .30, .05, -.4) for hp in (p49(honk(330, .35)),) if False]
p, q = S('us'); X.add(two(woodcreak(.5, 150, 400, 3)), p + .05, .025, -.4)
# ---- I didn't know the number ----
p, q = S('number'); X.add(two(cloth(.2)), number.at(3) - .02, .05, .2)
p, q = S('stare'); [X.add(p49(plip(900)), p + t, .055, .0) for t in (.30, .37)]; X.add(two(snort(.24, 34, 5)), q - .30, .12, .4)
# ---- what is true ----
Z = S('true')[0]; day(Z, S('pick')[0] - .04, -30.5, Z, .40, comp=1.1, plk=.7, tk=.5, kick=.25)
p, q = S('true'); a, z = true.at(1), true.at(6); X.add(two(card50s()), a, .34, 0); X.add(two(cloth(.2)), p, .06, 0); [X.add(two(filt(scribble(.30, 4 + i), 5200)), z - .02 + .30 * i, .075, .15) for i in range(3)]; X.add(p49(shutter()), true.at(3) - .02, .05, -.2)
p, q = S('rule'); a, b = rule.at(4), rule.at(10); [X.add(two(under(glass(m2(k), 1.6), 5600)), a + .08 * i, .085, x_) for i, (k, x_) in enumerate(((74, -.7), (78, -.3), (81, .1), (83, .4), (86, .7)))]; X.add(p49(ding(m2(86))), rule.at(7), .08, .4); [X.add(two(dtmf(x_, y_, .10)), b - .02 + .15 * i, .085, -.2) for i, (x_, y_) in enumerate(((852, 1477), (697, 1209), (697, 1209)))]; X.add(p49(pop(420)), b - .06, .10, -.2)
p, q = S('pick'); a = rule.at(20) + .06; song(ringt50(.31, 2), p + .02, a, -27.5, cut=True); [bzz(p + .62 * i, .30, .40, 0, 21 + i) for i in range(4) if p + .62 * i < a - .2]; X.add(two(pickup5()), a - .01, .22, .2); X.add(two(ding(m2(81))), a + .03, .07, 0); chord([46, 53, 58, 62], a + .05, q - a, -33.0, 31, .7, att=.1, rel=.2)
# ---- the unknown number is you ----
p, q = S('last'); send = end.t1 + .30; ltz = Mix(TOT - p); tt = 0.0
for f, b in LIGHT: ltz.add(glass(f * 2, 2.2), tt, .8, 0); tt += b * .60
song(reverb(ltz.b, 2.0, .6, 5200, .34, 23), p + .05, TOT, -28.5, cut=True); [chord(c_, p + a_, d_, -32.0, 33 + i, .7, att=.12, rel=.2) for i, (c_, a_, d_) in enumerate((([38, 50, 57, 62], .0, 1.2), ([41, 48, 57, 60], 1.2, .9), ([46, 53, 58, 62], 2.1, 1.1), ([38, 45, 50, 57], 3.2, TOT - p - 3.2)))]
X.add(two(type50(12, .068, 6)), send - 1.0, .12, 0); X.add(two(sent50(.42)), send - .02, .16, -.2); X.add(p49(ding(m2(86))), send + .40, .07, -.6); bzz(send + .50, .10, .40, -.6, 31); X.add(two(pop(620)), TOT - .93, .06, 0); X.add(two(housefire(q - p + .1, 9)) * .8 if 'housefire' in globals() else 0, p, .022, -.6)
K.dip(E.KN50[0] - .30, E.KN50[2] + .42, .05); [X.add(y, t, .42 + .05 * i, .3) for i, (y, t) in enumerate(zip(KN, E.KN50))]      # after the dip, so that there is nothing but the door
K.dip(number.t0 - .05 if False else number.at(3) - .06, S('stare')[1] - .33, .55)
if __name__ == '__main__': K.finish('ep50', {'hook': 12, 't1': 13, 't2': 13, 't3': 13, 't4': 13, 'lights': 11, 'her': 11, 'number': 13, 'end': 12, 'three': 13}, ((three, 13, .35), (three, 14, .35), (three, 15, .30)))
