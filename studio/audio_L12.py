"""Sound for Long 12. The tune is a letter (sound_mail.mail12): on every evening he writes it, and it has far too many notes. In the morning the answer comes back: the same tune with nearly everything rubbed out, blown over a bottle.
On night five the light runs over the page (SWEEPS), and for one second one hears the notes that are missing: it was his own tune all the time. On night six a thumb takes them out while one listens. "I need help" is three notes on bottles, in minor on night five, in major in the morning.
The question of the channel has seven notes, one for every syllable (title, w7). In the end her thumb takes out the first one, and the last one, which always hung in the air, comes to rest on another chord.
The lamp room hums from night one on. At T_GO it stops, and after that there is really nothing for a while."""
from sound_mail import *
from sound_more import knocks, laughter, neonhum, big_yawn, mumble, foghorn, clap, power_down, power_up, toymotor, lampclick, gulps, sparkle, snoring, squeaky
from sound_put import woodsplit
from sound_walk import doorcreak49
import L12 as E
from L12_c import STRIP12 as E12_STRIP
from L12_base import S0, S1, A, Z, CS, TOTAL, wd, CARD, T_CRUNCH, T_DOWN, KN12, T_ON, T_WING, T_O, T_LEAF, BOLTS, SWEEPS, SWD, T_PRINT, T_GO, T_STAR1, T_STARS, T_WAVE, T_HAT, T_HELLO, RINGS, T_FINE, T_WIPE, T_37, RUB7, T_CAN
TOT = E.TOTAL; n = int(TOT * SR)
class PeakMix(LongMix):
    """Everything that comes in is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0):
        x = np.asarray(x, np.float64); m = np.abs(x).max()
        if t < 0: x = x[int(-t * SR):]; t = 0
        super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = LongMix(TOT), PeakMix(TOT), PeakMix(TOT), LongMix(TOT)
NAMES = [f.__name__ for _, f in E.SHOTS]; ST = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; st = lambda name: ST[name]
def rng12(a, b, v, **more): i, j = NAMES.index(a), NAMES.index(b); return {q: more.get(q, v) for q in NAMES[i:j + 1] if more.get(q, v) > 0}
# ---------------- voices ----------------
def voices():
    """The narrator is close. His letters are read in his own head, a little warmer. The neighbor is a voice that he makes up: it comes out of a bottle. Ida is outside, at night, and later in the sun."""
    for o in E.L.values():
        x, sr = sf.read(o.wav); x = resample_poly(x, SR, sr); act = np.abs(x) > .02; r0 = np.sqrt((x[act] ** 2).mean()); x = x / r0 * .15; w = o.who
        if w in ('narrator', 'hush', 'letter'): x = x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
        if w == 'neighbor': x = x + .30 * filt(x, 2600, 'high') - .35 * filt(x, 210)
        if w == 'ida': x = x + .22 * filt(x, 3000, 'high') - .12 * filt(x, 180)
        room = {'narrator': (.5, .09, 4500, .05), 'hush': (.7, .13, 4200, .08), 'letter': (.45, .08, 3800, .085), 'neighbor': (.8, .17, 3200, .20), 'ida': (.8, .16, 4200, .11) if o.t0 < CS[8] else (.5, .09, 5200, .04)}[w]; g = {'narrator': 1.0, 'hush': 1.05, 'letter': 1.0, 'neighbor': 1.06, 'ida': 1.04}[w]
        x = x * g; pk = np.tanh(x * 1.7) / 1.7 * 1.08; V.add(reverb(pk, *room), o.t0)
# ---------------- beds, by shot ----------------
night_ = {'o_isle': .8, 'o_door': .25, 'o_throw': .9, 'o_title': .6, 'a_boat': .6, 'a_light': .6, 'a_home': .5, 'a_ask': .6, 'a_two': .0, 'a_sink': .7, 'a_isle': .6, 'a_knock': .3, 'a_nobody': .22, 'a_auto': .10, 'a_ship': .8, 'a_under': .55, 'a_turn': .20, 'a_away': .8, 'a_lemon': .12, 'a_write2': .10, 'a_tide': 1.0, 'b_tide': 1.0, 'c_tide': .35, 'd_tide': 1.0, 'e_lamp': .10, 'e_step': .7, 'f_wait': .9, 'i_rock': .9, 'i_torch': .8, 'k_boat': .7, 'k_never': .5, 'k_dark': .05, 'k_eye': .04, 'k_sit': .16, 'k_stars': .20, 'k_wave': .30, 'k_big': .22, 'k_hat': .30, 'k_hello': .55, 'k_leave': .5}
day_ = {'o_back': .9, 'b_bottle': 1.0, 'b_lemon': .8, 'b_page': .4, 'b_ans': .34, 'b_dry': .5, 'b_look': .4, 'c_bottle': 1.0, 'c_ans': .34, 'c_look': .6, 'c_drink': .3, 'c_drag': .8, 'c_hello': .5, 'c_up': .10, 'c_plane': .8, 'c_home': .8, 'c_hi': .5, 'd_hell': .7, 'd_face': .6, 'd_bottle': .8, 'd_ans': .3, 'd_leaves': .5, 'd_true1': .4, 'd_true2': .5, 'd_noplane': .7, 'e_night': .6, 'e_bottle': .8, 'e_ans': .3, 'e_moon': .5, 'e_ships': .5, 'f_bottle': .9, 'f_help': .25, 'f_sea': .5, 'f_none': .7, 'f_yours': .4, 'f_mittens': .4, 'f_have': .4, 'f_crabs': .6, 'k_run': 1.0, 'k_pen': .5, 'k_only': .22, **rng12('m_sun', 'm_check', .6, m_plane=.3, m_right=.5, m_fine=.45, m_wipe=.45, m_lights=.10), 'm_pen': .5, 'm_37': .3}
storm_ = {'d_noplane': .30, 'd_waves': 1.0, 'd_in': .34, 'd_write1': .26, 'd_hat': .85, 'd_write2': .26, 'd_throw': .9, 'd_mail': 1.0}
lens_ = {'o_tonight': .3, 'a_auto': .55, 'a_switch': .7, 'e_cant': .6, 'e_table': .30, 'e_lamp': .95, 'e_stairs': .36, 'e_else': .26, 'e_fine': .22, 'e_not': .22, 'e_all': .18, 'k_up': .85, 'k_know': .95}
def lay(levels, src, g, chunk=20.0, xf=.4):
    """A bed that follows the shots. src(seconds, seed) -> samples; only made where somebody hears it."""
    c = by_shot(E, levels).astype(np.float32); on = np.nonzero(c > 1e-4)[0]; t0, t1 = on[0] / SR, on[-1] / SR; a = t0; k = 0
    while a < t1:
        i, j = int(a * SR), min(n, int((a + chunk) * SR) + int(xf * SR))
        if c[i:j].max() > 1e-4:
            y = np.asarray(src((j - i) / SR + .02, k)); y = np.stack([y, np.roll(y, 211)], 1) if y.ndim == 1 else y; y = y[:j - i].astype(np.float32); y = y / (np.sqrt((y ** 2).mean()) + 1e-9) * .10; m = len(y); e = np.ones(m, np.float32); q = max(1, min(int(xf * SR), m // 2)); e[:q] = np.linspace(0, 1, q) if k else 1; e[-q:] *= np.linspace(1, 0, q) if j < n else 1; B.b[i:i + m] += y * (c[i:i + m] * e * g)[:, None]
        a += chunk; k += 1
def air(g=.0020, chunk=24.0):
    """Never quite nothing between two phrases: that sounds like a fault."""
    a = 0.0; k = 0
    while a < TOT:
        i, j = int(a * SR), min(n, int((a + chunk + 1.0) * SR)); y = np.stack([filt(np.random.default_rng(500 + k * 2 + q).normal(0, 1, j - i), [70, 620], 'band') for q in (0, 1)], 1); y = y / y.std(); e = np.clip(np.arange(j - i) / SR, 0, 1) if k else np.ones(j - i); e = e * (np.clip((j - i - np.arange(j - i)) / SR, 0, 1) if j < n else 1); B.b[i:j] += (y * (g * np.sqrt(e))[:, None]).astype(np.float32); a += chunk; k += 1
def beds(): air(); lay(night_, night12s, .15); lay(day_, day12s, .15); lay(storm_, storm12s, .34); lay(lens_, lens12s, .10)
import hashlib, os
_key = hashlib.sha1(repr((E.STARTS, NAMES, night_, day_, storm_, lens_, 4)).encode()).hexdigest()[:12]; _bf = f'audio/L12/_bed_{_key}.npy'      # the beds take a minute, so they are kept
if os.path.exists(_bf): B.b[:] = np.load(_bf)
else: beds(); np.save(_bf, B.b)
# ---------------- small sounds ----------------
def en(y, a=.02, r=.3):
    """Fade in and out, one channel or two."""
    y = np.asarray(y, np.float64); k = np.arange(len(y)) / SR; e = np.clip(k / a, 0, 1) * np.clip((len(y) / SR - k) / r, 0, 1); return y * (e if y.ndim == 1 else e[:, None])
def thud(t, g=.5, f=60, pan=0): X.add(thump(f), t, g, pan); X.add(filt(white(.12), [150, 1200], 'band') * decay(.12, .03), t, g * .5, pan)
def tag_(t, f=420, g=.10, pan=0): X.add(pop(f), t, g, pan); X.add(filt(white(.05), [300, 2200], 'band') * decay(.05, .012), t + .02, g * .7, pan)
def good(t, g=.07, pan=.2): X.add(ding(1760), t, g, pan); X.add(pop(600), t, g * 1.5, pan)
def bad_(t, g=.08, pan=0): [M.add(reverb(bassoon(hz(m), .20), .8, .2, 4000, .2), t + .15 * i, g, pan) for i, m in enumerate((54, 49))]
def paper_(t, g=.18, pan=.2, d=.26): X.add(filt(white(d), [900, 6500], 'band') * adsr(d, .06, d * .6) * (.6 + .4 * np.sin(2 * np.pi * 17 * T(d))), t, g, pan)
def pen_(t, d=.2, g=.05, pan=.1, s=1): X.add(pen12s(d, s), t, g, pan)
def low(t, g=.30, m=38, d=1.6): M.add(np.tanh(filt(tone(hz(m), d, (1, .7, .5, .3, .2)), 300) * 1.4) * decay(d, d * .33, .006), t, g); X.add(boom(d, hz(m) * .95), t, g * .7)
def vl(ms, t, d=1.6, g=.12, a=.05, br=.5, trem=0.0): M.add(strings(list(ms), d, 3, br, trem, att=a), t, g)
def gl(m, t, g=.10, pan=.2, d=2.2): M.add(reverb(glass(hz(m), d), 2.4, .8, 5200, .6, 23), t, g, pan)
def har(ms, t, g=.12, gap=.05, d=2.4): [M.add(reverb(norm(harp(hz(m), d, i + 1)), 2.0, .6, 4200, .5, 19), t + i * gap, g / (1 + .2 * (len(ms) - 1)), -.15 + .3 * i / max(1, len(ms) - 1)) for i, m in enumerate(ms)]
def bsn_(ms, t, g=.08, d=.20, gap=.17): [M.add(reverb(bassoon(hz(m), d), .8, .2, 4000, .2), t + gap * i, g) for i, m in enumerate(ms)]
def kal_(ms, t, g=.12, gap=.22, wet=.5, pan=0.0): [M.add(reverb(p9(kal(hz(m), 1.6)), 2.0, .6, 5200, wet, 29), t + gap * i, g, pan) for i, m in enumerate(ms) if m is not None]
def bot(m, t, d=1.2, g=.10, pan=.1, wet=.45, s=1): M.add(reverb(bottle12s(m, d, s), 2.0, .6, 4000, wet, 27), t, g, pan)
def drone(ms, t0, t1, g=.10, a=.8, r=.8, cut=700): d = t1 - t0; M.add(pad([hz(m) for m in ms], d, min(a, d * .45), min(r, d * .45), cut, .005), t0, g * 1.5)
def steps(ts, g=.07, pan=0): [X.add(under(footfall(np.random.default_rng(i + 5), .8), 1500), q, g * (.85 + .15 * (i % 2)), pan) for i, q in enumerate(ts)]      # in sand
def splash_(t, g=.12, d=1.3, s=2, pan=0.0, size=.8): X.add(en(slosh(d, s, size), .03, d * .4), t, g, pan)
def music(x, t0, length, db, auto=None, a=.02, r=.30):
    """db: how loud it is on average, in the finished mix, while it plays. auto: [(second of the film, more or less dB)]."""
    x = np.asarray(x, np.float32); x = x if x.ndim == 2 else np.stack([x, x], 1); m = max(1, int(length * SR)); q = np.sqrt((x[:m] ** 2).mean()) + 1e-9; k = np.arange(len(x)) / SR; e = np.clip(k / a, 0, 1)
    if auto: e = e * 10 ** (np.interp(t0 + k, [p for p, _ in auto], [v for _, v in auto]) / 20)
    if r and len(x) > int((length + r) * SR): e = e * np.clip((length + r - k) / r, 0, 1)
    LongMix.add(M, x * e[:, None].astype(np.float32), t0, 10 ** (db / 20) / .80 * 1.21 / q)
def seg(t0, t1, db=-30.0, e0=0.0, eighth=.24, parts=('uke', 'bass'), minor=False, a=.02, r=.5, auto=None, treat=None, **k):
    """The tune from t0 to t1; its eighth number e0 is at t0."""
    x = mail12(e0, e0 + (t1 - t0) / eighth, eighth, parts, minor, **k); x = treat(x) if treat else x; music(x, t0, t1 - t0, db, auto, a, r)
def written(line, g=.034, pan=.15):
    """His pen, word by word."""
    for i, (w, a, b) in enumerate(E.L[line].words): pen_(a - .02, max(.14, (b - a) * .95), g, pan, i % 9 + 1)
def syll(line):
    """When the seven syllables of the question are said (in the last sentence of the line)."""
    ws = E.L[line].words; j = next(i for i in range(len(ws) - 1, -1, -1) if ws[i][0].lower().startswith('morning')); q = [w[1] for w in ws[j - 5:j + 1]] if j >= 5 else [None] + [w[1] for w in ws[j - 4:j + 1]]; a, b = ws[j][1], ws[j][2]; return q + [a + .46 * (b - a)]
def shine(a, g=.05, e0=0, mus=-34.0):
    """The light from the side runs over the page: the notes that are missing."""
    X.add(en(filt(white(SWD), [2600, 9000], 'band') * np.sin(np.pi * np.arange(int(SWD * SR)) / (SWD * SR)) ** 1.5, .2, .3), a, g * .22, .0); seg(a + .08, a + SWD - .05, mus, e0, .115, ('ghost',), r=.7)
HIS = ('mar', 'uke', 'bass'); ANSW = ('bottle', 'pads'); DAYB = ('steel', 'bass', 'shake'); ISLE = ('steel', 'strum', 'upr', 'shake'); BAND = ('steel', 'mar', 'strum', 'upr', 'shake', 'claps', 'conga'); HERS = ('bottle', 'harp', 'pads', 'kal')
def card_(k, chord=(62, 66, 69)):
    c = CS[k]; paper_(c + .02, .13, -.2, .22); pen_(c + .03, .30, .035, -.4, k); X.add(stamp12s(k), c + .42, .30, .05); kal_(chord, c + .50, .06, .07)
if __name__ == '__main__' or 'E' in globals(): voices()
# ================ the cold open: night four ================
bot(62, .05, 1.7, .13, .1, .6); drone((38, 45, 53), .0, S0('h2') - .1, .055, .05, .8); X.add(gull(1380, 2, 3), 1.2, .02, .6); X.add(en(creak(.5, 170, 215, 3), .05, .2), 2.5, .025, .3)
a, b = st('o_throw'); X.add(whoosh(.35), a + .42, .09, -.2); splash_(a + 1.60, .14, .9, 3, .3); X.add(plopp(280), a + 1.62, .10, .3); seg(S0('h2') - .06, a + 1.7, -31.0, 0, .20, ('uke', 'bass'), r=.15)
a, b = st('o_back'); X.add(clink(1900, 2), a + .30, .07, -.2); q = A('h2', 12) - .12; tag_(q, 420, .09, .3); X.add(reverse_swell(tone(hz(69), .5, (1, .4)), .5, .2), q - .5, .03)
seg(st('o_knows')[0], S0('g0') - .2, -30.0, 0, .235, ANSW, True, r=.25, auto=[(st('o_knows')[0], 0), (S0('g0') - .25, -4)]); q = A('h4', 4) - .08; low(q, .20, 38, 1.6); bsn_((53, 52), q + .5, .045, .25, .25)
low(S0('g0') - .10, .12, 33, 2.4); bot(57, A('g0', 0) - .02, .9, .05, .3); bot(53, A('g0', 4) - .02, 1.2, .06, .3)
q = S0('title') - .16; X.add(reverse_swell(np.asarray(strings((50, 57, 62, 66), 1.0, 3))[:, 0], .7, .3), q - .7, .10); X.add(boom(2.0, 49), q, .30); [M.add(reverb(y, 1.6, .5, 5200, .4, 29), t, .085) for t, y in question12(syll('title'), lambda m, i: p9(kal(hz(m), 1.4)))]
q2 = S1('title') + .02; e_ = .098; u_ = np.cumsum([0, 1, 1, 2, 1, 1, 2]) * e_; [(M.add(p9(steelpan(hz(m), .9)), t, .13, .2), M.add(p9(marimba(hz(m), .8)), t, .13, -.2)) for t, m in question12(q2 + u_, lambda m, i: m)]; [M.add(p9(pizz(m, .6)), q2 + e_ * j, .16) for j, m in ((0, 38), (2, 45), (5, 40), (8, 45))]; vl((40, 52, 59, 62, 66), q2 + u_[-1], .75, .10, .03)
# ================ night one ================
card_(1); a = st('a_boat')[0]; seg(a, T_CRUNCH - .02, -30.5, 0, .25, ('uke', 'bass', 'harp'), r=.02, auto=[(a, 0), (A('a1', 13), 0), (A('a1', 18), 2), (T_CRUNCH, 2)]); [X.add(en(slosh(.7, 4 + i, .4), .05, .3), a + .3 + 1.3 * i, .035, -.4 + .4 * i) for i in range(6)]; X.add(en(creak(.5, 210, 250, 5), .05, .2), a + 1.9, .025)
gl(86, A('a1', 15) - .05, .06, .4); good(A('a1', 19) - .06, .05); X.add(pop(640), S0('a1') + 7.95, .07, -.1)
X.add(hullhit(1.0, 2), T_CRUNCH, .42); X.add(woodsplit(3), T_CRUNCH + .02, .34, .1); X.add(boom(1.6, 46), T_CRUNCH, .34); [X.add(p9(woodblock(700 + 90 * i, .08)), T_CRUNCH + .35 + .11 * i, .05, .6 * (-1) ** i) for i in range(5)]
a, b = st('a_two'); X.add(whoosh(.2), a, .04); tag_(A('a2', 4) - .1, 480, .08); q = A('a2', 7) - .08; har((62, 66, 69, 74), q, .10, .05); q = A('a2', 11) - .08; [M.add(p9(tuba(hz(m), .5)), q + .22 * i, .10, .3) for i, m in enumerate((41, 40))]; X.add(whoosh(.16), A('a2', 7) - .34, .04, -.4); X.add(whoosh(.16), A('a2', 11) - .34, .04, .4)
a, b = st('a_same'); X.add(whoosh(.35), a + .05, .06); q = A('a2', 17) - .06; [M.add(p9(tuba(hz(m), .5)), q + .22 * i, .09) for i, m in enumerate((41, 40))]; splash_(q + .1, .07, .8, 6, -.4); a, b = st('a_sink'); X.add(en(underwater(bubbling(2.2, 30, 200, 800, 5)), .1, .8), a + .3, .14); X.add(plunge(1.2, 3), T_DOWN - .1, .16); q = A('a3', 5) - .1; X.add(plopp(420), q, .14); X.add(pop(500), q, .08); bsn_((58, 57), S1('a3') + .02, .05, .16, .14)
a = st('a_isle')[0]; seg(a, st('a_knock')[0], -30.5, 32, .25, ('uke', 'bass', 'shake'), r=.12); tag_(A('a4', 4) - .06, 440, .06); [X.add(p9(woodblock(560 + 70 * i)), A('a4', 8) - .06 + .10 * i, .09, -.5 + .5 * i) for i in range(3)]; [X.add(p9(woodblock(700 + 62 * i, .07)), A('a4', 11) - .08 + .045 * i, .055, -.8 + .085 * i) for i in range(19)]
[X.add(knock11(i, wet=.10, d=.28), q, .34 * (1, .85, .95)[i], .15) for i, q in enumerate(KN12)]; a, b = st('a_nobody'); X.add(doorcreak49(.55), a + .02, .10, .2); X.add(p9(woodblock(1150, .06)), a + .62, .07, .1); X.add(p9(woodblock(1500, .06)), a + .74, .06, .1)
X.add(clunk(240, .5), T_ON - .02, .14); X.add(power_up(.9), T_ON, .06) if 'power_up' in globals() else None; vl((50, 57, 62, 66), T_ON + .1, 1.6, .055, .5, .5); gl(93, T_ON + .35, .04, -.2)
a = st('a_room')[0]; seg(a, st('a_switch')[0], -31.0, 0, .27, ('mbox', 'uke', 'bass'), r=.4); tag_(A('a5', 2) - .06, 420, .06, -.4); tag_(A('a5', 5) - .06, 520, .06, .1); X.add(pop(760), A('a5', 8) - .10, .09, -.2); tag_(A('a5', 18) - .08, 340, .08, .4); X.add(p9(woodblock(900, .06)), st('a_pen')[0] + .75, .06, .2); paper_(A('a5', 28) - .1, .10)
a, b = st('a_switch'); drone((38, 45, 50), a, b + .1, .050, 1.2, .3); [steps([a + .15 + .36 * i], .05, .1) for i in range(4)]; q = A('a6', 6) - .08; tag_(q, 380, .07, .3); q = A('a6', 14) - .06; low(q, .20, 38, 1.8); vl((50, 53, 57), q, 1.9, .05, .1, .5, .5); gl(74, A('a6', 18) - .04, .06, .3)
a = st('a_ship')[0]; e_ = A('a7', 12) - .05; X.add(foghorn(1.7, 65.4), A('a7', 3) + .30, .06, .4); seg(a, e_, -29.5, 0, .195, ('mar', 'bass', 'shake', 'claps'), r=.03); X.add(pop(700), A('a7', 7), .06, .2); [thud(A('a7', 4) + .02 + .435 * i, .05, 110, -.4) for i in range(5)]
low(e_, .14, 38, 2.2); q = A('a7', 13) - .1; X.add(en(filt(white(1.6), [300, 2600], 'band') * np.sin(np.pi * np.linspace(0, 1, int(1.6 * SR))) ** 2, .3, .5), q - .2, .05); vl((50, 57, 62), q, 1.7, .05, .4)
a, b = st('a_turn'); X.add(en(filt(white(.9), [900, 6000], 'band') * np.sin(np.pi * np.linspace(0, 1, int(.9 * SR))) ** 3, .2, .3), a + .05, .05, .3); [X.add(under(creak(.32, 150 + 12 * i, 190, 6 + i), 1500), a + 1.1 + .52 * i, .05, .1 * (-1) ** i) for i in range(6)]; seg(a + .9, b, -31.5, 0, .27, ('pizz', 'upr'), r=.1); a, b = st('a_away'); X.add(foghorn(1.4, 58.3), a + .75, .035, .6); bot(57, a + .15, 1.2, .07, .2); bot(53, a + .85, .9, .05, .2)
a, b = st('a_lemon'); X.add(gulps(3, .26), a + .15, .10, .1); X.add(clink(1500, 4), A('a8', 5) - .02, .07, -.2); X.add(thump(130), A('a8', 5) - .02, .05); seg(a, S0('w1') - .05, -31.5, 48, .27, ('uke', 'bass'), r=.2)
def letter(line, eighth=.25, parts=HIS, db=-31.0, e0=0, **k): written(line); seg(S0(line) - .05, S1(line) + .05, db, e0, eighth, parts, r=.35, **k)
letter('w1'); a, b = st('a_write2'); X.add(en(filt(white(1.1), [900, 5200], 'band') * np.sin(np.pi * np.linspace(0, 1, int(1.1 * SR))) ** 2, .2, .3), a + .45, .02)
def tideout(name, ms=(62, 66, 59), g=.085): a, b = st(name); splash_(a + .25, .06, 1.3, 7, -.2); X.add(clink(1700, 6), a + .5, .025, .1); [bot(m, a + .95 + .52 * i, .9 if i < 2 else 1.3, g * (1 - .18 * i), .2, .6, i) for i, m in enumerate(ms)]
tideout('a_tide')
# ================ night two ================
card_(2); a = st('b_bottle')[0]; seg(a, S0('b2') - .1, -31.5, 0, .25, DAYB, r=.25, auto=[(a, 0), (A('b1', 11), 0), (S1('b1') + .05, -3)]); steps([a + .25 + .33 * i for i in range(6)], .06, -.3); X.add(clink(1900, 2), A('b1', 5) - .05, .06, .1); [X.add(gull(1400 + 90 * i, 3, 2 + i), a + .6 + 1.7 * i, .022, .6 - 1.0 * i) for i in range(2)]; tag_(A('b1', 10) - .08, 460, .06); bsn_((62, 59), S1('b1') + .02, .05, .14, .13)
paper_(st('b_page')[0] + .05, .12, 0, .4); q = st('b_page')[0] + .15; seg(q, S1('g1') + .15, -30.0, 0, .245, ANSW, r=.6)
a = st('b_doodle')[0]; seg(a, S1('b3') + .1, -30.0, 0, .215, ISLE, r=.2); [pen_(a + .1 + .42 * i, .3, .03, -.3, i + 2) for i in range(7)]; tag_(A('b3', 5) - .1, 500, .08, .4); a, b = st('b_hand'); [tag_(a + .06 + .22 * i, 420 + 90 * i, .08, -.4 + .8 * i) for i in range(2)]; bsn_((62, 59), S1('b3') + .04, .05, .14, .13)
a, b = st('b_map'); seg(a, b, -32.0, 0, .27, ('pizz', 'upr'), r=.15); pen_(A('b4', 2) - .1, .35, .07, -.2, 3); X.add(boing(230, .3), A('b4', 7) - .12, .035, .3)
a, b = st('b_dry'); q = A('b5', 7) - .1; seg(a, q, -31.0, 0, .22, DAYB, r=.05); bsn_((60, 58, 53), q + .05, .05, .22, .22); tag_(q, 380, .08, .3); tag_(A('b5', 11) - .1, 320, .08, .3); drone((41, 48), q, b, .035, .5, .3)
a, b = st('b_sea'); q = A('b5', 15) - .05; tag_(q, 460, .07); q = A('b5', 17) - .05; X.add(buzz(), q, .05); tag_(A('b5', 21) - .1, 420, .08, .4); X.add(en(pour(1.4), .05, .3), A('b5', 22), .05, .4); tag_(A('b5', 26) - .1, 520, .07, -.4); X.add(clink(2400, 5), A('b5', 24), .04, .4)
letter('w2', .235); a, b = st('b_look'); [X.add(p9(woodblock(420 + 40 * i)), a + .15 + .22 * i, .045, -.3 + .1 * i) for i in range(4)]; q = A('w2', 20) + .10; X.add(squeaky(.14, 1500, 3), q, .035, .2); X.add(p9(woodblock(1300, .06)), q + .16, .06, .2); tideout('b_tide', (59, 62, 54))
# ================ night three: water under the house, HELLO ================
card_(3); a, b = st('c_bottle'); X.add(snoring(.8, 2, 86.0), a + .05, .09, -.3); q = a + 1.30; X.add(clink(1250, 3), q, .16, .1); X.add(thump(150), q, .12, .1); X.add(gull(1500, 2, 5), a + 1.9, .02, .6); splash_(a + .5, .05, .9, 5, .4)
paper_(st('c_ans')[0], .10); seg(st('c_ans')[0] + .1, S1('g2') + .15, -30.0, 16, .245, ANSW, r=.5)
a = st('c_good')[0]; e_ = A('c2', 9) - .15; seg(a, e_, -31.0, 0, .215, ISLE, r=.12); X.add(pop(620), A('c2', 6) - .12, .08, -.3); a, b = st('c_look'); [X.add(p9(woodblock(500, .08)), A('c2', 10) - .05 + .55 * i, .025, .2) for i in range(2)]; X.add(in_cave(plopp(300), .75, d=1.8, tau=.55, lo=3200), Z('c2', 13) + .16, .24, .2)
a, b = st('c_rug'); X.add(whoosh(.35), A('c3', 4) - .15, .10, -.2); X.add(cloth(.3), A('c3', 4) - .1, .10, -.2); X.add(clunk(140, .4), A('c3', 5) - .05, .08); a = st('c_well')[0]; seg(a, S1('c3') + .15, -31.5, 0, .24, ('uke', 'bass', 'harp'), r=.4); q = A('c3', 11); X.add(pop(420), q - .12, .06, -.4); X.add(buzz(), q + .22, .035, -.4); tag_(A('c3', 15) - .08, 560, .08, .4)
a, b = st('c_rain'); X.add(en(rainfall(b - a + .3, 22), .15, .3), a, .13); X.add(in_cave(en(pour(3.4), .4, .8), .5, d=1.2, tau=.35), A('c3', 21), .055, .1); [tag_(A('c3', i) - .08, 400 + 70 * k, .07, p) for k, (i, p) in enumerate(((21, -.4), (24, .4), (27, .4)))]
a, b = st('c_boil'); X.add(en(crackle(b - a, 26), .2, .3), a, .05, .3); X.add(en(bubbling(b - a, 34, 240, 760, 4), .5, .3), a + .3, .10, .3); [X.add(tick(1500), A('c4', 3) + .25 * i, .022) for i in range(8)]; X.add(ding(1975), A('c4', 3) + 2.0, .05); q = A('c4', 9) + .10; X.add(plopp(360), q, .14, -.3); X.add(squeaky(.2, 1300, 5), q + .22, .03, -.3)
[X.add(gulps(1), S0('c4') + 4.35 + .52 * i, .17, .2 * (-1) ** i) for i in range(4)]; a, b = st('c_drink'); seg(a, b, -32.0, 0, .30, ('pizz', 'upr'), r=.1); [X.add(tick(1200 + 300 * (i % 2)), a + .12 * i, .018, .5) for i in range(20)]
a = st('c_drag')[0]; e_ = st('c_up')[0]; seg(a, st('c_plane')[0], -29.0, 0, .205, BAND, r=.2, auto=[(a, 0), (e_, 0), (e_ + .3, -5), (st('c_plane')[0], -5)]); [X.add(leaf12s(.36, i), a + .15 + .37 * i, .07, -.3 + .1 * i) for i in range(7)]
a, b = st('c_hello'); [X.add(leaf12s(.3, 10 + j), a - .45 + .273 * (j + .3) + .05, .06, -.5 + .25 * j) for j in range(5)]; [X.add(pop(400 + 70 * j), max(a, a - .45 + .273 * (j + 1)), .06, -.5 + .25 * j) for j in range(5)]; q = A('c5', 14) - .1; X.add(slide_whistle(.35, 420, 1300) if False else en(sweep(420, 1300, .30), .02, .06), q, .04, -.5); tag_(q + .06, 520, .08, -.4)
a, b = st('c_up'); X.add(en(filt(white(b - a), [120, 900], 'band'), .8, .4), a, .07); q = A('c5', 19) - .05; X.add(buzz(), q, .03, .4); X.add(en(plane12s(9.6), 1.4, 3.0) * 1.0, S0('c6') - .55, .16, .25)
a, b = st('c_plane'); seg(a, st('c_home')[0], -29.5, 0, .195, BAND, r=.3); X.add(crowdy := clap(), a + 1.0, .05, -.3); [X.add(clap(), a + 1.0 + .19 * i, .045, -.3) for i in range(1, 4)]; [X.add(whoosh(.28), T_WING + .02 + .349 * i, .11, .5 * (-1) ** i) for i in range(4)]
a, b = st('c_home'); q = A('c6', 18); seg(a, q - .1, -31.0, 0, .25, ('uke', 'bass'), r=.5, auto=[(a, 0), (q - .1, -5)]); kal_((69, 66), S1('c6') + .02, .06, .28)
letter('w3', .235, r_=0) if False else letter('w3', .235); q = wd('w3', 'crabs') - .1; X.add(crabs12s(1.5), q - .4, .10); X.add(pop(700), wd('w3', 'hi') - .06, .09); a, b = st('c_tide'); [X.add(tick(900), a + .2 + .13 * i, .012, -.4 + .05 * i) for i in range(15)]; [bot(m, a + .95 + .48 * i, .9, .085 * (1 - .15 * i), .2, .6, i) for i, m in enumerate((62, 66, 64))]
# ================ night four: the O ================
card_(4, (62, 65, 69)); X.add(thunder(2.4, 726, .2, .9), CS[4] + .55, .06, .4); a, b = st('d_tide'); drone((38, 45, 53), a, b, .06, 1.2, .5); q = T_O - .10; X.add(en(slosh(2.6, 9, 1.6), .25, 1.2), q, .26); X.add(en(filt(white(2.4), [200, 2600], 'band') * np.sin(np.pi * np.linspace(0, 1, int(2.4 * SR))) ** 2, .4, .8), q, .10); [bot(m, T_O + .55 + .5 * i, .9, .08 - .015 * i, .4, .7) for i, m in enumerate((62, 57, 53))]
a, b = st('d_hell'); [X.add(p9(woodblock(1300 + 200 * (i % 2), .05)), a + .9 + .13 * i, .018, .5) for i in range(5)]; X.add(gull(1320, 2, 7), a + .35, .018, -.6); bsn_((57, 53), S1('d1') + .04, .06, .22, .22)
a, b = st('d_bottle'); splash_(a, .12, 1.0, 4, .3); X.add(clink(1500, 5), a + .42, .09, .2); X.add(thump(130), a + .42, .06, .2); paper_(st('d_ans')[0], .10); q = S0('g3') - .1; seg(q, S1('g3') + .35, -30.0, 32, .24, ANSW, True, r=.4)
a = S0('d3') - .1; e_ = st('d_true1')[0]; low(a, .18, 38, 1.2); seg(a, e_, -29.5, 0, .185, ('str', 'low', 'drum'), r=.3, auto=[(a, 0), (A('d3', 8) - .1, 0), (A('d3', 8), -4), (A('d3', 20) - .1, -3), (A('d3', 20), 0)]); pen_(A('d3', 9) - .08, .22, .09, .3, 4); X.add(pop(480), A('d3', 14) - .12, .06, .3)
for i, q in enumerate((T_LEAF[0] + .25, T_LEAF[1] - .25)): X.add(leaf12s(.4, 20 + i), q - .1, .10, .1); thud(q + .08, .10, 110, .1)
X.add(leaf12s(.5, 30), T_LEAF[0] - .4, .08); vl((50, 57, 62, 66), T_LEAF[1] + .12, .8, .08, .04)
a = st('d_true1')[0]; e_ = st('d_noplane')[0]; seg(a, e_ - .1, -31.0, 0, .27, ('harp', 'pads', 'kal'), r=.5); X.add(en(plane12s(4.6, 2), .9, 1.6), a + .1, .14, .0); tag_(A('d3b', 6) - .1, 420, .07, .4); q = A('d3b', 12) - .1; tag_(q, 460, .07, -.4); q = A('d3b', 17) - .1; vl((50, 57, 62, 66, 69), q, 1.0, .09, .06); good(q, .05, .4)
# ---------------- the storm ----------------
for i, q in enumerate(BOLTS): X.add(thunder(2.6, 726 + 4 * i, (.5, .4, .3, .35, .4, .4, .4)[i], (.1, 0, .4, .45, .1, .1, .1)[i]), q + (.06, .05, .12, .14, .06, .06, .62)[i], (.34, .40, .16, .13, .26, .26, .24)[i], .5 * (-1) ** i)
a, b = st('d_noplane'); X.add(en(gustw := two11(polewind(2.2, 3)), .8, .5), a + .9, .10); q = A('d4', 4) - .1; e_ = S0('w4') - .1; seg(q, e_, -29.5, 0, .165, ('low', 'drum'), True, r=.3, auto=[(q, -2), (st('d_waves')[0], 1), (st('d_in')[0], -2), (e_, -4)]); q = A('d4', 9) + .55; X.add(plunge(2.0, 4, 1.4), q, .24); X.add(en(slosh(2.2, 5, 2.0), .3, .8), q - .5, .22)
a, b = st('d_in'); X.add(crabs12s(b - a + .2, 19, 5), a + .05, .15); [X.add(p9(woodblock(560 + 36 * i, .06)), a + .15 + .10 * i, .040, -.7 + .08 * i) for i in range(19)]; q = A('d4', 20) - .1; tag_(q, 420, .09)
letter('w4', .225, ('mar', 'pizz', 'bass'), -31.5, minor=False); vl((50, 57, 62), S0('w4'), S1('w4') - S0('w4'), .030, .8, .4, .6); a, b = st('d_hat'); q = wd('w4', 'took') - .05; X.add(whoosh(.5), q - .1, .12, .2); X.add(boing(260, .3), q + .02, .035); X.add(pop(420), q + 1.0, .07, .4); X.add(p9(woodblock(900, .06)), q + 1.06, .06, .4)
a, b = st('d_throw'); q = A('d5', 1); X.add(whoosh(.4), q - .10, .14, .3); seg(a, st('d_mail')[1] - .3, -30.0, 32, .165, ('low', 'drum', 'str'), True, r=.5, auto=[(a, 0), (st('d_mail')[0] + .6, 0), (S1('d5'), -7)]); a, b = st('d_mail'); splash_(a + .2, .16, 1.4, 8, .1, 1.6); bot(57, S1('d5') + .02, .55, .07, .2, .7)
# ================ night five: the light from the side ================
card_(5, (62, 65, 69)); a, b = st('e_night'); [X.add(gull(1420 + 60 * i, 3, 9 + i), a + .3 + 1.1 * i, .024, .6 * (-1) ** i) for i in range(2)]; kal_((62, None, 57), a + .6, .06, .4); X.add(squeaky(.12, 1200, 4), a + 1.7, .02, .1); a, b = st('e_bottle'); har((62, 66, 69, 74, 78), a + .02, .13, .035); X.add(clink(2100, 3), a + .02, .06); X.add(p9(woodblock(1200, .06)), a + .75, .05, .4)
paper_(st('e_ans')[0], .10); seg(st('e_ans')[0] + .1, S1('g4') + .3, -30.0, 48, .245, ANSW, True, r=.5); bsn_((62, 58), S0('e2') + .05, .035, .2, .2) if False else None; a, b = st('e_moon'); q = A('e2', 5) - .08; gl(86, q, .05); tag_(q, 460, .06)
a, b = st('e_curt'); q = A('e2', 9) - .15; [(X.add(whoosh(.14), q + .115 * i, .055, -.8 + .15 * i), X.add(p9(ratchet33(4, .022, 50 + i)), q + .115 * i, .022, -.8 + .15 * i)) for i in range(12)]; [M.add(p9(pizz(m, .5)), q + .115 * i, .09) for i, m in enumerate((74, 73, 71, 69, 67, 66, 64, 62, 61, 59, 57, 54))]
a, b = st('e_ships'); X.add(foghorn(1.2, 73.4), a + .1, .045, -.5); X.add(foghorn(1.0, 58.3), a + .7, .035, .5); a, b = st('e_sign'); q = A('e3', 10) - .10; low(q, .26, 38, 1.6); X.add(clunk(180, .5), q, .10); a, b = st('e_cant'); drone((38, 44, 50), a, S0('e4') - .1, .05, .5, .5); vl((50, 56, 62), S0('e3') + 3.6, 2.0, .040, .7, .5, .6)
a, b = st('e_table'); q = A('e4', 10) - .1; [paper_(q + .31 * i, .13, -.4 + .27 * i, .2) for i in range(4)]; seg(a, b, -32.5, 0, .30, ('pads', 'kal'), True, r=.6, keep=lambda i: i in LEFT12); a, b = st('e_lamp'); vl((45, 52, 57), a, b - a + .4, .035, .8, .4)
shine(SWEEPS[8], .05, 0, -36.0); shine(SWEEPS[0], .10, 8, -30.0); shine(SWEEPS[1], .12, 0, -28.5); [vl(ms, q + .1, 1.2, .035, .3, .4) for ms, q in (((57, 62, 65), SWEEPS[0]), ((57, 62, 64), SWEEPS[1]))]
a, b = st('e_press'); q = A('e6', 4) - .08; X.add(en(creak(.35, 120, 95, 3), .03, .1), q - .12, .05); thud(q, .14, 84); X.add(plopp(240), q + .14, .06); pen_(a + .05, .4, .03); [X.add(en(slosh(1.4, 6 + i, .9), .2, .5), A('e6', 7 + 6 * i) - .1, .12, -.4 + .8 * i) for i in range(2)]; tag_(wd('e6', 'groove') - .1, 400, .08, .3)
a, b = st('e_side'); q = A('e6', 20) - .2; X.add(lampclick(4), q, .10, -.6); gl(88, q + .15, .04, -.4); X.add(pop(620), A('e6', 26) - .1, .06); drone((38, 45), st('e_press')[0], b, .04, .8, .5)
seg(SWEEPS[3] + .08, SWEEPS[3] + 1.2, -30.0, 16, .115, ('ghost',), r=.9); X.add(en(filt(white(SWD), [2600, 9000], 'band') * np.sin(np.pi * np.arange(int(SWD * SR)) / (SWD * SR)) ** 1.5, .2, .3), SWEEPS[3], .025); shine(SWEEPS[4], .09, 24, -33.0); vl((45, 52, 57, 60), S0('e7') - .2, S1('e7') - S0('e7') + .6, .032, .8, .4)
a, b = st('e_not'); shine(SWEEPS[5], .06, 32, -36.0); low(S0('e8') - .05, .13, 38, 1.8); q = A('e8', 4) - .06; low(q, .12, 36, 2.0); shine(SWEEPS[6], .06, 40, -37.0); e_ = S0('e9') - .1; seg(Z('e8', 5) + .05, e_, -30.5, 0, .150, ('ghost', 'bottle', 'pads'), True, r=.8, a=.3, auto=[(Z('e8', 5), -2), (A('e8', 6) - .05, 0), (A('e8', 6), -4), (S1('e8'), -3), (S1('e8') + .15, 1.5), (e_, 0)])
a, b = st('e_tide'); [X.add(tick(900), a + .15 + .125 * i, .012, .4 * math.sin(i * .3)) for i in range(20)]; splash_(a + .1, .07, 1.2, 3, -.3); splash_(A('e9', 6), .07, 1.2, 4, .3); a, b = st('e_cork'); X.add(en(underwater(bubbling(1.4, 16, 200, 700, 6)), .05, .3), a, .12); X.add(in_cave(plip(900), .5), a + .28, .12, .3); X.add(in_cave(plip(760), .5), a + .95, .07, .3)
a, b = st('e_wash'); seg(st('e_tide')[0], b - .5, -32.5, 0, .28, ('pizz', 'upr'), True, r=.4); q = A('e9', 23) - .24; X.add(plip(700), q, .12, -.2); X.add(thumb12s(.6, 5), q + .02, .05, -.2); tag_(A('e9', 23) - .06, 360, .07, .2)
a, b = st('e_guy'); q = A('e10', 3); seg(a, A('e10', 15) - .5, -31.0, 0, .27, ANSW, True, r=.8); X.add(en(pour(4.2), .5, 1.2), q + .1, .06, -.3); [M.add(p9(np.sin(2 * np.pi * np.cumsum(hz(m) * np.linspace(1, .88, int(.6 * SR))) / SR) * decay(.6, .22)), q + .6 + .6 * i, .035, -.3) for i, m in enumerate((74, 71, 69, 66))]; q = A('e10', 15) - .06; low(q, .15, 38, 2.2); kal_((62,), q + .05, .10)
a, b = st('e_once')
for j in range(4): q = E12_STRIP[j]; X.add(whoosh(.18), q, .06, .5 * (-1) ** j); pen_(A('e11', 9) - .05 + .07 * j, .28, .05, -.3 + .2 * j, j + 1)
def fine2(t, g=.10): kal_((74, 69), t, g, .16, .35)      # "I'm fine": two friendly notes
fine2(A('e11', 9) - .03, .08); q = A('e11', 9) + .25; tag_(q, 520, .07, .5); a, b = st('e_never'); [X.add(pop(420 - 40 * j), A('e11', 13) - .2 + .16 * j, .05, -.3 + .2 * j) for j in range(4)]; q = A('e11', 16) - .1; low(q, .16, 36, 1.4)
a, b = st('e_need'); q = A('e12', 3) - .15; X.add(thumb12s(.8, 7), q, .09); drone((38, 45, 53), a, b + .3, .045, 1.0, 1.0); [bot(m, A('e12', 9 + i) - .06, (.45, .8, 1.5)[i], .13, .1, .55, i) for i, m in enumerate((57, 60, 62))]      # I need help
a, b = st('e_step'); seg(a, st('e_short')[0] + .3, -32.0, 0, .30, ('kal', 'pads'), True, r=.8, keep=lambda i: i % 4 == 0); [X.add(p9(woodblock(1200 + 150 * i, .05)), a + 1.5 + .16 * i, .016, -.4) for i in range(3)]; [pen_(a + .8 + .5 * i, .3, .02, .1, i) for i in range(4)]; q = A('e13', 13) - .1; pen_(q, .75, .075, .1, 3); X.add(tick(700), q + .80, .03, .1); bot(57, q + 1.45, 1.1, .08, .15, .7)
# ================ night six: the thumb ================
card_(6, (62, 65, 68)); a, b = st('f_bottle'); steps([a + .12 + .43 * i for i in range(5)], .06, -.2); seg(a + .1, st('f_help')[0], -32.0, 0, .33, ('pizz', 'bass'), True, r=.3, keep=lambda i: i % 2 == 0); q = A('f1', 7) - .2; X.add(clink(1500, 3), q, .07); a, b = st('f_help'); paper_(a, .10); [bot(m, A('f1', 15) - .06, 1.1, .10, .1, .55) for m in (62,)]
q = T_PRINT - .1; X.add(reverse_swell(tone(hz(62), .8, (1, .4, .2)), .8, .3), q - .7, .05); low(q + .05, .20, 38, 2.0); pen_(q + .08, .35, .07, .2, 6); gl(81, q + .1, .05, .3); gl(80, q + .5, .04, .3)
DET = ('pizz', 'upr', 'shake'); a = st('f_sea')[0]; e_ = A('f3', 5) - .1; seg(a, e_, -31.0, 0, .25, DET, True, r=.05); [X.add(en(slosh(1.8, 7 + i, 1.3), .4, .7), S0('f2') + .10 if i == 0 else A('f2', 6) - .05, .17, -.2 + .4 * i) for i in range(2)]; good(A('f2', 5) - .15, .05, .5); X.add(buzz(), A('f2', 10) - .15, .045, .5); q = A('f2', 13) - .15; tag_(q, 360, .09, .3); X.add(p9(woodblock(420)), q + .02, .10, .3)
a, b = st('f_yours'); X.add(pop(380), a, .07, .2); [X.add(cloth(.12, i), a + .95 + .28 * i, .05, .3) for i in range(3)]; a, b = st('f_mittens'); q = A('f3', 6) - .1; [(thud(q + .1 * i, .035, 90, -.5 + i), X.add(cloth(.2, i + 4), q + .1 * i, .018, -.5 + i)) for i in range(2)]; bsn_((58, 57), S1('f3') + .02, .05, .16, .14)
a, b = st('f_look'); drone((38, 45, 53), a, b, .045, .8, .4); [(tag_(A('f4', 8) - .10 + .20 * i, 420 + 70 * i, .085, (-.4, .4)[i % 2]), gl((74, 77, 80, 83)[i], A('f4', 8) - .10 + .20 * i, .045, (-.4, .4)[i % 2])) for i in range(4)]
a, b = st('f_close'); vl((50, 53, 56), a, b - a + .3, .035, .5, .4, .5); q, z = A('f5', 8) - .1, A('f5', 18) + .35; X.add(thumb12s(z - q, 2), q, .17, .05)
def fade_keep(a, b, e0, eighth):      # note i of the tune is still there as long as the thumb has not come to it
    r = np.random.default_rng(4); o = {i: r.random() for i in range(64)}; return lambda i: i in LEFT12 or o[i % 64] > clamp12(((i - e0) * eighth) / (b - a) * 1.25)
def clamp12(x): return max(0.0, min(1.0, x))
seg(q, z + .2, -31.5, 0, .155, ('mar', 'bottle'), r=.5, keep=fade_keep(q, z, 0, .155))
a, b = st('f_pen'); seg(a, b, -31.5, 0, .27, ('kal', 'bottle', 'pads'), r=.4, keep=lambda i: i % 4 == 0); q = A('f5', 28) - .15; X.add(pop(500), q, .06, .4); X.add(buzz(), q + .28, .04, .4); [X.add(pop(420), A('f5', 26) - .08 + .08 * i, .04, -.5 + i) for i in range(2)]; a, b = st('f_have'); good(A('f5', 33) - .08, .06); X.add(tick(1300), a + .15, .05, .3)
a, b = st('f_say'); q, z = A('f6', 3) - .2, A('f6', 9) + .1; X.add(thumb12s(z - q, 9), q, .11, .1); [bot(m, z + .15 + .4 * i, .7, .07, .2) for i, m in enumerate((62, 57))]; a, b = st('f_wait'); seg(a, b, -31.0, 0, .26, ANSW, r=.4); [X.add(clink(1500 + 130 * i, 2 + i), a + .62 + .6 * i, .045, -.4) for i in range(4)]
a, b = st('f_crabs'); X.add(crabs12s(.7, 9, 6), a + .1, .05); bsn_((60, 59, 57, 53), S1('f6') + .02, .06, .15, .14)
# ---------------- the four answers again ----------------
a = st('i_thumb')[0]; e_ = st('f_more')[0]; X.add(thumb12s(S1('i1') - S0('i1') + .1, 11), S0('i1') - .35, .075, .1); seg(S0('i1') - .2, e_ - .1, -31.0, 0, .255, HERS, r=.6, keep=lambda i: i in LEFT12, auto=[(a, 0), (S0('i4') - .1, 0), (S1('i4') + .1, -1), (e_, -6)]); X.add(clink(1600, 5), st('i_rock')[0] + 1.6, .03, -.3)
q = S1('i3') - .30; thud(q, .13, 100, .3); X.add(pop(300), q, .05, .3); a, b = st('i_torch'); X.add(lampclick(3), a + .05, .06, .2); q = S1('i4') - .35; X.add(en(filt(white(1.6), [250, 4200], 'band') * np.sin(np.pi * np.linspace(0, 1, int(1.6 * SR))) ** 2.5, .3, .5), q - .75, .10); X.add(en(tone(hz(38), 1.6, (1, .5, .3)), .6, .7), q - .7, .05)
# ================ every word he knows ================
a = S0('f7') - .1; e_ = st('f_four')[0]; seg(a, e_ - .05, -30.0, 0, .175, ('str', 'low', 'drum', 'mar'), r=.08, auto=[(a, 0), (S0('f8') - .1, 0), (S0('f8'), -4), (e_, -4)]); q = A('f7', 4) - .1; thud(q + .1, .12, 100); paper_(q, .13); X.add(en(page10s(1.4, 21) if True else white(1), .03, .4), st('f_floor')[0] + .02, .12, .1)
for i in range(11): q = A('f8', i); X.add(p9(marimba(hz((62, 64, 66, 69, 71, 74, 71, 69, 66, 64, 74)[i]), .6)), q + .03, .042, -.5 + .1 * i); pen_(q + .02, max(.18, Z('f8', i) - q), .038, .1, i + 1)
a, b = st('f_four'); seg(a, S1('f9') + .3, -31.5, 0, .33, ('uke', 'bass'), r=.12, keep=lambda i: i % 2 == 0, auto=[(a, 0), (A('f9', 14) - .15, 0), (A('f9', 14) - .10, -60), (TOT, -60)]); [X.add(tick(900 if i % 2 else 1200), a + .3 + .5 * i, .03, .5) for i in range(4)]; X.add(big_yawn(.8), a + 1.0, .03, -.2); tag_(A('f9', 1) - .1, 420, .07, .4); X.add(whoosh(.7), st('f_all')[0] + .1, .06)
q = A('f9', 14) - .08; X.add(p9(tape_stop(p9(np.asarray(mail12(0, 4, .33, ('uke', 'bass')))[:int(.5 * SR), 0]), .4)) if 'tape_stop' in globals() else pop(200), q - .10, .04); [X.add(clack12, S1('f9') + .10 + .14 * i, .13, .1) for i, clack12 in enumerate((p9(woodblock(760, .1)), p9(woodblock(560, .1))))]
# ================ night seven: her name ================
card_(7, (62, 66, 71)); a, b = st('k_run'); q = A('k1', 6) - .1; seg(q, a + (b - a) - .30, -29.5, 0, .150, ('mar', 'bass', 'shake', 'drum'), r=.1); steps([q + .05 + .25 * i for i in range(5)], .10, -.2); X.add(rub(.35, 200, 2600), q + 1.22, .12, .2); X.add(cork(), q + 1.55, .16, .3); paper_(q + 1.75, .10, .3)
a = S0('i5') - .1; e_ = S0('k2') - .1; seg(a, e_, -30.0, 0, .27, HERS, r=.5, keep=lambda i: i in LEFT12); WAYS = [w[1] for w in E.L['i5'].words] + [w[1] for w in E.L['i6'].words]; [X.add(thumb12s(.16, 20 + i), q - .22, .022, .0) for i, q in enumerate(WAYS) if i not in (0, 32)]
a = st('k_boat')[0]; X.add(under(hullhit(.8, 3, 1.2), 900), a + .75, .07, .3); X.add(woodsplit(4, .8), Z('i5', 10) + .04, .12, .3); a, b = st('k_never'); X.add(en(filt(white(1.4), [250, 4200], 'band') * np.sin(np.pi * np.linspace(0, 1, int(1.4 * SR))) ** 2.5, .3, .4), a - .15, .06)
X.add(shimmer([hz(m) for m in (74, 78, 81, 86)], .05, 1.2), S1('i5') + .05, .05); a, b = st('k_flash'); seg(a, st('k_idea')[0], -32.0, 0, .25, ('pizz', 'upr'), r=.1); q = A('k2', 5) - .12; X.add(lampclick(5), q, .12, .4); gl(90, q + .02, .05, .4); tag_(q, 480, .06, .4)
a, b = A('k2', 18) - .10, A('k2', 22) - .10; X.add(thumb12s(b - a, 13), a, .10, .05); vl((57, 62), st('k_idea')[0], a - st('k_idea')[0], .028, .8, .4); q = b + .20; har((50, 57, 62, 66, 69, 74), q, .14, .03); X.add(pop(540), q, .06); vl((50, 57, 62, 66), q, 1.1, .05, .1)
a, b = st('k_nq'); seg(a + .3, A('k3', 13) - .05, -32.0, 0, .25, ('uke', 'bass'), r=.03); X.add(en(underp := under(np.asarray(toymotor(2.6) if 'toymotor' in globals() else prop8(2.6, 14.0)), 1500), .3, .4), a + .2, .045, -.3); q = A('k3', 13) + .02; X.add(under(hullhit(.9, 4, 1.2), 1200), q, .08, .2); X.add(woodsplit(5, .8), S1('k3') + .04, .14, .2); bsn_((57, 52), S1('k3') + .12, .05, .2, .18)
a = S0('i6') - .1; e_ = A('i6', 8) - .1; seg(a, e_, -31.0, 32, .27, HERS, r=.3, keep=lambda i: i in LEFT12); [X.add(p9(woodblock(420 + 80 * i)), A('i6', 0) - .02 + .16 * i, .035, .2) for i in range(3)]; X.add(click(700), A('i6', 4) + .3, .06, .2); low(A('i6', 5) - .06, .12, 38, 2.2); bsn_((65, 64), S1('i6') + .04, .055, .16, .16); X.add(tick(800), S1('i6') + .45, .05, .3)
a, b = st('k_only'); seg(a, A('k4', 12) - .1, -32.0, 0, .29, ('pizz', 'upr'), r=.15, keep=lambda i: i % 2 == 0); q = A('k4', 12) - .05; pen_(q, .5, .06, .2, 4); gl(74, A('k4', 15) - .05, .06, .3); gl(81, A('k4', 15) + .15, .04, .3)
a, b = st('k_send'); seg(a, S0('w7') - .05, -32.0, 0, .30, ('kal', 'uke', 'bass'), r=.3); written('w7', .040); q_ = syll('w7'); seg(S0('w7') - .05, q_[0] - .35, -32.0, 16, .30, ('kal', 'pads'), r=.7); [M.add(reverb(y, 1.9, .6, 5200, .45, 29), t - .01, .075) for t, y in question12(q_, lambda m, i: p9(kal(hz(m), 1.8)))]; vl((40, 52, 59, 62, 66), q_[-1], 1.5, .040, .3, .4)
a, b = st('k_up'); drone((38, 45, 53), a, T_GO - .02, .055, 1.0, .02); [X.add(clunk(300 + 30 * (i % 2), .15), a + .2 + .36 * i, .045, -.3 + .15 * i) for i in range(4)]; a, b = st('k_know'); vl((50, 57, 62, 65), a, T_GO - .05 - a, .030, .8, .4, .5)
a = st('k_clack')[0]; X.add(en(lens12s(T_GO - a + .06, 9), .02, .05), a, .11); X.add(clack12s(), T_GO, .62); X.add(power_down(1.5, 120), T_GO + .02, .12); [X.add(p9(filt(tone(410 - 26 * i, .09, (1, .5, .3)) * decay(.09, .018), 1600)), T_GO + .30 + .16 * i * (1 + .16 * i), .040 * .8 ** i) for i in range(5)]
# ---------------- nothing ----------------
a, b = st('k_dark'); [X.add(pop(240), a + q, .014) for q in (.76, 1.26)]; [X.add(p9(woodblock(1500, .04)), a + .5 + .25 * i, .010, -.6 + .6 * i) for i in range(3)]; a, b = st('k_eye'); [X.add(tick(620), a + .3 + .68 * i, .016, .3) for i in range(6)]; drone((38, 45), A('k7', 6), S0('k8') - .2, .022, 2.0, 1.2); X.add(p9(woodblock(1300, .04)), st('k_sit')[0] + 1.1, .012, .4)
gl(93, T_STAR1, .10, .35, 3.0); gl(98, T_STAR1 + .02, .035, .35, 2.4)
q = T_STARS; X.add(reverse_swell(np.asarray(strings((62, 66, 69, 74, 78), 1.2, 3))[:, 0], 1.0, .4), q - .9, .05); vl((38, 50, 57, 62, 66, 69, 74), q + .05, S0('k10') - q - .5, .170, 1.1, .5); X.add(np.asarray(grain11((74, 78, 81, 85, 86, 90), 3.6, 170, 3, .8)), q, .22); har((50, 57, 62, 66, 69, 74, 78, 81), q + .30, .14, .085, 3.0); seg(q + 1.0, S0('k10') - .15, -31.0, 0, .30, ('kal', 'harp', 'pads'), r=.7, a=.5, keep=lambda i: i in LEFT12)
[(kal_(((78, 81)[i % 2],), T_WAVE + .28 + .561 * i, .085 - .008 * i, .2, .6, .5), None) for i in range(6)]
a = S0('k10') - .1; e_ = A('k10', 8) - .10; X.add(en(two11(lens12s(e_ - a + .06, 12)), .02, .05), a, .10); X.add(en(tone(hz(86), e_ - a, (1, .3, .2)) * .5 + filt(white(e_ - a), [1200, 7000], 'band') * .5, .02, .03), a, .022); X.add(click(700), e_, .12); X.add(thump(90), e_, .10); [kal_(((78, 81)[i % 2],), e_ + .9 + .561 * i, .055, .2, .6, .5) for i in range(5)]; vl((50, 57, 62, 66), e_ + .3, 3.0, .040, .9, .4)
q = A('k10', 16) - .1; X.add(foghorn(1.5, 58.3), A('k10', 20) - .10, .05); drone((38, 44), q, A('k10', 22) - .1, .04, .3, .2); X.add(cloth(.3), T_HAT - .40, .10, .2); X.add(whoosh(.25), T_HAT - .35, .05, .2); har((62, 66, 69, 74), T_HAT - .02, .09, .05)
q = T_HELLO; vl((38, 50, 57, 62, 66, 69), q - .15, 3.1, .095, .7, .5); [bot(m, q + dt, d, g, p, .6, i) for i, (m, dt, d, g, p) in enumerate(((74, .0, .5, .11, .4), (69, .42, 1.0, .11, .4), (62, 1.10, .5, .12, -.4), (66, 1.52, 1.2, .12, -.4)))]; M.add(choir7((62, 66, 69, 74), 2.6, 3, 2, .6), q + .2, .05); X.add(np.asarray(grain11((74, 78, 81, 86), 2.2, 50, 9)), q + .3, .06)
# ================ on the coast ================
for q, d in RINGS: X.add(phonebell(d, 3), q, .20 if q < S0('k12') else .24, -.3)
a = st('k_phone')[0]; [X.add(p9(woodblock(700 if i % 2 else 900, .04)), a + .25 + .5 * i, .022, .4) for i in range(5)]; a, b = st('k_radio'); X.add(en(radiohiss8(st('k_ships')[1] - a, 3), .03, .1), a, .028, .3); X.add(click(1500), a + .5, .07, .1); tag_(A('k11', 12) - .1, 420, .07, -.4); a, b = st('k_ships'); X.add(click(1200), a + .06, .06, .4); [X.add(under(creak(.3, 150, 185, 8), 1400), a + .5 + .8 * i, .03) for i in range(2)]; tag_(a + .15, 520, .06, .4); X.add(foghorn(1.0, 73.4), S1('k11') - 4.0, .02, -.6)
seg(st('k_radio')[0], S0('k12') - .1, -32.0, 0, .235, ('pizz', 'upr', 'shake'), True, r=.2); a, b = st('k_call'); [X.add(dtmf(*p, .08), a + .15 + .12 * i, .030, .3) for i, p in enumerate(((770, 1336), (697, 1209), (852, 1477), (770, 1209), (941, 1336)))]; pen_(wd('k11', 'person') - .1, .3, .06, -.4, 2)
a = st('k_ring')[0]; [X.add(p9(woodblock(700 if i % 2 else 900, .04)), a + .15 + .5 * i, .020, .4) for i in range(8)]; a, b = st('k_gone'); q = A('k12', 11) - .1; low(q, .16, 36, 2.2); vl((50, 53, 57), q, 1.9, .040, .3, .4)
a = st('k_leave')[0]; seg(a, st('k_days')[0], -32.0, 0, .30, ('kal', 'pads'), True, r=.5, keep=lambda i: i in LEFT12); X.add(en(under(np.asarray(toymotor(2.4) if 'toymotor' in globals() else prop8(2.4, 14.0)), 1300), .2, 1.2), a, .06, .2); X.add(gull(1380, 2, 4), a + .4, .02, -.5); tag_(A('k13', 3) - .1, 380, .06, -.4); a, b = st('k_note'); [X.add(pop(520 - 120 * i), A('k13', 5 + 3 * i) - .1, .07, -.1) for i in range(2)]
a, b = st('k_days'); q0, q1 = a, A('k13', 15) + .15; [(X.add(p9(filt(white(.10), [900, 6000], 'band') * decay(.10, .02)), q0 + (i + .4) * (q1 - q0) / 9.4, .07, -.3 + .07 * i)) for i in range(9)]; low(A('k13', 14) - .05, .15, 36, 1.8); a, b = st('k_noticed'); q = A('k13', 19) - .1; [(X.add(whoosh(.14), q + .10 * i, .055, -.8 + .15 * i), X.add(p9(ratchet33(4, .022, 60 + i)), q + .10 * i, .02, -.8 + .15 * i)) for i in range(12)]; [M.add(p9(pizz(m, .5)), q + .10 * i, .07) for i, m in enumerate((50, 53, 57, 59, 62, 65, 69, 71, 74, 77, 81, 83))]; X.add(pop(560), A('k13', 21) - .1, .06, -.2); X.add(crowd(1.6), S1('k13') - .4, .020)
# ================ morning ================
card_(8, (62, 66, 69, 74)); [X.add(gull(1380 + 70 * i, 3, 12 + i), CS[8] + 1.6 + 2.9 * i, .022, .7 * math.sin(i * 2.1)) for i in range(14)]
a = S0('m1') - .1; vl((38, 50, 57, 62, 66, 69, 74), a, 5.2, .085, 1.6, .5); har((50, 57, 62, 66, 69, 74, 78), a + .7, .10, .10, 3.0); X.add(en(plane12s(7.4, 3), 2.0, 2.2), A('m1', 6) - .7, .17, .1); [X.add(whoosh(.28), st('m_plane')[0] + .37 + .349 * i, .09, .5 * (-1) ** i) for i in range(3)]; seg(st('m_right')[0], S0('m2') - .1, -28.0, 0, .225, ('kal', 'harp', 'pads', 'bass'), r=.6)
a, b = st('m_ask'); tag_(a + .1, 460, .07, .3); steps([a + .1, a + .5], .05, .4); a, b = st('m_fine'); q = A('m2', 8); fine2(q - .02, .07); q1, q2, q3 = A('m2', 8), A('m2', 11), Z('m2', 13); [X.add(tick(1100 + 60 * i), t, .022) for i, t in enumerate([q1 + .15 * j for j in range(2)] + [q2 + (q3 - q2) * j / 5 for j in range(5)])]; seg(st('m_ask')[0], T_FINE, -31.5, 0, .235, ('uke', 'bass', 'shake'), r=.06)
X.add(gull(1290, 2, 30), T_FINE + .7, .02, .6); X.add(p9(woodblock(1300, .05)), T_FINE + 1.3, .02, -.5); X.add(p9(woodblock(1550, .05)), T_FINE + 1.43, .02, -.5)
wa, wb = T_WIPE[0], T_WIPE[1] - .25; [X.add(thumb12s((v - u) * (wb - wa), 30 + i, 34.0, nl=420.0, nh=3000.0), wa + u * (wb - wa), .085, -.2 + .2 * i) for i, (u, v) in enumerate(((0, .46), (.52, .72), (.78, .96)))]; X.add(whoosh(.2), T_WIPE[1], .05); X.add(pop(520), T_WIPE[1] + .30, .07)
# "I need help": the same three notes as on night five, and now somebody plays along
q = S0('m3') - .06; vl((38, 50, 57, 62, 66, 69), q, 3.0, .105, .5, .5); [bot(m, A('m3', i) - .05, (.45, .8, 1.3)[i], .13, .1, .5, i) for i, m in enumerate((62, 64, 66))]; har((50, 57, 62, 66), q, .08, .06); q = A('m3', 3) - .05; seg(q, S0('m4') - .1, -29.5, 48, .235, ('kal', 'harp', 'pads', 'bass', 'str'), r=.4); gl(86, A('m3', 6) - .05, .07, .5)
a = st('m_ida')[0]; e_ = A('m4', 3) - .1; har((62, 66, 69, 74, 78, 81), A('m4', 2) - .08, .12, .035); good(a + .55, .05, .3); seg(a, e_, -30.5, 0, .235, ('bottle', 'harp', 'pads', 'kal'), r=.2, keep=lambda i: i in LEFT12); q = A('m4', 5) - .05; z = S1('m4') + .25; seg(q, z, -31.0, 0, .115, ('mar', 'uke', 'pizz', 'glock'), r=.02, auto=[(q, -6), (S1('m4'), 0), (z, 5)]); [X.add(pop(400 + 24 * i), q + .13 * i, .025, .6 * math.sin(i)) for i in range(18)]
a, b = st('m_hello'); X.add(pop(640), S0('i7') - .04, .06, .4); [X.add(p9(woodblock(1300 + 200 * i, .05)), S1('i7') + .35 + .13 * i, .016, .5) for i in range(2)]; q = S1('i8') + .02; bsn_((62, 66, 69), q, .06, .12, .11); X.add(laughter([.0, .17, .33], 'him', 2) if False else pop(300), q + .3, .0)
a = st('m_sub')[0]; e_ = st('m_lights')[0]; seg(a, e_, -28.0, 0, .195, BAND, r=.25, auto=[(a, 0), (S0('m5') - .05, 0), (S0('m5'), -2), (S1('m5'), -1), (S1('m5') + .1, 2.5), (e_, 2.5)]); [(X.add(whoosh(.22), a + .5 + .28 * i, .05, .6 - .2 * i), X.add(thump(170), a + 1.05 + .28 * i, .07, -.2)) for i in range(5)]; good(A('m5', 4) - .04, .07, -.4); X.add(en(creak(.2, 420, 520, 3), .02, .08), a + .35, .03, -.2)
a, b = st('m_lights'); [X.add(p9(glock(hz((74, 76, 78, 81, 83, 86)[i % 6] + 12 * (i // 18)), .5)), a + .95 * i / 36, .030, -.8 + 1.6 * (i % 9) / 8) for i in range(36)]; q = A('m6', 3) - .05; tag_(q, 420, .08); vl((50, 57, 62, 66), q, 1.2, .05, .1); a = st('m_check')[0]; e_ = st('m_pen')[0]; seg(st('m_lights')[0] + .9, e_, -31.5, 0, .225, ('mar', 'uke', 'bass', 'shake'), r=.3); q0, q1 = A('m6', 10) - .1, Z('m6', 16); [(X.add(pop(560 + 40 * i), q0 + (q1 - q0) * (i + .5) / 8.2, .06, .3), pen_(q0 + (q1 - q0) * (i + .3) / 8.2, .14, .03, .3, i + 1)) for i in range(8)]
a, b = st('m_pen'); seg(a, st('m_37')[0] + .1, -32.0, 0, .30, ('kal', 'pads'), r=.7); X.add(tick(900), A('m6', 20) + .55, .05); q = Z('m6', 23) + .42; pen_(q, .55, .07, .0, 5); q = T_37 + .30; pen_(q, .95, .06, .0, 7); pen_(S1('m6') + .20, .2, .07, .3, 8); good(S1('m6') + .40, .07, .3); gl(86, T_37, .05); q = Z('m6', 23) + .2; vl((50, 57, 62, 66), q, st('m_mail')[0] - q, .045, .8, .4)
a = st('m_mail')[0]; e_ = st('m_still')[0]; seg(a, e_, -30.0, 0, .22, ISLE, r=.4); steps([a + .1 + .36 * i for i in range(4)], .05, .1); q = A('m7', 4) - .1; X.add(en(creak(.25, 420, 520, 4), .02, .08), q, .05, .4); tag_(q, 520, .07, .4); a, b = st('m_drawer'); q = A('m7', 12) - .1; X.add(en(rumble(.6), .05, .15) if 'rumble' in globals() else clunk(150, .4), q, .10, .2); [X.add(p9(woodblock(1300 + 160 * (i * 7 % 6), .05)), q + .15 + .05 * i, .035, .3) for i in range(12)]; good(A('m7', 17) - .05, .05)
# ================ the last letter ================
a, b = st('m_still'); paper_(a + .05, .13); seg(a, RUB7[1], -31.0, 0, .235, ('kal', 'uke', 'bass'), r=.8, keep=lambda i: i in LEFT12 or i < 7 or (i < 18 and i % 2 == 0) or (i < 26 and i % 4 == 0))
for i, (u, v, g) in enumerate(((RUB7[0], RUB7[0] + 1.25, .15), (RUB7[0] + 1.50, RUB7[1] - .22, .15), (T_CAN, T_CAN + .50, .17), (T_CAN + .66, T_CAN + .84, .12))): X.add(thumb12s(v - u, 40 + i), u, g, (-.2, .0, -.4, .3)[i])
q_ = syll('i9'); assert q_[0] is None; q6 = q_[1:]
for (t, y), (_t, z) in zip(question12([0] + q6, lambda m, i: p9(kal(hz(m), 2.0)), first=False), question12([0] + q6, lambda m, i: bottle12s(m - 12, .34 if i < 6 else 2.2, i), first=False)): M.add(reverb(y, 2.0, .6, 5200, .45, 29), t - .01, .085); M.add(reverb(z, 2.0, .6, 4000, .45, 27), t - .01, .085, .2)
q = q6[-1] + .06; vl((38, 50, 57, 62, 66, 69, 74), q, TOT - q - .1, .150, .35, .5); har((50, 57, 62, 66, 69, 74, 78), q + .10, .14, .05, 3.0); X.add(np.asarray(grain11((74, 78, 81, 86), 2.0, 40, 21)), S1('i9') + .1, .05); low(q, .12, 38, 2.6)
q = S1('i9') + .62; thud(q, .15, 105, -.1); X.add(cloth(.15, 3), q - .05, .06, -.1); gl(90, q + .16, .06, -.1); gl(93, q + .30, .04, -.1)
def dip(a, b, g, r=.05):
    """Music and effects quieter from a to b."""
    i, j = int((a - r) * SR), int((b + r) * SR); e = np.interp(np.arange(i, j) / SR, [a - r, a, b, b + r], [1, g, g, 1])[:, None].astype(np.float32); [m.b.__setitem__(slice(i, j), m.b[i:j] * e) for m in (M, X)]
dip(S0('title') - .02, S1('title') - .02, .80)
if __name__ == '__main__':
    import sys
    k = int(.25 * SR); r_ = np.linspace(1, 0, k)[:, None].astype(np.float32); [m.b.__setitem__(slice(n - k, n), m.b[n - k:n] * r_) for m in (M, X, B)]
    if 'levels' in sys.argv: shot_levels(E, V, M, X, B, .80, 1.0)
    mixdown_long(E, 'L12', V, M, X, B, music=.80)
