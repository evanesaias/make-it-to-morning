from sound_gary import *
from sound_tent import blizzard
from sound_raft import rubbery
from sound_leap import pencil10s, cloth
from sound_band import faraway, cymbals, glock
from sound_seam import ribbon45s
from sound_bin import crustcrack, wingbeats
from mixkit import at_pitch
import ep53 as E
# The tune has three whistled notes in every fourth bar. The boots whistle exactly there, so to him it is part of the tune. From the hut on nobody plays it any more, the three notes come alone, and they are not music. In the last two seconds the tune is back, and its fourth bar comes out of the snow.
R0 = lambda x: x + .35 * filt(x, 3000, 'high') - .12 * filt(x, 170)
ROOM['patrol'] = (.35, .07, 5200, .06); EFFECT['patrol'] = R0; GAIN['patrol'] = 1.04; ROOM['soft'] = (.4, .08, 5200, .05)
K = Kit(E); X, M, B, at, L, song, chord = K.X, K.M, K.B, K.at, E.L, K.song, K.chord; TOT = K.TOT
hook, gary, title, sixty, last, hut, who, cost, well, three, help_, dig, inside, not_, sled, list_, morn, sign, end = [L[k] for k, _, _ in E.PLAN]; we = lambda l, i: l.words[i][2]; S = lambda k: at['s_' + k + '53']; WH, WF, WE = E.WH, E.WF, E.WE
def loop(x): x = two(x); n = int(TOT * SR); f = int(.4 * SR); y = x[:-f].copy(); w = np.linspace(0, 1, f)[:, None]; y[:f] = y[:f] * w + x[-f:] * (1 - w); return y[np.arange(n) % len(y)]
def env(x, pts): t = np.arange(len(x)) / SR; return x * np.interp(t, [q[0] for q in pts], [q[1] for q in pts])[:, None]
def levels(D, z=0.0): out_ = []; [out_.extend(((p, D.get(k[2:-2], z)), (q - .012, D.get(k[2:-2], z)))) for k, (p, q) in at.items()]; return out_
def dg(m, t, g=.10, pan=0.0): X.add(p49(ding(m2(m))), t, g, pan)
def beats(t0, t1): return (t1 - t0) / Q53
def tune(a, b, db, b0=0, **k): song(tune53(b0, b0 + beats(a, b) + .01, **k), a, b, db, cut=True)
# ---- the air up there ----
wd = unit(loop(blizzard(11.0, 53, .22))); wd = wd - .5 * np.stack([filt(wd[:, i], 160) for i in (0, 1)], 1)
B.b += env(wd, levels(dict(boots=.05, past=.04, sign=.05, practice=.04, title=.04, count=.03, nobody=.14, lastrun=.08, wave=.05, whistle=.055, touch=.08, hut=.09, gary=.10, who=.09, far=.14, down=.08, up=.10, hole=.02, fall=.02, music=.04, three=.03, stay=.08, youare=.07, pull=.05, find=.02, air=.015, inside=.0, came=.06, left=.06, dawn=.05, morn=.05, all=.04, newsign=.04, end=.04)))
cr = unit(loop(np.asarray(crackle(6.0, 26)))); B.b += env(cr, levels(dict(list=.045, tally=.03)))
# ---- in the afternoon ----
p, q = S('boots'); tune(0, gary.t0 + .10, -24.5, 0); X.add(np.asarray(wingbeats(5, .085, 3, .5, False)), .12, .07, -.4); X.add(knock(620, .08), .57, .12, -.2); X.add(jay53s(2, 2), 1.48, .10, -.2)
p, q = S('past'); [(X.add(at_pitch(ski53(.62, 3 + i, 1.0), (1.0, .74, 1.22, .60)[i]), p + .42 * i + (0, -.06, .08, -.10)[i], (.26, .22, .22, .26)[i], (-.2, .1, 0, .2)[i]), X.add(two(whoosh((.34, .46, .30, .50)[i])), p + .42 * i + .10, .13, (-.2, .1, 0, .2)[i]), X.add(two(under(ski53(.62, 13 + i), 500)), p + .42 * i + .04, .22, 0)) for i in range(4)]; X.add(np.asarray(wingbeats(6, .075, 5, .5, True)), p + .10, .08, -.2)
p, q = S('sign'); a = gary.at(3); X.add(two(whoosh(.30)), p + .02, .09, -.2); X.add(jay53s(1, 5), p + 1.14, .07, .1); [M.add(np.asarray(norm(tuba(hz32(m_), d_))), a - .02 + g_, .17, 0) for m_, d_, g_ in ((45, .16, 0), (38, .40, .20))]; [M.add(norm(acc8(m_, .34, 9, .85, 5400, m_)), a + .18, .055, .1) for m_ in (62, 66, 69)]
p, q = S('dummy'); X.add(p49(slide_whistle(620, 330, .22)), p, .06, 0); a = gary.at(6); X.add(p49(squeaky(.16, 640, 4)), a - .02, .10, .3); X.add(two(np.asarray(snowslide(.4))), p, .05, -.3); chord([38, 45, 54], p, q - p, -34.0, 3, .6, att=.03, rel=.05); X.add(p49(boing(190, .5)), a + .02, .05, .4)
p, q = S('practice'); tune(p + .02, q - .02, -29.0, 4, wh=None, lead=('acc',), perc=.6); [X.add(two(knock(300 + 40 * i, .12)), t - .02, .16, -.1) for i, t in enumerate((gary.at(9), gary.at(10) + .18, gary.at(13) + .02))]; X.add(p49(pop(520)), gary.at(16) - .06, .10, .3)
p, q = S('title'); X.add(boom(1.6, 46), p + .06, .30, 0); M.add(two(bell(m2(50), 3.0)), p + .06, .11, 0); M.add(lighttune(.36, 'glass', 2.0)[:int((q - p - .1) * SR)], p + .14, .070, 0)
p, q = S('count'); tune(p + .04, q - .02, -28.5, 0, perc=.9)
for i, (k, s_, y_, a) in enumerate(E.SK53): X.add(ski53(.70, 21 + i, .8), p + a + .08, .15, (-.3, .2)[i % 2]); X.add(hihi53(i), p + a + .22, (.085, .080, .080, .080, .045, .20)[i], (-.5, .3, -.3, .5, -.2, .1)[i]); X.add(p49(woodblock(900 + 50 * i, .07)), p + a + .52, .07, .1)
p, q = S('nobody'); a = sixty.at(9); X.add(np.asarray(faraway(hihi53(1), 1500))[:int(1.3 * SR)], p + .02, .05, .6); X.add(p49(pop(300)), a - .05, .11, 0); M.add(norm(tuba(hz32(33), .5)), a + .02, .12, 0)
# ---- the last run: the tune, and the fourth bar comes out of the snow ----
p, q = S('lastrun'); T0 = WH[0] - 12 * Q53; b0 = 0
while T0 < p + .02: T0 += Q53; b0 += 1
song(tune53(b0, 12, wh=None, tail=.35), T0, WH[0] + .30, -26.0, fade=.25); X.add(ski53(1.5, 41, 1.0), p - .10, .16, 0); X.add(skistop53(.35, 4), p + .55, .06, .2)
p, q = S('wave'); X.add(ski53(1.1, 42, 1.0), p + .10, .24, .1)
[(X.add(fwee53('snow', 1 + i, .30), w, .34, .05), None) for i, w in enumerate(WH)]
p, q = S('touch'); song(tune53(16, 16 + beats(WH[0] + 4 * Q53, q) + .1, wh=None), WH[0] + 4 * Q53, q, -26.0, cut=True); X.add(ski53(1.4, 43, 1.0), p - .1, .14, 0); X.add(p49(pop(620)), p + .10, .08, .3)
# ---- at the bottom ----
p, q = S('hut'); X.add(ski53(.8, 44, 1.0), p, .16, -.5); X.add(skistop53(.60, 7), p + .54, .30, -.4); song(tune53(20, 24, wh=None, lead=('acc',), perc=0, when=lambda b: (b - 20) * Q53 * (1 + .16 * (b - 20))), p, hut.at(6) - .02, -29.0, cut=True); chord([38, 44], hut.at(6), q - hut.at(6), -33.0, 7, .4, trem=7.0, att=.10, rel=.05); X.add(two(woodcreak(.7)), p + 1.15, .035, .4)
p, q = S('gary'); a = hut.at(16); chord([33, 39, 45], p, a - p - .06, -31.0, 9, .5, trem=9.0, att=.40, rel=.02); X.add(two(reverse_swell(np.asarray(cymbals(.7, 3, .5)))), max(p, a - .72), .10, 0); [M.add(norm(acc8(m_, .95, 16, .80, 5200, m_)), a - .02, .085, x_) for m_, x_ in ((57, -.2), (60, .2), (63, 0), (66, .1))]; X.add(boom(1.5, 44), a - .02, .34, 0); X.add(p49(squeaky(.20, 520, 9)), a + .30, .05, .2)
p, q = S('who'); a = who.at(4); [X.add(two(heartbeat()), p + .10 + .74 * i, .16, 0) for i in range(2)]; X.add(two(under(whoosh(.24), 1400)), a - .06, .14, .2); chord([32, 38, 44, 51], a - .02, q - a + .10, -30.0, 11, .8, trem=11.0, att=.03, rel=.25)
p, q = S('far'); [X.add(fwee53('far', 1 + i, .28), w, .30, .45) for i, w in enumerate(WF)]; X.add(two(heartbeat()), p + .55, .12, 0)
# ---- one minute, eleven minutes ----
p, q = S('down'); X.add(p49(slide_whistle(1500, 380, .86)), p + .08, .075, 0); X.add(ski53(.95, 45, 1.0), p + .04, .16, .2); X.add(p49(clink(2500)), cost.at(3) - .04, .14, -.3)
p, q = S('up'); n0, n1 = p + .10, cost.at(9) + .10; [X.add(p49(woodblock(520 + 34 * i, .10)), n0 + (n1 - n0) * i / 10, .10 + .006 * i, -.3) for i in range(11)]; t = p + .06; i = 0
while t < q - .1: X.add(two(steps52(1, .3, 20 + i, .8)), t, .17, .2); t += .235; i += 1
chord([38, 45, 50, 57], p, q - p, -30.5, 13, .7, trem=8.0, att=.5, rel=.05); X.add(boom(1.0, 52), n1, .20, 0)
# ---- how such a hole works ----
p, q = S('hole'); a = well.at(7); X.add(ski53(1.7, 46, .6), p - .2, .13, -.5); song(tune53(0, 3.4, wh=None, lead=('pizz',), perc=.5, comp=.5), p + .04, a - .08, -31.0, cut=True); X.add(np.asarray(crustcrack(.8, 3)), a - .06, .14, -.1); X.add(two(under(snowslide(.6), 900)), a, .16, 0); chord([38, 44, 50], a, q - a, -32.0, 15, .6, att=.05, rel=.05); X.add(p49(pop(420)), a + .24, .10, -.2)
p, q = S('fall'); a = well.at(12) - .16; X.add(p49(slide_whistle(1100, 260, .48)), a, .095, -.2); X.add(snow_thud(1.0), a + .50, .60, -.1); X.add(two(np.asarray(snowslide(.9))), a + .62, .24, -.1); X.add(p49(squeaky(.12, 520, 5)), a + .60, .06, -.2); b = well.at(17) - .06; [X.add(p49(pop(420 + 22 * i)), b + .03 * i, .045, -.6 + .12 * i) for i in range(10)]; [X.add(two(click(900)), b + .42 + .045 * i, .13, -.6 + .12 * i) for i in range(9)]; X.add(two(under(knock(120, .3), 600)), b + .84, .20, 0); chord([38, 44, 50], b, q - b, -31.5, 17, .6, trem=8.0, att=.06, rel=.06)
# ---- three of anything ----
p, q = S('music'); a = three.at(2) - .02; e = three.at(3) + .26; [M.add(norm(glock(hz32(m_), .9)), p + .06 + .12 * i, .12, x_) for i, (m_, x_) in enumerate(((86, -.4), (90, 0), (93, .4)))]; X.add(two(buzz()), a, .13, 0); X.add(two(stamp_()), a, .16, 0); [X.add(p49(twang(150 - 14 * i, .4)), e + .05 * i, .06, -.4 + .2 * i) for i in range(4)]
p, q = S('three'); h = three.at(11) - .05; [X.add(fwee53('snow', i + 4, .10), p + .02 + .075 * i, .13, (-.4, 0, .4)[i]) for i in range(3)]; [X.add(p49(ding(m2(86))), p + .32 + .075 * i, .10, (-.4, 0, .4)[i]) for i in range(3)]; [X.add(p49(norm(woodblock(430, .16))), p + .62 + .075 * i, .16, (-.4, 0, .4)[i]) for i in range(3)]; X.add(boom(1.4, 50), h, .34, 0); X.add(two(stamp_()), h, .24, 0); chord([38, 45, 50, 57, 62], h, q - h, -29.0, 19, .9, trem=13.0, att=.02, rel=.08)
# ---- he is the help: the tune of the light, on low strings ----
p, q = S('stay'); X.add(two(dtmf(440, 480, .32)), p + .16, .025, .6); X.add(two(dtmf(440, 480, .32)), p + 1.02, .025, .6); a = help_.at(2) + .05; X.add(p49(pop(300)), a, .10, .2); X.add(p49(pop(620)), help_.at(5) + .02, .12, .2); dg(86, help_.at(5) + .06, .08, .3)
CL = [(62, .5), (69, 1.5), (67, .5), (64, .5), (65, 1.0), (62, 2.0)]; g = 0; T1 = S('stay')[0] + .10; TE = S('find')[0]
for m_, bt in CL:
    d_ = bt * .52
    if T1 + g < TE - .05: chord([m_ - 24, m_ - 12], T1 + g, min(d_ + .10, TE - T1 - g), -26.5, 21 + int(g * 10), .85, att=.05, rel=.06)
    g += d_
