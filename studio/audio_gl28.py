"""Sound for GL28. One sneaky walking tune in D minor: pizzicato, bassoon, a dripping tap as the hi-hat. It gets faster, higher and a player bigger with Gary's percentage, and the door, the goat and Brenda cut it dead.
In the country's silence there is nothing at all. In his own bathroom the tune comes back in major, slowly, on strings. The last bar is the first bar."""
from dd_sound import *
import math, sound as SND, gl28 as E
from gl28_base import A, R0, R1, PCT
TOT = E.TOTAL; S0 = lambda k: E.L[k].t0; S1 = lambda k: E.L[k].t1
class PeakMix(LongMix):
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); x = x.mean(1) if x.ndim > 1 else x; m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, t, g, pan) if t < TOT - .05 else None
V, M, X, B = LongMix(TOT), PeakMix(TOT), PeakMix(TOT), LongMix(TOT)
def shout(x): y = x + .55 * filt(x, 1500, 'high'); return np.tanh(y / (np.abs(y).max() + 1e-6) * 2.3)
def speaker_(x): return np.tanh(filt(x, [380, 3600], 'band') * 2.2)
def thru(x): return filt(x, 1500, 'low', 2) + .20 * filt(x, [1500, 4200], 'band')
for w, g, room in (('door', 1.0, (.4, .10, 3000, .06)), ('inside', 1.0, (.5, .14, 5200, .10)), ('gary', 1.0, (.3, .05, 5600, .03)), ('garyyell', 1.08, (.3, .06, 5600, .04)), ('brenda', 1.0, (.3, .05, 5200, .03)), ('chip', 1.08, (.8, .16, 4600, .09)), ('chipquiet', 1.0, (.7, .12, 4600, .07)), ('prof', 1.0, (.7, .14, 4200, .08)), ('goat', 1.05, (.4, .06, 4600, .04)), ('kevin', 1.0, (1.2, .22, 4200, .12)), ('tub', 1.0, (.6, .16, 5000, .11)), ('deep', 1.05, (.5, .09, 4500, .05))): GAIN[w] = g; SND.ROOM[w] = room
for k, o in E.L.items():
    if o.who == 'gary' and k in ('g1', 'g2', 'g3', 'g4', 'g5', 'g6', 'g8', 'g11', 'g13'): o.who = 'garyyell'
    if k[0] == 'x': o.who = 'inside'
    if k in ('h3', 'h5'): o.who = 'chipquiet'
