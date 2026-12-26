"""Sound for CL02. A boat song in E minor, six to the bar, that breathes like the bay: the bass walks down while the water runs out and up while it runs in, and stands still when the tide turns.
Morris's accordion practises the same tune in the cells, badly, and spoons scratch in its pauses. The film ends one note before the tune gets home: nobody knows how it ended."""
from cg_sound import *
import math, sound as SND, cgl02 as E
from cgl02_base import A, S0, S1
TOT = E.TOTAL
class PeakMix(LongMix):
    """Everything is brought to peak 1 first, so g says how loud it is."""
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, max(0, t), g, pan)
V, M, X, B = LongMix(TOT), LongMix(TOT), PeakMix(TOT), PeakMix(TOT)
for w, room in (('officer', (.5, .10, 4200, .07)), ('bennett', (.7, .14, 4400, .10)), ('deputy', (.4, .06, 4800, .05))): GAIN[w] = 1.0; SND.ROOM[w] = room; EFFECT[w] = lambda x: x + .28 * filt(x, 3000, 'high') - .12 * filt(x, 150)
put_voices(E, V); st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; a0 = lambda k: st[k][0]; b1 = lambda k: st[k][1]
Q = .235                                    # one eighth; a bar is six
OUT = notes('E3:3 B2:3 D3:3 A2:3 C3:3 G2:3 B2:3 Fs2:3'); IN = notes('E2:3 B2:3 Fs2:3 C3:3 G2:3 D3:3 A2:3 E3:3'); SWAY = notes('E2:3 B2:3 E2:3 B2:3 C3:3 G2:3 B2:3 Fs2:3')
TUNE = notes('B3:2 E4:1 G4:2 Fs4:1 E4:3 B3:3 C4:2 E4:1 A4:2 G4:1 Fs4:3 B3:3 B3:2 E4:1 G4:2 A4:1 B4:3 G4:3 Fs4:2 E4:1 Ds4:2 Fs4:1 E4:5 -:1')
CH = notes('-:1 G3+B3:1 G3+B3:1 -:1 G3+B3:1 G3+B3:1 -:1 A3+C4:1 A3+C4:1 -:1 Fs3+A3:1 Fs3+A3:1'); SN = notes('-:3 E2:3'); BR = notes('E2:1 E2:1 E2:1')
def band(a, b, who='bcas', g=1.0, beat=Q, bass=SWAY, off=0):
    if 'b' in who: seq(M, a, b, bass, beat, lambda f, d: pluckb(f, .6), .36 * g)
    if 'c' in who: seq(M, a, b, TUNE, beat, clar, .15 * g, -.25, .92, off)
    if 'a' in who: seq(M, a, b, CH, beat, lambda f, d: accord(f, d * .7), .13 * g, .3)
    if 's' in who: seq(M, a, b, SN, beat, lambda f, d: fsnap(), .11 * g, .4); seq(M, a, b, BR, beat, lambda f, d: brushk(.12), .035 * g, -.4)
def low(a, b, ks, g=.18, cut=700): M.add(pad(tuple(N[k] for k in ks), b - a, min(.8, (b - a) * .3), min(.8, (b - a) * .3), cut), a, g)
def cl(k, d, t, g=.16): M.add(clar(N[k], d), t, g)
def hit(t, g=.34): X.add(stamp_(), t, g)
def paper_(d=.25): return filt(white(d), [1400, 7000], 'band') * adsr(d, .02, d * .7)
def scr(d=.22, seed=1): r = np.random.default_rng(seed); x = filt(r.normal(0, 1, int(d * SR)), [900, 5200], 'band'); return x * (.35 + .65 * (np.sin(2 * np.pi * 26 * T(len(x) / SR)[:len(x)]) > 0)) * np.sin(np.pi * np.arange(len(x)) / len(x))
def dig(a, b, g=.10, gap=.42, pan=0.0, seed=1):
    t, i = a, 0
    while t < b - .25: X.add(scr(.2, seed + i % 7), t, g * (1 if i % 2 else .7), pan); X.add(stone(500 + 90 * (i % 4), .1, i), t + .19, g * .45, pan) if i % 2 else None; t += gap; i += 1
def waves(a, b, g=.10, seed=5): B.add(lapping(b - a, seed), a, g)
def wind(a, b, g=.05, seed=3): d = b - a; r = np.random.default_rng(seed); m = int(d * SR); k = max(4, int(d * 1.4)); e = np.interp(np.arange(m), np.linspace(0, m, k), r.uniform(.35, 1, k)); B.add(filt(r.normal(0, 1, m), [180, 800], 'band') * e * adsr(d, min(.5, d * .3), min(.6, d * .3)), a, g, -.1)
def walk(a, n, gap=.42, f=900, g=.12, pan=0): X.add(steps(n, gap, f), a, g, pan)
def swell(t, d=1.6, g=.30): x = filt(white(d), [90, 900], 'band') * np.sin(np.pi * np.clip(T(d) / d, 0, 1)) ** 1.6; X.add(x, t, g); M.add(clar(N['E2'], d), t, .16)          # the Water comes up
def pump(a, b, gap=.8, g=.12):
    t = a
    while t < b - .3: X.add(filt(white(.34), [300, 2600], 'band') * adsr(.34, .05, .2), t, g); M.add(accord((N['E4'], N['Fs4']), .28), t, .05); t += gap
