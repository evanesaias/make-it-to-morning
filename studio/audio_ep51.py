from sound_curl import *
from sound_tent import blizzard, rustle
from sound_boots import diesel44
from sound_leap import cloth
from sound_river import plopp
from sound_rollbed import barefoot
from sound_elbert import card50s, type50
import ep51 as E
# The brooms are the drums. They sweep fifteen radians a second in the picture, and everything that has a beat here has theirs. In the night a bass and a fiddle play over them in minor. Every car that comes to a stand gives one note, and the six of them are the tune of the light; at sunrise the bagpipes play it. While the lady shouts, and when the car stops, there is no music at all.
R0 = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
ROOM['soft'] = ROOM['narrator']; EFFECT['soft'] = R0; GAIN['soft'] = 1.05
ROOM['skip'] = (1.0, .20, 4600, .12); EFFECT['skip'] = lambda x: np.tanh((x + .45 * filt(x, 2200, 'high')) * 9) / 9; GAIN['skip'] = 1.22
K = Kit(E); X, M, B, at, L, song, chord = K.X, K.M, K.B, K.at, E.L, K.song, K.chord; TOT = K.TOT; clamp, lerp, ramp = E.clamp, E.lerp, E.ramp
hook, title, bridge, slide_, sweep_, who_, window, lady, light, stop, stay, all_, sun, aim, list_, end = [L[k] for k, _, _ in E.PLAN]; we = lambda l, i: l.words[i][2]; S = lambda k: at['s_' + k + '51']; INCH = E.INCH
def loop(x): x = two(x); n = int(TOT * SR); f = int(.4 * SR); y = x[:-f].copy(); w = np.linspace(0, 1, f)[:, None]; y[:f] = y[:f] * w + x[-f:] * (1 - w); return y[np.arange(n) % len(y)]
def env(x, a, pts): t = np.arange(len(x)) / SR + a; e = np.interp(t, [q[0] for q in pts], [q[1] for q in pts]); return x * (e[:, None] if x.ndim == 2 else e)
def levels(D): out_ = []; [out_.extend(((p, D.get(k[2:-2], 0)), (q - .012, D.get(k[2:-2], 0)))) for k, (p, q) in at.items()]; return out_
def tune(a, b, db, major=False, **k): song(tune51(a / BT51, b / BT51 + .01, major, **k), a, b, db, cut=True)      # seconds a to b, on the beat of the brooms
def ice(x, t, g, pan=0.0): X.add(p49(x) if np.ndim(x) == 1 else x, t, g, pan)
# ---- the wind in the steel, the engine, the slide ----
wd = unit(loop(blizzard(11.0, 61, .4))); wd = wd - .5 * np.stack([filt(wd[:, i], 150) for i in (0, 1)], 1); B.b += env(wd, 0, levels(dict(road=.05, tire=.03, title=.13, late=.10, slide=.09, brooms=.03, one=.10, window=.10, lady=.07, feet=.08, slows=.09, hurry=.06, inch=.05, belt=.07, next=.08, all=.08, scratch=.05, under=.05, last=.06)))
eg = np.asarray(diesel44(6.0, 33.0, 7)); eg = eg.mean(1) if eg.ndim == 2 else eg; eg = unit(loop(filt(eg, 900) + .25 * filt(eg, 2600))); off = slide_.at(2); LV = dict(road=.17, tire=.05, water=.05, brake=.03, slow=.03, late=.08, gas=.05, steer=.018, hear=.012, brooms=.012); B.b += env(eg, 0, levels(LV)) * np.interp(np.arange(len(eg)) / SR, [0, off, off + .5, TOT], [1, 1, .55, .55])[:, None]
B.b += env(eg, 0, [(0, 0), (end.t1 - .15, 0), (TOT - .02, .15), (TOT, .15)])      # and here comes the next one, from behind us
X.add(two(hush51(3.0, hook.at(5) + .08)), 0, .17, 0)      # tires on a wet road, until they are not
st = np.concatenate([stone51(INCH - 13.4 - 3.1, 1.0, .92, 3) * .92, stone51(3.1, .92, .05, 4)]); q_ = np.zeros(int(TOT * SR)); i = int(13.4 * SR); q_[i:i + len(st)] += st[:len(q_) - i]; q_ = np.stack([q_, q_], 1); B.b += env(q_, 0, levels(dict(late=.05, gas=.06, steer=.06, slide=.17, hear=.05, brooms=.07, one=.14, window=.10, lady=.05, far=.06, feet=.05, there=.05, slows=.15, hurry=.07, inch=.16)))
sw = two(sweeping51(sweep_.at(3) - .10, INCH - sweep_.at(3) - .15)); q_ = np.zeros((int(TOT * SR), 2)); i = int((sweep_.at(3) - .10) * SR); q_[i:i + len(sw)] += sw[:len(q_) - i]; q_ = unit(q_); B.b += env(q_, 0, levels(dict(hear=.22, brooms=.26, one=.22, window=.20, lady=.10, far=.15, feet=.06, there=.09, slows=.30, hurry=.20, inch=.26)))
# ---- the road looks wet ----
p, q = S('road'); X.add(boom(1.1, 48), 0, .22, 0); chord([26, 38, 45], 0, S('tire')[0] - .02, -31.0, 2, .6, trem=5.0, att=.08, rel=.05); X.add(p49(glass(m2(81), 1.6)), .06, .06, .3); X.add(p49(glass(m2(74), 1.6)), .52, .05, -.3)
p, q = S('tire'); a = hook.at(6) - .12; z = hook.at(5) + .08; [X.add(p49(glass(m2(k), 2.2)), z + .02, g, x_) for k, g, x_ in ((93, .10, .2), (98, .05, -.3))]; [X.add(p49(static(.05, 80)), a + .10 * i, .05, x_) for i, x_ in ((0, -.5), (1, .5))]; [X.add(two(buzz()), a + .10 * i, .10, x_) for i, x_ in ((0, -.5), (1, .5))]; chord([50, 57, 62], z, S('water')[0] - z, -38.0, 4, .5, trem=9.0, att=.5, rel=.05)
p, q = S('water'); [X.add(heartbeat(), p + .06 + .44 * i, .13, 0) for i in range(2)]; X.add(two(reverse_swell(ding(m2(74)), .5)), max(0, hook.at(9) - .5), .07, 0); X.add(breath_in(.4, .4), hook.at(9) + .30, .09, 0)
p, q = S('brake'); a = hook.at(12) - .04; X.add(p49(creak(.4, 160, 240, 3)), p + .02, .07, 0); chord([38, 39, 45], p, a - p, -30.0, 5, .8, trem=13.0, att=.05, rel=.03); X.add(p49(clank(190, .8)), a, .30, 0); X.add(two(buzz()), a + .02, .20, 0); X.add(two(thump(66)), a, .26, 0)
p, q = S('title'); X.add(boom(1.6, 46), p + .06, .32, 0); M.add(two(bell(m2(50), 3.0)), p + .06, .12, 0); M.add(lighttune(.52, 'glass', 2.0)[:int((q - p + .5) * SR)], p + .16, .085, 0)
# ---- why ----
C0 = S('cut')[0]; tune(C0, S('late')[0] - .02, -28.5, off=1.0, lead='marimba')
p, q = S('cut'); X.add(crackle_ice(.35, 3), p + .02, .09, .4); X.add(crackle_ice(.6, 8), we(bridge, 2) + .04, .13, .5); [X.add(two(whoosh(.40)), bridge.at(5) - .06 + .16 * i, .045, x_) for i, x_ in enumerate((.3, .5, .1, .6))]; [X.add(two(blip(240 + 30 * i, .07)), p + .30 + .24 * i, .04, -.5) for i in range(3)]
p, q = S('slow'); a, b = bridge.at(12) + .10, bridge.at(15) + .16; n = int(1.35 * SR); f_ = np.linspace(150, 74, n); X.add(two(filt(np.tanh(2 * np.sin(2 * np.pi * np.cumsum(f_) / SR)) * adsr(1.35, .05, .2), 700)), p + .10, .055, -.2); X.add(p49(ding(m2(86))), a, .12, -.3); X.add(two(whoosh(.24)), b - .34, .08, 0); X.add(two(buzz()), b, .16, -.2)
p, q = S('late'); X.add(pass_by(q - p, 140, 1700, 3, 1), p, .30, .3); X.add(p49(boing(120, .5)), p + .36, .06, .7); [X.add(p49(knock(330 + 60 * i, .1)), p + .42 + .06 * i, .07, .8) for i in range(3)]
# ---- foot off the gas, eyes where he wants to go ----
p, q = S('gas'); X.add(p49(creak(.3, 220, 170, 5)), slide_.at(2) - .06, .06, 0); X.add(p49(knock(150, .18)), slide_.at(2) + .22, .16, -.2); X.add(p49(ding(m2(86))), slide_.at(4), .13, .3); chord([38, 45, 50, 57], p, S('slide')[0] - p, -33.0, 7, .6, att=.4, rel=.1)
p, q = S('steer'); a = slide_.at(6); [X.add(tick(1300 + 40 * i), a + .055 * i, .045, 0) for i in range(9)]; X.add(p49(ding(m2(81))), a + .50, .07, 0); M.add(lighttune(.46, 'glass', 2.0)[:int((q - p) * SR)], p + .30, .10, 0); [X.add(two(filt(squeaky(.12, 420 + 50 * i, i + 3), 1800)), slide_.at(12) + .35 * i, .035, .2) for i in range(3)]
p, q = S('slide'); X.add(p49(slide_whistle(980, 420, 1.5)), slide_.at(18) - .02, .05, .2); chord([50, 57, 64, 69], p, q - p, -31.5, 9, .9, trem=4.0, att=.3, rel=.08); [X.add(p49(glass(m2(k), 1.8)), p + .15 + .42 * i, .05, (-.4, .4)[i % 2]) for i, k in enumerate((81, 88, 86, 93, 91))]
# ---- and then he hears it ----
p, q = S('hear'); chord([26, 38, 44], p, q - p, -33.0, 11, .6, trem=8.0, att=.2, rel=.05)
G0 = np.ceil(S('brooms')[0] / BT51) * BT51; tune(G0, S('window')[0], -28.0, off=.6, fid=1.0); tune(S('window')[0], S('lady')[0] - .02, -30.0, off=.4, fid=.8)
p, q = S('one'); X.add(two(owl(360)), q - .62, .05, -.6)
p, q = S('window'); X.add(two(filt(np.tanh(np.sin(2 * np.pi * np.cumsum(np.linspace(190, 240, int(.62 * SR))) / SR) * 2) + .4 * white(.62)[:int(.62 * SR)], [150, 1500], 'band') * adsr(.62, .03, .08)), window.at(1), .11, 0); X.add(two(under(knock(130, .16), 700)), window.at(1) + .60, .12, 0)
p, q = S('lady'); X.add(two(boom(.8, 60)), p, .16, 0); X.add(p49(orch_hit(m2(50), .35)), p, .055, 0); [X.add(two(filt(spoken('ep51', 'anything', 'Anything!', 'bf_isabella', 1.0), [500, 2600], 'band')), lady.t1 + .10 + .30 * i, .060 * .5 ** i, (-.6, .6)[i]) for i in (0, 1)]
# ---- a light ----
p, q = S('far'); d = S('slows')[0] - p; LT = Mix(d + 2); tt = .0
for f, b in LIGHT: LT.add(glass(f * 2, 2.4), tt, .8, 0); LT.add(norm(epiano(f, 2.2)), tt, .30, 0); tt += b * .80
song(reverb(LT.b, 2.2, .7, 5200, .4, 23), p + .06, p + d, -29.0, cut=True); [chord(c_, p + a_, d_, -32.5, 13 + i, .6, att=.25, rel=.25) for i, (c_, a_, d_) in enumerate((([38, 50, 57, 65], .0, 1.6), ([36, 48, 55, 64], 1.6, 1.4), ([34, 46, 53, 62], 3.0, 1.2), ([38, 45, 50, 57], 4.2, d - 4.2)))]
p, q = S('feet'); [X.add(barefoot(i + 1, .25), p + .10 + .30 * i, .10, (-.2, .2)[i]) for i in (0, 1)]; X.add(p49(ding(m2(93))), p + .05, .03, .4)
# ---- hard! ----
tune(S('slows')[0], INCH, -26.5, off=.7, fid=1.2, drums=.55); trim = lambda x: x[max(0, int(np.argmax(np.abs(x) > .05 * np.abs(x).max())) - 200):]; hd, hh = (trim(spoken('ep51', n_, w_, 'bf_isabella', v_)) for n_, w_, v_ in (('hard', 'Hard!', .95), ('hurryhard2', 'Hurry, hard!', 1.18))); lou = lambda x: np.tanh(unit(x) * 3) / 3
X.add(two(reverb(filt(lou(hd), [350, 5200], 'band'), .9, .2, 4200, .25, 5)[:, 0]), S('hurry')[0] - .06, .24, 0)
p, q = S('inch'); X.add(p49(squeak(.16, 1500)), INCH - .12, .05, -.2); X.add(tok51(74), INCH, .20, 0); a = stop.at(9) - .02; [X.add(tick(2000), a + .10 * i, .10, (-.1, .1)[i]) for i in (0, 1)]; X.add(p49(ding(m2(88))), a + .22, .09, 0); [X.add(p49(plip(700 + 90 * i)), INCH + 1.0 + .13 * i, .045, .4) for i in range(5)]; X.add(breath_out(.9), stop.t1 + .10, .12, -.3)
# ---- stay in the car ----
tune(S('belt')[0], S('next')[0], -30.0, off=1.0, bass_=.9); a, b, g = stay.at(4), stay.at(6) - .02, stay.at(8) - .04; p, q = S('belt'); [X.add(p49(ding(m2(k))), t, .08, -.4) for k, t in ((79, a), (83, b), (86, g))]; X.add(two(beltreel(.35)), b - .42, .07, -.2); X.add(two(buckle()), b - .06, .22, -.2); [X.add(two(blinker(.30, .25)), g + .5 * i, .10, .1) for i in range(int((S('next')[0] - g) / .5) + 1) if g + .5 * i < S('next')[0] - .1]
p, q = S('next'); tune(p, q, -27.0, off=.6, fid=1.1, drums=.4); X.add(two(stone51(q - p, .7, 1.0, 9)) * np.linspace(.15, 1, int((q - p) * SR))[:, None], p, .30, 0); X.add(two(sweeping51(p, q - p)) * np.interp(np.arange(int((q - p + .3) * SR)) / SR, [0, q - p], [.2, 1])[:, None], p, .22, 0); X.add(p49(toot(640, .30)), p + .95, .06, .1); X.add(p49(toot(640, .34)), p + 1.32, .09, 0)
p, q = S('all'); T_ = [all_.at(2) - .30, all_.at(6) - .30, all_.at(8) - .10, all_.at(9) + .12, all_.at(9) + .46]; tune(p, q, -29.0, off=.6, fid=.7); X.add(two(sweeping51(p, q - p)), p, .12, 0)
[(X.add(two(stone51(.60, 1.0, .1, 20 + i)), z, .17, x_), X.add(tok51(k), z + .50, .24, x_), X.add(p49(glass(m2(k + 12), 1.2)), z + .50, .07, x_)) for i, (z, k, x_) in enumerate(zip(T_, (81, 79, 76, 77, 74), (-.5, -.2, .4, .3, .1)))]
p, q = S('scratch'); tune(p, q, -30.5, off=1.1, bass_=.8); X.add(two(filt(bubbling(.55, 14, 300, 900, 4), 2600)), p + .50, .08, 0); [X.add(two(blinker(.30, .28)), p + .56 * i, .05, (-.5, .5)[i % 2]) for i in range(int((q - p) / .56))]; X.add(p49(chomp()), p + 1.5, .05, .2); X.add(two(filt(laughter([0, .16, .30, .43], 'him', 3), 3000)) if False else two(mumble(.6, 170, 6)), p + 1.25, .03, .3)
# ---- sunrise ----
p, q = S('under'); PB = np.ceil(S('rings')[0] / BT51) * BT51; a = sun.at(1); chord([50, 57, 62], p, a - p, -34.0, 19, .5, att=.2, rel=.3); chord([50, 57, 62, 66, 69, 74], a, PB - .62 - a, -30.0, 21, .9, att=1.2, rel=.2); X.add(two(shimmer([m2(k) for k in (62, 66, 69, 74, 78, 81, 86)], .09, 1.8)), a + .05, .10, 0); [X.add(two(chirps(3 + i, 3200 + 400 * i, 30 + i)), p + .5 + .8 * i, .035, (-.5, .5, 0)[i]) for i in range(3)]; X.add(two(cloth(.3)), sun.at(3) - .2, .06, 0)
X.add(two(wheeze51(.62)), PB - .62, .16, 0); [X.add(two(snare(.10, 60 + i)), PB - .34 + .042 * i, .05 + .012 * i, .2) for i in range(8)]
A1 = S('list')[0]; P0 = np.round(PB / BT51); y = tune51(0, (A1 - PB) / BT51 + .01, True, lead='pipes', drums=1.0, off=.4, bass_=1.0); song(y, PB, A1, -23.5, cut=True); X.add(p49(cymbals(1.6, 3)), PB, .16, 0); X.add(p49(bassdrum(1.2, 1.0)), PB, .30, 0); X.add(shouting('ep51', 1.5, 7, n=9), PB + .10, .075, 0)
p, q = S('rings'); X.add(p49(knock(260, .15)), p + .62, .14, .1); X.add(p49(knock(420, .08)), p + .98, .12, .3)
p, q = S('aiming'); X.add(p49(ding(m2(93))), aim.at(6) + .06, .10, 0); [X.add(two(under(thump(88), 1200)), np.ceil(p / BT51) * BT51 + BT51 * 2 * i, .20, (-.4, .4)[i % 2]) for i in range(2)]
# ---- the list ----
p, q = S('list'); W3 = [list_.at(14) - .06, list_.at(16) - .06, list_.at(18) - .06]; X.add(two(wheeze51(.80, False)), p - .01, .085, 0); tune(p + .42, W3[2], -30.5, True, off=1.1, bass_=.9); X.add(two(cloth(.2)), p + .04, .07, -.4); X.add(two(card50s()), list_.at(2) + .10, .30, -.2); [X.add(two(filt(scribble(.24, 5 + i), 5200)), t, .06, -.3) for i, t in enumerate((list_.at(7) - .1, list_.at(7) + .2, list_.at(11), list_.at(11) + .18))]
X.add(p49(clank(330, .7)), W3[0] + .12, .20, .5); X.add(p49(ding(m2(79))), W3[0] + .16, .06, -.4); X.add(two(under(poof(.4), 2200)), W3[1] + .12, .20, .3); X.add(two(cloth(.3)), W3[1] + .10, .10, .3); X.add(p49(ding(m2(83))), W3[1] + .16, .06, -.4); X.add(two(whoosh(.18)), W3[2], .08, -.2); X.add(p49(knock(210, .18)), W3[2] + .15, .28, -.2); X.add(two(stroke51(.22)), W3[2] + .18, .14, -.2)
z = W3[2] + .42; [X.add(p49(pop(380 + 90 * i)), z + .05 * i, .13, (-.6, .6, 0)[i]) for i in range(3)]; bl = pipes51([(0, .10, 74), (.10, .10, 78), (.20, .42, 81)], 0); X.add(cut(bl, .60, .05), z + .06, .15, 0); X.add(p49(bassdrum(1.1, .6)), z + .06, .24, 0)
# ---- now you know ----
p, q = S('last'); ltz = Mix(TOT - p); tt = .0
for f, b in LIGHT: ltz.add(glass(f * 2, 2.2), tt, .8, 0); tt += b * .52
song(reverb(ltz.b, 2.0, .6, 5200, .34, 23), p + .06, TOT, -28.0, cut=True); chord([26, 38, 45, 50], p, TOT - p, -33.0, 33, .5, att=.15, rel=.05); [X.add(two(stroke51(.24, 30 + i)), t, g, x_) for i, (t, g, x_) in enumerate(((p + .10, .13, -.4), (p + .10 + BT51, .11, .4), (end.t1 + .42, .16, -.4), (end.t1 + .42 + BT51, .16, -.4), (end.t1 + .42 + 2 * BT51, .16, -.4)) ) if t < TOT - .2]; X.add(p49(pop(620)), TOT - .93, .07, 0)
K.dip(INCH + .03, INCH + .34, .35); z = we(stop, 5) + .05; K.dip(z - .02, z + len(hh) / SR * .82, .30); X.add(two(reverb(lou(hh) + .4 * filt(lou(hh), 2400, 'high'), .6, .12, 5200, .08, 6)[:, 0]), z, .62, 0)      # everybody else is quiet while she shouts
K.dip(light.at(8) - .04, we(light, 10) + .26, .16)      # brooms and a t sound the same
if __name__ == '__main__': K.finish('ep51', {'hook': 12, 'bridge': 11, 'who': 11, 'lady': 15, 'stop': 11, 'all': 11, 'aim': 11.5, 'list': 11, 'end': 12, 'sweep': 14}, ((bridge, 0, .5), (bridge, 1, .35), (sweep_, 4, .22)))
