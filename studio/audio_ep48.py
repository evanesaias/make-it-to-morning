from sound_bat import *
from sound_rollbed import barefoot, springs
from sound_roof import flaps43
from sound_tent import rustle, chewing
from sound_ash import bigair39
from sound_leap import cloth
from sound_raft import rubbery
from sound_river import plopp
import ep48 as E
# One tune for two: a tango. His part is a bassoon, the bat's is an accordion one octave higher, and as long as nobody moves only the bass goes on. In the dream the same first bar is slow, in major and for a harp, and it stops dead when he bites. When his stomach growls, the box moves on the beat. At 3 AM, when he holds the box, there is nothing but crickets. In the morning the tango stands in major, and on "fuzzier" it falls back into minor: the two chords at the end are the first bite.
R0 = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
ROOM['soft'] = ROOM['narrator']; EFFECT['soft'] = R0; GAIN['soft'] = 1.05; ROOM['county'] = ROOM['narrator']; GAIN['county'] = 1.10; EFFECT['county'] = lambda x: x + .25 * filt(x, 3000, 'high')
K = Kit(E); X, M, B, at, L, song, chord = K.X, K.M, K.B, K.at, E.L, K.song, K.chord; TOT = K.TOT; clamp, lerp, ramp = E.clamp, E.lerp, E.ramp
hook, dream, bite, title, check, box, tape, call, again, light, how, seven, lady, end = [L[k] for k, _, _ in E.PLAN]; we = lambda l, i: l.words[i][2]
def loop(x): x = two(x); n = int(TOT * SR); f = int(.4 * SR); y = x[:-f].copy(); w = np.linspace(0, 1, f)[:, None]; y[:f] = y[:f] * w + x[-f:] * (1 - w); return y[np.arange(n) % len(y)]
def env(x, a, pts): t = np.arange(len(x)) / SR + a; e = np.interp(t, [q[0] for q in pts], [q[1] for q in pts]); return x * (e[:, None] if x.ndim == 2 else e)
def steps_(l): out_ = []; [out_.extend(((t0, v0), (t1 - .012, v1))) for t0, t1, v0, v1 in l]; return out_
S = lambda k: at['s_' + k + '48']; a = lambda k: S(k)[0]; b_ = lambda k: S(k)[1]
# ---- a warm night in Georgia ----
ck = unit(loop(crickets(12.0, 4, 6))); NIGHT = dict(bat=.085, latch=.090, asleep=.10, him=.075, itsees=.060, tiny=.050, never=.050, title=.060, look=.050, nothing=.055, didnt=.045, gone=.10, wait=.050, glove=.045, over=.040, under=.040, tape=.045, more=.055, inside=.0, call=.050, note=.055, sit=.075, hungry=.075, fall=.090, real=.16, feet=.12, takes=.090, gives=.080, how=.12, truth=.080, loop=.085)
B.b += env(ck, 0, steps_([(p, q, NIGHT.get(k[2:-2], 0), NIGHT.get(k[2:-2], 0)) for k, (p, q) in at.items()]))
fa = unit(loop(fanair48(9.0))); B.b += env(fa, 0, steps_([(p, q, v, v) for k, (p, q) in at.items() for v in [{'s_wait48': .10, 's_asleep48': .03}.get(k, 0)]]))
def morningbirds(d=9.0):
    m = Mix(d); [m.add(two(chirps(3 + i % 4, 3100 + 420 * (i % 3), 5 + i)), .35 + 1.05 * i + .2 * (i % 3), .5 + .2 * (i % 2), (-.5, .4, 0)[i % 3]) for i in range(int(d / 1.05) - 1)]; return m.b