for k, w in E.TURNS.items():
    if k in st and k not in ('a11',): X.add(splat() if w == 'ink' else swish(.24), a0(k) + .02, .15 if w == 'ink' else .11)
# ---- the count ----
a, b = at('a1'); low(.05, a0('a3'), ('E2', 'B2'), .15); M.add(bell(N['E3'], 3.0), .25, .08); seq(M, 1.2, a0('a3') - .1, SWAY, Q * 1.25, lambda f, d: pluckb(f, .5), .28); X.add(chain(.4), .6, .06, .4)
a, b = at('a2'); walk(a, 9, .40, 850, .20, .4); X.add(keyring(.8), a + .5, .07, .5)
t = A('q1', 'reached'); X.add(rub(.5, 200, 1400), t, .14); X.add(thump(90), A('q1', 'hit') + .02, .42); X.add(thump(80), A('q1', 'pillow') + .05, .30); seq(M, a0('a3'), A('q1', 'hit') - .1, notes('E2:1 -:1 E2:1'), Q, lambda f, d: pluckb(f, .4), .26)
t = S0('q2'); M.add(cluster(49, 1.8), t - .02, .40); X.add(boom(1.0, 60), t, .34); f = a0('a4') + .75; X.add(knock(170, .2), f, .55); X.add(stone(300, .2, 3), f + .01, .28); [X.add(knock(210 - 12 * i, .12), f + .52 + .5 * i, .30 * .6 ** i, .2 * i) for i in range(3)]; X.add(under(filt(white(1.4), [120, 900], 'band') * decay(1.4, .5, .05), 900), f + .1, .10)
band(a0('a5') + .1, a0('a7') - .05, 'ba', .85); hit(A('open2', 'painted'), .20); hit(A('open2', 'real'), .20); n = 6; [X.add(scribble(.12, i), a0('a6') + .1 + .29 * i, .12, -.3) for i in range(n)]; hit(A('open2', 'man'), .34)
a, b = at('a7'); [X.add(pop(260 + 50 * i), t, .14, p) for i, (t, p) in enumerate(((A('open3', 'there'), 0), (A('open3', 'two') - .1, -.5), (A('open3', 'two') + .1, .5)))]; hit(A('open3', 'three'), .44); M.add(cluster(41.2, 1.6), A('open3', 'three'), .26); band(a + .1, A('open3', 'three') - .1, 'b', .8)
a, b = at('a8'); waves(a, b + .4, .16); X.add(foghorn(1.8, 82), a + .1, .10, .4); wind(a, b, .06)
a, b = at('a9'); [(hit(A('open4', w), .42), M.add(pluckb(N[k], .8), A('open4', w), .36)) for w, k in (('walls', 'G2'), ('bars', 'Fs2'), ('guards', 'E2'))]
a, b = at('a10'); waves(a, b, .15, 7); low(a, b, ('E2', 'B2', 'F3'), .18, 600); [cl(k, .9, A('open4', w), .13) for w, k in (('slept', 'E3'), ('looked', 'F3'), ('lost', 'Gs3'))]; X.add(foghorn(1.4, 73), a + .8, .06, .5)
a, b = at('a11'); swell(a - .25, 1.5, .55); M.add(cluster(41.2, 2.0), a, .34); X.add(splashing(1.1, 1.3), a + .1, .22); a, b = at('a12'); X.add(paper_(.3), A('open5', 'kept') - .2, .22, .3); hit(A('open5', 'timetable'), .30); waves(a, b, .10); seq(M, A('open5', 'kept') + .2, b - .1, SWAY, Q, lambda f, d: pluckb(f, .6), .34)
# ---- 1 the best guard ----
a, b = at('b1'); band(a + .15, b - .05, 'bcas', .85); waves(a, b, .07); X.add(gull(1450, 3), a + .8, .05, .5); X.add(rub(1.2, 200, 1200), A('rock1', 'swim'), .07); hit(A('rock1', 'mile'), .20)
a, b = at('b2'); t = a; seq(M, a, A('rock2', 'maneating') - .05, notes('E2:1 F2:1'), .30, lambda f, d: clar(f, d), .24); hit(A('rock2', 'maneating'), .42); M.add(cluster(41.2, 1.8), A('rock2', 'maneating'), .32); a, b = at('b3'); X.add(bubbling(b - a, 22), a, .10); band(a + .2, b - .1, 'ba', .7); X.add(squeak(.3, 700), A('rock2', 'small') + .1, .06)
a, b = at('b4'); X.add(shimmer([N[k] for k in ('B5', 'E6', 'G6', 'B6')], .08, 1.2), A('rock3', 'cold') - .05, .10, .3); low(a, b, ('E2', 'B2', 'G3'), .16); waves(a, b, .10)
a, b = at('b5'); band(a, a0('b6'), 'b', .9, bass=OUT); o, i = A('rock3', 'out', 2), A('rock3', 'then'); low(a0('b6'), i, ('E3', 'B2'), .12); br = lambda d, up: filt(white(d), [150, 1300], 'band') * (np.linspace(.15, 1, int(d * SR)) if up else np.linspace(1, .1, int(d * SR))) ** 1.5 * adsr(d, .1, .15); X.add(br(1.5, False), a0('b6') + .6, .24); seq(M, a0('b6'), i - .05, OUT, Q, lambda f, d: pluckb(f, .6), .38); X.add(br(1.6, True), i - .1, .26); seq(M, i, b1('b6') - .3, IN, Q, lambda f, d: pluckb(f, .6), .38)
a, b = at('b7'); [X.add(tick(1500 + 14 * i), a + .02 * i, .05, -.6 + .034 * i) for i in range(36)]; [X.add(knock(200 - 18 * i, .14), A('rock4', w) - .3, .26) for i, w in enumerate(('caught', 'shot', 'drowned', 'missing'))]; low(a + .8, b, ('E2', 'B2'), .15, 500); a, b = at('b8'); cl('G3', .9, A('rock4', 'three'), .16); cl('Fs3', 1.2, A('rock4', 'ours'), .16); hit(A('rock4', 'ours'), .28)
a, b = at('b9'); band(a + .1, b - .1, 'bca', .7); waves(a, b, .09, 8); X.add(foghorn(.9, 110), a + .7, .06, .3); hit(A('rock5', 'million'), .20); hit(A('rock5', 'week'), .30); a, b = at('b10'); X.add(chain(.3), a, .08); X.add(ding(N['E6']), a + .25, .09); low(a, b, ('E2', 'B2', 'G3'), .15)
# ---- 2 the tablespoon trio ----
a, b = at('c1'); band(a + .15, b - .05, 'bcs', .85); [hit(A('men1', w), .20) for w in ('frank', 'john', 'clarence', 'allen')]; a, b = at('c1b'); walk(a + .3, 9, .27, 1100, .14, .2); X.add(doorslam(.6), a + .05, .16, -.6); band(a, b - .1, 'bca', .75)
a, b = at('c2'); X.add(drip(1100), a + .6, .06, .6); X.add(drip(950), a + 2.7, .05, .6); [X.add(pop(300 + 40 * i), A('men2', w) - .04, .13, p) for i, (w, p) in enumerate((('vent', 0), ('passage', .5), ('wall', .1)))]; band(a + .2, b, 'b', .75); a, b = at('c2b'); wind(a, b, .12, 9); X.add(crackle_ice(.7), a + .3, .12); X.add(crackle_ice(.7, 4), a + 1.4, .10); low(a, b, ('E2', 'B2'), .14)
a, b = at('c3'); dig(a, b, .24, .39); hit(A('men3', 'spoons'), .34); a, b = at('c4'); X.add(paper_(), a, .20); X.add(whoosh(.3), a, .10); band(a + .2, b - .3, 'bcas', .85); a, b = at('c5'); [X.add(ding(N[k]), a + .1 * i, .08, -.5 + .3 * i) for i, k in enumerate(('E5', 'G5', 'B5'))]; X.add(ding(N['F5']), A('men3', 'four'), .16, .5); cl('F3', 1.6, A('men3', 'four') + .05, .16)
a, b = at('c6'); band(a, A('men4', 'motor') - .05, 'b', .8); t = A('men4', 'loud') - .1; m = motor(max(.4, b - t), 60, 74, .5); X.add(filt(np.tanh(m * 2), [200, 3200], 'band') * adsr(b - t, .05, .08), t, .15, .4); X.add(cork(), A('men4', 'motor'), .14, .2)
# the accordion: the tune of the film, by somebody who is thinking of something else
def practise(a, b, g=.22, bad=True, beat=.28, dug=True):
    P = [('B3', 2), ('E4', 1), ('G4', 2), ('Fs4', 1), ('E4', 2), (None, 1), ('B3', 2), ('E4', 1), ('G4', 2), ('Gs4', 1.6), (None, 1.4), ('B3', 2), ('E4', 1), ('G4', 2), ('Fs4', 1), ('Ds4', 1.2), ('E4', 1.8), (None, 1.5), ('C4', 2), ('E4', 1), ('As4', 1.7), (None, 1), ('A4', 2), ('G4', 1), ('Fs4', 3)]
    t, i = a, 0
    while t < b - .2:
        k, d = P[i % len(P)]; d *= beat
        if k: M.add(accord((N[k],), min(d * .96, b - t)), t, g); (M.add(accord((N['E3'], N['B3']), min(beat * .8, b - t)), t, g * .35) if i % 3 == 0 else None)
        elif dug: [X.add(scr(.12, j), t + .13 * j, .14, .4) for j in range(int(d / .13))]
        t += d; i += 1
