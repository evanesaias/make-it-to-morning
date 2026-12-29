from audio_freeze import *
from sound_greg import *
from sound_band import glock
from sound_river import marimba
import importlib
def find(n):
    import glob, re
    if n in globals(): return globals()[n]
    f = next(p for p in sorted(glob.glob('sound_*.py')) if re.search(rf'^def {n}\(', open(p).read(), re.M)); return getattr(importlib.import_module(f[:-3]), n)
bark, shutter, rip = find('bark'), find('shutter'), tear
import gg131 as E
# GG131. He walks in to a gangster march: tuba, stomps and claps in D minor. Her ex gets the same notes in major on a ukulele, the therapy hour gets a vibraphone, the vest a whole drum line. The mutt gets a music box, and for the last picture the big march stops dead at one small yip.
ep = 'gg131'; EFFECT.update(narrator=tight, deep=deep); GAIN.update(narrator=1.0, deep=1.12); TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); L = E.L; w = E.w; put_voices(E, V); at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; s = lambda n: at[n][0]
RF = (0, None, 0, 3, None, 0, None, -2, 0, None, 5, 3, None, 0, -2, None); R = 73.4
def march(a, b, k=0, z=.150, g=1.0, line=False, thin=False):
    t = a
    while t < b - .04:
        j = k % 16; n = RF[j]
        if n is not None and not thin: M.add(tuba(R * 2 ** (n / 12), z * 1.5), t, .40 * g); M.add(reed(R * 2 * 2 ** (n / 12), z * 1.2), t, .11 * g, .25); M.add(twangy(R * 4 * 2 ** (n / 12), .3, wet=.15), t, .08 * g, -.3)
        if j % 4 == 0: M.add(drum(50, .3), t, .42 * g); M.add(stamp_(), t, .12 * g)
        if j % 4 == 2: M.add(clap(), t, .16 * g, .1); M.add(snap(), t, .10 * g, -.3)
        if line: M.add(brush(.05), t, .10 * g, .3); M.add(drum(190, .07), t, (.16 if j % 4 else .28) * g, -.2); j % 2 and M.add(drum(190, .05), t + z / 2, .10 * g, -.2)
        t += z; k += 1
    return k
