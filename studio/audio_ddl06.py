"""Sound for DL06. A tune like a meeting: a fiddle asks (two bars), and everybody answers (two bars of an old pump organ that always says the same yes). It is in C.
One low bowed note, an A, does not belong to that yes. It is Hanrahan, and it stays when the others have stopped. After the boilers burst the same tune stands on that note, in A minor, and nothing had to be changed in it.
At the very end one hand goes up with the low A alone; every hand that follows adds a note, and together they are A major."""
from dd_sound import *
import math, sound as SND, ddl06 as E
from ddl06_base import A, S0, S1, HIT, BOOM
TOT = E.TOTAL
class PeakMix(LongMix):
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = LongMix(TOT), PeakMix(TOT), PeakMix(TOT), PeakMix(TOT)
for w, room_ in (('winner', (.5, .08, 4400, .05)), ('official', (.6, .10, 4600, .06)), ('director', (.5, .08, 4600, .05)), ('witness', (.4, .06, 4200, .05))): GAIN[w] = 1.0; SND.ROOM[w] = room_
put_voices(E, V); ST = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}
at = lambda k: ST[k]; a0 = lambda k: ST[k][0]; a1 = lambda k: ST[k][1]; nt = lambda s: [N[k] for k in s.split()]
# ---- instruments ----
_c = {}
def memo(name, f, d, make):
    k = (name, round(f, 1), round(d, 2))
    if k not in _c: _c[k] = make()
    return _c[k]
def fiddle(f, d):
    """A country fiddle: a bow that bites, and a little shake once it has settled."""
    def mk():
        q = d + .06; t = T(q); r = np.random.default_rng(int(f)); vib = 1 + .006 * np.sin(2 * np.pi * 5.6 * t) * np.clip((t - .12) / .2, 0, 1) - .02 * np.exp(-t / .025); ph = 2 * np.pi * np.cumsum(f * vib) / SR; x = sum(np.sin(k * ph) / k ** .95 * (k * f < 9000) for k in range(1, 20)); x = x + r.normal(0, 1, len(t)) * (.10 + .5 * np.exp(-t / .03)); y = reson(x, 460, 160) * .8 + reson(x, 1150, 320) * .8 + reson(x, 2600, 700) * .5 + .22 * x; return filt(y, 5600) * adsr(q, .025, .07)
    return memo('fi', f, max(.10, d), mk)
def organ(f, d):
    """One reed of a pump organ in a meeting house."""
    def mk(): q = d + .10; t = T(q); x = sum(np.sin(2 * np.pi * f * m * k * t + k * m) * a / k ** .8 for m, a in ((1, 1), (1.004, .7), (2.0, .35)) for k in range(1, 9) if f * m * k < 6000); return filt(np.tanh(x * .5), 2300) * adsr(q, .05, .12) * (1 + .05 * np.sin(2 * np.pi * 4.4 * t))
    return memo('or', f, max(.14, d), mk)