a, b = at('c7'); practise(A('men4', 'music') - .3, b, .16, dug=False); a, b = at('c8'); e = S1('men5') + .1; practise(a, e, .12, dug=False); practise(e, b - .05, .42); dig(e, b - .1, .10, .56, .5, 3)
X.add(stone(420, .3, 2), b - .5, .16, .5); a, b = at('c9'); low(a, b, ('E2', 'B2'), .13); [X.add(stone(400 + 60 * i, .12, i), A('men6', 'less') - .3 + .17 * i, .15) for i in range(5)]; X.add(rub(.4, 500, 3000), A('men6', 'cardboard') - .2, .20, .3); X.add(knock(300, .1), A('men6', 'cardboard') + .28, .22); band(A('men6', 'painted') - .2, b - .3, 'bc', .75)
# ---- 3 fifty raincoats ----
a, b = at('d1'); t = A('coat1', 'through'); [X.add(clank(520 + 60 * i, .4), t + .5 + .4 * i, .06, .1) for i in range(6)]; band(a + .15, b, 'bcs', .75, bass=IN); a, b = at('d2'); [X.add(scr(.1, i), a + .2 + .19 * i, .07, .3 * (-1) ** i) for i in range(9)]; hit(A('coat1', 'factory'), .28); band(a, b, 'bcas', .85)
a, b = at('d3'); t = A('coat2', 'disappear') - .4; [X.add(whoosh(.22), t + .2 * i, .09, .6 * math.sin(i * 2.1)) for i in range(15)]; band(a, t, 'b', .8); seq(M, t, t + 3.2, notes('E3:1 G3:1 B3:1 E4:1 D4:1 B3:1 G3:1 Fs3:1'), .2, lambda f, d: pluck(f, .3, 2600), .13); band(t + 3.3, b - .4, 'ba', .75); hit(A('coat2', 'fifty') + .1, .16)
a, b = at('d4'); X.add(rub(.4, 300, 2600), a + .1, .10, -.6); X.add(flutter(.5), A('coat3', 'raft') - .1, .20); [X.add(tick(1500), A('coat3', w) - .1, .10) for w in ('six', 'fourteen')]; band(a, b, 'bca', .75); a, b = at('d5'); pump(a, b, .8, .20); seq(M, a, b, notes('E2:1 F2:1 Fs2:1 G2:1 Gs2:1 A2:1 As2:1 B2:1 C3:1'), .4, lambda f, d: pluckb(f, .4), .30)
a, b = at('d6'); M.add(accord((N['E4'], N['F4'], N['As4']), .5), a + .25, .20); M.add(accord((N['Ds4'], N['A4']), .6), a + .85, .18); hit(A('coat3', 'two') - .02, .48)
a, b = at('d7'); t = A('coat4', '2003'); band(a, t - .2, 'b', .75); X.add(splashing(1.0, .8), A('coat4', 'hardly'), .16, -.5); cl('F3', .5, A('coat4', 'hardly') + .1, .12); cl('E3', .8, A('coat4', 'hardly') + .6, .12); X.add(static(.3), t - .2, .10, .5); B.add(lapping(b - t, 3), t, .07, .4); band(t + .1, A('coat4', 'so') - .1, 'bca', .7, bass=IN); hit(A('coat4', 'maybe'), .28); cl('As3', 1.0, A('coat4', 'maybe'), .12)
a, b = at('d8'); band(a, b - .1, 'bc', .65); [X.add(paper_(), A('coat5', w) - .08, .20, -.4) for w in ('fbi', 'radio', 'historian')]; a, b = at('d9'); snip = lambda: np.concatenate([filt(white(.05), [2500, 9000], 'band') * decay(.05, .02), np.zeros(int(.04 * SR)), click(3200)]); [X.add(snip(), a + .15 + .39 * i, .13, .2) for i in range(int((b - a - .2) / .39))]; band(a, b, 'ba', .75)
a, b = at('d10'); walk(a, 10, .45, 800, .22, .1); low(a, b1('d11'), ('E2', 'B2', 'F3'), .14, 600); X.add(keyring(.6), a + 1.2, .05, .2); a, b = at('d11'); X.add(click(1700), a, .16); [X.add(scribble(.14, i), a + 1.0 + .3 * i, .12, .4) for i in range(2)]; cl('E3', 1.0, A('coat6', 'going'), .13)
# ---- 4 the night ----
a, b = at('e1'); waves(a, b, .11, 4); M.add(bell(N['E3'], 3.2), A('night1', 'half') - .1, .13); X.add(breaker(), A('night1', 'out') - .05, .34); low(a, b1('e3'), ('E2', 'B2'), .15, 500); X.add(foghorn(1.6, 82), a + .5, .06, -.5)
a, b = at('e2'); [X.add(rub(.25, 400, 2600), A('night2', 'come') - .1 + .12 * i, .14, -.5 + .5 * i) for i in range(3)]; t = A('night2', 'heads') - .4; [X.add(thump(80), t + .3 + .14 * i, .24, -.5 + .5 * i) for i in range(3)]; seq(M, a, b, notes('E2:1 -:1 E2:1 -:1 F2:1 -:1'), .26, lambda f, d: pluckb(f, .4), .34); a, b = at('e3'); dig(a + .1, b, .24, .29, .2, 5)
a, b = at('e4'); hit(A('night3', 'hard'), .40); M.add(cluster(43.6, 1.6), A('night3', 'hard'), .24); dig(a, A('night3', 'hard') - .2, .15, .33, 0, 2); [X.add(clank(420 + 50 * i, .4), A('night3', 'and') + .15 + .3 * i, .08, .5) for i in range(5)]; cl('G3', 1.0, A('night3', 'and'), .13); cl('Fs3', 1.0, A('night3', 'wait'), .13)
a, b = at('e5'); low(a, b, ('C3', 'G3', 'E3'), .13, 900); X.add(scribble(1.0), A('night4', 'told') - .1, .10, .3); a, b = at('e6'); [(X.add(scribble(.2, i), A('night4', w) + .05, .18), M.add(pluckb(N[k], .5), A('night4', w), .34)) for i, (w, k) in enumerate((('spoons', 'E2'), ('coats', 'G2'), ('raft', 'B2'), ('plan', 'E3')))]; cl('Ds3', 1.8, A('night4', 'ends'), .18)
a, b = at('e7'); wind(a, b, .10, 11); [X.add(clank(430 + 40 * (i % 4), .4), a + .2 + .37 * i, .08, .1) for i in range(5)]; seq(M, a, A('night5', 'push') - .1, IN, .2, lambda f, d: pluckb(f, .4), .32); X.add(creak(.6, 120, 210), A('night5', 'push') - .3, .16); X.add(whoosh(.35), A('night5', 'push') + .1, .12); t = A('night5', 'bang'); X.add(doorslam(.9), t - .02, .62); X.add(clank(190, 1.0), t, .40); X.add(boom(1.2, 46), t, .40)
t = A('night5', 'hubcap'); X.add(hubcap(1.9), t + .25, .34, .3)
a, b = at('e9'); [X.add(under(footfall(np.random.default_rng(i)), 900), a + .15 + .36 * i, .20, -.4 + .1 * i) for i in range(11)]; low(a, b, ('E2', 'F2'), .14, 500); a, b = at('e10'); seq(M, a, b, notes('E2:1 G2:1 B2:1 E3:1 D3:1 B2:1 A2:1 Fs2:1'), .19, lambda f, d: pluckb(f, .4), .36); walk(A('night6', 'roof') - .4, 5, .17, 700, .12, -.2); X.add(slide(.5), A('night6', 'pipe') - .2, .16); X.add(chain(.4), A('night6', 'fence') - .1, .16, .4)
a, b = at('e11'); waves(a, b, .15, 9); pump(a + .1, b, .85, .15); a, b = at('e12'); X.add(splashing(1.2, 1.1), A('night7', 'water') + .1, .28); waves(a, b, .17, 12); M.add(clar(N['E2'], 2.6), A('night7', 'water') + .25, .18)
a, b = at('e13'); [hit(A('night7', w), .22) for w in ('saw', 'heard')]; low(a, b, ('E2', 'B2', 'F3'), .13, 500); X.add(scribble(.3), A('night7', 'wrote'), .08); cl('F3', 1.4, A('night7', 'time'), .16); a, b = at('e14'); waves(a, b, .09); [X.add(tick(1500 if i % 2 else 1250), a + .1 + 1 / 3 * i, .09) for i in range(int((A('night8', 'whole') - a) * 3))]; hit(A('night8', 'whole'), .38); band(A('night8', 'whole') + .2, b - .1, 'bca', .85)
# ---- 5 get up for count ----
a, b = at('f1'); walk(a + .1, 12, .5, 800, .16, -.2); [(M.add(pluckb(N[k], .6), A('morn1', w, n), .36), X.add(scribble(.12, i), A('morn1', w, n) + .5, .10)) for i, (w, n, k) in enumerate((('morris', 1, 'E2'), ('anglin', 1, 'E2'), ('anglin', 2, 'E2')))]; X.add(snoring(.8) if False else breath_out(1.0), A('morn1', 'anglin') + 1.0, .05); a, b = at('f1b'); [X.add(ding(N[k]), a + .1 + .1 * i, .09) for i, k in enumerate(('E5', 'Gs5', 'B5'))]; M.add(accord((N['E4'], N['Gs4'], N['B4']), .8), a + .35, .15)
a, b = at('f2'); s = siren(b1('f3') - a, 420, 900, 2.6); X.add(s * np.interp(np.arange(len(s)), [0, SR * .4, SR * 3.5, len(s)], [0, 1, .30, .12]), a + .02, .24); hit(a, .3)
a, b = at('f3'); [X.add(bark(.19, 240 - 30 * (i % 2)), a + .25 + q, .20, -.2 + .3 * (i % 2)) for i, q in enumerate((0, .3, .75, 1.05))]; waves(A('morn2', 'they', 2), b, .12, 6); X.add(foghorn(.9, 120), A('morn2', 'boats') - .4, .09, .5); seq(M, a, b, notes('E2:1 E2:1 G2:1 E2:1 A2:1 G2:1'), .2, lambda f, d: pluckb(f, .35), .30)
a, b = at('f4'); [X.add(knock(220 + 20 * (i % 3), .1), A('morn3', 'start') - .5 + .17 * i, .15, -.5 + .1 * i) for i in range(9)]; hit(A('morn3', 'start'), .32); M.add(tuba(N['E2'], .3), A('morn3', 'im') - .05, .20); M.add(tuba(N['B1'], .5), A('morn3', 'im') + .32, .20); a, b = at('f4b'); [X.add(tick(1300 + 40 * i), a + .08 * i, .10, -.4 + .08 * i) for i in range(10)]; hit(A('morn3', 'nearly'), .30)
a, b = at('f5'); band(a + .1, b - .4, 'bca', .72); [X.add(scribble(.7), A('morn4', w) - .2, .10) for w in ('angel', 'across')]
# ---- 6 lost property ----
a, b = at('g1'); band(a + .15, b, 'bcas', .8, bass=IN); X.add(ding(N['E6']), a + .15, .10, .4); [X.add(knock(180 + 40 * i, .16), A('bay1', 'hand') + .15 + .13 * i, .24, (-.6, .2, .5)[i]) for i in range(3)]; a, b = at('g2'); waves(a, b, .15, 2); X.add(gull(1380, 2), a + .5, .05, .5); X.add(knock(260, .12), a + .4, .18, -.4); band(a, b - .3, 'b', .7)
a, b = at('g3'); X.add(crinkle(.3), a + .2, .14, -.3); X.add(crinkle(.3, 4), a + .9, .12, -.3); X.add(paper_(.35), A('bay3', 'inside') - .1, .20, .3); low(a + .3, b, ('E2', 'B2', 'G3'), .15, 800); [X.add(tick(1700), A('bay3', 'names') + .16 * i, .05, .3) for i in range(6)]; a, b = at('g4'); low(a, b, ('E2', 'B2'), .13, 500); M.add(bell(N['E3'], 2.6), S1('b1') - .05, .07)
a, b = at('g5'); waves(a, b, .15, 13); X.add(plip(700), A('bay4', 'lose') + .35, .28, -.5); band(a, b - .3, 'bc', .65); hit(A('bay4', 'proof'), .22); a, b = at('g6'); waves(a, A('bay5', 'and') - .1, .20, 14); X.add(gull(1500, 3, 2), a + .7, .06, -.4); t = A('bay5', 'and') - .1; seq(M, t, b, OUT, Q, lambda f, d: pluckb(f, .6), .32); cl('F3', 1.4, A('bay5', 'ocean'), .14)
a, b = at('g7'); waves(a, b, .13, 15); low(a, b, ('E2', 'B2', 'G3'), .16, 600); X.add(foghorn(2.2, 73), a + .3, .09, .2); M.add(bell(N['E3'], 3.6), A('bay6', 'nobody') + .05, .09)
a, b = at('g8'); band(a + .1, A('bay7', 'you') - .1, 'bcs', .65); X.add(motor(1.2, 30, 26, .4), a + .1, .10, -.4); waves(a, b, .06); hit(A('bay7', 'one') - .02, .28); hit(A('bay7', 'midnight') - .02, .28); cl('Ds3', 1.4, A('bay7', 'time', 1) - .1, .16)
a, b = at('g9'); [X.add(paper_(.12), a + .13 * i, .09, .3 * (-1) ** i) for i in range(17)]; low(a + .2, b, ('E2', 'B2'), .14, 500); [X.add(scribble(.25, i), A('bay8', w), .11) for i, w in enumerate(('car', 'nobody'))]; t = A('bay8', '1979'); X.add(stamp_(), t + .1, .62); X.add(boom(1.0, 55), t + .1, .20); X.add(doorslam(.8), b - .55, .10)
# ---- 7 fifty little boats: the machine has no swing ----
def grid(a, b, g=.10, f=('E4', 'B4', 'G4', 'B4')):
    t, i = a, 0
    while t < b - .1: M.add(pluck(N[f[i % len(f)]], .2, 2600), t, g, .5 * (-1) ** i); t += .235; i += 1
