"""Sound for CL03. A minuet in C on a harpsichord, with plucked bass and a small recorder: company manners. Every rule closes with the same little curtsey (two chords and a turn).
In the jewel room the minuet stops in the middle of a bar and there is no curtsey. For the chase it comes back in a hurry as a jig in C minor. The King has the same tune in his boots (tuba). At the very end the curtsey is played once more, and the last chord has one low note too many: a big thumb."""
from cg_sound import *
import functools, math, sound as SND, cgl03 as E
from cgl03_base import A, S0, S1
TOT = E.TOTAL
class PeakMix(LongMix):
    """Everything is brought to peak 1 first, so g says how loud it is."""
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, max(0, t), g, pan)
V, M, X, B = LongMix(TOT), LongMix(TOT), PeakMix(TOT), PeakMix(TOT)
for w, room in (('guest', (.6, .13, 4600, .09)), ('king', (1.0, .24, 4200, .16)), ('duke', (.6, .12, 4400, .08)), ('keeper', (.8, .18, 4600, .14)), ('miss', (.6, .10, 5200, .08)), ('diarist', (.5, .08, 4600, .06))): GAIN[w] = 1.0; SND.ROOM[w] = room; EFFECT[w] = lambda x: x + .26 * filt(x, 3000, 'high') - .10 * filt(x, 150)
put_voices(E, V); st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; a0 = lambda k: st[k][0]; b1 = lambda k: st[k][1]
Q = .40                                    # one beat of the minuet, three to the bar
@functools.lru_cache(None)
def hp(f, d):
    """A harpsichord: two strings and an octave, and the quill letting go."""
    d = max(.12, round(d, 2)); t = T(d); x = sum(a * np.sin(2 * np.pi * f * k * (1 + .00012 * k * k) * t) * np.exp(-t * (1.6 + .55 * k)) for k, a in enumerate((1, .8, .75, .6, .5, .42, .34, .26, .2, .15, .1), 1)) + .5 * sum(np.sin(2 * np.pi * f * 2.003 * k * t) * np.exp(-t * (2.4 + k)) / k ** .5 for k in range(1, 6)); x[:int(.004 * SR)] *= np.linspace(0, 1, int(.004 * SR)); n = filt(white(.012), 2500, 'high') * .5; x[:len(n)] += n; r = int(.03 * SR); x[-r:] *= np.linspace(1, 0, r); return filt(x, 160, 'high') * .16
def hpv(f, d): return hp(f, min(1.6, d * 1.25)) if not isinstance(f, tuple) else sum(np.pad(hp(q, min(1.6, d * 1.25)), (int(.012 * i * SR), int(.012 * (len(f) - i) * SR))) for i, q in enumerate(f))
def rec(f, d):
    """A small recorder."""
    t = T(d); v = 1 + .004 * np.sin(2 * np.pi * 5.3 * t) * np.clip(t / .25, 0, 1); ph = 2 * np.pi * np.cumsum(f * v) / SR; return (np.sin(ph) + .12 * np.sin(2 * ph) + .06 * np.sin(3 * ph) + filt(white(d), [f, f * 4], 'band', 1) * .05) * adsr(d, .03, min(.08, d * .4)) * .5
TUNE = notes('G4:1 C5:1 D5:1 E5:1.5 F5:.5 G5:1 A5:1 F5:.5 E5:.5 D5:1 G5:2 G4:1 C5:1 E5:.5 D5:.5 C5:1 B4:1 A4:.5 B4:.5 C5:1 D5:1 B4:.5 A4:.5 G4:1 C5:3')
LOW = notes('C3:2 G2:1 C3:1 E3:1 G3:1 F2:2 A2:1 G2:2 B2:1 A2:2 C3:1 G2:1 D3:1 G3:1 G2:2 B2:1 C3:1 G2:1 C2:1')
CHO = notes('-:1 E4+G4:1 E4+G4:1 -:1 E4+G4:1 E4+G4:1 -:1 F4+A4:1 F4+A4:1 -:1 D4+G4:1 D4+G4:1 -:1 E4+A4:1 E4+A4:1 -:1 D4+G4:1 D4+G4:1 -:1 D4+F4:1 D4+F4:1 -:1 E4+G4:1 E4+G4:1')
_mm = {}
for o in range(1, 8): _mm[N[f'E{o}']] = N[f'Ds{o}']; _mm[N[f'A{o}']] = N[f'Gs{o}']
def minor(s): g = lambda f: None if f is None else tuple(_mm.get(q, q) for q in f) if isinstance(f, tuple) else _mm.get(f, f); return [(g(f), b) for f, b in s]
def band(a, b, who='tbc', g=1.0, beat=Q, mi=False, off=0, up=1.0):
    """t tune on the harpsichord, r on the recorder, b bass, c chords, s a finger snap on two."""
    f_ = (lambda s: minor(s)) if mi else (lambda s: s); sh = lambda s: [(None if f is None else tuple(q * up for q in f) if isinstance(f, tuple) else f * up, d) for f, d in f_(s)]
    if 't' in who: seq(M, a, b, sh(TUNE), beat, hpv, .30 * g, -.2, .95, off)
    if 'r' in who: seq(M, a, b, sh(TUNE), beat, rec, .13 * g, .3, .9, off)
    if 'b' in who: seq(M, a, b, sh(LOW), beat, lambda f, d: pluckb(f, min(.7, d)), .36 * g)
    if 'c' in who: seq(M, a, b, sh(CHO), beat, lambda f, d: hpv(f, d * .6), .15 * g, .25)