E.L['x7'].who = 'door'
EFFECT.update(garyyell=shout, chip=shout, kevin=shout, prof=speaker_, door=thru)
put_voices(E, V); ST = {}
for (a, f), b in zip(E.SHOTS, E.STARTS[1:]): ST.setdefault(f.__name__, []).append((a, b))
at = lambda k, i=0: ST[k][i]; a0 = lambda k, i=0: ST[k][i][0]; a1 = lambda k, i=0: ST[k][i][1]; nt = lambda s: [N[k] for k in s.split()]
# ---- players ----
pz = lambda f, d: pizz(f, max(.35, d)); bs = lambda f, d: bassoon(f / 2, max(.10, d * .85)); rd = lambda f, d: reed(f, max(.10, d * .9)); vb = lambda f, d: vibes(f * 2, max(.5, d * 2)); fl = lambda f, d: flute(f * 2, max(.16, d)); tb = lambda f, d: tuba(f, max(.18, d * .9)); up = lambda f, d: upright(f, max(.28, d))
def strs(f, d): d = max(.2, d) + .08; t = T(d); x = sum(np.sin(2 * np.pi * np.cumsum(f * q * (1 + .004 * np.sin(2 * np.pi * 5.5 * t))) / SR * k) / k for q in (1, 1.004) for k in range(1, 9)); return reverb(filt(x, [250, 3600], 'band') * adsr(d, .05, .09), 1.0, .3, 4200, .3, 3)
TH = notes('D4:1 -:1 F4:1 E4:1 D4:1 A3:1 -:2 G4:1 -:1 As4:1 A4:1 G4:1 D4:1 -:2 F4:1 F4:1 E4:1 F4:1 A4:2 Gs4:1 A4:1 G4:1 E4:1 Cs4:1 A3:1 D4:2 -:2')
LO = notes('D2:2 A2:2 D2:2 A2:2 G2:2 D3:2 G2:2 D3:2 F2:2 A2:2 E2:2 A2:2 A2:2 E2:2 D2:2 A2:2')
MJ = notes('D4:1 -:1 Fs4:1 E4:1 D4:1 A3:1 -:2 G4:1 -:1 B4:1 A4:1 G4:1 D4:1 -:2 Fs4:1 Fs4:1 E4:1 Fs4:1 A4:2 Gs4:1 A4:1 G4:1 E4:1 Cs4:1 A3:1 D4:2 -:2')
sh = lambda ns, k: [(f and f * k, b) for f, b in ns]
pc = lambda t: [p for a, p in PCT if a <= t][-1] if t >= PCT[0][0] else 60
def tune(a, b, g=1.0, leads=None, semi=None, beat=None, low=True, drip_=True, drums=None):
    """From a to b in the tempo of his percentage."""
    if b - a < .4: return
    p = pc(a); beat = beat or float(np.interp(p, [60, 80, 90, 100, 105], [.215, .180, .160, .142, .132])); semi = semi if semi is not None else int(np.interp(p, [60, 80, 90, 100], [0, 2, 4, 6])); k = 2 ** (semi / 12)
    leads = leads or (((pz, .13), (bs, .13)) if p < 72 else ((pz, .12), (bs, .13), (vb, .05)) if p < 86 else ((rd, .10), (bs, .13), (vb, .06)) if p < 97 else ((rd, .11), (bs, .14), (fl, .06), (vb, .06))); drums = drums if drums is not None else (0 if p < 72 else 1 if p < 86 else 2)
    for i, (v, q) in enumerate(leads): seq(M, a, b, sh(TH, k), beat, v, q * g, (-.2, .22, .35, -.35)[i % 4], .95)
    low and seq(M, a, b, sh(LO, k), beat, up, .24 * g); j = 0
    while a + j * beat < b - .06:
        t = a + j * beat
        if drip_ and j % 4 == 2: X.add(plip(1000 + 130 * ((j // 4) % 3)), t, .035 * g, .4)
        if drums and j % 4 == 2: M.add(rim(), t, .05 * g, .3)
        if drums and j % 2: M.add(brush(.06), t, .035 * g, -.3)
        if drums > 1 and j % 4 == 0: M.add(drum(70, .18), t, .14 * g)
        j += 1
def hit(t, f=98.0, g=.22, b=.28): M.add(orch_hit(f, .5), t, g); X.add(boom(.7, 52), t, b)
def low2(t, g=.17): M.add(bassoon(N['D2'], .22), t, g); M.add(bassoon(N['Cs2'], .45), t + .24, g)
pop_ = lambda t, f=440, g=.09: X.add(pop(f), t, g)
thud = lambda t, g=.22: (X.add(thump(70), t, g), X.add(tap(230), t, g * .5))
def feet(a, b, rate=3.6, g=.09, seed=1, many=1): X.add(footsteps(b - a, rate, seed, many=many), a, g) if b - a > .25 else None
def bed(x, a, g): x = np.asarray(x, float); x = x.mean(1) if x.ndim > 1 else x; n = len(x); f = int(min(n / 3, .2 * SR)); e = np.ones(n); e[:f] = np.linspace(0, 1, f); e[-f:] = np.linspace(1, 0, f); B.add(x / np.abs(x).max() * e, a, g)
def day(a, b, g=.012, seed=1):
    r = np.random.default_rng(seed); t = a + .4
    while t < b - .4: X.add(bird(2800 + 900 * r.random(), int(r.integers(1, 9))), t, g * r.uniform(.6, 1.2), r.uniform(-.8, .8)); t += r.uniform(2.0, 4.6)
    bed(filt(white(b - a), [200, 900], 'band'), a, .008)
def room_(a, b, g=.012): bed(filt(white(b - a), [60, 320], 'band'), a, g)
def knk(t, n=3, g=.30, gap=.17): [X.add(knock(190 + 12 * (i % 2), .12), t + gap * i, g) for i in range(n)]
def crowd_(a, b, g=.03, seed=6): bed(crowd(b - a, seed), a, g)
def water_(a, b, g=.05, seed=2): bed(splashing(b - a, 1.0, seed), a, g); bed(filt(white(b - a), [500, 5000], 'band'), a, g * .30)
def cheer(a, d=1.6, g=.10, seed=3): X.add(shouting('gl28', d, seed=seed), a, g); [X.add(clap(), a + .05 + .055 * i, .05 * (g / .1), -.8 + .1 * (i % 17)) for i in range(int(d / .055))]
def maa(d=.9, f0=238, g=1.0):
    """A goat (Dec 28, 2026: found by a search with whatis.py as the judge, Bleat .52). f0 / 1.8 of what is asked for: the calls below were tuned by ear on an older one."""
    f0 = f0 / 1.8 if f0 > 260 else f0; t = T(d); u = t / d; tr, am = 10.336, .819; f = f0 * (1 + .10 * np.minimum(1, u * 8) - .166 * u) * (1 + .037 * np.sin(2 * np.pi * tr * t)); x = glot(f, 10, .03, .554, .308, .327); y = reson(x, 735, 130) + .8 * reson(x, 1727, 180) + .4 * reson(x, 3252, 260); y = y / np.abs(y).max(); return y * adsr(d, .03, .2) * (1 - am * (.5 + .5 * np.sin(2 * np.pi * tr * t)) ** 2)
def flashs(k): a, b = at(k); X.add(whoosh(.25), a - .10, .13); M.add(vibes(N['D5'], 1.0), a, .08); M.add(vibes(N['Gs5'], 1.0), a + .10, .08); room_(a, b, .02)
def voices(ns, a, d, g): [M.add(sing(f, d, seed=i + 1), a, g, -.4 + .8 * i / max(1, len(ns) - 1)) for i, f in enumerate(ns)]
DOORS = ('s_v1', 's_v2', 's_v3', 's_v4', 's_v5')
# ================= 1. one minute =================
room_(0, a0('s_storm'), .012); a, b = at('s_alone'); tune(.04, A('o1', "somebody's") - .42, .9, ((pz, .13), (vb, .05)), 0, .215, drums=0); feet(a, b, 3.2, .06); a, b = at('s_somebody'); X.add(knock(300, .08), a + .12, .10); X.add(clunk(420, .2), a + .20, .08)
for k in DOORS: a, b = at(k); X.add(tap(180), a + .02, .07); bed(filt(white(b - a), [70, 260], 'band'), a, .02)
M.add(bassoon(N['D2'], .4), S1('v1') + .06, .16); M.add(bassoon(N['Cs2'], .4), S1('v2') + .06, .16); low2(a1('s_who') - .28, .06)
a, b = at('s_bad'); tune(a + .1, a1('s_bet') - .1, .8, drums=0); a, b = at('s_chug'); X.add(gulps(9, .25), a + .05, .16); tune(a, b, .7, drums=0, beat=.17); a, b = at('s_won'); X.add(partyhorn(.6, 392.0), a + .02, .08); cheer(a, .9, .06); [M.add(vb(N[k], .8), a + .05 * i, .08) for i, k in enumerate(('D4', 'Fs4', 'A4', 'D5'))]; X.add(paper(.2), a + .1, .06)
w = A('o4', 'gary') - .10; pop_(w, 330, .20); X.add(boing(170, .6), w + .02, .11); X.add(slosh(.6), w + .12, .07); a, b = at('s_gary1'); M.add(orch_hit(146.8, .4), a, .14); [M.add(vb(N[k], .8), a + .06 * i, .08) for i, k in enumerate(('D4', 'F4', 'A4'))]
X.add(slosh(1.2), a0('s_g60') + .1, .07); X.add(whine(.8, 520), S1('o5') + .02, .05); low2(S1('o5') + .30, .14)
a, b = at('s_knock2'); knk(a + .08, 3, .26); knk(a + 1.2, 3, .24); tune(a0('s_yourtoilet'), a1('s_mort') - .08, .8); X.add(paper(.28), a0('s_mort') + .02, .12)
a, b = at('s_whatq'); M.add(bassoon(N['F2'], .2), S1('o7') + .03, .14); a, b = at('s_nogoat'); M.add(pizz(N['A3'], .5), S1('o8') + .05, .12); M.add(pizz(N['Gs3'], .5), S1('o8') + .25, .12)
hit(a0('s_v5'), 73.4, .08, .12); a, b = at('s_mind'); tune(a, b, .7); a, b = at('s_yellat'); knk(a + .1, 5, .26, .14); a, b = at('s_biggest'); hit(a, 73.4, .16, .26); M.add(strs(N['D3'], b - a), a, .06)
a, b = at('s_yeahknow'); X.add(tick(1200), a + .5, .05); X.add(tick(1000), a + 1.0, .05); a, b = at('s_g65'); X.add(slosh(.9), a + .1, .07)
a, b = at('s_storm'); feet(a, b, 5, .12); X.add(doorslam(.6), b - .10, .22); day(a0('s_twohundred'), a1('s_dignity'), .010); a, b = at('s_twohundred'); [pop_(a + .10 + .032 * i, 360 + 14 * (i % 12), .045) for i in range(40)]; tune(a, b, .8, drums=1); a, b = at('s_howhard'); X.add(ding(N['D6']), a + .08, .06); low2(S1('o11') + .02, .16)
# ================= 2. customers only =================
a = a0('s_dogopen'); knk(a - .02, 2, .20); X.add(creak(.5, 240, 300), A('a1', 'dog') - .1, .07); tune(a + .05, a0('s_doglook') - .05, .7); a, b = at('s_doglook'); X.add(tick(900), a + .15, .04); X.add(tick(900), a + 1.0, .04); w = A('a1', 'lawn'); X.add(whoosh(.18), w - .3, .07); X.add(boing(150, .5), S1('a1') + .05, .08)
a, b = at('s_dignity'); [M.add(strs(f, 1.7), a + .05, .035) for f in nt('D3 A3 D4 Fs4')]; w = A('a2', 'have') - .1; pop_(w, 300, .12); X.add(slosh(.7), w + .05, .08)
a = a0('s_code'); room_(a, a1('s_yesterday'), .014); crowd_(a, a1('s_yesterday'), .010, 9); tune(a, a1('s_receipt') - .05, .7); X.add(paper(.25), a0('s_receipt'), .10); X.add(kaching(), a0('s_buycoffee') + .15, .07); X.add(gulps(4, .22), A('a3', 'drink') + .02, .13); a, b = at('s_typecode'); [X.add(blip(900 + 90 * i, .06), a + .02 + .11 * i, .07) for i in range(4)]; a, b = at('s_yesterday'); X.add(buzz()[:int(.4 * SR)], a + .04, .10); low2(S1('a4') + .03)
a, b = at('s_g72'); hit(a, 110.0, .10, .14); X.add(slosh(1.2), a, .10); day(a0('s_togas'), a1('s_togas'), .008, 3); tune(a0('s_togas'), a0('s_brenda') - .10, .9); feet(a0('s_togas'), a1('s_togas'), 7, .12)
a = a0('s_shopbath'); room_(a, a1('s_touch'), .014); bed(mains(a1('s_touch') - a, 60.0, .4), a, .010); X.add(ding(N['A5']), a + .02, .06); X.add(ding(N['F5']), a + .22, .06); a, b = at('s_brenda'); X.add(chomp(), a + .3, .06); X.add(chomp(), S1('b1') + .35, .07); X.add(tick(1000), a1('s_customers') - .12, .05)
tune(a0('s_okay'), a0('s_finish') - .05, .8); w = A('a6', "it's", 2) - .05; hit(w + .22, 92.5, .12, .20); X.add(slide_whistle(300, 900, .3), w - .05, .04); X.add(bigbaby(.5), w + .75, .05); a, b = at('s_finish'); thud(a + .02, .24); X.add(chomp(), S1('b2') + .05, .06); M.add(bassoon(N['D3'], .2), S1('a7') + .02, .12); X.add(stamp_(), a0('s_policy') + .04, .16); low2(S1('b3') + .02, .13)
a = a0('s_drinkblue'); X.add(slurp(1.8), a + .1, .13); X.add(slurp(1.6), a0('s_nature') + .3, .09); tune(a, a1('s_nature') - .05, .55, ((fl, .05), (pz, .10)), drums=0); day(a0('s_nature'), a1('s_nature'), .03, 7); a, b = at('s_g78'); w = A('g4', 'what', 2); hit(w - .05, 73.4, .15, .26); X.add(slosh(1.0), w, .10)
a, b = at('s_pumpkin'); X.add(slide_whistle(300, 620, .5), a + .02, .05); X.add(slosh(.9), a + .3, .12); tune(a + .4, b, .8); a, b = at('s_customersee'); [X.add(tick(1200 if i % 2 else 1000), a + .2 + .5 * i, .04) for i in range(8)]; X.add(smallcough(), S1('a9') + .12, .08, -.5)
a, b = at('s_slam'); thud(a + .42, .34); cheer(a + .5, .8, .04); tune(a + .5, a0('s_goat0') - .55, .8); pop_(A('a10', 'wood'), 300, .10); X.add(hubcap(1.0), A('a10', 'hubcap'), .07)
w = A('a11', 'goat') - .16; X.add(doorslam(.4), w, .16); X.add(hooves(.4, 300), w + .1, .14); M.add(orch_hit(73.4, .5), w, .16); X.add(maa(.45, 300), S1('a11') + .02, .12)
a, b = at('s_staregoat'); M.add(pad(nt('D3 A3 D4'), b - a, .4, .3, 900), a, .07); flashs('s_voicehead'); a, b = at('s_touch'); X.add(heartbeat(1.0), a + .1, .16); X.add(heartbeat(1.0), a + .9, .18); X.add(toy_squeak(), A('a12', 'goat', 2) - .06, .10)
a, b = at('s_scream'); hit(a, 73.4, .16, .3); X.add(maa(1.6, 470), A('a13', 'screams', end=True) - .10, .42); a, b = at('s_window'); X.add(dishes(1.0, 40), a + .12, .34); X.add(crunch(.3), a + .12, .26); CH_ = dict(leads=((rd, .12), (bs, .14), (vb, .06)), beat=.128, semi=3, drums=2); tune(a + .2, a0('s_corner') - .05, 1.0, **CH_)
a, b = at('s_carwash'); water_(a, b, .10); bed(motor(b - a, 50, 60), a, .05); a, b = at('s_beautiful'); X.add(shimmer(nt('D5 Fs5 A5 D6')), a, .12); a, b = at('s_chase'); feet(a, b, 8, .13, 4); X.add(hooves(b - a, 430), a, .10); X.add(maa(.7, 420), a + 2.6, .10, .4); a, b = at('s_barber'); X.add(hooves(b - a, 430), a, .09); [X.add(snip(), a + .5 + .10 * i, .12) for i in range(8)]; a, b = at('s_wedding'); [M.add(strs(f, .8), a, .05) for f in nt('D4 Fs4 A4')]; X.add(hooves(b - a, 430), a, .09); a, b = at('s_bouquet'); w = A('a14', 'bouquet') - .05; X.add(whoosh(.3), w - .3, .08); X.add(pop(500), w, .12); cheer(w + .05, .8, .07, 5)
a, b = at('s_corner'); X.add(brakes(.6), a, .07); [M.add(tuba(f, .30), a + .2 + .42 * i, .20) for i, f in enumerate((36.7 * 2, 77.8, 73.4, 69.3, 65.4, 73.4, 69.3))]; X.add(panting(1.2), a + .5, .07)
a, b = at('s_ateit'); X.add(chomp(), a - .02, .08); low2(S1('t1') + .10, .15); a, b = at('s_talks'); X.add(crickets(1.3, 4, 3), a + .02, .03); X.add(maa(.3, 280), S1('t2') + .10, .09)
# ================= 3. water day =================
a, b = at('s_any'); [(X.add(whoosh(.12), A('c1', 'any', i) - .06, .08), X.add(buzz()[:int(.15 * SR)], A('c1', 'any', i) + .28, .06)) for i in (1, 2, 3)]; tune(a0('s_any'), a0('s_banner') + .1, .9)
a = a0('s_banner'); day(a, a1('s_banner'), .010, 6); w = A('c1', 'happy'); [M.add(strs(f, 1.6), w - .05, .06) for f in nt('D4 Fs4 A4 D5')]; X.add(partyhorn(.8, 293.7), w, .07); water_(a0('s_town'), a1('s_nine'), .10); crowd_(a0('s_town'), a1('s_drip'), .022, 4); water_(a0('s_wtruck'), a1('s_wtruck'), .18, 5); X.add(boom(.8, 50), a0('s_wtruck') + .2, .14); tune(a0('s_town'), a0('s_choir') - .02, .8)
CHO = [nt('D4 F4 A4 D5'), nt('D4 G4 B4 D5'), nt('E4 G4 Cs5 E5'), nt('D4 F4 A4 D5')]; a, b = at('s_choir'); [voices(CHO[i % 4], a + .02 + .385 * i, .30, .055) for i in range(int((a1('s_drip') - a - .1) / .385))]; [X.add(plip(900 + 120 * (i % 3)), a + .02 + .385 * i, .10) for i in range(int((a1('s_drip') - a) / .385))]
a, b = at('s_g86'); X.add(slosh(1.0), a, .12); w = A('g5', 'who', 2); hit(w - .05, 65.4, .18, .32)
a, b = at('s_hose'); water_(a, b, .16, 7); X.add(laughter([.0, .4, .8], 'him') if 0 else whine(.4, 900), a + .4, .02); a, b = at('s_melon'); thud(a + .32, .26); X.add(boing(130, .4), a + .34, .07); tune(a0('s_hose'), b, .7)
a, b = at('s_oldlady'); w = A('c3', 'pours') - .3; X.add(bubbling(2.3, 60, 420, 1500, 3), w, .16); X.add(filt(white(2.3), [900, 3800], 'band') * adsr(2.3, .2, .3), w, .06); M.add(pad(nt('D3 A3 Gs4'), b - a, .8, .4, 900), a, .05); a, b = at('s_noreason'); M.add(orch_hit(69.3, .5), a, .12); X.add(plip(1300), S1('c4') + .10, .16); X.add(plip(980), S1('c4') + .42, .12)
a, b = at('s_walk'); D_ = dict(leads=((rd, .11), (bs, .15), (vb, .06), (fl, .05)), beat=.150, semi=2, drums=2); tune(a, a0('s_remix'), 1.05, **D_); feet(a, a1('s_dance3'), 6, .08); feet(a0('s_sixty'), a1('s_sixty'), 6.6, .16, 4, 6); [X.add(clap(), a0('s_dance3') + .30 * i, .10) for i in range(int((a1('s_sixty') - a0('s_dance3')) / .30))]
a, b = at('s_name'); X.add(partyhorn(.5, 293.7), a + .02, .08); a, b = at('s_remix'); X.add(rewind(vibes(587.0, .6), .25), a, .10); e = .125
for i in range(int((b - a - .05) / e)):
    t = a + .1 + i * e
    if i % 4 == 0: M.add(drum(56, .16), t, .30)
    if i % 4 == 2: M.add(clap(), t, .12); M.add(brush(.05), t, .08)
    if i % 2: M.add(fm(73.4 * (1, 1, 1.19, .94)[i // 4 % 4], .12, 3.0), t, .16)
    f = [q for q, d in TH for _ in range(int(d))][i % 32]; f and M.add(fm(f * 2, .11, 1.6, 2.0), t, .08, .3)
X.add(maa(.25, 330), a + .9, .10); X.add(maa(.25, 390), a + 1.15, .10); a, b = at('s_cooked'); X.add(sizzle(b - a), a, .14); M.add(bassoon(N['D2'], .5), S1('c5') + .02, .16)
a, b = at('s_seeit'); X.add(filt(white(3.0), [100, 500], 'band') * adsr(3.0, 1, .6), a, .03); w = A('c6', 'door') - .05; M.add(vb(N['D4'], 1.4), w, .10); w = A('c6', 'over') - .05; X.add(neonhum(2.5), w, .05); [M.add(strs(f, 3.4), A('c6', 'and', 2), .05) for f in nt('D3 A3 D4 Fs4 A4')]; voices(nt('D4 Fs4 A4 D5'), A('c6', 'restroom') - .1, 1.8, .05); X.add(shimmer(nt('D5 Fs5 A5 D6')), A('c6', 'restroom'), .07)
a, b = at('s_crying'); X.add(sniff(3), a + .1, .07); tune(a, a0('s_kick'), .7, drums=0); w = A('c7', 'open') - .05; X.add(doorslam(.8), w, .40); X.add(crunch(.25), w, .16); feet(w + .3, w + 1.0, 8, .10); room_(a0('s_dark'), a1('s_dark'), .02); X.add(zipper(.3) if 0 else rub(.25), A('c7', 'belt') - .05, .06); X.add(plip(700), a0('s_dark') + 2.3, .05); w = a0('s_lightson'); [X.add(lampclick(), w + .10 * i, .24, (-.6, 0, .6)[i % 3]) for i in range(3)]; X.add(smallcough(), a0('s_dark') + 2.0, .05, .5)
# ================= 4. the grand prize =================
def show(a, b, g=1.0, beat=.150):
    F = notes('D4:1 Fs4:1 A4:1 D5:2 A4:1 B4:1 A4:1 G4:1 B4:1 D5:1 G5:2 Fs5:1 E5:1 D5:1 A4:1 D5:1 Fs5:1 A5:2 G5:1 Fs5:1 E5:1 D5:2 Cs5:1 E5:1 D5:3 -:1'); seq(M, a, b, F, beat, lambda f, d: reed(f, max(.1, d * .9)), .10 * g, .2); seq(M, a, b, sh(F, .5), beat, tb, .12 * g, -.2); seq(M, a, b, notes('D2:2 A2:2 D2:2 A2:2 G2:2 D3:2 G2:2 D3:2 D2:2 A2:2 A2:2 E2:2 A2:2 E2:2 D2:2 A2:2'), beat, tb, .18 * g); j = 0
    while a + j * beat < b - .05: M.add(gated(.07) if j % 4 == 2 else brush(.05), a + j * beat, (.09 if j % 4 == 2 else .04) * g, .1); (j % 4 == 0) and M.add(drum(70, .18), a + j * beat, .14 * g); j += 1
w = A('h1', 'rest') - .05; crowd_(a0('s_lightson'), a1('s_heated'), .020, 8); hit(w, 73.4, .16, .24); cheer(S1('h1') + .02, 1.4, .13); show(S1('h1') + .05, a0('s_teeth') - .02, .9); a, b = at('s_teeth'); X.add(ding(N['A6']), A('d1', 'way') + .1, .10); X.add(ding(N['D7']) if 'D7' in N else ding(2349.0), A('d1', 'way') + .25, .08)
a = a0('s_question'); M.add(gated(.2), a, .0); [M.add(drum(80, .1), a + .06 * i, .05 + .03 * (i % 2)) for i in range(int((A('h2', 'what') - .1 - a) / .06))]; hit(A('h2', 'what') - .05, 98.0, .12, .16); a, b = at('s_number'); [M.add(vibes(f, .5), S1('h2') + .05 + .12 * i, .07) for i, f in enumerate((587.3, 622.3, 659.3))]
a, b = at('s_shitq'); [X.add(tick(1500 if i % 2 else 1200), a + .1 + .25 * i, .07) for i in range(int((a0('s_oh') - a) / .25))]; w = A('d2', 'oh'); X.add(ding(N['D6']), w - .04, .10); flashs('s_remember41'); a, b = at('s_chipstill'); X.add(clunk(300, .4), a + .35, .10); [X.add(tick(1000), a0('s_twenty') + .5 * i, .05) for i in range(9)]; M.add(pad(nt('D2 A2 Gs3'), S1('h3') - a, 1.0, .1, 700), a, .07)
w = A('d4', 'explodes') - .1; hit(w, 73.4, .24, .55); X.add(firework(2, far=.2), w, .30); cheer(w + .1, 2.6, .18); show(w + .2, a0('s_toilet1') - .3, .9, .128)
for i in (2, 3): w = A('d4', 'explodes', i) - .1; X.add(boom(1.0, 50), w, .40); X.add(firework(3 + i, far=.3), w, .20)
w = A('d4', 'explodes', 4) - .1; X.add(boom(1.0, 45), w, .42); X.add(poof(.6), w, .2); X.add(smallcough(), w + .85, .14); a, b = at('s_curtain'); w = A('d4', 'curtain'); X.add(rub(1.0, 300, 2200), w, .07); [M.add(drum(80, .1), w - .3 + .055 * i, .03 + .05 * i / 30) for i in range(30)]
a, b = at('s_toilet1'); hit(a, 73.4, .20, .36); cheer(S1('h4'), 1.5, .16, 4); [M.add(strs(f, 1.4), a + .05, .06) for f in nt('D4 Fs4 A4 D5 Fs5')]; X.add(shimmer(nt('D5 Fs5 A5 D6')), a + .3, .10); a, b = at('s_heated'); show(a, a1('s_didit'), .8, .128); cheer(a0('s_didit'), 1.4, .15, 6); a, b = at('s_g94'); hit(a, 110.0, .14, .24); tune(a, S1('g6'), 1.0)
a, b = at('s_sit'); crowd_(a, A('d6', 'stops'), .02, 9); show(a, A('d6', 'music') + .15, .6, .128); w = A('d6', 'stops'); X.add(tape_stop(reed(587.3, .5), .5), w - .10, .09); X.add(creak(.5, 220, 240), a + .5, .05); a, b = at('s_lean'); X.add(woodcreak(1.0), A('d6', 'lean') - .1, .12); X.add(woodcreak(.9), A('d6', 'lean') + .2, .09, .6)
a, b = at('s_shy'); M.add(bassoon(N['A2'], .25), S1('d6') + .06, .13); M.add(bassoon(N['F2'], .5), S1('d6') + .32, .13); room_(a0('s_lean'), a1('s_pressure'), .010); X.add(squeaky(.22, 900), a0('s_cant') + .05, .05); X.add(smallcough(), S1('g7') + .16, .10, -.7)
a, b = at('s_relax'); tune(a, b - .2, .4, ((pz, .11),), drums=0); a, b = at('s_eyesclosed'); w = A('d7', 'close') - .1; [X.add(blip(300 + 40 * i, .04), w + .012 * i, .03) for i in range(12)]; M.add(vb(N['D4'], 1.2), w + .1, .05); a, b = at('s_listening'); w = A('d7', 'listening') - .3; X.add(slide_whistle(400, 900, .4), w, .06); X.add(rub(.4, 200, 900), w, .10); X.add(heartbeat(1.0), a0('s_pressure') + .2, .12); X.add(heartbeat(1.0), a0('s_pressure') + 1.9, .12); X.add(whine(.5, 640), S1('h5') + .08, .06)
# ================= 5. the quietest place =================
a, b = at('s_news'); [M.add(strs(f, .22), a + .02 + .17 * i, .07) for i, f in enumerate(nt('D4 D4 A4 D4 F4 D4 A4'))]; M.add(orch_hit(73.4, .5), a + 1.2, .10); [X.add(tick(1900), a + .1 + .085 * i, .018) for i in range(int((b - a) / .085))]
a, b = at('s_country'); crowd_(a, b, .05, 10); X.add(shouting('gl28', 1.8, seed=9), a + .2, .10); [M.add(drum(72, .2), a + .1 + .36 * i, .16) for i in range(6)]; tune(a, a1('s_tshirts'), .8, drums=2); a, b = at('s_candles'); voices(nt('D4 F4 A4'), a, .9, .06); a, b = at('s_docu'); M.add(tuba(36.7, 1.2), a, .24); M.add(strs(N['D3'], 1.4), a + .02, .08); M.add(strs(N['Ds3'], .9), a + .7, .05)
a, b = at('s_drive'); bed(motor(b - a, 30, 34), a, .06); day(a, b, .010, 11); tune(a, b, .75, ((bs, .13), (fl, .06)), 2, .19, drums=1); a, b = at('s_field'); day(a, b, .016, 12); a, b = at('s_tree'); X.add(woodcreak(.8), A('e3', 'turn') - .1, .16); X.add(leaves(.8), A('e3', 'turn') - .05, .06); day(a, b, .012, 13)
a, b = at('s_airstop'); w = A('e4', 'stop') - .1; bed(motor(max(.3, w - a), 90, 100), a, .09); X.add(brakes(.5), w - .10, .10); a, b = at('s_highway'); w = A('e4', 'stop', 2) - .1; bed(motor(max(.3, w - a), 40, 46), a, .09); X.add(squeal(.5), w - .15, .10); X.add(honk(420, .12), w + .15, .05); a, b = at('s_crickets'); w = A('e4', 'crickets') - .15; X.add(crickets(max(.4, w - a), 4, 3), a, .07); X.add(shh25(.6), w, .08)
a, b = at('s_three'); X.add(tick(900), a + .05, .10); X.add(tick(700), a + .5, .14); a, b = at('s_shhall'); w = A('e4', 'shut') - .08; crowd_(a, w, .10, 12); bed(babble('gl28', max(.6, w - a)), a, .10); X.add(gasp(.3), w, .05)
# ---- nothing at all: s_foryou, s_silence ----
a, b = at('s_working'); M.add(reverb(epiano(N['D4'], 2.4), 1.6, .5, 3600, .4), a + .5, .05); M.add(reverb(epiano(N['Fs4'], 2.4), 1.6, .5, 3600, .4), a0('s_breathe') + .2, .05); X.add(breath_out(1.2), a0('s_breathe') + .35, .10); a, b = at('s_happening'); [M.add(strs(f, b - a - .15), a + .05, .022) for f in nt('D4 Fs4 A4')]
a, b = at('s_kevin'); X.add(whoosh(.2), a - .02, .12); X.add(rewind(epiano(587.0, .5), .2), a - .02, .07); X.add(reverb(tick(400), 1.5, .5, 3000, .5), S1('kv1') + .2, .02); low2(S1('e6') + .06, .17); a, b = at('s_g98'); hit(a, 65.4, .16, .28); X.add(slosh(1.2), a, .10); X.add(stamp_(), A('g8', 'closed') - .02, .18); X.add(clank(200, .5), A('g8', 'closed', 2), .10)
a = a0('s_rain'); X.add(thunder(2.6, far=.5), a, .16); bed(rainfall(a0('s_umbflash') - a, 21, False), a, .10); flashs('s_umbflash'); a = a0('s_didnt'); bed(rainfall(a0('s_idiotdoor') - a, 22, False), a, .12); a, b = at('s_idiotdoor'); room_(a, b, .012); seq(M, a + .15, b - .1, MJ, .20, lambda f, d: filt(whistle(f * 2, max(.12, d)), 1300, 'low'), .06)
a = a0('s_fillingup'); bed(rainfall(a1('s_runf') - a, 23, False), a, .11); w = A('e8', 'filling') - .1; X.add(bubbling(1.4, 40, 420, 1300, 5), w, .10); a = a0('s_gohome'); feet(a, a1('s_gohome'), 3, .05, 5, 5)
SL = notes('D4:2 F4:1 E4:1 D4:2 A3:2 G4:2 As4:1 A4:1 G4:2 D4:2 F4:2 A4:2 G4:1 E4:1 Cs4:2 D4:4'); a = a0('s_twoofus'); seq(M, a + .3, a0('s_hand') - .1, SL, .44, lambda f, d: reverb(epiano(f, max(1.2, d * 2)), 1.6, .5, 3600, .4), .10); [M.add(epiano(N[k], 3.0), a + .3 + 3.52 * i, .07) for i, k in enumerate(('D2', 'G2', 'F2', 'A2'))]
a, b = at('s_hand'); [M.add(strs(f, b - a + .4), a + .2, .045) for f in nt('D3 A3 D4 Fs4')]; M.add(reverb(epiano(N['Fs4'], 2.6), 1.6, .5, 3600, .4), a + .5, .10); a, b = at('s_run'); X.add(heartbeat(1.0), a + .55, .14); hit(A('g10', 'run') - .05, 73.4, .18, .34)
# ================= 6. not a toilet =================
a = a0('s_runf'); tune(a, a0('s_sdoor') - .02, 1.1, beat=.118, drums=2); feet(a, a0('s_sdoor'), 9, .14, 5); a = a0('s_uphill'); bed(rainfall(a1('s_notsay') - a, 24, False), a, .06); X.add(thunder(2.0, far=.7), a, .08); a, b = at('s_sdoor'); M.add(pad(nt('D2 A2 D3 F3'), b - a, .4, .3, 800), a, .10); [X.add(clank(150, .5), A('f1', w_, i) - .05, .12) for w_, i in (('top', 1), ('no', 1))]; a, b = at('s_notsay'); X.add(ding(N['D6']), S1('f1') + .02, .06)
a = a0('s_hallin'); X.add(liftdoor(.6), a - .15, .20); lb = lift_hum(a1('s_outside') - a); bed(lb, a, .012); [X.add(reverb(footfall(np.random.default_rng(i)), 1.8, .6, 3600, .6), a + .2 + .36 * i, .10) for i in range(8)]; a, b = at('s_nobodyh'); X.add(reverb(plip(900), 1.8, .6, 3600, .6), a + .5, .05); a, b = at('s_potty'); voices(nt('D4 Fs4 A4 D5 Fs5'), a + .1, b - a - .1, .06); X.add(shimmer(nt('D5 Fs5 A5 D6')), a + .2, .08)
a, b = at('s_getin'); w = A('f3', 'lock'); X.add(creak(.4, 200, 260), a + .1, .06); X.add(clunk(200, .5), w + .22, .24); X.add(click(), w + .42, .18); a, b = at('s_nochoir'); w = A('f3', 'choir'); voices(nt('D4 A4'), w - .45, .35, .03); [M.add(strs(f, 1.0), S1('f3') - 1.9, .03) for f in nt('D4 Fs4 A4')]; a, b = at('s_speaker'); X.add(whine(.35, 1500), a + .05, .05); X.add(buzz()[:int(.10 * SR)], S0('p1') - .14, .05)
low2(S1('p1') + .05, .15); a, b = at('s_hasdoor'); [pop_(A('f4', q) - .05, 380 + 80 * i, .13) for i, q in enumerate(('door', 'seat', 'hole'))]; room_(a0('s_prof1'), a1('s_prof1'), .02); a, b = at('s_tm'); M.add(orch_hit(69.3, .5), S1('p2') - 6.2 if False else A('p2', 'machine', end=True), .08); X.add(kaching(), A('p2', 'eleven') + .5, .10); a, b = at('s_outside'); X.add(squeak(.4, 700), a + .6, .04); M.add(bassoon(N['D2'], .4), S1('p2') + .04, .14)
a, b = at('s_dontgive'); tune(a, b, .8); a, b = at('s_whatever'); bed(hotelalarm(b - a), a, .05); a, b = at('s_flush'); w = A('f6', 'flush') + .15; X.add(clunk(160, .6), w, .28); a, b = at('s_warp'); X.add(maelstrom(1.9), a - .25, .30); X.add(sweep(120, 900, 1.2) * adsr(1.2, .1, .3), a, .07); X.add(sonic(), a, .22)
OLD = notes('D4:2 A4:2 G4:1 A4:1 F4:2 G4:2 E4:1 D4:1 E4:2 A3:2'); a, b = at('s_knight'); day(a, b, .010, 15); X.add(poof(.5), a, .14); seq(M, a + .25, b - .1, OLD, .19, lambda f, d: flute(f * 2, max(.16, d)), .08); seq(M, a + .25, b - .1, notes('D3:4 A2:4'), .19, lambda f, d: strs(f, d), .06); [X.add(clank(520 + 60 * (i % 3), .25), a + .4 + .30 * i, .09) for i in range(int((b - a - .5) / .30))]
EG = notes('D4:1 Ds4:1 Fs4:2 Ds4:1 D4:1 A3:2 As3:1 D4:1 Ds4:2 D4:4'); a = a0('s_pyramid'); b = a1('s_pharaoh'); X.add(poof(.5), a, .14); seq(M, a + .15, b - .05, EG, .17, rd, .11); [M.add(drum(80 if i % 3 else 60, .2), a + .15 + .17 * i, .13 if i % 3 == 0 else .06) for i in range(int((b - a - .2) / .17)) if i % 3 != 1]; X.add(stamp_(), A('f8', 'not') - .02, .22); a, b = at('s_dino'); X.add(poof(.5), a, .14); X.add(roar(1.0), a + .25, .16); bed(peepers(a1('s_reach') - a, 3), a, .02); a, b = at('s_reach'); [X.add(squeaky(.12, 1100 + 120 * (i % 2)), a + .3 + .22 * i, .05) for i in range(5)]; X.add(whine(.5, 260), b - .55, .10)
a, b = at('s_g104'); hit(a, 65.4, .20, .36); bed(maelstrom(b - a), a, .07); a, b = at('s_scream'); bed(maelstrom(b - a), a, .06); tune(a, b, 1.0, drums=2); X.add(rattle_ := chain(1.2, 4, 26), a + .6, .06); a, b = at('s_oneplace'); [M.add(strs(f, b - a), a, .045) for f in nt('D3 A3 D4 F4')]; X.add(sniff(3), a + .4, .06)
a, b = at('s_ding'); w = A('f11', 'ding') - .02; room_(a, b, .012); X.add(ding(N['D6']), w, .20); X.add(whoosh(.5), w + .55, .14)
# ================= 7. four minutes past nine =================
a = a0('s_quiet'); room_(a, a0('s_dam') - .02, .008); [X.add(tick(1100 if i % 2 else 950), a + .4 + 1.0 * i, .035) for i in range(int((a0('s_dam') - a - .4)))]; X.add(reverb(plip(1000), 1.4, .4, 4000, .4), a + 1.1, .08); a, b = at('s_youknow'); M.add(vb(N['D4'], 1.2), S1('k1') + .05, .07); a, b = at('s_yourbath'); [M.add(strs(f, 2.2), A('k2', 'own') - .05, .05) for f in nt('D3 A3 D4 Fs4 A4')]; X.add(ding(N['D6']), A('k2', 'four') - .05, .05); M.add(vb(N['Fs4'], 1.2), A('k2', 'morning') + .1, .06)
a, b = at('s_lockdoor'); X.add(clunk(260, .4), A('k3', 'door') + .1, .20); X.add(creak(.3, 260, 280), a0('s_sitdown') + .3, .05); [M.add(drum(80, .1), R0 - 1.0 + .06 * i, .01 + .005 * i) for i in range(16)]
hit(R0, 73.4, .26, .6); water_(R0, R0 + 3.0, .30, 9); bed(roar(3.0, 2), R0, .05); ALL = notes('D5:3 E5:1 Fs5:4 G5:2 Fs5:2 E5:4 D5:3 Cs5:1 D5:4'); [seq(M, R0 + .05, R0 + 3.2, ns, .155, v, g_) for ns, v, g_ in ((ALL, strs, .10), (sh(ALL, .5), rd, .08), (sh(ALL, .25), tb, .16))]; voices(nt('D4 Fs4 A4 D5 Fs5'), R0 + .1, 1.4, .10); voices(nt('E4 G4 A4 Cs5 E5'), R0 + 1.5, .8, .09); voices(nt('D4 Fs4 A4 D5'), R0 + 2.3, 1.3, .09); cheer(R0 + 1.85, 1.6, .18, 11); X.add(firework(5, far=.3), R0 + .9, .16); X.add(maa(.6, 420), R0 + 2.0, .10, -.6)
a = a0('s_colors'); X.add(breath_out(1.1), a - .1, .10); a = A('g12', 'oh', 2); [M.add(mbox(f, 1.2), a + .12 * i, .08) for i, f in enumerate(nt('D5 Fs5 A5 D6 Fs5 A5'))]; BL = sh(MJ, 1); seq(M, S1('g12') + .1, A('k4', 'knocks') - .45, BL, .24, strs, .055); seq(M, S1('g12') + .1, A('k4', 'knocks') - .45, LO, .24, pz, .10); X.add(brassbell(), a0('s_married') + .1, .05)
w = A('k4', 'knocks') - .02; knk(w, 3, .42); knk(a0('s_doorin') + .02, 3, .34); a = a0('s_knocks'); room_(a, a1('s_didnthelp'), .008); a, b = at('s_voice'); M.add(pad(nt('D3 Gs3 D4'), b - a + 1, .3, .5, 900), a, .06); a, b = at('s_itsyou'); knk(a + .1, 3, .22); hit(A('k5', "it's") - .05, 73.4, .10, .16); tune(a + .2, a1('s_noidea'), .7, drums=0, beat=.215, semi=0)
a, b = at('s_couldopen'); M.add(pad(nt('D3 A3 D4 Fs4'), b - a, .5, .1, 1000), a, .07); X.add(maa(.45, 470), a0('s_rgoat'), .34); a, b = at('s_rrain'); bed(rainfall(max(.4, b - a), 21, False), a, .14); a, b = at('s_rday'); X.add(maelstrom(max(.6, b - a)), a, .10); a, b = at('s_juststarted'); X.add(plip(900), a + .3, .10); X.add(plip(1000), a + .9, .10); M.add(bassoon(N['D2'], .4), S1('k6') + .06, .14)
for k in ('x1', 'x2', 'x3', 'x4', 'x5'): M.add(pizz(N[{'x1': 'D3', 'x2': 'F3', 'x3': 'A3', 'x4': 'As3', 'x5': 'D4'}[k]], .6), S1(k) + .05, .13)
tune(a0('s_monster'), S0('x3') - .1, .6, drums=0, beat=.215, semi=0); a, b = at('s_outyell'); knk(a + .1, 5, .16, .14); a, b = at('s_mirror'); M.add(reverb(epiano(N['D4'], 2.4), 1.6, .5, 3600, .4), a + .4, .06); M.add(reverb(epiano(N['F4'], 2.4), 1.6, .5, 3600, .4), S1('x6') + .05, .07)
a, b = at('s_heleaves'); feet(a, a + 1.4, 4.4, .06); X.add(doorslam(.7), A('k10', 'slams') + .02, .34); a, b = at('s_over'); seq(M, a, b - .1, BL, .26, strs, .05); a, b = at('s_curtainmoves'); w = A('k10', 'curtain') - .1; X.add(rings(.4, 10), w, .09); X.add(rub(.4, 400, 2600), w, .07); M.add(strs(N['Gs4'], 1.2), w, .035); a, b = at('s_dude'); X.add(rings(.32, 12), a + .04, .16); X.add(rub(.3, 400, 2600), a + .04, .10); hit(a + .28, 69.3, .10, .14); M.add(bassoon(N['D2'], .4), S1('w1') + .06, .14)
a, b = at('s_nineteen'); X.add(rings(.4, 14), a + .05, .16); M.add(orch_hit(73.4, .6), a + .3, .16); w = A('k11', 'umbrella') - .25; [X.add(flaps(3, .05, 700), w + .035 * i, .10, -.6 + .13 * i) for i in range(9)]; X.add(poof(.4), w, .16); a, b = at('s_didnthelp'); [X.add(plip(800 + 90 * (i % 5)), a + .11 * i, .07, .5 * math.sin(i)) for i in range(16)]; low2(S1('k11') + .08, .16)
a, b = at('s_garys'); hit(a, 65.4, .22, .45); tune(a, b, 1.1, beat=.118, semi=8, drums=2); [X.add(slosh(1.0, i + 1), a + .1 * i, .06) for i in range(5)]
gx, sr_ = None, SR
for i, d in enumerate((.035, .08, .13, .02)):                      # nineteen of them yell, not one
    y, sr = sf.read(E.L['g13'].wav); y = resample_poly(y, SR, sr); y = shout(resample_poly(y, 100, (94, 108, 116, 88)[i])); X.add(y, S0('g13') + d, .13, (-.7, .6, .3, -.4)[i])
a, b = at('s_lastdoor'); X.add(tap(180), a + .02, .08); room_(a, b, .012); w = S1('x7') + .25; tune(w, TOT - .02, .95, ((pz, .13), (vb, .05)), 0, .215, drums=0); feet(w, TOT, 3.2, .06)
if __name__ == '__main__':
    mixdown_long(E, 'gl28', V, M, X, B, music=.74, fx=1.25, bed=2.6)