def sunny(a, b, z=.150, g=1.0, v='uke'):
    t = a; k = 0; S_ = (0, 4, 7, 12, 9, 7, 4, 7, 5, 9, 12, 9, 7, 4, 2, 0)
    while t < b - .04:
        f = 293.7 * 2 ** (S_[k % 16] / 12); M.add(dict(uke=lambda: uke(f, .4), vib=lambda: vibes(f, .9), box=lambda: mbox(f * 2, .9))[v](), t, .17 * g, .2 * (-1) ** k); k % 4 == 0 and M.add(upright(73.4 * 2 ** ((0, 0, 5, 7)[k // 4 % 4] / 12), .35), t, .36 * g); v == 'uke' and k % 4 == 2 and M.add(shaker(.08), t, .08); t += z; k += 1
def cash(t, g=.12): X.add(kaching(), t, g)
def woof(t, g=.3, f=150, p=0): X.add(bark(.22, f0=f, f1=520, f2=880), t, g, p)
k = march(.02, s('s_buy') - .02, 0, .135, .9); k = march(s('s_buy'), s('s_ex') - .02, 0); sunny(s('s_ex'), s('s_train') - .02); k = march(s('s_train'), s('s_couch') - .02, 0, .155, .8); march(s('s_couch'), s('s_hire') - .02, 0, .125, .9); sunny(s('s_hire'), s('s_bite') - .02, .190, 1.0, 'vib'); march(s('s_bite'), s('s_pay') - .02, 0, .095, 1.0); sunny(s('s_pay'), s('s_law') - .02, .230, .8, 'vib'); march(s('s_law'), s('s_park') - .02, 0, .170, .8); k = march(s('s_park'), s('s_guy') - .02, 0, .165, 1.1, line=True); sunny(s('s_guy'), s('s_sad') - .02, .170, 1.0, 'box'); op = w('presa', 'presa'); march(s('s_presa'), op - .05, 0, .160, .8, thin=True); k = march(op + .30, s('s_last') - .02, 0, .165, 1.1); march(s('s_last'), s('s_last') + .83, k, .165, 1.1, line=True)
def panting(d, f=5.0): t = np.arange(int(d * SR)) / SR; return filt(white(d), [500, 2600], 'band') * np.clip(np.sin(2 * np.pi * f * t), 0, 1) ** 1.5
X.add(scream(.55, 620, 900), .02, .16); [X.add(thump(70), .02 + .143 * i, .26) for i in range(8)]; X.add(flutter(1.0), .05, .12); X.add(squeaky(.08, 1700), .35, .05, .5); [woof(q, .22) for q in (.92,)]
q = s('s_buy'); X.add(clunk(120, .5), q, .22); cash(w('buy', '$') + .0); X.add(growl(1.2, 40, 52, .6), q + 1.55, .30); X.add(snort(.25), L['buy'].t1 + .02, .22)
q = s('s_ex'); X.add(panting(1.0), q + .1, .06); woof(L['ex'].t1 - .02, .16, 260); q = s('s_listens'); [X.add(huff(), q + .7 + .7 * i, .10) for i in range(1)]; X.add(ding(1760), L['ex2'].t1 + .10, .07); X.add(sniff(2), L['ex2'].t1 + .18, .14)
q = s('s_train'); X.add(clap(), q + .02, .10); B.add(crowd(1.0, 5), q, .05); cash(w('train', '$')); [X.add(crinkle(.18), q + 1.40 + .22 * i, .16) for i in range(5)]; X.add(chomp(), q + 1.38, .22)
q, e = at['s_couch']; [(X.add(chomp(), q + .06 + (e - q) / 4.6 * i, .30), X.add(tear(.3), q + .10 + (e - q) / 4.6 * i, .20)) for i in (0, 1, 4)]; X.add(twang(150, .5), L['couch'].t1 + .10, .14); X.add(slurp(.35), L['couch'].t1 + .42, .10, -.4)
q = s('s_hire'); cash(w('hire', '$')); X.add(scribble(.35), q + 1.7, .12, -.3); X.add(creak(.4, 160, 220), q + .3, .07, .3); q = s('s_twice'); X.add(small_yawn(.6), q + .15, .0); X.add(scream(.45, 420, 560), L['hire'].t1 + .02, .10, .3); X.add(scribble(.3), q + .35, .12, -.3)
q, e = at['s_bite']; X.add(chomp(), L['bite'].words[1][1] - .14 if len(L['bite'].words) > 1 else q, .16); [X.add(whoosh(.28), q + .30 + .74 * i, .12, (-.5, .5)[i % 2]) for i in range(int((e - q) / .74))]; X.add(scream(.62, 560, 820), L['bite'].t1 + .03, .30); X.add(growl(.7, 48, 60, .7), L['bite'].t1 + .02, .20); X.add(tear(.3), L['bite'].t1 + .45, .22)
q = s('s_pay'); cash(w('pay', '$')); [X.add(beeper(.09, 1500), q + .25 + .62 * i, .035) for i in range(4)]; [X.add(chomp(), q + .8 + .30 * i, .13) for i in range(4)]
q = s('s_law'); cash(w('law', '$')); X.add(crinkle(.25), L['law'].t1 + .02, .12); woof(L['law'].t1 + .06, .24, 210, .2); X.add(growl(.4, 46, 40, .6), L['law'].t1 + .26, .14, .4)
q = s('s_park'); [X.add(thump(58), q + .05 + .39 * i, .30) for i in range(3)]; B.add(filt(white(1.0), 900), q, .05); q = s('s_vest'); [X.add(clunk(420 + 60 * i, .12), q + .04 + .12 * i, .16) for i in range(4)]; cash(w('vest', '$')); X.add(beeper(.06, 1900), L['vest'].t1 + .06, .06); X.add(beeper(.06, 1500), L['vest'].t1 + .18, .06)
q = s('s_guy'); X.add(shimmer((784, 988, 1175)), q + .10, .06); X.add(slide_whistle(900, 420, .45), s('s_mutt') + .12, .06); X.add(panting(1.1, 6), s('s_mutt') + .8, .06); X.add(bark(.09, f0=620, f1=1100, f2=1900), L['mutt'].t1 + .04, .16)
q = s('s_sad'); [M.add(string(f_, .8, .5), q + .12 + .20 * i, .18) for i, f_ in enumerate((293.7, 277.2, 261.6))]; X.add(panting(.7, 5), q + .05, .09)
q = s('s_presa'); X.add(clunk(110, .6), q + .02, .30); cash(w('presa', '$')); [X.add(clunk(150 + 20 * (i % 3), .2), q + .75 + .9 * i, .14) for i in range(2)]; X.add(boom(.9, 42), op + .20, .50); X.add(clunk(90, .7), op + .20, .40); X.add(growl(1.1, 30, 40, .8), op + .55, .34); X.add(orch_hit(55, .5), op + .22, .14)
q = s('s_suit'); X.add(poof(.4), q, .22); cash(w('end', '$')); [X.add(squeaky(.07, 1100 + 80 * (i % 3)), q + .8 + .35 * i, .05, (-.4, .4)[i % 2]) for i in range(6)]
q = s('s_last'); yp = q + .85; X.add(growl(.7, 36, 44, .7), q + .08, .24); X.add(bark(.10, f0=640, f1=1150, f2=2000, f3=3200), yp, .62); X.add(slide_whistle(300, 900, .18), yp + .10, .10); [X.add(thump(80), yp + .12 + .06 * i, .28) for i in range(4)]; X.add(chatter(12, .07), yp + .34, .16); [X.add(squeaky(.16, 1500 + 200 * i), yp + .42 + .28 * i, .09, (-.4, .4)[i]) for i in range(2)]; X.add(mbox(1174.7, 1.0), yp + 1.10, .20)
M.b *= .85; clear_words(E, V, M, X, B, most=16.0, more={**{q: 11 for q in L}, 'ex': 15, 'couch': 15, 'park': 14, 'tough': 13, 'hire': 13, 'guy': 14, 'vest': 13, 'train': 13, 'bite': 14, 'mutt': 14, 'law': 14, 'end': 13}); shot_levels(E, V, M, X, B); mixdown(E, ep, V, M, X, B)