def curtsey(t, g=1.0, mi=False, last=True):
    """The little bow at the end of every rule."""
    e = 'Ds' if mi else 'E'
    for i, (k, d) in enumerate((('B4', .12), ('D5', .12), ('G4', .24))): M.add(hpv(N[k], .4), t + .13 * i, .26 * g, -.1)
    if last: M.add(hpv((N['C3'], N['G3'], N[e + '4'], N['C5']), 1.6), t + .48, .40 * g); M.add(pluckb(N['C2'], .9), t + .48, .36 * g)
def low(a, b, ks, g=.18, cut=700): M.add(pad(tuple(N[k] for k in ks), b - a, min(.8, (b - a) * .3), min(.8, (b - a) * .3), cut), a, g)
def cl(k, d, t, g=.15): M.add(clar(N[k], d), t, g)
def hit(t, g=.30): X.add(stamp_(), t, g)
def H(key, *ws, g=.24):
    for w in ws: hit(A(key, *(w if isinstance(w, tuple) else (w,))), g)
def paper_(d=.25): return filt(white(d), [1400, 7000], 'band') * adsr(d, .02, d * .7)
def cloth(d=.3): return filt(white(d), [300, 2400], 'band') * np.sin(np.pi * T(d) / d) ** 1.4
def coin_(i=0): return clink(2700 + 320 * (i % 4), i + 1)
def walk(a, n, gap=.42, f=900, g=.12, pan=0): X.add(steps(n, gap, f), a, g, pan)
def pageturn(t): X.add(paper_(.42), t, .26, .2); X.add(cloth(.3), t + .30, .14, -.2)
def shot_(t, g=.6):
    """A flintlock: the bang, the thump behind it and the wall that throws it back."""
    d = 1.4; x = np.tanh(filt(np.random.default_rng(1).normal(0, 1, int(d * SR)), [400, 3100], 'band') * decay(d, .058, .0004) * 9) + .35 * sweep(160, 45, d) * decay(d, .09); X.add(reverb(x, 1.4, .35, 2600, .25), t, g); X.add(boom(.9, 60), t, g * .55)
def wind(a, b, g=.05, seed=3): d = b - a; r = np.random.default_rng(seed); m = int(d * SR); k = max(4, int(d * 1.4)); e = np.interp(np.arange(m), np.linspace(0, m, k), r.uniform(.35, 1, k)); B.add(filt(r.normal(0, 1, m), [180, 800], 'band') * e * adsr(d, min(.5, d * .3), min(.6, d * .3)), a, g, -.1)
def fire(a, b, g=.05): B.add(filt(crackle(b - a, 14), 3200), a, g, .2)
def yap(t, g=.10, pan=.4): X.add(bark(.11, 620.0), t, g, pan); X.add(bark(.10, 660.0), t + .19, g * .8, pan)
for k, w in E.TURNS.items():
    if k in st: X.add(splat() if w == 'ink' else swish(.24), a0(k) + .02, .14 if w == 'ink' else .10)