chord([38, 45, 50], T1, TE - T1, -31.0, 23, .7, att=.3, rel=.05); p, q = S('youare'); X.add(boom(1.3, 48), help_.at(10) - .04, .24, 0); X.add(p49(clank(520, .5)), help_.at(10) - .02, .04, .5)
p, q = S('pull'); a = dig.at(1) + .10; X.add(p49(rubbery(.30, 210, 4)), p + .04, .10, 0); X.add(two(buzz()), a, .15, 0); X.add(two(stamp_()), a, .18, 0)
p, q = S('find'); h = dig.at(6) - .04; a = dig.at(7) - .06; X.add(fwee53('snow', 8, .20), p + .03, .07, 0); X.add(p49(clink(2300)), h, .14, 0); t = a
i = 0
while t < q - .10: X.add(dig53(1 + i), t, .34, -.5 + .10 * i); t += .235; i += 1
[X.add(two(heartbeat()), p + .10 + .62 * i, .10, 0) for i in range(3)]; chord([38, 45, 50, 57], p, q - p, -29.5, 25, .8, trem=9.0, att=.10, rel=.05)
p, q = S('air'); X.add(two(np.asarray(scrape_snow(.30, 6))), p + .06, .26, -.3); X.add(two(np.asarray(snowslide(.4))), p + .20, .14, 0); X.add(np.asarray(gasp(.50, 3, .10)), dig.at(13) + .32, .16, .1); chord([43, 50, 55, 62], p, q - p, -29.0, 27, .8, att=.10, rel=.10)
# ---- from in there ----
p, q = S('inside'); e = inside.t1; pu = e + .10; op = pu + .34
hb = Mix(q - p + 1); [hb.add(two(heartbeat()), .10 + .70 * i, .9) for i in range(int((pu - p) / .70) + 1)]; X.add(np.stack([filt(hb.b[:, i], 420) for i in (0, 1)], 1), p, .22, 0); low = filt(np.random.default_rng(7).normal(0, 1, int((op - p) * SR)), [40, 260], 'band'); B.add(two(low / np.abs(low).max()) * np.linspace(1, .3, len(low))[:, None], p, .045)
t = p + .55; i = 0
while t < pu - .1: y = np.asarray(dig53(3 + i)); v = E.ramp(t, p + .5, pu); X.add(np.stack([filt(y[:, k], 320 + 1500 * v ** 2) for k in (0, 1)], 1), t, .08 + .26 * v, .2); t += .30 - .06 * v; i += 1
X.add(snow_thud(.6), pu - .02, .26, .1); X.add(dig53(8), pu, .22, .1); X.add(two(np.asarray(snowslide(.9))), pu + .02, .26, .1); X.add(two(np.asarray(snowslide(.8))), op - .06, .20, 0)
LT = Mix(q - op + 2.5); tt = .0
for f, bt in LIGHT: LT.add(glass(f * 2, 2.2), tt, .8, 0); LT.add(norm(epiano(f, 2.0)), tt, .3, 0); tt += bt * .40
song(reverb(LT.b, 2.0, .6, 5200, .4, 23), op + .02, S('not')[0] + .04, -25.0, cut=True); chord([38, 50, 57, 62, 66], op, S('not')[0] - op + .02, -28.0, 29, .8, att=.20, rel=.05)
p, q = S('not'); X.add(p49(plip(900)), not_.t1 + .10, .06, .1); a = not_.t1 + .22; X.add(two(whoosh(.40)), a, .11, 0); [M.add(pizz(m_, .5), a + .42 + .11 * i, .12, 0) for i, m_ in enumerate((57, 50))]; X.add(p49(squeaky(.08, 900, 3)), a + .58, .025, 0)
# ---- two minutes before him ----
p, q = S('came'); song(tune53(0, 3.2, wh=None, lead=('clar',), comp=.5, perc=.4, bass_=.7), p, q, -31.0, cut=True); X.add(p49(pop(520)), p + .04, .08, 0); X.add(two(np.asarray(rub(.16))), p + .6, .06, -.2)
p, q = S('left'); a = sled.at(7) - .10; f0 = sled.at(8) + .10; X.add(sledgo53(1.15), a, .30, .3); X.add(p49(slide_whistle(780, 1500, .46)), a + .06, .055, .2); X.add(p49(slide_whistle(900, 300, .36)), f0 + .02, .045, .5); X.add(snow_thud(1.0), f0 + .42, .52, 0); X.add(two(np.asarray(snowslide(.8))), f0 + .46, .18, 0); X.add(fwee53('snow', 11, .16), f0 + .86, .13, 0)
# ---- in the hut ----
p, q = S('list'); a, b = list_.at(3), list_.at(5) - .06; [M.add(norm(epiano(hz32(m_), 1.8)), p + .10 + .42 * i, .055, x_) for i, (m_, x_) in enumerate(((50, -.2), (57, .1), (62, 0)))]; M.add(norm(clar(hz32(57), .5, bright=.35)), a + .10, .050, -.3); X.add(np.asarray(pencil10s(.16, 2)), b, .13, -.2); dg(86, b + .10, .11, -.1); dg(93, b + .16, .05, -.1)
p, q = S('dawn'); g = 0
for f, bt in LIGHT:
    if g < q - p - .1: M.add(two(mbox(f * 2, 1.7)), p + .04 + g, .085, 0)
    g += bt * .30
