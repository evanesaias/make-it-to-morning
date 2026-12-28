"""Sound for Long 8. The tune is a mirror (sound_pole.py): his line falls from D, hers climbs from it. It gets lower with the sun until June 21, there they dance to it, then his half is alone for seventy-one days;
at sunrise they change sides, and only in the last scene do both go the same way. Whenever he stops a story at the best part, the tune stops one bar before its end, too; the last bar comes when somebody knocks.
June's radio hisses as long as the knob is up (vol8), and it is dead quiet when it is at zero: that is the clue, and nobody says it."""
from sound_pole import *
import sound_pole as P8
import L8 as E
from L8_base import S0, S1, A, Z, CS, TOTAL, KNOCKS, KN, vol8, fdir8, BED0, BED1, T_PLUG, T_SUNUP, T_DANCE, T_DANCE1, T_OPEN, T_DOOR
from L8_a import CLAPS, TRIP
from L8_b import MORN, WAKE
from L8_c import FT
TOT = E.TOTAL; n = int(TOT * SR)
class PeakMix(LongMix):
    """Everything that comes in is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0):
        x = np.asarray(x, np.float64); m = np.abs(x).max()
        if t < 0: x = x[int(-t * SR):]; t = 0
        super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = LongMix(TOT), PeakMix(TOT), PeakMix(TOT), LongMix(TOT)
NAMES = [f.__name__ for _, f in E.SHOTS]; ST = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; st = lambda name: ST[name]
def rng8(a, b, v, **more):
    """The same level for all shots from a to b, with exceptions."""
    i, j = NAMES.index(a), NAMES.index(b); return {q: more.get(q, v) for q in NAMES[i:j + 1] if more.get(q, v) > 0}

# ---------------- voices ----------------
JUNE = ('june', 'junesoft'); HERSIDE = {'a_june', 'a_notes', 'b_page', 'b_bear', 'b_then', 'c_wow', 'c_dinner', 'd_june', 'e_wait', 'e_no', 'e_still', 'e_june', 'e_hi', 'e_antenna', 'f_fine', 'g_call', 'g_early', 'g_long', 'a_far'}      # here one stands next to her, everywhere else she comes out of his radio
nar = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
ROOM['hush'] = (.7, .13, 4200, .08); GAIN['hush'] = 1.05; EFFECT['hush'] = nar
class Part:
    TOTAL = E.TOTAL; L = {k: o for k, o in E.L.items() if o.who not in JUNE}
put_voices(Part, V); tt_ = np.arange(0, TOT + .01, .01); volc = np.array([vol8(q) for q in tt_]); side = np.array([1.0 if NAMES[max(i for i in range(len(E.STARTS) - 1) if E.STARTS[i] <= q + 1e-6)] in HERSIDE else 0.0 for q in tt_])
def loudness(v): return np.where(v < .03, 0, np.clip(v / .80, 0, 1.0) ** .75)      # what the knob does
def voice_june():
    for o in E.L.values():
        if o.who not in JUNE: continue
        x, sr = sf.read(o.wav); x = resample_poly(x, SR, sr); act = np.abs(x) > .02; lev = lambda y, g: y * .15 * g / (np.sqrt((y[act] ** 2).mean()) + 1e-9); near = lev(nar(x), 1.02); far = lev(on_radio(x), .98); t = o.t0 + np.arange(len(x)) / SR; s = np.interp(t, tt_, side); s = smooth(s, .004) if len(s) > 10 else s; v = loudness(np.interp(t, tt_, volc)) if o.t0 > S1('n2l') else np.ones(len(x)); y = near * s + far * (1 - s) * v
        y = np.tanh(y * 1.7) / 1.7 * 1.08; V.add(reverb(y, .45, .08, 4600, .06), o.t0)
voice_june()

# ---------------- beds, by shot ----------------
wind_ = {**rng8('o_job', 'o_leave', .30), 'o_sept': .10, 'o_alone': .55, 'o_title': .26, 'card1': .20, **rng8('a_good', 'a_good', .22), 'a_board': .24, **rng8('a_round', 'a_gone', .26, a_gone=.40), 'card2': .30, 'b_stars': .34, 'b_slow': .10, 'card3': .34, 'c_skin': .42, 'c_flags': .46, 'c_middle': .16, **rng8('d_flag', 'd_torch', .34), 'd_climb': .36, 'd_her': .34, 'card5': .30, **rng8('f_light', 'f_yours', .26), 'f_four': .20, 'f_both': .16, 'f_plane': .16, 'f_sign': .24, 'f_north': .24, 'card6': .24, 'g_dark': .40, 'g_open': .30, 'g_morning': .26, 'g_land': .20, 'g_jump': .34, 'g_weeks': .12, 'g_end': .26}
storm = {'card4': .40, 'd_storm': .22, 'd_rule': .52, 'd_wind': .60, 'd_hold': .66, 'd_grip': .72, 'd_tell': .46, 'd_lost': .60, 'd_stop': .44, 'd_light': .44, 'd_window': .34, 'd_in': .10}
inside = {'c_ice': .16, 'd_check': .12, 'd_mast': .20, 'd_nine': .30, 'd_room': .24, 'd_knob': .16, 'd_nothing': .12, 'd_gone': .05, 'd_wait': .05}      # the storm through a wall
room_ = {q: .16 for q in NAMES if q in ('o_radio', 'a_contract', 'a_forty', 'a_voice', 'a_say', 'a_oh', 'a_far', 'a_ask', 'b_clock', 'b_late', 'b_break', 'b_lamp', 'b_give', 'b_tell', 'b_best', 'b_knock', 'b_alive', 'b_can', 'b_follow', 'b_round', 'b_tie', 'c_worst', 'c_infreezer', 'c_dress', 'c_dinner', 'c_ice', 'c_bed', 'c_knock', 'c_seven', 'd_gone', 'd_wait', 'd_check', 'd_mast', 'd_nine', 'd_room', 'd_knob', 'd_in', 'd_nothing', 'e_anyway', 'e_wait', 'e_knock', 'e_gauge', 'e_off', 'e_radio', 'e_bye', 'e_plug', 'e_turn', 'e_knob', 'e_window', 'e_voice', 'e_june', 'e_volume')}
hers_ = {**{q: .12 for q in ('a_june', 'a_first', 'a_notes', 'b_page', 'b_awake', 'c_wow', 'c_song', 'd_june', 'e_still', 'e_hi', 'e_there', 'e_antenna', 'e_wall', 'e_sub')}, 'b_bear': .42, 'e_wait': .06}; hnight = {q: .15 for q in ('a_dark', 'a_every', 'b_curtain', 'b_then', 'e_no', 'f_fine', 'g_call', 'g_knock', 'g_back', 'g_march', 'g_early', 'g_brought', 'g_long', 'g_outside', 'g_only', 'g_dance')}
aur_ = {**rng8('d_flag', 'd_torch', .30), 'd_climb': .30, 'd_her': .42, 'card5': .26, 'g_dark': .26, 'g_jump': .16, 'g_morning': .16, 'g_end': .18}; space_ = {'a_globe': .24, 'a_sunset': .22, 'b_anyway': .28, 'c_noon': .22, 'c_dance3': .06, 'f_night': .28, 'g_end': .10}; froz = {'o_freezer': .30, 'o_dinners': .20, 'c_infreezer': .30, 'c_hundred': .06}
def lay(levels, src, g, chunk=20.0, xf=.4):
    """A bed that follows the shots. src(seconds, seed) -> samples; only made where somebody hears it."""
    c = by_shot(E, levels).astype(np.float32); on = np.nonzero(c > 1e-4)[0]; t0, t1 = on[0] / SR, on[-1] / SR; a = t0; k = 0
    while a < t1:
        i, j = int(a * SR), min(n, int((a + chunk) * SR) + int(xf * SR))
        if c[i:j].max() > 1e-4:
            y = np.asarray(src((j - i) / SR + .02, k)); y = np.stack([y, np.roll(y, 211)], 1) if y.ndim == 1 else y; y = y[:j - i].astype(np.float32); m = len(y); e = np.ones(m, np.float32); q = max(1, min(int(xf * SR), m // 2)); e[:q] = np.linspace(0, 1, q) if k else 1; e[-q:] *= np.linspace(1, 0, q) if j < n else 1; B.b[i:i + m] += y * (c[i:i + m] * e * g)[:, None]
        a += chunk; k += 1
u1 = lambda x: np.asarray(x) / (np.abs(x).max() + 1e-9)
def air(g=.0030, chunk=24.0):
    """Never quite nothing between two phrases: that sounds like a fault."""
    a = 0.0; k = 0
    while a < TOT:
        i, j = int(a * SR), min(n, int((a + chunk + 1.0) * SR)); y = np.stack([filt(np.random.default_rng(500 + k * 2 + q).normal(0, 1, j - i), [70, 620], 'band') for q in (0, 1)], 1); y = y / y.std(); e = np.clip(np.arange(j - i) / SR, 0, 1) if k else np.ones(j - i); e = e * (np.clip((j - i - np.arange(j - i)) / SR, 0, 1) if j < n else 1); B.b[i:j] += (y * (g * np.sqrt(e))[:, None]).astype(np.float32); a += chunk; k += 1
HISROOM = {'o_radio', 'a_voice', 'a_say', 'a_oh', 'a_ask', 'b_late', 'b_break', 'b_lamp', 'b_give', 'b_tell', 'b_best', 'b_alive', 'b_can', 'b_follow', 'b_round', 'b_tie', 'c_worst', 'c_infreezer', 'c_ice', 'c_bed', 'c_knock', 'c_seven', 'd_gone', 'd_wait', 'd_check', 'd_mast', 'd_nine', 'd_room', 'd_knob', 'd_in', 'd_nothing', 'e_anyway', 'e_radio', 'e_bye', 'e_plug', 'e_turn', 'e_knob', 'e_window', 'e_voice', 'e_volume', 'f_floor', 'g_nobody', 'g_call'}
def hissing(g=.030):
    """The empty channel, as loud as the knob is."""
    c = by_shot(E, {q: 1.0 for q in HISROOM}).astype(np.float32); v = np.interp(np.arange(n) / SR, tt_, np.where(tt_ > S1('n2l') - .4, loudness(volc), .85)); lift = np.interp(np.arange(n) / SR, [0, S0('n4j') + 7, S1('n4j') + .6, S0('n4k') - .3, S0('n4k'), S0('n5g'), S0('n5h'), S0('j15') - .1, S0('j15') + .3, TOT], [.62, .62, 1.7, 1.7, .62, 1.0, 1.9, 2.4, .8, .62]); a = 0.0; k = 0
    while a < TOT:
        i, j = int(a * SR), min(n, int((a + 16.4) * SR))
        if (c[i:j] * v[i:j]).max() > 1e-3: y = radiohiss8((j - i) / SR + .02, 30 + k)[:j - i]; e = np.ones(j - i); q = int(.4 * SR); e[:q] = np.linspace(0, 1, q); e[-q:] *= np.linspace(1, 0, q); B.b[i:j] += (y * c[i:j] * v[i:j] * lift[i:j] * e * g)[:, None].astype(np.float32)
        a += 16.0; k += 1
def beds():
    air(); lay(wind_, lambda d, k: polewind(d, k), .19); lay(storm, lambda d, k: blizzard(d, 30 + k), .34); lay(inside, lambda d, k: u1(np.stack([filt(filt(q, 330), 330) for q in blizzard(d, 60 + k).T], 1)), .34); lay(room_, heater8s, .11); lay(hnight, lambda d, k: heater8s(d, k + 40), .11); lay(hers_, lambda d, k: meltwater(d, k), .22)
    lay(aur_, aurorahum, .060); lay(space_, lambda d, k: pad([hz(m) for m in (26, 38, 45)], d, .5, .5, 340, .006) / 6, .30); lay(froz, lambda d, k: (tone(58, d, (1, .6, .35, .2)) + .25 * filt(white(d), [200, 900], 'band')) * .4, .16); hissing()
import hashlib, os
_key = hashlib.sha1(repr((E.STARTS, NAMES, wind_, storm, inside, room_, hers_, hnight, aur_, space_, froz, sorted(HISROOM), [round(v, 3) for v in volc[::20]])).encode()).hexdigest()[:12]; _bf = f'audio/L8/_bed_{_key}.npy'      # the beds take a minute, so they are kept
if os.path.exists(_bf): B.b[:] = np.load(_bf)
else: beds(); np.save(_bf, B.b)

# ---------------- small sounds ----------------
def thud(t, g=.5, f=60, pan=0): X.add(thump(f), t, g, pan); X.add(filt(white(.12), [150, 1200], 'band') * decay(.12, .03), t, g * .5, pan)
def cloth(t, g=.10, d=.4, pan=0): X.add(filt(white(d), [250, 2600], 'band') * adsr(d, .08, d * .6), t, g, pan)
def paper_(t, g=.16, pan=.2, d=.26): X.add(filt(white(d), [900, 6500], 'band') * adsr(d, .06, d * .6) * (.6 + .4 * np.sin(2 * np.pi * 17 * T(d))), t, g, pan)
def tag_(t, f=420, g=.10, pan=0): X.add(pop(f), t, g, pan); X.add(filt(white(.05), [300, 2200], 'band') * decay(.05, .012), t + .02, g * .7, pan)
def good(t, g=.08, pan=.3): X.add(ding(), t, g, pan); X.add(pop(600), t, g * 1.6, pan)
def bad(t, g=.07, pan=0): X.add(buzz(), t, g, pan)
def pen_(t, d=.16, g=.05, pan=.1): X.add(filt(white(d), [1500, 5600], 'band') * adsr(d, .015, .03) * (.75 + .25 * np.sin(2 * np.pi * 31 * T(d))), t, g, pan)
def drone(ms, t0, t1, g=.10, a=.8, r=.8, cut=900): d = t1 - t0; M.add(pad([hz(m) for m in ms], d, min(a, d * .45), min(r, d * .45), cut, .005), t0, g * 1.5)
def low(t, g=.30, m=33, d=1.6): M.add(np.tanh(filt(tone(hz(m), d, (1, .7, .5, .3, .2)), 300) * 1.4) * decay(d, d * .33, .006), t, g); X.add(boom(d, hz(m) * .95), t, g * .7)
def pz(m, t, g=.13, pan=0): M.add(norm(pizz(m, .5, m)), t, g, pan)
def vl(ms, t, d=1.6, g=.12, a=.05, br=.5, trem=0.0): M.add(strings(list(ms), d, 3, br, trem, att=a), t, g)
def gl(m, t, g=.10, pan=.2, d=2.2): M.add(reverb(glass(hz(m), d), 2.4, .8, 5200, .6, 23), t, g, pan)
def har(ms, t, g=.12, gap=.05, d=2.4): [M.add(reverb(norm(harp(hz(m), d, i + 1)), 2.0, .6, 4200, .5, 19), t + i * gap, g / (1 + .2 * (len(ms) - 1)), -.15 + .3 * i / max(1, len(ms) - 1)) for i, m in enumerate(ms)]
def bsn_(ms, t, g=.10, d=.22, gap=.17): [M.add(reverb(bassoon(hz(m), d), .8, .2, 4000, .2), t + gap * i, g) for i, m in enumerate(ms)]
def win(notes, t, g=.14, kind='clar', pan=0, beat=BEAT8, **k): M.add(wind8(notes, beat, kind, **k), t, g, pan)
def boots(ts, g=.10, pan=0, snow=True):
    for i, q in enumerate(ts): X.add(step() if snow else footfall(np.random.default_rng(i + 5), .8), q, g * (.85 + .15 * (i % 2)), pan if not callable(pan) else pan(q))
def knock2(t, g=.30, pan=0, far=False): y = twice8(False, KN); X.add(underwater(y, 420) if far else y, t, g, pan)
_creak = np.asarray(woodcreak())
def wood(t, g=.10, seed=3, pan=0): X.add(resample_poly(_creak, 100, (100, 105, 111)[seed % 3]), t, g, pan)
def music(x, t0, length, db, auto=None, a=.02, r=.30):
    """db: how loud it is on average, in the finished mix, while it plays. auto: [(second of the film, more or less dB)]."""
    x = np.asarray(x, np.float32); x = x if x.ndim == 2 else np.stack([x, x], 1); m = max(1, int(length * SR)); q = np.sqrt((x[:m] ** 2).mean()) + 1e-9; k = np.arange(len(x)) / SR; e = np.clip(k / a, 0, 1)
    if auto: e = e * 10 ** (np.interp(t0 + k, [p for p, _ in auto], [v for _, v in auto]) / 20)
    if r and len(x) > int((length + r) * SR): e = e * np.clip((length + r - k) / r, 0, 1)
    LongMix.add(M, x * e[:, None].astype(np.float32), t0, 10 ** (db / 20) / .80 * 1.21 / q)
def seg(t0, t1, db=-31.0, style='harp', his=None, hers=None, mode='dor', c0=0, up=0, a=.03, r=.5, auto=None, treat=None, beat=BEAT8, **k):
    """The waltz from t0 to t1; bar c0 of the tune starts at t0."""
    nb = int(math.ceil((t1 - t0) / (3 * beat) - 1e-6)); x = waltz8(c0, c0 + nb, style, his, hers, mode, up, beat, **k); x = treat(x) if treat else x; music(x, t0, t1 - t0, db, auto, a, r)
def card_(k, nf=5):
    """The counter comes in and stops."""
    t = CS[k]; X.add(whoosh(.22), t - .04, .10); X.add(flip8(nf, .06, True, k), t + .05, .26)

# ================ the opening: a sunny waltz, and then the sun goes down with the tune ================
X.add(prop8(4.2, 27) * adsr(4.2, .02, .8), 0, .13, -.4); seg(0.02, 6.50, -25.0, 'full', 'clar', 'flute', 'maj', c0=0, a=.005, r=.12, up=2, auto=[(0, 1.5), (2.6, 0), (4.2, 0), (6.5, -1)]); paper_(A('h1', 8) - .12, .16, .4); tag_(A('h1', 8) - .04, 500, .12, .4)
X.add(prop8(3.2, 33) * np.linspace(1, .12, int(3.2 * SR)) * adsr(3.2, .15, .5), st('o_leave')[0], .20, .1); X.add(np.asarray(pass_by(1.8, 120, 900, 3)), 4.2, .12, .3); a = A('h2', 3) - .15; M.add(glide8([(0, 74), (.5, 73), (1.6, 45)], 1.8, 'saw', .4), a, .12, .3)
a = st('o_freezer')[0]; X.add(np.concatenate([thump(70), suck(.3, 260, 420, 2) * .5]), A('h2', 9) + .06, .36); X.add(filt(white(1.4), [1800, 7000], 'band') * adsr(1.4, .10, 1.1), A('h2', 9) + .20, .055); wood(A('h2', 9) + .12, .05, 2); vl((38, 45, 50, 55, 57), a + 1.45, 1.0, .16, .02, .6)
a = st('o_dinners')[0]; [X.add(click(1500 + 60 * (i % 7)), a + 1.15 * (i / 42) ** 1.5 + .02, .05 + .0009 * i, -.6 + 1.2 * ((i * 7) % 13) / 13) for i in range(42)]; [pz(m, a + .10 + .11 * i, .10, -.3 + .06 * i) for i, m in enumerate((50, 53, 57, 60, 62, 65, 69, 72, 74))]; tag_(A('h3', 3) - .02, 420, .14); low(A('h3', 3), .22, 38, 1.8); vl((38, 50, 57, 62, 65, 69), A('h3', 3), 1.6, .15, .02, .7)
# the curve of the sun, as one tone: down in March, up in September
a, b = st('o_sept'); K0, K1 = A('h4', 6), Z('h4', 11); M.add(glide8([(0, 74), (K0 - a, 74), ((K0 + K1) / 2 - a, 38), (K1 - a - .05, 74), (b - a, 74)], b - a, 'clar', .35), a, .17); gl(74, K1, .10); drone((38, 45), a, b, .07, .3, .3); gl(74, A('h4', 6) - .02, .08, -.3)
a, b = st('o_alone'); X.add(whoosh(1.9, False), a + .5, .06); drone((26, 38, 45), a, b + .1, .13, .6, .15, 420); tag_(A('h5', 4) - .02, 300, .10)
a = S0('j0'); X.add(static(.32), a - .30, .22); X.add(gasp(.35), a + 1.02, .05, -.4); X.add(static(.14), S1('j0') + .02, .10)
seg(st('o_title')[0] + .06, 22.75, -22.0, 'grand', 'clar', 'flute', 'dor', c0=0, a=.005, r=.6); X.add(boom(1.8, 46), st('o_title')[0] + .06, .32)

# ================ March ================
card_(1); low(CS[1] + .4, .16, 38, 1.8); seg(24.5, st('a_good')[0], -31.5, 'tip', None, 'pizz', 'maj', c0=0, r=.2, oh=0); [pen_(S0('n1a') + 2.1 + .20 * i, .17, .055) for i in range(11)]
a = st('a_good')[0]; seg(a, st('a_forty')[0], -29.5, 'tip', 'clar', None, 'maj', c0=12, r=.2); [X.add(tick(2600 + 90 * i), a + .5 + .10 * i, .028, .3) for i in range(8)]; good(a + 1.35, .07, .3); a = st('a_forty')[0]
seg(a, st('a_round')[0] - .1, -32.0, 'tip', None, None, 'dor', c0=0, r=.4); X.add(shutter(), a + .12, .20); X.add(np.asarray(crowd(1.5)), a + .45, .055); X.add(shutter(), A('n1b', 8) - .1, .22); wood(A('n1b', 11), .04, 4); bsn_((45,), A('n1b', 11) + .25, .09, .4)
a = S0('n1b') + 4.05
for i in range(9): [X.add(click(1100 + 120 * (j % 3)) + .6 * knock(620, .03), a + .10 * i + .030 * j, .13, -.1 + .1 * j) for j in range(3)]
for i in range(8): pz(57 - i, a + .10 * i, .07)
gl(81, A('n1b', 18) - .02, .09); X.add(ding(), A('n1b', 18) - .02, .07); boots([], .1); bsn_((48, 47, 46, 45), A('n1b', 22) - .02, .09, .16, .19)
# the sun goes round, and every lap is a little lower
a = st('a_round')[0]
for i, (q0, q1, up) in enumerate(((a, a + 2 * BAR8, 7), (a + 2 * BAR8, a + 4 * BAR8, 5), (a + 4 * BAR8, st('a_gone')[0] - .05, 3))): seg(q0, q1, -28.5 - .5 * i, 'harp', 'clar', None, 'dor', c0=0 if i < 2 else 4, up=up, a=.02, r=.5)
for q in CLAPS: X.add(clap(), q, .20 - .015 * CLAPS.index(q), .05)
X.add(small_yawn(.9), A('n1c', 25) + .6, .05); a, b = st('a_gone'); win([(0, 1.6, 62), (1.6, 1.6, 60), (3.2, 3, 57)], a + .05, .13, 'clar', 0, .30); drone((38, 45), a + .7, b, .09, .6, .3, 420); X.add(np.asarray(chair_ := knock(300, .1)), a + .15, .06, -.3)
a = S0('j1'); X.add(static(.34), a - .32, .20); X.add(gasp(.3), a + .5, .05, .5); X.add(static(.12), S1('j1') + .02, .09)
a = st('a_say')[0]; seg(a, st('a_oh')[0] - .1, -32.0, 'tip', 'bsn', None, 'dor', c0=0, up=0, r=.15, ol=1); X.add(click(900), A('n1e', 14) - .05, .16, .3); X.add(static(.12), A('n1e', 17) + .5, .08)
a = S0('j2'); X.add(static(.18), a - .16, .14); X.add(clank(500, .4), a + .02, .10, -.3); X.add(knock(300, .12), a + .22, .14, -.3); [X.add(rub(.25, 500, 3000), a + 1.5 + .5 * i, .05, .2) for i in range(3)]; seg(65.0, st('a_globe')[0] - .05, -31.0, 'harp', None, 'flute', 'dor', c0=0, a=.4, r=.2)
a = st('a_globe')[0]; seg(a, st('a_far')[0] - .15, -28.5, 'full', 'clar', 'flute', 'dor', c0=0, a=.05, r=.4, gj=1.1); X.add(whoosh(1.0), A('n1f', 7) - .3, .10); [tag_(A('n1f', i) - .02, f_, .08) for i, f_ in ((2, 520), (4, 440), (6, 480), (8, 620))]
a = st('a_sunset')[0]; X.add(whoosh(.9), A('n1g', 7) - .3, .06); good(A('n1g', 10), .05); a = st('a_june')[0]; X.add(rings(.5, 12), a + .30, .10, -.3); X.add(shimmer([hz(m) for m in (74, 77, 81, 86, 89)], .05, 1.4), a + .7, .07); bsn_((50, 45), A('n1g', 19) - .02, .08, .2, .3)
a = st('a_far')[0]; seg(a, A('n1h', 9), -33.5, 'tip', None, None, 'dor', c0=0, r=.15); a = A('j3', 0); low(a - .03, .26, 26, 2.2); X.add(whoosh(.5, False), a - .3, .08)
# straight down, through the middle, and up on the other side
a, b = st('a_trip'); K_ = [(q - a, 66 - 44 * math.sin(math.pi * min(1, max(0, TRIP(q)))) + 12 * TRIP(q)) for q in np.arange(a, b, .1)]; M.add(glide8(K_, b - a, 'clar', .5), a, .15); drone((26, 33, 38), a + .5, A('n1i', 19), .15, .6, .5, 340); X.add(whoosh(.8), a + .05, .12)
[X.add(thincrack(1.0, 2 + i), A('n1i', 6) - .3 + .7 * i, .11, -.4 + .4 * i) for i in range(3)]; [X.add(stone(300 + 90 * i, .12), A('n1i', 10) - .1 + .12 * i, .14, -.5 + .2 * i) for i in range(6)]; q0, q1 = A('n1i', 11), A('n1i', 16); X.add(np.asarray(bubbling(q1 - q0 + .3, 26, 90, 260, 4)), q0, .26); X.add(filt(white(q1 - q0 + .4), [40, 260], 'band') * adsr(q1 - q0 + .4, .4, .4), q0, .26); tag_(A('n1i', 14) + .35, 660, .10); [X.add(stone(260 + 70 * i, .12), A('n1i', 17) - .05 + .11 * i, .13, .5 - .2 * i) for i in range(6)]
X.add(np.asarray(plunge(1.5, 2)), A('n1i', 20) - .15, .20); X.add(np.asarray(bubbling(2.0, 30, 300, 900, 6)), A('n1i', 20), .12); M.add(glide8([(0, 57), (.5, 64), (1.3, 52)], 1.6, 'saw', .8), A('n1i', 22) + .1, .08, .3); a = A('n1i', 26) - .1; seg(a, b + .1, -28.5, 'full', None, 'flute', 'maj', c0=0, a=.15, r=.5); X.add(shimmer([hz(m) for m in (74, 78, 81, 86, 90)], .06, 1.4), a, .07)
# her night
a = st('a_dark')[0]; seg(a, st('a_first')[0] - .1, -31.0, 'bare', None, 'mbox', 'dorswap', c0=0, a=.5, r=.3, oh=-1, beat=BEAT8 * 1.18); [X.add(filt(white(.07), [1700, 6000], 'band') * adsr(.07, .01, .03), a + .5 + .18 * i, .040, .1) for i in range(18)]
for i in range(8): X.add(static(.05), st('a_every')[0] + i * (st('a_every')[1] - st('a_every')[0]) / 8 + .02, .07); X.add(tick(1500 + 70 * i), st('a_every')[0] + i * (st('a_every')[1] - st('a_every')[0]) / 8 + .02, .05)
a = st('a_first')[0]; X.add(gasp(.32), a + .1, .05, -.2); seg(a + .15, st('a_first')[1] - .05, -28.0, 'full', None, 'flute', 'maj', c0=0, a=.05, r=.3); har((62, 66, 69, 74), a + .1, .14, .06)
a = st('a_ask')[0]; seg(a, A('j4', 0) - .1, -33.0, 'tip', None, None, 'dor', c0=0, r=.2); a = A('j4', 1) + .35; thud(a, .46, 52, .3); X.add(knock(110, .25), a, .30, .3); paper_(a + .03, .18, .3, .5); bsn_((38,), a + .02, .12, .5); [pz(m, a + .55 + .12 * i, .10) for i, m in enumerate((62, 66, 69))]

# ================ April, May ================
t = CS[2]; X.add(whoosh(.22), t - .04, .10); X.add(flip8(5, .06, True, 2), t + .05, .24); X.add(ratchet33(9, .036), t + .34, .13); X.add(slide_whistle(330, 520, .34), t + .36, .045); X.add(knock(150, .2), t + .87, .34); X.add(boing(120, .5), t + .88, .10); bsn_((45, 43, 38), A('n2a', 2) + .1, .11, .26, .22)
a = st('b_stars')[0]; seg(a, st('b_clock')[0], -30.0, 'bare', None, 'glass', 'dor', c0=0, a=.3, r=.3); X.add(shimmer([hz(m) for m in (81, 86, 88, 93, 98)], .11, 1.6), a + .4, .06, .2)
a, b = st('b_clock'); [X.add(tick(1500 if i % 2 else 1250), q, .085) for i, q in enumerate(np.arange(a + .1, A('n2b', 16) - .1, .5))]; good(A('n2b', 16), .07); a = A('n2b', 19) - .05; X.add(whoosh(.3), a - .45, .10); tag_(a, 380, .12); [(X.add(heart(), q, .22), X.add(tick(1050 - 40 * i), q + .02, .07)) for i, q in enumerate(np.arange(a + .15, b - .1, .62 if True else .5))]
a, b = st('b_slow'); q = a + .1; i = 0
while q < A('n2c', 17) + .4: X.add(tick(1300 if i % 2 else 1100), q, .075); q += .5 + .07 * i ** .7; i += 1
for i, q in enumerate(MORN): X.add(whoosh(.25), q - .08, .10); M.add(norm(harp(hz(74 + 2 * i), 2.0, 2)), q + .16, .12); X.add(ratchet33(4, .03), q + .12, .08); gl(81 + 2 * i, q + .18, .06)
bsn_((50, 47, 45), A('n2c', 15) - .02, .09, .25, .26)
for i, (q, _) in enumerate(WAKE): X.add(np.asarray(brassbell(2045 - 330 * i, .7, 2)), q, .13 - .02 * i, .3); X.add(small_yawn(.8), q + .25, .035, -.3)
a, b = st('b_break'); seg(a, b, -32.0, 'tip', 'bsn', None, 'maj', c0=8, r=.15, ol=1, gc=.8); [X.add(clink(2700 + 200 * (i % 3), i + 1), a + .55 + .60 * 2 * i, .050, .1) for i in range(4)]; X.add(chomp(), a + 1.4, .07); X.add(chomp(), a + 2.6, .07); gl(62, A('n2c', 36) - .04, .09)
a, b = st('b_page'); paper_(a + .08, .20, .3, .4); [pen_(q, .15, .055, .3) for i in (2, 9, 15) for q in (A('j5', i), A('j5', i) + .20, A('j5', i) + .42)]; seg(a + .2, b - .2, -33.5, 'tip', None, 'pizz', 'maj', c0=0, r=.3); good(A('j5', 16), .06)
q = A('n2d', 3) + .05; [X.add(tick(1500 if i % 2 else 1250), p, .06, .4) for i, p in enumerate(np.arange(st('b_lamp')[0] + .1, S0('n2d') + .9, .5))]; X.add(np.asarray(brassbell(2045, .6, 2)), S0('n2d') + .02, .07, .4); X.add(static(.3), A('n2d', 2) + .02, .10, .3); X.add(lampclick(), q - .02, .34, .3); har((50, 57, 62, 66, 69, 74), q + .02, .20, .035, 2.6); vl((38, 50, 57, 62, 66), q + .02, 1.6, .14, .02); gl(86, q + .1, .07)
a, b = st('b_awake'); seg(a, b, -33.0, 'tip', None, 'bsn', 'dor', c0=4, r=.2, oh=1); [X.add(tick(1500 if i % 2 else 1250), p, .05, .5) for i, p in enumerate(np.arange(a + .1, b, .5))]; X.add(filt(white(.4), [200, 1500], 'band') * adsr(.4, .05, .25), a + 1.75, .13, -.4); X.add(breath_out(.9), a + .5, .06, -.4)
a, b = st('b_trade'); tag_(A('n2e', 12) - .1, 640, .10, 0); gl(81, A('n2e', 12) - .1, .08); tag_(A('n2e', 17) - .1, 240, .12, 0); gl(50, A('n2e', 17) - .1, .10); q = A('n2e', 22) - .05; M.add(glide8([(0, 74), (1.15, 50), (2.4, 50)], 2.4, 'flute' if False else 'saw', .4), q, .10, .4); M.add(glide8([(0, 50), (1.15, 74), (2.4, 74)], 2.4, 'clar', .4), q, .10, -.4); X.add(whoosh(1.0), q, .13); har((50, 57, 62, 66, 69), q + 1.1, .16, .05, 2.4); [X.add(rings(.4, 9, 5), q + .6, .06, .4)]
a, b = st('b_give'); seg(a, b + .1, -28.5, 'harp', None, 'flute', 'maj', c0=0, a=.35, r=.4, auto=[(a, -6), (S0('j6'), 0), (b, 1)]); X.add(static(.16), S0('j6') - .16, .08)
a, b = st('b_bear'); seg(a, b - .05, -27.5, 'uke', None, 'saw', 'maj', c0=0, a=.01, r=.15, up=2); X.add(slurp(.7), A('j6', 16) + .3, .05, -.4); X.add(knock(800, .05), a + .1, .05, -.3)
a, b = st('b_curtain'); X.add(rings(.55, 13, 6), A('n2g', 3) - .20, .17, -.3); cloth(A('n2g', 3) - .1, .12, .5, -.3); [gl((86, 81, 88, 93, 84, 91)[i % 6], A('n2g', 8) + .26 * i, .040 + .004 * i, -.6 + .22 * i) for i in range(7)]
# he tells, and stops one bar before the end
a = st('b_tell')[0]; t1 = A('n2g', 32); nb = 15; bt = (t1 + .02 - a) / 21; seg(a, t1 + .05, -31.0, 'harp', 'clar', None, 'dor', c0=8, a=.3, r=.05, beat=bt, stop=21, tail=.6, wet=.10); y = blizzard(4.4, 77); music(filt(y.T, 1200).T * adsr(4.4, .5, .5)[:, None], A('n2g', 17), 4.4, -40); tag_(A('n2g', 17) + .1, 320, .12, .3); tag_(A('n2g', 35) - .1, 460, .12, .3); X.add(click(1100), t1 + .02, .16)
a = st('b_then')[0]; X.add(cloth_ := filt(white(.5), [250, 2400], 'band') * adsr(.5, .10, .25), a + .15, .05, -.4); [X.add(snoring(.6, 3 + i, 118), S1('j7') + .35 + 1.25 * i, .030, -.4) for i in range(2)]
[knock2(q, .42 if w == 'him' else .40, -.15 if w == 'him' else .15) for q, w in KNOCKS[:2]]; M.add(norm(harp(hz(50), 2.4, 2)), KNOCKS[0][0] + .02, .12, -.3); M.add(norm(harp(hz(74), 2.4, 3)), KNOCKS[1][0] + .02, .12, .3)
a, b = st('b_anyway'); [(knock2(a + .2 + 1.0 * i, .10, -.3 if i % 2 == 0 else .3, True)) for i in range(4)]; seg(A('n2h', 15) - .10, b + .2, -28.5, 'harp', 'clar', 'flute', 'dor', c0=15, a=.05, r=1.2, tail=3.0); tag_(A('n2h', 15) - .1, 420, .09, .3)      # and here is the last bar
a, b = st('b_alive'); [X.add(stem8(i + 1, 1.3 + .1 * i), a + .20 + .30 * i, .07, .2) for i in range(4)]; [pz(m, a + .22 + .30 * i, .12, .2) for i, m in enumerate((62, 64, 65, 69))]; X.add(gasp(.3), a + .1, .04, -.3); seg(a + 1.4, st('b_field')[0] - .05, -32.0, 'tip', None, 'glock', 'maj', c0=0, r=.2, gj=.7)
tag_(A('n2i', 8) - .08, 330, .14, -.3); bad(A('n2i', 8) + .05, .07, -.3); [X.add(drip(1000 + 90 * i), A('n2i', 17) + .15 + .28 * i, .10, .3) for i in range(4)]; X.add(stem8(7, 1.5), A('n2i', 17) + 1.3, .08, .3)
a, b = st('b_field'); seg(a, b, -24.5, 'full', 'clar', 'flute', 'maj', c0=0, a=.02, r=.15, up=5); [X.add(bird(3300 + 300 * i, i + 1), a + .3 + .8 * i, .035, -.5 + .5 * i) for i in range(3)]
a, b = st('b_follow'); q = A('n2j', 11) - .15; [X.add(footfall(np.random.default_rng(i), .9), p, .16, .5 - .08 * i) for i, p in enumerate(np.arange(q + .05, q + 1.0, .28))]; [X.add(footfall(np.random.default_rng(i + 9), .9), p, .16, -.3 + .1 * i) for i, p in enumerate(np.arange(q + 1.75, q + 2.8, .28))]; X.add(resample_poly(np.asarray(rubbery(.8, 420, 3)), 1, 1), q + .15, .06); X.add(resample_poly(np.asarray(rubbery(.8, 520, 5)), 1, 1), q + 1.9, .06); [pz(m, p, .13) for m, p in zip((57, 55, 53, 50), np.arange(q + .05, q + 1.0, .28))]; [pz(m, p, .13) for m, p in zip((50, 53, 55, 57), np.arange(q + 1.75, q + 2.8, .28))]; vl((38, 45), a, 1.2, .08, .3)
a, b = st('b_round'); seg(a, b + .1, -27.5, 'harp', 'clar', None, 'maj', c0=12, a=.2, r=.5, ol=0)
a, b = st('b_tie'); q = A('n2l', 6) - .1; seg(a, b - .1, -30.5, 'harp', 'clar', None, 'dor', c0=12, a=.2, r=.5, up=-2); X.add(np.asarray(rustle(.6)), q - .1, .08); X.add(rub(.4, 700, 3200), q + .2, .07); X.add(ropetight_ := rubbery(.18, 300, 4), q + .55, .07); X.add(knobclicks(.5, 6), S1('n2l') - .1, .12, .1); wood(a + .4, .04, 5)

# ================ June ================
card_(3); X.add(frostgrow(1.1), CS[3] + .2, .14); X.add(thincrack(.7, 5), CS[3] + .55, .12)
a = st('c_worst')[0]; seg(a, st('c_wow')[0] - .02, -31.0, 'tip', 'bsn', None, 'dor', c0=8, up=-4, r=.05, ol=1); paper_(A('n3a', 3), .20, .4, .5)
a = st('c_wow')[0]; X.add(static(.08), a - .02, .10); X.add(gasp(.25), a + .02, .05); vl((62, 63, 68), a + .10, .5, .07, .01, .9)
a, b = st('c_hundred'); X.add(slide_whistle(900, 210, 1.1), a + .15, .075, -.3); X.add(frostgrow(1.6), a + .3, .10, -.3); low(a + 1.25, .14, 26, 1.4); q = A('n3b', 5) - .15; X.add(whoosh(.3), q, .12, .4); tag_(q + .28, 300, .10, .4)
a, b = st('c_infreezer'); wood(a + .05, .05, 6, .2); seg(a, b, -32.0, 'tip', None, 'bsn', 'maj', c0=0, up=-3, r=.2, oh=0); X.add(breath_out(.6), a + 1.3, .05); good(A('n3b', 19), .06); X.add(chomp(), a + 2.2, .06); tag_(a + .3, 520, .08, .3)
a = S0('n3c'); [(X.add(zipper(.32, True) if i == 2 else cloth_ * .8, a + q, .14 if i == 2 else .12), tag_(a + q + .02, 300 + 70 * i, .11)) for i, q in enumerate((.9, 1.6, 2.3))]; X.add(cloth_, A('n3c', 13) - .1, .10); tag_(A('n3c', 13) - .05, 200, .13); [pz(m, a + q, .14) for m, q in zip((50, 53, 57, 62), (.9, 1.6, 2.3, A('n3c', 13) - a - .05))]
a = A('n3c', 20) - .1; [X.add(tick(2100 if i % 2 else 1800), a + .10 * i, .08, .4) for i in range(13)]; X.add(ding(1568), a + 1.32, .07, .4); X.add(frostgrow(2.6), st('c_skin')[0], .10); X.add(chatter(9, .07), st('c_skin')[0] + .4, .05, -.3)
a, b = st('c_flags'); boots(np.arange(a + .1, b - 1.5, .35), .11, lambda q: -.4 + .25 * (q - a)); X.add(np.stack([flapping(b - a, 5, 9), flapping(b - a, 8, 9)], 1), a, .055); [pen_(b - 1.3 + .27 * i, .19, .06) for i in range(4)]; win([(0, 3, 62), (3, 3, 55), (6, 2, 57)], a + .3, .10, 'clar', -.2, .36, up=-3)
# the lowest note there is, and right after it the highest
a, b = st('c_middle'); M.add(glide8([(0, 57), (1.0, 38), (b - a, 38)], b - a + .2, 'clar', .4), a, .17); low(A('n3d', 1) - .1, .24, 26, 2.6); drone((26, 33, 38), a + .5, b, .14, .4, .3, 340); tag_(A('n3d', 1) - .1, 260, .12); a, b = st('c_noon'); gl(86, a + .1, .14); vl((62, 69, 74, 78, 81), a + .05, 2.0, .11, .15, .6); good(A('n3d', 17), .06)
a, b = st('c_dinner'); seg(a, b, -30.0, 'tip', 'bsn', 'glock', 'maj', c0=8, r=.2, ol=1, gj=.7); q = S0('j9'); X.add(partyhorn(.6), S1('j9') + .02, .09, -.3); X.add(partyhorn(.5, 415), S1('j9') + .14, .09, .3); X.add(cork(), q - .02, .14); X.add(filt(white(.9), [2500, 9000], 'band') * adsr(.9, .02, .8), q, .05); X.add(clink(3100), a + .8, .05)
# she puts on a song: out of his little radio first, and then it fills both rooms
a = st('c_song')[0]; X.add(rustle(.35), a + .15, .05, .3); X.add(knock(420, .06), a + .55, .08, .3); X.add(needle8(), T_DANCE - .42, .30, .3); nb = 9; x = waltz8(0, nb, 'band', 'clar', 'flute', 'maj', 0, BEAT8, 5, 1.6, gh=1.0, gj=1.05); y = oldrecord(x, 3, .8); y = np.stack([y, y], 1); k = np.clip((np.arange(len(x)) / SR - 1.15) / .5, 0, 1)[:, None]; L0 = T_DANCE1 - T_DANCE; x = x / np.sqrt((x ** 2).mean()) * k + y / np.sqrt((y ** 2).mean()) * (1 - k) + .16 * y * k / np.sqrt((y ** 2).mean()); music(x, T_DANCE, L0, -21.5, [(T_DANCE, -2), (T_DANCE + 1.6, 0), (S0('n3f') - .2, 0), (S0('n3f') + .1, -3), (S1('n3f'), -3), (S1('n3f') + .5, 0), (T_DANCE1 - 1.2, -1), (T_DANCE1 + .1, -14)], .02, .5)
for i in range(int(L0 / BAR8)): q = T_DANCE + BAR8 * i; [X.add(filt(footfall(np.random.default_rng(i * 3 + j), .9), 1500), q + BEAT8 * j, .07, -.2 + .2 * j) for j in range(3)] if st('c_dance2')[0] - .1 < q < st('c_dance2')[1] - .2 else None
X.add(squeaky(.18, 900), A('n3f', 2) + .45, .05); tag_(A('n3f', 2) + .15, 520, .09, .4); X.add(needle8()[::-1], T_DANCE1 - .35, .05)
a, b = st('c_ice'); X.add(frostgrow(b - a), a, .16, -.2); X.add(thincrack(.6, 3), a + .6, .08, -.3); X.add(chatter(12, .075), a + 1.1, .045, -.3)
# one long picture: the bed rolls, the flower turns after him, and she gets smaller
X.add(np.asarray(casters(BED1 - BED0, .5, .8, 1.0)), BED0, .17); [X.add(eeks((.9, 1.0), .05, .1), BED0 + .5 + 1.35 * i, .045, -.3 + .12 * i) for i in range(5)]; boots(np.arange(BED0 + .1, BED1 - .2, .42), .07, lambda q: -.5 + .1 * (q - BED0), False); [X.add(stem8(i + 11, .9), BED0 + .6 + 1.25 * i, .030, -.1) for i in range(6)]; X.add(knobclicks(S1('j10') - BED0 - .9, 10), BED0 + .5, .055); thud(BED1, .14, 80, .3); cloth(BED1 + .2, .10, .5, .2)
a = S0('j10'); seg(a, BED1 + .8, -32.5, 'harp', None, 'flute', 'maj', c0=12, a=.6, r=.4, treat=lambda y: np.stack([on_radio(q / (np.abs(y).max() + 1e-9)) for q in y.T], 1), auto=[(a, 0), (BED0 + 3.6, -1), (BED0 + 6.4, -9), (S1('j10') - .3, -30)])
knock2(KNOCKS[2][0], .42, .05)
q = A('n3h', 9); X.add(np.asarray(brassbell(2045, .6, 2)), q - .02, .07, .0); X.add(lampclick(), st('c_seven')[0] + .05, .22, .1)

# ================ June's gone: his room without a sound ================
card_(4, 4); X.add(under(snowslide(.7), 1500), CS[4] + .35, .22); thud(CS[4] + .42, .26, 50)
low(S1('n4a') + .10, .12, 26, 2.2); X.add(click(900), st('d_wait')[0] + .08, .14, .2); X.add(click(700), A('n4b', 3) + .05, .10, .2); win([(0, 2.4, 57)], S1('n4b') + .15, .08, 'clar', -.1, .5, up=-7)
a = st('d_check')[0]; X.add(rub(.18, 400, 2600), a + .05, .10, .2); X.add(click(800), A('n4c', 3) - .02, .20, .2); good(A('n4c', 3) + .15, .05); X.add(clink(2400), A('n4c', 4) + .05, .08, .2); good(A('n4c', 6) + .15, .05); a = st('d_mast')[0]; drone((26, 38, 39), a + .8, st('d_storm')[0] + .1, .09, 1.2, .1, 420)
a = A('n4d', 1) - .1; X.add(np.concatenate([click(600), np.zeros(200), np.asarray(creak(.3, 200, 320)) * .5]), a - .05, .24, .4); y = blizzard(1.9, 91); X.add(y * np.interp(np.arange(len(y)) / SR, [0, .12, 1.0, 1.35, 1.6, 1.9], [0, .9, 1, .8, .05, 0])[:, None], a, .40); X.add(doorslam(.8), S0('n4d') + 2.0, .55, .4); low(S0('n4d') + 2.0, .20, 26, 1.8)
q = A('n4d', 9) - .1; tag_(q, 360, .10); q = A('n4d', 12) - .08; thud(q, .50, 58); X.add(knock(130, .2), q, .24); a, b = A('n4d', 23), S1('n4d') + .25; [X.add(filt(white(.09), [1500, 5200], 'band') * adsr(.09, .01, .04), a + (b - a) * i / 9 + .04, .12, .1) for i in range(9)]; [X.add(tick(1500 if i % 2 else 1250), a + .06 * i, .035, .3) for i in range(int((b - a) / .06))]
# flag, to flag, to flag: the first three notes of her line, and no more
a, b = st('d_flag'); boots(np.arange(a + .1, FT[2] + .3, .33), .12, lambda q: -.3 + .15 * (q - a)); [(M.add(norm(harp(hz(m), 2.6, 3)), q, .15, -.2 + .2 * i), gl(m + 12, q, .06, -.2 + .2 * i), X.add(flapping(.8, 5 + i, 9), q - .1, .06, .1 + .2 * i)) for i, (q, m) in enumerate(zip(FT, (62, 64, 65)))]
q = A('n4e', 15) + .15; [X.add(zap(.12, 3 + i) * .6, p, .045, .3) for i, p in enumerate((A('n4e', 13), A('n4e', 13) + .22, A('n4e', 13) + .38))]; X.add(click(700), q, .16, .3); X.add(power_down(.4, 160), q, .06, .3); [X.add(click(1000), q + .45 + .22 * i, .10, .3) for i in range(3)]; q = A('n4e', 22) - .15; X.add(flint(1.0), q - .15, .12, .3); vl((38, 45, 50, 57, 62), q + .1, 2.4, .13, .3, .4); win([(0, 4, 57)], q + .15, .08, 'clar', 0, .5)
a, b = st('d_climb'); [X.add(clank(330 + 30 * (i % 2), .4), p, .10, .1) for i, p in enumerate(np.arange(a + .10, a + 1.25, .27))]; k0, k1 = A('n4f', 3), Z('n4f', 6); [(X.add(twang(196 * 2 ** (i / 12 * 2), .9), k0 + (k1 - k0) * i / 6, .065, -.4 + .15 * i), M.add(norm(harp(hz((50, 53, 55, 57, 60, 62)[i]), 1.8, 4)), k0 + (k1 - k0) * i / 6, .09, -.4 + .15 * i)) for i in range(6)]; good(A('n4f', 9) - .05, .06)
a, b = st('d_her'); seg(a + .1, b + .4, -28.0, 'bare', 'clar', None, 'dor', c0=0, a=.4, r=.9, up=-3, beat=BEAT8 * 1.12, gh=1.2)
a, b = st('d_wind'); drone((26, 38, 39, 45), a + 1.5, st('d_hold')[0] + 1.0, .13, 1.6, .5, 480); [(X.add(flapping(.5, 3 + i, 14), q - .3, .10, p), low(q, .16, 26 + i, 1.8)) for i, (q, p) in enumerate(((A('n4h', 9) - .1, -.5), (A('n4h', 15) - .3, .5)))]; boots(np.arange(a + .1, a + 2.5, .35), .10); X.add(gasp(.35), A('n4h', 9) + .15, .05)
a = st('d_hold')[0]; X.add(np.stack([flapping(7.0, 11, 13), flapping(7.0, 12, 13)], 1), a, .09); tag_(A('n4i', 8) - .06, 300, .14, .3); vl((38, 45, 50), A('n4i', 8) - .06, 1.6, .10, .03); [(thud(A('n4i', 17) + .32 * i + .12, .24, 90), X.add(rub(.2, 400, 2400), A('n4i', 17) + .32 * i + .14, .08)) for i in (0, 1)]
# he tells the flag a story; the tune stops one bar before its end again
a = S0('n4j') + .9; t1 = A('n4j', 28); bt = (t1 - a) / 21; seg(a, t1 + .05, -31.5, 'bare', 'clar', None, 'dor', c0=8, a=.4, r=.05, up=-3, beat=bt, stop=21, tail=.6, wet=.10); X.add(chatter(8, .08), st('d_tell')[0] + .3, .04)
a = S1('n4j') + .35; X.add(resample_poly(np.asarray(rubbery(1.0, 380, 6)), 1, 1), a + .1, .07, -.1); X.add(knobclicks(1.0, 10), a + .12, .15); X.add(static(.2), S0('j11') - .2, .12); [X.add(tick(1500 if i % 2 else 1250), p, .04, 0) for i, p in enumerate(np.arange(st('d_room')[0] + .1, st('d_room')[1], .5))]; win([(0, 1, 62), (1, 1, 64), (2, 3, 65)], S1('j11') + .15, .075, 'flute', .1, .36)
a, b = st('d_light'); boots([], .1); q = A('n4k', 9) - .2; vl((50, 57, 62, 66), q, 3.4, .10, .9, .5); gl(74, q + .1, .10, .3); gl(81, q + .5, .07, .3); a, b = st('d_window'); boots(np.arange(a + .1, b - 1.2, .36), .10, lambda q: -.3); seg(A('n4k', 13) - .05, b + .3, -27.5, 'harp', None, 'flute', 'maj', c0=0, a=.4, r=.6)
a = S0('j12'); X.add(np.asarray(creak(.3, 220, 330)), a + .12, .10, .5); y = blizzard(2.0, 93); X.add(y * np.interp(np.arange(len(y)) / SR, [0, .15, 1.2, 1.6, 1.9, 2.0], [0, .8, .8, .5, .03, 0])[:, None], a + .12, .24, .4); X.add(doorslam(.7), a + 1.82, .34, .5); boots(np.arange(a + .5, S1('j12') - .2, .33), .08, lambda q: .5 - .2 * (q - a), False); X.add(knobclicks(1.6, 10), a + 1.0, .13); X.add(resample_poly(np.asarray(rubbery(1.2, 340, 8)), 1, 1), a + 1.0, .05); X.add(click(900), S1('j12') - .28, .12)
a, b = st('d_nothing'); X.add(chatter(9, .08), a + .3, .04, .3); low(A('n4l', 7) + .02, .13, 26, 2.4)

# ================ July, August ================
card_(5, 3); X.add(np.asarray(creak(.8, 170, 120)), CS[5] + .45, .10); bsn_((45, 44), A('n5a', 1) + .05, .08, .3, .3)
a, b = st('e_anyway'); q0 = A('n5a', 2) - .15; dq = (b - .1 - q0) / 4; [(X.add(lampclick(), q0 + dq * i - .02, .12, .2), pz((50, 48, 47, 43)[i], q0 + dq * i, .15), pz((57, 55, 53, 50)[i], q0 + dq * i + .22, .10), X.add(static(.05), q0 + dq * i + .1, .06)) for i in range(4)]
a, b = st('e_wait'); [X.add(tick(1500 if i % 2 else 1250), p, .06, -.2) for i, p in enumerate(np.arange(a + .1, S0('j13') - .2, .5))]; X.add(small_cough_ := smallcough(.7), a + 1.4, .035, -.2); q = S1('j13') + .05; har((62, 66, 69, 74), S0('j13') + .02, .10, .05); bsn_((43,), S1('j13') + .45, .08, .4)
a, b = st('e_light'); seg(a, A('n5b', 21) - .1, -30.0, 'tip', 'bsn', None, 'dor', c0=0, a=.05, r=.15, ol=1); [thud(p, .26, 66 if i % 2 else 74, -.4 + .06 * i) for i, p in enumerate(np.arange(a + .3, b - .1, math.pi / 7))]; X.add(foghorn(.9, 98), A('n5b', 10), .06); a = st('e_booth')[0]; [X.add(np.asarray(phonebell(.38, 3)), a + .08 + .625 * i, .07, .2) for i in range(3)]
a = A('n5b', 25) + .05; seg(st('e_iris')[0], a, -30.0, 'tip', 'bsn', None, 'dor', c0=13, a=.02, r=.03, ol=1, stop=max(1, int((a - st('e_iris')[0]) / BEAT8)), tail=.3, wet=.05); X.add(whoosh(.4, False), a - .05, .12); X.add(click(900), a + .42, .16); [X.add(pop(700), a + .55, .06)]
a = st('e_no')[0]; X.add(poof(.4), a + .06, .10); [X.add(click(2200 + 200 * (i % 5)), a + .5 + .06 * i + .02 * (i % 3), .035, -.6 + .06 * i) for i in range(20)]; vl((50, 56, 62), a + .1, .5, .08, .01, .9)
[knock2(q, .42 if w == 'him' else .30, -.15 if w == 'him' else .15) for q, w in KNOCKS[3:5]]; M.add(norm(harp(hz(50), 2.4, 2)), KNOCKS[3][0] + .02, .11, -.3); M.add(norm(harp(hz(74), 2.4, 3)), KNOCKS[4][0] + .02, .08, .3)
a, b = st('e_gauge'); [X.add(tick(900 - 25 * i), a + .2 + .19 * i, .06, .3) for i in range(11)]; [X.add(np.asarray(drain(.3, 260 - 20 * i, 150, 5 + i)), a + .5 + .8 * i, .05, .3) for i in range(3)]; drone((26, 38, 41), a, st('e_radio')[1], .075, 1.0, 1.0, 420); M.add(glide8([(0, 57), (2.0, 43)], 2.2, 'clar', .3), a + .1, .09)
K = (A('n5d', 19) - .15, A('n5d', 21) - .15); X.add(toastpop(), K[0] + .02, .12); thud(K[0] + .60, .30, 80); X.add(clank(300, .4), K[0] + .60, .10); X.add(shimmer([hz(m) for m in (93, 88, 84, 81)], .05, 1.0), K[1] + .02, .06); thud(K[1] + .60, .26, 90); X.add(clink(2300), K[1] + .60, .09); [X.add(power_down(.5, 150 - 30 * i), k + .62, .08) for i, k in enumerate(K)]; bsn_((41,), K[0], .09, .35); bsn_((40,), K[1], .09, .35); bsn_((38,), A('n5d', 24) - .05, .10, .6)
a, b = st('e_radio'); X.add(creak(.4, 150, 130), a + 1.2, .03)
a = st('e_bye')[0]; seg(a, T_PLUG - .55, -30.0, 'bare', 'clar', None, 'dor', c0=8, a=.6, r=.25, up=-5, beat=BEAT8 * 1.22, gh=1.2); knock2(KNOCKS[5][0], .40, .05)
a = st('e_plug')[0]; cloth(a + .4, .07, .5); X.add(rub(.25, 300, 1500), T_PLUG - .15, .10, .2); drone((26, 38, 39), T_PLUG - .3, S0('n5g') + .9, .10, 1.2, .5, 420); [X.add(heart(), T_PLUG + .3 + .85 * i, .16) for i in range(2)]; X.add(np.asarray(creak(.5, 420, 520, 3)), T_PLUG + .5, .03, .2)
# the flower turns, the ribbon gets tight, the knob goes up, and one hears it before one knows it
a = S0('n5g'); X.add(resample_poly(np.asarray(rubbery(1.6, 330, 9)), 1, 1), a + .1, .07, -.1); [X.add(q, p, .11, 0) for p, q in ((S1('n5g') - .1, knobclicks(.9, 5)), (S1('n5g') + 1.1, knobclicks(1.3, 6, 6)))]; a = st('e_window')[0]; vl((50, 57, 62), a - .2, 3.6, .10, 1.2, .4); M.add(norm(harp(hz(62), 2.6, 3)), A('n5h', 8), .10); M.add(norm(harp(hz(64), 2.6, 3)), A('n5h', 10), .10); M.add(norm(harp(hz(65), 2.6, 3)), A('n5h', 12), .11); gl(77, A('n5h', 12) + .05, .07)
q = S0('j15'); X.add(static(.22), q - .20, .14); X.add(gasp(.4), q + .45, .07, .3); X.add(click(700), q + .5, .14, .3); X.add(knock(260, .14), q + .75, .10, .4)
a, b = st('e_still'); seg(a + .1, b - .1, -34.5, 'tip', None, None, 'maj', c0=0, r=.2)
q = S0('j16'); X.add(clank(460, .4), st('e_hi')[0] - .05, .10, .2); X.add(knock(240, .14), st('e_hi')[0] + .08, .14, .2); seg(A('j16', 1) - .05, st('e_there')[0] + .1, -25.0, 'full', 'clar', 'flute', 'maj', c0=15, a=.10, r=.8, tail=3.0); har((50, 57, 62, 66, 69, 74), A('j16', 1) - .02, .15, .06, 3.0)      # the last bar, at last
a, b = st('e_there'); seg(a, b, -28.0, 'tip', None, 'flute', 'maj', c0=0, a=.02, r=.1); [tag_(a + (b - a) / 4 * i + .01, 420 + 60 * i, .09) for i in range(4)]; X.add(honk(520, .16), a + .08, .05); [X.add(knock(190, .12), a + (b - a) / 4 * 2 + .10 + .24 * i, .12) for i in range(3)]; X.add(snoring(.55, 4, 118), a + (b - a) / 4 * 3 + .10, .040)
a, b = st('e_antenna'); paper_(A('j17', 3) - .15, .18, .4); tag_(A('j17', 3) - .12, 460, .10, .4); K = (A('j17', 15) - .1, S1('j17') + .25); good(K[0] + .3, .08, -.1); bsn_((50, 46), K[0] + .05, .09, .22, .26); X.add(resample_poly(np.asarray(rubbery(.4, 520, 4)), 1, 1), K[1] + .1, .08, -.4); bsn_((45, 44, 43), K[1] + .15, .10, .16, .18)
a = st('e_wall')[0]; seg(a, st('f_light')[0] - .25, -28.0, 'full', 'clar', 'flute', 'maj', c0=8, a=.05, r=.4, gc=.9); q = A('n5k', 9); paper_(q + .10, .20, .5); X.add(knock(620, .05), q + .30, .14, .5); X.add(pop(520), A('n5k', 14) - .15, .20, -.5); X.add(ding(1568), A('n5k', 14) + .30, .06, -.5)

# ================ morning: they change sides, now he climbs ================
a, b = st('f_light'); lap = (b - a) / 3
for i in range(3): bt = lap / 6; seg(a + lap * i, a + lap * (i + 1), -31.5 + 2.2 * i, 'harp', 'clar', None, 'dorswap', c0=0, up=(-3, 0, 2)[i], a=.10, r=.3, beat=bt, ol=0); X.add(np.asarray(pass_by(lap, 90, 700, 3 + i)), a + lap * i, .05, -.4 + .4 * i)
a, b = st('f_wait'); vl((38, 45, 50, 55, 57, 62), a, T_SUNUP - a - .15, .16, 1.6, .7, .35); win([(0, 1, 62), (1, 1, 64), (2, 2.2, 66)], a + .2, .12, 'clar', -.1, .42)
q = T_SUNUP; X.add(reverse_swell(np.asarray(strings((50, 57, 62, 66, 69), 1.2, 3))[:, 0], .8, .35), q - .8, .14); seg(q, st('f_four')[0] - .02, -20.5, 'grand', ('clar', 'cello'), 'flute', 'swap', c0=0, a=.03, r=.6, gh=1.2, gj=.7, auto=[(q, 0), (S0('j18') - .3, 0), (S0('j18') + .1, -5), (S1('m2'), -5), (S1('m2') + .6, -1.5)]); har((38, 45, 50, 57, 62, 66, 69, 74, 78, 81), q, .22, .035, 3.2); X.add(boom(2.0, 40), q, .22); [X.add(bird(3000, 3), 0, 0)] if False else None
X.add(static(.14), S0('j18') - .15, .10)
a, b = st('f_four'); seg(a, st('f_night')[0] - .05, -26.5, 'full', 'clar', 'flute', 'maj', c0=8, a=.05, r=.5, wide=.85, gh=1.1, gj=1.1)
a, b = st('f_night'); M.add(glide8([(0, 62), (.6, 62), (b - a - .8, 81)], b - a + .4, 'clar', .5), a, .07, -.5); M.add(glide8([(0, 62), (.6, 62), (b - a - .8, 43)], b - a + .4, 'saw', .5), a, .06, .5); tag_(A('m4', 3), 660, .08, .3); tag_(A('m4', 7), 230, .05, .3); low(S1('m4') + .40, .11, 31, 1.2); har((50, 57, 62, 66), A('m4', 3) - .02, .11, .05)
a, b = st('f_fine'); seg(a + .1, b - .1, -30.0, None, None, 'mbox', 'dorswap', c0=0, a=.3, r=.7, oh=-1, beat=BEAT8 * 1.2); X.add(static(.1), S0('j19') - .1, .06, -.2)
a, b = st('f_floor'); seg(a, b, -31.0, 'tip', None, None, 'maj', c0=0, r=.3, gc=1.0); [X.add(tick(1500 if i % 2 else 1250), p, .05, 0) for i, p in enumerate(np.arange(a + .1, b, .25))]; win([(0, 2, 66), (2, 1, 64), (3, 3, 62)], A('m5', 10), .10, 'clar', 0, .42)
a, b = st('f_plane'); X.add(prop8(b - a + 1.2, 18) * adsr(b - a + 1.2, .3, 1.1), a - .2, .15, -.5); seg(a, st('f_sign')[0] - .02, -30.5, 'uke', 'bsn', None, 'maj', c0=0, r=.1, ol=1); X.add(shutter(), A('m6', 9) - .1, .06, -.3); q = Z('m6', 10) + .2; [pz(m, q + .16 * i, .11) for i, m in enumerate((57, 57, 60))]
a, b = st('f_sign'); TK = [0, 1, 2, 3, 4, 5, 6, 7, 8]; kt = np.interp(TK, [0, 1, 3.2, 9], [A('m6', 11) + .1, A('m6', 13) + .1, A('m6', 18), A('m6', 21) + .2]); [(X.add(knock(300 + 40 * i, .12), q, .22, -.3 + .6 * (i % 2)), X.add(boing(210 + 20 * i, .25), q, .05, -.3 + .6 * (i % 2)), M.add(ins6('pizz', (62, 64, 66, 67, 69, 71, 73, 74, 78)[i], .4), q, .12)) for i, q in enumerate(kt)]; seg(a, b, -33.5, 'tip', None, None, 'maj', c0=4, r=.1); a, b = st('f_north'); seg(a, b, -26.5, 'full', 'clar', None, 'maj', c0=14, a=.02, r=.4, ol=0); good(A('m6', 26) + .05, .09)

# ================ night two ================
t = CS[6]; X.add(whoosh(.22), t - .04, .10); X.add(flip8(4, .06, False, 6), t + .05, .20); X.add(ratchet33(10, .036), t + .30, .15); X.add(knock(210, .2), t + 1.0, .36); X.add(clank(520, .6), t + 1.0, .10); M.add(np.asarray(reverb(vibes(hz(74), 2.4), 2.2, .7, 5000, .5)), t + 1.02, .16); vl((38, 50, 57, 62), t + 1.02, 1.6, .12, .05)
a, b = st('g_dark'); drone((26, 38, 45), a, st('g_call')[0], .10, .8, .4, 420); win([(0, 3, 74), (3, 3, 67)], a + .4, .06, 'flute', .3, .42); a, b = st('g_call'); X.add(static(.14), S0('j20') - .14, .08); X.add(static(.10), S1('j20') + .06, .07); X.add(breath_out(.9), S1('j20') + .95, .06, -.1)
a, b = st('g_nobody'); seg(a + .1, b - .1, -32.5, None, None, 'harp', 'maj', c0=0, a=.4, r=.9, beat=BEAT8 * 1.3, tail=3.4); [X.add(tick(1500 if i % 2 else 1250), p, .05, 0) for i, p in enumerate(np.arange(a + .1, b, .5))]
knock2(KNOCKS[6][0], .44, .0)      # and then nothing at all, for two and a half seconds
X.add(twice8(True, KN), T_DOOR, .62, .35); q = T_DOOR; X.add(gasp(.4), q + .62, .06, -.1); vl((62, 69), q + .9, 4.2, .055, 1.6, .6, .5); gl(86, A('m10', 5), .07, .3); gl(90, A('m10', 7), .06, .3)
a, b = st('g_march'); vl((38, 50, 57, 62, 64), a, b - a + .05, .12, 3.6, .7, .4); [(M.add(norm(harp(hz(m), 2.4, 3)), a + .35 + .62 * i, .08 + .012 * i, .2)) for i, m in enumerate((62, 64, 65, 69, 71, 72, 74))]; boots([a + .3, a + .9, a + 1.6], .08, 0, False); X.add(click(700), b - .30, .22, .3); X.add(np.asarray(creak(.35, 210, 330)), b - .22, .10, .3)
# the door opens, and for the first time both go the same way
q = T_OPEN; seg(q, st('g_land')[0] - .02, -21.0, 'grand', ('clar', 'cello'), 'flute', 'par', c0=0, a=.03, r=.5, auto=[(q, 1), (q + 1.9, 0), (S0('m12') - .1, -4.5), (S1('j22') + .1, -4.5), (S1('j22') + .6, -2)]); har((38, 45, 50, 54, 57, 62, 66, 69, 74, 78, 81, 86), q, .24, .03, 3.4); X.add(boom(2.0, 41), q, .24); y = blizzard(1.7, 95); X.add(y * np.interp(np.arange(len(y)) / SR, [0, .1, .9, 1.7], [0, .7, .5, 0])[:, None], q, .16, .3); X.add(sniff(2), S1('j22') + .35, .045)
a, b = st('g_land'); X.add(prop8(b - a + 1.4, 30) * np.interp(np.arange(int((b - a + 1.4) * SR)) / SR, [0, .9, 2.2, 3.7], [.3, 1, .7, .0]), a, .17, .0); bad(A('m13', 2) - .02, .08); tag_(A('m13', 2) - .04, 260, .12); seg(a, b, -32.0, 'tip', 'bsn', None, 'dor', c0=0, r=.1, ol=1); a, b = st('g_jump'); X.add(np.concatenate([poof(.3), flapping(2.6, 6, 11) * .6]), a + .05, .20); X.add(slide_whistle(880, 300, 2.4), a + .3, .032); seg(a, b, -28.5, 'uke', None, 'flute', 'maj', c0=0, a=.05, r=.2); X.add(gasp(.35), a + .5, .04, -.4)
a, b = st('g_weeks'); seg(a, b, -26.5, 'uke', None, 'saw', 'maj', c0=0, a=.01, r=.1, up=2); [tag_(a + (b - a - .5) / 7 * i + .02, 400 + 45 * i, .09, .4) for i in range(7)]
a, b = st('g_brought'); seg(a, st('g_outside')[0], -27.5, 'harp', 'clar', 'flute', 'par', c0=0, a=.05, r=.6); har((50, 57, 62, 66, 69, 74), a + .1, .13, .05); X.add(laughter_ := np.asarray(whoof(.7)), a + .05, .06)
a, b = st('g_outside'); drone((26, 38, 45), a, b, .09, .8, .6, 420); win([(0, 3, 62), (3, 3, 57)], a + .6, .08, 'clar', -.2, .5)
# "it's only one night": the tune again up to one bar before the end; and this time he does not stop
a = st('g_only')[0]; T7 = st('g_dance')[0]; seg(a + .1, T7, -27.5, 'harp', 'clar', None, 'par', c0=14, a=.3, r=.3, beat=(T7 - a - .1) / 3); seg(T7, T7 + BAR8, -21.5, 'full', ('clar', 'cello'), 'flute', 'par', c0=15, a=.02, r=.35); T8 = T7 + BAR8; seg(T8, TOT - .02, -21.5, 'full', ('clar', 'cello'), 'flute', 'par', c0=12, a=.02, r=None, tail=TOT - T8 - 4 * BAR8 + .3); q = T8 + 3 * BAR8; har((38, 45, 50, 57, 62, 66, 69, 74, 78, 81), q, .20, .06, 5.0); [gl(m, q + 1.5 + .5 * i, .07 - .01 * i, .1 * i) for i, m in enumerate((74, 81, 86))]
for i in range(5): q = T7 + BAR8 * i; [X.add(filt(footfall(np.random.default_rng(i * 3 + j), .9), 1500), q + BEAT8 * j, .06, -.1 + .1 * j) for j in range(3)] if q < st('g_end')[0] - .3 else None
[knock2(TOT - 1.9, .0)] if False else None
if __name__ == '__main__':
    import sys
    k = int(1.3 * SR); r_ = (np.cos(np.linspace(0, np.pi / 2, k)) ** 1.2)[:, None].astype(np.float32); [m.b.__setitem__(slice(n - k, n), m.b[n - k:n] * r_) for m in (M, X, B)]
    if 'levels' in sys.argv: shot_levels(E, V, M, X, B, .80, 1.0)
    mixdown_long(E, 'L8', V, M, X, B, music=.80)