a, b = at('h1'); grid(a + .3, b, .09); X.add(blip(620), a + .2, .10); X.add(blip(780), a + .35, .10); low(a, b, ('E2', 'B2'), .13, 600); hit(A('tide1', 'one'), .22)
a, b = at('h2'); grid(a, b, .10); t0 = A('tide2', 'every'); [X.add(plip(620 + 45 * i), t0 + (b - a - 2.6) * i / 17, .13, .5 * math.sin(i)) for i in range(17)]; seq(M, a, b, SWAY, Q, lambda f, d: pluckb(f, .6), .28)
a, b = at('h3'); seq(M, a, b, OUT, Q, lambda f, d: pluckb(f, .6), .42); X.add(br(2.2, False), a + .6, .22, -.3); waves(a, b, .10, 21); [cl(k, .8, A('tide3', 'and') - .1 + .5 * i, .13) for i, k in enumerate(('E3', 'D3', 'C3', 'B2'))]
a, b = at('h4'); seq(M, a, b, IN, Q, lambda f, d: pluckb(f, .6), .42); X.add(br(2.2, True), a + .8, .22, .4); waves(a, b, .10, 22); M.add(pad((N['E3'], N['F3']), 2.0, .5, .6, 900), A('tide4', 'cold') - .1, .14)
a, b = at('h5'); t = A('tide5', 'slows'); s = A('tide5', 'stops'); r = A('tide5', 'turns'); seq(M, a, t, OUT, Q, lambda f, d: pluckb(f, .6), .42); q = t
for i, k in enumerate(('B2', 'A2', 'G2', 'Fs2')):
    if q < s - .1: M.add(pluckb(N[k], .8), q, .40); q += .30 * 1.35 ** i
