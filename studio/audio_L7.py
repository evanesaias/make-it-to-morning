"""Sound for Long 7. One bell says A on every flash of buoy six, from the first second on; the chords walk around it. It slips when he sees the end of the chain, it goes down with the buoy, it is missing for a hundred seconds,
and it comes back when he lifts his hat. The four notes of the tune are the four numbers he counts: they fall as long as the buoy counts for him, and climb once he does it himself.
Every boat that turns adds a voice. In the morning eleven engines are one chord, and they take it apart, one after the other, until one hears only the water."""
from sound_put import *
import L7 as E
from L7_base import fl, T_SUNK, T_OWN, S0, S1, A, Z, CS, TOTAL
from L7_a import COUGH, T_DIES, T_SPL, ROPE0, ROPE1
from L7_b import STEPS7, AWAY, BACK, TIP
from L7_c import T_TURN, T_KEY, T_OFF, T_LIT
TOT = E.TOTAL; n = int(TOT * SR)
class PeakMix(LongMix):
    """Everything that comes in is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0):
        x = np.asarray(x, np.float64); m = np.abs(x).max()
        if t < 0: x = x[int(-t * SR):]; t = 0
        super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = LongMix(TOT), PeakMix(TOT), PeakMix(TOT), LongMix(TOT)
nar = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
EFFECT['hush'] = nar; GAIN['hush'] = 1.05; ROOM['hush'] = (.8, .16, 4200, .10); GAIN['pearl'] = 1.02; ROOM['pearl'] = (.6, .10, 4600, .06); EFFECT['pearl'] = nar
for k in ('d1', 'd2', 'd3'): E.L[k].who = 'pearlset'
EFFECT['pearlset'] = lambda x: .55 * x + .62 * on_radio(x); GAIN['pearlset'] = 1.02; ROOM['pearlset'] = (.35, .06, 4300, .08)
vox = put_voices(E, V); del vox
ST = {}
for (a, f), b in zip(E.SHOTS, E.STARTS[1:]): ST.setdefault(f.__name__, []).append((a, b))
st = lambda name, k=0: ST[name][k]
def cut_(m, t0, t1, g, a=.10, r=.20):
    """Turn one mix down between two moments."""
    i, j = int(t0 * SR), min(n, int(t1 * SR)); e = np.full(j - i, g, np.float32); q, w = min(int(a * SR), (j - i) // 2), min(int(r * SR), (j - i) // 2); e[:q] = np.linspace(1, g, q); e[-w:] = np.linspace(g, 1, w); m.b[i:j] *= e[:, None]

# ---------------- beds, by shot ----------------
NAMES = [f.__name__ for _, f in E.SHOTS]
def rng7(a, b, v, **more):
    """The same level for all shots from a to b, with exceptions."""
    i, j = NAMES.index(a), NAMES.index(b); return {q: more.get(q, v) for q in NAMES[i:j + 1] if more.get(q, v) > 0}
sea = {**rng7('s_open', 's_title', .34, s_four=.0), **rng7('card1', 's_name', .22), 's_out': .24, 's_engine': .10, 's_quiet': .22, **rng7('s_jacket', 's_rope', .30), **rng7('s_drift', 's_bird', .30), 's_tie': .30, 's_radio': .14, 's_easy': .22, 's_look': .10, 's_still6': .26, 's_thatsname': .16, 's_dead': .12, 's_fine': .16, 's_night': .34, 's_north': .20, 's_safe': .34,
       'card2': .26, 's_bored': .30, 's_sundown': .30, 's_comeson': .30, 's_topturn': .24, 's_tiptoe': .20, 'card3': .34, 's_catch': .26, 's_stare': .20, 's_away': .22, 's_still': .24, 's_eyes': .20, 's_behind': .32, 's_midnight': .32, 's_tip': .30, 's_chain': .26, 's_never2': .22, 's_youdid': .22, 's_gotit': .36,
       's_straight': .28, 's_full': .28, 's_letgo4': .30, 'card5': .24, **rng7('s_right', 's_bigger', .30), 's_window': .16, 's_toast': .18, 's_lights': .26, 's_eleven': .22, 's_getyou': .24, 's_yell': .28, 's_nobody': .24, 's_under': .20, 's_anch': .26, 's_choice': .30, 's_letgo5': .32, 's_behind5': .34, 's_ask': .22, 's_does': .24, 's_dark5': .26, 's_mirror': .18, 's_ribbon': .16, 's_heart': .18, 's_hat': .22, 's_count5': .16,
       's_flash1': .24, 's_first': .26, 's_first2': .06, 's_turns': .24, 's_next': .22, 's_job': .20, 's_wait': .26, 's_keep': .24, 's_along': .08, 's_twelve': .24, 's_sunup': .30, 's_faces': .38, 's_d4': .24, 's_no': .24, 's_d5': .24, 's_wanted': .24, 's_tide': .26, 's_tell5': .24, 's_long': .28, 's_off': .30, 's_safe2': .44, 's_six': .24, 's_sub': .18, 's_tender': .26, 's_checked': .26, 's_moved': .26, 's_hooks': .06}
gale = {'s_four': .55, 'card4': .55, **rng7('s_storm', 's_storm', .80), **rng7('s_side', 's_need', .50), 's_bucket': .22, 's_letout': .62, 's_holds4': .55, 's_tip': .30, 's_chain': .22, 's_gotit': .10}
cabin = {**rng7('s_f0', 's_f4', .75), 's_lied': .55}
wind = {'s_three': .12, 's_four': .55, 'card3': .20, 's_behind': .16, 's_midnight': .20, 's_tip': .30, 's_chain': .24, 's_abyss': .0, 's_never2': .10, 's_youdid': .10, 's_gotit': .30, 'card4': .55, 's_storm': .70, **rng7('s_side', 's_need', .40), 's_letout': .60, 's_holds4': .60, 's_ink4': .40, 's_ink5': .24, 's_straight': .10, 's_wind': .14, 's_flash1': .06, 's_p3b': .16}
rain_o = {'s_four': .30, 'card4': .30, 's_storm': .42, 's_side': .22, 's_roll': .22, 's_letout': .38, 's_holds4': .34, 's_ink4': .20, 's_ink5': .10}; rain_i = {**rng7('s_f0', 's_f4', .55), 's_lied': .40, 's_p2': .10, 's_p3': .16, 's_p3b': .18}
deep = {'s_deep': .85, 's_abyss': .95, 's_both': .22, **rng7('s_sink1', 's_sink3', .80, s_sink1=.55, s_sink3=.45), 's_under': .30, 's_falls': .80, 's_does': .20}
surf = {'s_teeth': .30, 's_under': .16, 's_behind5': .62, 's_ask': .22, 's_does': .30, 's_dark5': .22, 's_mirror': .12, 's_heart': .10, 's_hat': .14, 's_count5': .10, 's_flash1': .34, 's_first': .34, 's_turns': .40, 's_next': .22, 's_wait': .34, 's_keep': .22, 's_twelve': .20, 's_sunup': .34, 's_faces': .22, 's_d4': .12, 's_no': .12, 's_d5': .12, 's_tide': .30, 's_tell5': .12}
harbor = {'s_buy': .34, 's_name': .30, 's_tell': .12, 's_pearl': .10, 's_board': .05, 's_tender': .30, 's_checked': .28, 's_moved': .28}
room = {'s_tell': .22, 's_pearl': .22, 's_board': .18, 's_p1': .24, 's_p2': .24, 's_p3': .24, 's_p3b': .20, 's_look': .16, 's_oldchart': .14, 's_tiny': .14, 's_three3': .14, 's_west': .12, 's_rule': .14, 's_rule2': .14, 's_know': .16, 's_kid': .10, 's_hooks': .20, 's_key': .14, 's_dead5': .16}
def lay(levels, src, g, chunk=20.0, xf=.4):
    """A bed that follows the shots. src(seconds, seed) -> samples; only made where somebody hears it."""
    c = by_shot(E, levels).astype(np.float32); on = np.nonzero(c > 1e-4)[0]; t0, t1 = on[0] / SR, on[-1] / SR; a = t0; k = 0
    while a < t1:
        i, j = int(a * SR), min(n, int((a + chunk) * SR) + int(xf * SR))
        if c[i:j].max() > 1e-4:
            y = np.asarray(src((j - i) / SR + .02, k)); y = np.stack([y, np.roll(y, 211)], 1) if y.ndim == 1 else y; y = y[:j - i].astype(np.float32); m = len(y); e = np.ones(m, np.float32); q = int(xf * SR); e[:q] = np.linspace(0, 1, q) if k else 1; e[-q:] *= np.linspace(1, 0, q) if j < n else 1; B.b[i:i + m] += y * (c[i:i + m] * e * g)[:, None]
        a += chunk; k += 1
u1 = lambda x: np.asarray(x) / (np.abs(x).max() + 1e-9)
def air(g=.0034, chunk=24.0):
    """Never quite nothing between two phrases: that sounds like a fault."""
    a = 0.0; k = 0
    while a < TOT:
        i, j = int(a * SR), min(n, int((a + chunk + 1.0) * SR)); y = np.stack([filt(np.random.default_rng(500 + k * 2 + q).normal(0, 1, j - i), [70, 620], 'band') for q in (0, 1)], 1); y = y / y.std(); e = np.clip(np.arange(j - i) / SR, 0, 1) if k else np.ones(j - i); e = e * (np.clip((j - i - np.arange(j - i)) / SR, 0, 1) if j < n else 1); B.b[i:j] += (y * (g * np.sqrt(e))[:, None]).astype(np.float32); a += chunk; k += 1
def gusts(d, k): t = T(d); r = np.random.default_rng(300 + k); g = .55 + .30 * np.sin(t * .7 + k) * np.sin(t * .29 + 1) + .15 * np.sin(t * 1.9 + k); return u1(np.stack([(filt(r.normal(0, 1, len(t)), [110, 480], 'band') * .34 + filt(r.normal(0, 1, len(t)), [650, 2100], 'band') * .085) * g for _ in (0, 1)], 1))
def hull(d, k): y = swell(d, 405 + 7 * k, 1.0); w = gusts(d, 40 + k); m = min(len(y), len(w)); y = u1(y[:m]) + .5 * w[:m]; return u1(np.stack([filt(filt(y[:, i], 420), 420) for i in (0, 1)], 1))
def dock_(d, k):
    y = u1(np.asarray(lapping(d, 5 + k))); y = np.stack([y, np.roll(y, 300)], 1) if y.ndim == 1 else y; y = y[:int(d * SR)] * .5; r = np.random.default_rng(k + 60)
    for t in np.arange(1.0, d - 2, 4.3): g = np.asarray(gull24(3 + int(r.integers(0, 2)), 41 + int(r.integers(0, 6)))); g = g if g.ndim == 1 else g.mean(1); i = int((t + r.uniform(0, 1.6)) * SR); m = min(len(g), len(y) - i); p = r.uniform(-.7, .7); y[i:i + m] += (norm(g)[:m, None] * np.array([1 - p, 1 + p])) * .10
    return y
def beds():
    air(); lay(sea, lambda d, k: u1(swell(d, 5 + 7 * k)), .30); lay(gale, lambda d, k: u1(swell(d, 105 + 7 * k, 1.0)), .34); lay(cabin, hull, .30); lay(wind, gusts, .30); lay(rain_o, lambda d, k: np.tanh(rainfall(d, 21 + k) / .55) * .55, .34); lay(rain_i, lambda d, k: rain_in(d, 31 + k), .50)
    lay(deep, lambda d, k: under(white(d), 300)[:, None] * .16 + .10 * np.asarray(bubbling(d, int(6 * d), 180, 520, 3 + k))[:int(d * SR)], .50); lay(surf, lambda d, k: surfon(d, 12 + k), .22); lay(harbor, dock_, .30); lay(room, lambda d, k: filt(white(d), [60, 420], 'band') * .16, .50)
import hashlib, os
_key = hashlib.sha1(repr((E.STARTS, NAMES, sea, gale, cabin, wind, rain_o, rain_i, deep, surf, harbor, room)).encode()).hexdigest()[:12]; _bf = f'audio/L7/_bed_{_key}.npy'      # the beds take a minute, so they are kept
if os.path.exists(_bf): B.b[:] = np.load(_bf)
else: beds(); np.save(_bf, B.b)

# ---------------- small sounds ----------------
def thud(t, g=.5, f=60, pan=0): X.add(thump(f), t, g, pan); X.add(filt(white(.12), [150, 1200], 'band') * decay(.12, .03), t, g * .5, pan)
def cloth(t, g=.20, d=.4, pan=0): X.add(filt(white(d), [250, 2600], 'band') * adsr(d, .08, d * .6), t, g, pan)
def paper_(t, g=.20, pan=.2, d=.26): X.add(filt(white(d), [900, 6500], 'band') * adsr(d, .06, d * .6) * (.6 + .4 * np.sin(2 * np.pi * 17 * T(d))), t, g, pan)
def tag_(t, f=420, g=.11, pan=0): X.add(pop(f), t, g, pan); X.add(filt(white(.05), [300, 2200], 'band') * decay(.05, .012), t + .02, g * .7, pan)
def good(t, g=.08, pan=.3): X.add(ding(), t, g, pan); X.add(pop(600), t, g * 1.6, pan)
def bad(t, g=.07, pan=0): X.add(buzz(), t, g, pan)
def pen_(t, d=.16, g=.05, pan=.1): X.add(filt(white(d), [1500, 5600], 'band') * adsr(d, .015, .03) * (.75 + .25 * np.sin(2 * np.pi * 31 * T(d))), t, g, pan)
def drone(ms, t0, t1, g=.10, a=.8, r=.8, cut=900): d = t1 - t0; M.add(pad([hz(m) for m in ms], d, min(a, d * .45), min(r, d * .45), cut, .005), t0, g * 1.5)
def low(t, g=.30, m=33, d=1.6): M.add(np.tanh(filt(tone(hz(m), d, (1, .7, .5, .3, .2)), 300) * 1.4) * decay(d, d * .33, .006), t, g); X.add(boom(d, hz(m) * .95), t, g * .7)
def pz(m, t, g=.13, pan=0): M.add(norm(pizz(m, .5, m)), t, g, pan)
def vl(ms, t, d=1.6, g=.12, a=.05, br=.5): M.add(strings(list(ms), d, 3, br, att=a), t, g)
def hrm(notes, t, g=.16, pan=.1, **k): M.add(harmonica(notes, **k), t, g, pan)
def gl(m, t, g=.10, pan=.2, d=2.2): M.add(reverb(glass(hz(m), d), 2.4, .8, 5200, .6, 23), t, g, pan)
def har(ms, t, g=.12, gap=.05, d=2.4): [M.add(reverb(norm(harp(hz(m), d, i + 1)), 2.0, .6, 4200, .5, 19), t + i * gap, g / (1 + .2 * (len(ms) - 1)), -.15 + .3 * i / max(1, len(ms) - 1)) for i, m in enumerate(ms)]
def bar_(ms, t, g=.10, d=.22, gap=.17): [M.add(reverb(bassoon(hz(m), d), .8, .2, 4000, .2), t + gap * i, g) for i, m in enumerate(ms)]
_creak = np.asarray(woodcreak())
def wood(t, g=.10, seed=3, f0=142.6, d=1.0, pan=0): X.add(resample_poly(_creak, 100, (100, 105, 111)[seed % 3]), t, g, pan)      # one good creak: with other numbers it is a frog
RATE7 = (11, 13, 16, 18, 21, 23, 26, 28, 31, 34, 37)      # eleven engines at one speed are a helicopter
def splash_(t, g=.4, size=1.0, seed=3, pan=0): X.add(np.asarray(hullhit(size, seed)), t, g, pan); X.add(splashing(1.0, size, seed), t, g * .55, pan)
def eng(m, t0, t1, g=.08, rate=26.0, a=.12, r=.10, seed=1, tone_=1.1, pan=0): d = t1 - t0; y = putt(m, d, rate, seed, tone_) * adsr(d, min(a, d / 3), min(r, d / 3))[:int(d * SR)]; X.add(np.stack([y, np.roll(y, 170)], 1), t0, g, pan)
def music(x, t0, length, db, auto=None, a=.02, r=.30):
    """db: how loud it is on average, in the finished mix, while it plays. auto: [(second of the film, more or less dB)]."""
    x = np.asarray(x, np.float32); x = x if x.ndim == 2 else np.stack([x, x], 1); m = max(1, int(length * SR)); q = np.sqrt((x[:m] ** 2).mean()) + 1e-9; k = np.arange(len(x)) / SR; e = np.clip(k / a, 0, 1)
    if auto: e = e * 10 ** (np.interp(t0 + k, [p for p, _ in auto], [v for _, v in auto]) / 20)
    if r and len(x) > int((length + r) * SR): e = e * np.clip((length + r - k) / r, 0, 1)
    LongMix.add(M, x * e[:, None].astype(np.float32), t0, 10 ** (db / 20) / .80 * 1.21 / q)
def seg(t0, t1, style='lull', db=-31.0, lead=None, c0=None, a=.06, r=.6, auto=None, treat=None, **k):
    """The tune from t0 to t1, always on the grid of the flashes (one bar is four seconds, bars start on 0, 4, 8 ...). c0: the bar that counts as the first one of the tune."""
    k0, k1 = int(t0 // 4 + 1e-6), int(math.ceil(t1 / 4 - 1e-6)); x = put7(k0, k1, style, lead, c0=k0 if c0 is None else c0, **k); x = treat(x) if treat else x; i = int((t0 - 4 * k0) * SR); music(x[i:], t0, t1 - t0, db, auto, a, r)
def flash(t, g=.14, near=.6, bend=0.0, relay=.0, treat=None, pan=.25):
    """One flash of the light."""
    y = bell7(near, 3.8, bend, seed=5); y = treat(y) if treat else y; M.add(y, t, g, pan); (X.add(click(950), t, relay, pan), X.add(np.sin(2 * np.pi * 120 * T(.5)) * adsr(.5, .01, .2), t, relay * .4, pan)) if relay else None

# ---------------- the bell ----------------
NEAR = dict(s_open=.9, s_else=.4, s_one=.6, s_two=.7, s_three=.6, s_four=.9, s_title=.9, s_red=.15, s_count=.35, s_buoy=1.0, s_bird=1.0, s_chained=.7, s_never=.5, s_tie=1.0)
QUIET = {**rng7('s_law', 's_law', .06), **{q: .07 for q in ('s_radio', 's_p1', 's_p2', 's_p3', 's_p3b', 's_look', 's_teeth', 's_bored', 's_oldchart', 's_tiny', 's_three3', 's_west', 's_rule', 's_rule2', 's_both', 's_never3', 's_all', 's_never2', 's_youdid')}, **{q: .05 for q in ('s_ink1', 's_ink3', 's_ink4', 's_bucket')}}
t = 0.0
while t < TOT - .2:
    nm = NAMES[max(i for i in range(len(E.STARTS) - 1) if E.STARTS[i] <= t + .02)]
    if t <= 16 or 60 <= t < 224: flash(t, QUIET.get(nm, .13), NEAR.get(nm, .6))
    elif t < 60: pass      # he has not seen it yet
    elif t < 236: flash(t, .14, .8, {224: -25, 228: -95, 232: -100}[int(t)], treat=(lambda y: underwater(y, 1400)) if t in (228, 232) else None)
    elif t < 272: flash(t, QUIET.get(nm, .10), .4)
    elif t < 332: flash(t, .17, 1.0, relay=.05 if nm.startswith('s_f') or nm in ('s_storm', 's_letout', 's_holds4') else 0)
    elif t <= T_SUNK: k_ = (t - 332) / 4; flash(t, .20 * .80 ** k_, .5, treat=lambda y, k_=k_: underwater(y, 1500 * .72 ** k_)) if t > 333 else flash(t, .16, .9)
    elif t >= T_OWN - .01: flash(t, .20 if t < 500 else .10 if t < 540 else .13 if t < 554 else .06 if t < 564 else .13, .9)
    t += 4.0

# ---------------- the numbers ----------------
def cardsound(k):
    """The compass comes to rest: a brass knock, ticks that slow down, and as many plucked notes as nights."""
    t = CS[k]; X.add(knock(300, .14), t + .20, .20, .2); X.add(clank(520, .4), t + .22, .08, .2); q = t + .34
    for i in range(6): X.add(tick(1700 - 90 * i), q, .05 - .005 * i, .3); q += .07 + .028 * i
    [pz(m, t + .46 + .16 * i, .15, -.3 + .15 * i) for i, m in enumerate((45, 52, 57, 60, 64)[:k])]
for k_ in (1, 2, 3, 4, 5): cardsound(k_)

# ================ the opening: four notes that fall, one for each night, and then the bell and the question ================
seg(0.0, 6.70, 'lull', -31.5, None, c0=0, a=.02, r=.3); a = st('s_else')[0]; [X.add(np.asarray(pass_by(1.5, 140, 800, 3 + i)), a + .1 + 1.3 * i, .10, p) for i, p in enumerate((-.5, .5))]
for (nm, m, f_) in (('s_one', 72, 430), ('s_two', 71, 400), ('s_three', 67, 370), ('s_four', 64, 330)):
    t = st(nm)[0]; X.add(knock(210, .18), t, .22); thud(t, .22, 66); tag_(t + .03, f_, .07); pz(m - 12, t, .17); hrm([(0, 1.35, m)], t + .04, .13); vl((m - 24, m - 12), t, 1.9, .12, .04)
a = st('s_four')[0]; low(a, .26, 28, 2.4); X.add(np.asarray(boom(2.2, 41)), a + .9, .24, -.3); har((45, 52, 57, 60, 64, 69), 16.0, .19, .05, 3.0); vl((45, 57, 60, 64), 16.0, 2.5, .17, .06)

# ================ night one ================
a = st('s_buy')[0]; seg(a, 37.55, 'uke', -31.5, None, c0=5, a=.03, r=.25); [X.add(filt(knock(330, .08), 1500), q, .07, -.4 + .1 * i) for i, q in enumerate(np.arange(a + .1, a + 1.5, .17))]; X.add(kaching() if callable(kaching) else kaching, A('n1a', 8) - .02, .07, .2); tag_(a + .15, 520, .08, .3)
a = st('s_name')[0]; wood(a + .95, .10, 5, 120, 1.3, -.4); X.add(slosh(1.0, 6), a + 1.0, .07, .2); wood(a + 2.6, .08, 8, 135, 1.0, -.4); [tag_(A('n1a', i) - .04, 360 + 60 * j, .05) for j, i in enumerate((11, 12))]
tag_(A('n1b', 8) - .05, 460, .10, -.4); tag_(A('n1b', 11) + .1, 520, .10, -.4); a = st('s_pearl')[0]; tag_(a + .15, 330, .11, -.3); bar_((45, 52), a + .55, .07)
a = A('n1b', 27) - .05; X.add(knock(420, .10), A('n1b', 26) - .02, .10, -.4); X.add(cloth_ := filt(white(.5), [250, 2400], 'band') * adsr(.5, .10, .25), a, .07); X.add(knock(520, .10), a + .80, .16, .3); [X.add(knock(620, .06), a + .80 + .34 * i, .06 / i, .3) for i in (1, 2, 3)]
a = st('s_out')[0]; eng(40, a - .3, T_DIES + .1, .11, 24, .3, .25, 3, .9)
for i, q in enumerate(COUGH): X.add(filt(white(.20), [70, 900], 'band') * decay(.20, .05, .004), q, .34, .1); X.add(clank(190 + 40 * (i % 3), .3), q + .02, .12, .1); X.add(poof(.4), q + .03, .10, .2)
X.add(power_down(.9, 70), T_DIES - .05, .16); X.add(clank(240, .6), T_DIES + .02, .10); [X.add(tick(2500 - 200 * i), T_DIES + 1.1 + .62 * i + .2 * i * i, .045, .3) for i in range(4)]
a = A('n1d', 1) + .25; X.add(zipper(.38), a - .42, .12); X.add(click(1300), a, .28); X.add(knock(700, .05), a + .02, .12); X.add(cloth_, a - .7, .06); X.add(clank(300, .5), st('s_anchor')[0] + .12, .12, .2); splash_(T_SPL, .30, 1.0, 3, .3)
[X.add(filt(white(.10), [300, 2300], 'band') * decay(.10, .03), q, .11 + .02 * (i % 3), .2) for i, q in enumerate(np.arange(ROPE0, ROPE1, .16))]; X.add(ropeout(ROPE1 - ROPE0), ROPE0, .05, .2); X.add(ropetight(3), ROPE1 - .32, .17, .2)
a, b = st('s_deep'); drone((33, 40, 45), a, b, .16, .3, .3, 420); X.add(ping(660, 1.2), a + .5, .05); tag_(A('n1d', 23) + .1, 260, .09, -.3); tag_(A('n1d', 27), 200, .10, .2); low(A('n1d', 27), .16, 26, 1.8)
a = st('s_drift')[0]; seg(a, 59.4, 'bare', -36.0, None, c0=13, a=.4, r=.6); hrm([(0, .92, 72), (.95, .82, 71), (1.80, .72, 67), (2.55, 1.6, 64)], 56.05, .075, -.3, dark=.7); X.add(np.asarray(pass_by(2.0, 120, 600, 5)), 57.0, .05, .4)
[pz(m, A(c, 0) - .01, .17, -.2 + .12 * i) for i, (c, m) in enumerate((('c1', 72), ('c2', 71), ('c3', 67), ('c4', 64)))]; vl((45, 52), 60.9, 3.2, .06, .8)
seg(64.02, st('s_law')[0], 'tip', -32.0, None, c0=16, r=.2); bar_((50, 49, 45), A('n1f', 18) - .02, .09, .24, .30); X.add(tick(1500), A('n1f', 23), .06); a = st('s_law')[0]; thud(a + .30, .20, 90); X.add(knock(260, .14), a + .30, .16, .4); bad(A('n1g', 11) - .04, .08, .4)
a = st('s_chained')[0]; seg(a, st('s_never')[1] - .1, 'lull', -32.5, None, c0=18, r=.2); X.add(chain(.8, 4, 14), A('n1g', 15) - .1, .14); X.add(knock(130, .25), A('n1g', 18) - .02, .20); [tag_(A('n1g', 22) + .28 * i, 700 + 90 * i, .035, -.6 + .4 * i) for i in range(4)]; X.add(stamp_(), A('n1g', 32), .42); X.add(cloth_, A('n1g', 33), .05)
a = st('s_tie')[0]; X.add(rub(.7, 300, 1900), a + .15, .12); wood(a + .85, .08, 4, 180, .6); a = st('s_radio')[0]; X.add(click(1100), a + .25, .16, -.3); X.add(static(.22), a + .30, .07, -.3); tag_(A('n1h', 10) - .05, 500, .07, -.3); [tag_(A('n1h', i) - .15, 440 + 60 * j, .10, -.3 + .3 * j) for j, i in enumerate((15, 19, 23))]; seg(a + .8, st('s_easy')[1] - .1, 'tip', -34.0, None, c0=21, r=.3); good(A('n1h', 34) - .02, .08)
for a, b in ((st('s_p1')[0], S1('d1') + .15), (st('s_p2')[0], S1('d2') + .15), (st('s_p3')[0], S1('d3') + .15)): X.add(static(.16), a + .02, .06, .1); X.add(radioair(b - a, 3), a, .030, .1); X.add(static(.12), b - .08, .05, .1)
drone((38, 45, 50), A('d1', 2), st('s_teeth')[0], .05, .5, .5, 700); a = st('s_look')[0]; paper_(a + .1, .13); X.add(rub(.5, 300, 1500), a + .5, .06, .2); tag_(A('n1i', 7) - .02, 300, .09); a = st('s_teeth')[0]; drone((33, 39, 45), a, A('n1i', 23), .10, .4, .1, 500); b = A('n1i', 23); thud(b + .05, .42, 58); X.add(woodsplit(), b + .02, .34); [X.add(clank(180 + 60 * i, .4), b + .14 + .10 * i, .08, -.4 + .4 * i) for i in range(3)]; low(b + .04, .26, 28, 1.8)
a = st('s_still6')[0]; [pz(m, q, .13) for m, q in ((57, A('n1j', 6) - .02), (52, A('n1j', 9) - .02))]; X.add(np.asarray(boom(2.6, 38)), A('d3', 4) - .1, .16, -.5); X.add(filt(white(1.8), 160) * adsr(1.8, .3, 1.2), A('d3', 5), .14, -.4); drone((38, 45), st('s_p3')[0], st('s_p3b')[1], .045, .5, .6, 700); pz(64, A('d3', 22) - .02, .13); pz(69, A('d3', 23) - .02, .15)
bar_((57, 52, 45), A('n1k', 8) - .02, .08, .2, .19); a = st('s_dead')[0]; [X.add(buzz(), a + .10 + .13 * i, .05) for i in range(3)]; X.add(power_down(.6, 90), a + .42, .18, -.2); X.add(click(700), a + .5, .20, -.2); X.add(knock(300, .14), st('s_fine')[0] + .44, .20); good(st('s_fine')[0] + .5, .05)
a = st('s_night')[0]; seg(a, CS[2] - .15, 'lull', -28.5, 'mouth', c0=32, a=.3, r=.35, lg=.85); X.add(tick(1500), A('n1l', 15), .05); gl(76, A('n1l', 17) - .02, .09); X.add(snore(1.0), 134.15, .035, -.2)

# ================ night two ================
a = st('s_bored')[0]; seg(a, st('s_oldchart')[0] + .3, 'tip', -34.0, 'bsn', c0=34, cg=.8); [tag_(a + 1.0 + .35 * i, 300 - 30 * i, .08, .1 + .1 * i) for i in range(3)]; X.add(breath_out(.9), a + .35, .06, -.2); a = st('s_oldchart')[0]; paper_(a + .02, .22, .1, .62); paper_(a + .5, .12, .3, .3); X.add(cough_ := poof(.4), a + .55, .04)
a = st('s_tiny')[0]; seg(a, st('s_ink1')[0], 'lull', -33.5, None, c0=36, r=.3); X.add(shimmer([hz(m) for m in (81, 84, 88, 93)], .07, 1.4), A('n2a', 31) - .1, .05, .1); X.add(slurp(.5), A('n2a', 40), .035, -.3)
a, b = st('s_ink1')[0], st('s_ink3')[1]; seg(a - .05, b, 'organ', -28.5, 'mbox', major=True, c0=37, a=.35, r=.2, lg=.8); [pen_(a + .25 + .21 * i, .15, .045, -.3 + .1 * i) for i in range(7)]; X.add(smear(.45), A('n2b', 13) - .06, .12); X.add(clank(400, .4), A('n2b', 16) - .02, .05); gl(81, A('n2b', 16), .10); [tag_(A('n2b', 21) + .085 * i, 420 + 38 * i, .055, -.5 + .1 * i) for i in range(10)]
a = st('s_ink3')[0]; [X.add(tick(1500 + 300 * (i % 2)), a + .1 + .2 * i, .030, .5) for i in range(21)]; X.add(toot(392, .5), a + .5, .035, -.6); X.add(toot(294, .6), a + 2.6, .035, .6); vl((45, 57), A('n2b', 33) - .02, 1.6, .08)
a = st('s_ink4')[0]; X.add(boom(2.6, 40), a + .95, .36, .3); X.add(filt(white(1.6), [60, 700], 'band') * decay(1.6, .4, .02), a + 1.0, .22, .3); seg(a, st('s_ink5')[0], 'storm', -33.0, None, c0=40, r=.2); [X.add(toot(f, .5), a + q, .040, p) for f, q, p in ((330, .5, .6), (262, 1.5, .2), (392, 2.4, -.3))]
a = st('s_ink5')[0]; seg(a, st('s_sundown')[0] - .05, 'organ', -27.5, 'mouth', major=True, c0=41, a=.10, r=.5); [X.add(ding(hz(m)), A('n2c', 16) + .18 * i, .045, -.6 + .06 * i) for i, m in enumerate((76, 78, 81, 83, 85, 88))]; low(a, .14, 33, 2.0)
a = st('s_sundown')[0]; b = A('n2d', 8) + .35; seg(a + .1, st('s_comeson')[0] + 1.4, 'lull', -32.5, None, c0=42, a=.5, r=.6); [X.add(filt(white(.13), [200, 1700], 'band') * adsr(.13, .04, .07), b - 1.15 + .165 * i, .07 + .005 * i, .5 - .06 * i) for i in range(7)]; X.add(knock(240, .16), b, .18); X.add(plip(500), b + .2, .05); X.add(plip(620), b + .5, .04); wood(b + .05, .06, 6, 170, .7); tag_(A('n2d', 12), 330, .11, .3); X.add(np.asarray(gull24(3, 41)), a + 1.2, .035, .6)
t = A('n2d', 18) - .04; X.add(click(800), t, .10, .3); gl(76, t + .02, .12, .3); a = A('n2d', 19); [pz(m, a - .02 + .30 * i, .15) for i, m in enumerate((56, 55))]; low(A('n2d', 21) + .1, .18, 37, 1.6); X.add(gasp(.35), A('n2d', 21) + .35, .035, -.1)
a, b = st('s_topturn'); seg(a, b + .1, 'lull', -33.0, None, c0=44, r=.2); wood(a + .4, .06, 7, 150, 1.2, -.3); wood(a + 2.3, .05, 9, 165, 1.1, -.3); tag_(A('n2e', 11) - .5, 420, .10, .3); a = st('s_west')[0]; [X.add(tick(1700 - 80 * i), a + .1 + .11 * i, .05) for i in range(5)]; tag_(A('n2e', 19) - .05, 420, .12, -.5); low(A('n2e', 19), .17, 38, 1.6); tag_(A('n2e', 21), 300, .10, .2); drone((38, 44, 50), a + .3, st('s_west')[1], .06, .8, .3, 800)
a, b = st('s_three3')[0], STEPS7[0][0] - .30; seg(a, b, 'tip', -30.0, 'clar', c0=46, a=.02, r=.12); [(X.add(knock(480, .07), a + .07 + .12 * i, .12, -.4 + .4 * i), X.add(tick(1300), a + .08 + .12 * i, .05)) for i in range(3)]
for q in (Z('n2f', 6) - .28, Z('n2f', 16) - .30): thud(q, .26, 80); bad(q + .02, .05); pen_(q, .12, .06)
for i, (q, x) in enumerate(STEPS7): pz((57, 60, 64, 60, 59, 62, 65, 72, 68, 64)[i], q + .02, .20, .5 - .1 * i); M.add(norm(upright(hz((45, 40)[i % 2]), .3)), q + .02, .14, .4 - .1 * i); X.add(filt(knock(170, .10), 900), q + .16, .10, .5 - .1 * i)
q = STEPS7[6][0] + .45; X.add(toy_squeak(), q, .05, -.1); X.add(tick(2100), q + .28, .05)

# ================ night three ================
a = st('s_catch')[0]; bar_((45, 45, 48), a + .15, .10, .2, .24); a, b = st('s_stare'); [X.add(tick(1900 if i % 2 else 1500), a + .05 + .19 * i, .050) for i in range(12)]; seg(a, b, 'bare', -35.0, None, c0=50, r=.1)
X.add(mouthwhistle(hz(76), .30), AWAY + .15, .060, -.3); X.add(mouthwhistle(hz(72), .24), AWAY + .50, .055, -.3); X.add(mouthwhistle(hz(79), .26), AWAY + .78, .055, -.3); X.add(whoosh(.16), BACK - .06, .16); tag_(BACK + .12, 620, .10, .1); wood(BACK + 1.75, .035, 11, 210, .6, .1); [pz(m, A('n3b', i) - .02, .12) for i, m in ((18, 57), (20, 56), (24, 45))]
a = st('s_eyes')[0]; X.add(breath_in(.7), a + .1, .05); drone((33, 34, 45), a + .6, st('s_behind')[0], .10, 1.2, .05, 500); [(X.add(thump(48), q, .20, .6 - .5 * i), X.add(filt(white(.3), [80, 500], 'band') * decay(.3, .08), q, .10, .6 - .5 * i)) for i, q in enumerate((209.75, 210.22, 210.69))]
a = st('s_behind')[0]; vl((44, 45, 51, 56, 57), a, 1.5, .26, .008, .9); low(a, .30, 28, 1.8); X.add(np.asarray(pass_by(1.2, 150, 1000, 4)), a, .12, .4); X.add(gasp(.35), A('n3c', 9) + .1, .04)
a = st('s_midnight')[0]; b = a + .95; seg(a, st('s_midnight')[1] - .1, 'tip', -33.5, 'bsn', c0=53, cg=.8); [X.add(filt(white(.12), [200, 1700], 'band') * adsr(.12, .04, .06), a + .03 + .14 * i, .08, -.3 + .1 * i) for i in range(6)]; X.add(knock(200, .16), b, .20); X.add(squelch_ := slosh(.5, 4), b + .02, .10); wood(b + .05, .07, 6, 170, .7); wood(b + .85, .05, 12, 260, .5); [X.add(plip(520 + 40 * i), b + 1.2 + .55 * i, .040, .1) for i in range(4)]
a = st('s_tip')[0]; seg(a, st('s_chain')[0], 'pulse', -31.0, None, c0=54, a=.3, r=.15); [splash_(q, g_, 1.0, 3 + i, p) for i, (q, g_, p) in enumerate(((a + .6, .16, -.4), (a + 1.9, .15, .4)))]; X.add(np.asarray(deep_groan(2.4, 70, 44, 3)), TIP - .7, .20, .2); wood(TIP - .5, .12, 5, 110, 1.4, .2); splash_(TIP + .55, .30, 1.2, 5, .2); X.add(ropeout(1.6), TIP + .35, .07, .3)
a = st('s_chain')[0]; low(a, .24, 33, 2.0); X.add(chain(.7, 5, 10), a + .05, .20, .2); X.add(chain(.5, 7, 7), A('n3e', 22) - .1, .16, .2); [X.add(plip(600 + 50 * i), a + 1.0 + .6 * i, .05, .2) for i in range(4)]; tag_(A('n3e', 24), 420, .10, .3); vl((45, 51), A('n3e', 26) - .02, 1.6, .09, .3)
a, b = st('s_abyss'); drone((26, 33, 38), a, b + .4, .19, .5, .8, 420); X.add(ping(440, 2.0), a + 1.5, .05); low(A('n3f', 4) - .02, .18, 26, 2.4); [X.add(plip(300 + 60 * i), a + .5 + .7 * i, .035, -.4 + .2 * i) for i in range(5)]; seg(b, st('s_rule')[0] - .1, 'bare', -34.0, None, c0=58, r=.4); low(A('n3g', 5) - .02, .24, 33, 2.0); [pz(m, A('n3g', i) - .02, .12, p) for i, m, p in ((6, 57, -.2), (9, 52, .2), (12, 48, .4))]
a = st('s_rule')[0]; seg(a + .3, st('s_both')[0], 'tip', -33.0, None, c0=60, r=.2); paper_(a + .1, .12); tag_(A('n3h', 9) - .1, 400, .10, -.3); bad(A('n3h', 9) + .02, .07, .3); [(tag_(A('n3h', i) - d_, 440, .09, -.3), good(A('n3h', i) - d_ + .08, .07)) for i, d_ in ((20, .10), (26, .05))]
a = st('s_both')[0]; tag_(A('n3h', 37) - .1, 420, .10, -.4); b = A('n3h', 46); X.add(ropeout(1.3), b, .07, .4); X.add(underwater(thump(60), 600), b + 1.3, .20, .4); drone((33, 40, 45), a + .4, st('s_both')[1], .06, .8, .5, 600); low(b + 1.3, .18, 28, 2.0)
a = S0('n3i') + .2; seg(st('s_never3')[0], st('s_gotit')[0], 'pulse', -32.0, None, c0=64, a=.4, r=.2); [pen_(a + .16 * i, .14, .045, -.2 + .04 * i) for i in range(12)]; [tag_(a + 2.0 * z, 380 + 60 * i, .09, -.2 + .3 * i) for i, z in enumerate((0, .52, .97))]; bad(Z('n3i', 6) - .28, .08); thud(Z('n3i', 6) - .3, .20, 90)
a, b = st('s_all')[0], st('s_notthere')[1]; [eng(ENGCH[i], a + .25 * i, b, .018, RATE7[i], .5, .3, i + 2, .9, -.6 + .2 * i) for i in range(6)]; a = st('s_notthere')[0]; tag_(A('n3i', 36) - .1, 200, .10, .1); low(st('s_gotit')[0], .30, 28, 2.2); vl((45, 46, 52), st('s_gotit')[0] + .02, 1.8, .16, .02, .8)

# ================ night four: every four seconds ================
a = CS[4]; X.add(boom(2.6, 38), a + .12, .34, -.3); X.add(filt(white(1.8), [50, 600], 'band') * decay(1.8, .5, .03), a + .16, .24, -.3); a, b = st('s_storm'); seg(a, S1('n4b') + .1, 'storm', -31.5, None, c0=68, a=.05, r=.12)
for i, q in enumerate((S0('n4b') + 1.4, S1('n4b') + .15)): X.add(thump(46), q, .55, .2); X.add(np.asarray(hullhit(1.2, 7 + i)), q, .34, .2); X.add(clank(150 + 30 * i, .8), q + .02, .16, .3); low(q, .20, 28, 1.6)
drone((38, 39, 45), S0('n4c'), 283.9, .09, .8, .08, 500); [X.add(heart(), q, .10) for q in (280.4, 281.5, 282.5, 283.3)]
for i, (q, ms) in enumerate(((284.0, (33, 40, 45, 51, 57)), (288.0, (34, 41, 46, 52, 58)), (292.0, (33, 45, 57)), (296.0, (28, 40, 45, 46, 57)))):      # what one sees when the light goes on
    vl(ms, q, 1.5, (.26, .27, .15, .30)[i], .008, .95); M.add(bassdrum(1.0), q, .34); (X.add(np.asarray(hullhit(1.3, 11 + i)), q, .30, (-.6, .6, 0, 0)[i]), X.add(clank(140 + 25 * i, .8), q + .03, .14, (-.6, .6, 0, 0)[i])) if i != 2 else (pz(57, 293.3, .12), X.add(tick(1500), 294.1, .05), X.add(toy_squeak(), 295.0, .04))
wood(285.8, .10, 5, 110, 1.3, -.4); wood(289.8, .10, 8, 120, 1.3, .4); X.add(np.asarray(deep_groan(2.0, 60, 40, 5)), 296.0, .22); X.add(gasp(.4), 296.8, .05)
a, b = st('s_side')[0], st('s_bucket')[1]; seg(a + .1, A('n4d', 48) - .2, 'tip', -32.5, None, c0=74, r=.1); X.add(whoosh(.8), a + .5, .12, .3); tag_(A('n4d', 14) - .1, 500, .07); good(A('n4d', 14) - .06, .08, 0); r_ = st('s_roll')[0]; X.add(np.asarray(pass_by(1.4, 100, 900, 6)), r_ + .1, .18, -.4); splash_(r_ + 1.45, .34, 1.2, 9); tag_(A('n4d', 24) - .1, 300, .08); bad(A('n4d', 24) - .04, .07)
X.add(whoosh(.35), A('n4d', 36) - .1, .10, .3); splash_(A('n4d', 36) + .85, .15, .5, 4, .4); tag_(A('n4d', 42), 460, .08, .3); a = st('s_bucket')[0]; tag_(a + .05, 420, .13); X.add(clank(420, .4), a + .06, .10); good(a + .37, .09); q = A('n4d', 48) - .08; X.add(thump(42), q + .24, .60); X.add(np.asarray(hullhit(1.4, 13)), q + .22, .42); X.add(clank(130, 1.0), q + .24, .20); low(q + .22, .30, 28, 2.0); vl((33, 40, 45, 57), q + .22, 2.0, .20, .01, .9)
a = st('s_letout')[0]; seg(a, st('s_lied')[0] + .1, 'storm', -32.5, None, c0=78, a=.1, r=.5); X.add(ropeout(2.8), A('n4e', 3) - .1, .08, .3); [X.add(filt(white(.10), [300, 2300], 'band') * decay(.10, .03), t_, .09, .2) for t_ in np.arange(A('n4e', 3), A('n4e', 12), .21)]; X.add(ropetight(5), st('s_holds4')[0] - .10, .22, .2)
a = st('s_lied')[0]; seg(a, st('s_straight')[0] + .3, 'lull', -28.5, 'mouth', c0=80, a=.6, r=1.0, lg=.8, cg=.9)
a = st('s_straight')[0]; X.add(ropetight(7), a + 1.45, .22, .1); X.add(plip(380), a + 2.0, .06); seg(a + 1.8, st('s_sink1')[0], 'bare', -34.0, None, c0=82, a=.8, r=.8); a = st('s_full')[0]; X.add(np.asarray(bubbling(3.0, 34, 160, 620, 5)), a + .1, .12, .3); wood(a + .5, .09, 6, 100, 1.3, .1); wood(A('n4g', 6), .10, 9, 115, 1.2); a = A('n4g', 12) + .1; X.add(ropeout(.40), a, .16, .2); X.add(slosh(.7, 5), a + .3, .10, .3); [X.add(plip(520 - 60 * i), a + .7 + .5 * i, .05, .3) for i in range(3)]
a = st('s_sink1')[0]; drone((26, 33, 40), a, CS[5] - .3, .15, 1.2, 1.6, 420); [X.add(np.asarray(bubbling(3.4, int(26 - 7 * i), 170, 560, 8 + i)), a + 4.1 * i, .10 - .025 * i) for i in range(4)]; vl((45, 52), A('n4h', 4), 3.0, .05, 1.0, .3)

# ================ night five: everything goes right ================
a = st('s_right')[0]; b = st('s_yell')[0]; seg(a, st('s_lights')[0] + .15, 'uke', -29.5, None, major=True, c0=88, a=.05, r=.3); hrm([(0, .45, 73), (.5, .45, 76), (1.0, 1.0, 81)], a + .3, .10, -.2); X.add(shimmer([hz(m) for m in (88, 93, 97, 100)], .06, 1.4), a + .55, .06, .2); X.add(flaps(7, .06), A('n5a', 13) - .12, .09, .1); [(tag_(q, f_, .09, .4), X.add(whoosh(.25), q - .05, .06, .4)) for q, f_ in ((A('n5a', 14) - .05, 460), (A('n5a', 17) - .05, 520))]
[gl(m, A('n5a', 24) + .1 + .30 * i, .055 + .008 * i, .2) for i, m in enumerate((69, 73, 76, 81, 85, 88))]; a = S0('n5b') + .15; [pen_(a + .17 * i, .12, .035, .4 - .05 * i) for i in range(18)]; good(A('n5b', 12) - .05, .09, -.3); tag_(A('n5b', 17) - .05, 520, .10, .2); tag_(A('n5b', 19) - .05, 420, .10); X.add(toastpop(), A('n5b', 25) - .02, .22, .3); X.add(sniff(2), A('n5b', 22) + .1, .04, -.3)
a = A('n5c', 4) - .3; [(gl((64, 66, 69, 71, 73, 76, 78, 81, 83, 85, 88)[i], a + .351 * i, .065, -.6 + .1 * i, 1.6)) for i in range(11)]; seg(st('s_lights')[0] + .1, b, 'full', -31.5, None, major=True, c0=92, a=.8, r=.04, cg=.9); low(A('n5c', 16) - .04, .22, 33, 1.6); M.add(bassdrum(1.0), A('n5c', 16) - .04, .30)
[eng(ENGCH[i], st('s_eleven')[0] - .6 + .06 * i, st('s_nobody')[1], .020, RATE7[i], .8, .4, i + 2, 1.1, -.7 + .14 * i) for i in range(11)]; eng(33, st('s_getyou')[0], st('s_yell')[0], .07, 25, .15, .05, 2, .9)
X.add(yoohoo(1.0, .26, .5, .2), A('n5d', 1) - .02, .14, .1); X.add(yoohoo(1.12, .24, .5, .2), A('n5d', 3) - .02, .13, -.1); X.add(np.asarray(gull24(3, 44)), A('n5d', 1) + .2, .06, .5); X.add(yoohoo(1.0, .24, .5, .7, .8), st('s_nobody')[0] + 1.1, .030, -.7); a = st('s_know')[0]; paper_(a + .1, .10); drone((38, 44, 45), a, st('s_kid')[0], .09, .3, .1, 700); low(A('n5d', 13) - .02, .14, 33, 1.4)
a, b = st('s_kid')[0], st('s_nosee5')[1]; seg(a, b, 'tip', -31.0, 'glock', major=True, c0=96, r=.1, lg=.7, cg=.7); [tag_(a + .1 + .12 * i, 420 + 50 * i, .05, -.5 + .2 * i) for i in range(6)]; [pen_(st('s_see5')[0] + .1 + .22 * i, .17, .045, .2) for i in range(5)]; good(A('n5e', 20) - .02, .10, -.3); tag_(A('n5e', 23) - .05, 220, .10, .3); vl((44, 45), A('n5e', 23) - .05, 1.8, .06, .4); pz(69, A('n5e', 28) - .02, .12); pz(68, A('n5e', 29) + .06, .14)
a = st('s_under')[0]; low(a + .02, .30, 28, 2.4); drone((33, 39, 45), a, st('s_under')[1], .13, .2, .3, 520); [eng(ENGCH[i], a, st('s_under')[1], .025, RATE7[i], .1, .2, i + 2, .9, -.5) for i in (0, 3, 5)]; tag_(A('n5f', 4) - .08, 330, .11, .3); a = st('s_anch')[0]; X.add(clank(260, .6), a + .06, .20); X.add(chain(.3, 4, 5), a + .10, .10); [pz(m, A('n5g', i) - .02, .14) for i, m in ((3, 52), (4, 57))]
a = st('s_seven')[0]; seg(a, st('s_choice')[0] - .1, 'tip', -33.0, None, c0=100, r=.4); k_ = A('n5g', 6); w_ = A('n5g', 13) - k_ + .25; [pz(m, k_ + (i + .55) / 7 * w_, .15, -.4 + .12 * i) for i, m in enumerate((57, 59, 60, 62, 64, 65, 67))]; tag_(A('n5g', 12) - .05, 520, .08); tag_(A('n5g', 17) - .1, 380, .08, -.5); good(A('n5g', 20), .09, .4); q = A('n5g', 21) - .12; X.add(anchordrag(1.2), q + .05, .16, .2); bad(q + .27, .08, .3)
[tag_(A('n5g', i) - .1, f_, .11) for i, f_ in ((27, 330), (32, 390), (36, 460))]; a = st('s_one7')[0]; [X.add(ding(hz(76 + 2 * i)), a + .37 + .08 * i, .035, -.3 + .15 * i) for i in range(5)]; pen_(A('n5g', 41) - .1, .55, .11); low(A('n5g', 42) - .02, .22, 33, 2.0)
# home on one side, eleven lights on the other
a = st('s_choice')[0]; hrm([(0, .95, 64), (1.0, 1.7, 69)], a + .25, .055, -.6, dark=.8, wet=.6); [X.add(heart(), q, .16) for q in (a + 1.35, a + 2.2, a + 3.0)]; b = A('n5i', 1) - .05; X.add(cloth_, b - .05, .07); X.add(ropeout(1.4), b + .15, .10, .2); splash_(b + .62, .34, 1.1, 3, .1); f1, f2 = A('n5j', 3) - .10, A('n5j', 5) - .08
a = st('s_falls')[0]; drone((28, 35, 40), a, f2, .12, .2, .3, 450); X.add(np.asarray(bubbling(1.2, 14, 200, 700, 6)), a, .08); X.add(anchorhit(1.0, 2), f1, .46); X.add(anchorhit(.7, 5), f1 + .74 * (f2 - f1), .26); X.add(anchordrag(1.35), f2, .34); seg(f2, st('s_ask')[0], 'pulse', -30.5, None, c0=105, a=.1, r=.10); j = A('n5j', 13) - .06; X.add(anchordrag(1.2), j, .22, .3); wood(j + .1, .12, 7, 105, 1.2); [splash_(q, .15, 1.0, 4 + i, -.5) for i, q in enumerate((st('s_behind5')[0] + .3, j + .5))]
[X.add(cloth_ * .8, q, .035) for q in (A('n5j', 16), A('n5j', 17) + .1)]; [(M.add(norm(harp(hz(m), 2.4, 3)), A('n5j', i) - .01, .16), gl(m + 12, A('n5j', i), .055)) for i, m in ((19, 64), (20, 69))]      # STAY is an E, and PUT is the A of the bell
a = A('n5k', 2) - .05; X.add(ropetight(9), a - .33, .40, .2); X.add(anchorhit(1.0, 7), a - .02, .28, .4); low(a, .28, 33, 2.4); har((45, 52, 57, 60, 64, 69), a + .55, .17, .07, 3.2); vl((45, 52, 57, 64), a + .5, 2.0, .10, .4)
# now you need a light
a = st('s_dark5')[0]; [(X.add(click(900), a + q, .26, -.2), X.add(knock(500, .05), a + q + .01, .10, -.2)) for q in (.42, .95)]; a, b = st('s_mirror')[0], st('s_ribbon')[1]; q = A('n5l', 22) - .15; seg(a, b - .1, 'lull', -32.5, None, c0=108, a=.5, r=.5); X.add(shimmer([hz(m) for m in (81, 88, 93)], .08, 1.4), A('n5l', 10) - .02, .05, -.2); X.add(cloth_, A('n5l', 14) - .1, .05, .3); X.add(clank(520, .4), q - .05, .07, -.2); X.add(whoof(.8), q, .10, -.2); har((57, 60, 64, 69), q + .05, .13, .05, 2.4)
q = A('n5l', 29) - .1; X.add(np.asarray(rustle(.5)), q, .06); b = A('n5l', 34) - .15; X.add(cloth_, b, .07); X.add(rub(.5, 700, 3200), b + .1, .05); vl((45, 53, 57, 60), b + .3, 1.8, .13, .5); gl(77, b + .72, .10)
a, b = st('s_rhythm'); [X.add(knock(980, .05), q, .09, -.5) for q in np.arange(443.0, b, 1.0)]; X.add(knock(300, .12), 444.0, .24, .1); X.add(tick(900), 444.0, .06, .1); M.add(norm(organ7([52, 57], 1.7, 2)), a + .35, .055, -.1); drone((45, 52), a + .2, b, .035, .8, .3, 700); good(A('n5m', 17) + .1, .09, 0)
[X.add(heart(), q, .24) for q in (447.95, 448.85)]; a = A('n5m', 31) - .10; X.add(cloth_, a - .05, .09); X.add(cork(), a + .10, .16); gl(93, a + .55, .05, -.2); X.add(toy_squeak(), a + .85, .045, .5); [X.add(heart(), q, .13) for q in (451.6, 452.35)]
# one, two, three, four: this time they climb
[(pz(m, A(c, 0) - .01, .20, -.2 + .12 * i), M.add(norm(harp(hz(m), 2.0, 2)), A(c, 0) - .01, .10)) for i, (c, m) in enumerate((('e1', 64), ('e2', 66), ('e3', 68), ('e4', 71)))]; X.add(reverse_swell(np.asarray(choir7((45, 57, 64), 1.2, 1))[:, 0], .75, .35), T_OWN - .76, .05)
CH_ = ((45, 52, 57, 61, 64, 69)); M.add(choir7(CH_, 3.4, 2, 3), T_OWN, .30); vl((33, 45, 52, 57, 61, 64), T_OWN, 3.0, .24, .03, .9); M.add(bassdrum(1.1), T_OWN, .50); low(T_OWN, .34, 33, 2.8); X.add(whoof(1.0), T_OWN - .02, .14); har((57, 61, 64, 69, 73, 76, 81), T_OWN + .04, .18, .045, 3.0)
seg(st('s_first')[0], T_TURN[0] - .05, 'pulse', -30.5, None, c0=112, a=.4, r=.05)
for q, ms in ((460.0, (38, 45, 53, 57)), (464.0, (35, 45, 50, 53, 57))): vl(ms, q, 2.0, .20, .02, .8); M.add(bassdrum(1.0), q, .36); low(q, .20, ms[0], 2.0); X.add(click(700), q, .10, .2)
[X.add(np.asarray(surfon(1.6, 20 + i))[:int(1.6 * SR)] * adsr(1.6, .3, .9)[:, None], q, .10, .5) for i, q in enumerate((458.6, 461.2))]; eng(33, 458.0, T_TURN[0], .05, 25, 1.5, .1, 2, .9, .4); a = T_TURN[0]; X.add(whoosh(.5), a - .15, .20, -.3); splash_(a + .05, .26, 1.0, 6, -.3); eng(33, a - .02, st('s_next')[0], .09, 34, .05, .3, 2, .9, -.3); wood(a, .08, 6, 130, .8, -.3)
seg(a, st('s_job')[0] + .05, 'full', -26.5, None, major=True, c0=111, a=.03, r=.35)
for j, q in enumerate(T_TURN): m = (62, 64, 66, 69, 71, 74, 76, 78, 81, 83, 85)[j]; gl(m, q, .11, -.5 + .1 * j); M.add(ins6('glock', m, .5), q, .05, -.5 + .1 * j); hrm([(0, .5, m if m < 80 else m - 12)], q, .045, -.5 + .1 * j); (X.add(whoosh(.3), q - .1, .08, -.5 + .1 * j) if j else None)
[M.add(choir7(ms, d_, 2, 5 + i), q, g_) for i, (q, d_, ms, g_) in enumerate(((464.9 + .45, 3.0, (50, 57, 62), .10), (468.0, 4.2, (47, 54, 62, 66), .16), (472.0, 4.6, (45, 52, 57, 61, 64, 69), .26)))]; M.add(bassdrum(1.1), 472.0, .44); low(472.0, .24, 33, 2.8)
a, b = st('s_job'); seg(a + .02, b - .05, 'organ', -26.0, 'mouth', major=True, c0=118, a=.05, r=.5, lg=.9)

# ================ a big circle, and the count of four ================
a, b = st('s_wait')[0], 488.7; seg(a, b, 'lull', -31.5, None, major=True, c0=119, a=.3, r=.5); low(A('m1', 11), .12, 40, 1.4); [eng(ENGCH[i], a, 491.9, .011, RATE7[i], .8, .1, i + 2, 1.1, -.7 + .14 * i) for i in range(11)]; [tag_(A('m1', i) - .06 + d_, 420 + 60 * j, .10, -.4) for j, (i, d_) in enumerate(((26, 0), (26, .12)))]
from sound_band import choir
FOURV = (64, 66, 68, 71); [(M.add(choir('L7', [(0, .75, m, 1.0)], 1.2, n=1, first=(5, 2, 6, 7)[i]), q, .24, -.6 + .4 * i), pz(m - 12, q, .13, -.6 + .4 * i)) for i, (q, m) in enumerate(zip((489.0, 489.9, 490.75, 491.5), FOURV))]
for q, g_ in ((492.0, .30), (496.0, .34)): M.add(choir('L7', [(0, 3.0, m, 1.0) for m in (57, 64, 69, 73)], 3.4, n=9, off=.004), q, g_); vl((33, 45, 52, 57, 61, 64, 69), q, 3.6, g_ * .85, .03, .9); M.add(bassdrum(1.1), q, .46); low(q, .28, 33, 2.8); har((57, 61, 64, 69, 73, 76, 81), q + .02, .16, .04, 3.0); [X.add(ding(hz(m)), q + .02 * i, .028, -.7 + .13 * i) for i, m in enumerate((81, 85, 88, 81, 93, 85, 88, 93, 81, 85, 88))]; X.add(whoof(1.0), q - .02, .12)
seg(492.05, 496.0, 'lull', -31.0, None, major=True, c0=123, a=.8, r=.2)
# ================ morning ================
a, b = st('s_sunup'); seg(496.05, 502.9, 'full', -26.5, 'str', major=True, c0=124, a=.5, r=.35, notes=RISE, lg=.8, auto=[(496, -3), (499.5, 0), (501.2, 2.5), (502.9, 2)]); q = A('m2', 9) + .3; X.add(ropeout(3.6), q - .2, .17); X.add(np.asarray(deep_groan(2.6, 62, 42, 4)), q, .16); [splash_(q + .4 + .5 * i, .14, 1.0, 3 + i, p) for i, p in enumerate((-.6, .5, -.2, .6))]; low(A('m2', 13) - .04, .24, 33, 2.6); [wood(q + .7 * i, .05, 4 + i, 100 + 12 * i, 1.0, -.4 + .4 * i) for i in range(3)]
b = 525.30; [(eng(ENGCH[i], 496.6 + .1 * i, b + .5, .0135, RATE7[i], 1.5, .5, i + 2, 1.2, -.7 + .14 * i), eng(ENGCH[i], b, T_KEY if i == 0 else T_OFF[i - 1], .046 if i else .075, RATE7[i], .9, .10, i + 2, 1.5, -.7 + .14 * i)) for i in range(11)]; X.add(np.asarray(gull24(3, 46)), 504.2, .035, .6); X.add(tick(1800), 505.2, .03, -.3)
pz(52, S0('m4') + .02, .10); a = A('m4', 2) - .15; X.add(whoosh(.16), a, .08, .3); tag_(a + .08, 520, .11, .3); har((57, 61, 64, 69), A('m4', 4) - .02, .15, .05, 2.6); a = st('s_d5')[0]; X.add(cloth_, A('d5', 2) - .4, .05, -.2)
a = st('s_wanted')[0]; seg(a, A('m5', 8) - .1, 'lull', -32.5, None, major=True, c0=128, a=.3, r=.5); X.add(toastpop(), A('m5', 5) - .02, .10, .4); a = A('m5', 11) - .1; X.add(ropeout(1.7)[::-1], a - .1, .09); drone((38, 44, 50), A('m5', 16), st('s_tide')[1], .10, 1.2, .3, 800); X.add(foghorn(1.4, 98.0), 520.9, .045, -.6); tag_(A('m5', 24) - .05, 200, .11, .1); low(A('m5', 28) - .02, .14, 32, 1.8)
[(M.add(norm(harp(hz(m), 2.6, 3)), A('m5', i) - .01, .17), gl(m + 12, A('m5', i), .06), hrm([(0, .25 if m == 64 else 1.0, m)], A('m5', i), .06)) for i, m in ((34, 64), (35, 69))]
# eleven engines are one chord, and they take it apart
X.add(knock(300, .10), T_KEY - .06, .22); X.add(click(700), T_KEY, .24); X.add(power_down(.8, 58), T_KEY, .15); [X.add(tick(2300 - 150 * i), T_KEY + .5 + .33 * i, .03) for i in range(3)]
for i, q in enumerate(T_OFF): X.add(click(800 + 60 * (i % 4)), q, .10, -.6 + .13 * i); X.add(poof(.4), q + .03, .055, -.6 + .13 * i); X.add(power_down(.5, 60 + 9 * i), q, .045, -.6 + .13 * i)
X.add(knock(330, .12), A('m8', 3) - .03, .26); thud(A('m8', 3) - .02, .16, 80); X.add(snore(.9), st('s_dead5')[0] + .3, .040, .1); a = st('s_safe2')[0]; seg(a, st('s_six')[0] - .1, 'lull', -28.0, 'mouth', major=True, c0=135, a=.5, r=.6, lg=.8); X.add(snore(1.0), 543.2, .035, -.2)

# ================ night six ================
a, b = st('s_six')[0], st('s_tender')[0]; seg(a, b - .02, 'uke', -27.5, 'mouth', major=True, c0=136, a=.02, r=.35, lg=.9); [M.add(ins6('glock', (69, 71, 73, 76, 78, 81, 83, 85, 88, 90, 93, 93)[j], .6), q, .075, -.6 + .1 * j) for j, q in enumerate(T_LIT)]; low(A('m9', 11) - .02, .20, 33, 1.6); X.add(crowd(4.6) * adsr(4.6, .5, .8), a + .1, .022); X.add(dishes(.5, 7, 3, .4), a + 1.6, .025, .5)
X.add(pop(700), S0('m10') + .15, .09, -.5); X.add(toastpop(), A('m10', 8) - .02, .20, -.1); X.add(click(1600), A('m10', 8) + .05, .10, -.5)
a = st('s_tender')[0]; seg(a, st('s_moved')[0] + .5, 'tip', -30.0, 'clar', major=True, c0=138, a=.03, r=.4, lg=.7); X.add(toot(196, .8), a + .15, .05, -.4); X.add(motor(3.4, 38, 38, .4) * adsr(3.4, .2, .3), a + .1, .05, .2); X.add(chain(1.0, 5, 16), A('m11', 9) - .1, .13, .2); q = A('m11', 14) + .05; X.add(rub(.5, 120, 900), q - .45, .20, .1); X.add(filt(white(.45), [120, 900], 'band') * adsr(.45, .1, .1), q - .42, .18, .1); splash_(q + .50, .50, 1.4, 8, .2); low(q + .52, .20, 30, 1.8); X.add(chain(.5, 8, 9), q + .1, .12, .2)
for i, q in enumerate((A('m11', 19) - .06, A('m11', 20) - .06)): X.add(ropetight(11 + i), q - .25, .20, .1); wood(q, .07, 5 + i, 130, .8, -.2); good(q + .10, .08, .4)
a = st('s_moved')[0]; bar_((57, 52), A('m11', 24) - .02, .10, .2, .22); X.add(tick(1500), a + 1.55, .05); [X.add(np.asarray(gull24(3, 41 + i)), q, .035, p) for i, (q, p) in enumerate(((a - 5.2, .6), (a - 1.0, -.6)))]
# in, out, and yours
[X.add(knock(f_, .12), A('m12', i) - .02, .20, p) for i, f_, p in ((9, 420, -.4), (10, 380, 0))]; [pz(m, A('m12', i) - .01, .14) for i, m in ((9, 61), (10, 62))]; q = A('m12', 12) - .02; X.add(whoosh(.18), q - .24, .08, .3); X.add(knock(520, .12), q, .22, .3); [X.add(knock(620, .06), q + .32 * i, .05 / i, .3) for i in (1, 2)]; har((45, 52, 57, 61, 64, 69), q + .02, .18, .055, 3.4)
seg(564.9, 571.9, 'lull', -31.0, None, major=True, c0=141, a=.5, r=.6); hrm([(0, .95, 64), (1.0, 2.3, 69)], 570.99, .13, .1); seg(572.0, TOT, 'lull', -31.5, None, major=True, c0=143, a=.05, r=.0); [M.add(norm(harp(hz(m), 2.0, 2)), q, .12, .1 * i) for i, (q, m) in enumerate(zip((573.0, 573.9, 574.75, 575.5), (64, 66, 68, 71)))]

# ---------------- where it has to be quiet ----------------
cut_(M, A('n5j', 14) - .1, A('n5k', 2) - .35, .55, .2, .05); cut_(B, 455.55, 455.95, .25, .2, .03); cut_(B, 536.3, 536.7, 1.0)
if __name__ == '__main__':
    import sys
    k = int(.03 * SR); r_ = np.linspace(1, 0, k)[:, None].astype(np.float32); [m.b.__setitem__(slice(n - k, n), m.b[n - k:n] * r_) for m in (M, X, B)]
    if 'levels' in sys.argv: shot_levels(E, V, M, X, B, .80, 1.0)
    mixdown_long(E, 'L7', V, M, X, B, music=.80)