X.add(two(np.asarray(cloth(.30, 5))), list_.at(8) - .16, .09, .2); X.add(np.asarray(ribbon45s(.30, 1.0, 3)), list_.at(8) + .02, .05, .2); chord([50, 57, 62, 69], p, q - p, -31.0, 31, .7, att=.15, rel=.12)
p, q = S('tally'); X.add(np.asarray(pencil10s(.20, 4)), p + .16, .24, -.3); dg(86, p + .38, .10, -.2); [M.add(norm(glock(hz32(m_), .8)), p + .42 + .07 * i, .06, -.1) for i, m_ in enumerate((86, 90, 93))]
# ---- the next morning ----
p, q = S('morn'); song(tune53(0, 8, wh=None, lead=('clar',), perc=0, bass_=.6, comp=1.0, stac=.95), p + .04, q, -29.5, fade=.3); [X.add(two(knock(640, .06)), p + t_, .07, -.1) for t_ in (.74, .96)]; X.add(jay53s(2, 7), p + 1.30, .07, -.1); X.add(jay53s(1, 9), p + 2.36, .05, -.1)
p, q = S('all'); a = morn.at(13) - .06; [X.add(ski53(.72, 61 + i, 1.0), p - .06 + .04 * i, .15, (-.6, .6)[i % 2]) for i in range(4)]; [X.add(skistop53(.50, 71 + i), a - .06 + .035 * i, .20, (-.6, .6, -.2, .3)[i]) for i in range(4)]; [X.add(hihi53(i, 'Gary?', 'ask'), a + t_, g_, x_) for i, t_, g_, x_ in ((1, .22, .17, -.4), (0, .40, .13, .4), (2, .54, .10, .2))]; [X.add(dig53(11 + i), a + .62 + .13 * i, .16, (-.5, .5, 0)[i % 3]) for i in range(3)]
p, q = S('newsign'); X.add(two(whoosh(.24)), p, .10, 0); X.add(snow_thud(1.0), p + .23, .46, 0); X.add(two(np.asarray(woodcreak(.5))), p + .30, .05, .1)
X.add(np.asarray(wingbeats(5, .08, 9, .5, False)), p + 1.02, .05, .3); X.add(jay53s(1, 12), p + 1.60, .05, .2)
T2 = WE[0] - 12 * Q53; b0 = 0
while T2 < p + .26: T2 += Q53; b0 += 1
song(tune53(b0, 12, wh=None, perc=.8, tail=.30), T2, WE[0] + .25, -28.0, fade=.22)
p, q = S('end'); X.add(paint53(.52), end.at(0) - .02, .17, 0); X.add(p49(plip(700)), end.at(0) + .62, .05, .3); [X.add(fwee53('snow', 1 + i, .28), w, (.17, .20, .24)[i], .25) for i, w in enumerate(WE)]; X.add(p49(pop(620)), TOT - .93, .07, 0); X.add(np.asarray(wingbeats(6, .075, 11, .5, True)), WE[0] + .06, .06, 0)
if __name__ == '__main__': K.finish('ep53', {'hook': 12, 'sixty': 12, 'who': 12, 'well': 11.5, 'dig': 12, 'inside': 12, 'not': 12, 'list': 11.5, 'end': 12, 'last': 11.5, 'sled': 12}, ((sled, 9, .35), (hook, 10, .40), (hook, 11, .5), (sixty, 7, .30)))