waves(a, t, .12, 23); [M.add(pluckb(N[k], .7), r + .02 + Q * 1.5 * i, .42) for i, k in enumerate(('E2', 'B2', 'E3')) if r + Q * 1.5 * i < b]; X.add(br(.9, True), r - .1, .22); X.add(ding(N['E6']), s + .1, .05)
a, b = at('h6'); band(a, b, 'bcas', .85, bass=IN); [X.add(splashing(.6, .7, i), a + .1 + .55 * i, .14, -.3 + .1 * i) for i in range(6)]; hit(A('tide6', 'land'), .30); a, b = at('h7'); band(a, A('tide6', 'thats') - .3, 'ba', .7, bass=IN); waves(a, b, .08, 24); hit(A('tide6', 'thats') + .1, .28); cl('E4', 1.0, A('tide6', 'paddle'), .12)
a, b = at('h8'); band(a, A('tide7', 'very') - .1, 'bc', .7, bass=OUT); hit(A('tide7', 'plan', 2) - .02, .36); M.add(cluster(41.2, 1.7), A('tide7', 'plan', 2), .22); low(A('tide7', 'very'), b, ('E2', 'B2'), .14, 500)
# ---- 8 half an hour ----
a, b = at('i1'); [X.add(tick(1500 if i % 2 else 1250), a + .3 + .47 * i, .09) for i in range(int((b - a - .4) / .47))]; seq(M, a + .3, b, OUT, Q * 2 / 1.5, lambda f, d: pluckb(f, .6), .30); hit(A('half1', 'ten'), .28); waves(a, b, .06)
a, b = at('i2'); hit(A('half2', 'half'), .26); X.add(knock(170, .2), A('half2', 'head') + .05, .36, .5); t = A('half2', 'everything'); low(t - .3, b, ('E2', 'B2', 'F3'), .18, 600); waves(t - .1, b, .17, 31); M.add(clar(N['E2'], 2.0), t + .2, .16)
a, b = at('i3'); wind(a, b, .10, 17); waves(a, b, .15, 32); [X.add(splashing(.6, .8, i), a + .3 + .78 * i, .13, -.4 + .06 * i) for i in range(int((b - a - .5) / .78))]; seq(M, a, b, notes('E2:1 -:1 E2:1 -:1 F2:1 -:1'), .27, lambda f, d: pluckb(f, .4), .30); a, b = at('i3b'); waves(a, b, .12, 33); M.add(pad((N['C3'], N['E3'], N['G3']), b - a, .5, .8, 1000), a, .18); hit(A('half2b', 'alive'), .24); X.add(doorslam(.8), A('half2b', 'alcatraz') + .2, .18)
a, b = at('i4'); [(X.add(pop(300 + 50 * i), A('half3', w, n) - .05, .15, -.5 + .5 * i), M.add(pluckb(N[k], .7), A('half3', w, n), .36)) for i, (w, n, k) in enumerate((('hair', 1, 'E2'), ('pillow', 1, 'G2'), ('tide', 2, 'As2')))]; cl('F3', 1.4, A('half3', 'tide', 2) + .1, .15)
a, b = at('i5'); X.add(paper_(.3), a + .1, .22, -.2); X.add(scribble(1.2), A('half4', 'john') - .2, .10); band(a + .2, A('half4', 'fbis') - .1, 'bc', .65); low(A('half4', 'fbis'), b, ('E2', 'B2', 'F3'), .14, 600); X.add(stamp_(), A('half4', 'inconclusive') + .02, .56)
a, b = at('i6'); [X.add(thump(90), a + .1 + .13 * i, .14, .5) for i in range(4)]; band(a + .1, b - .1, 'bcs', .7); a, b = at('i7'); t = S1('d1'); M.add(accord((N['E4'], N['Gs4'], N['B4']), .22), t + .04, .20); M.add(pluckb(N['E2'], .6), t + .04, .40); M.add(pluckb(N['E2'], .6), t + .30, .40)
a, b = at('i8'); seq(M, a, A('half6', 'frank') - .3, SWAY, Q, lambda f, d: pluckb(f, .6), .28); [X.add(scribble(.12, i), A('half6', w), .10) for i, w in enumerate(('arrested', 'dead', 'ninetynine'))]; M.add(bell(N['E3'], 3.4), A('half6', 'hundred'), .17); low(A('half6', 'frank'), b, ('C3', 'G3', 'E3'), .16, 900)
# ---- the report ----
a, b = at('j1'); waves(a, b, .11, 41); X.add(power_down(1.2), a + .7, .14); X.add(doorslam(1.0), A('end1', 'closed') + .05, .34); low(a, b, ('E2', 'B2'), .15, 500); a, b = at('j2'); [X.add(ding(N[k]), a + .1 * i, .07) for i, k in enumerate(('E5', 'G5', 'B5'))]; band(a + .3, A('end1', 'wasnt') - .2, 'bcas', .75); t = A('end1', 'wasnt'); X.add(rub(.25, 400, 2600), t - .05, .24); X.add(rub(.25, 400, 2600), t + .15, .24); cl('E3', 1.0, t + .2, .14)
a, b = at('j3'); swell(a - .1, 1.6, .34); waves(a, b, .10, 42); X.add(crackle_ice(.7), A('end2', 'salt'), .18, -.5); X.add(paper_(.3), A('end2', 'millions') - .1, .18, .5); X.add(drip(1000), A('end2', 'drink'), .10); low(a, b, ('E2', 'B2', 'G3'), .15, 700); a, b = at('j4'); [X.add(tick(1500 + 40 * i), A('end2', 'alcatraz') + .035 * i, .07, -.3) for i in range(12)]; [X.add(tick(1500 + 40 * i), A('end2', 'atlanta') + .035 * i, .07, .4) for i in range(4)]; X.add(kaching() if 'kaching' in globals() else ding(N['G6']), A('end2', 'three') + .1, .16); seq(M, a, b, SWAY, Q, lambda f, d: pluckb(f, .6), .28)
a, b = at('j5'); waves(a, b, .10, 43); [cl(k, .55, A('end3', 'couldnt') + .42 * i, .16) for i, k in enumerate(('G3', 'Fs3', 'F3', 'E3'))]; seq(M, a, A('end3', 'couldnt') - .1, SWAY, Q, lambda f, d: pluckb(f, .6), .30)
a, b = at('j6'); band(a + .1, A('end4', 'everything') - .1, 'b', .75); [(hit(A('end4', w), .30), M.add(pluckb(N[k], .8), A('end4', w), .38)) for w, k in (('guards', 'E2'), ('count', 'G2'), ('pillow', 'B2'))]
a, b = at('j7'); t = A('end5', 'or') - .1; waves(a, b, .10, 44); band(a, t, 'bca', .75, bass=OUT); seq(M, t, b + .1, IN, Q, lambda f, d: pluckb(f, .6), .40); X.add(br(1.8, True), t, .16, .3)
a, b = at('j8'); waves(a, b, .16, 45); low(a, b - .8, ('E2', 'B2', 'G3'), .16, 800); LAST = [('B3', 2), ('E4', 1), ('G4', 2), ('Fs4', 1), ('E4', 3), ('B3', 3), ('Fs4', 2), ('E4', 1), ('Ds4', 5)]; t = a + .4       # and then it should come home to E, and does not
for k, d in LAST: M.add(accord((N[k],), d * .30 * .96), t, .13 if t < S1('end6') else .17); t += d * .30
X.add(foghorn(1.6, 82), b - 2.0, .05, .5)
if __name__ == '__main__': mixdown_long(E, 'cgl02', V, M, X, B, music=.80, fx=1.35, bed=1.3, want=10.0)
