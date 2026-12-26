"""Sound for DL02. The tune is five notes that fall, E D C B A, one for every bet. Each LOST strikes the next one down; the last, the home note, belongs to the bet that is won, and turns the minor into a major.
Electric piano, double bass and rim for the betting shop, disco for the summer of 1979, almost nothing for the night, a ukulele for Esperance."""
from dd_sound import *
import math, sound as SND, ddl02 as E
from ddl02_base import A, S0, S1
TOT = E.TOTAL; n = int(TOT * SR)
class PeakMix(LongMix):
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = LongMix(TOT), PeakMix(TOT), PeakMix(TOT), LongMix(TOT)
for w, g, room in (('sunman', 1.0, (.5, .10, 4800, .07)), ('houston', 1.0, (.3, .05, 4200, .03)), ('director', 1.0, (.8, .16, 4600, .10)), ('rancher', 1.0, (.4, .06, 4800, .05)), ('premier', 1.0, (.9, .18, 4400, .12))): GAIN[w] = g; SND.ROOM[w] = room
EFFECT['houston'] = lambda x: np.tanh(filt(x, [380, 3400], 'band') * 2.2) * .75
put_voices(E, V); ST = {}
for (a, f), b in zip(E.SHOTS, E.STARTS[1:]): ST[f.__name__] = (a, b)
at = lambda k: ST[k]; a0 = lambda k: ST[k][0]; a1 = lambda k: ST[k][1]; nt = lambda s: [N[k] for k in s.split()]
# ---- instruments and tunes ----
ep_ = lambda f, d: epiano(f, max(.35, d * 1.5)); up = lambda f, d: upright(f, max(.3, d)); vb = lambda f, d: vibes(f, max(.6, d * 2)); uk = lambda f, d: uke(f, max(.5, d * 1.4)); pz = lambda f, d: pizz(f, max(.4, d))
def strings(f, d): d = max(.2, d) + .08; t = T(d); x = sum(np.sin(2 * np.pi * np.cumsum(f * q * (1 + .004 * np.sin(2 * np.pi * 5.5 * t))) / SR * k) / k for q in (1, 1.004) for k in range(1, 9)); return reverb(filt(x, [250, 3600], 'band') * adsr(d, .05, .09), 1.0, .3, 4200, .3, 3)
FALL = notes('E5:3 D5:3 C5:2 B4:3 A4:3 -:2 G4:2 A4:2 C5:2 B4:2 A4:4 -:4'); LOW = notes('A2:2 E3:1 A2:1 G2:2 D3:1 G2:1 F2:2 C3:1 F2:1 E2:2 B2:1 E2:1')
RISE = notes('E5:3 D5:3 Cs5:2 B4:3 A4:3 -:2 Cs5:2 E5:2 Fs5:2 E5:2 A5:4 -:4'); RLOW = notes('A2:2 E3:1 A2:1 E2:2 B2:1 E2:1 D3:2 A2:1 D3:1 E3:2 B2:1 E3:1')
def groove(a, b, g=1.0, beat=.25, lead=ep_, tune=FALL, low=LOW, rims=True, off=0):
    if b - a < .4: return
    seq(M, a, b, low, beat, up, .20 * g); 
    if lead: seq(M, a, b, tune, beat, lead, .10 * g, -.15, .95, off)
    if rims:
        k = 0
        while a + k * beat < b - .1:
            if k % 4 == 2: M.add(rim(), a + k * beat, .05 * g, .3)
            if k % 2 == 1: M.add(filt(white(.05), 7000, 'high') * decay(.05, .012), a + k * beat, .022 * g, -.35)
            k += 1
def pad_(ns, a, b, g=.10, cut=900, at_=.6, r=.8): d = b - a; M.add(pad(nt(ns), d, min(at_, d * .4), min(r, d * .4), cut), a, g) if d > .3 else None
def chord(ns, t, g=.14, v=ep_, d=1.4): [M.add(v(f, d), t + .012 * i, g) for i, f in enumerate(nt(ns))]
STEPN = ['E5', 'D5', 'C5', 'B4', 'A4']
def lost(t, i):
    X.add(stamp_(), t, .34); f = N[STEPN[i]]; M.add(vibes(f, 1.6), t + .03, .16); M.add(upright(f / 4, 1.0), t + .03, .26); M.add(epiano(f / 2, 1.6), t + .03, .10)
def paper_(t, g=.09): X.add(paper(.30), t, g)
def pop_(t, f=440, g=.08): X.add(pop(f), t, g)
def thud(t, g=.22): X.add(thump(70), t, g); X.add(tap(230), t, g * .5)
def chap(k, i): t = a0(k); paper_(t, .13); X.add(paper(.25), t + .18, .09); X.add(tap(240), t + .5, .16); M.add(vibes(N[STEPN[min(4, i)]], 2.0), t + .5, .11)
def sonic(d=2.6, seed=314):
    """A double crack and its rumble, all of noise. Found by a search with whatis.py (Explosion .44; boom() is a drum machine to it)."""
    q = np.random.default_rng(seed); x = filt(q.normal(0, 1, int(d * SR)), [42.7, 375], 'band') * decay(d, .274, .002); e = int(.105 * SR); x[e:] += .8 * x[:-e].copy(); x += .5 * filt(q.normal(0, 1, int(d * SR)), [40, 160], 'band') * decay(d, .60); return np.tanh(x / np.abs(x).max() * 3)
