"""Sound for Long 9. Everything is one tune, the counting rhyme (sound_rhyme.rhyme9), and it knows more than the people do:
the porch in the corn has the notes of the right line four from its first picture on (D, E, F sharp, G sharp, a road that climbs and stops one step below home), the toad has the wrong ones on a tuba.
When Birdie sings the line to its end there is nothing under it. When the chalk becomes the town, every roof is one step of that climb, and the pier is the A it never reached. The whole crossing is on the beat of a hop (.56 s): the feet land where the drum is.
Then "Five", and nothing at all for five beats. The spillway is there from the moment nobody hears it. A hundred years later the same band plays on glass."""
from sound_rhyme import *
import sound_rhyme as R9
import L9 as E
from L9_base import S0, S1, A, Z, CS, TOTAL, BEAT, SB, G, ZOOM, CROSS, SOLO, SINGT, HOMET, FIVET, BELLS, FLASHES, T_CHURCH, T_SUN, MK
from sing_L9 import SONGS, SINGLEAD
from L9_a import SONGT
from L9_b import MOO1, STEP2, TROUTIN
from L9_d import COLT, ROOFT
from L9_e import MOO2
TOT = E.TOTAL; n = int(TOT * SR)
class PeakMix(LongMix):
    """Everything that comes in is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0):
        x = np.asarray(x, np.float64); m = np.abs(x).max()
        if t < 0: x = x[int(-t * SR):]; t = 0
        super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = LongMix(TOT), PeakMix(TOT), PeakMix(TOT), LongMix(TOT)
NAMES = [f.__name__ for _, f in E.SHOTS]; ST = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; st = lambda name: ST[name]
def rng9(a, b, v, **more):
    """The same level for all shots from a to b, with exceptions."""
    i, j = NAMES.index(a), NAMES.index(b); return {q: more.get(q, v) for q in NAMES[i:j + 1] if more.get(q, v) > 0}

# ---------------- voices ----------------
nar = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
ROOM.update(hush=(.7, .13, 4200, .08), birdie=(.6, .12, 4600, .07), mabel=(.5, .10, 5000, .06), mabelsoft=(.9, .22, 4200, .12), todd=(.7, .15, 4800, .08), newkid=(.5, .10, 5000, .06)); GAIN.update(hush=1.05, birdie=1.02, mabel=.98, mabelsoft=1.0, todd=1.06, newkid=.98); EFFECT['hush'] = nar
class Part: TOTAL = E.TOTAL; L = {k: o for k, o in E.L.items() if not o.sung}
put_voices(Part, V)
SGAIN = {'k1': .92, 'b1': 1.0, 'b2': 1.0, 'b4': 1.0, 'b6': 1.08, 'k3': .92, 'k4': 1.0, 'k6a': 1.10, 'k6b': 1.16, 'k7': .96, 'k8': .96, 'o1': 1.0}
def voices_sung():
    for k in SONGS:
        o = E.L[k]; x = np.load(f'audio/L9/{k}_st.npy').astype(np.float64); m = np.abs(x).max(1); act = m > .03; r = np.sqrt((x[act] ** 2).mean()); x = x / r * .125 * SGAIN.get(k, 1.0); x = np.tanh(x * 1.7) / 1.7 * 1.05
        wet, d = {'k1': (.10, .5), 'k3': (.10, .5), 'b6': (.16, 1.4), 'k6a': (.30, 1.6), 'k6b': (.22, 1.6)}.get(k, (.13, .9) if k[0] in 'kb' else (.10, .6)); V.add(reverb(x, d, d * .28, 4400, wet, 7), o.t0)
voices_sung()

# ---------------- beds, by shot ----------------
rain_ = {'o_cow': .95, 'o_match': .95, 'o_four': .55, 'o_title': .95, 'card1': .80, 'b_slide': .85, 'b_phone': .70, 'b_road': .75, 'b_door': .75, 'b_climb': .95, 'b_somebody': .80, 'b_questions': .60, 'b_one': .42, 'b_laugh': .46, 'b_call': .55, 'b_toad': .40, 'card2': .42, **rng9('c_todd', 'c_window', .30, c_water=.24), 'c_quiet': .30, 'g_up': .40, 'g_cow': .70}; rin = {'b_up': .55}
water_ = {**rng9('b_road', 'b_toad', .30, b_door=0, b_up=0), **rng9('c_todd', 'c_window', .50), 'c_quiet': .40, **rng9('card3', 'd_load', .34), 'd_bell': .20, 'd_count': .30, 'd_river': .6, 'd_leave': .5, 'd_gone': .22, 'd_elsewhere': .34, 'd_turn': .28, 'd_todd': .20, 'd_ohno': .2, 'card4': .3, 'e_foot': .6, 'e_corner': .6, 'e_waving': .6, 'e_cheer': .3, 'e_follow': .5, 'e_tanks': .6, 'e_knows': .4, 'e_edge': .4, 'e_nobody': .55, 'e_road': .45, 'e_face': .35, 'e_finish': .5, 'e_sing': .25, 'e_turn': .4, 'e_pier': .4, 'e_where': .3, 'e_flow': .6, 'e_drawn': .25, 'e_look': .3, 'e_first': .4, **rng9('e_cross', 'e_solo', .28), **rng9('e_big', 'e_gap', .42), 'e_town': .3, 'e_back': .4, 'e_run': .5, 'e_five': .16, 'e_home': .4, **rng9('f_todd', 'f_lean', .34, f_tub=0, f_rim=0), 'f_mama': .30}
run_ = {'b_slide': .5, 'b_tub': .30, 'd_week': .55, 'd_river': .9, 'd_wood': .0, 'e_flow': .8, 'f_tub': .22, 'f_rim': .5}; deep = {'c_ball': .9, 'c_dance': .9, 'c_trout': .9, 'c_faces': .45, 'd_wood': 1.0}
roar_ = {'e_edge': .30, 'e_nobody': .16, 'e_road': .17, 'e_face': .17, 'e_finish': .20, 'e_sing': .10, 'e_better': .10, 'e_turn': .20, 'e_pier': .22, 'e_yell': .26, 'e_hear': .75, 'e_bye': 1.0, 'e_where': .30, 'e_flow': .28, 'e_drawn': .10, 'e_look': .10, 'e_first': .12, **rng9('e_big', 'e_gap', .10), 'f_stop': .12, 'f_rim': .26}
wind_ = {**rng9('o_kids', 'a_you', .16, o_chalk=.06, o_match=0, o_four=0, o_title=0, a_lake=.34, a_porch=.36, a_porch2=.34, a_song=.05, a_wrong=.06), **rng9('d_stars', 'd_load', .16), 'd_kids': .10, 'd_gone': .22, 'd_elsewhere': .16, 'e_foot': .2, 'e_ask': .3, 'e_barber': .24, 'e_finish': .14, 'e_sing': .10, 'e_first': .2, 'e_over': .2, 'e_takes': .3, 'e_gap': .4, 'e_five': .30, 'f_sun': .1, 'f_lake': .2, 'g_spring': .2, 'g_you': .14, 'g_tell': .10, 'g_corn': .36, 'g_porch': .36, 'g_spoon': .14, 'g_kids': .14, 'g_lady': .12, 'g_wrong': .08, 'g_drop': .1}
frogs = {**rng9('card3', 'd_load', .55, d_week=.2), 'd_count': .4, 'd_gone': .35, 'd_elsewhere': .3, 'd_turn': .25}; cric = {'g_tell': .5, 'g_corn': .55, 'g_porch': .55, 'g_spoon': .35, 'g_kids': .3, 'g_lady': .45, 'g_wrong': .3}
people = {'c_hall': .5, 'c_window': .5, 'd_mayor': .3, 'd_load': .5, 'e_ask': .55, 'e_barber': .3, 'e_cheer': .5, 'e_tanks': .35, 'e_drawn': .2, 'f_todd': .35, 'f_boats': .4, 'g_spoon': .25}
def lay(levels, src, g, chunk=20.0, xf=.4):
    """A bed that follows the shots. src(seconds, seed) -> samples; only made where somebody hears it."""
    c = by_shot(E, levels).astype(np.float32); on = np.nonzero(c > 1e-4)[0]; t0, t1 = on[0] / SR, on[-1] / SR; a = t0; k = 0
    while a < t1:
        i, j = int(a * SR), min(n, int((a + chunk) * SR) + int(xf * SR))
        if c[i:j].max() > 1e-4:
            y = np.asarray(src((j - i) / SR + .02, k)); y = np.stack([y, np.roll(y, 211)], 1) if y.ndim == 1 else y; y = y[:j - i].astype(np.float32); y = y / (np.sqrt((y ** 2).mean()) + 1e-9) * .10; m = len(y); e = np.ones(m, np.float32); q = max(1, min(int(xf * SR), m // 2)); e[:q] = np.linspace(0, 1, q) if k else 1; e[-q:] *= np.linspace(1, 0, q) if j < n else 1; B.b[i:i + m] += y * (c[i:i + m] * e * g)[:, None]
        a += chunk; k += 1
def air(g=.0026, chunk=24.0):
    """Never quite nothing between two phrases: that sounds like a fault."""
    a = 0.0; k = 0
    while a < TOT:
        i, j = int(a * SR), min(n, int((a + chunk + 1.0) * SR)); y = np.stack([filt(np.random.default_rng(500 + k * 2 + q).normal(0, 1, j - i), [70, 620], 'band') for q in (0, 1)], 1); y = y / y.std(); e = np.clip(np.arange(j - i) / SR, 0, 1) if k else np.ones(j - i); e = e * (np.clip((j - i - np.arange(j - i)) / SR, 0, 1) if j < n else 1); B.b[i:j] += (y * (g * np.sqrt(e))[:, None]).astype(np.float32); a += chunk; k += 1
def murk(d, k): y = np.asarray(bubbling(d, int(5 * d), 160, 620, 70 + k)); w = filt(np.random.default_rng(80 + k).normal(0, 1, int(d * SR)), [40, 210], 'band'); m = min(len(y), len(w)); return y[:m] * .7 + (w[:m] / np.abs(w).max())[:, None] * .8
def beds():
    """How loud (rms) at level 1: rain .30, water .16, and so on (a voice is about .15 x 1.0)."""
    air(); lay(rain_, lambda d, k: rainfall(d, 21 + k), .30); lay(rin, lambda d, k: rainfall(d, 31 + k, True), .24); lay(water_, lambda d, k: lapping(d, 5 + k), .16); lay(run_, lambda d, k: riverrun(d, 8 + k), .20); lay(deep, murk, .22); lay(roar_, lambda d, k: roar9(d, k), .55); lay(wind_, lambda d, k: polewind(d, k), .16); lay(frogs, lambda d, k: peepers(d, 3 + k), .070); lay(cric, lambda d, k: crickets(d, 4 + k), .060); lay(people, lambda d, k: crowd(d, 6 + k), .10)
import hashlib, os
_key = hashlib.sha1(repr((E.STARTS, NAMES, rain_, rin, water_, run_, deep, roar_, wind_, frogs, cric, people, 3)).encode()).hexdigest()[:12]; _bf = f'audio/L9/_bed_{_key}.npy'      # the beds take a minute, so they are kept
if os.path.exists(_bf): B.b[:] = np.load(_bf)
else: beds(); np.save(_bf, B.b)

# ---------------- small sounds ----------------
def thud(t, g=.5, f=60, pan=0): X.add(thump(f), t, g, pan); X.add(filt(white(.12), [150, 1200], 'band') * decay(.12, .03), t, g * .5, pan)
def tag_(t, f=420, g=.10, pan=0): X.add(pop(f), t, g, pan); X.add(filt(white(.05), [300, 2200], 'band') * decay(.05, .012), t + .02, g * .7, pan)
def good(t, g=.07, pan=.2): X.add(ding(1760), t, g, pan); X.add(pop(600), t, g * 1.5, pan)
def pen_(t, d=.2, g=.045, pan=.1, s=1): X.add(chalk9(d, s), t, g, pan)
def drone(ms, t0, t1, g=.10, a=.8, r=.8, cut=900): d = t1 - t0; M.add(pad([hz(m) for m in ms], d, min(a, d * .45), min(r, d * .45), cut, .005), t0, g * 1.5)
def low(t, g=.30, m=33, d=1.6): M.add(np.tanh(filt(tone(hz(m), d, (1, .7, .5, .3, .2)), 300) * 1.4) * decay(d, d * .33, .006), t, g); X.add(boom(d, hz(m) * .95), t, g * .7)
def pz(m, t, g=.13, pan=0): M.add(norm(pizz(m, .5, m)), t, g, pan)
def vl(ms, t, d=1.6, g=.12, a=.05, br=.5, trem=0.0): M.add(strings(list(ms), d, 3, br, trem, att=a), t, g)
def gl(m, t, g=.10, pan=.2, d=2.2): M.add(reverb(glass(hz(m), d), 2.4, .8, 5200, .6, 23), t, g, pan)
def har(ms, t, g=.12, gap=.05, d=2.4): [M.add(reverb(norm(harp(hz(m), d, i + 1)), 2.0, .6, 4200, .5, 19), t + i * gap, g / (1 + .2 * (len(ms) - 1)), -.15 + .3 * i / max(1, len(ms) - 1)) for i, m in enumerate(ms)]
def bsn_(ms, t, g=.10, d=.22, gap=.17): [M.add(reverb(bassoon(hz(m), d), .8, .2, 4000, .2), t + gap * i, g) for i, m in enumerate(ms)]
def tub(ms, t, g=.14, d=.36, gap=.30): [M.add(reverb(tuba(hz(m), d), .9, .2, 1800, .16), t + gap * i, g) for i, m in enumerate(ms)]
def toy_(ms, t, g=.12, gap=.30, wet=.35, pan=0): [M.add(reverb(toyp(hz(m), 1.4), 1.6, .5, 5200, wet, 29), t + gap * i, g, pan) for i, m in enumerate(ms)]
def feet_(ts, g=.10, pan=0, low_=.9):
    for i, q in enumerate(ts): X.add(footfall(np.random.default_rng(i + 5), low_), q, g * (.85 + .15 * (i % 2)), pan)
def splash_(t, g=.2, size=1.0, pan=0, far=0.0): y = np.asarray(bigsplash(1.6 + .6 * size, 12 + int(t) % 5)); X.add(y if far < .1 else np.stack([filt(y[:, j] if y.ndim == 2 else y, 1500 - 900 * far) for j in (0, 1)], 1), t, g, pan)
_creak = np.asarray(woodcreak())
def wood(t, g=.10, seed=3, pan=0, slow=1.0): X.add(resample_poly(_creak, int(100 * slow), (100, 105, 111)[seed % 3]), t, g, pan)
def moo_(t, g=.4, d=1.5, pan=0, **k): X.add(moo9(d=d, **k), t, g, pan)
def cowbell(t, g=.05, pan=.3): X.add(reverb(sum(a * np.sin(2 * np.pi * f * T(.35)) * decay(.35, q) for f, a, q in ((587, 1, .07), (845, .8, .05), (1410, .4, .03))), .7, .2, 4200, .25, 5), t, g, pan)
def music(x, t0, length, db, auto=None, a=.02, r=.30):
    """db: how loud it is on average, in the finished mix, while it plays. auto: [(second of the film, more or less dB)]."""
    x = np.asarray(x, np.float32); x = x if x.ndim == 2 else np.stack([x, x], 1); m = max(1, int(length * SR)); q = np.sqrt((x[:m] ** 2).mean()) + 1e-9; k = np.arange(len(x)) / SR; e = np.clip(k / a, 0, 1)
    if auto: e = e * 10 ** (np.interp(t0 + k, [p for p, _ in auto], [v for _, v in auto]) / 20)
    if r and len(x) > int((length + r) * SR): e = e * np.clip((length + r - k) / r, 0, 1)
    LongMix.add(M, x * e[:, None].astype(np.float32), t0, 10 ** (db / 20) / .80 * 1.21 / q)
def seg(t0, t1, db=-29.0, lines=('1', '2', '3', '5'), beat=.52, start=0.0, a=.02, r=.35, auto=None, treat=None, **k):
    """The rhyme from t0 to t1; beat `start` of the list of lines is at t0, and the list goes round."""
    nb = (t1 - t0) / beat; q = int(math.ceil((start + nb) / 4 - 1e-6)); L_ = [lines[i % len(lines)] for i in range(q)]; x = rhyme9(L_, beat, b0=start, b1=start + nb, **k); x = treat(x) if treat else x; music(x, t0, t1 - t0, db, auto, a, r)
SUNNY9 = dict(lead=('toy', 'glock'), comp='uke', low_='pizz', perc=('clap', 'shake')); TODD9 = dict(lead=('tuba',), comp='pah', perc=('block',)); OLDL = dict(lead=('acc',), comp='arp', low_='upr')
def en(y, a=.02, r=.3):
    """Fade in and out, one channel or two."""
    y = np.asarray(y, np.float64); k = np.arange(len(y)) / SR; e = np.clip(k / a, 0, 1) * np.clip((len(y) / SR - k) / r, 0, 1); return y * (e if y.ndim == 1 else e[:, None])
def rainstart(t, k=1.0): X.add(en(rainfall(2.6, 77), 2.0, .1), t, .10 * k)

# ================ the opening ================
drone((33, 45, 52), 0, 3.35, .09, .6, .3); X.add(thunder(3.2, far=.25), FLASHES[0], .30); [cowbell(q, .035) for q in (.35, 1.9, 2.7)]
a, b = st('o_kids'); seg(a, b, -26.5, ('1', '2'), .50, auto=[(a, 0), (A('h1', 6) - .1, 0), (A('h1', 7) - .04, -5), (A('h1', 8) - .15, -5), (A('h1', 8), 0)], **{**SUNNY9, 'perc': ('rope', 'clap')}); feet_(np.arange(a + .1, b - .1, .50), .10, .1); X.add(whoosh(.2), a - .06, .08)
a, b = st('o_chalk'); seg(a, A('h2', 12) - .02, -29.0, ('3', '5'), .50, lead=('toy',), comp='uke', low_='pizz', r=.06, auto=[(a, 0), (A('h2', 4) - .14, 0), (A('h2', 4) - .06, -10), (A('h2', 5) + .04, -10), (A('h2', 5) + .20, 0)]); [pen_(a + .1 + q * 2.0, .19, .05 if not -.2 < a + .1 + q * 2.0 - A('h2', 4) < .6 else .018, -.1 + .3 * (i % 3) / 3, i) for i, q in enumerate(np.linspace(0, .93, 10))]; bsn_((57, 54, 49), A('h2', 12) + .02, .09, .16, .15)
a, b = st('o_match'); q = a + .24; X.add(whoosh(.35), a - .02, .10); low(q, .30, 33, 2.2); X.add(thunder(3.4, 731), FLASHES[1], .40); seg(q, b - .1, -30.0, ('1',), 1.08, lead=('mbox',), mn=True, pads=.7); moo_(S1('h3') + .02, .10, .75, .1, f1=185); cowbell(A('h3', 10) - .1, .04)
a, b = st('o_four'); [toy_((m,), a + .30 + .50 * i, .10, wet=.6, pan=-.3 + .2 * i) for i, m in enumerate((76, 76, 72, 69))]; drone((33, 45), a, b, .07, .3, .1); [X.add(drip(900 + 140 * i), a + .5 + .37 * i, .035, -.6 + .25 * i) for i in range(5)]
q = S0('title') + .02; low(q - .10, .34, 33, 2.4); seg(q, st('a_lake')[0] - .05, -20.5, ('1',), .56, lead=('tuba', 'str', 'glock'), mn=True, pads=1.3, perc=('drum', 'stomp'), comp='stab', r=.5); X.add(thunder(3.0, 733, .6), FLASHES[2], .36)

# ================ the town ================
a, b = st('a_lake'); q = A('a1', 10) - .12; seg(a, q, -28.0, ('1', '2'), .52, lead=('whistle',), comp='uke', low_='pizz', perc=('shake',), r=.05, auto=[(a, 2), (a + .3, 0)]); feet_(np.arange(a + .15, a + 1.9, .35), .05, -.2); X.add(en(polewind(2.2, 5), .3, .9), q, .10); X.add(rub(.9, 500, 2600), q + .3, .025, .3); [X.add(chirps(3 + i, 3300 + 300 * i, 4), p, .022, -.5 + .5 * i) for i, p in enumerate((a + .6, a + 2.7, b - .8))]
a, b = st('a_brick'); seg(a, b, -28.0, ('1', '2', '3'), .52, lead=('mel',), comp='uke', low_='upr', perc=('clap', 'shake')); [(tag_(a + .5 + .16 * i, 380 + 50 * i, .07, -.4 + .11 * i), pz((57, 59, 61, 62, 64, 66, 68, 69)[i], a + .5 + .16 * i, .07)) for i in range(8)]
a, b = st('a_ladder'); seg(a, b, -29.0, ('5',), .60, lead=('clar',), comp='pah', low_='tuba'); X.add(clank(620, .4), A('a2', 22) - .05, .07, -.1); tag_(A('a2', 22), 460, .10)
a, b = st('a_toad'); seg(a, b - .05, -27.0, ('W4', 'W4'), .575, **TODD9); X.add(boing(240, .4), A('a3', 4) - .08, .06); tag_(A('a3', 6) - .08, 360, .08)
a, b = st('a_porch'); seg(a, st('a_porch2')[1], -29.0, ('R4', 'R4'), (st('a_porch2')[1] - a) / 8, lead=('mel',), comp='arp', pads=.7, room=2.4); [X.add(chirps(9 + i, 2900 + 260 * i, 5), p, .018, .5 - .5 * i) for i, p in enumerate((a + 1.2, a + 4.6))]; wood(A('a4', 19) - .1, .03, 2, .3)
a, b = st('a_hop'); seg(a, b - .1, -28.0, ('1', '3'), .55, **{**SUNNY9, 'perc': ('rope', 'clap')}); feet_(np.arange(a + .1, b - .15, .55), .08, 0); q = A('a5', 5) - .1; X.add(reverse_swell(np.asarray(strings((57, 61, 64), .9, 3))[:, 0], .6, .3), q - .5, .05)
seg(SONGT, st('a_birdie')[0] - .05, -26.0, ('1', '2', '3', 'W4', '5'), SB, lead=('toy',), comp='uke', low_='pizz', perc=('claps', 'stomp'), gl=.7); feet_([SONGT + SB * i for i in range(17)] + [SONGT + SB * 17.6], .12); [[pen_(SONGT + SB * (4 * j - .7 + .24 * i), .13, .045, .3, i + j) for i in range(4)] for j in range(5)]
a, b = st('a_birdie'); seg(a + .1, S1('a6') + .05, -30.0, ('1', '2'), .74, **OLDL); [wood(p, .022, i, .1) for i, p in enumerate(np.arange(a + .4, b, 1.65))]; tag_(A('a6', 11), 520, .10, .2)
a, b = st('a_wrong'); q = S0('m1'); X.add(whoosh(.18), q - .10, .09, .3); tag_(q, 620, .13, .4); bsn_((57, 52), S1('m1') + .10, .08, .16, .17)
a, b = st('a_you'); seg(a, A('a7', 13) - .02, -28.0, ('1', 'W4'), .52, lead=('whistle', 'toy'), comp='uke', low_='pizz', perc=('clap', 'shake'), r=.05); tag_(A('a7', 7) + .6, 560, .10, .3); bsn_((50, 47, 45), A('a7', 13) + .02, .09, .15, .15)
a, b = st('a_rain'); X.add(drip(980), a + .22, .16, .05); [X.add(drip(700 + 90 * ((i * 5) % 9)), a + .5 + 2.0 * (i / 22) ** .7, .03 + .003 * i, -.7 + 1.4 * ((i * 7) % 11) / 11) for i in range(22)]; toy_((76, 73, 71, 69), a + .30, .09, .52, .8); rainstart(b - 1.9); X.add(thunder(3.0, 727, far=.8), S1('a8') + .35, .30)

# ================ night one ================
def card_(k, notes, g=.23):
    """Chalk, and the first notes of the line of this night, in minor."""
    t = CS[k]; X.add(whoosh(.22), t - .04, .10); low(t + .05, g, 33, 2.4); [pen_(t + .15 + .10 * i, .10, .05, -.4, i) for i in range(8)]; [M.add(reverb(norm(mbox(hz(m + 12), 1.8)), 2.2, .7, 4600, .6, 21), t + .85 + .42 * i, .11, -.2 + .1 * i) for i, m in enumerate(notes)]
card_(1, (64, 64, 64, 60)); drone((33, 45, 52), CS[1], st('b_slide')[0] + .3, .08, .6, .5); tag_(S0('n1a') + .55, 420, .08, .5)
a, b = st('b_slide'); s = A('n1a', 16) - .1; vl((45, 48, 52, 57), a, s - a + .1, .10, .6, .5, .7); X.add(avalanche(2.6, (0, .5, 1, 1, .7, .3, .1)), s - .1, .55); X.add(boom(1.8, 40), s + 1.12, .46); splash_(s + 1.1, .30, 1.4)
a, b = st('b_tub'); p = A('n1b', 13) - .45; seg(a, p + .3, -29.0, ('W4', '5'), .60, lead=('bsn',), low_='pizz', perc=('block',), r=.06); X.add(slide_whistle(1250, 420, .40), p, .035, -.2); X.add(cork(), p + .42, .22, -.2); thud(p + .44, .22, 70, -.2); X.add(bubbling(1.5, 16, 200, 620, 9), p + .55, .08); tag_(A('n1b', 1), 420, .08, -.1); tag_(A('n1b', 5), 520, .08, .4); tub((40,), p + .46, .13, .7)
a, b = st('b_phone'); [X.add(warn9(1), p, .085) for p in (a + .02, a + 1.10, a + 2.15)]; [X.add(filt(motor(.34, 46, 46, .4), 300), p + .02, .16) for p in (a + .02, a + .55, a + 1.10, a + 1.65, a + 2.15)]; vl((45, 48, 52, 56), a, b - a + .1, .10, .05, .6, .8)
a, b = st('b_road'); X.add(en(motor(2.1, 46, 34, .5), .08, .25), a, .15, -.3); X.add(wetskid(.7), a + 1.45, .11, 0); drone((33, 40, 44), a + 2.0, b, .085, .5, .5); [tag_(a + 2.2 + .22 * i, 330 + 60 * i, .09, .2 + .15 * i) for i in range(3)]; q = A('n1c', 31) - .05; tag_(q + .1, 460, .10, .2); X.add(en(motor(1.8, 30, 52, .6), .2, .8), q + .2, .15, -.2); X.add(wetskid(.5), q + .22, .06)
a, b = st('b_door'); q = A('n1d', 6) - .1; [X.add(knocks(2, .20), p, .24, -.3) for p in (a + .12, a + .62)]; X.add(creak(.5, 210, 300), A('n1d', 4) - .15, .06, -.3); seg(q, b, -28.0, ('1',), .42, **{**TODD9, 'perc': ('stomp', 'block')}); feet_(np.arange(q + .05, b, .42), .10, 0); [wood(q + .2 + .84 * i, .035, i) for i in range(3)]; X.add(whoosh(.25), A('n1d', 10) - .15, .06, .1)
a, b = st('b_up'); q1, q2 = A('n1e', 12) - .1, A('n1e', 21) - .1; seg(a, b - .1, -31.0, ('3', 'W4'), 1.12, lead=('cello',), mn=True, pads=.7); [X.add(bubbling(1.1, 9, 180, 520, 20 + i), a + 1.0 * i, .05, .2) for i in range(9)]; feet_(np.arange(a + .3, a + 2.6, .30), .08); X.add(buzz(), q1 + .12, .09); X.add(slosh(1.2, 3, 1.2), q2 + .1, .12); low(A('n1e', 28) - .05, .18, 32, 1.8); wood(q1 + 1.2, .04, 4)
a, b = st('b_climb'); X.add(creak(.5, 190, 260), a + .05, .06); thud(a + .35, .22, 80); X.add(whoosh(.5), a + .1, .08); wood(a + .9, .05, 2)
a, b = st('b_somebody'); drone((33, 45), a, MOO1 - .05, .06, .6, .1); cowbell(a + .55, .05, .4); moo_(MOO1, .60, 1.577, .15); [cowbell(MOO1 + 1.7 + .3 * i, .03, .3) for i in range(1)]
a, b = st('b_questions'); [(tag_(a + .5 + .28 * i, 360 + 60 * i, .09, .1 + .15 * i), pz((57, 60, 64, 69)[i], a + .5 + .28 * i, .11)) for i in range(4)]; q = A('n1g', 6) - .12; X.add(chewing(1.6, 3.2), q + .1, .085); cowbell(q + .9, .035); pz(45, q, .14)
a, b = st('b_one'); drone((33, 45, 52, 57), a, b + .1, .07, 1.0, .6); wood(a + 1.1, .022, 1, .2)
a, b = st('b_laugh'); q = A('n1h', 3) + .25; L1_ = np.arange(a + .15, q - .1, .19); X.add(laughter(list(L1_), 'him', 3), L1_[0] - .16, .13, -.3); X.add(laughter(list(L1_ + .07), 'him', 8, p0=330, size=.95), L1_[0] - .09, .10, .3); X.add(thunder(2.6, 741, far=.4), FLASHES[4], .36); drone((32, 33, 45), q + .2, b + .2, .09, .5, .4); X.add(heart(), q + .75, .16); X.add(heart(), q + 1.55, .14)
a, b = st('b_call'); w = A('n1i', 14) - .3; [X.add(dtmf(*p_), a + .05 + .16 * i, .05, .3) for i, p_ in enumerate(((852, 1477), (697, 1209), (697, 1209)))]; X.add(pop(500), A('n1i', 5), .08); [X.add(tone(440, .5, (1, .3)) * adsr(.5, .02, .05), a + .9 + 1.1 * i, .018, .3) for i in range(2)]; X.add(flint(1.0), w - .05, .10, -.1); [gl((69, 73, 76, 81, 85)[i], w + .5 + .2 * i, .07, (.5, -.6, .1, -.4, .6)[i]) for i in range(5)]; drone((45, 52, 57), w, b + .2, .07, .6, .5)
a, b = st('b_toad'); bt = (A('n1j', 15) - a) / 5; seg(a, a + 6 * bt, -31.5, ('3', 'R4'), bt, lead=('acc',), low_='upr', r=.4); q = A('n1j', 13) - .05; tag_(q, 440, .08, -.2); bsn_((50, 47), A('n1j', 20) - .02, .08, .2, .22); drone((33, 40), S1('b3') + .1, b, .08, .5, .3)

# ================ night two ================
card_(2, (64, 64, 64, 60)); q0, q1 = S0('n2a') + 1.6, Z('n2a', 14); [X.add(click(1100 + 60 * (i % 5)), q0 + (q1 - q0) * (i / 40) ** .8, .035, .4) for i in range(41)]; [splash_(q0 + 1.0 * i, .05, .8, -.4 + .3 * i, .5) for i in range(4)]; low(A('n2a', 15) - .05, .20, 33, 2.0); drone((33, 45, 48), CS[2], st('c_todd')[0], .075, .8, .4)
a, b = st('c_todd'); seg(a, b - .05, -28.0, ('1', 'W4', '2', '5'), .56, **TODD9); X.add(brassbell(1500, .9, 3, .16), A('n2b', 1) - .1, .05, .3); [(X.add(pop(420 + 90 * i), A('n2b', w_) - .1, .12), X.add(whoosh(.14), A('n2b', w_) - .2, .05)) for i, w_ in enumerate((11, 14))]; [X.add(pop(500 + 60 * (i % 3)), A('n2b', 16) + .31 * i, .06) for i in range(5)]; X.add(rowing9(3.2, 1.5), a + .1, .11, -.2)
a, b = st('c_tank'); seg(a, b, -30.0, ('2', '5'), .60, lead=('clar',), comp='pah', low_='tuba'); X.add(rowing9(b - a, 1.6, 9), a, .11, .1); tag_(A('n2c', 15) - .05, 440, .10, .2); X.add(tankbong(110, 1.0), A('n2c', 15) + .1, .08, .2)
a, b = st('c_ladies'); q = STEP2; X.add(boing(170, .5), q, .10, -.2); X.add(whoosh(.8), q + .1, .12); X.add(tankbong(74, 1.6), q + 1.0, .36, .3); splash_(q + 1.0, .36, 1.3, .3); cowbell(q + 1.05, .07, .3); X.add(gasp(.4), q + .2, .06, -.5)
a, b = st('c_jackets'); seg(a, b, -29.0, ('1',), .56, lead=('clar', 'tuba'), comp='pah', low_=None); X.add(buckle(), a + .4, .10, -.2); X.add(zipper(.4), a + .9, .05, .2); q = A('n2d', 5) - .1; [(tag_(q + .35 + .16 * i, 400 + 70 * i, .09), pz((57, 61, 64, 69)[i], q + .35 + .16 * i, .11)) for i in range(4)]
a, b = st('c_water'); drone((33, 34, 45), a, b, .085, .6, .4); [X.add(slosh(1.0, 3 + i, .8), A('n2e', w_) - .1, .09, -.4 + .4 * i) for i, w_ in enumerate((8, 13, 15))]; X.add(clank(210, .5), A('n2e', 8), .07, -.4); X.add(clink(2700), A('n2e', 13) + .05, .07, 0); X.add(clink(3300, 3), A('n2e', 13) + .22, .05, .1); X.add(drain(1.1, 420, 140), A('n2e', 16) + .05, .12, .5); tub((40, 33), A('n2e', 16) + .10, .10, .35, .34)
a, b = st('c_hall'); X.add(rowing9(b - a, 1.6, 11), a, .10, -.4); seg(a, st('c_ball')[0], -32.0, ('1', '2'), 1.75, lead=('epiano',), comp='waltz'); X.add(shimmer([hz(m) for m in (81, 85, 88)], .06, 1.2), A('n2f', 17) - .05, .025, .1)
# the ballroom still plays
a, b = st('c_ball'); w1 = seg_w = st('c_trout')[0]; X.add(np.asarray(under(np.asarray(splashing(1.2, 1.2, 5)), 500)), a - .04, .22); bt = 1.72; k_ = int((w1 - a) / bt * SR); x_ = rhyme9(['1', '2', '1'], bt, ('epiano', 'str'), 'waltz', 'waltz', pads=.4, b1=(w1 - a) / bt, seed=4); y_ = under9(x_); music(y_ * .62 + .38 * np.pad(filt(x_.T, 1500).T, ((0, max(0, len(y_) - len(x_))), (0, 0)))[:len(y_)], a, w1 - a, -24.5, [(a, -1), (a + 4, 0), (w1 - 1.0, 1), (w1, 1)], .5, .5); [X.add(under(np.asarray(_creak), 700), p, .07, q) for p, q in ((a + 2.4, -.4), (a + 6.2, .5))]
X.add(underwater(slosh(1.4, 6, 1.2), 700), TROUTIN - .1, .14, .6); low(S1('n2i') + .06, .10, 38, .9); a, b = st('c_faces'); toy_((57,), S0('m2') + .02, .05, wet=.8); X.add(gasp(.5), a + .05, .05, -.3); X.add(gasp(.4, 3), a + .12, .04, .4)
a, b = st('c_quiet'); drone((33, 34), a + .4, b - .2, .07, 1.5, 1.2); [M.add(reverb(norm(mbox(hz(m), 1.8)), 2.4, .8, 4200, .7, 22), S1('n2j') + .08 + .42 * i, .08) for i, m in enumerate((76, 76))]; wood(a + 2.8, .03, 5)

# ================ night three ================
card_(3, (64, 64, 64, 60), .19); a, b = st('d_stars'); vl((45, 52, 57, 61, 64, 71), a - .3, b - a + 1.2, .11, 1.4, .8, .15); [gl(m, a + .3 + .42 * i, .06, -.5 + .15 * i) for i, m in enumerate((88, 85, 83, 81, 85, 90, 88))]; [X.add(shimmer([hz(m) for m in (100, 97, 95, 93)], .05, 1.0), a + p, .022, .3) for p in (.7, 2.4)]
a, b = st('d_week'); drone((33, 40, 45), a, b, .08, .6, .4); [(X.add(slosh(.9, 10 + i, .7), a + .4 + 1.05 * i, .07, .4 - .2 * i), X.add(filt(white(.22), [900, 5200], 'band') * adsr(.22, .05, .12), a + .5 + 1.05 * i, .04, .4 - .2 * i), pz((57, 55, 52, 48)[i], a + .45 + 1.05 * i, .09)) for i in range(4)]
a, b = st('d_church'); q8, q1, qt = A('n3b', 5) - .05, A('n3b', 10) - .05, A('n3b', 17) - .1; [(tag_(q8 + .085 * i, 380 + 50 * i, .06, -.3 + .08 * i), pz((57, 59, 61, 62, 64, 66, 68, 69)[i], q8 + .085 * i, .07)) for i in range(8)]; X.add(toll9(far=.55), q1 + .58, .09, -.1); X.add(slide_whistle(420, 1200, .32), qt, .030); tag_(qt + .2, 620, .08, .2); drone((45, 52, 57), a, b, .065, .8, .4)
a, b = st('d_mayor'); qh = A('n3b', 23) - .05; X.add(slide_whistle(1500, 500, .26), qh, .035); X.add(pop(300), qh + .27, .16); thud(qh + .28, .14, 110); q = S0('t2'); seg(q - .05, b, -27.0, ('5',), .42, lead=('tuba', 'mel'), comp='pah', perc=('stomp',)); X.add(shouting('L9', 1.0, 3), S1('t2') + .02, .07)
a, b = st('d_load'); seg(a, b - .05, -29.5, ('2', '5'), .52, lead=('bsn',), comp='pah', low_='pizz', perc=('block',), r=.05); [X.add(tankbong(100 + 14 * i, .7), a + .5 + .62 * i, .07, .3) for i in range(4)]; feet_(np.arange(a + .1, b, .26), .05); X.add(giggles_ := pip_pip(2300, 2), A('n3c', 6), .012, .3)
for i, (q, g) in enumerate(BELLS[:4]): X.add(toll9(far=0 if i < 2 else .32), q, (.50, .46, .28, .26)[i], (0, 0, -.35, -.35)[i])
a, b = st('d_bell'); [X.add(creak(.7, 160, 210, 3 + i), a + .05 + 1.5 * i, .05, -.2) for i in range(2)]; drone((33, 40), BELLS[0][0], b, .06, .8, .3)
a, b = st('d_count'); q2 = A('n3d', 3) - .1; [X.add(tick(1500 + 20 * (i % 4)), a + .1 + (q2 - a - .2) * i / 15, .030, -.3 + .04 * i) for i in range(16)]; good(q2, .05); drone((32, 33), BELLS[3][0] - .1, b + .1, .08, .4, .2)
a, b = st('d_kids'); X.add(click(1700), a + .02, .10); drone((33, 34, 40), a, b, .075, .5, .3, 500); X.add(breath_in(.6), S0('k3') - .05, .02)
a, b = st('d_river'); q = A('n3e', 4) - .1; drone((33, 40, 45), a, b, .09, .4, .4); [wood(q + .3 + .95 * i, .09 + .02 * i, i, -.1, 1.25) for i in range(4)]; X.add(np.asarray(hullhit(1.0, 4)), q + .1, .20, .2); tag_(A('n3e', 6) - .05, 380, .08, .5); splash_(q + .3, .14, 1.0, .2)
a, b = st('d_wood'); q = A('n3e', 22) - .1; [X.add(under(np.asarray(resample_poly(_creak, 130, 100)), 900), p, .20) for p in (a + .1, a + 1.2)]; X.add(under(np.asarray(crackle_ice(.7, 5, 1.6)), 1400), q - .05, .30); X.add(deep_groan(2.2, 58, 74, 3), q - .05, .24); X.add(np.asarray(bubbling(2.0, 40, 140, 520, 12)), q + .05, .16); X.add(boom(1.4, 44), q, .22); tag_(A('n3e', 21) - .05, 420, .08); tag_(q + .15, 600, .08)
# very politely: a reed organ says amen
a, b = st('d_leave'); q3, q6, q8 = A('n3f', 3), A('n3f', 6), A('n3f', 8); X.add(creak(1.0, 140, 105, 5), q3 - .05, .09, .0); M.add(organ7((38, 50, 57, 62, 66), 1.15, 2), q3 - .05, .13, .0); X.add(deep_groan(1.8, 52, 66, 4), q6 - .15, .20); splash_(q6 + .1, .22, 1.5); M.add(organ7((33, 45, 57, 61, 64), 2.6, 3), q8 - .10, .13, .0); X.add(toll9(far=.45), BELLS[4][0], .20, -.3); [wood(q8 + .5 + .8 * i, .05, i + 1, -.2 - .1 * i) for i in range(2)]
a, b = st('d_gone'); [X.add(toll9(far=.70 + .10 * i), BELLS[5 + i][0], (.20, .15, .11)[i], -.25 - .12 * i) for i in range(3)]; seg(a, b - .1, -32.0, ('3',), 1.40, lead=('vla',), mn=True, pads=.6, a=.6, r=1.2, room=2.6)
a, b = st('d_elsewhere'); q = A('n3i', 13) - .1; bsn_((45, 48, 47, 45), a + .4, .07, .3, .52); pz(33, a + .1, .12); tag_(q, 480, .12); toy_((69, 73, 76), q + .02, .07, .07); thud(q + .28, .10, 120)
a, b = st('d_instr'); q0, q1 = A('n3j', 3) - .05, A('n3j', 5) - .05; X.add(chalk9(.32, 3), q0, .10); X.add(chalk9(.28, 4), q0 + .24, .09); [pen_(q1 + .055 * i, .06, .07, -.3 + .05 * i, i) for i in range(12)]; toy_((57,), a + .1, .07, wet=.7); low(q1, .14, 33, 1.8); vl((45, 52, 56, 59, 64), q1 + .1, b - q1, .09, .5, .5)
a, b = st('d_before'); X.add(shutter(), a + .02, .16); music(oldrecord(rhyme9(['1'], .60, ('acc',), 'pah', 'upr', b1=(b - a) / .60).mean(1)), a, b - a, -28.0, r=.1)
# in case of lake: what a safety film sounds like
a, b = st('d_list'); X.add(liftding(1), a - .02, .10); bt = .55; seg(a, b - .1, -30.5, ('1', '2', '3', 'W4'), bt, lead=(), comp='bossa', low_='upr', perc=('shake',)); q = [a, a + 4 * bt, a + 10 * bt, a + 14 * bt]; [music(rhyme9([nm], bt, ('vibes', 'flute'), wet=.25, b1=m_), p, m_ * bt, -30.0) for nm, p, m_ in zip(('1', '2', '3', 'W4'), q, (4, 4, 4, 4))]; [X.add(ding(1568), p, .06, .4) for p in (A('n3k', 8) + .35, A('n3k', 21) + .3, A('n3k', 27) + .35)]; [X.add(whoosh(.26), A('n3k', w_) - .24, .07, (-.3, .3, -.3)[i]) for i, w_ in enumerate((9, 22, 28))]; X.add(buzz(), A('n3k', 34) + .45, .06); X.add(pop(400), A('n3k', 32) - .1, .10)
a, b = st('d_turn'); qt = A('n3l', 6) - .5; [(X.add(floorboard(.4, 1.2 - .05 * i), qt + .16 * i, .05, -.6 + .15 * i), pz(45 + i, qt + .16 * i, .06, -.6 + .15 * i)) for i in range(9)]; drone((33, 40), a, b, .06, .5, .1); bsn_((45,), A('n3l', 12) - .05, .09, .4)
a, b = st('d_todd'); [X.add(click(1500 + 100 * i), a + .35 + .1 * i, .12, -.7 + .45 * i) for i in range(4)]; tub((38, 37, 35), A('n3l', 17) - .02, .16, .34, .24); tag_(A('n3l', 15) - .05, 380, .08, .4)
a, b = st('d_ohno'); M.add(glide8([(0, 50), (.35, 49), (1.0, 38)], 1.2, 'saw', .4), S1('t3') + .02, .10); tub((33,), S1('t3') + .95, .16, .7)

# ================ night four: the toad ================
card_(4, (62, 62, 62, 59), .21); drone((33, 38, 45), CS[4], st('e_foot')[1], .08, .6, .5); a = st('e_foot')[0]; X.add(slosh(1.2, 21, .9), a + .2, .11); tag_(A('n4a', 7) - .1, 420, .09, .3)
a, b = st('e_ask'); seg(a, b, -30.0, ('W4', '3'), .60, lead=('bsn',), comp='pah', low_='pizz', mn=True); [tag_(a + .25 + .42 * i, 300 + 60 * i, .08, -.5 + .33 * i) for i in range(4)]; bsn_((45, 44), A('n4b', 11) - .02, .08, .25, .28)
a, b = st('e_barber'); [X.add(np.concatenate([click(3600), np.zeros(int(.05 * SR)), click(2700)]), a + .05 + .21 * i, .07, .4) for i in range(8)]; X.add(np.asarray(choir7((45, 57, 61, 67), .85, 2, 4)), a + .05, .10); X.add(np.asarray(choir7((45, 57, 61, 64), .9, 2, 5)), a + .92, .10)
a, b = st('e_corner'); drone((32, 33), a, a + 2.05, .09, .7, .2); [X.add(heart(), a + .25 + .85 * i, .14) for i in range(2)]; X.add(slosh(1.3, 23, 1.3), a + .3, .12, .3); X.add(np.asarray(hullhit(.8, 6)), a + 1.1, .14, .2); [X.add(click(1500 + 120 * i), a + 2.0 + .15 * i, .13, -.6 + .3 * i) for i in range(2)]; tub((38, 38, 38, 35), a + 2.10, .16, .30, .42)
a, b = st('e_waving'); q = A('n4d', 1) - .05; X.add(tankbong(86, 1.8), q, .34); X.add(tankbong(92, 1.6), q + .30, .20, .1); seg(A('n4d', 3) - .05, S0('k4') + SINGLEAD - .56, -29.5, ('W4',), .56, **TODD9); tag_(q + .02, 340, .07, -.4)
a, b = st('e_cheer'); seg(S0('k4') + SINGLEAD, b + .05, -24.5, ('W4',), .56, lead=('tuba', 'clar'), comp='pah', perc=('claps', 'stomp')); X.add(roar(2.6, 3), a, .10); X.add(shouting('L9', 1.2, 5), b - .7, .07)
a, b = st('e_follow'); X.add(whoosh(.2), a, .08); seg(a + .02, b, -26.0, ('5',), .37, lead=('tuba', 'mel'), comp='pah', perc=('snare', 'stomp'))
a = st('e_tanks')[0]; q = A('n4e', 26) - .10; seg(a, q, -26.0, ('1', '2', 'W4', '5'), .56, lead=('clar', 'tuba'), comp='pah', low_='tuba', perc=('stomp', 'block', 'shake'), r=.05, auto=[(a, 0), (a + 5, 0), (q, -3)]); X.add(rowing9(6.0, 1.12, 21), a, .09); low(q + .02, .28, 32, 2.0); vl((44, 45, 51, 52), q + .05, 1.6, .10, .05, .5, .8)
a, b = st('e_nobody'); X.add(rowing9(b - a + 6, 2.2, 31), a, .06, -.3); bt = .84; q = A('n4f', 9); t_ = S0('b4') + SINGLEAD - 4 * bt; seg(t_, S0('b4') + .1, -35.0, ('3',), bt, lead=('acc',), low_=None, a=.5, r=.3)
a, b = st('e_road'); X.add(breath_in(.5, .4), A('n4g', 1) + .05, .035, -.3); bsn_((52,), A('n4g', 9) + .35, .05, .3)
a, b = st('e_face')[0], st('e_mama')[1]; x_ = rhyme9(['1', '2', 'R4'], .66, ('acc',), 'waltz', 'upr', b1=(b - a) / .66); q = st('e_mama')[0]; music(oldrecord(x_.mean(1)), a, b - a, -30.5, [(a, -4), (q - .2, -4), (q + .3, 0), (b, 0)], .5, .4); q = A('b5', 21) - .55; X.add(boing(200, .3), q, .05, .3); X.add(frogcroak(), q + .55, .10, .1); X.add(shutter(), st('e_mama')[0], .05); tag_(A('b5', 9) - .1, 440, .06)
# nothing under her, until the line goes where it never went
a, b = st('e_finish'); X.add(breath_out(.9), a + .6, .022, -.3); a = S0('b6') + SINGLEAD; bb = .92; vl((50, 57, 62, 66), a + 2 * bb, 1.0, .030, .5, .3); vl((52, 56, 59, 64, 68), a + 3 * bb, 2.4, .050, .5, .4)
toy_((76, 80, 83), S1('m3') + .05, .07, .09, .6); cowbell(S1('m3') + .55, .03, .6)
a, b = st('e_words'); q1, q2 = A('n4i', 8) - .12, A('n4i', 9) - .10; X.add(wipe9(.4), q1, .12, -.3); pen_(q1 + .20, .22, .08, -.4); X.add(wipe9(.5, 4), q2 - .1, .11, 0); [pen_(q2 + 1.35 * i / 17, .07, .055, -.4 + .05 * i, i) for i in range(17)]; toy_((74, 74, 71), A('n4i', 3) - .02, .07, .30, .5); [toy_((m,), A('n4i', w_), .12, wet=.7) for w_, m in ((8, 76), (9, 76), (10, 78), (11, 78), (12, 80))]; toy_((78,), A('n4i', 10) + .24, .10, wet=.7); [gl(m, A('n4i', w_), .06) for w_, m in ((8, 76), (10, 78), (12, 80))]; vl((40, 52, 56, 59, 64, 68), A('n4i', 12), b - A('n4i', 12) + .3, .06, .4, .4)
a, b = st('e_turn'); vl((52, 56, 59, 64, 68), a, st('e_pier')[0] + 1.9 - a + .1, .085, 1.6, .5, .35); X.add(slosh(1.1, 27, .7), a + .8, .07); q = A('n4k', 6) - .1; X.add(chalk9(.2, 7), q - .35, .05); vl((45, 52, 57, 61, 64, 69), q, st('e_pier')[1] - q + .15, .16, .10, .7); har((45, 52, 57, 61, 64, 69, 76), q, .13, .05); low(q, .16, 33, 2.0); tag_(st('e_pier')[0] + .25, 380, .06)
a, b = st('e_yell'); q = A('n4l', 1) - .02; X.add(whoosh(.18), q - .12, .12); thud(q, .34, 80); M.add(np.asarray(orch_hit(220.0, .42)), q, .22); X.add(shouting('L9', .5, 9, ('Stop!', 'Stop!', 'Stop!'), 3, .4, 'stop'), q - .02, .14)
a, b = st('e_hear'); splash_(a + .1, .14, .8, .2); [X.add(tankbong(84 + 10 * i, .8), a + .15 + .2 * i, .08, .1 + .25 * i) for i in range(3)]; drone((32, 33, 44), A('n4l', 5), st('e_bye')[0] + .3, .10, 1.4, .3)
a, b = st('e_bye'); q = a + 1.05; X.add(slide_whistle(760, 150, 1.0), q, .055, -.3); tub((33,), q + 1.0, .14, .6); splash_(q + 1.05, .30, 1.6, -.4, .4)

# ================ how: the chalk, the town, one step of the climb for every roof ================
a, b = st('e_where'); drone((33, 40), a, b, .07, .4, .4); tag_(a + .2, 380, .08, -.4); tag_(A('n4n', 4) - .1, 560, .10, .5); q = A('n4n', 5) - .1; [X.add(tick(1200 + 35 * i), q + .6 * i / 22, .025, -.4 + .04 * i) for i in range(23)]; bsn_((45, 51), q + .55, .09, .2, .2)
a, b = st('e_flow'); drone((33, 34), a, b, .08, .4, .3); vl((45, 48, 51), a, b - a, .06, .8, .4, .6); q = A('n4n', 20) - .1; tag_(q, 300, .10); X.add(buzz(), q + .05, .07)
a, b = st('e_drawn'); seg(G(-8), G(0) - .06, -30.0, ('2', '5'), BEAT, lead=('toy',), comp='uke', low_='pizz', gc=.7); feet_([G(-8 + i) for i in range(8)], .06); [pen_(A('n4o', 10) + .17 * i, .13, .05, .3, i) for i in range(7)]
for i, q in enumerate(COLT): feet_((q, q + .02) if i in (2, 4, 6) else (q,), .15); toy_(((74, 76, (76, 78), 78, (78, 80), 80, (69, 73, 81))[i],) if not isinstance((74, 76, (76, 78), 78, (78, 80), 80, (69, 73, 81))[i], tuple) else (74, 76, (76, 78), 78, (78, 80), 80, (69, 73, 81))[i], q, .11, .0, .35); X.add(filt(white(.06), [2400, 7000], 'band') * decay(.06, .014), q, .03)
a, b = st('e_look'); q = A('n4p', 5) - .1; [X.add(heart(), a + .5 + .9 * i, .13) for i in range(2)]; drone((33, 45), a + .2, q, .05, .8, .3); vl((38, 45, 50, 57, 62), q + .3, ZOOM - q - .25, .11, 1.1, .5, .4); X.add(reverse_swell(np.asarray(strings((57, 62, 66, 69), 1.2, 3))[:, 0], 1.0, .4), ZOOM - 1.0, .10)
STEPS = ((62, (38, 50, 57, 62, 66)), (64, (37, 49, 57, 61, 64)), (66, (38, 50, 57, 62, 66)), (66, (35, 47, 54, 59, 62)), (68, (40, 52, 59, 64, 68)), (68, (40, 50, 56, 59, 64)), (69, (33, 45, 52, 57, 61, 64, 69)))
for i, (q, (m, ch)) in enumerate(zip(ROOFT, STEPS)):      # the road climbs, and this time it gets home
    d = (ROOFT[i + 1] - q) if i < 6 else st('e_ladder')[0] - q + .4; y = p9(np.asarray(strings(list(ch), d * 1.02, 5 + i, .9, att=.04, rel=.25))); k_ = 1 + .10 * i; M.add(y, q, .27 * k_); M.add(np.asarray(choir7((m, m + 12) if i == 6 else (m,), d, 3, 11 + i)), q, .13 * k_); har([ch[1], *ch[2:], m + 12], q, .15 * k_, .035, 2.6); M.add(norm(glock(hz(m + 24), 1.4)), q, .10, .2); X.add(bassdrum(1.0, 1.2, 3 + i), q, .34 + .05 * i); X.add(boom(1.5, hz(ch[0]) * (1 if ch[0] < 36 else .5)), q, .20 + .03 * i)
X.add(cymbals_ := np.asarray(reverb(filt(white(2.6), [2600, 11000], 'band') * decay(2.6, .7, .01), 2.0, .6, 7000, .4, 3)), ROOFT[6], .10); X.add(chalk9(.5, 9), st('e_zoom')[0] + .2, .03)
a, b = st('e_ladder'); seg(a + .05, b, -28.0, ('1', '2', '5'), BEAT, lead=('toy', 'glock'), comp='uke', low_='pizz', perc=('shake',), a=.3); [pen_(a + .15 + .10 * i, .08, .035, -.4 + .1 * i, i) for i in range(9)]; q = A('n4r', 7) - .1; [pz((57, 59, 61, 62, 64, 69)[i], q + 1.9 * (i + .5) / 6.4, .08, -.3 + .12 * i) for i in range(6)]; X.add(chalk9(.3, 12), A('n4r', 12) - .05, .08)
a, b = st('e_sign'); seg(a, b, -29.0, ('1',), (b - a) / 5, lead=('whistle',), comp='pah', low_='tuba'); feet_(np.arange(a + .2, b, .20), .04)
a, b = st('e_gen'); [(music((oldrecord if i == 0 else (lambda z: z))(rhyme9(['1'], .31, (('acc',), ('mel',), ('epiano',), ('toy', 'glock'))[i], ('pah', 'pah', None, 'uke')[i], 'upr', b0=0, b1=2).mean(1)), a + .62 * i, .60, -26.0, r=.03), X.add(click(1100), a + .62 * i, .08)) for i in range(4)]; feet_(np.arange(a, b, .31), .07)
a, b = st('e_first'); q = A('n4t', 4) - .1; drone((33, 40), a, q, .06, .6, .1); X.add(clink(2300), q + .02, .07, .2); gl(81, q, .11, .1); gl(76, q + .08, .08, .1); vl((57, 61, 64, 69), q + .1, CROSS - q - .05, .08, .7, .6); feet_([q + .55, q + .95, q + 1.3], .09); X.add(reverse_swell(np.asarray(strings((57, 64, 69), 1.0, 3))[:, 0], .8, .3), CROSS - .8, .08)

# ================ the crossing: the feet land on the drum ================
GO9 = dict(lead=('toy', 'glock'), comp='uke', low_='tuba', perc=('clap', 'stomp', 'shake', 'rope'))
q = st('e_cow')[0]; a = CROSS; k1 = st('e_kids')[0]; seg(a, q + .02, -20.5, ('1', '2', '3', 'R4', '5'), BEAT, lead=('toy', 'glock', 'mel'), comp='uke', low_='tuba', perc=('claps', 'stomp', 'shake', 'drum'), pads=.5, r=.04, auto=[(a, 0), (k1 + .1, 0), (k1 + .4, -6), (q, -6)]); feet_([CROSS + BEAT * (1 + i) for i in range(1, 7)], .17); [X.add(pop(420 + 50 * i), CROSS + BEAT * (1 + i), .07, .1) for i in range(1, 7)]; [X.add(whoosh(.3), CROSS + BEAT * (i + .55), .05) for i in range(1, 7)]
a, b = st('e_kids'); [feet_((a + .28 * i,), .06, -.3 + .1 * (i % 5)) for i in range(int((b - a) / .28))]; X.add(laughter([a + .5 + .17 * i for i in range(5)], 'him', 21, p0=420, size=.8), a + .34, .035, .2)
a, b = st('e_grown'); [thud(a + p, .20, 66, w) for p, w in ((.35, .1), (.92, -.3), (1.48, .1))]; X.add(boing(150, .5), a + .30, .07); X.add(slide_whistle(500, 260, .4), a + .85, .03, -.3); X.add(gasp(.4), a + 1.1, .05, .2)
a, b = st('e_cow'); q = A('n4v', 2) - .1; X.add(whoosh(1.0), q - .05, .09); cowbell(q + .05, .06); X.add(tankbong(62, .9), q + 1.05, .16); thud(q + 1.05, .40, 56); [cowbell(q + 1.08 + .12 * i, .06 - .015 * i) for i in range(3)]
a, b = st('e_believe'); X.add(chewing(1.5, 2), a + .3, .05, .3); [pz(m, a + .15 + .28 * i, .09) for i, m in enumerate((57, 61, 64))]; q = A('n4v', 9) - .1; X.add(power_down(.5, 300), q, .06, -.2); bsn_((52, 49), q + .25, .08, .18, .2); moo_(S1('n4v') + .06, .16, 1.0, .35, f1=175)
a, b = st('e_walk'); seg(a, b, -26.5, ('1', '2', '5'), .44, lead=('vibes', 'glass'), comp='arp', low_='upr', perc=('shake', 'rope'), r=.8); [X.add(whoosh(.45, i % 2 == 0), a + .53 * i, .05, -.5 + (i % 2)) for i in range(10)]
a, b = st('e_birdie'); seg(a, S0('b7') - .05, -31.0, ('R4',), .84, lead=('acc',), low_='upr'); wood(a + .6, .025, 3, -.4); a, b = st('e_chair'); q = S1('b7') + .25; wood(q - .4, .05, 1, -.3); X.add(snare_ := np.concatenate([p9(filt(white(.05), [1400, 7000], 'band') * decay(.05, .02)) * (.3 + .7 * i / 14) for i in range(15)]), SOLO - .76, .10); tag_(q, 520, .07, .3)
a, b = st('e_solo'); seg(SOLO, SOLO + 6.25 * BEAT, -20.5, ('5', '1'), BEAT, start=0, lead=('toy', 'whistle', 'glock'), comp='uke', low_='pizz', perc=('claps', 'stomp', 'rope'), r=.05); feet_([SOLO + BEAT * (1 + i) for i in range(6)], .16); [X.add(whoosh(.28), SOLO + BEAT * (1.5 + i), .045) for i in range(5)]; q = SOLO + BEAT * 6.25; har((57, 61, 64, 69, 73, 76, 81), q, .20, .02); tub((33,), q, .16, .6); X.add(bassdrum(.9), q, .30); X.add(roar(1.9, 7), q + .02, .13, .3); X.add(shouting('L9', 1.2, 7), q + .06, .09, .3); X.add(clank(900, .2), q + .1, .04, -.3)

# ================ twelve feet ================
a, b = st('e_big'); drone((33, 34, 45), a + .2, b, .08, .6, .3); q = A('n4y', 6) - .1; X.add(tape_zip(.4), q, .09, .1); tag_(q + .3, 330, .10, .1); low(q + .32, .18, 33, 1.6)
a, b = st('e_twelve'); q = A('n4y', 21) - .28; feet_(np.arange(a + .1, a + 2.0, .33), .08, -.4); [X.add(clank(700 + 60 * i, .3), a + .4 + .66 * i, .03, -.4) for i in range(3)]; tag_(A('n4y', 17) - .1, 380, .08); X.add(creak(.9, 150, 330, 6), q - .75, .10); X.add(whoosh(.5), q - .25, .12, .1); y = np.concatenate([knock(260, .16)]); X.add(y, q + .25, .40, .2); X.add(clank(480, .6), q + .25, .14, .2); [X.add(knock(300 + 40 * i, .1), q + .25 + .06 * i, .12, .2) for i in range(1, 4)]; har((45, 52, 57, 61, 64, 69, 76), q + .30, .17, .03); good(q + .32, .08)
a, b = st('e_over'); seg(a, b + .1, -28.5, ('5', '1'), .66, lead=('mel',), comp='arp', pads=.6, room=2.4); [X.add(clank(760 + 40 * (i % 3), .12), a + .15 + .24 * i, .022, .1 + .06 * i) for i in range(8)]; tag_(A('n4z', 7) - .1, 440, .08, -.4)
a, b = st('e_takes'); q = A('n4z', 16) - .15; drone((33, 34, 45), a, b + .1, .09, .7, .4); X.add(slosh(1.3, 41, 1.0), a + .15, .13, -.3); X.add(en(riverrun(2.6, 44), .5, .8), a + .2, .10, -.3); X.add(creak(.5, 240, 180, 8), q, .08); X.add(clank(420, .5), q + .35, .08); splash_(q + .85, .26, 1.2, 0); vl((44, 45, 51, 56), q + .3, 1.6, .09, .3, .5, .6)
a, b = st('e_gap'); pz(33, a + .15, .13); pz(40, a + .72, .10); q = A('n4q', 2) - .1; tag_(q + .15, 420, .07, .2); bsn_((45, 44, 43, 42), S1('n4q') - .75, .07, .16, .19) if False else None

# ================ the town sings, and claps, and nothing else ================
seg(SINGT, FIVET - .02, -25.5, ('-',), BEAT, lead=(), perc=('claps', 'stomp'), r=.02, auto=[(SINGT, -5), (SINGT + 8 * BEAT, -2), (FIVET, 1.5)]); vl((33, 45, 52, 57), SINGT + 8 * BEAT, 4 * BEAT, .07, 1.0, .5); vl((38, 45, 50, 57), SINGT + 12 * BEAT, BEAT, .09, .06, .5); vl((33, 45, 57, 64), SINGT + 13 * BEAT, BEAT, .10, .06, .5); vl((38, 45, 57, 62, 66), SINGT + 14 * BEAT, BEAT, .12, .06, .6); vl((40, 52, 56, 59, 64, 68), SINGT + 15 * BEAT, BEAT * .98, .14, .06, .7)
for i in range(9, 15): q = SINGT + BEAT * i; splash_(q, .15, .7); feet_((q,), .13)
feet_(np.arange(SINGT + 14.35 * BEAT, FIVET - .1, .15), .10); X.add(thump(80), FIVET, .34); X.add(whoosh(.8), FIVET - .02, .14); splash_(FIVET + .02, .10, .8, -.3)
for i, (v_, p) in enumerate((('af_jessica', -.5), ('am_fenrir', .4), ('af_bella', .1), ('bm_george', -.2), ('am_puck', .6))): y = spoken('L9', f'five_{v_}', 'Five!', v_, .9); X.add(reverb(y, 1.4, .4, 4400, .3, 5), FIVET - .05 + .015 * i, .075, p)
gl(93, FIVET + .7, .030); [X.add(heart(), FIVET + .95 + .82 * i, .15) for i in range(2)]; X.add(breath_in(.7), HOMET - .75, .02)
q = HOMET; X.add(blow(.5, 3, 60, 1500, .06), q, .40, .1); X.add(clap(), q, .20); X.add(bassdrum(1.2, 1.4), q, .46); X.add(boom(1.8, 55), q, .30); e_ = st('f_todd')[0]; seg(q, e_, -18.0, ('1',), BEAT, lead=('toy', 'glock', 'str', 'mel'), comp='uke', low_='tuba', perc=('claps', 'stomp', 'shake', 'drum'), pads=1.2, auto=[(q, 1.5), (q + 1.6, 0), (e_, -3)]); har((33, 45, 52, 57, 61, 64, 69, 73, 76, 81), q, .22, .025, 3.0); X.add(roar(3.4, 11, 90, 2), q + .05, .20); X.add(shouting('L9', 2.0, 11, n=22), q + .10, .14); [X.add(rubbery(.5, 150 + 30 * i, 3 + i), q + .15 + .45 * i, .06, .4) for i in range(3)]

# ================ morning ================
a, b = st('f_todd'); seg(a, b - .02, -25.5, ('2', '3', '5'), BEAT, lead=('tuba', 'clar'), comp='pah', low_='tuba', perc=('stomp', 'clap')); [tag_(A('p0', 5) + .15 + (A('p0', 15) - .5 - A('p0', 5)) * k_ / 47, 420 + 60 * i, .08) for i, k_ in enumerate((10, 20, 30, 40))]; [X.add(rubbery(.6, 120 + 10 * i, 9 + i), a + .4 + .9 * i, .045, .2) for i in range(5)]; cowbell(b - .8, .05)
a, b = st('f_over'); X.add(twang(150, .8), a + .15, .12, .1); X.add(boing(120, .6), a + .55, .07, .1); tub((38, 37, 35, 33), a + .55, .12, .28, .24); q = A('p0', 17) - .1; tag_(q, 480, .10); good(q + .36, .07)
a, b = st('f_stop'); q = A('p1', 4); X.add(en(slosh(1.4, 51, 1.0), .2, .7), a + .1, .12); har((45, 52, 57, 64), q + .02, .13, .06, 3.0); tag_(A('p1', 6) - .1, 400, .08, .2); [X.add(drip(1000 + 80 * i), q + .7 + .6 * i, .03, -.5 + .3 * i) for i in range(4)]; vl((45, 52, 57, 61), q + .1, b - q, .06, .8, .5)
a, b = st('f_tub'); seg(a, b, -29.0, ('W4', '5'), .60, lead=('bsn',), low_='pizz', perc=('block',)); X.add(drain(1.6, 300, 240), a + 1.4, .06, -.4); X.add(np.asarray(bubbling(2.4, 18, 300, 800, 33)), a + 1.6, .05, -.4); tag_(A('p2', 4) - .1, 460, .09, -.2)
a, b = st('f_rim'); seg(a, b + .1, -30.0, ('R4',), (b - a + .1) / 4, lead=('vla',), comp='arp', pads=.4, room=2.4); tag_(A('p2', 18) + .1, 420, .08, -.5); q = A('p2', 23) - .1; [X.add(tick(1300 + 20 * i), q + .7 * i / 30, .018, -.6 + .04 * i) for i in range(31)]; tag_(q + .3, 600, .08, .6)
# the sun: the road, and home, with everybody
q = T_SUN - .02; bt = (st('f_boats')[0] - q) / 8; X.add(reverse_swell(np.asarray(strings((57, 61, 64, 69), 1.2, 3))[:, 0], .9, .4), q - .9, .12); seg(q, st('f_boats')[0] + .02, -20.0, ('R4', '5'), bt, lead=('str', 'mel', 'glock'), comp='arp', low_='upr', pads=1.2, hold=True, perc=('drum',), room=2.6, auto=[(q, 0), (S0('p3') + 2.6, 0), (A('p3', 6) - .15, -6), (A('p3', 9) - .1, -9.5), (S1('p3') + .16, -9.5), (S1('p3') + .6, 0)]); [X.add(chirps(20 + i, 3000 + 220 * (i % 4), 6), T_SUN + .9 + .62 * i, .030, -.6 + .3 * (i % 5)) for i in range(7)]
j0 = A('p3', 9) - .2; splash_(j0, .06, .5, -.6); splash_(j0 + 1.15, .22, .9, .1)
a, b = st('f_boats'); seg(a, b, -27.0, ('1', '2'), .52, lead=('mel',), comp='uke', low_='upr', perc=('shake', 'clap')); X.add(en(motor(3.6, 58, 40, .4), .5, 1.2), a, .10, -.4); X.add(foghorn(.7, 174.6), a + .5, .05, -.3); cowbell(a + 2.6, .04, .3)
a, b = st('f_lean'); har((57, 61, 64, 69), a + .1, .10, .20); har((50, 57, 62, 66), a + 1.5, .09, .20); wood(a + .7, .05, 2); wood(a + 1.5, .04, 4)
a, b = st('f_plate'); w0, w1, w2 = A('p5', 18) - .35, S0('p6') - .16, A('p6', 1) - .12; [X.add(wipe9(.45, 3 + i), q, .12, -.1) for i, q in enumerate((w0, w1, w2))]; drone((45, 52), a, w1, .06, 1.0, .6); vl((50, 57, 62, 66), w1 + .1, w2 - w1, .07, .35, .5); har((50, 57, 62, 66), w1 + .2, .11, .07); vl((45, 52, 57, 61, 64), w2 + .1, b - w2 + .3, .09, .5, .6); har((45, 57, 61, 64, 69, 76), w2 + .2, .14, .08, 3.2); X.add(shimmer([hz(m) for m in (81, 85, 88, 93)], .07, 1.4), w2 + .9, .030)
a, b = st('f_names'); [M.add(reverb(norm(glock(hz((69, 73, 76, 74, 78, 81, 76, 80, 85)[i]), 1.2)), 1.8, .6, 5200, .5, 9), a + .25 + .10 * i, .045, -.4 + .1 * i) for i in range(9)]; seg(a + .3, b + .05, -31.5, ('R4',), (b - a - .25) / 4, lead=('clar',), pads=.6, room=2.4, a=.3); X.add(rub(.3, 700, 3000), A('p7', 7) + .3, .03)
a, b = st('f_mama'); vl((45, 52, 57, 61, 64), a, A('b8', 4) - a + .1, .07, .6, .5); q = A('b8', 4); vl((40, 52, 56, 59, 64, 68), q, 1.3, .08, .10, .6); vl((33, 45, 52, 57, 61, 64, 69), q + 1.2, b - q - .9, .11, .10, .7); [toy_((m,), q + .02 + d_, .09, wet=.8) for m, d_ in ((74, 0), (76, .30), (78, .60), (80, .90), (81, 1.22))]; har((45, 52, 57, 61, 64, 69, 76), q + 1.22, .11, .07, 3.4)

# ================ spring, and the kids fix it ================
a, b = st('g_spring'); q = A('e1', 9) - .35; seg(a + .1, b, -28.0, ('1', '2'), .52, lead=('whistle',), comp='uke', low_='pizz', perc=('shake',)); X.add(en(maelstrom(1.7), .3, .4), q, .14, -.3); X.add(drain(1.4, 460, 90), q + .05, .12, -.3); [X.add(drain(.3, 300 - 30 * i, 150, 5 + i), q + .1 + .42 * i, .10, -.3) for i in range(3)]; X.add(slurp(.7), q + 1.25, .12, -.3); [X.add(chirps(30 + i, 3100 + 250 * i, 5), a + .5 + 1.2 * i, .025, .4 - .4 * i) for i in range(3)]
a, b = st('g_fix'); q4, q5 = A('e1', 16) - .1, A('e1', 22) - .15; seg(a, b + .35, -29.0, ('R4', '5'), .52, lead=('toy',), comp='uke', low_='pizz', perc=('shake',)); X.add(wipe9(.5, 6), q4 - .55, .11); [pen_(q4 + .15 + .16 * i, .13, .055, 0, i) for i in range(7)]; X.add(wipe9(.7, 7), q5 + .15, .11); X.add(whoosh(.5), q5 - .35, .05)
seg(S0('k7') + SINGLEAD, S0('k7') + SINGLEAD + 4 * .64, -26.0, ('M5',), .64, lead=('toy',), comp='uke', low_='pizz', perc=('clap',), gl=.6, r=.6); a, b = st('g_moon'); [pen_(S0('k7') - .1 + .12 * i, .11, .045, -.1, i) for i in range(10)]
a, b = st('g_you'); seg(S0('k7') + SINGLEAD + 4 * .64 + .05, b, -31.0, ('M5',), .64, lead=('mel',), comp='arp', pads=.4)
a, b = st('g_tell'); seg(a, b - .1, -29.0, ('1', 'R4', '5'), (b - a - .1) / 9, **OLDL); q = A('e2', 19) - .1; tag_(q, 440, .10, .4); good(A('e2', 21) - .12, .08, -.5); X.add(click(1200), A('e2', 21) + .4, .06, -.5); [wood(p, .02, i) for i, p in enumerate(np.arange(a + .5, b, 1.7))]

# ================ a hundred years later: the same band, on glass ================
FUT9 = dict(lead=('kal', 'glass'), comp='bossa', low_='upr', perc=('shake', 'block'))
a, b = st('g_corn'); X.add(whoosh(.5, False), a - .25, .08); seg(a + .05, b, -27.0, ('1', '2'), .56, a=.3, auto=[(a, 0), (A('e3', 11) - .1, 0), (A('e3', 11) + .05, -4), (A('e3', 12) + .3, -4), (A('e3', 12) + .6, 0)], **FUT9); X.add(en(toymotor(4.0, 140, 152), .5, .8), a + .2, .035, -.4); tag_(a + .3, 460, .09, -.3)
a, b = st('g_porch'); seg(a, b, -28.0, ('R4',), (b - a) / 4, lead=('mel', 'glass'), comp='arp'); wood(a + .4, .03, 3, .3)
a, b = st('g_spoon'); q, r_ = A('e3', 30) - .1, A('e3', 33) - .1; seg(a, b, -27.0, ('S5', '5'), .58, lead=('tuba', 'kal'), comp='pah', perc=('block', 'shake')); X.add(clink(1500), A('e3', 29) - .05, .08); X.add(boing(210, .5), q, .07); tag_(r_, 360, .07); [X.add(pop(260 + 30 * i), q + .5 + .33 * i, .03, .2) for i in range(3)]
a, b = st('g_kids'); seg(S0('k8') + SINGLEAD, S0('k8') + SINGLEAD + 4 * .62, -25.5, ('S5',), .62, lead=('kal',), comp='uke', low_='pizz', perc=('claps', 'stomp'), gl=.7); feet_([S0('k8') + SINGLEAD + .62 * i for i in range(5)], .08)
a, b = st('g_lady'); seg(a + .1, S1('e4') + .05, -30.0, ('1', '2'), .74, **OLDL); [wood(p, .022, i, .1) for i, p in enumerate(np.arange(a + .4, b, 1.65))]; tag_(A('e4', 10), 520, .10, .2)
q = S0('y1'); X.add(whoosh(.18), q - .10, .09, .3); tag_(q, 620, .13, .4); bsn_((57, 52), S1('y1') + .10, .08, .16, .17)
a, b = st('g_drop'); X.add(drip(980), a + .16, .16, .05); [X.add(drip(700 + 90 * ((i * 5) % 9)), a + .30 + 1.3 * (i / 16) ** .7, .03 + .003 * i, -.7 + 1.4 * ((i * 7) % 11) / 11) for i in range(16)]; toy_((76, 73, 71, 69), a + .24, .09, .42, .8); X.add(en(rainfall(1.4, 78), 1.3, .05), b - 1.2, .09)
a, b = st('g_up'); X.add(thunder(3.4, 729, far=.75), a + .15, .34); drone((33, 40), a, TOT - .3, .07, .5, .4)
a, b = st('g_cow'); [cowbell(p, .045, .1) for p in (a + .15, a + .62)]; [M.add(reverb(norm(mbox(hz(m), 2.0)), 2.4, .8, 4200, .7, 22), a + .10 + .30 * i, .09) for i, m in enumerate((76, 76, 76, 72))]; moo_(MOO2, .56, 1.45, .1, seed=98)
if __name__ == '__main__':
    import sys
    k = int(.10 * SR); r_ = np.linspace(1, 0, k)[:, None].astype(np.float32); [m.b.__setitem__(slice(n - k, n), m.b[n - k:n] * r_) for m in (M, X, B)]
    if 'levels' in sys.argv: shot_levels(E, V, M, X, B, .80, 1.0)
    mixdown_long(E, 'L9', V, M, X, B, music=.80)
