"""Sound for GL01. One little tune of four bars. At her table it is a music box: that is Dot. At his it is a bassoon with a bass: that is Greg. With every price it goes up a semitone and gets a player more, until it is a whole band; the lobbyist plays it on an electric piano as if it were smooth; in the tower it comes out of a loudspeaker in the ceiling.
On the last night of summer a piano plays it slowly, and it stops before the last note. The last note comes when she says "This one's free.", and it is a wrong one."""
from dd_sound import *
import sound as SND, gl01 as E
from gl01_base import A
TOT = E.TOTAL; n = int(TOT * SR); S0 = lambda k: E.L[k].t0; S1 = lambda k: E.L[k].t1
class PeakMix(LongMix):
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = LongMix(TOT), PeakMix(TOT), PeakMix(TOT), LongMix(TOT)
for w, g, room in (('dot', 1.0, (.3, .05, 5600, .03)), ('inspector', 1.0, (.3, .05, 5200, .03)), ('crisp', 1.0, (.5, .10, 4200, .05)), ('mailman', 1.0, (.3, .05, 5000, .03))): GAIN[w] = g; SND.ROOM[w] = room
for k in ('d6', 'd7', 'd8', 'd9'): E.L[k].who = 'topdot'
GAIN['topdot'] = 1.0; SND.ROOM['topdot'] = (1.1, .26, 4600, .12)
put_voices(E, V); ST = {}
for (a, f), b in zip(E.SHOTS, E.STARTS[1:]): ST.setdefault(f.__name__, []).append((a, b))
at = lambda k, i=0: ST[k][i]; a0 = lambda k, i=0: ST[k][i][0]; a1 = lambda k, i=0: ST[k][i][1]; nt = lambda s: [N[k] for k in s.split()]
# ---- players ----
mb = lambda f, d: mbox(f * 1, max(.7, d * 2)); ep_ = lambda f, d: epiano(f, max(.4, d * 1.6)); up = lambda f, d: upright(f, max(.28, d)); vb = lambda f, d: vibes(f, max(.6, d * 2)); pz = lambda f, d: pizz(f, max(.35, d)); bs = lambda f, d: bassoon(f / 4, max(.10, d * .85)); rd = lambda f, d: reed(f / 2, max(.10, d * .9)); fl = lambda f, d: flute(f, max(.16, d)); uk = lambda f, d: uke(f / 2, max(.5, d * 1.4)); tb = lambda f, d: tuba(f, max(.18, d * .9))
def strs(f, d): d = max(.2, d) + .08; t = T(d); x = sum(np.sin(2 * np.pi * np.cumsum(f * q * (1 + .004 * np.sin(2 * np.pi * 5.5 * t))) / SR * k) / k for q in (1, 1.004) for k in range(1, 9)); return reverb(filt(x, [250, 3600], 'band') * adsr(d, .05, .09), 1.0, .3, 4200, .3, 3)
TH = notes('C5:1 E5:1 G5:1 E5:1 A5:1 G5:1 E5:2 D5:1 F5:1 A5:1 F5:1 G5:3 -:1 C5:1 E5:1 G5:1 C6:1 B5:1 A5:1 G5:2 F5:1 E5:1 D5:1 B4:1 C5:3 -:1')
LO = notes('C3:2 G2:2 C3:2 G2:2 D3:2 A2:2 G2:2 D3:2 C3:2 G2:2 E3:2 A2:2 F2:2 G2:2 C3:2 G2:2')
OFF = [[N[k] for k in c.split()] for c in ('C4 E4 G4', 'D4 F4 B4', 'C4 E4 A4', 'D4 F4 G4')]
sh = lambda ns, k: [(f and f * k, b) for f, b in ns]
def band(a, b, beat=.19, leads=((mb, .09),), semi=0, g=1.0, low=up, lowg=.20, chords=pz, chg=.05, drums=0, cut=False):
    if b - a < .35: return
    k = 2 ** (semi / 12)
    for i, (v, q) in enumerate(leads): seq(M, a, b, sh(TH, k), beat, v, q * g, (-.2, .25, 0, -.35)[i % 4], .95)
    if low: seq(M, a, b, sh(LO, k), beat, low, lowg * g)
    j = 0
    while a + j * beat < b - .08:
        t = a + j * beat; c = OFF[(j // 8) % 4]
        if chords and j % 2 == 1: [M.add(chords(f * k, beat * .8), t + .006 * i, chg * g, .3) for i, f in enumerate(c)]
        if drums and j % 4 == 2: M.add(rim(), t, .05 * g * drums, .3)
        if drums > 1 and j % 2: M.add(brush(.07), t, .035 * g * drums, -.3)
        if drums > 2 and j % 4 == 0: M.add(drum(68, .2), t, .13 * g)
        j += 1
def pad_(ns, a, b, g=.10, cut=900, at_=.5, r=.7): d = b - a; M.add(pad(nt(ns), d, min(at_, d * .4), min(r, d * .4), cut), a, g) if d > .3 else None
def chord(ns, t, g=.12, v=ep_, d=1.3, sp=.012): [M.add(v(f, d), t + sp * i, g) for i, f in enumerate(nt(ns))]
def sting(t, ns='C3 G3 Ds4 Fs4', g=.13): chord(ns, t, g, lambda f, d: strs(f, .5), .5, 0); M.add(tuba(N['C2'], .6), t, .25)
pop_ = lambda t, f=440, g=.08: X.add(pop(f), t, g)
thud = lambda t, g=.22: (X.add(thump(70), t, g), X.add(tap(230), t, g * .5))
ching = lambda t, g=.07: X.add(kaching(), t, g)
coin_ = lambda t, i=0, g=.07: X.add(clink(3000 + 260 * i, 1 + i), t, g)
pap = lambda t, g=.09: X.add(paper(.28), t, g)
flip_ = lambda t: (X.add(whoosh(.22), t - .02, .09), X.add(knock(300, .08), t + .30, .15))
def feet(a, b, rate=3.6, g=.09, seed=1, many=1): X.add(footsteps(b - a, rate, seed, many=many), a, g) if b - a > .25 else None
def day(a, b, g=.012, seed=1):
    r = np.random.default_rng(seed); t = a + .4
    while t < b - .5: X.add(bird(2800 + 900 * r.random(), int(r.integers(1, 9))), t, g * r.uniform(.6, 1.2), r.uniform(-.8, .8)); t += r.uniform(2.2, 5.0)
    B.add(filt(white(b - a), [200, 900], 'band') * adsr(b - a, .3, .3), a, .006)
def night(a, b, g=.018): B.add(crickets(b - a, 4, 5).mean(1), a, g); B.add(filt(white(b - a), [100, 450], 'band') * adsr(b - a, .3, .3), a, g * .7)
def tone_(a, b, g=.012, cut=(60, 320)): B.add(filt(white(b - a), list(cut), 'band') * adsr(b - a, .15, .15), a, g)
def rain_(a, b, g=.05, inside=False): x = rainfall(b - a, 21, inside); x = x.mean(1) if np.ndim(x) > 1 else x; B.add(x / np.abs(x).max() * adsr(b - a, .25, .3), a, g)
def chatter_(a, b, g=.03, seed=6): x = crowd(b - a, seed); x = x.mean(1) if np.ndim(x) > 1 else x; B.add(x / np.abs(x).max() * adsr(b - a, .15, .2), a, g)
def pourit(t, d=.6, g=.10): x = bubbling(d, int(26 * d), 420, 1300, 3); X.add(x, t, g); X.add(filt(white(d), [900, 3800], 'band') * adsr(d, .04, .1), t, g * .35)
def rolls(a, b, dens=14, g=.06, seed=2):
    r = np.random.default_rng(seed); t = a
    while t < b: X.add(knock(r.uniform(130, 260), .09), t, g * r.uniform(.4, 1), r.uniform(-.7, .7)); t += r.exponential(1 / dens) + .012
def dark(t, d=1.6, g=.22): x = sweep(150, 48, d) * adsr(d, .3, .5); X.add(x, t, g); M.add(strs(N['C2'], d + .6), t, .14); M.add(strs(N['Fs2'], d + .4), t + .15, .09)
# ================= 1. a nickel =================
a = a0('s_palm'); band(.04, a0('s_couchwalk') - .05, .20, ((mb, .10),), low=pz, lowg=.10); [coin_(.05 + .11 * i, i, .06) for i in range(3)]; day(0, a0('s_sungone'), seed=2)
a, b = at('s_couchwalk'); band(a, b - .1, .20, ((bs, .16),), chg=.04); feet(a, b, 5, .06, 3, 2); X.add(creak(.5, 200, 240), a + 1.0, .04)
a, b = at('s_sungone'); dark(a + .10, 1.0, .11)
a, b = at('s_wide'); day(a0('s_wide'), a0('s_open'), seed=3); band(a + .1, a0('s_nine') - .1, .20, ((mb, .09), (uk, .07)), low=pz, lowg=.12, g=.9); [pop_(A('o3', w), f, .09) for w, f in (('card', 330), ('pitcher', 440), ('dot', 587))]
M.add(vb(N['C5'], 1.0), A('o3', 'nine') - .05, .10); band(a0('s_nickel'), S1('o4') + .05, .20, ((bs, .15),), lowg=.16); M.add(mb(N['C5'], .8), S1('d1') + .05, .09); M.add(mb(N['G4'], .8), S1('d1') + .20, .09)
band(a0('s_neigh'), S1('o5'), .20, ((bs, .15),), semi=0, lowg=.16); a, b = at('s_lawnshot'); X.add(boing(170, .5), a + .25, .07); X.add(squeaky(.2), a + .5, .03); M.add(bassoon(N['C2'], .35), S1('d2') + .02, .22)
a, b = at('s_bluff'); [X.add(tick(1500 if i % 2 else 1250), a + .15 + .5 * i, .05) for i in range(7)]; M.add(bassoon(N['E2'], .22), A('o6', 'bluffing') + .55, .18); M.add(bassoon(N['Ds2'], .5), A('o6', 'bluffing', 2) + .55, .18)
a, b = at('s_mail'); feet(a, a + .8, 3.6, .08); band(a + .1, b - .2, .20, ((fl, .06), (uk, .06)), semi=5, lowg=.14); w = A('o6', 'fifty'); [coin_(w + .22 + .12 * i, i, .10) for i in (0, 1)]
a, b = at('s_refresh'); X.add(gulps(2), a + .28, .07); M.add(strs(N['Fs4'], .5), S1('m1') - .75, .03)
a, b = at('s_pour'); feet(a, a + .5, 4.4, .07); X.add(splashing(.6, .5), a + .85, .06); [X.add(plip(800 + 90 * i), a + 1.0 + .13 * i, .05) for i in range(5)]; M.add(bassoon(N['C2'], .3), a + 1.65, .15)
a, b = at('s_couchnickel'); [coin_(a + .15 + .5 * i, i, .06) for i in range(3)]; a, b = at('s_think'); pad_('C3 G3 D4', a, b, .10); M.add(drum(70, .4), A('o8', 'principle') - .03, .18); chord('C3 G3 C4 E4', A('o8', 'principle') - .03, .09)
a, b = at('s_home'); feet(a, b, 4.4, .09); X.add(doorslam(.5), A('o8', 'back') - .35, .13); band(a, b, .165, ((bs, .16),), drums=1, lowg=.2)
# ================= 2. forty-five cents =================
a, b = at('s_open'); thud(a + .02, .2); ching(a + .32, .08); band(a + .05, a0('s_plan') - .05, .19, ((bs, .16), (uk, .07)), drums=1); a, b = at('s_plan'); pap(a + .02, .12); M.add(bassoon(N['G2'], .2), A('a1', 'whole'), .16); M.add(bassoon(N['C2'], .4), S1('a1') + .02, .18)
a = a0('s_works'); b = a1('s_deal'); chatter_(a, b, .028); band(a, a0('s_choir'), .19, ((bs, .14), (uk, .07), (fl, .05)), drums=2); a, b = at('s_choir'); [M.add(strs(f, b - a), a, .07) for f in nt('C4 E4 G4 C5')]; band(b, a1('s_deal') - .2, .19, ((bs, .14), (uk, .07)), drums=2); ching(S1('a2') + .0, .06)
a, b = at('s_receipt'); pap(a, .10); [X.add(tick(1700), a + .5 + .22 * i, .05) for i in range(12)]; ching(A('a3', 'dollar'), .08); X.add(stamp_(), A('a3', 'sell'), .16); band(a, b, .21, (), lowg=.18, chg=.05)
a, b = at('s_calc'); [X.add(blip(700 - 60 * i, .09), a + .15 + .22 * i, .05) for i in range(6)]; X.add(whine(.5, 520), a + .9, .05); X.add(sniff(2), S1('a3') + .02, .06)
a, b = at('s_afford'); pad_('A2 E3 C4 G4', a, b, .10); w = A('a4', 'dollar'); [coin_(w + .1 * i, i, .06) for i in range(3)]; M.add(bassoon(N['A2'], .25), S1('a4'), .15); M.add(bassoon(N['E2'], .4), S1('a4') + .22, .15)
a, b = at('s_400'); band(a, S1('a5') + .1, .165, ((bs, .15), (uk, .07), (fl, .05)), drums=3, semi=0); chatter_(a, b, .02, 7); ching(A('a5', 'four') + .1); X.add(slide_whistle(900, 400, .5), A('a5', 'lost') + .1, .04); X.add(partyhorn(.5, 349.2), A('a5', 'winning') + .3, .06)
a, b = at('s_across'); tone_(a, a1('s_marker'), .010, (200, 900)); M.add(mb(N['C5'], 1), a + .3, .07); M.add(mb(N['E5'], 1), a + .5, .07); a, b = at('s_watch'); seq(M, a + .1, b, sh(TH, 1), .40, mb, .06); a, b = at('s_marker'); w = A('a7', 'takes'); X.add(whoosh(.2), w - .05, .07); X.add(cork(), w + .16, .12); sting(S1('a7') - .02, 'C3 G3 C4 Ds4', .06)
a, b = at('s_forty_'); band(a, b, .21, ((bs, .12),), lowg=.14, chg=.03); w = A('a8', 'dollar') - .12; flip_(w); ching(w + .34, .10); M.add(orch_hit(N['Cs3'], .5), w + .34, .18)
a, b = at('s_turn'); [X.add(rub(.10, 300, 1600), A('a9', 'around') - .35 + .07 * i, .05, -.6 + .15 * i) for i in range(9)]; feet(A('a9', 'around') + .1, b + .8, 9, .10, 5, 4); chatter_(a, b + .3, .03, 8)
a, b = at('s_wrong'); M.add(bassoon(N['C2'], .5), S1('a9') + .02, .18)
prices = [('s_up_g', 1), ('s_up_d', 2), ('s_up_g2', 3), ('s_rope', 4)]
for i, (k, se) in enumerate(prices): a, b = at(k); band(a, b, .165 - .008 * i, (((bs, .16),) if 'g' in k[4:6] else ((mb, .11),)) + ((uk, .06), (fl, .05))[:i], semi=se, drums=min(3, i + 1)); w = [A('a10', 'ninety') - .1, A('a10', 'five', 2) - .1, A('a10', 'four') - .1, None][i]; (flip_(w), ching(w + .34, .08)) if w else (thud(a + .35, .2), X.add(clink(1800, 3), a + .35, .08), chord('E3 B3 E4 Gs4 B4', a + .4, .06, strs, .6))
a, b = at('s_belt'); X.add(rub(.35, 300, 1500), A('a11', 'belt') - .05, .08); thud(A('a11', 'belt') + .1, .10); M.add(bassoon(N['E2'], .2), S1('a11') + .04, .16); M.add(bassoon(N['Ds2'], .2), S1('a11') + .26, .16); M.add(bassoon(N['D2'], .45), S1('a11') + .48, .16) if a1('s_belt') - S1('a11') > .4 else None
a = a0('s_gallery'); b = a1('s_photo'); band(a, a0('s_brave'), .20, ((vb, .08), (fl, .05)), semi=4, drums=1, lowg=.16); chatter_(a, b, .016, 9); a, b = at('s_photo'); [X.add(shutter(), a + .1 + .27 * i, .07, -.5 + .25 * i) for i in range(5)]
a, b = at('s_brave'); chord('E3 B3 D4 Fs4', A('a12', 'brave') + .1, .08, vb, 1.6); a, b = at('s_wet'); M.add(bassoon(N['E2'], .5), S1('a13') + .06, .20)
day(a0('s_open'), a1('s_wet'), .008, 5)
# ================= 3. every lemon there is =================
WK = notes('C3:1 Ds3:1 F3:1 Fs3:1 G3:1 Fs3:1 F3:1 Ds3:1'); SN = notes('G4:1 -:1 Fs4:1 G4:2 -:1 C5:1 -:1 As4:1 -:1 G4:1 -:5')
def sneak(a, b, g=1.0, beat=.25, lead=vb):
    seq(M, a, b, WK, beat, up, .20 * g); seq(M, a, b, SN, beat, lead, .08 * g, -.2)
    k = 0
    while a + k * beat < b - .1: M.add(snap(), a + k * beat, .06 * g, .3) if k % 2 else M.add(brush(.06), a + k * beat, .03 * g); k += 1
a, b = at('s_empty'); tone_(a, a1('s_guard'), .014); [X.add(knock(180 + 9 * i, .08), A('b1') + .1 + (A('b1', 'runs') - A('b1') - .1) * i / 26, .045, .4 * (-1) ** i) for i in range(26)]; X.add(tap(260), A('b1', 'out') + .1, .22); pad_('C3 Ds3 G3', a, b, .10); M.add(vb(N['C4'], 1.6), S1('b1') - .02, .10); a, b = at('s_guard'); sting(a + .15, 'C3 G3 C4 Ds4', .06); X.add(rings(.4), a + .3, .02)
a = a0('s_rick'); b = a1('s_sixty'); sneak(a, b); night(a, a1('s_idea'), .014); X.add(rub(.25, 300, 1500), A('b2', 'four'), .06); X.add(bark(), a + 2.2, .012, -.8)
a, b = at('s_idea'); X.add(shimmer(nt('C5 E5 G5 C6')), A('b3', 'hits') - .05, .07); M.add(vb(N['C5'], 1.6), A('b3', 'hits') - .05, .09); a, b = at('s_scales'); rolls(a + .1, a + 1.5, 22, .07); [M.add(pz(f, .4), a + .1 + .15 * i, .10) for i, f in enumerate(nt('C4 D4 E4 F4 G4 A4 B4 C5'))]; X.add(pop(300), A('b3', 'dot') - .1, .10); M.add(mb(N['C5'], .8), S1('b3'), .07)
a = a0('s_respect'); b = a1('s_respect', 1); night(a, a0('s_phone'), .018); a, b = at('s_bed9'); seq(M, a + .1, b, sh(TH, .5), .32, mb, .07); X.add(scribble(.3, 4), a + .5, .05); a, b = at('s_respect', 1); sting(A('b4', 'respect') - .05, 'C3 G3 Ds4 G4', .07)
a, b = at('s_phone'); [X.add(dtmf(p, q), a + .05 + .11 * i, .035) for i, (p, q) in enumerate(((770, 1336), (770, 1336), (770, 1336), (941, 1336), (697, 1209)))]; sneak(a + .6, b, .8); tone_(a, b, .01)
a, b = at('s_trucks'); night(a, a1('s_61000'), .014); X.add(motor(b - a + .6, 30, 34), a, .14); X.add(airbrake(.7), b - .5, .07); X.add(truckhorn := trainhorn(.7, (233.1, 293.7)), a + .25, .035); sneak(a, b, 1.1, .20)
a, b = at('s_61000'); rolls(a, a + 2.8, 46, .10, 3); X.add(rub(2.4, 60, 500), a + .1, .20); X.add(gatorhiss(.8), a, .03); band(a + .2, b, .165, ((bs, .15), (rd, .06)), drums=2, semi=-3)
a, b = at('s_loan'); w = A('b6', 'thought') - .05; X.add(stamp_(), w, .34); thud(w, .22); pap(a, .08); seq(M, a, b, WK, .24, up, .16); M.add(orch_hit(N['C3'], .4), w, .12)
a, b = at('s_garage'); X.add(creak(.7, 120, 90), a + .1, .10); X.add(clank(140, .6), b - .12, .14); rolls(a, b, 10, .05, 5); a, b = at('s_bath'); X.add(toy_squeak(), a + .5, .06); rolls(a, b, 6, .04, 6); a, b = at('s_sleep'); rolls(a + .2, b, 4, .04, 7); M.add(bassoon(N['C2'], .4), S1('b7') + .05, .15); night(a, b, .014)
day(a0('s_curtain'), a1('s_law2'), .010, 6)
a, b = at('s_curtain'); w = A('b8', 'curtains'); X.add(rings(.4, 12), w - .2, .07); X.add(rub(.3, 400, 2600), w - .2, .06); seq(M, a, w, sh(TH, 1), .24, pz, .08); X.add(rooster := cuckoo(1), a + .1, .0)
a, b = at('s_gone'); pad_('C3 G3 C4', a, b + .3, .09); X.add(leaves(1.2), a + .8, .02); M.add(mb(N['C5'], 1), a + 1.3, .06); a, b = at('s_note_'); X.add(knock(300, .1), A('b9', 'closed') - .05, .16); M.add(mb(N['G4'], 1.2), A('b9', 'closed') + .35, .08)
a = a0('s_won'); X.add(shouting('gl01', 1.3) if 0 else partyhorn(.8, 392.0), a + .15, .06); [X.add(thump(80), a + .22 + .449 * i, .14) for i in range(3)]; band(a, a0('s_eleven'), .15, ((bs, .15), (rd, .07), (fl, .06)), drums=3, semi=5); chord('F3 C4 F4 A4', a + .02, .09, strs, .8); flip_(A('b10', 'nine') - .1); ching(A('b10', 'nine') + .24, .09)
a, b = at('s_eleven'); [X.add(tick(1500 if i % 2 else 1200), a + .05 + .125 * i, .06) for i in range(int((b - a) / .125))]; a, b = at('s_900', 1); band(a, b, .15, ((bs, .15), (rd, .07), (fl, .06)), drums=3, semi=5); X.add(whoosh(.2), A('b10', 'genius') - .15, .08); X.add(ding(N['F6']), A('b10', 'genius') + .02, .07)
a, b = at('s_folder'); feet(a, a + .7, 2.8, .08); seq(M, a + .3, a1('s_yesmaam'), WK, .30, pz, .12); w = A('b11', 'yes'); M.add(bassoon(N['F2'], .2), S1('b11') + .0, .14)
M.add(tuba(N['Cs2'], .8), S1('i1') - .95 if False else A('i1', "it's") - .12, .24); sting(S1('i1') + .02, 'C3 Fs3 C4 Ds4', .05)
a, b = at('s_law2'); [pop_(A('b12', w) - .1, f, .10) for w, f in (('two', 440), ('one', 330))]; w = A('b12', 'take'); X.add(chain(.5), w - .05, .07); X.add(motor(1.2, 40, 60), w, .10); X.add(slide_whistle(400, 1000, 1.0), w + .1, .03); seq(M, a, b, WK, .26, pz, .11); X.add(buzz()[:int(.3 * SR)], S1('b12') + .02, .035)
a, b = at('s_lookover'); X.add(creak(.5, 300, 340), a + .45, .05); M.add(mb(N['C5'], .8), a + .55, .09); M.add(mb(N['E5'], .8), a + .75, .09); M.add(mb(N['G5'], 1.2), a + .95, .09)
# ================= 4. the word =================
a, b = at('s_beg'); tone_(a, a1('s_sign'), .010); band(a, b, .24, ((mb, .08),), low=pz, lowg=.12, chg=.03); X.add(clockt := tick(1100), a + .2, .04); a, b = at('s_cereal'); [X.add(crunch(.10), a + .35 + .62 * i, .10) for i in range(4)]; [X.add(clink(2400, i + 2), a + .1 + .62 * i, .035) for i in range(4)]; [X.add(tick(1000), a + .5 * i, .03) for i in range(6)]
M.add(mb(N['G4'], .8), S1('d3') + .02, .08); a, b = at('s_giveback'); band(a, a0('s_pie'), .18, ((mb, .09), (bs, .10)), drums=1); feet(a, b, 6, .07, 4, 4); a, b = at('s_couchwalk', 1); feet(a, b, 5, .06, 3, 2); X.add(creak(.5, 200, 240), a + .8, .05); a, b = at('s_pie'); w = A('c3', 'plus') + .1; X.add(sweep(300, 700, .6) * adsr(.6, .05, .1), a + .1, .03); X.add(ding(N['E6']), w, .07); seq(M, a, b, LO, .20, pz, .10)
M.add(tuba(N['C2'], .5), S1('d4') + .02, .16); w = A('d5', "it's") - .30; M.add(mb(N['C6'], 1.4), S1('d5') + .0, .08); X.add(ding(N['C6']), A('d5', 'lemonade', end=True) + .05, .04)
a, b = at('s_sign'); X.add(scribble(.9, 6), a + .1, .13); pap(a, .08); X.add(rub(.4), A('c5', 'crayon') - .5, .05); pad_('C3 Ds3 G3', a, b, .08); day(a0('s_passtruck'), a1('s_notthat'), .010, 7)
a, b = at('s_passtruck'); feet(a, a + 1.9, 3.0, .08); seq(M, a, a + 2.0, sh(TH, .5), .30, bs, .12); a, b = at('s_read'); [M.add(mb(N[k], 1.0), a + d, .09) for k, d in (('G4', .05), ('E4', .22), ('C4', .39))]; X.add(whoosh(.35), a + .60, .08); [M.add(mb(N[k], 1.0), a + d, .09) for k, d in (('C5', .92), ('E5', 1.04), ('G5', 1.16))]
a, b = at('s_getthere'); [X.add(tick(900), a + .3 + .35 * i, .04) for i in range(4)]; sting(A('c7', 'get') + .35, 'C3 Fs3 A3 Ds4', .07); a, b = at('s_paidher'); [X.add(flutter(.3, 18), a + .2 * i, .035, .3 * (-1) ** i) for i in range(5)]; ching(a + .5, .06); w = A('c8', 'then'); rolls(w, b, 12, .06, 9); band(a, b, .19, ((bs, .12),), semi=-3, chg=.03)
M.add(tuba(N['C2'], .9), A('c8', 'fck', end=True) + .10, .20)
a, b = at('s_two'); chatter_(a, A('c9', 'yours'), .018, 5); band(a, A('c9', 'yours') - .2, .20, ((mb, .10), (vb, .06)), semi=4, drums=1); w = A('c9', 'yours', 2); X.add(scribble(.3, 5), w - .1, .10); M.add(bassoon(N['C2'], .5), S1('c9') + .05, .20)
a, b = at('s_notthat'); w = A('c10', 'it') - .62; seq(M, a, w - .1, LO, .26, bs if 0 else pz, .10); X.add(scribble(.35, 7), w - .15, .13); M.add(bassoon(N['Ds2'], .25), S1('c10') + .10, .18); M.add(bassoon(N['D2'], .5), S1('c10') + .38, .18); feet(A('c10', 'it') + 1.0, b, 3.4, .06)
# ================= 5. nine hundred pages =================
BO = notes('C5:3 E5:1 G5:2 E5:1 A5:3 G5:1 E5:3 -:2 D5:3 F5:1 A5:2 F5:1 G5:5 -:4'); BL = notes('C2:3 G2:1 C3:2 G2:2 A2:3 E2:1 A2:2 E2:2 D2:3 A2:1 D3:2 A2:2 G2:3 D2:1 G2:2 B2:2')
def smooth_(a, b, g=1.0, beat=.21):
    seq(M, a, b, BO, beat, ep_, .10 * g, -.15); seq(M, a, b, BL, beat, up, .20 * g); k = 0
    while a + k * beat < b - .1:
        if k % 8 in (0, 3, 6): M.add(rim(), a + k * beat, .045 * g, .3)
        if k % 2: M.add(brush(.07), a + k * beat, .03 * g, -.3)
        if k % 16 in (2, 7, 10, 15): [M.add(ep_(f, .3), a + k * beat, .035 * g, .25) for f in nt(('E4 G4 B4', 'G4 C5 E5')[k // 16 % 2])]
        k += 1
day(a0('s_crisp'), a1('s_wantn'), .008, 8); a = a0('s_crisp'); smooth_(a + .1, a1('s_cr_l1') - .1); feet(a, a + 1.0, 2.2, .10); X.add(ding(N['E6']), A('e1', 'crisp') + .3, .05); a, b = at('s_smell'); X.add(bigsniff(), a + .35, .06); X.add(bigsniff(.3, 2), a + 1.45, .06)
a, b = at('s_wantn'); pad_('A2 E3 C4 G4', a, b, .08); [coin_(a + .4 + .1 * i, i, .06) for i in range(3)]; M.add(mb(N['C5'], 1.0), A('e2', 'nickel') + .3, .07)
a, b = at('s_400h'); smooth_(a, b, .8); ching(A('e3', 'four') + .1, .09); tone_(a, a1('s_story'), .010); a, b = at('s_story'); d = b - a; [ching(a + d * (i + .02) / 11, .035) for i in range(1, 11)]; [X.add(tick(1300 if i % 2 else 1050), a + .16 * i, .035) for i in range(int(d / .16))]; X.add(snoring(.6), A('l2', 'tell', end=True) + .25, .06); smooth_(a, b, .35, .30)
a, b = at('s_napkin'); band(a, b, .20, ((uk, .08), (bs, .12)), drums=1); X.add(flutter(.3), a + .1, .06); day(a, b, .008, 9)
POMP = notes('C4:3 C4:1 E4:2 G4:2 F4:3 E4:1 D4:4 G4:3 F4:1 E4:2 C4:2 D4:2 B3:2 C4:4')
def pomp(a, b, g=1.0, beat=.20, up_=0): k = 2 ** (up_ / 12); seq(M, a, b, sh(POMP, k), beat, lambda f, d: strs(f, d), .07 * g, .1); seq(M, a, b, sh(POMP, k / 2), beat, tb, .15 * g); seq(M, a, b, sh(LO, k / 1), beat, lambda f, d: strs(f, d), .05 * g)
a = a0('s_comm'); tone_(a, a1('s_shake'), .016, (90, 500)); pomp(a, a0('s_boat'), .9); chatter_(a, a0('s_boat'), .02, 11); pap(a + .7, .08); w = A('e5', 'vegetable') - .15; X.add(stamp_(), w + .1, .22); a, b = at('s_bridge'); X.add(clank(300, .7), a + .4, .12); a, b = at('s_900p'); [pap(a + .1 + .09 * i, .08) for i in range(14)]; thud(b - .35, .2)
a, b = at('s_boat'); lp = lapping(b - a); lp = lp.mean(1) if np.ndim(lp) > 1 else lp; B.add(lp / np.abs(lp).max(), a, .05); w = A('e5', 'whistle'); [M.add(whistle(f, .22), a + .15 + .24 * i, .07) for i, f in enumerate(nt('C6 E6 G6')) if a + .15 + .24 * i < w + .3]; X.add(thump(90), w + .02, .2); X.add(peawhistle(.3), w + .55, .05)
a, b = at('s_pass'); pomp(a, b, 1.2, .17, 5); [X.add(clap(), a + .06 * i + .02 * (i % 3), .05, -.8 + .11 * (i % 15)) for i in range(int((b - a) / .06))]; X.add(sniff(2), A('e6', 'cry') + .4, .06); a, b = at('s_shake'); smooth_(a, b, .8); [X.add(tick(1300 if i % 2 else 1050), a + .13 * i, .04) for i in range(int((b - a) / .13))]; ching(b - .35, .09)
day(a0('s_runhome'), a0('s_whohell'), .008, 12); a, b = at('s_runhome'); feet(a, b, 6.5, .12, 6); [pap(a + .15 * i, .05) for i in range(8)]; band(a, A('e7', 'lemonade') - .15, .145, ((bs, .15), (uk, .07), (fl, .05)), drums=3, semi=2); a, b = at('s_paint'); X.add(brush(1.4, 5), A('e7', 'big'), .06); w = A('e7', 'lemonade'); [M.add(strs(f, 1.0), S1('e7') - .05, .07) for f in nt('D4 Fs4 A4 D5')]; X.add(partyhorn(.5, 293.7), S1('e7') + .0, .04)
M.add(bassoon(N['D2'], .25), S1('i3') + .05, .14); a, b = at('s_notread'); [X.add(tick(1000), a + .3 * i, .035) for i in range(8)]; pap(a + .3, .06); M.add(bassoon(N['Cs2'], .5), S1('e8') + .0, .18); chord('C3 G3', S1('i4') + .02, .07, vb, 1.0)
a, b = at('s_whohell'); dark(A('e9', 'dark') - .25, 2.0, .12); a, b = at('s_2pm'); [X.add(tick(1200), a + .1 + .25 * i, .07) for i in range(6)]; X.add(crickets(1.2, 4, 3).mean(1), a + .1, .02)
a, b = at('s_tower'); w = A('e10', 'tower') - .2; [M.add(strs(N[k], 2.6 - .28 * i), w + .28 * i, .06) for i, k in enumerate(('C2', 'G2', 'C3', 'G3', 'C4', 'E4', 'G4', 'C5'))]; X.add(drum(60, .8), w, .28); X.add(drum(60, .8), w + 1.1, .24); M.add(orch_hit(N['C3'], .8), w + 2.3, .16); X.add(filt(white(3.4), [120, 600], 'band') * adsr(3.4, 1, .6), a, .05)
a, b = at('s_lemontop'); [M.add(mb(N[k] , 1.2), a + .25 + .22 * i, .09) for i, k in enumerate(('C5', 'E5', 'G5', 'E5', 'A5', 'G5', 'E5'))]; X.add(filt(white(b - a), [300, 900], 'band') * adsr(b - a, .3, .4), a, .035); X.add(squeak(.5, 700), A('e10', 'turns') + .15, .03); X.add(squeak(.4, 640), A('e10', 'turns') + .8, .025)
a, b = at('s_704'); pap(a + .05, .11); X.add(scribble(.4, 9), A('e11', 'purple'), .07); M.add(mb(N['C5'], 1), A('e11', 'crayon') + .1, .07); a, b = at('s_alsoworks'); smooth_(a, A('e11', 'nine') - .3, .8); [X.add(ding(N[k]), A('e11', 'nine') - .05 + .07 * i, .05) for i, k in enumerate(('C6', 'E6', 'G6'))]
# ================= 6. the last night of summer =================
a = a0('s_rainwide'); rain_(a - .1, a1('s_cross'), .16); X.add(thunder(3.0, far=.8), a + .5, .06); SL = notes('C5:1 E5:1 G5:1 E5:1 A5:1 G5:1 E5:3 -:1 D5:1 F5:1 A5:1 F5:1 G5:4 -:2 C5:1 E5:1 G5:1 C6:1 B5:1 A5:1 G5:3 -:1')
seq(M, a + 1.2, a1('s_cross') - .3, sh(SL, .5), .46, lambda f, d: reverb(epiano(f, max(1.2, d * 2)), 1.6, .5, 3600, .4), .15); [M.add(epiano(N[k], 3.0), a + 1.2 + 3.68 * i, .10) for i, k in enumerate(('C3', 'A2', 'D3', 'G2', 'C3', 'F2'))]
a, b = at('s_table1'); w = A('f2', 'not') - .1; X.add(brush(.25, 4), w, .05); X.add(brush(.25, 4), w + .2, .05); a, b = at('s_coins'); [X.add(plip(1100 + 60 * (i % 4)), a + .23 * i, .025) for i in range(14)]; [coin_(A('f2', 'forty') + .12 * i, i, .05) for i in range(3)]
a, b = at('s_cross'); [X.add(splashing(.35, .4, i), a + .35 * i + .1, .05) for i in range(6)]
# ================= 7. forty-one floors =================
MZ = lambda x: reverb(filt(np.tanh(x * 1.2), [420, 3000], 'band'), .8, .2, 3000, .3)
def muzak(a, b, g=1.0, beat=.26, semi=0): k = 2 ** (semi / 12); seq(M, a, b, sh(TH, k), beat, lambda f, d: MZ(vibes(f, max(.6, d * 2))), .055 * g); seq(M, a, b, sh(LO, k), beat, lambda f, d: MZ(upright(f, d)), .06 * g)
a = a0('s_lobby'); tone_(a, a1('s_deskman'), .022, (90, 500)); muzak(a, a1('s_deskman'), 1.0); [X.add(reverb(footfall(np.random.default_rng(i)), 1.6, .5, 3600, .7), a + .1 + .38 * i, .10) for i in range(6)]; [X.add(plip(900 + 70 * i), a + .3 + .4 * i, .03) for i in range(5)]; a, b = at('s_deskman'); r = np.random.default_rng(3); [X.add(tick(1400 + 500 * r.random()), A('g1', 'looks') + .085 * i, .05) for i in range(8)]; X.add(buzz()[:int(.18 * SR)], A('g1', 'they') - .18, .03)
a = a0('s_floor9'); b = a1('s_somebody'); tone_(a, b, .018, (90, 700)); [X.add(tick(1300 + 700 * r.random()), t, .022 * r.uniform(.5, 1), r.uniform(-.9, .9)) for t in np.arange(a, A('g2', 'ask') + .3, .045)]; [X.add(ringtone(1)[:int(.6 * SR)], a + 1.2, .012, .6)]; w = A('g2', 'looks') - .1; X.add(np.concatenate([rub(.12, 200, 1400), rub(.18, 200, 1400) * .6]), w, .14); X.add(creak(.4, 260, 300), w + .1, .05); M.add(bassoon(N['C2'], .3), S1('g2') + .05, .12)
a, b = at('s_meeting'); chatter_(a, b, .020, 12); pomp(a, b, .4, .24); X.add(knock(300, .1), a + .5, .10); a, b = at('s_lift'); lh = lift_hum(b - a); lh = lh.mean(1) if np.ndim(lh) > 1 else lh; B.add(lh / np.abs(lh).max() * adsr(b - a, .2, .2), a, .022); [X.add(filt(mumble(.55, 140, 3 + i), [500, 2600], 'band'), a + .1 + .667 * i, .045, .4) for i in range(int((b - a) / .667))]; X.add(liftding(), b - .30, .09)
a = a0('s_top'); b = a1('s_marker2'); rain_(a, a0('s_jarback'), .06, True); rain_(a1('s_jarback'), a0('s_bikes'), .06, True); rain_(a1('s_bikes'), a0('s_bday'), .07, True); rain_(a1('s_bday'), b, .06, True); X.add(doorslam(.4), a + .02, .08); pad_('C2 G2 D3 G3', a, a1('s_feet'), .11, 700); a, b = at('s_feet'); [X.add(creak(.35, 420, 460, i), a + .15 + .75 * i, .035) for i in range(2)]; a, b = at('s_phones'); [X.add(filt(mumble(.5, 210 - 60 * (i % 2), 5 + i), [600, 2800], 'band'), a + .1 + .5 * i, .028, .6 * (-1) ** i) for i in range(6)]; X.add(clunk(420, .3), b - .25, .10)
a, b = at('s_ask'); pad_('C3 G3 E4', a, b, .06, 700); a, b = at('s_jarback'); seq(M, a + .1, b - .2, sh(TH, 1), .22, mb, .08); day(a, b, .012, 14); coin_(A('g5', 'jar') + .1, 0, .07); a, b = at('s_bikes'); [X.add(ding(N['A6']), a + .5 + .14 * i, .05) for i in (0, 1)]; [X.add(tick(2400), a + .055 * i, .025) for i in range(int((b - a) / .055))]; muzak(a, b, .9, .2, 2)
a, b = at('s_silence'); X.add(woodcreak(.5), a + 2.2, .012) ; a, b = at('s_bday'); [X.add(clap(), a + .1 + .29 * i, .05, .5 * (-1) ** i) for i in range(6)]; X.add(projector(b - a), a, .03); X.add(clunk(300, .2), A('d8', 'slide') - .25, .10); X.add(partyhorn(.7, 220.0) * np.linspace(1, .2, len(partyhorn(.7, 220.0))), a + .2, .03)
a, b = at('s_badidea'); w = A('g7', 'idea') - .1; pad_('C3 E3 G3 C4', w, b + .2, .08, 900); M.add(mb(N['C5'], 1), w, .09); M.add(mb(N['E5'], 1), w + .22, .09); M.add(mb(N['G5'], 1.4), w + .44, .09); M.add(bassoon(N['C2'], .3), A('g7', 'one') + .3, .10)
a, b = at('s_yeah'); pad_('F2 C3 A3 E4', a, a1('s_marker2') + .1, .09, 900); a, b = at('s_marker2'); w = A('g9', 'takes'); X.add(cork(), w + .14, .13); [M.add(strs(N[k], 1.4), S1('g9') + .05, .045) for k in ('G3', 'B3', 'D4', 'G4')]; [M.add(mb(N[k], 1.0), S1('g9') + .1 + .14 * i, .08) for i, k in enumerate(('C5', 'E5', 'G5', 'C6'))]
# ================= 8. fifty cents =================
a, b = at('s_crash'); w = A('h1', 'fifty') + .05; X.add(brassbell(), a + .05, .07); band(a + .15, A('h1', 'down') - .05, .15, ((rd, .07), (bs, .12)), drums=3, semi=3); chatter_(a, w, .03, 15); X.add(slide_whistle(1300, 180, .7), w - .75, .06); X.add(sonic(), w, .30); M.add(orch_hit(N['C3'], .7), w, .22); x = crowd(b - w, 16); x = x.mean(1) if np.ndim(x) > 1 else x; X.add(x, w + .05, .11)
a, b = at('s_fruit'); [X.add(whoosh(.12), a + .07 * i, .06) for i in range(5)]; X.add(tap(200), a + .48, .22); X.add(splat(.5), S1('h1') + .0, .09)
a, b = at('s_banks'); pr = [A('h2', 'bank') - .15, A('h2', 'bigger') - .15, A('h2', 'parking') - .2]; [(X.add(stamp_(), t, .24), thud(t, .24), ching(t + .1, .05)) for t in pr]; band(a, A('h2', 'nobody') - .1, .15, ((bs, .14), (rd, .06)), drums=2, semi=1); g0 = A('h2', 'noon'); X.add(sweep(220, 60, pr[2] - g0) * adsr(pr[2] - g0, .1, .2), g0, .08); X.add(rub(pr[2] - g0, 60, 400), g0, .14); X.add(carhorn := honk(420, .18), pr[2] + .5, .05); X.add(honk(520, .14), pr[2] + .85, .04)
a, b = at('s_ricklost'); X.add(howl(330, .8), a + .1, .035); M.add(bassoon(N['C2'], .5), S1('h3') if False else a + 1.55, .16); a, b = at('s_stickers'); [(X.add(rub(.09, 1800, 6000), a + .35 + (b - a - .7) * i / 9, .06), M.add(mb(N[k], .7), a + .35 + (b - a - .7) * i / 9, .07)) for i, k in enumerate(('C6', 'B5', 'A5', 'G5', 'F5', 'E5', 'D5', 'C5', 'B4'))]; X.add(sniff(2), b - .7, .05)
a = a0('s_sunback'); day(a, a1('s_thinks'), .016, 20); pad_('C3 G3 E4', a, a0('s_three2') + .2, .09, 1200); [M.add(uk(N[k], .8), a + .5 + .18 * i, .08) for i, k in enumerate(('G4', 'C5', 'E5', 'G5'))]; a, b = at('s_three2'); band(a, S1('k1') + .15, .20, ((mb, .10), (uk, .07)), low=pz, lowg=.12); a, b = at('s_sell'); band(a, a0('s_nickelpalm') - .1, .20, ((bs, .14), (uk, .06)), drums=1, lowg=.18); w = A('k2', 'mailman') - .2; X.add(rub(.3), w, .06); coin_(A('k2', 'nickel') + .1, 2, .10); feet(w + .9, b, 3.8, .07)
a, b = at('s_nickelpalm'); coin_(a + .1, 2, .08); a, b = at('s_nickelface'); X.add(leaves(1.0), a + .3, .015); [M.add(bassoon(N[k], d), S1('k3') - 1.0 + t, .0) for k, t, d in (('C2', 0, .2),)]; M.add(bassoon(N['C2'], .5), S1('k3') + .06, .18)
a, b = at('s_count'); [coin_(A('k4', 'she', j + 1) + .02 + .13 * i, i, .08) for j in (0, 1) for i in range(4)]; a, b = at('s_pourit'); pourit(a + .5, max(.5, b - a - .85), .12); seq(M, a, b, sh(TH, 1), .24, mb, .06); a, b = at('s_cold'); X.add(shimmer(nt('C5 E5 G5 C6 E6')), a + .05, .08); [M.add(strs(f, 1.6), a, .05) for f in nt('C4 E4 G4 C5')]; a, b = at('s_lifts'); [M.add(strs(f, b - a - .2), a + .1, .045 + .01 * i) for i, f in enumerate(nt('F3 A3 C4 F4'))]
w = a0('s_saltface'); X.add(gulps(1), w + .25, .12)                                        # and then nothing at all
a, b = at('s_salt'); M.add(bassoon(N['C2'], .8), S1('k6') + .12, .20); X.add(gated(.2) if 0 else rub(.5, 2500, 8000), a + .3, .03); a, b = at('s_nobody1'); [(X.add(splashing(.5, .5, i), a + (b - a) * i / 3 + .08, .06), M.add(bassoon(N[k], .25), a + (b - a) * i / 3 + .02, .14)) for i, k in enumerate(('C3', 'A2', 'F2'))]; a, b = at('s_deadbush'); X.add(leaves(.6), A('k7', 'ever'), .05); X.add(tick(900), A('k7', 'ever') + .65, .05)
a, b = at('s_isgood'); M.add(mb(N['G5'], 1.4), S1('d10') + .04, .06); a, b = at('s_thinks'); [M.add(reverb(epiano(N[k], 2.0), 1.4, .4, 3600, .3), a + .4 + 1.15 * i, .09) for i, k in enumerate(('C4', 'E4', 'A4', 'G4'))]; a, b = at('s_finish'); w = S1('k8') - .1; X.add(gulps(4, .26), a + .45 if w - a < .8 else w - .5, .10); X.add(gulps(2, .3), w + .55, .09)
a = a0('s_best'); [M.add(strs(f, S1('d11') - a + .2), a + .1, .035) for f in nt('F3 A3 C4 E4')]; a, b = at('s_smile'); band(a, a0('s_free') - .1, .20, ((mb, .10), (uk, .07), (strs, .03)), low=pz, lowg=.13); a, b = at('s_fill'); pourit(a + .5, max(.5, b - a - .9), .12)
a = a0('s_last'); day(a0('s_smile'), TOT, .014, 22); seq(M, a + .1, A('k11', 'unfortunately') - .45, sh(TH, 1), .20, mb, .08); seq(M, a + .1, A('k11', 'unfortunately') - .45, LO, .20, pz, .10)
w = S1('k11'); [M.add(mb(N[k], 1.2), w + .10 + .20 * i, .10) for i, k in enumerate(('F5', 'E5', 'D5', 'B4'))]; M.add(mb(N['Cs5'], 1.6), w + 1.02, .12); M.add(bassoon(N['C2'], .5), w + 1.02, .20); X.add(gulps(1), w + 1.42, .13)
if __name__ == '__main__':
    mixdown_long(E, 'gl01', V, M, X, B, music=.76, fx=1.35, bed=3.0)
    d = lambda x: 20 * np.log10(np.sqrt((x.astype(np.float64) ** 2).mean()) + 1e-6)
    for (a, f), b in zip(E.SHOTS, E.STARTS[1:]): s = slice(int(a * SR), int(b * SR)); print(f'{f.__name__:14s} {a:7.2f} voice {d(V.b[s]):6.1f} music {d(M.b[s] * .76):6.1f} fx {d(X.b[s] * 1.35):6.1f} bed {d(B.b[s] * 3):6.1f}')