def boom_(t, g=.5, f=46): X.add(sonic(seed=314 + int(f) % 3), t, g)
def gallop(d, rate, seed):
    q = np.random.default_rng(seed); x = np.zeros(int((d + .3) * SR)); t, i = .02, 0
    while t < d - .1:
        n_ = int(.12 * SR); c = (filt(q.normal(0, 1, n_), [150 * q.uniform(.8, 1.2), 950 * q.uniform(.8, 1.2)], 'band') * decay(.12, .03 * q.uniform(.7, 1.4), .002)[:n_] + .3 * filt(q.normal(0, 1, n_), [1500, 5000], 'band') * decay(.12, .008)[:n_]) * q.uniform(.4, 1); j = int(t * SR); x[j:j + n_] += c; t += (.10, .10, .11, .23)[i % 4] * rate * q.uniform(.87, 1.13); i += 1
    return x
def spacehum(a, b, g=.05): x = (filt(white(b - a), [70, 240], 'band') * .7 + tone(82.4, b - a) * .25 + tone(123.6, b - a) * .12) * adsr(b - a, .3, .3); B.add(x / np.abs(x).max(), a, g)
def rockets(d, seed=2): r = np.random.default_rng(seed); x = filt(white(d), [50, 900], 'band') + .4 * filt(white(d), [900, 3000], 'band'); m = np.interp(T(d), np.linspace(0, d, int(d * 14)), r.uniform(.5, 1, int(d * 14))); return x * m * adsr(d, .15, .6)
def fire_(d, lo=300): x = filt(white(d), [lo, 1800], 'band') * (.6 + .4 * np.sin(2 * np.pi * 7 * T(d) + np.sin(3 * T(d)))) + crackle(d, 60) * .4; return x * adsr(d, .3, .4)
def keysnd(a, b, dens=6, g=.03, seed=1):
    r = np.random.default_rng(seed); t = a
    while t < b: X.add(tick(1500 + 600 * r.random()), t, g * r.uniform(.5, 1), r.uniform(-.6, .6)); t += r.exponential(1 / dens) + .03