bd = unit(loop(morningbirds())); B.b += env(bd, 0, steps_([(p, q, v, v) for k, (p, q) in at.items() for v in [{'s_dawn48': .10, 's_open48': .045, 's_you48': .035, 's_point48': .045, 's_some48': .035, 's_match48': .035, 's_think48': .035}.get(k, 0)]]))
# ---- there is a bat ----
p, q = S('bat'); song(tango48(0, 12, (q - p) / 12.0, ('acc',), comp=.6, bass_=1.1), p, q, -26.5, cut=True); X.add(flap48(.30, 14, 2), p, .10, 0); X.add(eek48('oh', 2), p + .06, .055, 0); [X.add(squeaky(.10, 1500 + 120 * i, i + 3), p + .40 + .33 * i, .022, (-.4, .4)[i % 2]) for i in range(3)]
p, q = S('latch'); z = hook.at(7); song(tango48(16, 24, (z - p) / 8.0, ('bsn',), comp=.8), p, z - .01, -28.0, cut=True); X.add(eek48('please', 3), p + .02, .045, .3); X.add(knock(300, .10), p + .28, .06, 0); X.add(two(buzz()), we(hook, 7) + .01, .10, 0); X.add(boom(.8, 60), we(hook, 7) + .01, .16, 0); X.add(eek48('oh', 5, .9), we(hook, 10) + .10, .050, .3)
p, q = S('asleep'); X.add(snoring(1.0) if snoring.__code__.co_argcount else snore(.9), p + .02, .10, 0)
p, q = S('peach'); h = E.BITE1; song(dream48s(h - p, h - p - .02), p, h - .005, -23.5, cut=True); X.add(BITE48s(1), h, .40, 0); X.add(boom(.5, 74), h, .10, 0); X.add(chewing(max(.12, q - h - .1), 4.5), h + .13, .06, 0); X.add(eek48('eek', 1), h + .015, .022, -.2)
p, q = S('him'); X.add(lampclick(), p + .18, .16, -.4); X.add(cork(), p + .52, .030, 0)
p, q = S('itsees'); song(tango48(28, 40, (q - p) / 12.0, ('acc',), comp=.7), p, q, -29.0, cut=True); X.add(eek48('hm', 6, .85), p + .16, .045, 0)
p, q = S('tiny'); song(tango48(32, 47, (q - p) / 15.0, ('pizz',), comp=.5), p, q, -30.0, cut=True); X.add(whoosh(.24), p + .10, .07, .3); [X.add(ding(m2(96 + 4 * i)), p + .52 + .15 * i, .045, (-.2, .2)[i]) for i in (0, 1)]; X.add(two(rubbery(.3, 330.0, 3)), p + .42, .035, 0)
p, q = S('never'); song(tango48(48, 59, (q - p) / 11.0, ('bsn',), comp=.7), p, q, -29.0, cut=True); [X.add(blip(520 + 90 * i, .05), p + .22 + .30 * i, .05, -.4 + .3 * i) for i in range(4)]
p, q = S('title'); M.add(bassdrum(1.2, 1.3, 3), p + .05, .28); chord([33, 45, 52, 56, 59, 62], p + .05, q - p - .05, -30.0, 13, .8, att=.03, rel=.4); [M.add(p46(acc8(k, .20, 10, .85, 5200, i + 1)), p + .10 + .20 * i, .095, -.2 + .1 * i) for i, k in enumerate((76, 75, 76, 74, 71))]; X.add(eek48('oh', 8, .8), we(title, 5) + .06, .06, 0)
# ---- it has to be tested ----
p, q = S('look'); song(tango48(64, 74, (q - p) / 10.0, ('bsn',), comp=.9, clap_=1), p, q, -28.0, cut=True); [X.add(two(cloth(.14)), p + .02 + (q - p) * v, .08, 0) for v in (0, .36, .68)]
p, q = S('nothing'); [X.add(two(cloth(.12)), p + .04, .06, -.3), X.add(flap48(.12, 16, 4), p + .05, .05, .3), X.add(tick(1500), p + .55, .07, .1)]
p, q = S('didnt'); song(tango48(80, 95, (q - p) / 15.0, ('bsn',), comp=.8), p, q, -29.5, cut=True); X.add(eek48('no', 2), we(check, 10) + .02 if we(check, 10) + .4 < q else check.at(8) + .02, .040, .3)
p, q = S('mug'); [(X.add(shutter(), p + t, .22, 0), X.add(two(filt(white(.5), 6000, 'high') * np.exp(-T(.5) / .10)), p + t, .05, 0)) for t in (.22, check.at(15) + .10 - p)]; chord([33, 45, 48, 52], p + .05, q - p - .1, -33, 15, .6, att=.05, rel=.2); [M.add(woodblock(700 - 90 * (i % 2), .12), p + .10 + .24 * i, .05, .2) for i in range(int((q - p) / .24))]
p, q = S('gone'); z = check.at(25) + .02; song(tango48(96, 106, (z - p) / 10.0, ('acc',), comp=1, clap_=1, up=0), p, z - .02, -27.5, cut=True); X.add(flap48(z - p - .05, 13, 5), p, .12, -.2); X.add(slam48(), z - .09, .42, 0); X.add(thump(120), z + .03, .16, .1); X.add(eek48('oh', 9, 1.1), z + .10, .07, .1); X.add(squeak(max(.3, q - z - .32), 760), z + .30, .06, .1)
# ---- how to catch it ----
p, q = S('wait'); z = box.at(5) + .06; song(tango48(0, 13, (z - p) / 13.0, ('acc',), comp=1), p, z, -28.0, cut=True); X.add(flap48(z - p, 11, 6), p, .11, 0); X.add(plopp(500), z, .12, .4); X.add(eek48('hm', 4), z + .12, .035, .4)
p, q = S('glove'); [X.add(two(rub(.13, 180, 1500)), p + .02 + .20 * i, .10, (-.4, .4)[i % 2]) for i in range(3)]; X.add(clap(), p + .60, .14, 0); [M.add(bassoon(m2(k), .14), p + .02 + .20 * i, .10, 0) for i, k in enumerate((45, 47, 48, 50))]
p, q = S('over'); z = p + (q - p) * .52; X.add(whoosh(z - p), p, .13, 0); X.add(eek48('eek', 3), z - .16, .05, 0); X.add(knock(118, .24), z, .40, 0); X.add(thump(70), z, .34, 0); M.add(p46(pizz(40, .6, 2)), z + .02, .20, 0)
p, q = S('under'); X.add(two(rub(q - p - .3, 500, 4200)), p + .10, .11, .3); X.add(knock(220, .12), q - .16, .12, -.2); song(tango48(16, 27, (q - p) / 11.0, ('pizz',), comp=.7), p, q, -29.5, cut=True)
p, q = S('tape'); [X.add(ZIP48(i), p + t, .42, (-.3, 0, .3)[i]) for i, t in enumerate((.10, .52, .94))]; [X.add(knock(260, .09), we(tape, 4) + .16 + .143 * 2 * i, .07, .1) for i in range(2)]; song(tango48(32, 40, .13, ('bsn',), comp=.8), p + 1.28, q, -30.0, cut=True)
p, q = S('more'); z = tape.at(9) - .02; [X.add(inbox48s(ZIP48(i + 3), 3400), t, .60, .25) for i, t in enumerate((we(tape, 10) + .05, we(tape, 10) + .50)) if t + .3 < q]; X.add(gasp(.24, 4), we(tape, 10) + .30, .035, -.3)
p, q = S('inside'); [X.add(ZIP48(i + 1), p + t, .30, 0) for i, t in enumerate((.02,))]; X.add(two(under(crickets(q - p, 7, 4), 700)), p, .03, 0); X.add(inbox48s(ZIP48(2), 5200), we(tape, 13) + .10, .24, 0); X.add(eek48('oh', 11, .8), p + 1.22, .05, 0); X.add(two(bigair39(True, .5, 4)) if False else breath_out(.4), p + 1.20, .03, 0); z = q - .75; X.add(pop(300), z, .10, .3); X.add(eek48('eek', 7), z + .10, .08, 0); M.add(p46(strings([76, 77], .55, 3, 1.1, trem=14.0, att=.01, rel=.1)), z, .10, 0)
# ---- waiting ----
p, q = S('call'); song(tango48(48, 62, (q - p) / 14.0, ('bsn',), comp=.8), p, q, -30.0, cut=True); X.add(blip(900, .05), p + .04, .05, .2)
p, q = S('note'); X.add(clap(), p + .10, .08, .4); X.add(two(crinkle(.12, 3)), p + .06, .05, .4); [X.add(tick(1900 - 300 * (i % 2)), p + .30 + .36 * i, .05, -.3) for i in range(4)]
p, q = S('sit'); song(tango48(64, 80, (q - p) / 16.0, ('bsn',), comp=.7, bass_=.8), p, q, -31.0, cut=True); X.add(thump(80), p + .06, .10, -.2); [X.add(knock(250, .10), p + 1.10 + .22 * i, .07, .2) for i in range(2)]
p, q = S('hungry'); [X.add(growl48(i + 1), t - .16, .30, -.2) for i, t in enumerate(E.SCOOT[:2])]; [X.add(scoot48(i + 1), t, .26, .2 + .2 * i) for i, t in enumerate(E.SCOOT)]; [M.add(p46(pizz(k, .4, 2)), t, .16, .2) for t, k in zip(E.SCOOT, (57, 60, 64))]; X.add(eek48('oh', 4, .9), E.SCOOT[2] + .10, .035, .5)
p, q = S('fall'); X.add(lampclick(), p + .48, .16, -.3); X.add(snoring(.9) if snoring.__code__.co_argcount else snore(.9), q - .62, .07, 0); [M.add(mbox(m2(k), 1.3), p + .10 + .26 * i, .060, 0) for i, k in enumerate((81, 76, 72, 69))]
p, q = S('again'); song(dream48s(q - p, None), p, q, -24.0, cut=True)
p, q = S('real'); X.add(eek48('please', 5, .9), p + .62, .085, 0); X.add(two(cloth(.2)), p + .02, .04, 0); X.add(heartbeat(), p + .30, .07, 0); X.add(heartbeat(), p + .86, .08, 0)      # nothing else: everybody holds his breath
# ---- somebody with a light ----
p, q = S('feet'); lt = lighttune(.44, 'glass', 2.0); M.add(lt[:int(4.6 * SR)], p + .10, .17, -.1); [X.add(barefoot(i + 1, 1.0), p + .08 + .40 * i, .16, .3 - .2 * i) for i in range(2)]; chord([38, 50, 57, 62, 65], p, S('takes')[1] - p + .1, -35, 22, .4, att=.8, rel=.4)
p, q = S('takes'); X.add(two(cloth(.3)), p + .10, .04, .4); X.add(two(rub(.35, 300, 1500)), light.at(6), .04, .2); X.add(eek48('aha', 3, .9), light.at(8), .045, .3)
p, q = S('gives'); z = E.BITE3; X.add(two(cloth(.3)), p + .12, .04, .4); chord([38, 50, 57, 62, 66], p, z - p + .4, -35, 24, .5, att=.4, rel=.5); X.add(BITE48s(2), z, .40, 0); X.add(boom(.4, 80), z, .08, 0); X.add(chewing(max(.2, q - z - .35), 3.4), z + .22, .08, 0); M.add(glass(m2(86), 2.0), z + .10, .07, 0)
p, q = S('how'); [(X.add(BITE48s(3), t, .24, -.4), X.add(BITE48s(4), t + .008, .24, .4)) for t in E.CHOMPS]; [M.add(harp(m2(k), 2.2, i + 1), p + .20 + .42 * i, .085, -.2 + .1 * i) for i, k in enumerate((62, 69, 67, 64))]; [M.add(harp(m2(k), 2.2, i + 5), E.CHOMPS[0] + .30 + .42 * i, .085, -.2 + .1 * i) for i, k in enumerate((65, 62))]; chord([38, 50, 57, 62], p, q - p - .1, -36, 25, .4, att=.5, rel=.5)
# ---- morning ----
p, q = S('dawn'); [M.add(harp(m2(k), 1.8, i), p + .02 + .03 * i, .08, -.4 + .1 * i) for i, k in enumerate((45, 57, 61, 64, 69, 73, 76))]; M.add(cymbals(1.4, 2), p, .05, 0)
p, q = S('open'); z = seven.at(5) + .10; song(tango48(0, 16, (z - p) / 16.0, ('clar',), major=True, comp=.8), p, z - .30, -29.0, cut=True); [X.add(ZIP48(i + 1), t, .22 if i < 2 else .26, (-.3, .3, 0)[i]) for i, t in enumerate((p + .10, p + .62, z - .34))]; X.add(pop(360), z + .02, .14, 0); X.add(eek48('oh', 6, 1.0), z + .14 if we(seven, 7) < z + .10 else we(seven, 7) + .05, .05, 0)
p, q = S('you'); song(tango48(16, 28, (q - p) / 12.0, ('clar',), major=True, comp=.6, bass_=.8), p, q, -32.5, cut=True)
p, q = S('point'); X.add(eek48('chat', 5), p + .10, .17, 0); X.add(whoosh(.14), p + .06, .07, .1); X.add(squeaky(.12, 900, 6), p + .56, .03, .4)
p, q = S('some'); [M.add(p46(pizz(k, .5, i + 1)), p + .02 + .13 * i, .12, 0) for i, k in enumerate((57, 56))]; X.add(blip(1200, .06), we(lady, 8) + .06, .07, .2)
p, q = S('match'); X.add(whoosh(.34), p + .22, .10, 0); X.add(ding(m2(93)), p + .64, .10, .1); X.add(ding(m2(97)), p + .74, .10, .1); X.add(blip(1500, .05), p + .04, .06, .4)
p, q = S('think'); X.add(chewing((q - p) * .5, 3.0), p + .02, .07, 0); X.add(gulps(1), p + (q - p) * .55, .10, 0)
p, q = S('first'); song(dream48s(q - p, None, .8), p, q, -27.5, cut=True)
p, q = S('truth'); z = E.CH3; song(tango48(48, 56, .13, ('acc',), comp=.7), p, z - .02, -31.0, cut=True); X.add(BITE48s(1), z, .36, 0); M.add(cadence48(.30), z + .03, .30, 0); X.add(eek48('eek', 1, .95), z + .05, .15, -.3); X.add(flap48(.5, 16, 8), z + .52, .12, -.3)
p, q = S('loop'); X.add(flap48(.20, 14, 2), p, .08, 0); X.add(pop(620), TOT - .93, .08, 0); song(tango48(56, 64, (q - p) / 8.0, ('acc',), comp=.5), p, q, -29.0, cut=True)
if __name__ == '__main__': K.finish('ep48', {'title': 9.5, 'hook': 12, 'dream': 12, 'bite': 11.5, 'check': 11.5, 'tape': 12, 'light': 12, 'lady': 12, 'end': 12.5}, ((end, 6, .4), (end, 7, .3), (end, 11, .35), (dream, 8, .5)))
