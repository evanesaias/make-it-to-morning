"""Sound: a sunny ukulele tune in C with claps. The war gets drums, each pop-up is a step higher, and the tune trips over the word 'hard'."""
from cg_sound import *
import sound, mts01 as E
from mts01 import A, S0
sound.ROOM['narrator'] = (.3, .05, 5600, .025); GAIN['popup'] = 1.0; sound.ROOM['popup'] = (.35, .06, 5200, .06)
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); put_voices(E, V); T0 = E.STARTS; Q = .25
def uke(fs, d): fs = fs if isinstance(fs, tuple) else (fs,); x = np.zeros(int(.9 * SR)); [x.__setitem__(slice(int(.012 * i * SR), None), x[int(.012 * i * SR):] + string(f, .9, .75, .992, i)[:len(x) - int(.012 * i * SR)]) for i, f in enumerate(fs)]; return x * decay(.9, .28, .002) / len(fs) ** .6
CH = notes('C4+E4+G4:1 -:.5 C4+E4+G4:.5 -:.5 C4+E4+G4:.5 C4+E4+G4:1 A3+C4+E4:1 -:.5 A3+C4+E4:.5 -:.5 A3+C4+E4:.5 A3+C4+E4:1 F3+A3+C4:1 -:.5 F3+A3+C4:.5 -:.5 F3+A3+C4:.5 F3+A3+C4:1 G3+B3+D4:1 -:.5 G3+B3+D4:.5 -:.5 G3+B3+D4:.5 G3+B3+D4:1')
BS = notes('C3:2 G2:2 A2:2 E2:2 F2:2 C3:2 G2:2 B2:2'); TN = notes('G5:.5 E5:.5 G5:1 C6:1 G5:1 E5:.5 C5:.5 E5:1 A5:2 F5:.5 A5:.5 C6:1 A5:1 F5:1 D5:.5 F5:.5 G5:1 B5:2')
def tune(a, b, g=1, lead=True, beat=Q):
    seq(M, a, b, CH, beat, uke, .30 * g, .2); seq(M, a, b, BS, beat, lambda f, d: pluckb(f, .5), .36 * g); seq(M, a, b, notes('-:1 C3:1'), beat, lambda f, d: clap(), .10 * g, -.3)
    if lead: seq(M, a, b, TN, beat, lambda f, d: pluck(f, .35, 3400), .10 * g, -.15)
hit = lambda t, g=.2, f=420: X.add(pop(f), t, g)
tune(.02, A('hook', 'iliad') - .1, .9); hit(A('hook', 'secret'), .2); t = A('hook', 'iliad'); X.add(stamp_(), t, .34); M.add(bell(N['C4'], 1.6), t, .14)
a, b = T0[2], T0[3]; [X.add(drum(70 if i % 4 == 0 else 92), a + .22 * i, .30 if i % 4 == 0 else .16) for i in range(int((b - a) / .22))]; seq(M, a, b, notes('A3:1 C4:1 B3:1 E4:1 A3:1 G3:1'), .22, lambda f, d: string(f, .5, .6), .22); X.add(woodcreak(.7, seed=9), a + 1.2, .12); X.add(stamp_(), A('war', 'ten'), .30)
a = T0[3]; [X.add(click(1800), A('join', w), .40) for w in ('two', 'clicks')]; X.add(slide_whistle(1300, 420, .75), a + .35, .06); X.add(pop(700), a + 1.15, .16); tune(a, T0[4] - .05, .8, False)
a = T0[4]; [X.add(filt(knock(220 + 24 * i, .12), 2600), S0('leave') + .1 + .24 * i, .24, .4 * (-1) ** i) for i in range(11)]; seq(M, a, T0[5], notes('C3:1 Cs3:1 D3:1 Ds3:1 E3:1 F3:1 Fs3:1 G3:1 Gs3:1 A3:1 As3:1 B3:1 C4:1 Cs4:1'), .24, lambda f, d: pluckb(f, .4), .36)
for i in range(3): X.add(ding(N[('C6', 'Ds6', 'Fs6')[i]]), T0[5 + i] - .02, .09 + .02 * i); X.add(pop(380 + 120 * i), T0[5 + i], .20); M.add(pluckb(N[('C3', 'Ds3', 'Fs3')[i]], .8), T0[5 + i], .42)
tune(T0[8] + .02, T0[9] - .08, .8, False); hit(A('who', 'amazon'), .2, 300); hit(A('who', 'prime'), .18)
a = T0[9]; [(X.add(knock(170, .22), a + q, .50), X.add(clunk(150, .5), a + q, .16)) for q in (.38, .88)]; M.add(pad((N['A2'], N['E3'], N['C4']), T0[10] - a, .3, .4, 800), a, .16)
t = A('pay', 'two'); tune(T0[10], T0[11] - .06, .75, False); [X.add(flutter(.10), t - .3 + 1.5 * i / 30, .10, .4 * (-1) ** i) for i in range(30)]; X.add(kaching(), t + 1.25, .20); a = T0[11]; X.add(slide_whistle(500, 800, .3), a + .2, .05); hit(A('pay', 'nothing'), .2, 260)
tune(T0[12], A('trick', 'hard') - .1, .85); t = A('trick', 'hard'); [X.add(thump(80), t + .285 * i, .30, .3) for i in range(3)]; M.add(clar(N['Fs3'], .5), t, .14)
a = T0[13]; [X.add(click(1500 + 60 * i), a + .02 + .26 * i, .34, .4 * (-1) ** i) for i in range(9)]; seq(M, a, T0[14] - .1, notes('C3:1 G2:1'), Q, lambda f, d: pluckb(f, .4), .34); t = A('trick', 'keep'); [X.add(ding(2000 + 200 * i), t + .15 * i, .05, .5 * (-1) ** i) for i in range(5)]
tune(T0[14], T0[15] - .06, .8, False); hit(A('tip', 'way'), .2); a = T0[15]; M.add(pad((N['C3'], N['Fs3']), T0[16] - a, .2, .2, 700), a, .20); X.add(woodcreak(.8, seed=5), a + .2, .16)
a = T0[16]; X.add(steps(8, .075, 1400), a + .12, .30, -.3); X.add(whoosh(.5), a + .3, .22, -.5); tune(a + .1, TOT - .03, .95)
clear_words(E, V, M, X, B, music=.80, more={'hook': 10, 'end': 10}); mixdown(E, 'mts01', V, M, X, B, music=.80)