def bow(f, d): q = d; t = T(q); ph = 2 * np.pi * np.cumsum(f * (1 + .003 * np.sin(2 * np.pi * 4.6 * t))) / SR; r = np.random.default_rng(3); return filt(sum(np.sin(k * ph) / k ** .9 for k in range(1, 14)) + .25 * r.normal(0, 1, len(t)), 900) * adsr(q, min(.35, q * .3), min(.6, q * .4))      # a double bass, bowed
def banjo(f, d): return memo('ba', f, max(.3, d), lambda: filt(string(f, max(.3, d), .95, .975), 5200))
def gtr(f, d): return memo('gt', f, max(.5, d), lambda: filt(string(f, max(.5, d), .55, .990), 3600))
low = lambda f, d: memo('up', f, max(.3, d), lambda: upright(f, max(.3, d))); pz = lambda f, d: memo('pz', f, max(.4, d), lambda: pizz(f, max(.4, d)))
ASK = [notes('E4:.5 G4:.5 A4:.5 G4:.5 C5:1 A4:.5 G4:.5'), notes('E4:.5 G4:.5 A4:.5 B4:.5 C5:.75 D5:.25 E5:1')]
AYE = {'maj': (('C2', 'G2'), [('C3 G3 C4 E4', 1.5), ('F3 A3 C4 F4', .5), ('C3 G3 C4 E4', 2)], [('F3 A3 C4 F4', 1), ('G3 B3 D4 F4', 1), ('C3 G3 C4 E4', 2)]), 'min': (('A1', 'E2'), [('A2 E3 A3 C4', 1.5), ('D3 F3 A3 D4', .5), ('A2 E3 A3 C4', 2)], [('D3 F3 A3 D4', 1), ('E3 G3 B3 D4', 1), ('A2 E3 A3 C4', 2)])}
def meet(a, b, beat=.34, g=1.0, lead=fiddle, back=organ, comp=gtr, bas=low, mode='maj', bar0=0, up=1.0, aye=1.0):
    """The tune from a to b. Four bars of four: the question, the yes, the question higher, the yes with an end."""
    roots, Y1, Y2 = AYE[mode]; t, k = a, bar0
    while t < b - .05:
        q = k % 4; put = lambda f, w, d, v, gg, p: M.add(v(f, d * beat * .95), t + w * beat, gg * g, p) if t + w * beat < b - .07 else None
        if q in (0, 2):
            w = 0
            for f, d in ASK[q // 2]:
                if lead: put(f * up, w, min(d, max(.1, (b - t) / beat - w)), lead, .115, -.12)
                w += d
        else:
            w = 0
            for ch, d in (Y1 if q == 1 else Y2):
                if back: [put(N[n], w, min(d, max(.1, (b - t) / beat - w)), back, .062 * aye, .10) for n in ch.split()]
                w += d
        if comp: [put(N[n], w, .5, comp, .045, .2) for w in (1, 3) for n in (('E3', 'G3', 'C4') if mode == 'maj' else ('E3', 'A3', 'C4'))]
        if bas: put(N[roots[0]] * (2 if mode == 'min' else 1), 0, 1, bas, .12, 0); put(N[roots[1]], 2, 1, bas, .10, 0)
        t += 4 * beat; k += 1
    return k
def lone(a, b, g=.10, f='A2'): M.add(bow(N[f], b - a), a, g) if b - a > .3 else None       # Hanrahan's note
def yes_(t, g=.085, d=1.3, ch='C3 G3 C4 E4 G4'): [M.add(organ(N[k], d), t, g) for k in ch.split()]; M.add(low(N['C2'], 1.0), t, .13)
def one(ns, t, g=.11, v=gtr, d=1.2, gap=.04): [M.add(v(f, d), t + gap * i, g) for i, f in enumerate(nt(ns))]
def pad_(ns, a, b, g=.10, cut=900): d = b - a; M.add(pad(nt(ns), d, min(.7, d * .4), min(.9, d * .4), cut), a, g) if d > .3 else None
# ---- things ----
def paper_(t, g=.09): X.add(paper(.30), t, g)
def thud(t, g=.22): X.add(thump(70), t, g); X.add(tap(230), t, g * .5)
def hammer(t, g=.42): X.add(reverb(knock(300, .16) * 1.0 + np.pad(thump(110)[:int(.10 * SR)], (0, int(.16 * SR) - int(.10 * SR))) * .7, .7, .16, 4200, .35, 4), t, g)
def room(a, b, g=.016): B.add(filt(white(b - a), [60, 320], 'band') * adsr(b - a, .2, .2), a, g)
def field(a, b, g=.022): c_ = crickets(b - a, 4, 5); B.add(c_.mean(1) if c_.ndim > 1 else c_, a, g); B.add(filt(white(b - a), [150, 700], 'band') * adsr(b - a, .3, .3), a, g * .8)
def people(a, b, g=.06, seed=6): B.add(crowd(b - a, seed), a, g)
def cheer(t, d=2.4, g=.16, seed=3):
    y = roar(d, seed, 40, 1); X.add(reverb(y * adsr(len(y) / SR, .10, d * .5, 1.3), 1.2, .35, 4800, .25, 2), t, g); z = shouting('ddl06', min(d, 2.0), seed); X.add(z.mean(1) if z.ndim > 1 else z, t + .05, g * .5)
def ayes(t, g=.16, seed=3): z = shouting('ddl06', 1.1, seed, words=('Aye!', 'Aye!', 'Yes!', 'Aye!'), n=12, name='ay'); X.add(z.mean(1) if z.ndim > 1 else z, t, g)
def swish(t, n=9, g=.05): [X.add(whoosh(.22), t + .045 * i, g, .7 * math.sin(i * 2.3)) for i in range(n)]
def chug(a, b, r0=4.0, r1=None, g=.12, cut=2400, pan=0):
    """A steam engine: four puffs to a turn of the wheels, the first one the loudest."""
    d = b - a; r1 = r1 or r0; t, i = 0.0, 0
    while t < d - .03:
        r = lerp_(r0, r1, t / d); L_ = min(.30, .9 / r); p = filt(white(L_), [140, cut], 'band') * np.exp(-T(L_) / (L_ * .34)) * np.clip(T(L_) / .008, 0, 1) + .5 * filt(white(L_), [60, 200], 'band') * np.exp(-T(L_) / .05); X.add(p, a + t, g * (1.0 if i % 4 == 0 else .62) * min(1, (d - t) / .15 + .2), pan); t += 1 / r; i += 1
lerp_ = lambda a, b, u: a + (b - a) * u
def whist(d=1.0, base=370.0, bend=.0, far=0.0, seed=5):
    """A steam whistle: three pipes and a lot of steam."""
    r = np.random.default_rng(seed); t = T(d); x = 0
    for m, a in ((1, 1), (1.26, .8), (1.5, .8)): f = base * m * (1 - .10 * np.exp(-t / .06)) * (1 + bend * t / d); ph = 2 * np.pi * np.cumsum(f * (1 + .004 * np.sin(2 * np.pi * 7 * t + m))) / SR; x = x + a * (np.sin(ph) + .35 * np.sin(2 * ph) + .18 * np.sin(3 * ph))
    x = np.tanh(x * .8) + filt(r.normal(0, 1, len(t)), [600, 5000], 'band') * .30; y = x * adsr(d, .05, min(.2, d * .3)); return reverb(filt(y, 5200 - 3600 * far), 1.5, .4, 4000, .35 + .7 * far, 9)
def debris(a, d=2.6, n=44, g=.10, seed=3):
    r = np.random.default_rng(seed)
    for i in range(n): q = a + d * r.random() ** .8; (X.add(clank(r.uniform(180, 900), .5), q, g * r.uniform(.3, 1), r.uniform(-.8, .8)) if i % 3 else X.add(thump(r.uniform(50, 90)), q, g * 1.3 * r.uniform(.4, 1), r.uniform(-.6, .6)))
def pop_(t, f=300, g=.09, p=0): X.add(tap(f), t, g, p); X.add(paper(.16), t, g * .5, p)
def card(n):
    a, b = at(f's_m{n}'); X.add(whoosh(.35), a, .08); paper_(a + .15, .10); t = a0(f's_m{n}'); room(a, b)
    key = {1: 'one1', 2: 'two1', 3: 'thr1', 4: 'fou1', 5: 'fiv1', 6: 'six1', 7: 'sev1'}[n]; hammer(A(key, 'number') - .25, .40)
def carried(key, seed): t = A(key, 'favour'); swish(t - .02); ayes(t + .30, .15, seed); hammer(A(key, 'carried') + .32, .34); yes_(A(key, 'carried') + .34, .075)
CUES = [('open2', 'thousand'), ('open2', 'because'), ('one2', 'crush'), ('one2', 'katy'), ('one4', 'ohio'), ('one5', 'crash'), ('one5', 'pay'), ('one6', 'dollars'), ('one6', 'back'), ('two2', 'very'), ('two2', 'hotter'), ('two2', 'room'), ('two4', 'fine'), ('two5', 'foreman'), ('two5', 'hanrahan'), ('two5', 'certainly'), ('two6', 'everybody'), ('two6', 'hanrahan'), ('thr2', 'four'), ('thr2', 'go'), ('thr3', 'twenty'), ('thr4', 'dozen'), ('thr4', 'hundred'), ('fou2', 'three'), ('fou2', 'forty'), ('fou3', 'dallas'), ('fou3', 'thirty'), ('fou4', 'two'), ('fou5', 'please'), ('fou5', 'those'), ('fiv4', 'black'), ('fiv6', 'without'), ('fiv6', 'barnes'), ('cra2', 'expected'), ('cra2', 'horses'), ('aft1', 'millie'), ('aft1', 'eighty'), ('aft2', 'three'), ('aft3', 'line'), ('aft6', 'jervis'), ('aft6', 'hundred'), ('six2', 'next'), ('six2', 'job'), ('six3', 'forty'), ('six4', 'ten'), ('six4', 'free'), ('six4', 'season'), ('six5', 'joplin'), ('six5', 'dedicated'), ('sev2', 'until'), ('sev3', 'experts'), ('sev3', 'quite'), ('sev4', 'ask'), ('sev4', 'tell'), ('sev5', 'everybody'), ('end1', 'hanrahan'), ('end1', 'foot'), ('end1', 'one'), ('end1', '1983'), ('end2', 'who')]
for i, (l, w) in enumerate(CUES): pop_(A(l, w) - .08, 300 + 40 * (i % 5), .09, (-1) ** i * .3)
# ---- opening ----
a, b = at('s_two'); field(a, b); people(a, b, .04); chug(a + .3, b, 2.4, 3.4, .08); meet(a + .1, b, .40, .8, back=organ); a, b = at('s_letgo'); t = A('open1', 'go'); people(a, b, .04); [X.add(hiss(.8), a + .1 + .9 * i, .05, -.4 + .8 * i) for i in range(2)]; X.add(whist(.8), t - .02, .12); chug(t, b + .4, 3, 8, .16); lone(t - .9, b, .09)
a, b = at('s_tickets'); X.add(brassbell(2045), a + .05, .09); X.add(kaching(), S1('open1') + .02, .11); meet(a, b, .30, .9, bar0=1); a, b = at('s_watch'); people(a, b, .10); cheer(a + .1, 2.3, .08); a, b = at('s_safe'); room(a, b); meet(a, b, .32, .8, bar0=1); [X.add(mumble(.5, 120 + 30 * i, i + 2), a + .4 + .6 * i, .03, .5 * (-1) ** i) for i in range(5)]
a, b = at('s_no'); room(a, b); [pop_(A('open3', 'no') + .05 * i, 240 + 30 * i, .10, -.6 + .24 * i) for i in range(6)]; a, b = at('s_except'); room(a, b); lone(a, b + 1.2, .13); a, b = at('s_title'); room(a, b); X.add(clunk(110, .8), A('open4', 'boiler') - .05, .20); X.add(hiss(1.2), A('open4', 'boiler') + .4, .05); lone(a + .8, b, .06); meet(S1('open4') - .1, b, .34, .8, bar0=3); hammer(S1('open4') + .5, .0)
# ---- motion 1 ----
card(1); a, b = at('s_crush'); meet(a, b, .33, .9); X.add(ding(1568), A('one2', 'really') + .05, .06); a, b = at('s_katy'); chug(a, b, 5, 7, .05, 1500); X.add(whist(.5, 520, far=.6), a + 1.6, .04, .3); meet(a, b, .33, .75, bar0=2, lead=pz)
a, b = at('s_quarter'); chug(a, b, 3, 3, .06); t = A('one3', 'gone'); X.add(creak(.5, 200, 140, 4), t, .12); X.add(clank(240, .9), t + .42, .20); X.add(hiss(1.2), t + .5, .07); meet(a, t - .1, .34, .7); a, b = at('s_old'); t = A('one3', 'just') if True else a; chug(a + 1.4, a + 2.7, 6, 3, .16); X.add(whist(.9, 330), a + 1.7, .12, .4); X.add(hiss(1.2), a + 2.8, .08, .4); [X.add(creak(.4, 300, 260, i + 2), a + .3 + .4 * i, .04, -.5) for i in range(3)]
a, b = at('s_ohio'); t = A('one4', 'crashed'); people(a, b, .07); chug(a, t, 5, 10, .11); X.add(filt(carcrash(1.6, 5, .2), 2600), t, .26); X.add(sonic(1.4), t, .22); cheer(t + .7, 3.0, .15, 4); a, b = at('s_sum'); room(a, b); [X.add(scribble(.28, i + 2), a + .1 + .35 * i, .13) for i in range(3)]; meet(a, b, .32, .8, bar0=1)
a, b = at('s_free'); field(a, b); meet(a, b, .33, .85); a, b = at('s_stopped'); chug(a, a + 1.0, 7, 2.5, .13); X.add(brakes(.7, 1700), a + .5, .06); X.add(hiss(1.0), a + 1.2, .10); X.add(brassbell(1500), a + 1.3, .05); a, b = at('s_two2'); [X.add(tick(1500 + 40 * i), a + .1 + .06 * i, .05) for i in range(14)]; meet(a, b, .30, .8, bar0=0, lead=banjo); room(*at('s_v1')); carried('one6', 3)
# ---- motion 2 ----
card(2); a, b = at('s_kettle'); X.add(under(bubbling(b - a, 40), 1500), a, .08); t = A('two2', 'bolted'); [X.add(clank(520 + 50 * i, .25), t - .12 + .11 * i, .12, -.3 + .2 * i) for i in range(4)]; X.add(filt(white(b - a), [1800, 6000], 'band') * np.linspace(.2, 1, int((b - a) * SR)), a, .025); X.add(clunk(150, .5), A('two2', 'engine') + .1, .13); meet(a, b, .33, .7, lead=pz)
a, b = at('s_inside'); X.add(under(bubbling(b - a, 90, 160, 700), 1300), a, .16); X.add(filt(white(b - a), [60, 240], 'band') * np.linspace(.3, 1, int((b - a) * SR)), a, .10); [X.add(creak(.5, 120 + 12 * i, 150 + 14 * i, i + 3), a + 1.2 + 1.15 * i, .07) for i in range(4)]; lone(A('two2', 'room') - 1.6, b, .08)
a, b = at('s_1700'); t = A('two3', 'once') + .1; X.add(tap(700), A('two3', 'let'), .08); X.add(hiss(2.2), t, .16); X.add(filt(white(2.0), [120, 900], 'band') * adsr(2.0, .25, 1.2), t, .14); X.add(shimmer(nt('C5 E5 G5 C6')), t + .3, .04); a, b = at('s_aside'); X.add(hiss(b - a), a, .13); X.add(gasp(), a + 1.0, .08, .4); X.add(slide_whistle(500, 820, .5), a + 1.3, .03, .4)
a, b = at('s_ask'); room(a, b); meet(a, A('two4', 'and', 3) - .1, .33, .8, lead=pz); [X.add(footsteps(.6, 5, i + 2), A('two4', w) - .45, .06) for i, w in enumerate(('engineers', 'bosses', 'fitters'))]; yes_(A('two4', 'fine'), .06, 1.0)
a, b = at('s_hanra'); X.add(clank(330, .7), a + .4, .08, .5); X.add(clank(360, .7), a + 1.6, .07, .5); X.add(hiss(1.6), a + 2.5, .035, .5); lone(a + .6, b, .10); a, b = at('s_burst'); lone(a, b, .13); X.add(stamp_(), A('two5', 'burst') + .02, .34)
a, b = at('s_sides'); field(a, b, .014); X.add(woodcreak(), a + .3, .09); meet(a + .1, A('two6', 'and') - .1, .30, .75, bar0=1); lone(A('two6', 'and') - .05, b, .11); X.add(woodcreak(), A('two6', 'other'), .06); a, b = at('s_v2'); room(a, b); carried('two6', 5); lone(A('two6', 'one', 1) if False else A('two6', 'with') - .1, b + .1, .12)
a, b = at('s_lemon'); field(a, b); X.add(tweet(), a + .5, .03, .5); X.add(glass(1700, .6), a + 1.0, .04); X.add(gulps(3), a + 1.8, .08); meet(a, b, .30, .95, lead=banjo)
# ---- motion 3 ----
card(3); a, b = at('s_theatre'); field(a, b); X.add(slide(.9), a + .5, .09); X.add(flutter(1.0, 7), a + .5, .06); [X.add(tap(260 + 20 * (i % 4)), A('thr2', 'seats') - .2 + .05 * i, .06, math.sin(i)) for i in range(9)]; meet(a + .3, b, .33, .85)
a, b = at('s_lay'); field(a, b, .015); [X.add(clank(640 + 70 * (i % 3), .35), a + .4 + .21 * i, .08, .7 * math.sin(i * 1.7)) for i in range(int((b - a - 1.6) / .21))]; meet(a, A('thr2', 'it') - .1, .30, .85, lead=banjo, bar0=0); X.add(clunk(190, .3), A('thr2', 'go') - .2, .13)
a, b = at('s_plat'); X.add(footsteps(b - a, 4.2, 3), a, .09); meet(a, b, .30, .85, lead=banjo, bar0=2); a, b = at('s_build'); field(a, b, .012)
for w, f in (('wells', 300), ('grandstand', 200), ('bandstand', 260), ('offices', 340)): t = A('thr3', w) - .3; thud(t, .20); X.add(woodcreak(), t + .05, .05); X.add(tap(f), t + .14, .12)
meet(a, b, .30, .7, lead=banjo, comp=None); [X.add(pip_pip(900, 2), A('thr3', 'offices') + .1 + .3 * i, .03, .5) for i in range(3)]
a, b = at('s_tent'); X.add(flutter(.7, 8), a + .1, .10); X.add(whoosh(.4), a + .1, .09); t = A('thr3', 'lunch') - .4; [X.add(thump(48), t + .3 * i, .20, .4) for i in range(5)]; X.add(filt(honk(300, .6), 2200), S1('thr3') + .05, .10, .5); a, b = at('s_stands'); people(a, b, .06); [X.add(clink(2300 + 120 * (i % 5)), a + .2 + .17 * i, .05, .7 * math.sin(i * 2)) for i in range(11)]; meet(a, b, .27, .85, lead=banjo)
a, b = at('s_jail'); room(a, b); t = A('thr4', 'jail') - .05; X.add(clank(200, 1.0), t, .22); X.add(keyring(), t + .5, .07); X.add(footsteps(1.2, 6.0, 5, many=3), A('thr4', 'came'), .13); meet(t + .8, b, .32, .7, bar0=1, lead=low)
a, b = at('s_sign'); field(a, b); X.add(creak(.5, 220, 260, 3), A('thr5', 'sign') - .2, .09); thud(A('thr5', 'sign') + .15, .26); meet(a, A('thr5', 'said') - .3, .33, .8); yes_(A('thr5', 'crush'), .07, 1.8); a, b = at('s_proud'); field(a, b); meet(a, b, .31, .9, bar0=1); X.add(ding(1760), S1('thr5') + .1, .05)
a, b = at('s_paint'); room(a, b); [X.add(smear(.42, i + 3), t0 + .1 + .4 * i, .13, -.5 + .4 * i) for t0 in (a, A('thr6', 'other') - .1) for i in range(3)]; meet(a, b, .32, .8, lead=pz); a, b = at('s_comm'); room(a, b); yes_(a + .15, .07, .5); yes_(a + .8, .06, 1.2, 'F3 A3 C4 F4')
a, b = at('s_tour'); chug(a, b, 7, 7, .07); X.add(whist(.45, 392), a + .3, .10, -.3); X.add(whist(.7, 392), a + .85, .10, .3); people(a, b, .07); cheer(a + 1.0, 2.6, .10, 7); meet(a, b, .28, .9, lead=banjo); room(*at('s_v3')); carried('thr7', 7)
# ---- motion 4 ----
card(4); a, b = at('s_dawn'); chug(a, b, 6, 3, .11); X.add(whist(1.1, 370, far=.7), a + .2, .09); X.add(tweet(), a + 1.5, .03, -.5); pad_('C3 G3 E4', a, b, .08); a, b = at('s_roofs'); B.add(clack(b - a, 1.4, 1.4), a, .12); people(a, b, .06); X.add(filt(white(b - a), [200, 1200], 'band') * adsr(b - a, .3, .3), a, .05); meet(a, b, .29, .85, lead=banjo)
a, b = at('s_count'); people(a, b, .10); B.add(crowd(b - a, 11) * np.linspace(0, 1, int((b - a) * SR))[:len(crowd(b - a, 11))], a, .12); meet(a, b, .30, .7, comp=None); a, b = at('s_census'); [X.add(tap(330 + 30 * (i % 5)), a + .1 + .08 * i, .05, -.8 + .12 * i) for i in range(14)]; X.add(bell(N['C4'], 2.4), A('fou3', 'dallas'), .05); meet(a, b, .33, .75, lead=pz); a, b = at('s_field'); people(a, b, .12); field(a, b); cheer(b - 1.9, 1.9, .07, 9)
a, b = at('s_line'); X.add(rub(.7, 700, 3000), A('fou4', 'line') - .3, .11); people(a, b, .04); meet(a, b, .34, .7, lead=pz); a, b = at('s_press'); X.add(woodcreak(), a + .2, .06); [X.add(shutter(), a + 1.2 + 1.5 * i, .10, .4 * (-1) ** i) for i in range(3)]; people(a, b, .03); meet(a, b, .34, .7, bar0=2)
a, b = at('s_numbers'); one('A2 E3', a + .2, .13, gtr, 1.8, .02); lone(a, b, .07); a, b = at('s_rope'); people(a, b, .14, 9); X.add(creak(1.2, 160, 190, 8), a + .4, .08); X.add(creak(1.2, 180, 150, 9), a + 2.6, .08); [X.add(peawhistle(.3, seed=i + 1), a + .8 + 1.7 * i, .05, .5 * (-1) ** i) for i in range(3)]; X.add(shouting('ddl06', 1.6, 12).mean(1), a + 1.2, .07)
a, b = at('s_late'); [X.add(tick(1200 - 300 * (i % 2)), a + .1 + .16 * i, .08) for i in range(int((b - a) / .16))]; a, b = at('s_200'); room(a, b); people(a, b, .05); one('C3 G3', A('fou6', 'yards'), .09, gtr, 1.4, .03); a, b = at('s_feet'); people(a, b, .08, 13); t = A('fou6', 'forwards') - .1; X.add(footsteps(b - a, 5.2, 8, many=4), a, .12); [X.add(thump(66), t + .14 * i, .20, .6 * math.sin(i * 2)) for i in range(int((b - t) / .14))]; lone(t + .4, b, .10)
# ---- motion 5 ----
card(5); hammer(A('fiv1', 'go') + .3, .40); a, b = at('s_nose'); people(a, b, .06); chug(a, a + 3.5, 4.5, 1.2, .13, 1700); X.add(brakes(.8, 1300), a + 2.8, .04); [X.add(hiss(1.0), a + 3.6 + .3 * i, .06, -.4 + .8 * i) for i in range(2)]; t = A('fiv2', 'picture'); X.add(poof(.6), t, .26); X.add(shutter(), t - .05, .10); meet(a + .2, t - .1, .36, .75)
a, b = at('s_back'); chug(a, b, 1.6, 4.5, .12, 1700); people(a, b, .05); meet(a, b, .36, .7, bar0=2, lead=pz); a, b = at('s_six'); chug(a, b, 2.4, 2.4, .08); [X.add(tap(260 + 40 * i), A('fiv3', 'six') - .5 + .12 * i, .10, .6 - .24 * i) for i in range(6)]; meet(a, b, .34, .75, lead=pz); a, b = at('s_ads'); B.add(clack(b - a, .8, .8), a, .09); meet(a, b, .34, .75, bar0=1)
a, b = at('s_horse'); B.add(hooves(2.2, 300), a, .16); people(a, b, .07); X.add(snort(.4), a + 2.6, .08); meet(a, b, .36, .7); a, b = at('s_hat'); people(a, A('fiv4', 'held'), .05); tr = T(b - a - .2); X.add(filt(white(b - a - .2), [150, 900], 'band') * np.linspace(0, 1, len(tr)) ** 2, a, .05); [X.add(drum(150, .10), a + .06 * i, .02 + .05 * i * .06 / (b - a)) for i in range(int((A('fiv4', 'fall') - a) / .06))]; X.add(whoosh(.5, False), A('fiv4', 'fall') + .1, .10); lone(A('fiv4', 'fall') + .3, b + .1, .12)
a, b = at('s_cab'); B.add(housefire(b - a), a, .10); X.add(creak(.5, 200, 150, 5), A('fiv5', 'open'), .13); X.add(hiss(.9), A('fiv5', 'open') + .3, .07); t = A('fiv5', 'count') - .1; chug(t, t + 16 * .125, 8, 8, .16); room(a, b, .03); X.add(filt(white(b - a), [60, 260], 'band') * adsr(b - a, .3, .1), a, .10); a, b = at('s_jump'); chug(a, b, 8, 9, .17); X.add(whoosh(.4), a + .15, .13, -.4); X.add(whoosh(.4), a + .55, .13, -.4); X.add(snow_thud(.8) if False else thump(60), a + .95, .22, -.4); X.add(thump(66), a + 1.3, .20, -.5)
a, b = at('s_without'); chug(a, b, 6, 10, .13, 1700, -.6); chug(a + .05, b, 6, 9.6, .13, 1700, .6); X.add(whist(b - a, 370, far=.3), a, .07, -.5); X.add(whist(b - a, 392, far=.3), a + .1, .07, .5); people(a, b, .06); a, b = at('s_barnes'); chug(a, a1('s_pray'), 8, 11, .05, 900); field(a, b, .02); lone(a + .2, a1('s_pray'), .09); X.add(heartbeat(), a1('s_pray') - 1.0, .10); X.add(heartbeat(), a0('s_pray') + .2, .10); a, b = at('s_twoagainst'); room(a, b); lone(a + .1, b, .09); lone(A('fiv7', 'two') - .1, b, .09, 'E3'); X.add(footsteps(.6, 5, 4), A('fiv7', 'two') - .5, .08, .4)
# ---- the crash ----
a, b = at('s_caps'); chug(a, b, 11, 12, .11); B.add(clack(b - a, 2.2, 2.4), a, .12); r = np.random.default_rng(4); [X.add(snap(), a + .3 + .24 * i + r.uniform(-.03, .03), .13, .6 * math.sin(i)) for i in range(int((b - a - .3) / .24))]; a, b = at('s_fifty'); chug(a, b, 12, 13, .12, 2400, -.4); chug(a + .04, b, 12, 13, .12, 2400, .4); X.add(whist(HIT - a, 370), a, .13, -.4); X.add(whist(HIT - a, 415), a + .06, .13, .4)
a = a0('s_heads'); chug(a, HIT, 13, 16, .15); X.add(gasp(.5), a + .3, .10); [X.add(snap(), a + .1 + .15 * i, .12, .7 * math.sin(i * 2)) for i in range(int((HIT - a - .1) / .15))]; X.add(filt(white(HIT - a), [80, 600], 'band') * np.linspace(.1, 1, int((HIT - a) * SR)) ** 2, a, .22); [X.add(drum(120, .12), a + .07 * i, .03 + .006 * i) for i in range(int((HIT - a) / .07))]
X.add(sonic(2.2), HIT, .60); X.add(carcrash(1.9, 11, .5, .2), HIT, .55); X.add(clank(150, 1.4), HIT + .05, .26, -.4); X.add(clank(190, 1.4), HIT + .22, .22, .4); [X.add(woodcreak(), HIT + .15 + .25 * i, .16, (-1) ** i * .5) for i in range(4)]; debris(HIT + .3, 1.6, 22, .10, 5); X.add(hiss(1.6), HIT + .5, .10)
a, b = at('s_rear'); room(a, b, .025); X.add(woodcreak(), A('cra2', 'rear') - .3, .07); X.add(filt(clank(420, .5), 2500), A('cra2', 'rear') + .2, .07); a, b = at('s_tele'); room(a, b, .025); X.add(creak(1.4, 260, 120, 6), A('cra2', 'into') - .4, .14); X.add(clunk(140, .7), A('cra2', 'telescope') - .1, .16); a, b = at('s_man'); room(a, b, .03); X.add(scribble(1.1, 6), a + .2, .10); lone(a + 1.4, b, .06)
a, b = at('s_silence'); X.add(drip(900), a + 1.2, .03); X.add(hiss(.8), a + 2.0, .012); a, b = at('s_gauge'); d = BOOM - a; X.add(filt(white(d), [900, 5000], 'band') * np.linspace(0, 1, int(d * SR)) ** 2, a, .07); X.add(filt(white(d), [40, 200], 'band') * np.linspace(0, 1, int(d * SR)) ** 1.5, a, .16); [X.add(creak(.5, 110 + 20 * i, 150 + 26 * i, i + 4), a + .8 + .8 * i, .05 + .015 * i) for i in range(5)]; lone(a + .4, BOOM - .1, .09)
X.add(sonic(3.4, 9), BOOM, .95); X.add(blow(1.4, 5, 40, 1500, .22), BOOM, .8); X.add(carcrash(2.0, 23, .4, .2), BOOM + .03, .42); X.add(sonic(3.0, 5), BOOM + .12, .5, .3); X.add(hiss(2.8), BOOM + .1, .22); debris(BOOM + 1.2, 2.2, 40, .14, 7); [X.add(clank(300 + 60 * i, .4), BOOM + .06 + .05 * i, .12, .8 * math.sin(i * 2)) for i in range(8)]
a, b = at('s_defeated'); room(a, b); X.add(hiss(1.2), a, .03); hammer(A('cra3', 'defeated') + .02, .5); X.add(tear(.4), A('cra3', 'defeated') + .05, .10); lone(A('cra3', 'defeated') + .1, b + .3, .16); M.add(low(N['A1'] * 2, 1.4), A('cra3', 'defeated') + .1, .13)
# ---- what came down: the same tune, on the low note ----
a, b = at('s_millie'); people(a, b, .05, 9); pad_('A2 E3 C4', a, a1('s_83'), .08); a, b = at('s_83'); room(a, b); X.add(static(.2), a + .1, .03); [X.add(tick(900), a + .3 + .5 * i, .03, .5) for i in range(6)]; a, b = at('s_air'); pad_('A3 E4 A4 C5', a, b, .09, 2400); X.add(shimmer(nt('A4 C5 E5 A5 C6'), .16, 1.8), a + .2, .05); X.add(filt(white(b - a), [300, 1400], 'band') * adsr(b - a, 1.0, 1.0), a, .03)
a, b = at('s_down'); X.add(tap(620), A('aft2', 'postage') + .15, .12); X.add(clank(160, 1.3), A('aft2', 'half') + .30, .30); thud(A('aft2', 'half') + .30, .34); debris(a + .3, b - a - .6, 16, .05, 9); a, b = at('s_300'); [X.add(whoosh(.35), A('aft2', 'flew') - .45 + .10 * i, .05, .7 * math.sin(i * 2)) for i in range(8)]; [thud(A('aft2', 'flew') + .25 + .09 * i, .10) for i in range(8)]; a, b = at('s_200l'); lone(a + .1, b, .13); M.add(low(N['A2'], 1.6), A('aft3', 'line') + .05, .12)
SLOW = [(f, d) for f, d in ASK[0]] + [(N['A4'], 2.0)] + [(f, d) for f, d in ASK[1]] + [(N['A4'], 2.5)]; t = a0('s_tree') + 1.0; field(a0('s_tree'), a1('s_lamps'), .016)
for i, (f, d) in enumerate(SLOW * 2):
    if t + d * .62 < a1('s_lamps') - .4: M.add(fiddle(f / 2, d * .62), t, .050); t += d * .64
pad_('A2 E3 A3 C4', a0('s_tree') + .4, a1('s_emma') + 1, .07); pad_('F2 C3 A3', a0('s_lamps') + .4, a1('s_lamps') + .3, .06); X.add(footsteps(3.0, 2.0, 4), a0('s_lamps') + 1.2, .03)
a, b = at('s_deane'); field(a, b, .014); X.add(shutter(), A('aft6', 'picture') - .02, .16); X.add(poof(.5), A('aft6', 'picture'), .15); X.add(ding(700), A('aft6', 'bolt'), .05); lone(A('aft6', 'and') - .1, b, .09); a, b = at('s_brothers'); room(a, b); [X.add(drip(1000 + 90 * i), a + .5 + 1.1 * i, .05, .4 * (-1) ** i) for i in range(4)]; meet(a + .1, b, .40, .7, mode='min', lead=pz, back=None)
a, b = at('s_notice'); X.add(paper(.5), a, .13); [X.add(clunk(420, .12), A('dea1', w) - .1, .08) for w in ('having', 'and', 'am', 'photographic')]; meet(a + .1, S0('dea1') - .1, .36, .6, mode='min', lead=None); [X.add(clink(1500 + 220 * i), A('dea1', 'screws') + .18 + .11 * i, .06, -.4 + .25 * i) for i in range(4)]; a, b = at('s_him'); meet(a, b, .33, .9, lead=banjo, bar0=1); [X.add(clink(1700 + 160 * i), S1('aft8') + .1 + .09 * i, .05, -.4 + .2 * i) for i in range(5)]
a, b = at('s_souv'); people(a, b, .12, 9); X.add(footsteps(b - a, 7, 6, many=4), a, .14); meet(a + .1, b, .26, .85, mode='min', lead=banjo); a, b = at('s_hot'); t = A('aft9', 'fingers'); X.add(sizzle(.8), t - .05, .15); X.add(clank(900, .5), t + 1.15, .10); a, b = at('s_gone'); field(a, b, .03); X.add(slide(.7), A('aft9', 'town') - .1, .08); lone(a + .6, b, .08); X.add(owl(392) if False else tweet(), b - 1.0, .015, .6)
# ---- motion 6 ----
card(6); hammer(A('six1', 'carried') + .32, .34); [M.add(organ(N[k], 1.2), A('six1', 'carried') + .34, .06) for k in ('A2', 'E3', 'A3', 'C4')]; a, b = at('s_sack'); X.add(doorslam(), a + .15, .20, .4); X.add(footsteps(1.7, 3.6, 5), a + .3, .10); a, b = at('s_papers'); [paper_(a + .18 * i, .13) for i in range(5)]; [X.add(thump(90), a + .1 + .18 * i, .10) for i in range(5)]; meet(a + .3, b, .32, .8, lead=banjo); a, b = at('s_back'); X.add(footsteps(1.4, 4.2, 6), a + .1, .10); X.add(brassbell(2045), a + 1.6, .07, .4); meet(a, b, .30, .9, bar0=1, lead=banjo)
a, b = at('s_years'); t = S0('six3'); e = A('six3', '1940'); [X.add(paper(.09), t + (e - t) * i / 22, .07) for i in range(22)]; [X.add(tick(1300), t + (e - t) * i / 22, .05) for i in range(22)]; meet(a, b, .33, .8); a, b = at('s_never'); room(a, b); one('C4 E4', a + .4, .08, pz, .6, .5); lone(a + 1.2, b, .06); X.add(toot(740, .2), S1('six3') + .15, .05)
a, b = at('s_pay'); room(a, b); X.add(kaching(), A('six4', 'ten') - .1, .13); X.add(stamp_(), A('six4', 'free'), .20); meet(a, b, .34, .75, lead=pz); a, b = at('s_season'); field(a, b, .02); X.add(tweet(), a + .4, .04, -.5); t = A('six4', 'thrown') - .25; X.add(slide_whistle(900, 300, .55), t, .05, .5); X.add(sonic(1.4), t + .55, .34, .2); [X.add(woodcreak(), t + .5 + .1 * i, .12, .3) for i in range(3)]; X.add(clank(170, 1.0), t + .56, .20, .2); X.add(hiss(2.0), t + 1.0, .06, .2); X.add(tweet(), S1('six4') + .3, .03, -.6)
def oompa(a, b, s=.21, g=1.0):      # a march of our own for the piano player: not Joplin's notes
    t, i = a, 0; tune = nt('E4 G4 C5 G4 E4 G4 A4 G4 F4 A4 D5 A4 G4 F4 E4 D4')
    while t < b - .1: M.add(harps(tune[i % 16], .5), t, .10 * g); M.add(harps(N['C3' if i % 4 == 0 else 'G2'] if i % 2 == 0 else N['E3'], .4), t, .08 * g); t += s; i += 1
a, b = at('s_joplin'); oompa(a + .1, b); a, b = at('s_notes'); room(a, b); oompa(a, A('six5', 'whistling') - .15, .21, .8); X.add(whist(.9, 415, far=.2), S0('six5') * 0 + A('six5', 'crossing') + .05, .13); chug(A('six5', 'noise') - .1, A('six5', 'collision') - .3, 7, 11, .10); t = A('six5', 'collision') + .45; [M.add(harps(f, 1.6), t, .13) for f in nt('C2 Cs2 D2 Ds2 E2 C3 Cs3 D3')]; X.add(thump(50), t, .20); a, b = at('s_dedic'); oompa(a + .1, b - .2, .21, .8)
# ---- motion 7 ----
card(7); a, b = at('s_73'); people(a, b, .06); chug(a, A('sev2', 'one') - .2, 8, 9, .09); [(X.add(filt(carcrash(1.0, 5 + i, .1), 2200), a + (.7 + 1.5 * i) / .8, .14), X.add(sonic(.9), a + (.7 + 1.5 * i) / .8, .12)) for i in range(4) if a + (.7 + 1.5 * i) / .8 < A('sev2', 'one') - .3]; t = A('sev2', 'one'); [X.add(clunk(200 + 30 * (i % 6), .10), t + 1.9 * i / 37, .07, .7 * math.sin(i)) for i in range(37)]
a, b = at('s_wrong'); room(a, b); meet(a, A('sev3', 'but') - .1, .36, .7, mode='min'); lone(A('sev3', 'but'), a1('s_one'), .10); a, b = at('s_one'); M.add(low(N['A2'], 1.6), a + .2, .13); a, b = at('s_shed'); room(a, b); [X.add(smear(.3, i + 2), a + .3 + .45 * i, .09) for i in range(6)]; lone(a, b, .08); a, b = at('s_asked'); room(a, b); lone(a, b, .08); a, b = at('s_counted'); t = A('sev4', 'counted') - .5; [X.add(scribble(.05, i + 2), t + .7 * i / 15, .12) for i in range(15)]; X.add(scribble(.16, 4), t + .85, .16)
a, b = at('s_mist'); room(a, b); [M.add(organ(N[k], b - a - .3), a + .1, .04) for k in ('C3', 'G3', 'C4', 'E4')]; a, b = at('s_outvote'); X.add(hiss(b - a), a, .06); X.add(clunk(110, .8), a + .05, .16); a, b = at('s_nomeet'); field(a, b, .02); X.add(hiss(b - a - .5), a, .035); X.add(creak(.6, 120, 150, 5), a + 1.6, .05); lone(a, b, .11)
# ---- the other half ----
a, b = at('s_search'); X.add(slide(.5), a + .4, .12); [paper_(a + .9 + .15 * i, .07) for i in range(4)]; a, b = at('s_trim'); room(a, b); [pop_(a + w, 340 + 60 * i, .08) for i, w in enumerate((.1, .45, .8))]; meet(a, a1('s_foot'), .33, .7, lead=pz, mode='min'); a, b = at('s_foot'); X.add(tape_zip(1.4) if False else rub(1.4, 1500, 6000), a + .2, .06); a, b = at('s_surname'); room(a, b); X.add(scribble(.7, 8), A('end1', 'one') - .1, .10); lone(a, b, .11)
a, b = at('s_who'); room(a, b, .02); lone(a + .2, b, .08); pad_('A2 E3 A3', a, b, .06); a, b = at('s_usually'); [M.add(gtr(N[k], 1.4), a + (b - a) / 3 * i + .05, .10) for i, k in enumerate(('A3', 'C4', 'E4'))]; [X.add(tap(260 + 50 * i), a + (b - a) / 3 * i, .08, -.6 + .6 * i) for i in range(3)]
a, b = at('s_room'); room(a, b); swish(A('end3', 'hand') - .3, 11); [M.add(organ(N[k], 1.6), A('end3', 'up') + .05, .05) for k in ('C3', 'G3', 'C4', 'E4')]; meet(a, A('end3', 'every') - .1, .34, .65, bar0=1, lead=pz); a, b = at('s_half'); X.add(paper(.6), A('end3', 'other') - .1, .15); X.add(tear(.35), A('end3', 'other') - .1, .10); lone(a + .5, b, .06)
a, b = at('s_against'); t = S1('end4'); room(a, b, .02); X.add(tick(900), t + .5, .02); X.add(tick(700), t + 1.0, .02)
for i, (t0, k, v) in enumerate(((1.7, 'A2', bow), (3.0, 'E3', organ), (3.45, 'A3', organ), (3.8, 'Cs4', organ), (4.05, 'E4', organ))): X.add(whoosh(.3), t + t0 - .02, .07, (0, -.5, .5, .2, -.3)[i]); M.add(v(N[k], b - (t + t0) - .05), t + t0 + .15, .15 if i == 0 else .075)
M.add(fiddle(N['A4'], b - t - 4.45), t + 4.35, .06)
if __name__ == '__main__': mixdown_long(E, 'ddl06', V, M, X, B, music=1.0, fx=1.4, want=10.0)
