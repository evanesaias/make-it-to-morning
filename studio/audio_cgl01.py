"""Sound for CL01. G minor. The bass goes to and fro like the arms of a scale (G, D, G, D); each name that lands on it adds a player. In the open country a plucked steel string takes over.
The ant has six short notes of her own, one per leg: G A Bb A G D. They come five times, and the last time they get home."""
from cg_sound import *
import math, sound as SND, cgl01 as E
from cgl01_base import A, S0, S1
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = LongMix(TOT), LongMix(TOT), LongMix(TOT), LongMix(TOT)
for w, room in (('harpending', (.6, .12, 4200, .09)), ('tiffany', (.7, .14, 4400, .10)), ('emmons', (.4, .06, 4600, .05)), ('berry', (.5, .08, 4600, .06)), ('king72', (.7, .14, 4400, .10)), ('arnold', (.6, .12, 4200, .08))): GAIN[w] = 1.0; SND.ROOM[w] = room; EFFECT[w] = lambda x: x + .28 * filt(x, 3000, 'high') - .12 * filt(x, 150)
put_voices(E, V); st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; a0 = lambda k: st[k][0]; b1 = lambda k: st[k][1]
Q = .30
BASS = notes('G2:2 D3:2 G2:2 D3:2 G2:2 D3:2 A2:2 D3:2 Ds2:2 As2:2 C3:2 G2:2 D2:2 A2:2 G2:2 D3:2')
TUNE = notes('D4:1 G4:1 As4:1 G4:1 A4:2 Fs4:2 G4:1 As4:1 D5:1 As4:1 C5:2 A4:2 As4:1 A4:1 G4:1 F4:1 Ds4:2 G4:2 Fs4:1 G4:1 A4:1 Fs4:1 G4:3 -:1')
CH = notes('-:1 G3+As3+D4:1 -:1 G3+As3+D4:1 -:1 A3+C4+D4:1 -:1 A3+C4+Fs4:1 -:1 G3+As3+D4:1 -:1 G3+As3+D4:1 -:1 A3+C4+D4:1 -:1 A3+C4+Fs4:1 -:1 G3+As3+Ds4:1 -:1 G3+As3+Ds4:1 -:1 G3+C4+Ds4:1 -:1 G3+C4+Ds4:1 -:1 Fs3+A3+C4:1 -:1 Fs3+A3+C4:1 -:1 G3+As3+D4:1 -:1 G3+As3+D4:1')
SN = notes('-:1 D2:1'); GAL = notes('G3:1 D4:.5 G4:.5 D4:1 As3:1 G3:1 D4:.5 G4:.5 F4:1 D4:1 Ds3:1 As3:.5 Ds4:.5 As3:1 G3:1 D3:1 A3:.5 D4:.5 C4:1 A3:1'); GBS = notes('G2:2 D2:2 G2:2 F2:2 Ds2:2 As2:2 D2:2 D2:2')
WIDE = notes('G4:3 As4:1 D5:4 C5:3 As4:1 G4:4 F4:3 Ds4:1 D4:4 Fs4:2 A4:2 G4:4')
def band(a, b, who='bcas', g=1.0, beat=Q, off=0):
    if 'b' in who: seq(M, a, b, BASS, beat, lambda f, d: pluckb(f, .6), .36 * g)
    if 'c' in who: seq(M, a, b, TUNE, beat, clar, .15 * g, -.25, .92, off)
    if 'a' in who: seq(M, a, b, CH, beat, lambda f, d: accord(f, d * .7), .16 * g, .3)
    if 's' in who: seq(M, a, b, SN, beat, lambda f, d: fsnap(), .12 * g, .4); seq(M, a, b, SN, beat, lambda f, d: brushk(), .07 * g, -.4)
def west(a, b, g=1.0, beat=.24, tune=GAL, bass=True):
    seq(M, a, b, tune, beat, lambda f, d: string(f, max(.5, d * 1.6), .5, .996, int(f)), .24 * g, .2)
    if bass: seq(M, a, b, GBS, beat, lambda f, d: pluckb(f, .6), .30 * g, -.1)
def wide(a, b, g=1.0): seq(M, a, b, WIDE, .34, lambda f, d: string(f, d + .8, .45, .997, int(f)), .20 * g, .2); M.add(pad((N['G2'], N['D3'], N['As3']), b - a, .8, .8, 700), a, .10 * g)
ANT = ('G5', 'A5', 'As5', 'A5', 'G5', 'D5')
def ants(t, gap=.12, g=.16, home=False):
    for i, k in enumerate(ANT): M.add(pluck(N[k], .22, 3600), t + gap * i, g, .5 - .2 * i); X.add(tick(1900 + 160 * (i % 2)), t + gap * i, .05, .5 - .2 * i)
    if home: M.add(pluck(N['G5'], .5, 3600), t + gap * 6.5, g * 1.2); M.add(pluckb(N['G2'], 1.0), t + gap * 6.5, .34)
