from sound_plumb import *
from sound_river import riverrun, plopp, marimba, woodblock
from sound_rollbed import barefoot, springs
from sound_boots import steplight44
from sound_tent import rustle
from sound_ash import bigair39
from sound_raft import rubbery
from sound_fjord import pebbles, rockcrack
from sound_bin import cornflow
from sound_leap import cloth
from sound_tide import suck
import ep47 as E
# The melody belongs to the lady in the frame and is always in tune. Everything under it belongs to the house, and the house goes flat: 6 cents at nine, 30 at midnight, 55 when he wakes up. Under all of it runs the creek, from the first second on, and it stops one line before he does notice. After that there is no music that stands on the ground any more.
R0 = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
ROOM['soft'] = ROOM['narrator']; EFFECT['soft'] = R0; GAIN['soft'] = 1.05
K = Kit(E); X, M, B, at, L, song, chord = K.X, K.M, K.B, K.at, E.L, K.song, K.chord; TOT = K.TOT; clamp, lerp, ramp = E.clamp, E.lerp, E.ramp
hook, rain, title, door, crack, perf, nail, light, wake, see, why, out, goes, sun, end = [L[k] for k, _, _ in E.PLAN]; we = lambda l, i: l.words[i][2]
def loop(x): x = two(x); n = int(TOT * SR); f = int(.4 * SR); y = x[:-f].copy(); w = np.linspace(0, 1, f)[:, None]; y[:f] = y[:f] * w + x[-f:] * (1 - w); return y[np.arange(n) % len(y)]
def env(x, a, pts): t = np.arange(len(x)) / SR + a; e = np.interp(t, [q[0] for q in pts], [q[1] for q in pts]); return x * (e[:, None] if x.ndim == 2 else e)
def steps_(l): out_ = []; [out_.extend(((t0, v0), (t1 - .012, v1))) for t0, t1, v0, v1 in l]; return out_
S = lambda k: at['s_' + k + '47']; a = lambda k: S(k)[0]; b_ = lambda k: S(k)[1]
# ---- the creek, until it stops ----
ck = unit(loop(riverrun(14.0, 8))); STOP = wake.t0 - .42
IN = [('save', .055), ('fix', .055), ('rain', .16), ('drop', .17), ('over', .060), ('title', .080), ('door', .050), ('wedge', .045), ('sand', .045), ('crack', .055), ('paint', .045), ('perf', .055), ('again', .060), ('ham', .055), ('four', .045), ('straight', .055), ('bed', .10), ('two', .20), ('stand', .17), ('pull', .16), ('hang', .21)]
B.b += env(ck, 0, steps_([(a(k), min(b_(k), STOP - .35), v, v) for k, v in IN]) + [(STOP - .35, .21), (STOP, 0), (TOT, 0)])
rn = unit(two(rainfall(TOT if TOT < 8 else 8.0))); n8 = len(rn); p, q = S('rain'); z = S('drop')[0]; y = env(rn[:int((z + 1.0 - p) * SR)], p, ((p, .30), (p + .1, .34), (z - .02, .34), (z, .16), (z + .85, 0))); Mix.add(B, y, p, 1.0)
wn = unit(loop(air45(17.0))); B.b += env(wn, 0, steps_([(0, a('creek'), 0, 0), (a('creek'), b_('creek'), .035, .035), (a('see'), b_('only'), .0, .0), (a('hill'), b_('hill'), .07, .09), (a('wet'), b_('wet'), .02, .02), (a('let'), b_('let'), .0, .0), (a('out'), b_('neigh'), .06, .06), (a('up'), b_('up'), .05, .05), (a('dark'), b_('dark'), .05, .03), (a('goes'), a('nobody'), 0, 0), (a('nobody'), b_('nobody'), .020, .045), (a('sun'), TOT, 0, 0)]))
low = unit(two(quakerumble(12.0, 44, .6))); p = a('hill'); y = env(low[:int(4.6 * SR)], p, ((p, .10), (p + .8, .24), (b_('hill'), .26), (b_('hill') + .01, .03), (a('wet') + 2.6, .04), (p + 4.6, 0))); Mix.add(B, y, p, 1.0)
# ---- it hangs crooked ----
p, q = S('save'); song(plumb47(0, 6, (q - p) / 6.0 * .72, ('cemb', 'pizz'), sag=6), p + .40, q, -26.5, cut=True); [X.add(two(rub(.16, 300, 2200)), p + t, .080, (-.3, .3)[i % 2]) for i, t in enumerate((.52, 1.02, 1.47))]; X.add(p46(woodcreak(.4, 210.0, 700.0)), p + .52, .035, .2); M.add(cemb47(67, .5), p + .02, .10, 0); M.add(cemb47(71, .5, 2), p + .20, .08, 0)
p, q = S('fix'); z = p + (hook.at(11) - p) + .10; M.add(glass(m2(91), 1.4), p + .04, .06, .2); [M.add(cemb47(k, .5, i), p + .03 + .02 * i, .07, 0) for i, k in enumerate((67, 71, 74, 79))]; X.add(two(cloth(.16)), p + .10, .05, -.3); X.add(slip47(1.0, seed=3), z, .24, .1); X.add(knock(300, .10), z + .20, .05, .2)
# ---- three days ----
p, q = S('rain'); song(plumb47(0, 9, (q - p) / 9.0, ('cemb',), True, 6), p, q, -28.5, cut=True); X.add(two(under(thunder(2.6), 800)), p + .10, .20, -.3); [(X.add(pop(520 + 70 * i), rain.at(w), .10, -.3 + .3 * i), M.add(marimba(m2(67 + (0, 3, 7)[i]), .7), rain.at(w), .09, -.3 + .3 * i)) for i, w in enumerate((2, 3, 4))]
p, q = S('drop'); z = rain.at(9) + .32; [X.add(drip(1200 + 90 * i), p + .12 + .30 * i, .040 * .8 ** i, (.5, -.4, .3)[i % 3]) for i in range(3)]; X.add(plopp(560), z, .22, 0); X.add(cavedrip(980.0, .5), z, .14, 0); M.add(glass(m2(79), 2.0), z + .02, .07, 0); [M.add(cemb47(k, .8, i), p + .30 + .42 * i, .055, 0) for i, k in enumerate((79, 77, 75))]
p, q = S('over'); song(plumb47(6, 12, (q - p) / 6.0, ('cemb', 'pizz'), sag=6), p, q, -28.0, cut=True); X.add(clink(2300), p + .05, .08, -.4); X.add(two(rustle(.3, 5)), p + .02, .06, -.4); [X.add(clap(), p + .66 + .19 * i, .10, .1) for i in range(3)]; X.add(drip(1100), p + .35, .03, -.4)
p, q = S('title'); M.add(bassdrum(1.2, 1.3, 3), p + .05, .28); chord([31, 43, 50, 55, 58, 62], p + .05, q - p - .05, -30.0, 13, .8, att=.03, rel=.4); [(M.add(cemb47(k, .9, i), p + .12 + .24 * i, .105, -.2 + .1 * i)) for i, k in enumerate((67, 70, 74, 79, 78))]; X.add(woodblock(620, .12), title.at(5) - .06, .08, .1)
# ---- the door ----
p, q = S('door'); PK = [p + t for t in (.21, .63, 1.05, 1.47) if p + t < q - .05]; [(X.add(p46(woodcreak(.34, 130.0 + 14 * i, 560.0, 7829 + i)), t - .16, .12, -.2), X.add(knock(96 + 6 * i, .16), t, .18, -.2), M.add(bassoon(m2(k), .16), t, .12, 0)) for i, (t, k) in enumerate(zip(PK, (43, 44, 45, 46)))]
p, q = S('wedge'); chord([43, 49, 55], p, q - p - .03, -33, 14, .5, trem=6.0, att=.6, rel=.03); X.add(p46(woodcreak(.9, 110.0, 520.0)), p + .10, .11, .2); X.add(knock(100, .16), p + .12, .13, 0); [M.add(glass(m2(k), 1.5), p + .42 + .10 * i, .05, .3) for i, k in enumerate((85, 86))]
p, q = S('sand'); song(plumb47(12, 21, (q - p) / 9.0, ('cemb', 'pizz'), sag=12, kick=.8), p, q, -27.5, cut=True); [(X.add(two(rub(.25, 700, 5200)), p + .02 + .2856 * i, .11 if i % 2 == 0 else .06, (-.3, .3)[i % 2]), X.add(crinkle(.10, i + 1), p + .14 + .2856 * i, .030, .2)) for i in range(int((q - p) / .2856))]
# ---- the crack ----
p, q = S('crack'); [(X.add(two(rockcrack(.7, 2 + i)), p + t, .26 + .05 * i, .3), X.add(pebbles(3, 4 + i), p + t + .10, .05, .3), M.add(p46(strings([k, k + 1, k + 6], .30, 4 + i, .9, trem=12.0, att=.01, rel=.1)), p + t, .13, 0)) for i, (t, k) in enumerate(((.16, 62), (.44, 60), (.78, 57)))]; X.add(gasp(.22, 4), p + .50, .05, -.2)
p, q = S('paint'); per = (q - p) * .86 / 2.5; [X.add(two(smear(.40, 6 + i)), p + .03 + per * i, .10, .3) for i in range(3)]; song(plumb47(24, 33, (q - p) / 9.0, ('whistle', 'pizz'), sag=20), p, q, -26.5, cut=True); X.add(plopp(400), p + .92, .05, .4)
# ---- midnight ----
p, q = S('perf'); z = perf.at(5) - .04; e = (q - p) / 10.0; song(plumb47(36, 46, e, ('cemb', 'glock', 'pizz'), sag=30, kick=1.0), p, q, -25.5, cut=True); [(X.add(ding(m2(96 + (0, 3, 7, 12, 15)[i])), z + o, .035, -.4 + .2 * i)) for i, o in enumerate((0, .08, .14, .20, .26))]; X.add(two(sparkle(.6)), z, .04, 0)
p, q = S('again'); z = perf.at(9) - .02; X.add(slip47(1.12, seed=5, g=.8), p + .12, .26, .1); X.add(whoosh(.24), z - .10, .12, 0); chord([42, 43, 49], z, q - z - .05, -30.5, 15, .5, att=.05, rel=.2); [(M.add(bassoon(m2(k), d_), z + .62 + t, .14, 0)) for t, d_, k in ((0, .16, 49), (.24, .42, 48))]; X.add(two(bigair39(True, .9, 3)), z + .55, .05, -.3)
# ---- four nails ----
p, q = S('ham'); song(plumb47(0, 6, (q - p) / 6.0, ('bsn', 'pizz'), True, 30, kick=1.2), p, q, -27.0, cut=True); [X.add(clink(2500 + 260 * i, i), p + .14 + .22 * i, .06, -.1 + .1 * i) for i in range(3)]; X.add(whoosh(.45), p + .16, .09, .3); [M.add(p46(snare(.09, i + 1)), q - .42 + .07 * i, .03 + .012 * i, .1) for i in range(6)]
CH4 = ((43, 58, 62, 67), (45, 60, 63, 69), (46, 62, 65, 70), (50, 60, 66, 74))
for i, h in enumerate(E.HITS): X.add(nailin47(i), h, .52, (-.3, .3, .3, -.3)[i]); X.add(boom(.7, 62), h, .16, 0); X.add(whoosh(.16), h - .17, .06, 0); [M.add(p46(strings([k - .30], .26, i + 2, 1.0, att=.005, rel=.12)), h, .055, 0) for k in CH4[i]]; M.add(cemb47(CH4[i][3] + 12, .35, i), h + .01, .10, 0); X.add(squeaky(.09, 1700 + 250 * i, i + 3), h + .14, .030, (.3, -.3, -.3, .3)[i])
p, q = S('straight'); [M.add(cemb47(k, 1.0, i), p + .08 + .012 * i, .075, 0) for i, k in enumerate((55, 62, 67, 71, 74, 79))]; chord([42.7, 49.7, 58.7, 61.7], p + .08, q - p - .1, -31, 16, .7, att=.02, rel=.2); [X.add(knock(230, .10), p + .37 + .5 * i, .10, .4) for i in (0, 1)]
p, q = S('bed'); z = nail.at(16) + .22; X.add(springs(92.0, .36), p + .12, .10, .1); X.add(two(rustle(.5, 7)), p + .30, .07, 0); X.add(lampclick(), z - .02, .16, -.3); [M.add(mbox(m2(k), 1.3), p + .10 + .24 * i, .070, 0) for i, k in enumerate((79, 76, 72))]; X.add(p46(woodcreak(1.0, 90.0, 380.0)), z + .28, .07, .3)
# ---- somebody with a light ----
p, q = S('two'); X.add(p46(woodcreak(.8, 84.0, 360.0, 7831)), p + .12, .08, -.4); chord([31, 43, 50], p, q - p, -36, 21, .3, att=.7, rel=.2); M.add(glass(m2(86), 2.4), light.at(1) + .20, .07, -.2)
p, q = S('stand'); lt = lighttune(.46, 'glass', 2.0); M.add(lt[:int(4.0 * SR)], p + .12, .16, -.1); [X.add(barefoot(i + 1, 1.0), p + .20 + .52 * i, .13, -.2) for i in range(2)]; X.add(floorboard(.42, .8), p + .74, .05, -.2); chord([38, 50, 57, 62, 65], p, S('pull')[1] - p + .1, -35, 22, .4, att=.8, rel=.4)
NOTE = (50, 57, 62, 69); [(X.add(nailout47(i), h - .17, .20, (-.3, .3, .3, -.3)[i]), M.add(harp(m2(NOTE[i]), 2.2, i), h, .13, 0), M.add(glass(m2(NOTE[i] + 24), 1.8), h, .05, 0), X.add(clink(2300 + 200 * i, i), h + .17, .055, -.2)) for i, h in enumerate(E.POPS)]
p, q = S('hang'); z = light.at(21) - .05; X.add(slip47(1.3, seed=8, g=.0), z, .15, .1); [(M.add(glass(m2(k), 1.9), z + .06 + .30 * i, .11, .1), M.add(harp(m2(k - 12), 1.8, i), z + .06 + .30 * i, .08, .1)) for i, k in enumerate((90, 88, 84))]; [X.add(barefoot(3 + i, 1.0), z + .72 + .40 * i, .07 - .02 * i, -.3 - .2 * i) for i in range(2)]; chord([38, 50, 57, 62, 66], z + .02, q - z - .10, -34, 23, .5, att=.12, rel=.25)
# ---- it is quiet ----
p, q = S('wake'); X.add(two(rustle(.12, 9)), wake.at(2) - .02, .035, 0); X.add(breath_in(.5), wake.at(2) + .05, .030, 0); X.add(heartbeat(), wake.at(5) + .10, .10, 0); X.add(heartbeat(), wake.at(5) + .92 if wake.at(5) + .92 < q else q - .2, .07, 0)
p, q = S('creek'); X.add(drip(900), p + .20, .08, .3); X.add(drip(760), p + .95, .045, -.4); z = we(wake, 12) + .10; X.add(quack47(1, 1), z, .13, .1); X.add(quack47(1, 4, k=1.18), z + .42, .10, .1); [X.add(stone(700.0 + 90 * i, .10, i), p + 1.35 + .11 * i, .03, 0) for i in range(2)]
# ---- now he sees it ----
p, q = S('see'); X.add(floorboard(.4, 1.0), p + .06, .07, -.3); X.add(lampclick(), p + .24, .18, -.2); X.add(gasp(.28, 5), p + .52, .07, -.2); M.add(two(strings([79], b_('isnt') - p - .30, 5, .6, att=1.2, rel=.10)), p + .30, .045, 0)
p, q = S('isnt'); z = see.at(7); X.add(clink(1900), p + .06, .07, .3); [X.add(two(whoosh(.30)), p + .05 + .42 * i, .035 - .01 * i, (.3, -.1, .2)[i]) for i in range(3)]; [(M.add(glass(m2(k), 1.9), z + .12 * i, .10, -.3 + .6 * i), M.add(cemb47(k - 12, .8, i), z + .12 * i, .09, -.3 + .6 * i)) for i, k in enumerate((86, 86))]
p, q = S('only'); X.add(housegroan47(1.5, 2), p + .06, .50, 0); X.add(boom(1.5, 38), p + .92, .22, 0); chord([36, 42, 43], p + .05, 1.05, -28, 17, .6, trem=8.0, att=.7, rel=.10); X.add(two(casters(1.1, .3, 1.0, 1.0)), p + .30, .05, .4); X.add(slosh(.5, 3, .6), p + .55, .06, .2)
z = p + 1.18; [(M.add(cemb47(k, .8, i), z + (q - z - .05) / 4.0 * i, .15, 0), M.add(glass(m2(k + 12), 1.6), z + (q - z - .05) / 4.0 * i, .03, 0)) for i, k in enumerate((67, 71, 74, 79))]
# ---- the hill ----
p, q = S('hill'); z = why.at(3); chord([31, 37, 43], p, q - p - .02, -28, 24, .7, trem=7.0, att=.5, rel=.03); X.add(boom(1.6, 34), p + .08, .26, 0); X.add(pebbles(9, 6), z, .10, -.4); X.add(pebbles(9, 8), z + .45, .10, .4); [X.add(p46(woodcreak(.7, 100.0 + 20 * i, 420.0, 7840 + i)), z + .10 + .34 * i, .09, (-.5, .5, 0)[i]) for i in range(3)]; X.add(two(under(rockcrack(1.0, 5), 1200)), z + .05, .16, 0)
p, q = S('wet'); v0 = why.at(9) - .10; v1 = why.at(13); dd = (v1 - v0) / 3.0; song(plumb47(0, 12, (q - p) / 12.0, ('harp', 'pizz'), True, 0, bass_=.7, comp=.6), p, q, -30.0, cut=True); [(X.add(pop(480 + 80 * i), t, .10, 0), M.add(marimba(m2(67 + (0, 3, 7)[i]), .7), t, .11, 0)) for i, t in enumerate((p + .04, v0 + dd, v0 + 2 * dd))]; X.add(two(bubbling(2.6, 34, 340, 900, 5)), p + .1, .07, 0); X.add(suck(.55), v1 + .10, .20, 0); X.add(boom(1.0, 48), v1 + .12, .16, 0)
# ---- this time ----
p, q = S('let'); z = out.at(4) + .30; X.add(clank(520, .45), z, .24, 0); X.add(knock(110, .18), z, .26, 0); X.add(knock(130, .12), z + .13, .10, .1); X.add(two(rub(.9, 500, 3000)), z + .18, .06, .4); X.add(two(rockcrack(.9, 7)), out.at(4) + .38, .24, .4); X.add(gasp(.24, 6), out.at(4) + .55, .05, -.2); song(plumb47(0, 8, (q - p) / 8.0, ('pizz',), True, 0, bass_=.0, comp=.5), p, q, -30.0, cut=True)
z = S('neigh')[1]; p, q = S('out'); e = (z - p) / 16.0; song(plumb47(12, 28, e, ('cemb', 'pizz', 'clar'), True, 0, bass_=1.1, comp=1.0, kick=1.3), p, z, -25.5, cut=True); X.add(whoosh(.30), p + .02, .10, 0); X.add(slosh(.6, 4, .8), p + .12, .12, .3); X.add(thump(80), p + .60, .22, 0); X.add(two(footsteps(1.6, 7.0, 4)), p + .62, .10, 0)
p, q = S('neigh'); [(X.add(fist_on_door(1.0, i + 1), p + t - .10, .22, pn), X.add(fist_on_door(1.0, i + 5), p + t + .02, .16, pn), X.add(click(1500), p + t + .06, .07, pn), X.add(squeak(.14, 700 + 120 * i), p + t + .14, .04, pn), M.add(marimba(m2(k), .6), p + t + .06, .12, pn)) for i, (t, pn, k) in enumerate(((.22, -.5, 67), (.60, 0, 70), (.98, .5, 74)))]
p, q = S('up'); song(plumb47(36, 45, (q - p) / 9.0, ('cemb', 'pizz', 'harp'), False, 0, kick=1.0), p, q, -26.0, cut=True); X.add(two(footsteps(q - p - .3, 6.0, 5, many=5)), p + .10, .12, 0); [M.add(harp(m2(k), 1.3, i), p + .25 + (q - p - .5) / 9.0 * i, .05, -.3 + .07 * i) for i, k in enumerate((62, 64, 66, 67, 69, 71, 74, 76, 79))]; X.add(ding(m2(91)), q - .20, .08, .3)
# ---- ten past four ----
p, q = S('dark'); X.add(tick(900), p + .08, .06, 0); X.add(two(under(quakerumble(q - p, 5, .5), 260)), p, .16, 0); X.add(p46(woodcreak(.9, 80.0, 300.0, 7833)), p + .22, .10, .2); X.add(pebbles(6, 9), q - .45, .06, -.3)
p, q = S('goes'); z = S('nobody')[0]; hc = hillcomes47(z - p - .02); X.add(env(two(hc), 0, ((0, 0), (.14, .30), (.75, .62), (1.08, .80), (1.10, .55), (1.52, .60), (1.56, 1.0), (z - p - .10, 1.0), (z - p - .02, .0))), p, .82, 0); X.add(boom(2.0, 30), p + .16, .44, 0); chord([31, 37, 43, 49], p, z - p - .02, -25, 25, .9, trem=12.0, att=1.4, rel=.02)
p, q = S('inside'); X.add(two(housecrash(1.2)), p, .60, 0); X.add(two(dishes(.5)), p + .05, .10, .3)
p, q = S('nobody'); X.add(pebbles(7, 3), p + .10, .055, -.3); X.add(p46(woodcreak(1.1, 150.0, 520.0, 7827)), p + 1.42, .055, .1); X.add(stone(560.0, .12, 2), p + 2.05, .045, .4); M.add(cemb47(67, 1.4, 3), goes.at(7) + .30, .05, 0)
# ---- the gym ----
p, q = S('sun'); z = S('hangup')[1]; song(plumb47(0, 13, (q - p) / 13.0, ('cemb', 'glock', 'pizz'), False, 0, kick=1.0), p, q, -26.0, cut=True); [M.add(harp(m2(k), 1.8, i), p + .03 * i, .06, -.4 + .1 * i) for i, k in enumerate((43, 55, 62, 67, 71, 74, 79))]; M.add(cymbals(1.8, 2), p, .06, 0); X.add(quack47(2, 3, k=1.0), sun.at(3) + .30, .075, .3); X.add(chirps(9, 3500, 5), p + .6, .025, .5)
p, q = S('hangup'); s2 = sun.at(11) + .30; X.add(two(rustle(.2, 4)), p + .05, .05, -.2); [X.add(knock(260, .10), p + .30 + .20 * i, .11, .1) for i in (0, 1)]; song(plumb47(0, 5, (s2 - p - .05) / 5.0, ('cemb', 'pizz'), False, 14, comp=.8), p, s2 - .03, -28.0, cut=True); X.add(slip47(1.0, seed=3), s2, .26, .1)
p, q = S('crooked')      # nothing at all: everybody holds his breath
p, q = S('stare'); X.add(tick(2200), p + .42, .09, 0); X.add(tick(1700), p + .53, .06, 0)
p, q = S('leave'); z = end.at(5) - .10; song(plumb47(18, 25, (z - p) / 7.0, ('pizz', 'bsn'), True, 14, bass_=.0, comp=.5), p, z, -29.0, cut=True); X.add(two(footsteps(q - p, 8.0, 7, low=.7, many=4)), p, .06, -.3); X.add(slosh(.7, 5, .4), p + .15, .05, -.2); X.add(quack47(1, 6, k=1.1), p + .80, .055, -.2)
p, q = S('empty'); X.add(two(bounce47(1.9)), p + .30, .16, .3); [M.add(cemb47(k, .7, i), p + .55 + .20 * i, .15, 0) for i, k in enumerate((74, 78, 79))]; M.add(glass(m2(91), 1.6), p + .95, .05, 0); X.add(pop(620), TOT - .97, .08, 0); [M.add(cemb47(k, .5, i + 2), TOT - .62 + .15 * i, .10, 0) for i, k in enumerate((62, 66, 69, 72))]
if __name__ == '__main__': K.finish('ep47', {'title': 9.5, 'hook': 12, 'crack': 12, 'nail': 12, 'light': 12, 'see': 12, 'why': 12.5, 'out': 12, 'goes': 12, 'end': 12.5}, ((end, 0, .3), (end, 1, .15), (perf, 8, .4), (perf, 9, .3), (perf, 10, .4)))