def room(a, b, g=.03, cut=(60, 320)): B.add(filt(white(b - a), list(cut), 'band') * adsr(b - a, .2, .2), a, g)
def night(a, b, g=.022): B.add(crickets(b - a, 4, 5).mean(1), a, g); B.add(filt(white(b - a), [120, 500], 'band') * adsr(b - a, .4, .4), a, g * .8)
# ---- opening ----
a, b = at('s_ticket'); room(a, a1('s_offence'), .03, (200, 900)); groove(.05, a0('s_litter') - .15, .9); paper_(A('open1', 'hands') - .05, .16); X.add(scribble(.42, 3), A('open1', 'littering') - .1, .11); X.add(scribble(.42, 5), A('open1', 'four') - .1, .11); X.add(kaching(), S1('open1') - .05, .07)
a, b = at('s_litter'); spacehum(a, b, .10); M.add(sum(vibes(f, 2.4) for f in nt('A3 E4 G4 B4')), a + .05, .16); pop_(A('open2', 'space'), 380)
a, b = at('s_joke'); groove(a, b, .8, lead=None); X.add(creak(.8, 210, 130), A('open3', 'station') - .05, .10); thud(A('open3', 'station') + .4, .28); X.add(chain(.5, 5, 9), A('open3', 'station') + .1, .05)
a, b = at('s_night'); X.add(fire_(b - a), a, .07); [X.add(incoming_(1.2, 1100 - 90 * i, 300), a + .3 + .8 * i, .025, .5 - .3 * i) for i in range(4)]; boom_(a + 2.0, .20); pad_('A2 E3 F3', a, b, .14)
a, b = at('s_nobody'); groove(a, b, .8, tune=notes('A4:1 -:1 C5:1 -:1 B4:1 -:1 G4:1 -:1')); [X.add(tick(1200), A('open4', 'steer') + .06 * i, .05) for i in range(9)]
a = a0('s_shop0'); b = a1('s_slips'); groove(a, A('open5', 'lost') - .1, .9); [X.add(tap(300 + 40 * i), A('open5', 'five') - .1 + .13 * i, .14, -.5 + .25 * i) for i in range(5)]; f = A('open5', 'lost') - .1; [(X.add(flutter(.45), f + .14 * i, .06, (-.5, -.25, 0, .5)[i]), M.add(vb(N[STEPN[i]], .8), f + .14 * i, .13)) for i in range(4)]; q = A('open5', 'mattered'); pad_('F2 C3 A3', f + .8, q, .10); chord('A2 E3 A3 Cs4 E4', q - .02, .13)
a, b = at('s_title'); X.add(whoosh(.3), a, .10); [M.add(vibes(N[k], 1.6), a + .05 + .15 * i, .18) for i, k in enumerate(STEPN)]; M.add(upright(N['A2'], 1.4), a + .65, .3); thud(a + .35, .25)
# ---- bet one ----
chap('s_meet', 0); a, b = at('s_meet'); spacehum(a, b, .10); groove(a + .5, b, .7, tune=RISE, low=RLOW)
a, b = at('s_launch'); X.add(rockets(b - a + 1.0), a, .30); pad_('A2 E3 A3 Cs4', a, b, .14, 1400); [M.add(strings(N[k], .5), a + .4 + .5 * i, .07) for i, k in enumerate(('A3', 'Cs4', 'E4', 'A4', 'Cs5', 'E5'))]
a, b = at('s_63'); X.add(rockets(b - a, 5), a, .22); [X.add(tick(1600), a + .1 * i, .05) for i in range(10)]; t = A('one2', 'piece'); X.add(clank(260, .8), t, .22); X.add(creak(.5, 300, 180), t + .05, .12); X.add(whoosh(.5), t + .1, .12, .5)
a, b = at('s_notbet'); groove(a, b, .75); a, b = at('s_shield'); spacehum(a, b, .09); pad_('A2 E3 C4', a, b, .10); t = A('one3', 'shield'); X.add(clank(330, .6), t, .13, .3); t = A('one3', 'one'); X.add(clank(180, 1.0), t - .1, .18, .4); X.add(whoosh(.6), t, .10, .6); t = A('one3', 'other'); X.add(creak(.5, 180, 230), t - .1, .14); X.add(clunk(110, .3), t + .2, .2)
a, b = at('s_hot'); X.add(sizzle(b - a), a, .035); M.add(sweep(180, 420, 1.6) * adsr(1.6, .2, .3), a + .2, .03); X.add(ding(N['E6']), a + 1.7, .06)
a, b = at('s_parasol'); groove(a, A('one4', 'pushed') - .1, .7); t = A('one4', 'pushed'); X.add(rub(1.2, 300, 1800), t, .07); [X.add(tick(1000 + 60 * i), t + .14 * i, .05) for i in range(9)]; t = A('one4', 'opened') - .1; X.add(whoof(), t, .18); X.add(flutter(.5), t + .05, .07); chord('A3 Cs4 E4 A4', t + .05, .09)
a, b = at('s_wing'); [X.add(creak(.45, 150 + 20 * i, 190 + 20 * i, i), a + .5 + .85 * i, .09) for i in range(4)]; t = A('one4', 'snapped'); X.add(np.concatenate([snap()]), t - .04, .28); X.add(twang(160), t, .16); chord('A2 E3 A3 Cs4 E4', t + .02, .12)
a = a0('s_lived'); b = a1('s_lived'); groove(a, b, .95, lead=uk, tune=RISE, low=RLOW); [X.add(tick(900), a + .2 + .16 * i, .02, .3) for i in range(26)]; pop_(A('one5', '171'), 420)
a, b = at('s_hatch'); t = A('one5', 'closed'); X.add(creak(.5, 120, 90), t - .1, .12); X.add(clang() if 'clang' in globals() else clank(120, 1.6), t + .38, .30); [X.add(rub(.2), t + .7 + .28 * i, .05) for i in range(3)]; pad_('F2 C3 A3', a, b, .08)
a, b = at('s_empty'); spacehum(a, b, .13); [M.add(reverb(vibes(N[k], 2.0), 2.6, .8, 3600, .6), a + .3 + 1.0 * i, .10, .4 * (-1) ** i) for i, k in enumerate(STEPN)]
a, b = at('s_asked'); [X.add(shutter(), a + .2 + q, .04, p) for q, p in ((.0, -.5), (.35, .4), (.8, -.2), (2.2, .5), (2.6, -.4))]; room(a, b, .03); seq(M, a + .2, A('one6', 'it') if False else b - 2.2, notes('A2:2 -:2 E2:2 -:2'), .25, up, .16); X.add(kaching(), A('one6', 'expensive') + .1, .09)
a, b = at('s_bet1'); groove(a, b, .8, lead=None); [X.add(rub(.11, 1800, 5200), A('one7', 'something') - .05 + .13 * i, .05, .2) for i in range(8)]; M.add(vb(N['A4'], 1.2), S1('one7') + .1, .12)
# ---- bet two ----
chap('s_nine', 1); a, b = at('s_nine'); groove(a + .5, b, .7); t = A('two1', 'nine') - .1; [X.add(tick(1300 + 60 * i), t - .1 + .178 * i, .07, -.5 + .1 * i) for i in range(10)]; X.add(ding(N['E6']), A('two1', '1983'), .05)
a, b = at('s_bet2'); [X.add(rub(.10, 1800, 5200), a + .1 + .12 * i, .05, .2) for i in range(6)]; groove(a, b, .7, lead=None)
a, b = at('s_air'); spacehum(a, b, .10); B.add(filt(white(b - a), [900, 2600], 'band') * (.5 + .5 * np.sin(2 * np.pi * .4 * T(b - a))) * adsr(b - a, 1, .5), a, .018); [M.add(reverb(vibes(N[k], 1.6), 2.0, .6, 3600, .5), a + .4 + .8 * i, .08, .4 * (-1) ** i) for i, k in enumerate(('A4', 'E5', 'D5', 'A4', 'C5', 'B4', 'E4', 'G4', 'A4'))]
a, b = at('s_swell'); spacehum(a, b, .09); t = A('two3', 'swells') - .3; M.add(pad(nt('A2 E3 A3 C4 E4'), b - t, 1.4, .4, 1500), t, .20); pad_('A2 E3', a, t + .2, .10); x = filt(white(b - A('two3', 'through')), [180, 1500], 'band'); X.add(x * adsr(len(x) / SR, .3, .3), A('two3', 'through'), .08)
a, b = at('s_spots'); room(a, b); groove(a, A('two4', 'warned') + .1, .75, lead=None); [X.add(tap(260 + 14 * i), A('two4', 'forecaster') - .25 + .05 * i, .05) for i in range(14)]; t = A('two4', 'big') - .5; [(X.add(tap(420 - 50 * i), t + .1 * i + .1, .14), M.add(tuba(N[k], .3), t + .1 * i + .1, .10)) for i, k in enumerate(('A2', 'C3', 'D3', 'E3'))]
a, b = at('s_schedule'); X.add(fire_(b - a, 800), a, .05); pad_('F2 C3 E3 B3', a, b, .11); a, b = at('s_pile'); thud(a + .22, .34); paper_(a + .05, .12); M.add(tuba(N['A1'] * 2, .7), a + .22, .14)
a, b = at('s_look'); spacehum(a, b, .09); [M.add(vibes(N[k], 1.6), a + .3 + .55 * i, .10) for i, k in enumerate(('A4', 'Cs5', 'E5', 'A5'))]; t = A('two6', 'looked') - .1; M.add(sum(tuba(f, 1.6) for f in nt('A2 Ds3')), t, .14); M.add(pad(nt('A2 Ds3 A3 C4'), b - t, .1, .5, 1200), t, .16)
a, b = at('s_lost2'); lost(A('two7', 'lost') - .02, 0); room(a, b)
# ---- bet three ----
chap('s_shuttle', 2); a, b = at('s_shuttle'); X.add(whoosh(1.0), a + .3, .14); [M.add(strings(N[k], .9), a + .6 + .22 * i, .08) for i, k in enumerate(('A3', 'Cs4', 'E4', 'A4', 'Cs5'))]; pad_('A2 E3 Cs4', a + .6, a1('s_tug'), .10, 1400)
a, b = at('s_tug'); spacehum(a, b, .07); groove(a, b, .75, tune=RISE, low=RLOW); t = A('thr1', 'grab'); X.add(clunk(180, .3), t + .15, .24); t = A('thr1', 'push'); X.add(rockets(b - t, 8), t, .11)
a, b = at('s_paper'); paper_(a, .15); groove(a, A('thr2', 'late') - .15, .7, lead=uk, tune=RISE, low=RLOW); X.add(stamp_(), A('thr2', 'late') - .04, .34); X.add(stamp_(), A('thr2', 'later') - .04, .46); M.add(tuba(N['D3'], .5), A('thr2', 'late'), .10); M.add(tuba(N['A2'], .8), A('thr2', 'later'), .13)
a = a0('s_hearing'); b = a1('s_senate'); room(a, b, .04); X.add(knock(200, .2), a + .1, .2); X.add(babble('ddl02', 1.6) if False else under(crowd(b - a, 4), 1200), a, .025); seq(M, a + .4, A('thr3', 'fiftyfifty') - .2, notes('A2:2 -:2 G2:2 -:2 F2:2 -:2 E2:2 -:2'), .25, up, .18); t = A('thr3', 'fiftyfifty') - .03; thud(t, .3); chord('A3 C4 E4 G4', t, .10)
a, b = at('s_coin'); X.add(ding(2600), a + .05, .10); k = 0; t = a
while t < b - .35: X.add(filt(ding(3100), 2000, 'high')[:int(.10 * SR)], t, .025 + .01 * (k % 2)); t += math.pi / 7.5; k += 1
seq(M, a, b - .2, notes('A3:1 E4:1 A3:1 F4:1'), .21, pz, .14)
a, b = at('s_canada'); t = A('thr5', 'soviet') - .2; X.add(incoming_(1.5, 1300, 260), t, .07); X.add(fire_(1.5), t, .06); boom_(t + 1.5, .28); pad_('A2 E3 F3 C4', t + 1.4, b, .13); [X.add(tick(2600), t + 2.0 + .19 * i + .05 * (i * 7 % 3), .028) for i in range(14)]; seq(M, a, t + .3, notes('A2:2 E2:2'), .25, up, .16)
a, b = at('s_lookup'); X.add(under(crowd(b - a, 7), 1700), a, .05); X.add(gasp(.6) if False else breath_in(.6), A('thr5', 'everybody') - .05, .06); seq(M, a, b, notes('A3:1 -:1 C4:1 -:1 B3:1 -:1 G3:1 -:1'), .25, pz, .13)
a, b = at('s_call'); B.add(lapping(b - a), a, .035); [M.add(uk(N[k], 1.0), a + .3 + .5 * i, .10) for i, k in enumerate(('A4', 'Cs5', 'E5', 'Fs5', 'E5', 'Cs5'))]; [X.add(beeper(.09, 1500), A('thr6', 'called') + .2 * i, .045) for i in range(3)]
a, b = at('s_answer'); spacehum(a, b, .12); t = A('thr6', 'answered') - .05; X.add(power_up(), t - .1, .08); [X.add(beeper(.07, f), t + .25 + .17 * i, .06) for i, f in enumerate((1800, 2100, 1800, 2400, 2100, 1800, 2700, 2100, 1800, 2400))]; chord('A3 Cs4 E4 A4', t + .15, .09); t = A('thr6', 'silent'); X.add(power_down(), t - .25, .10); [M.add(reverb(vibes(N[k], 1.6), 2.4, .7, 3400, .6), a + .3 + .7 * i, .08) for i, k in enumerate(('E5', 'D5', 'C5'))]
a, b = at('s_arrow'); groove(a, b, .75); t = A('thr7', 'batteries') - .2; [X.add(blip(500 + 90 * i), t + .13 * i, .06) for i in range(7)]; X.add(whoosh(.8), A('thr7', 'turned'), .10); X.add(ding(N['A5']), A('thr7', 'bought') + .15, .06)
a, b = at('s_cancel'); pad_('F2 C3 A3', a, b, .09); t = A('thr8', 'cancelled') - .1; X.add(tear(.5), t, .20); X.add(stamp_(), t + .12, .42); M.add(tuba(N['A2'], .8), t + .14, .13)
a, b = at('s_toolate'); spacehum(a, b, .10); X.add(whoosh(1.0), a + .1, .10); [M.add(strings(N[k], .7), a + .3 + .4 * i, .06) for i, k in enumerate(('A3', 'Cs4', 'E4'))]; t = A('thr8', 'nothing'); [M.add(reverb(vibes(N[k], 1.6), 2.4, .7, 3400, .6), t + .45 * i, .10) for i, k in enumerate(('E5', 'C5', 'A4'))]
a, b = at('s_lost3'); lost(A('thr9', 'lost') - .02, 1); lost(A('thr9', 'one') - .02, 2); room(a, b)
# ---- bet four ----
chap('s_whom', 3); a, b = at('s_whom'); X.add(under(crowd(b - a, 9), 1500), a, .06); X.add(pass_by(b - a, 60, 500), a, .16); pad_('A2 E3 F3', a, b, .11)
a, b = at('s_sums'); room(a, b); [X.add(rub(.07, 2200, 6000), a + .1 + .15 * i + .05 * (i * 5 % 3), .045, .2) for i in range(int((A('fou2', 'one') - a - .3) / .15))]; seq(M, a, A('fou2', 'one') - .2, notes('A2:1 E3:1 G2:1 D3:1 F2:1 C3:1 E2:1 B2:1'), .25, up, .17); t = A('fou2', 'one') - .04; thud(t, .36); chord('A2 E3 A3 C4 E4', t, .10)
a, b = at('s_bet4'); [X.add(rub(.10, 1800, 5200), a + .1 + .12 * i, .05, .2) for i in range(6)]; groove(a, a1('s_grid') - .5, .75); t = A('fou3', 'play') - .2; [X.add(tick(1000 + 6 * i), t + 1.4 * i / 76, .03, -.5 + (i % 19) / 19) for i in range(76)]; X.add(ding(N['A5']), A('fou3', '151'), .05)
a, b = at('s_theone'); t = A('fou4', 'one') - .05; pad_('A2 E3 Ds4', a, b, .10); boom_(t, .38); X.add(breath_in(.4), t + .05, .06)
# disco
D0, D1 = a0('s_mad'), a1('s_hotel'); beat = .25; k = 0; DL = notes('A2:1 A3:1 A2:1 A3:1 G2:1 G3:1 G2:1 G3:1 F2:1 F3:1 F2:1 F3:1 E2:1 E3:1 E2:1 E3:1')
def disco(a, b, g):
    seq(M, a, b, DL, beat, lambda f, d: bass(f, .24), .20 * g); seq(M, a, b, FALL, beat, strings, .09 * g, .15, .95); k = 0
    while a + k * beat < b - .1:
        t = a + k * beat
        if k % 2 == 0: M.add(drum(62, .3), t, .24 * g)
        if k % 4 == 2: M.add(clap(), t, .10 * g, .1)
        M.add(filt(white(.09), 6500, 'high') * decay(.09, .035 if k % 2 else .010), t, (.055 if k % 2 else .025) * g, .3); 
        if k % 4 in (0, 3): M.add(sum(epiano(f, .3)[:int(.2 * SR)] for f in nt(('A3 C4 E4', 'G3 B3 D4', 'F3 A3 C4', 'E3 Gs3 B3')[k // 4 % 4])), t, .05 * g, -.3)
        k += 1
q = a0('s_hotel'); disco(D0, q, .62); disco(q, D1, 1.0); X.add(under(crowd(3.0, 8), 1700), D0, .05); X.add(boing(210, .5), A('fou5', 'targets'), .05); [X.add(tap(700 + 90 * i), a0('s_helmets') + .1 + .16 * i, .10, -.4 + .27 * i) for i in range(4)]; t = A('fou5', 'can') - .3; X.add(filt(white(.9), 2500, 'high') * adsr(.9, .02, .2), t, .07); X.add(crowd(D1 - q, 5), q, .06); X.add(splashing(.9, .9), q + 3.4, .10, -.4)
a, b = at('s_meditate'); [M.add(humming([(N[k], 2.0)]) if False else pad(nt(k), b - a, .7, .4, 700), a, g) for k, g in (('A2 E3 A3', .20),)]; X.add(bell(N['A4'], 3.6), a + .05, .09); X.add(bell(N['E5'], 3.0), a + 2.2, .05); a, b = at('s_radar'); [X.add(sonar_ if False else beeper(.16, 1250) * decay(.16, .06), a + .15 + .95 * i, .10) for i in range(3)]; room(a, b)
a, b = at('s_chicken'); [X.add(clucks(480 + 20 * i), t, .10, .1) for i, t in enumerate((A('fou8', 'called') - .3, S1('fou8') + .14))]; groove(a, b, .85, lead=bassoon if False else pz, tune=[(f, d) for f, d in FALL]); X.add(kaching(), A('fou8', 'fee') + .1, .08)
a, b = at('s_news'); paper_(a, .16); X.add(flutter(.5), a + .1, .08); groove(a, b, .75); X.add(kaching(), A('fou9', '10000') + .2, .07); thud(A('fou9', 'three'), .2); a, b = at('s_safe'); B.add(lapping(b - a), a, .05); X.add(gull(1450, 3, 2), a + .5, .03, .5); pad_('A2 E3 Cs4', a, b, .10); [M.add(uk(N[k], .8), a + .3 + .4 * i, .09) for i, k in enumerate(('A4', 'Cs5', 'E5', 'A5', 'E5', 'Cs5'))]; X.add(splashing(1.0, .9), A('fou9', 'ocean') - .05, .10, .4)
# ---- bet five ----
chap('s_bet5', 3); a, b = at('s_bet5'); groove(a + .5, b, .7, lead=None); [X.add(rub(.10, 1800, 5200), A('fiv1', 'itll') + .12 * i, .05, .2) for i in range(6)]
def pulse(a, b, g=1.0, f='A2', beat=.5): seq(M, a, b, [(N[f], 1), (N[f], 1), (N[f], 1), (N[f] * 1.189, 1)], beat, up, .20 * g); seq(M, a, b, [(None, 1), (2300, 1)], beat / 2, lambda q, d: tick(q), .035 * g, .3)
a, b = at('s_control'); keysnd(a, b); pulse(a, a1('s_tumbleidea'), .85); room(a, a1('s_tumbleidea'), .035); [X.add(beeper(.06, 1700), a + .5 + 1.1 * i, .025, .4) for i in range(4)]; a, b = at('s_footmap'); X.add(static(.25), a, .03); M.add(tuba(N['Ds3'], .6), A('fiv2', 'north'), .12); [X.add(tick(2000), a + .035 * i, .03) for i in range(24)]
t = A('fiv3', 'tumble'); X.add(whoosh(.5), t, .08); M.add(sweep(300, 520, .6) * adsr(.6, .05, .3), t, .03); t = A('fiv3', 'later'); [X.add(plip(500 + 260 * i), t - .1 + .45 * i, .09, .3 + .2 * i) for i in range(2)]
a, b = at('s_phone'); room(a, b); pulse(a, b, .8); X.add(tick(900), A('fiv4', 'phone') - .1, .1); X.add(under(ringtone(), 3000)[:int(.9 * SR)], A('fiv4', 'chile') - 1.6, .03, .5); X.add(static(.3), a1('s_phone') - .25, .03)
a, b = at('s_code'); room(a, b); [X.add(clunk(300 + 30 * i, .12), A('ctl1', w) - .03, .14, -.4 + .27 * i) for i, w in enumerate(('one', 'zero', 'six', 'two'))]
a, b = at('s_tumbling'); X.add(rockets(.8, 4), a + .1, .14); spacehum(a, b, .09); [X.add(whoosh(.55), a + .7 + .62 * i, .08, (-1) ** i * .5) for i in range(5)]; seq(M, a, b, notes('A3:1 C4:1 E4:1 A4:1 G4:1 E4:1 C4:1 G3:1'), .2, vb, .10)
a, b = at('s_target'); B.add(lapping(b - a), a, .035); thud(A('fiv5', 'target') + .05, .22); groove(a, b, .75, lead=uk, tune=RISE, low=RLOW)
a, b = at('s_lastlap'); pulse(a, b, .9, beat=.4); [X.add(beeper(.05, 1900), a + .3 + .5 * i, .03) for i in range(8)]; a, b = ST['s_isnt'][0], a0('s_dir1'); X.add(fire_(b - a, 200), a, .13); X.add(deep_groan(2.4, 60, 44), a + .2, .10); pulse(a, b, 1.1, 'C3', .4); [X.add(beeper(.07, (2100, 2500, 1900)[i % 3]), a + .4 + .42 * i, .04, -.3) for i in range(int((b - a) / .42) - 1)]
a, b = at('s_dir1'); room(a, b, .035); a, b = at('s_signal'); t = A('fiv7', 'stops'); [X.add(beeper(.06, 2100), a + .1 + .2 * i, .05) for i in range(int((t - a) / .2))]; X.add(tone(1050, .9) * adsr(.9, .01, .5), t + .02, .035); a, b = at('s_press'); [X.add(shutter(), a + .1 + q, .05, p) for q, p in ((0, -.4), (.4, .5), (.9, 0), (1.9, .4), (2.4, -.5))]; chord('A3 Cs4 E4 A4', A('fiv7', 'ocean') - .1, .09)
a, b = at('s_four'); t = A('fiv8', 'four'); thud(t, .3); M.add(tuba(N['Ds3'], .8), t, .12); pad_('A2 Ds3 A3', a, b, .09); a, b = at('s_australia'); t = A('fiv8', 'per', 2) - .2; X.add(rub(.9, 160, 900), t, .12); M.add(sweep(420, 210, .9) * adsr(.9, .1, .2), t, .035); X.add(boing(130, .7), t + .95, .07); t = A('fiv8', 'australia'); thud(t, .4); M.add(sum(tuba(f, 1.2) for f in nt('A2 E3')), t, .16)
# ---- the night ----
a, b = at('s_station'); X.add(paper(.3), a, .08); night(a, b, .05); [X.add(creak(.35, 420, 380, i), a + 1.0 + 1.9 * i, .018, .5) for i in range(3)]; [M.add(reverb(uk(N[k], 1.6), 2.0, .5, 3000, .5), a + .8 + 1.1 * i, .07) for i, k in enumerate(('E4', 'D4', 'C4', 'A3'))]; t = A('six1', 'noise') - .1; X.add(thunder(3.0, far=.7), t, .16)
a = a0('s_runout'); b = a1('s_lights'); X.add(fire_(b - a, 180), a, .10); X.add(footsteps(1.2, 5.5) if False else under(steps(5, .2, 900), 1600), a + .1, .10); [X.add(incoming_(1.5, 1200 - 70 * i, 280 + 20 * i), a + .5 + .85 * i, .035, .7 * math.sin(i * 2.1)) for i in range(8)]; [boom_(a + 1.0 + 1.65 * i, .20 + .04 * (i % 2), 42 + 4 * i) for i in range(4)]; pad_('A2 E3 C4', a, b, .16, 1100)
a, b = at('s_horses'); [X.add(gallop(b - a, .8 + .12 * i, i + 3), a, .09, -.6 + .4 * i) for i in range(4)]; t = A('six2', 'dogs'); [X.add(bark(.19, 240 + 60 * (i % 2)), t - .05 + .26 * i + .06 * (i % 3), .12, .5 * (-1) ** i) for i in range(6)]; a, b = at('s_shook'); [(boom_(t, .55, 44 + 3 * i), X.add(under(crackle(.5, 90), 3000), t + .03, .08)) for i, t in enumerate((A('six2', 'shook'), A('six2', 'three') + .02, A('six2', 'times') + .12))]
a, b = at('s_smell'); night(a, b, .035); X.add(sizzle(b - a), a, .022); X.add(sniff(), S1('six2') + .05, .06)
a, b = at('s_radio'); night(a, b, .03); X.add(static(.5), A('six3', 'radio') - .1, .05); M.add(under(tinny(sum(np.pad(ep_(N[k], .5), (int(.3 * i * SR), int((1.5 - .3 * i) * SR)))[:int(2.2 * SR)] for i, k in enumerate(('A4', 'Cs5', 'E5', 'A5')))) if 'tinny' in globals() else ep_(N['A4'], 1), 4000), a + .5, .07); a, b = at('s_bed'); night(a, b, .05); [X.add(tick(800), a + .25 + .3 * i, .05, -.5 + .15 * i) for i in range(8)]; X.add(snore() if False else big_yawn() if False else breath_out(.9), a + 2.3, .03)
a, b = at('s_rattle'); boom_(a + .1, .34); boom_(a + 1.2, .30, 50); r_ = np.zeros(int((b - a) * SR)); g_ = np.random.default_rng(4)
for i in range(int((b - a) * 20)): c_ = glass(1500 + 900 * g_.random(), .10) if i % 3 else knock(420, .06); j = int(g_.uniform(0, b - a - .15) * SR); r_[j:j + len(c_)] += c_[:len(r_) - j] * g_.uniform(.3, 1)
X.add(r_, a, .16, .3)
a, b = at('s_porch'); night(a, b, .03); X.add(fire_(b - a, 180), a, .06); [X.add(incoming_(1.3, 1100 - 60 * i, 300), a + .6 + 1.3 * i, .03, .6 - .3 * i) for i in range(4)]; boom_(a + 3.0, .15); [M.add(reverb(uk(N[k], 1.2), 1.6, .4, 3400, .4), a + .4 + .6 * i, .08) for i, k in enumerate(('A4', 'Cs5', 'E5', 'Fs5', 'E5', 'Cs5', 'B4', 'A4'))]
a, b = at('s_scatter'); B.add(filt(white(b - a), [200, 800], 'band') * adsr(b - a, .4, .3), a, .02); [X.add(clank(200 + 60 * i, .5), a + .4 + .7 * i, .035, .5 * (-1) ** i) for i in range(4)]; seq(M, a, a1('s_plane'), notes('A2:2 E3:2 D3:2 A2:2 E2:2 B2:2 A2:4'), .25, up, .18); a, b = at('s_plane'); x = motor(b - a, 34, 30, .4) * adsr(b - a, .8, 1.0); X.add(x, a, .06); X.add(ding(N['E6']), A('six5', 'spotted'), .06)
a, b = at('s_count'); pad_('A2 E3 A3 B3', a, a0('s_nobody6') + .2, .12); t = A('six6', 'people') - .1; [X.add(pop(500 + 7 * i), t + .015 * i * 1.0, .03, .6 * math.sin(i)) for i in range(40)]
a, b = at('s_nobody6'); t = A('six7', 'nobody') - .05; [M.add(strings(f, 3.4), t + .05, .05) for f in nt('A3 Cs4 E4 A4')]; M.add(upright(N['A2'], 1.4), t + .05, .24)
a, b = at('s_board6'); room(a, b); lost(A('six8', 'lost') - .02, 3); t = A('six8', 'won') - .02; seq(M, A('six8', 'bet', 2), t - .1, notes('E3:1 E3:1 E3:1 E3:1'), .125, lambda f, d: drum(110, .12), .05); X.add(stamp_(), t, .34); [M.add(vibes(N[k], 2.2), t + .03 + .09 * i, .14) for i, k in enumerate(('A3', 'Cs4', 'E4', 'A4', 'Cs5', 'E5', 'A5'))]; M.add(upright(N['A2'], 1.2), t + .03, .3); X.add(crowd(1.4, 2), t + .2, .10); [X.add(clap(), t + .2 + .11 * i + .03 * (i % 3), .06, .7 * math.sin(i * 3)) for i in range(9)]
# ---- finders keepers ----
a = a0('s_teen'); X.add(paper(.35), a, .13); groove(a + .1, a0('s_lab') - .3, .95, lead=uk, tune=RISE, low=RLOW); X.add(magpie_ if False else tweet() if 'tweet' in globals() else ding(), a + 1.0, .025, .6); [X.add(stone(320 + 40 * i, .12), a0('s_lumps') + .5 + .5 * i, .10) for i in range(3)]; pop_(A('sev2', 'newspaper'), 460); a, b = at('s_route'); pop_(A('sev2', 'radio'), 420); pop_(A('sev2', 'airline'), 520); t = A('sev2', 'flew') - .2; X.add(pass_by(1.7, 120, 900), t, .12); a, b = at('s_bag'); X.add(crinkle(.6), a, .09); [X.add(tick(1200 if i % 2 else 900), A('sev2', 'eight') - .3 + .25 * i, .05, .4) for i in range(8)]
a, b = at('s_lab'); room(a, b); seq(M, a, b, notes('A3:1 -:1 C4:1 -:1 B3:1 -:1 D4:1 -:1'), .25, pz, .13); X.add(glass(1700, .5), a + .3, .04); X.add(knock(900, .06), S1('sev3') - 2.4 if False else A('sev3', 'insulation') - .16, .10); a, b = at('s_check'); t = A('sev3', '10000') - .1; X.add(kaching(), t, .12); chord('A2 E3 A3 Cs4 E4 A4', a + .05, .09)
a, b = at('s_pageant'); beat = .25; disco(a, b, .62); X.add(crowd(b - a, 3), a, .05); [X.add(shutter(), a + .4 + 1.3 * i, .035, .6 * (-1) ** i) for i in range(6)]; X.add(orch_hit(220), A('sev4', 'piece'), .10)
a, b = at('s_president'); room(a, b); X.add(scribble(.5, 2), a + .5, .06); X.add(scribble(.6, 4), a + 1.6, .06); [M.add(tuba(N[k], .35), a + .2 + .5 * i, .07) for i, k in enumerate(('A2', 'E3', 'Cs3', 'E3', 'D3', 'E3', 'A2'))]; a, b = at('s_beef'); groove(a, S1('pm1') + .1, .7, lead=None, low=RLOW)
[X.add(clank(620 + 60 * i, .5), S1('pm1') + .1 + .22 * i, .05, .5) for i in range(3)]; a, b = at('s_writes'); w = A('sev6', 'wrote') - .3; [X.add(scribble(.34, i), w + .36 * i, .11) for i in range(4)]; pad_('F2 C3 A3', a, b, .07); X.add(tear(.3), b - .45, .12)
# ---- the price ----
chap('s_never', 4); a, b = at('s_never'); [M.add(vb(N[k], 1.0), a + .8 + .7 * i, .10) for i, k in enumerate(STEPN)]; X.add(stamp_(), A('end1', 'never') - .04, .22); X.add(stamp_(), A('end1', 'wrote') - .04, .30)
a, b = at('s_host'); groove(a, b + .3, .8, tune=RISE, low=RLOW); X.add(static(.3), a, .05); t = A('end1', 'hat') - .4; [X.add(tap(600 + 40 * (i % 3)), t + .75 + .18 * i, .05, .5) for i in range(9)]; a, b = at('s_paid'); t = A('end1', 'four'); X.add(stamp_(), t - .05, .42); X.add(kaching(), t + .5, .11); chord('A2 E3 A3 Cs4 E4', t, .10)
a, b = at('s_right'); pad_('A2 E3 B3 Cs4', a, a1('s_who'), .11, 800, 1.0, 1.0); B.add(filt(white(a1('s_who') - a), [250, 800], 'band') * adsr(a1('s_who') - a, .6, .4), a, .018); [M.add(reverb(epiano(N[k], 2.2), 1.8, .5, 3600, .4), a + .3 + 1.15 * i, .09) for i, k in enumerate(('E4', 'Cs4', 'B3', 'A3', 'E4', 'Fs4'))]; thud(A('end2', 'who') - .03, .22)
a, b = at('s_dir2'); room(a, b, .05); [M.add(reverb(epiano(N[k], 2.4), 1.8, .5, 3200, .4), a + .4 + 1.2 * i, .08) for i, k in enumerate(('E4', 'D4', 'C4', 'B3'))]; M.add(reverb(epiano(N['A3'], 3.0), 1.8, .5, 3200, .4), S1('dir2') + .05, .12); M.add(upright(N['A2'], 1.4), S1('dir2') + .05, .2)
a, b = at('s_plan'); seq(M, a, A('end4', 'looks') - .2, notes('A2:2 E3:2'), .25, up, .18); X.add(whoosh(.4), A('end4', 'looks') - .15, .12); paper_(A('end4', 'looks') - .1, .12); chord('F3 A3 C4 E4', A('end4', 'plan') - .05, .10)
a, b = at('s_iss'); c_ = a1('s_machine'); spacehum(a, c_, .08); [M.add(strings(f, c_ - a), a, .035) for f in nt('A3 E4')]; [M.add(reverb(vibes(N[k], 2.0), 2.2, .6, 3800, .5), a + .3 + .75 * i, .09, .4 * (-1) ** i) for i, k in enumerate(('A4', 'Cs5', 'E5', 'Cs5', 'Fs5', 'E5', 'Cs5', 'B4', 'A4', 'B4', 'Cs5', 'E5', 'Fs5', 'E5', 'A5', 'E5', 'Cs5', 'B4', 'Cs5', 'A4'))]; t = A('end6', 'take'); X.add(clunk(150, .4), t - .1, .18); X.add(rockets(2.4, 8), t, .09)
a, b = at('s_price'); seq(M, a, A('end6', '843') - .2, notes('A2:2 E3:2'), .25, up, .16); t = A('end6', '843'); X.add(kaching(), t, .12); X.add(kaching(1300), t + .22, .08); thud(t, .24)
a, b = at('s_two'); paper_(a, .12); [M.add(ep_(N[k], 1.0), a + .2 + .45 * i, .10) for i, k in enumerate(('A3', 'Cs4', 'E4'))]; paper_(A('end7', 'not') - .05, .12); t = S1('end7') if False else A('end7', 'hundred') + .42; thud(t, .22); X.add(ding(N['A5']), t, .05)
a, b = at('s_last'); night(a, TOT - .05, .06); X.add(incoming_(2.2, 900, 240), a + .5, .035, -.2); X.add(sonic(), a + 2.72, .10, .4); t = S1('end7') + .10; [M.add(reverb(vibes(N[k], 2.4), 2.4, .7, 3800, .5), t + .30 * i, .13) for i, k in enumerate(('E5', 'D5', 'Cs5', 'B4', 'A4'))]; [M.add(uk(f, 2.0), t + 1.2 + .03 * i, .08) for i, f in enumerate(nt('A3 Cs4 E4 A4'))]
mixdown_long(E, 'ddl02', V, M, X, B, music=1.0, want=10.0)