def hit(t, g=.40): X.add(stamp_(), t, g)
def thud(t, g=.35, f=150, pan=-.3): X.add(clunk(f, .8), t, g, pan)
def sparkle_(t, g=.06, pan=0): X.add(ding(N['A6'] if int(t * 10) % 2 else N['D6'] * 1.0), t, g, pan)
def paper_(d=.25): return filt(white(d), [1400, 7000], 'band') * adsr(d, .02, d * .7)
def wind(a, b, g=.10, seed=3):
    d = b - a; r = np.random.default_rng(seed); m = int(d * SR); e = np.interp(np.arange(m), np.linspace(0, m, max(4, int(d * 1.4))), r.uniform(.35, 1, max(4, int(d * 1.4)))); x = filt(filt(r.normal(0, 1, m), [180, 900], 'band'), 700) * e * adsr(d, min(.5, d * .3), min(.6, d * .3)); B.add(x, a, g * 2.2, -.2); B.add(np.roll(x, SR // 5), a, g * 1.6, .4)
def chug(a, b, g=.16, r0=5.2):
    t = a
    while t < b - .12: X.add(filt(white(.13), [220, 1900], 'band') * decay(.13, .035, .01), t, g * (1.25 if int((t - a) * r0) % 4 == 0 else .8)); t += 1 / r0
def swishes():
    for k, w in E.TURNS.items():
        if k in st: X.add(splat() if w == 'ink' else swish(.24), a0(k) + .02, .16 if w == 'ink' else .13)
swishes()
# ---- the opening ----
M.add(cluster(49, 1.8), .02, .30); seq(M, .10, a0('x4') - .05, BASS, Q, lambda f, d: pluckb(f, .6), .34); sparkle_(.6, .08, .4); sparkle_(a0('x2') + .3, .07); sparkle_(a0('x3') + .4, .07, .3); X.add(stamp_(), A('open1', 'two', 2) - .04, .30)
a = a0('x4'); M.add(sum(clar(N[k], 2.4) for k in ('G3', 'D4', 'As4')) * .5, a + .05, .18); hit(A('open2', 'real'), .42); sparkle_(a + .5, .08)
hit(A('open3', 'real') - .02, .30); hit(A('open3', 'real', 2) - .02, .30); t = A('open3', 'fake'); X.add(whoosh(.5, False), t - .38, .28); X.add(boom(1.4, 46), t - .02, .42); M.add(cluster(46, 1.8), t, .40)
band(a0('x6'), a0('x7') - .1, 'bcas', .95); [X.add(clank(1500 + 130 * (i % 4), .3), a0('x6') + .4 + .31 * i, .035, .5 * (-1) ** i) for i in range(14)]
a = a0('x7'); X.add(clunk(110, .8), a + .03, .25); M.add(pad((N['G2'], N['D3']), b1('x7') - a + .3, .4, .6, 600), a, .16); X.add(woodcreak(.5, seed=31), a + 1.0, .10)
a = a0('x8'); ants(a + .15, .17, .20); t = a + 1.95; hit(t + .15, .45); M.add(cluster(55, 1.4), t, .22); band(t + .28, b1('x8') + .05, 'bcas', 1.05, .24)
# ---- 1 the bag ----
a, b = at('x9'); wind(a, b1('x9'), .05); X.add(foghorn(1.4, 82), a + .6, .10, .6); seq(M, a + .3, a0('x12'), BASS, Q, lambda f, d: pluckb(f, .6), .32)
a = a0('x10'); X.add(steps(6, .30, 900), a + .1, .16, -.4); X.add(doorslam(.5), a + .02, .10, -.7); a = a0('x11'); X.add(rub(.4, 200, 1400), a + .5, .18); sparkle_(a + .95, .05)
a, b = at('x12'); hit(a + .02, .25); band(a, b - .1, 'bc', .85); [X.add(pop(300 + 40 * i), A('bag2', 'talking') - .8 + .16 * i, .10, -.4) for i in range(4)]
t = A('bag3', 'rough'); X.add(cork(), t - .06, .30); M.add(cluster(55, 1.6), t, .24); [sparkle_(t + .12 * i, .06, .5 * (-1) ** i) for i in range(4)]
a, b = at('x14'); seq(M, a, A('bag4', 'until') - .3, BASS, Q, lambda f, d: pluckb(f, .5), .30); X.add(steps(3, .24, 900), A('bag4', 'until'), .16, -.5); X.add(doorslam(.6), A('bag4', 'left') + .24, .30, -.7); X.add(steps(9, .105, 1300), A('bag4', 'room') + .02, .26, .4); M.add(clar(N['As4'], .2), A('bag4', 'room') + .1, .14); M.add(clar(N['D5'], .4), A('bag4', 'room') + .3, .14)
band(a0('x15'), a0('x17') - .1, 'bcs', .9); a = a0('x16'); [X.add(tick(2300), a + .1 + q, .07, -.6 + 1.0 * q) for q in np.cumsum([0, .07, .14, .07, .07, .14, .07, .14, .07, .07, .14])]; X.add(foghorn(1.1, 98), A('bag5', 'comes') + .1, .09, .4)
a, b = at('x17'); X.add(woodcreak(.7, seed=5), a + .4, .14); t = A('bag6', 'everybody'); [thud(t + .25 + .54 * i, .30, 190 - 20 * i) for i in range(3)]; seq(M, a + .2, t + .2, notes('G2:2 D3:2'), Q, lambda f, d: pluckb(f, .6), .30); band(t + .30, b - .15, 'bca', .75)
a, b = at('x18'); X.add(clank(760, 1.6), a + .08, .10, .4); M.add(clar(N['D3'], 1.6), A('bag7', 'empty'), .18); X.add(ding(N['G6']), A('bag7', 'empty') + .7, .03, .5)
a, b = at('x19'); band(a, A('bag8', 'at') - .1, 'bc', .8); [X.add(scribble(.24, i), a + .5 + .7 * i, .08, -.3) for i in range(5)]; t = A('bag8', 'at'); X.add(chain(.5), t + .02, .16, .5); hit(t + .22, .26); M.add(cluster(49, 1.6), t + .1, .28); a, b = at('x19b'); seq(M, a, b - .4, notes('G2:2 D3:2 As2:2 D3:2'), Q, lambda f, d: pluckb(f, .5), .30); [X.add(pop(330 - 40 * i), a + .45 + .22 * i, .13, -.4 + .4 * i) for i in range(3)]
# ---- 2 the billiard table ----
band(a0('x20') + .1, a0('x21') - .05, 'bcas', .85); X.add(flutter(.5), A('tab1', 'half') - .1, .22); X.add(flutter(.5), A('tab1', 'half', 2) - .1, .16, .4); hit(A('tab1', 'hundred'), .22)
a, b = at('x21'); X.add(scribble(1.4), A('tab2', 'trip') - .5, .10); t = A('tab2', 'london'); hit(t, .36); M.add(bell(N['G3'], 2.6), t + .15, .16)
a, b = at('x22'); X.add(ding(N['D6']), a + .1, .07, .5); X.add(steps(4, .28, 1000), a + .15, .14, -.5); band(a + .4, a0('x23') - .1, 'ba', .85); [X.add(stone(700 + 90 * (i % 3), .1, i), a + 2.6 + .23 * i, .08, .1) for i in range(9)]; hit(A('tab3', 'twenty'), .24)
a, b = at('x23'); X.add(paper_(), A('tab3', 'aundel') - .06, .25, -.4); X.add(paper_(), A('tab3', 'burcham') - .06, .25, .4); t = A('tab3', 'burcham') + .75; X.add(scribble(.25), t, .26); M.add(clar(N['Fs3'], .3), t + .02, .16); M.add(clar(N['G3'], .9), t + .34, .18)
a, b = at('x25'); X.add(trainhorn(.8), a + .1, .05, .5); chug(a + .5, b, .06, 3.0); X.add(steps(4, .3, 1000), a + .4, .10); band(a + .6, b - .05, 'bc', .75)
a, b = at('x26'); X.add(splashing(1.2, 1.2), A('tab5', 'lost') + .85, .30, .4); B.add(lapping(b - a, 4), a, .24); X.add(woodcreak(.6, seed=9), a + .2, .14); X.add(slide_whistle(900, 260, .7), A('tab5', 'lost'), .035, .3)
a, b = at('x27'); seq(M, a, b - .1, notes('G2:2 D3:2 Ds2:2 D3:2'), Q, lambda f, d: pluckb(f, .6), .32); X.add(pop(420), A('tab6', 'story'), .16, -.4); X.add(pop(260), A('tab6', 'lose'), .18, .4); hit(A('tab6', 'truth'), .30)
a, b = at('x28'); X.add(flutter(.6), A('tab7', 'sheet') - .2, .24); t = A('tab7', 'tip'); [X.add(stone(560 + 120 * (i % 5), .11, i), t + .06 + .7 * (i / 46) ** .8 * 1.9, .13 * (.6 + .4 * (i % 3) / 2), .6 * math.sin(i * 2.4)) for i in range(46)]
a, b = at('x29'); M.add(shimmer([N[k] for k in ('G4', 'As4', 'D5', 'G5', 'As5', 'D6', 'G6')], .09, 1.6), a + .02, .16); M.add(pad((N['G3'], N['D4'], N['As4']), b - a + .2, .3, .8, 1600), a, .20); [X.add(glass(1500 + 260 * (i % 6), .7), a + .2 + .27 * i, .025, .6 * (-1) ** i) for i in range(13)]
a, b = at('x30'); t = A('tab8', 'price'); X.add(paper_(), t - .05, .22, .4); hit(A('tab8', 'twenty'), .36); M.add(clar(N['G2'], 1.2), A('tab8', 'twenty') + .05, .18)
# ---- 3 the jeweler ----
band(a0('y1') + .1, a0('y2') - .05, 'bcs', .8); [X.add(knock(230 + 12 * i, .1), a0('y1') + .1 + .07 * i, .10, -.5 + .1 * i) for i in range(10)]; X.add(rub(.7, 200, 1500), A('jew1', 'so'), .16, .4)
a, b = at('y2'); M.add(shimmer([N[k] for k in ('D5', 'G5', 'As5', 'D6')], .10, 1.4), A('jew1', 'best') + .05, .12); band(a, a0('y3a') - .05, 'ba', .8); band(a0('y3a'), a0('y4') - .1, 'bcas', .72)
X.add(under(hooves(1.6, 260), 1600), a0('y3a') + .1, .16, -.3); [X.add(steps(2, .2, 900), A('jew2', w) - .3, .13, p) for w, p in (('mcclellan', -.6), ('butler', -.2), ('greeley', .6), ('and', .2))]; r = crowd(b1('y3') - a0('y3'), 5); B.add(filt(r, 1300), a0('y3'), .06)
a, b = at('y4'); M.add(sum(clar(N[k], 1.6) for k in ('G3', 'As3', 'D4')) * .5, a + .02, .16); sparkle_(a + .3, .06)
a, b = at('y5'); X.add(tick(1500), a + .2, .10); X.add(tick(1250), a + .6, .10); X.add(tick(1500), a + 1.0, .10); t = A('jew3', 'hundred'); [X.add(tick(1700 + 20 * i), t - .2 + .055 * i, .06) for i in range(14)]; hit(t + .6, .28); t = A('jew3', 'so'); band(t - .05, b - .1, 'bca', .75, .26); [X.add(knock(240 + 20 * i, .1), t - .05 + .06 * i, .13, -.5 + .1 * i) for i in range(10)]; [X.add(tick(1700 + 20 * i), A('jew3', 'one') - .1 + .055 * i, .06) for i in range(16)]
a, b = at('y6'); sparkle_(a + .2, .07, -.5); X.add(stone(420, .2, 3), A('jew4', 'hardly'), .26, .4); seq(M, a, b, notes('G2:2 D3:2 Ds2:2 D3:2'), Q, lambda f, d: pluckb(f, .6), .28)
a, b = at('y7'); t = A('jew4', 'mainly')
def cluck(f=520, seed=1): r = np.random.default_rng(seed); d = .10; y = sweep(f, f * 1.5, d, .6) + .5 * sweep(2 * f, 3 * f, d, .6); return (y + .25 * filt(r.normal(0, 1, len(y)), [900, 3000], 'band')) * decay(d, .028, .006)
[X.add(cluck(470 + 50 * (i % 3), i), a + .15 + q, .13, .2) for i, q in enumerate((0, .17, .34, .95, 1.12, 1.6))]; X.add(cluck(620, 9), t - .42, .15, .2); X.add(clank(1900, .5), t + .10, .12, -.5); X.add(clank(2100, .5), t + .32, .10, .5); M.add(clar(N['Ds3'], .25), t + .5, .16); M.add(clar(N['D3'], .7), t + .8, .18)
a, b = at('y8'); thud(a + .42, .28, 190, -.5); thud(a + .52, .24, 170, -.2); thud(a + .86, .55, 105); X.add(creak(.9, 92, 66), a + .95, .16); band(a + 1.1, b - .7, 'bca', .75); M.add(clar(N['D3'], 1.0), A('jew5', 'ground') + .05, .20)
# ---- 4 the engineer ----
band(a0('y9') + .1, a0('y10'), 'bcs', .8); [X.add(clank(900, .4), a0('y9') + .8 + .62 * i, .05, .6) for i in range(7)]; [X.add(tick(1500 + 10 * i), A('eng1', 'six') + .06 * i, .05, .4) for i in range(15)]; a = a0('y10'); [X.add(paper_(.10), a + .1 + .12 * i, .14, .2 * (-1) ** i) for i in range(9)]; band(a, b1('y10') - .1, 'ba', .8)
a, b = at('y11'); t = A('eng2', 'and') - .05; X.add(trainhorn(.7), a + .05, .06); chug(a, t, .12, 5.6); X.add(under(hooves(b - t, 330), 1500), t, .20); west(t, a0('y13') - .1, .85); a, b = at('y12'); X.add(scribble(2.6), A('eng2', 'arnold') - .2, .07)
a, b = at('y13'); t = A('eng3', 'rode'); X.add(under(hooves(1.5, 420), 1700), t - .1, .20); hit(A('eng3', 'fortyfive'), .42); M.add(cluster(49, 1.3), A('eng3', 'fortyfive'), .20)
a, b = at('y14'); wind(a, b1('y17'), .07); wide(a, b, .8); [X.add(filt(crunch(.16), 1900), A('eng4', 'everybody') + .1 + .24 * i, .30, .6 * (-1) ** i) for i in range(6)]; a = a0('y15'); t = A('eng4', 'yell'); hit(t + .06, .34); M.add(shimmer([N[k] for k in ('G4', 'B4', 'D5', 'G5')], .06, 1.4), t + .1, .16); X.add(spoken('cgl01', 'yell', 'Yeah!', 'am_echo', 1.1) if False else pop(500), t, .10)
a, b = at('y16'); west(a, a0('y18') - .1, 1.0, .19); [X.add(glass(1300 + 210 * (i % 7), .5), a + .12 + .085 * i, .030, .7 * math.sin(i * 1.7)) for i in range(34)]; ants(a0('y17') + .15, .10, .12)
a, b = at('y18'); X.add(steps(6, .22, 700), a + .2, .10); t = A('eng6', 'stakes'); [X.add(knock(200 + 14 * i, .14), t + .02 + .30 * i, .34, (-.5, .5, .5, -.5)[i]) for i in range(4)]; band(a, b1('y19') - .1, 'bca', .75); t = A('eng6', 'million'); [X.add(clank(1500 + 120 * (i % 4), .3), t + .13 * i, .05, -.2 + .06 * i) for i in range(12)]; hit(t, .25)
a, b = at('y20'); X.add(paper_(), a + .05, .2); X.add(pop(330), A('eng7', 'bought'), .14); t = A('eng7', 'sold'); X.add(flutter(.4), t - .06, .22); X.add(kaching(), t + .2, .16) if 'kaching' in globals() else X.add(ding(N['G6']), t + .2, .12); band(a, a0('y21') - .1, 'bc', .75); a, b = at('y21'); seq(M, a, b - .5, notes('G2:2 D3:2 Ds2:2 D3:2'), Q, lambda f, d: pluckb(f, .6), .30); t = A('eng7', 'profit'); [X.add(clank(1500 + 110 * i, .35), t - .1 + .08 * i, .07, .4) for i in range(6)]
a, b = at('y22'); M.add(pad((N['G2'], N['D3']), b - a, .5, .8, 600), a, .16); X.add(pop(300), A('eng8', 'three') - .05, .12); t = A('eng8', 'about'); X.add(ding(N['D6']), t - .05, .12, .2); M.add(clar(N['G2'], 1.4), t + .4, .20)
# ---- 5 the man on the train ----
band(a0('y23') + .1, a0('y24') - .1, 'bcas', .85, .27); [X.add(paper_(.12), a0('y23') + .2 + .36 * i, .10, .6 * (-1) ** i) for i in range(20)]; hit(A('trn1', 'hundred'), .24)
a, b = at('y24'); band(a, b - .5, 'bca', .72); t = A('trn2', 'five'); hit(t, .28); X.add(steps(4, .3, 800), A('trn2', 'gone'), .13, -.4); X.add(paper_(), A('trn2', 'wifes') - .3, .2, .5); M.add(clar(N['Fs3'], .3), A('trn2', 'wifes') + .35, .12); M.add(clar(N['G3'], .8), A('trn2', 'wifes') + .65, .16)
a, b = at('y25'); X.add(trainhorn(1.0), a + .05, .09, .3); chug(a, b, .13, 6.4); seq(M, a, b1('y26'), notes('G2:1 -:1 G2:1 As2:1 C3:1 -:1 D3:1 Cs3:1'), .235, lambda f, d: pluckb(f, .4), .30); a, b = at('y26'); X.add(under(clack(b - a, gap=.42), 1800), a, .26); chug(a, b, .035, 6.4); M.add(clar(N['Cs3'], 1.2), a + .1, .14)
a, b = at('y27'); X.add(under(clack(b - a, gap=.42), 1300), a, .18); [X.add(scribble(.22, i), a + .1 + .36 * i, .07, -.4) for i in range(10)]; M.add(cluster(52, 1.6), S1('s1') + .02, .22)
a, b = at('y28'); wide(a, b1('y29'), .85); wind(a, b, .05); t = A('trn4', 'strip'); X.add(rub(1.2, 200, 1300), t - .3, .12); a, b = at('y30'); sparkle_(A('trn5', 'in') - .2, .10); M.add(clar(N['Fs3'], 1.0), A('trn5', 'in') + .1, .16); a, b = at('y31'); [X.add(tick(1400), a + .2 + .22 * i, .07, .5) for i in range(5)]; X.add(ding(N['Gs5']), A('trn5', 'any'), .07, .5)
a, b = at('y32'); band(a, A('trn6', 'king') - .1, 'bca', .75); B.add(filt(crowd(A('trn6', 'king') - a, 8), 1500), a, .09); t = A('trn6', 'king'); X.add(swish(.3), t - .1, .35, .5); hit(A('trn6', 'how', 2), .34); M.add(pad((N['G2'], N['D3'], N['A3']), b - t, .3, .8, 800), t, .18)
a, b = at('y33'); t = A('trn7', 'king') - .2; [(X.add(scribble(.14, i), t + 2.0 * i / 7, .16, .5 * (-1) ** i), M.add(pluckb(N[k], .5), t + 2.0 * i / 7, .30)) for i, k in enumerate(('G3', 'Fs3', 'F3', 'E3', 'Ds3', 'D3', 'Cs3'))]; X.add(scribble(.6), A('trn7', 'only') - .05, .16); M.add(sum(clar(N[k], 1.6) for k in ('G3', 'As3', 'D4')) * .5, A('trn7', 'only'), .18)
a, b = at('y34'); wind(a, b1('y35'), .26, 9); X.add(under(hooves(b - a, 300), 1300), a, .20); west(a, b1('y35') - .3, .75, .26); a, b = at('y35'); X.add(splashing(1.2, .8), a + .05, .16); X.add(splashing(1.0, .7, 5), a + 1.1, .12); X.add(crackle_ice(.6), a + 1.3, .20); X.add(crackle_ice(.6, 4), a + 2.0, .18)
# ---- 6 the anthill ----
a, b = at('z1'); wind(a, a0('z3'), .13, 4); X.add(knock(180, .2), a + .1, .22); M.add(pad((N['G2'], N['D3'], N['As3']), b - a, .6, .8, 700), a, .16); X.add(scribble(.7), A('ant1', 'henry') - .05, .14); hit(S1('ant1') - .35, .22)
a, b = at('z2'); X.add(stone(700, .1, 2), a + .9, .2); sparkle_(a + 1.0, .09); sparkle_(A('ant2', 'then') + .3, .10, .3); M.add(clar(N['D4'], .5), a + 1.0, .12); M.add(clar(N['G4'], .9), A('ant2', 'then') + .3, .13); seq(M, a, b, notes('G2:2 D3:2'), .42, lambda f, d: pluckb(f, .7), .28)
a, b = at('z3'); X.add(crackle(b - a, 26), a, .10); M.add(shimmer([N[k] for k in ('G4', 'As4', 'D5', 'G5', 'As5')], .14, 1.6), A('ant2', 'dreamed') - .2, .14); M.add(pad((N['Ds3'], N['G3'], N['As3'], N['D4']), b - a, .8, .8, 1300), a, .20)
a, b = at('z4'); t = A('ant3', 'morning'); M.add(pad((N['Ds3'], N['G3'], N['As3']), t - a - .3, .3, .5, 1300), a, .18); X.add(stamp_(), t - .36, .20); [X.add(chirps(3 + i), t - .1 + .7 * i, .035, .5 * (-1) ** i) for i in range(3)]; west(t + .1, b - .1, .7)
a, b = at('z5'); K12 = ('G4', 'A4', 'As4', 'C5', 'D5', 'Ds5', 'F5', 'Fs5', 'G5', 'A5', 'As5', 'D6')
for w, g in (('every', .12), ('here', .10), ('over', .10)): t = A('ant4', w); X.add(ding(N['G5']), t, .07); [M.add(pluck(N[k], .22, 3000), t + .25 + .06 * i, g, -.4 + .07 * i) for i, k in enumerate(K12)]
hit(A('ant4', 'nature'), .42); M.add(cluster(49, 1.5), A('ant4', 'nature'), .24)
a, b = at('z6'); [X.add(filt(crunch(.18), 1800), a + .3 + .3 * i, .24, -.5) for i in range(6)]; seq(M, a, A('ant5', 'none') - .1, notes('G2:2 D3:2 Ds2:2 D3:2'), Q, lambda f, d: pluckb(f, .6), .30); hit(A('ant5', 'none'), .36)
a, b = at('z7'); [(X.add(glass(1100 + 190 * i, .7), A('ant6', w) - .02, .05, -.6 + .2 * i), M.add(pluck(N[k], .5), A('ant6', w), .20, -.6 + .2 * i)) for i, (w, k) in enumerate(zip(('diamonds', 'rubies', 'garnets', 'sapphires', 'spinels', 'emeralds', 'amethysts'), ('G3', 'As3', 'D4', 'Fs4', 'Gs4', 'B4', 'Ds5')))]; t = A('ant6', 'impossible'); X.add(boom(1.2, 52), t, .34); hit(t, .50); M.add(cluster(46, 1.8), t, .34); seq(M, a, A('ant6', 'diamonds') - .1, notes('G2:2 D3:2'), Q, lambda f, d: pluckb(f, .6), .3)
a, b = at('z8'); ants(a + .15, .11, .18); ants(a + .95, .11, .18); ants(a + 1.72, .11, .14); seq(M, a + .1, b, notes('G2:1 D3:1'), .22, lambda f, d: pluckb(f, .4), .30)
a, b = at('z9'); [X.add(tick(1900 + 150 * (i % 3)), a + .3 + .115 * i, .035, .6 * math.sin(i / 5)) for i in range(int((A('ant8', 'and') - a - .4) / .115))]; seq(M, a, b - .2, notes('G2:2 D3:2 As2:2 D3:2 C3:2 G2:2 A2:2 D3:2'), .32, lambda f, d: pluckb(f, .6), .30); seq(M, a + .32, A('ant8', 'and'), notes('-:2 G4:1 A4:.5 As4:.5 -:2 A4:1 G4:1'), .32, clar, .11, -.25); X.add(ding(N['D6']), A('ant8', 'front'), .05); X.add(steps(3, .4, 800), A('ant8', 'so'), .14)
a, b = at('z10'); M.add(pad((N['G2'], N['D3'], N['Fs3']), b - a, .8, .6, 800), a, .20); X.add(glass(1700, .9), a + .1, .04); X.add(swish(.4), A('s2', 'there') - .1, .14); M.add(clar(N['Fs3'], 1.0), A('s2', 'break') - .1, .14)
a, b = at('z11'); t = A('ant9', 'pushed'); [M.add(pluckb(N[k], .5), a + .1 + .42 * i, .32) for i, k in enumerate(('G2', 'Gs2', 'A2', 'As2', 'B2', 'C3', 'Cs3', 'D3', 'Ds3')) if a + .1 + .42 * i < b - .1]; X.add(rub(.8, 250, 1600), t - .3, .18, .3); X.add(filt(crunch(.2), 1700), t + .45, .30, .2)
a, b = at('z12'); [X.add(filt(crunch(.15), 1500), A('ant9', 'footprints') - .5 + .2 * i, .30, -.6 + .15 * i) for i in range(9)]; M.add(cluster(49, 1.6), A('ant9', 'footprints') + .1, .30)
a, b = at('z13'); seq(M, a, A('ant10', 'footprints') - .2, notes('G2:2 D3:2'), .34, lambda f, d: pluckb(f, .6), .30); [(X.add(pop(330 - 40 * i), A('ant10', w) - .04, .16, -.5 + .5 * i), M.add(pluckb(N[k], .8), A('ant10', w), .34)) for i, (w, k) in enumerate((('footprints', 'G2'), ('stick', 'Fs2')))]; t = A('ant10', 'rubies'); hit(t + .02, .50); M.add(sum(clar(N[k], 1.8) for k in ('G2', 'D3', 'G3')) * .5, t + .05, .26)
a, b = at('z14'); ants(a + .1, .13, .13); seq(M, a, b - .3, notes('G2:1 D3:1 As2:1 D3:1'), .24, lambda f, d: pluckb(f, .45), .28); t = A('ant11', 'it'); [X.add(tick(1900 + 130 * (i % 3)), t + .10 * i, .04, .6 - .03 * i) for i in range(34)]; [X.add(filt(white(.10), [2200, 7000], 'band') * decay(.10, .03), t + .6 + .5 * i, .10, -.5) for i in range(6)]; hit(A('ant11', 'sand'), .26)
a, b = at('z15'); t = A('ant12', 'dig'); [X.add(filt(crunch(.2), 1500), t + .27 * i, .36, .2 * (-1) ** i) for i in range(11)]; [M.add(pluckb(N[k], .6), t + .40 * i, .32) for i, k in enumerate(('G3', 'F3', 'Ds3', 'D3', 'C3', 'As2', 'A2', 'G2'))]; t = A('ant12', 'nothing'); X.add(clunk(80, 1.4), t - .02, .40); M.add(pad((N['G2'],), 1.4, .1, 1.0, 300), t, .24)
a, b = at('z16'); t = A('ant13', 'something'); M.add(pad((N['G2'], N['D3'], N['Fs3']), A('ant13', 'enough') - a - .5, .8, .3, 700), a, .18); [X.add(tick(1900 + 150 * (i % 2)), t + .1 + .13 * i, .06, .7 - .03 * i) for i in range(12)]; h = A('ant13', 'enough') - .55; X.add(creak(.8, 70, 120), h - .1, .26); X.add(boom(1.6, 44), h + .22, .52); X.add(clunk(95, 1.4), h + .24, .55); [X.add(clank(300 + 70 * i, .7), h + .30 + .07 * i, .10, -.5) for i in range(5)]; ants(h + 1.3, .11, .20, True)
# ---- 7 a single hour ----
a, b = at('z17'); t = A('hr1', 'and') - .1; X.add(under(hooves(2.2, 280), 1500), a + .1, .24, -.3); wind(a, a0('z19'), .10, 6); west(a + .3, t, .75, .26); M.add(clar(N['Cs3'], 1.6), t, .18); X.add(rub(.4, 900, 3000), t, .10)
a, b = at('z18'); seq(M, a, b - .1, notes('G2:2 D3:2 Ds2:2 D3:2'), Q, lambda f, d: pluckb(f, .6), .30); [X.add(pop(330 + 30 * (i % 3)), a + .5 + .17 * i, .05, -.4) for i in range(10)]; a, b = at('z19'); M.add(cluster(52, 1.4), a + .02, .24); X.add(ding(N['G6']), a + .2, .10); X.add(ding(N['D6']), a + .34, .08)
a, b = at('z20'); t = A('hr2', 'against') - .8; M.add(slide_whistle(300, 900, 1.35), t, .035); M.add(slide_whistle(900, 150, .6), t + 1.6, .045); seq(M, a, b, notes('G2:1 D3:1'), Q, lambda f, d: pluckb(f, .5), .28)
a, b = at('z21'); X.add(under(hooves(b - a, 520), 1700), a, .32); west(a, b, 1.0, .165); X.add(trainhorn(.9), b - .5, .06, .6)
a, b = at('z22'); [X.add(tick(1500 if i % 2 else 1250), a + .1 + .5 * i, .08, -.3) for i in range(int((b - a) / .5))]; M.add(pad((N['G2'], N['D3'], N['As3']), b - a, .8, .8, 700), a, .18); X.add(bell(N['G3'], 2.0), a + 1.5, .07, .4); M.add(clar(N['Ds3'], .7), A('hr3', 'until'), .14); M.add(clar(N['D3'], 1.0), A('hr3', 'until') + .7, .14)
a, b = at('z23'); X.add(paper_(), a + .1, .25); t = A('hr4', 'utterly'); hit(t, .50); X.add(boom(1.3, 50), t, .30); M.add(cluster(49, 1.8), t, .32); a, b = at('z24'); seq(M, a, b - .2, notes('G2:2 -:2 Fs2:2 -:2'), .28, lambda f, d: pluckb(f, .6), .30); B.add(filt(crowd(b - a, 11), 1200), a, .07)
a, b = at('z25'); M.add(pad((N['G2'], N['D3'], N['G3']), b - a, .3, .5, 900), a, .20); t = A('k1', 'single'); hit(t, .42); M.add(sum(clar(N[k], 1.6) for k in ('G2', 'D3', 'G3', 'B3')) * .5, S1('k1') + .02, .24)
a, b = at('z26'); wind(a, b, .24, 12); X.add(steps(5, .4, 600), a + .2, .12); [X.add(glass(1300 + 200 * i, .6), a + 2.4 + .2 * i, .03) for i in range(5)]; west(a, b, .65, .30, bass=False); a, b = at('z27'); t = A('hr5', 'throw'); X.add(slide_whistle(320, 1100, 2.2), t - .05, .030, -.5); X.add(slide_whistle(1100, 330, 2.2), t + 2.2, .030, .5); X.add(stone(900, .12, 2), t + 4.55, .22, .7); seq(M, a, b - .5, notes('G2:2 D3:2 As2:2 D3:2'), Q, lambda f, d: pluckb(f, .6), .28)
a, b = at('z28'); X.add(whoosh(.5), a, .28); hit(a + .52, .34); [X.add(filt(knock(150, .1), 900), a + .8 + .22 * i, .14) for i in range(int((b - a - .8) / .22))]; band(a + .5, a0('z30') - .1, 'bcas', .9, .25); a, b = at('z29'); t = A('hr6', 'never'); X.add(rub(.25, 400, 2600), t - .08, .32, -.3); X.add(rub(.25, 400, 2600), t + .26, .32, .3)
a, b = at('z30'); t = A('hr6', 'one'); [(X.add(clank(260 + 40 * i, .7), t + .32 * i + .75, .20, -.6), X.add(whoosh(.25, False), t + .32 * i, .12, -.5), M.add(pluck(N[k], .5), t + .32 * i, .20, -.3)) for i, k in enumerate(('G4', 'F4', 'Ds4', 'D4', 'C4', 'As3', 'G3'))]
# ---- 8 who did it ----
a, b = at('z31'); seq(M, a + .3, A('who1', 'but') - .1, notes('G2:2 -:1 G2:1 Fs2:2 -:2 F2:2 -:1 F2:1 E2:2 -:2'), .27, lambda f, d: pluckb(f, .6), .32); hit(A('who1', 'indicted'), .32); hit(A('who1', 'indicted') + .24, .26); t = A('who1', 'but'); M.add(pad((N['G2'], N['D3']), b - t, .4, .6, 600), t, .18); X.add(knock(200, .3), A('who1', 'trial') + .35, .30); X.add(reverb(knock(180, .2), 1.4, .4, 2500, .5), A('who1', 'convicted') + .4, .22)
a, b = at('z32'); M.add(clar(N['Fs3'], .4), a + .1, .14); M.add(clar(N['G3'], .4), a + .55, .14); M.add(clar(N['Gs3'], .8), a + 1.0, .14); a, b = at('z33'); X.add(knock(210, .2), a + .3, .20); X.add(knock(210, .2), a + .55, .20); seq(M, a, b - .4, notes('G2:2 D3:2'), Q, lambda f, d: pluckb(f, .6), .28)
a, b = at('z34'); X.add(woodcreak(.5, seed=31), a + .1, .14); t = S1('a1') + .08; X.add(clank(620, .4), t, .16); X.add(clank(480, .5), t + .16, .20); M.add(twangy(N['G2'], 1.6), A('a1', 'henry') - .05, .22)
a, b = at('z35'); X.add(flutter(.9), A('who3', 'hundred') + .4, .24, .2); seq(M, a, b - .1, notes('G2:2 D3:2 Ds2:2 D3:2'), Q, lambda f, d: pluckb(f, .6), .30); hit(A('who3', 'hundred'), .24)
a, b = at('z36'); wind(a, b1('z37'), .20, 15); M.add(twangy(N['G3'], 1.8, 2), a + .1, .16); M.add(twangy(N['Cs3'], 1.8, 3), a + 1.5, .16); M.add(pad((N['G2'], N['Cs3']), b - a, 1.0, .6, 600), a, .18); X.add(gated(.2) if False else boom(.9, 60), A('who3', 'gunfight') + .52, .30); a, b = at('z37'); M.add(pad((N['Ds3'], N['G3'], N['As3']), b - a, .8, 1.0, 900), a, .20); M.add(bell(N['G3'], 3.0), a + .4, .10)
a, b = at('z38'); X.add(steps(7, .42, 700), a + .1, .13); M.add(clar(N['D3'], 1.4), a + .5, .12); M.add(clar(N['As2'], 1.6), a + 2.0, .12); t = A('who4', 'researcher'); [X.add(paper_(.18), t - .1 + .42 * i, .14, .3 * (-1) ** i) for i in range(5)]; M.add(pad((N['G2'], N['D3'], N['As3']), b1('z39') - t, .8, .9, 800), t, .18); a, b = at('z39'); [X.add(rub(.30, 500, 3200), a + .1 + .78 * i, .16, -.2) for i in range(3)]
a, b = at('z40'); band(a, b - .5, 'bc', .7, .32); X.add(flutter(.7), a + .5, .18, .3)
# ---- the end, in G major ----
MAJ = notes('D4:1 G4:1 B4:1 G4:1 A4:2 Fs4:2 G4:1 B4:1 D5:1 B4:1 C5:2 A4:2 B4:1 A4:1 G4:1 E4:1 D4:2 G4:2 Fs4:1 G4:1 A4:1 Fs4:1 G4:3 -:1'); MB = notes('G2:2 D3:2 G2:2 D3:2 G2:2 D3:2 A2:2 D3:2 E2:2 B2:2 C3:2 G2:2 D2:2 A2:2 G2:2 D3:2')
def major(a, b, g=1.0, beat=.32, lead=True):
    seq(M, a, b, MB, beat, lambda f, d: pluckb(f, .6), .32 * g)
    if lead: seq(M, a, b, MAJ, beat, lambda f, d: string(f, d + .6, .45, .996, int(f)), .20 * g, .2)
a, b = at('z41'); major(a + .2, b - .2, .85); t = A('end1', 'diamond'); hit(t, .24)
a, b = at('z42'); [X.add(pop(300 + 40 * i), A('end2', w) - .05, .14, -.5 + .25 * i) for i, w in enumerate(('banker', 'jeweler', 'two', 'engineer'))]; seq(M, a, A('end2', 'its') - .1, notes('G2:2 D3:2 E2:2 D3:2'), Q, lambda f, d: pluckb(f, .6), .28); t = A('end2', 'its'); X.add(thump(60), t + .1, .4); hit(A('end2', 'one'), .30); M.add(clar(N['G3'], .3), A('end2', 'times') + .4, .12); M.add(clar(N['D3'], .9), A('end2', 'times') + .75, .14)
a, b = at('z43'); M.add(pad((N['G2'], N['D3'], N['B3']), A('end3', 'kings') - a, .6, .5, 900), a, .18); X.add(rub(.4, 400, 2600), A('end3', 'never') - .05, .24); t = A('end3', 'kings') - .05; major(t, b - .8, .9, .24); [X.add(pop(330 + 60 * i), A('end3', w) - .15, .14, (-.5, .5, .5)[i]) for i, w in enumerate(('shares', 'name', 'six'))]; ants(S1('end3') - .02, .11, .18)
a, b = at('z44'); wind(a, b1('z45'), .08, 21); major(a, b1('z45') - .2, .7, .34); [X.add(glass(1500 + 150 * i, .5), A('end4', 'four') + .06 * i, .05, .3) for i in range(4)]; [X.add(glass(1100 + 60 * i, .4), A('end4', 'seventeen') + .04 * i, .03, .4) for i in range(17)]; hit(A('end4', 'real'), .30)
a, b = at('z46'); B.add(crickets(b - a, 6), a, .05); M.add(pad((N['G2'], N['D3'], N['B3']), 4.0, .8, 1.6, 900), a, .20); [X.add(tick(1800 + 130 * (i % 2)), a + .1 + .12 * i, .04, .5 - .04 * i) for i in range(24)]; X.add(stone(620, .12, 4), a + 3.02, .26, -.4); ants(a + 3.35, .10, .19, True)
mixdown_long(E, 'cgl01', V, M, X, B, music=1.0, want=10.0)