for k in ('r1', 'r2', 'r3', 'r4', 'r5', 'r6', 'r7', 'r8'): pageturn(a0(k) + .02)
rule = lambda line, shot: curtsey(min(S1(line) + .02, b1(shot) - .30), .9)
# ---- he had been invited ----
a, b = at('a1'); band(.12, A('open1', 'crown') - .1, 'tbc', .85); walk(.5, 11, .29, 1100, .13, .2); X.add(gull(1450, 3), .9, .05, -.5); X.add(bell(N['C4'], 2.6), .05, .07, .5)
a, b = at('a2'); X.add(cloth(.5), A('open1', 'crown') - .4, .18); t = A('open1', 'flat') - .04; X.add(clank(260, .9), t, .55); X.add(clank(410, .7), t + .05, .30); X.add(knock(150, .2), t, .40); M.add(hpv((N['C3'], N['Fs3'], N['B3']), .8), t, .30)
a, b = at('a3'); [(X.add(clank(300 - 30 * i, .5), a + (.55 + i) / 1.6, .32), X.add(knock(170, .2), a + (.55 + i) / 1.6, .40)) for i in range(int((b - a) * 1.6))]
a, b = at('a4'); wind(a, b, .10); X.add(creak(.5, 150, 220), A('open2', 'climbed') - .1, .10, -.4); X.add(chain(.3), A('open2', 'picked') - .05, .16, .4); low(a, b, ('C3', 'G3'), .12, 500)
a, b = at('a5'); X.add(paper_(.3), a + .05, .20); t = A('open2', 'invited'); curtsey(t + .05, 1.0)
a, b = at('a6'); band(a, b + .4, 'tbcr', .9); fire(a, b, .05); [X.add(clink(3100 + 200 * i, i + 1), a + .5 + 1.4 * i, .06, .5 * (-1) ** i) for i in range(4)]
a, b = at('a7b'); [X.add(cloth(.16), a + .72 + .35 * i, .12) for i in range(5)]; band(a + .4, b, 'b', .8)
a, b = at('a7'); X.add(whoosh(.4), A('open4', 'king') - .4, .06, -.4); t = A('open4', 'gave'); X.add(clink(2500, 5), t + .5, .16); [X.add(coin_(i), t + .5 + .06 * i, .14, -.2) for i in range(7)]; M.add(tuba(N['C2'], .5), A('open4', 'king'), .20); M.add(tuba(N['G2'], .5), A('open4', 'king') + .4, .20); yap(a + 1.0, .06); band(t + .2, b - .1, 'tbc', .85)
a, b = at('a8'); [M.add(rec(N[k], .35), a + .15 + .36 * i, .12, .1) for i, k in enumerate(('G5', 'E5', 'C5'))]; X.add(cloth(.5), a + .9, .10); X.add(cloth(.5), a + 1.7, .10); curtsey(S1('open5') - .05, .8)
# ---- 1 the wife ----
a, b = at('r1'); X.add(squeak(.18, 1300), A('wife1', 'yours') - .3, .05); rule('wife1', 'r1')
a, b = at('b2'); band(a, b, 'tbc', .72); B.add(mumble(b - a, 210, 4), a, .06, -.4); B.add(mumble(b - a, 150, 7), a, .06, .4); a, b = at('b3'); band(a, b, 'trb', .72, off=8); X.add(keyring(.6), A('wife2', 'keeper'), .07, -.4); H('wife2', 'talbot', g=.18)
a, b = at('b4'); X.add(creak(.7, 120, 200), A('wife3', 'empty') - .4, .20); X.add(filt(flutter(1.6, 22), 2600), A('wife3', 'empty') + .3, .10, .2); cl('G3', .8, A('wife3', 'empty'), .13); cl('Fs3', 1.2, A('wife3', 'empty') + .7, .13); H('wife3', ('salary', 2), g=.24)
a, b = at('b5'); band(a, b - .3, 'tbc', .72); [X.add(coin_(i), a + .3 + .37 * i, .11, .3 * (-1) ** i) for i in range(int((b - a - 1) / .37))]; H('wife3', 'visitors', 'needed', g=.18)
a, b = at('b6'); walk(a, 4, .24, 900, .14, -.5); walk(a + .1, 5, .2, 1500, .07, -.4); band(a + .5, b, 'tbcr', .70)
a, b = at('b7'); t = A('wife4', 'qualm'); band(a, t - .2, 'tb', .7); X.add(gasp(.42), t - .25, .12); M.add(hpv((N['C4'], N['Ds4'], N['Fs4'], N['A4']), 1.2), t, .36); X.add(tummy(.8), t + .5, .12); [M.add(rec(N[k], .3), A('wife4', 'could') + .28 * i, .09, .3) for i, k in enumerate(('E5', 'D5', 'C5'))]
a, b = at('b8'); X.add(cork(), A('wife5', 'spirits'), .20, -.5); X.add(gulps(3), A('wife5', 'spirits') + .4, .08, -.4); X.add(cloth(.5), A('wife5', 'bed') - .5, .16, .2); X.add(squeak(.3, 500), A('wife5', 'bed') - .1, .07, .2); band(a, b, 'rb', .72); a, b = at('b9'); t = A('wife5', 'guests') - .1; X.add(whoosh(.25), t - .1, .12); X.add(ding(N['E6']), t + .15, .14); band(t + .3, b, 'tbc', .8)
a, b = at('b10'); H('wife6', 'actress', g=.20); X.add(clap(), A('wife6', 'actress') + .2, .06, -.4); X.add(clap(), A('wife6', 'actress') + .38, .05, -.3); X.add(tear(.35), A('wife6', 'beard') - .02, .24, .3); low(A('wife6', 'beard'), b, ('C3', 'G3', 'Ds3'), .15, 700); t = A('wife6', 'thomas'); M.add(cluster(65.4, 1.8), t, .22); X.add(boom(1.0, 55), A('wife6', 'blood'), .26); [M.add(pluckb(N[k], .5), t + .4 + .2 * i, .34) for i, k in enumerate(('C3', 'Ds3', 'Fs3', 'G3'))]
# ---- 2 the gloves ----
rule('gift1', 'r2'); a, b = at('c2'); X.add(knocks(3, .22), a + .05, .26, .3); X.add(creak(.6, 160, 240), a + .5, .12, .3); band(a + 1.0, b - .1, 'tbcr', .72); X.add(paper_(.3), A('gift2', 'gloves') - .2, .14); H('gift2', 'four', g=.20)
a, b = at('c3'); band(a, A('gift3', 'then') - .2, 'b', .8, mi=True); X.add(paper_(.4), A('gift3', 'land') - .3, .18, -.4); t = A('gift3', 'king'); M.add(tuba(N['C2'], .4), t, .20); M.add(tuba(N['G2'], .6), t + .35, .20); X.add(paper_(.5), A('gift3', 'gone') - .2, .24, -.5); X.add(whoosh(.4), A('gift3', 'gone') - .1, .12, -.6); a, b = at('c3b'); X.add(click(2200), A('gift3', 'colonel'), .24); X.add(clink(2300, 3), A('gift3', 'colonel') + .03, .14); band(a, b - .2, 'tb', .75, mi=True); H('gift3', 'nobody', g=.22)
a, b = at('c4'); wind(a, b, .08, 5); X.add(hooves(max(.8, A('gift5', 'pulled') - a), 300), a, .16, -.4); X.add(brakes(.5, 1100), A('gift5', 'pulled') - .4, .07); X.add(doorslam(.6), A('gift5', 'pulled'), .22, -.1); [M.add(pluckb(N[k], .4), a + .2 * i, .34) for i, k in enumerate(['C3', 'C3', 'Ds3', 'C3', 'G2', 'C3', 'Ds3', 'Fs3'] * 3) if a + .2 * i < b]
a, b = at('c5'); X.add(hooves(b - a, 420), a, .20); low(a, b, ('C3', 'G3', 'Cs3'), .18, 600); [M.add(pluckb(N[k], .4), a + .18 * i, .34) for i, k in enumerate(['C3', 'G2', 'Ds3', 'C3', 'Fs3', 'Ds3'] * 5) if a + .18 * i < b]; t = A('gift5', 'fought'); X.add(thump(80), t, .30); X.add(snow_thud(1.0), t + .55, .30, -.4); M.add(bell(N['C3'], 2.4), A('gift5', 'tyburn'), .10)
a, b = at('c6'); X.add(paper_(.3), a, .24); X.add(knock(300, .1), a + .22, .28); X.add(knock(300, .1), a + .42, .24); H('gift5', 'thousand', g=.28); a, b = at('c7'); band(a, b - .5, 'tbr', .72); X.add(knocks(2, .24), a + .1, .14, -.5); [X.add(squeak(.12, 900 + 150 * i), A('gift6', 'gloves') - .3 + .25 * i, .05, .4) for i in range(3)]; cl('Ds3', 1.0, b - 1.1, .12)
# ---- 3 grace ----
rule('grace1', 'r3'); a, b = at('d2'); fire(a, b1('d3'), .06); K_ = [('C3', 'E4', 'G4'), ('F3', 'F4', 'A4'), ('G3', 'D4', 'G4'), ('A3', 'C4', 'E4'), ('F3', 'C4', 'A4'), ('G3', 'D4', 'G4'), ('C3', 'E4', 'G4')]
for i, ch in enumerate(K_): t = a + .1 + 1.16 * i; M.add(pad(tuple(N[k] for k in ch), 1.3, .12, .35, 1500), t, .15) if t < b1('d3') - .8 else None
a, b = at('d3'); [X.add(scribble(.16, i), A('grace2', w), .09, .4) for i, w in enumerate(('king', 'queen', 'whole', 'prays'))]; X.add(tummy(.7, 90), a + 2.2, .06, -.5)
a, b = at('d4'); band(a, A('grace3', 'pistols') - .2, 'tbc', .70); t = A('grace3', 'pistols'); X.add(clink(1900, 7), t, .14); low(t, b, ('C3', 'Fs3', 'A3'), .13, 800); [M.add(pluckb(N[k], .6), t + .3 + .5 * i, .32) for i, k in enumerate(('C3', 'Fs2', 'C3', 'Fs2', 'C3', 'Fs2', 'C3', 'Fs2')) if t + .3 + .5 * i < b - .1]
a, b = at('d5'); X.add(stamp_(), a + .12, .50); [X.add(coin_(i), a + .4 + .09 * i, .14, .2) for i in range(4)]; a, b = at('d6'); wind(a, b, .05, 8); band(a, b, 'b', .8, mi=True); [M.add(rec(N[k], .7), a + .6 + 1.2 * i, .09, .3) for i, k in enumerate(('G4', 'Ds5', 'D5', 'C5', 'B4'))]; H('grace4', 'salary', 'gold', 'pistols', g=.18)
a, b = at('d7'); walk(a, 8, .36, 950, .12, .2); X.add(clink(1900, 8), a + .5, .07); curtsey(S1('grace4') + .02, .9)
# ---- 4 the nephew ----
rule('kids1', 'r4'); a, b = at('e2'); band(a, b, 'tbcr', .74); X.add(gasp(.35, 2), A('kids2', 'nephew') + .1, .08, -.1); X.add(shimmer([N[k] for k in ('C6', 'E6', 'G6')], .06, 1.0), A('kids2', 'nephew') - .1, .09, .3); [X.add(coin_(i), A('kids2', 'two') + .1 * i, .10) for i in range(4)]
a, b = at('e3'); t = A('kids3', 'exist'); band(a, t - .5, 'tb', .8); X.add(poof(.6), t - .02, .34); M.add(hpv((N['C3'], N['Fs3']), .7), t, .26)
a, b = at('e4'); band(a, b, 'tbcr', .76); X.add(scribble(.4), A('kids4', 'ninth') - .1, .10, .4); X.add(ding(N['G6']), A('kids4', 'ninth') + .15, .09, .4); a, b = at('e5'); [M.add(pluckb(N[k], .6), a + .4 * i, .34) for i, k in enumerate(('C3', 'Ds3', 'Fs3', 'G3', 'Fs3', 'Ds3', 'C3', 'B2') * 2) if a + .4 * i < b - .3]; low(a, b, ('C3', 'G3', 'Ds4'), .14, 700); X.add(shimmer([N[k] for k in ('G5', 'C6', 'Ds6')], .07, 1.2), A('kids4', 'crown') - .1, .10)
# ---- 5 too early ----
a, b = at('r5'); [X.add(bell(N['G5'], 1.2), S1('early1') + .06 + .16 * i, .07, .4) for i in range(2)]; rule('early1', 'r5'); a, b = at('f2'); [(X.add(bell(N[k], 1.6), A('early2', w), .16), X.add(tick(1500), A('early2', w) - .1, .08)) for w, k in (('six', 'C4'), ('seven', 'D4'), ('eight', 'Ds4'))]; [X.add(tick(1500 if i % 2 else 1250), a + .1 + .5 * i, .07) for i in range(int((b - a) / .5))]
a, b = at('f3'); band(a, b, 'tr', .72); walk(A('early3', 'see'), 6, .2, 1500, .08, .5); a, b = at('f4'); band(a, b - .2, 'tbcr', .80); X.add(shimmer([N[k] for k in ('C6', 'E6', 'G6', 'C7')], .05, 1.2), A('early3', 'best') - .1, .12, .2)
a, b = at('f5'); t = A('early3', 'lookout'); X.add(tape_stop(hpv((N['C4'], N['E4'], N['G4']), 1.0), .6), a, .10); M.add(cluster(65.4, 1.6), t, .34); X.add(boom(1.0, 52), t, .30)
a, b = at('f6'); low(a, b, ('C2', 'G2', 'Cs3'), .22, 500); t = A('early4', 'cloak'); X.add(whoosh(.45), t - .3, .30); X.add(cloth(.5), t - .05, .34); X.add(thump(70), t + .15, .30)
a, b = at('f7'); low(a, b1('f8'), ('C2', 'G2', 'Ds3'), .20, 500); X.add(cloth(.3), a + .2, .20); [X.add(thump(52), a + .3 + .62 * i, .22) for i in range(int((b1('f8') - a) / .62))]; a, b = at('f8'); t = A('early5', 'fought'); X.add(filt(mumble(1.6, 170, 9), 700), t, .20); [X.add(footfall(np.random.default_rng(i)) if 'footfall' in globals() else thump(90), t + .2 + .17 * i, .14, .3 * (-1) ** i) for i in range(8)]; X.add(knock(200, .2), t + .5, .22, .4)
a, b = at('f9'); X.add(thump(48), A('early6', 'hit') + .05, .26); M.add(bell(N['C3'], 4.2), A('early6', 'left') - .1, .10); wind(a, b1('f10'), .05, 12); a, b = at('f10'); X.add(paper_(.35), a + .05, .12)
# ---- a crown is hard to carry ----
a, b = at('g1'); [M.add(pluckb(N[k], .5), a + .3 + .4 * i, .34) for i, k in enumerate(('C3', 'C3', 'Ds3', 'C3', 'Fs3', 'F3', 'Ds3', 'D3') * 3) if a + .3 + .4 * i < b - .2]; X.add(shimmer([N[k] for k in ('C6', 'Ds6', 'G6')], .06, 1.1), a + .3, .10); X.add(cloth(.4), A('port1', 'cloak') - .2, .18); X.add(cloth(.3), A('port1', 'cloak') + .3, .14)
a, b = at('g2'); d = b - a; [(X.add(clank(330 - 40 * i, .6), a + .15 + (i + .65) * max(.3, d - .5) / 3, .48), X.add(knock(160, .2), a + .15 + (i + .65) * max(.3, d - .5) / 3, .50), X.add(crackle_ice(.3, i), a + .17 + (i + .65) * max(.3, d - .5) / 3, .12)) for i in range(3)]
a, b = at('g3'); M.add(hpv((N['C5'], N['E5'], N['G5']), 1.2), a + .15, .22); X.add(ding(N['C6']), a + .2, .10); t = A('port2', 'breeches'); X.add(slide_whistle(900, 240, .4), t - .1, .10); X.add(boing(150, .5), t + .3, .14); [M.add(tuba(N[k], .3), t + .9 + .45 * i, .18) for i, k in enumerate(('C2', 'G2', 'C2')) if t + .9 + .45 * i < b - .2]
def saw(d=.3, seed=1): r = np.random.default_rng(seed); x = filt(r.normal(0, 1, int(d * SR)), [1500, 6500], 'band'); return x * (.4 + .6 * (np.sin(2 * np.pi * 64 * T(d)[:len(x)]) > 0)) * np.sin(np.pi * np.arange(len(x)) / len(x))
a, b = at('g4'); [X.add(saw(.26, i), a + .02 + .285 * i, .11 if a + .285 * i < S1('port3') else .2, .3) for i in range(int((b - a - .1) / .285))]; [M.add(pluckb(N[k], .4), a + .57 * i, .32) for i, k in enumerate(('C3', 'G2') * 12) if a + .57 * i < b - .2]
a, b = at('g5'); [(X.add(paper_(.12), A('port4', w) - .06, .16), M.add(hpv(N[k], .5), A('port4', w), .26)) for w, k in (('wife', 'C5'), ('gloves', 'E5'), ('pistols', 'G5'), ('file', 'C6'))]
a, b = at('g6'); B.add(lapping(b - a, 4), a, .09); X.add(gull(1450, 3), a + 1.0, .07, .5); walk(a, 14, .4, 950, .11, -.2); t = A('port4', 'home'); [M.add(rec(N[k], .3), t - 2.2 + .33 * i, .10, -.2) for i, k in enumerate(('C5', 'D5', 'E5', 'G5', 'E5', 'G5', 'C6'))]; band(a, t - 2.3, 'b', .7); H('port4', 'home', g=.20)
a, b = at('g7'); walk(a, 11, .33, 950, .14, 0); band(a, b - .3, 'rb', .78); X.add(creak(.5, 160, 230), b - 1.0, .10, .4)
a, b = at('g8'); hit(a + .05, .34); M.add(cluster(65.4, 1.5), a + .05, .34); t = A('port6', 'dropped'); X.add(clink(1500, 4), t, .30, .3); X.add(clank(700, .7), t + .06, .22, .3); X.add(clank(480, .9), A('port6', 'sceptre') - .1, .26, -.3); walk(A('port6', 'ran') - .5, 8, .11, 800, .22, .5); a, b = at('g9'); low(a, b, ('C3', 'Ds3', 'Fs3'), .16, 700); X.add(breath_in(.8), A('port6', 'gag') + .2, .18); X.add(tear(.3), A('port6', 'gag') - .05, .16)
a, b = at('g10'); M.add(orch_hit(N['C3'], .6), A('q1', 'treason') - .10, .11); M.add(orch_hit(N['Ds3'], .6), A('q1', 'murder') - .10, .11); JIG = .152
a, b = at('g11'); band(a + .1, S0('q2') - .15, 'b', .8, JIG * 1.5, True); M.add(orch_hit(N['Fs3'], .6), A('q2', 'treason') - .02, .2); X.add(bell(N['C4'], 2.0), S0('q2') + .1, .14, -.4); X.add(bell(N['C4'], 2.0), S0('q2') + .8, .14, -.4)
# ---- the chase: the minuet in a hurry ----
a, b = at('h1'); t = A('run1', 'fired'); band(a, t - .1, 'tb', .82, JIG * 1.6, True); shot_(t + .02, .62); X.add(tapejump(tone(500, .3), .2), A('run1', 'missed'), .04, .4); X.add(slide_whistle(700, 220, .5), A('run1', 'fell') - .1, .08, .2); X.add(thump(70), A('run1', 'fell') + .35, .34, .2); X.add(knock(180, .2), A('run1', 'fell') + .36, .20, .2); z = A('run1', 'ran'); walk(z - .2, 12, .11, 700, .22, .3); band(t + 1.0, b, 'tbc', .82, JIG * 1.6, True); B.add(lapping(b - a, 6), a, .06)
a, b = at('h2'); band(a, b, 'tbc', .86, JIG * 1.6, True, off=9); X.add(scribble(min(3.0, b - a - .3)), a + .1, .10); a, b = at('h3'); band(a, b, 'tbcr', .86, JIG * 1.5, True); walk(a, 26, .105 * 2, 800, .16); B.add(lapping(b - a, 7), a, .06); H('run3', 'beckman', g=.18)
a, b = at('h4'); X.add(click(1700), a + .5, .30, -.3); t = A('run3', 'ducked'); g_ = A('run3', 'go'); low(a, t, ('C2', 'G2', 'Cs3'), .20, 500); [X.add(tick(1700 if i % 2 else 1400), g_ - .3 + .16 * i, .12, -.2) for i in range(int((t - g_ + .2) / .16))]; X.add(sizzle(max(.4, t - g_)), g_ - .2, .08, -.2); shot_(t + .30, .50); X.add(whoosh(.2), t - .1, .16, .4)
a, b = at('h5'); band(a, b, 'tbc', .80, JIG * 1.6, True); [X.add(cloth(.25), a + .4 + .7 * i, .16, .3 * (-1) ** i) for i in range(int((b - a - .4) / .7))]; [X.add(coin_(i), a + .8 + .33 * i, .13, .4 * (-1) ** i) for i in range(int((b - a - 1) / .33))]; X.add(clank(380, .6), a + 1.2, .18)
a, b = at('h6'); X.add(thump(70), a + .3, .30); low(S0('q3') - .2, b, ('C3', 'G3', 'Ds4'), .14, 900); X.add(clank(300, .6), A('q3', 'crown') + .05, .22); curtsey(S1('q3') + .08, .9, True)
a, b = at('h7'); band(a, b, 'tb', .8); X.add(cork(), a + .45, .28); X.add(ding(N['C6']), a + .8, .12, .3); a, b = at('h8'); t = A('run5', 'knocked'); X.add(hooves(max(.6, t - a), 460), a, .24, -.2); X.add(knock(130, .25), t + .02, .60); X.add(boing(120, .6), t + .05, .18); X.add(snow_thud(1.0), t + .6, .34, -.3); X.add(clink(1500, 9), t + .7, .08)
a, b = at('h9'); [X.add(coin_(i), a + .15 + .2 * i, .13, -.6 + .09 * i) for i in range(int((b - a - .3) / .2))]; band(a, b, 'b', .7); walk(a + .2, 7, .42, 850, .08)
a, b = at('h10'); X.add(wiping(min(1.8, b - a), 0, .55), a, .12, -.2); X.add(shimmer([N[k] for k in ('C6', 'G6')], .1, 1.4), A('run7', 'pearl') + .1, .12, .3); [M.add(rec(N[k], .8), a + .2 + .8 * i, .11) for i, k in enumerate(('E5', 'D5', 'C5', 'G4'))]; low(a, b1('h12'), ('C3', 'G3', 'E4'), .15, 1000); a, b = at('h11'); X.add(shimmer([N[k] for k in ('E6', 'G6', 'C7')], .07, 1.4), A('run7', 'diamond'), .12, .3); [M.add(rec(N[k], .8), a + .1 + .7 * i, .11) for i, k in enumerate(('A4', 'C5', 'E5', 'D5'))]
a, b = at('h12'); X.add(clink(2600, 11), a + .9, .10, -.2); X.add(clink(3000, 12), a + 1.0, .10, .2); [M.add(rec(N[k], d), a + .3 + q, .12) for k, d, q in (('F5', .6, 0), ('E5', .6, .6), ('D5', .6, 1.2), ('G4', .6, 1.8), ('C5', 1.8, 2.4))]
# ---- 6 the host ----
rule('king1', 'r6'); yap(A('king1', 'host') + .15, .07); a, b = at('i1'); X.add(doorslam(1.0), a + .02, .24); X.add(drip(1000), a + 1.1, .08, .5); X.add(mumble(1.2, 130, 5), a + .3, .10, -.5); low(a, b, ('C3', 'G3'), .13, 500); a, b = at('i2'); band(a, S0('q4') - .2, 'tb', .7, mi=True); low(S0('q4') - .2, b, ('C3', 'Ds3', 'G3'), .12, 800); curtsey(S1('q4') + .02, .8, True)
def royal(a, b, g=1.0): seq(M, a, b, LOW, Q * 1.25, lambda f, d: tuba(f if f > 60 else f * 2, min(d, .5)), .17 * g); seq(M, a, b, TUNE, Q * 1.25, hpv, .24 * g, -.2)
a, b = at('i3'); royal(a, b, .85); X.add(cloth(.5), a + .3, .12, -.3); yap(a + 2.2, .06); a, b = at('i4'); B.add(lapping(b - a, 9), a, .13); X.add(splashing(.7, .6), a + .8, .10, .4); X.add(splashing(.7, .6, 4), a + 2.6, .10, .4); [M.add(pluckb(N[k], .5), a + .3 + .5 * i, .32) for i, k in enumerate(('C3', 'Fs2') * 8) if a + .3 + .5 * i < b - .3]; X.add(frogcroak(), a + 1.7, .06, -.5)
a, b = at('i5'); X.add(shimmer([N[k] for k in ('C5', 'E5', 'G5', 'C6', 'E6')], .07, 2.0), a, .16, .2); M.add(pad(tuple(N[k] for k in ('C3', 'G3', 'E4', 'C5')), b - a, .3, .8, 2200), a, .22); B.add(lapping(b - a, 10), a, .08)
a, b = at('i6'); [M.add(pad(tuple(N[k] for k in ch), 1.3, .12, .35, 1500), a + 1.16 * i, .16) for i, ch in enumerate((K_[0], K_[1], K_[2])) if a + 1.16 * i < b - .6]; X.add(ding(N['C6']), A('king5', 'grace'), .07); a, b = at('i7'); low(a, b, ('C2', 'G2', 'Cs3'), .22, 500); [X.add(under(thump(70), 500), a + .3 + .42 * i, .16) for i in range(int((b - a - .3) / .42))]; X.add(mumble(b - a - .3, 95, 8), a + .1, .13)
a, b = at('i8'); X.add(whoosh(.2), a + .1, .10, -.5); M.add(hpv((N['C5'], N['E5'], N['G5']), .8), A('king5', 'compliment'), .26); M.add(cluster(65.4, 1.3), A('king5', 'threat'), .32); X.add(knock(130, .25), A('king5', 'threat') + .1, .34, .5); curtsey(S1('king5') + .02, .8)
a, b = at('i9'); [X.add(tick(1500 if i % 2 else 1250), a + .2 + .5 * i, .09) for i in range(int((S0('q5') - a) / .5))]; low(a, S0('q6') - .1, ('C3', 'G3', 'D4'), .14, 700); M.add(bell(N['C3'], 2.6), S1('q5') + .05, .08); a, b = at('i10'); X.add(cloth(.5), S1('q6') + .05, .14); curtsey(S1('q6') + .15, 1.0)
# ---- 7 the pay ----
rule('pay1', 'r7'); a, b = at('j2'); X.add(paper_(.35), a, .24); band(a + .3, b - .1, 'tbcr', .72); H('pay2', 'treasons', 'murders', 'felonies', g=.20); X.add(stamp_(), A('pay2', 'back') + .1, .30); t = A('pay2', 'five'); [X.add(coin_(i), t + .07 * i, .15, .4) for i in range(10)]
a, b = at('j3'); royal(a, A('pay3', 'theres') - .3, .72); X.add(cloth(.3), A('pay3', 'money') - .1, .14); t = A('pay3', 'evidence'); X.add(stamp_(), t + .06, .55); X.add(boom(.9, 58), t + .06, .20)
a, b = at('j4'); wind(a, b, .07, 14); B.add(lapping(b - a, 12), a, .10); q = 0
while q / 1.1 < b - a - .3: X.add(under(boom(1.2, 46), 700), a + q / 1.1, .34, -.1); q += 1
seq(M, a, b, notes('C3:1 C3:.5 C3:.5 G2:1 C3:1 Ds3:1 D3:1 C3:1 G2:1'), .42, lambda f, d: pluckb(f, .4), .34)
a, b = at('j5'); low(a, b, ('C3', 'Ds3', 'G3'), .16, 600); X.add(mumble(1.8, 120, 3), a + .2, .10, -.4); X.add(mumble(1.8, 140, 6), a + .5, .10, .4); X.add(ding(N['G5']), A('pay4', 'knew'), .10); a, b = at('j6'); wind(a, b, .10, 15); [X.add(scribble(.28, i), a + .1 + .33 * i, .14, .4) for i in range(int((b - a - .2) / .33))]; X.add(mumble(b - a - .2, 160, 9), a + .1, .07, -.4); band(a, b, 'b', .8, mi=True); [X.add(paper_(.1), a + .5 + .6 * i, .12, .3) for i in range(int((b - a - .5) / .6))]
a, b = at('j7'); X.add(doorslam(.9), a + .1, .28, -.5); X.add(chain(.5), a + .7, .18, -.4); X.add(gull(1450, 3), A('pay5', 'others') + .2, .07, .5); band(A('pay5', 'others'), b, 'rb', .75); a, b = at('j8'); t = A('pay5', 'hired'); [X.add(coin_(i), a + .55 + .06 * i, .14) for i in range(6)]; X.add(stamp_(), t + .06, .60); M.add(hpv((N['C3'], N['G3'], N['E4'], N['C5']), 1.4), t + .06, .34)
a, b = at('j9'); fire(a, b, .05); band(a, b, 'tbcr', .72); [X.add(clink(3000 + 150 * i, 20 + i), a + .7 + 1.5 * i, .07, .5 * (-1) ** i) for i in range(4)]; B.add(mumble(b - a, 170, 11), a, .06, .4); a, b = at('j10'); low(a, b, ('C3', 'Ds3', 'Fs3'), .15, 700); M.add(cluster(65.4, 1.4), A('q7', 'villainous'), .22); curtsey(S1('q7') + .05, .85)
# ---- and the host? the tune alone, slowly ----
def alone(a, b, g=1.0, beat=.62, mi=False): seq(M, a, b, minor(TUNE) if mi else TUNE, beat, rec, .15 * g, .1, .95); seq(M, a, b, minor(LOW) if mi else LOW, beat, lambda f, d: pluckb(f, .7), .26 * g)
a, b = at('k1'); alone(a + .4, b, .85); X.add(paper_(.3), A('host1', 'reward') - .1, .18, .4); a, b = at('k2'); [X.add(tick(1300 if i % 2 else 1100), a + .2 + .62 * i, .10, .2) for i in range(int((b - a) / .62))]; wind(a, b, .05, 16); low(a, b, ('C3', 'Ds3', 'G3'), .12, 600); [X.add(paper_(.14), a + .5 + .6 * i, .10, .4) for i in range(int((b - a - .5) / .6))]
a, b = at('k3'); X.add(tear(.6), A('host2', 'half') - .1, .42); X.add(coin_(1), A('host2', 'half') + .6, .14, .5); X.add(coin_(2), A('host2', 'half') + .68, .10, .5); cl('Ds3', .7, A('host2', 'half') + .1, .13)
a, b = at('k4'); M.add(bell(N['C3'], 4.5), a + .3, .13); low(a, b1('k5'), ('C3', 'G3', 'Ds4'), .15, 900); a, b = at('k5'); X.add(rub(.4, 200, 1500), A('host3', 'threw') - .1, .14, -.3); X.add(stone(300, .3, 4), A('host3', 'threw') + .75, .30, .3); [X.add(stone(420 + 60 * i, .12, i), A('host3', 'threw') + .85 + .12 * i, .18, .4) for i in range(5)]; a, b = at('k6'); X.add(rub(.5, 200, 1200), A('host3', 'wall') - .5, .16); X.add(stone(260, .3, 9), A('host3', 'wall') + .05, .30); alone(a, b, .8)
a, b = at('k7'); [(X.add(pop(300 + 60 * i), A('host4', w) - .05, .14, -.4 + .4 * i), M.add(rec(N[k], .9), A('host4', w), .13, -.3 + .3 * i)) for i, (w, k) in enumerate((('woman', 'C5'), ('boy', 'E5'), ('old', 'G5')))]; low(a, b, ('C3', 'G3', 'E4'), .15, 900); a, b = at('k8'); [X.add(coin_(i), A('host4', 'five') + .07 * i, .15, .3) for i in range(10)]; M.add(hpv((N['C3'], N['Fs3'], N['C4']), .9), A('host4', 'parson', 1), .28); cl('Ds3', 1.0, b - 1.0, .13)
a, b = at('k9'); band(a, A('host5', 'but') - .1, 'tb', .75); t = A('host5', 'but'); low(t, b, ('C2', 'G2', 'Ds3'), .20, 500); [M.add(pluckb(N[k], .6), t + .1 + .5 * i, .34) for i, k in enumerate(('C3', 'Fs2', 'C3', 'Fs2', 'C3', 'Fs2', 'C3')) if t + .5 * i < b - .2]; a, b = at('k10'); [X.add(cloth(.18), a + .1 + .15 * i, .13, -.5 + .33 * i) for i in range(4)]; H('host5', 'cost', g=.24); curtsey(S1('host5') + .05, .9, True)
# ---- the last rule ----
rule('last1', 'r8'); a, b = at('l2'); wind(a, b, .06, 18); X.add(blow(.5), A('last2', 'died') + .1, .08); t = A('last2', 'buried'); M.add(bell(N['C3'], 4.0), t - .1, .16); M.add(bell(N['C3'], 4.0), t + 1.1, .12) if t + 1.1 < b else None; low(a, b, ('C3', 'Ds3', 'G3'), .14, 700)
a, b = at('l3'); X.add(under(mumble(1.0, 110, 12), 900), a + .2, .12); band(a, b, 'b', .8); a, b = at('l4'); band(a, b, 'tb', .74, mi=True); [X.add(cloth(.25), A('last3', w) - .1, .18, -.4 + .4 * i) for i, w in enumerate(('parson', 'doctor', 'nephew'))]; a, b = at('l5'); X.add(owl(392), a + .3, .10, .4); [X.add(scrape_snow(.25, i), a + .3 + .6 * i, .14, .2) for i in range(3)]; low(a, b, ('C2', 'G2', 'Cs3'), .18, 500)
a, b = at('l6'); X.add(knock(190, .2), a + .1, .30, .4); X.add(knock(190, .2), a + .35, .24, .4); B.add(mumble(b - a, 130, 14), a, .07, -.3); a, b = at('l7'); band(a, b - .2, 'b', .8, mi=True); [M.add(hpv(N[k], .6), a + .5 + .6 * i, .22) for i, k in enumerate(('C5', 'Ds5', 'Fs5', 'A5')) if a + .5 + .6 * i < b - .3]
a, b = at('l8'); X.add(paper_(.25), a, .16); X.add(squeak(.25, 700), A('last5', 'twice') + .1, .07, .3); M.add(tuba(N['C2'], .5), A('last5', 'twice') + .3, .20); low(a, b1('l9'), ('C3', 'G3', 'D4'), .13, 800); a, b = at('l9'); [X.add(under(thump(60), 600), a + .3 + .8 * i, .12) for i in range(3)]
a, b = at('l10'); alone(a + .1, A('last6', 'he', 2) - .3, .9, .60); t = S1('last6') + .25; curtsey(t, 1.0, last=False); M.add(hpv((N['C3'], N['G3'], N['E4'], N['C5']), 1.8), t + .62, .42); M.add(pluckb(N['C2'], 1.0), t + .62, .40); X.add(squeak(.2, 800), A('last6', 'one') + .05, .06, .6); M.add(tuba(N['C2'], .6), t + 1.35, .30); M.add(pluckb(N['C2'], .9), t + 1.35, .40); X.add(blow(.4), t + 1.95, .07)
if __name__ == '__main__': mixdown_long(E, 'cgl03', V, M, X, B, music=.80, fx=1.30, bed=1.3, want=10.0)
