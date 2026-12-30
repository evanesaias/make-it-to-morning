"""Sound for Long 11. The film is told by ear, so the sound does what the picture does in the others.
The tune (sound_cave.cave11) is five beats: three knocks and two ticks. On night one it is stone, on night two the cave breathes in it, on night three her tongue is in it. On night four there is no music, only one note that climbs for a minute and a half; it stops right before "Sorry", and nobody mentions it until twelve seconds later.
On night five the waterfall eats everything, also her clicks; when the moon fills his head, everybody plays, for as long as his light lasts. In the morning it is in major.
From T_DARK to d16 the narrator whispers (sound_cave.whispered), also in the whole cold open, because that is night four."""
from sound_cave import *
from sound_more import knocks, laughter, clink, neonhum, big_yawn
import L11 as E
from L11_base import S0, S1, A, Z, CS, TOTAL, T_IN, T_OUT, KNOCKS, TICKS, BONKS, CLICKS, TKSOFT, CHIRPS, T_SPLASH, T_ROAR, T_FLASH, T_LANT, T_DARK, T_STOPWH, T_LOWWH, T_HUM, T_HSTOP, T_FILL, T_FULL, T_FADE, T_GOLD, hum11, CARD, KN
from L11_d import BEAT
TOT = E.TOTAL; n = int(TOT * SR); BT = .40
class PeakMix(LongMix):
    """Everything that comes in is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0):
        x = np.asarray(x, np.float64); m = np.abs(x).max()
        if t < 0: x = x[int(-t * SR):]; t = 0
        super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = LongMix(TOT), PeakMix(TOT), PeakMix(TOT), LongMix(TOT)
NAMES = [f.__name__ for _, f in E.SHOTS]; ST = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; st = lambda name: ST[name]
def rng11(a, b, v, **more): i, j = NAMES.index(a), NAMES.index(b); return {q: more.get(q, v) for q in NAMES[i:j + 1] if more.get(q, v) > 0}
# ---------------- voices ----------------
CAVE_, DARK_, OPEN_ = (1.5, .34, 4200, .13), (1.1, .22, 4600, .09), (.5, .10, 5200, .04)
def voices():
    """Lucy sounds like where she is: a cave, close in the dark, or outside."""
    for o in E.L.values():
        x, sr = sf.read(o.wav); x = resample_poly(x, SR, sr); act = np.abs(x) > .02; r0 = np.sqrt((x[act] ** 2).mean()); x = x / r0 * .15; w = o.who
        if w in ('narrator', 'hush'): x = x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
        if w == 'whisper': x = whispered(x, .70 if o.key == 'title' else .10); x = x / np.sqrt((x[act] ** 2).mean()) * .15      # the question of the channel with more voice: under the drums it was "some warning"
        room = {'narrator': (.5, .09, 4500, .05), 'whisper': (.45, .07, 6500, .045), 'hush': (.7, .13, 4200, .08)}.get(w) or (OPEN_ if o.t0 > CS[6] and o.key not in ('l47', 'l48') else OPEN_ if o.key == 'l18' else DARK_ if (o.t0 < CS[1] or CS[4] <= o.t0 < CS[5] or o.key in ('l47', 'l48')) else CAVE_); g = {'narrator': 1.0, 'whisper': .90, 'hush': 1.05, 'lucy': 1.0}[w]
        if o.key == 'l41': g = 1.12
        x = x * g; pk = np.tanh(x * 1.7) / 1.7 * 1.08; V.add(reverb(pk, *room), o.t0)
# ---------------- beds, by shot ----------------
stream_ = {'a_stream': .55, 'a_big': .16, 'a_rain': .10, 'a_later': .12, 'a_little': .0, **rng11('a_rescue', 'a_nights', .07, a_butter=.0, a_mexico=.0, a_days=.0, a_all=.0, a_shine=.03), 'b_pool': .10, 'b_fish': .14, 'b_why': .12, 'b_up': .22, 'c_first': .25, 'd_boots': .20, 'd_noup': .12, 'd_stop': .10}
flood_ = {'a_roar': 1.0, 'a_little': .62, 'a_door': .46, 'a_flash': .0, 'a_tick': .07}
rain_ = {'a_outside': 1.0, 'a_up': .16, 'b_low': .40, 'c_first': .16}
eve_ = {'a_walk': .5, 'a_hole': .4, 'a_gas': .45, 'a_wait': .55, 'a_notgood': .5}
gas_ = {'a_gas': .5}
falls_ = {'e_fall': 1.0, 'e_nothing': 1.0, 'e_cant': .95, 'e_me': .90, 'e_see': .55, 'e_roof': .34, 'e_moon': .16, 'e_get': .26, 'e_fill': .26, 'e_hand': .26, 'e_go': .55, 'e_minute': .52, 'e_turn': .10}
morn_ = {**rng11('m_guy', 'm_where', .5)}
def lay(levels, src, g, chunk=20.0, xf=.4):
    """A bed that follows the shots. src(seconds, seed) -> samples; only made where somebody hears it."""
    c = by_shot(E, levels).astype(np.float32); on = np.nonzero(c > 1e-4)[0]; t0, t1 = on[0] / SR, on[-1] / SR; a = t0; k = 0
    while a < t1:
        i, j = int(a * SR), min(n, int((a + chunk) * SR) + int(xf * SR))
        if c[i:j].max() > 1e-4:
            y = np.asarray(src((j - i) / SR + .02, k)); y = np.stack([y, np.roll(y, 211)], 1) if y.ndim == 1 else y; y = y[:j - i].astype(np.float32); y = y / (np.sqrt((y ** 2).mean()) + 1e-9) * .10; m = len(y); e = np.ones(m, np.float32); q = max(1, min(int(xf * SR), m // 2)); e[:q] = np.linspace(0, 1, q) if k else 1; e[-q:] *= np.linspace(1, 0, q) if j < n else 1; B.b[i:i + m] += y * (c[i:i + m] * e * g)[:, None]
        a += chunk; k += 1
def air(g=.0022, chunk=24.0):
    """Never quite nothing between two phrases: that sounds like a fault."""
    a = 0.0; k = 0
    while a < TOT:
        i, j = int(a * SR), min(n, int((a + chunk + 1.0) * SR)); y = np.stack([filt(np.random.default_rng(500 + k * 2 + q).normal(0, 1, j - i), [70, 620], 'band') for q in (0, 1)], 1); y = y / y.std(); e = np.clip(np.arange(j - i) / SR, 0, 1) if k else np.ones(j - i); e = e * (np.clip((j - i - np.arange(j - i)) / SR, 0, 1) if j < n else 1); B.b[i:j] += (y * (g * np.sqrt(e))[:, None]).astype(np.float32); a += chunk; k += 1
def beds(): air(); lay(stream_, stream11, .16); lay(flood_, lambda d, k: flood(d, 4 + k), .36); lay(rain_, lambda d, k: rainfall(d, 21 + k), .24); lay(eve_, lambda d, k: crickets(d, 4 + k), .035); lay(gas_, lambda d, k: neonhum(d, False, 120.0, 2 + k), .035); lay(falls_, falls11s, .46); lay(morn_, lambda d, k: polewind(d, k), .05)
import hashlib, os
_key = hashlib.sha1(repr((E.STARTS, NAMES, stream_, flood_, rain_, eve_, gas_, falls_, morn_, 3)).encode()).hexdigest()[:12]; _bf = f'audio/L11/_bed_{_key}.npy'      # the beds take a minute, so they are kept
if os.path.exists(_bf): B.b[:] = np.load(_bf)
else: beds(); np.save(_bf, B.b)
# ---------------- small sounds ----------------
def en(y, a=.02, r=.3):
    """Fade in and out, one channel or two."""
    y = np.asarray(y, np.float64); k = np.arange(len(y)) / SR; e = np.clip(k / a, 0, 1) * np.clip((len(y) / SR - k) / r, 0, 1); return y * (e if y.ndim == 1 else e[:, None])
def thud(t, g=.5, f=60, pan=0): X.add(thump(f), t, g, pan); X.add(filt(white(.12), [150, 1200], 'band') * decay(.12, .03), t, g * .5, pan)
def tag_(t, f=420, g=.10, pan=0): X.add(pop(f), t, g, pan); X.add(filt(white(.05), [300, 2200], 'band') * decay(.05, .012), t + .02, g * .7, pan)
def good(t, g=.07, pan=.2): X.add(ding(1760), t, g, pan); X.add(pop(600), t, g * 1.5, pan)
def bad_(t, g=.09, pan=0): [M.add(reverb(bassoon(hz(m), .20), .8, .2, 4000, .2), t + .15 * i, g, pan) for i, m in enumerate((55, 50))]
def paper_(t, g=.20, pan=.2, d=.26): X.add(filt(white(d), [900, 6500], 'band') * adsr(d, .06, d * .6) * (.6 + .4 * np.sin(2 * np.pi * 17 * T(d))), t, g, pan)
def pen_(t, d=.2, g=.05, pan=.1, s=1): X.add(pencil10s(d, s, 0.0), t, g, pan)
def low(t, g=.30, m=33, d=1.6): M.add(np.tanh(filt(tone(hz(m), d, (1, .7, .5, .3, .2)), 300) * 1.4) * decay(d, d * .33, .006), t, g); X.add(boom(d, hz(m) * .95), t, g * .7)
def vl(ms, t, d=1.6, g=.12, a=.05, br=.5, trem=0.0): M.add(strings(list(ms), d, 3, br, trem, att=a), t, g)
def gl(m, t, g=.10, pan=.2, d=2.2): M.add(reverb(glass(hz(m), d), 2.4, .8, 5200, .6, 23), t, g, pan)
def har(ms, t, g=.12, gap=.05, d=2.4): [M.add(reverb(norm(harp(hz(m), d, i + 1)), 2.0, .6, 4200, .5, 19), t + i * gap, g / (1 + .2 * (len(ms) - 1)), -.15 + .3 * i / max(1, len(ms) - 1)) for i, m in enumerate(ms)]
def bsn_(ms, t, g=.10, d=.22, gap=.17): [M.add(reverb(bassoon(hz(m), d), .8, .2, 4000, .2), t + gap * i, g) for i, m in enumerate(ms)]
def st_(ms, t, g=.14, gap=.20, wet=.45, pan=0.0): [M.add(in_cave(stone11(m, 1.2), wet, d=2.2, tau=.6, lo=3600), t + gap * i, g, pan) for i, m in enumerate(ms) if m is not None]
def kal_(ms, t, g=.12, gap=.22, wet=.5, pan=0.0): [M.add(reverb(p9(kal(hz(m), 1.6)), 2.0, .6, 5200, wet, 29), t + gap * i, g, pan) for i, m in enumerate(ms)]
def drone(ms, t0, t1, g=.10, a=.8, r=.8, cut=700): d = t1 - t0; M.add(pad([hz(m) for m in ms], d, min(a, d * .45), min(r, d * .45), cut, .005), t0, g * 1.5)
def steps(ts, g=.09, pan=0, wet=.35): [X.add(in_cave(footfall(np.random.default_rng(i + 5), .9), wet, d=1.6, tau=.4, lo=3000), q, g * (.85 + .15 * (i % 2)), pan) for i, q in enumerate(ts)]
def steps_out(ts, g=.08, pan=0): [X.add(footfall(np.random.default_rng(i + 5), .9), q, g * (.85 + .15 * (i % 2)), pan) for i, q in enumerate(ts)]
def knock3(ts, g=.42, pan=0.0, far=0.0, tail=0.0): [X.add(knock11(i, far=far, tail=tail), q, g * (1.0, .8, .95)[i % 3], pan) for i, q in enumerate(ts)]
def tk_(t, g=.22, pan=0.0, size=1.0, wet=.30, i=0): X.add(tk11s(i, wet, size), t, g, pan)
def tap_(t, g=.20, pan=0.0, wet=.35, i=0): X.add(tap11(i, wet), t, g, pan)
def music(x, t0, length, db, auto=None, a=.02, r=.30):
    """db: how loud it is on average, in the finished mix, while it plays. auto: [(second of the film, more or less dB)]."""
    x = np.asarray(x, np.float32); x = x if x.ndim == 2 else np.stack([x, x], 1); m = max(1, int(length * SR)); q = np.sqrt((x[:m] ** 2).mean()) + 1e-9; k = np.arange(len(x)) / SR; e = np.clip(k / a, 0, 1)
    if auto: e = e * 10 ** (np.interp(t0 + k, [p for p, _ in auto], [v for _, v in auto]) / 20)
    if r and len(x) > int((length + r) * SR): e = e * np.clip((length + r - k) / r, 0, 1)
    LongMix.add(M, x * e[:, None].astype(np.float32), t0, 10 ** (db / 20) / .80 * 1.21 / q)
def seg(t0, t1, db=-29.0, start=0.0, beat=BT, parts=('stone', 'bass', 'stick'), major=False, a=.02, r=.5, auto=None, treat=None, **k):
    """The tune from t0 to t1; beat `start` is at t0."""
    x = cave11(start, start + (t1 - t0) / beat, beat, parts, major, **k); x = treat(x) if treat else x; music(x, t0, t1 - t0, db, auto, a, r)
def wh(t0, t1, high=True, g=.10, a=.5, r=.4, seed=1, pan=0.0): d = t1 - t0; X.add(en(whistle11(d, 740.0 if high else 185.0, 3 if d < 6 else seed, low=0 if high else 1.0, steady=1.0 if d > 12 else 0.0), a, r), t0, g, pan)
def heart(k, t0, t1, g, pan=0.0):
    q = S0('d2') + math.ceil((t0 - S0('d2')) / BEAT[k]) * BEAT[k]; i = 0
    while q < t1: X.add(heartbeat(1.12 if k == 0 else .92, 1 + i % 3, top=.22), q, g, pan); q += BEAT[k]; i += 1
KIT1, KIT2, KIT3 = ('stone', 'bass', 'stick', 'knock'), ('stone', 'bass', 'stick', 'breath'), ('stone', 'bass', 'stick', 'breath', 'tk')
ALL5 = ('str', 'stone', 'pads', 'harp', 'bass', 'glass', 'drum', 'tk'); MORN = ('mar', 'flutetune', 'strum', 'upr', 'shake', 'glock'); BIG = MORN + ('claps', 'drum', 'pads')
if __name__ == '__main__' or 'E' in globals(): voices()
# ================ the cold open: night four ================
u4 = (lambda t: 7.5 + .20 * t); M.add(en(cavehum(0.0, S0('title') - .10, u4, seed=9), .35, .05), .0, .105); q = .12
while q < S0('title') - .3: X.add(heartbeat(1.12, 1, top=.22), q, .11 if q < 3 else .07); q += BEAT[0]
q = A('h1', 3) - .06; X.add(reverse_swell(tone(hz(62), .5, (1, .4)), .5, .2), q - .5, .03)
q0, q1 = A('h2', 9) + .10, A('h2', 13); [X.add(lampclick(3 + i), q0 + .13 * i, .06, -.4 + .4 * i) for i in range(3)]; [X.add(lampclick(8 + i), q, .10, p) for i, (q, p) in enumerate(((q1 + .05, -.4), (q1 + .42, 0)))]; X.add(poof(.35), q1 + .42, .05); X.add(power_down(.8, 210), A('h2', 16) + .1, .09, .3)
low(S0('h3') - .05, .16, 38, 1.4); tag_(A('h4', 5) - .05, 380, .07, .3); bsn_((58, 57), A('h4', 10) - .10, .07, .20, .20)
q = S0('title') - .16; X.add(reverse_swell(np.asarray(strings((50, 57, 62, 65), 1.0, 3))[:, 0], .7, .3), q - .7, .10); X.add(boom(2.0, 49), q, .34); q2 = S1('title') + .03; st_((62, 62, 62), q2, .22, .17); st_((65, 69), q2 + .51, .22, .17); [tap_(q2 + .51 + .17 * i, .14, .4 - .8 * i, i=i) for i in (0, 1)]; vl((38, 50, 57, 62, 65), q2, 1.1, .11, .10); har((50, 57, 62, 65, 69), q2 + .68, .10, .03, 1.6)
# ================ night one: it knocks ================
knock3(KNOCKS[:3], .40, 0, 0, .10); X.add(boom(1.6, 55), KNOCKS[0], .10)
a, b = st('a_walk'); har((62, 69, 74, 77), a + .15, .07, .18); steps_out([a + .25 + .45 * i for i in range(4)], .06, -.2); knock3(KNOCKS[3:6], .40, .25, .12, .06)
seg(S0('a2') - .05, st('a_gas')[0], -30.0, 0, .40, KIT1, a=.05); [knock3([A('a2', 9) + .30 + .13 * i for i in range(3)], .12, .4)]; [X.add(mouthwhistle(1500 + 120 * i, .12, i) if 'mouthwhistle' in globals() else pop(1500), A('a2', 5) + .28 + .15 * i, .05, -.4) for i in range(3)]
a, b = st('a_gas'); steps_out([a + .1 + .17 * i for i in range(8)], .09, -.3); X.add(brakes(.3), a + 1.32, .04, -.2); q = A('a3', 14) - .1; [X.add(dtmf(*p, .07), A('a3', 13) - .25 + .11 * i, .035, .2) for i, p in enumerate(((770, 1477), (697, 1209), (697, 1209)))]; tag_(q, 520, .08, -.2)
seg(a, st('a_notgood')[0], -31.0, 0, .385, ('stone', 'bass', 'stick'), auto=[(a, 0), (st('a_wait')[0], -1), (st('a_notgood')[0], -4)]); good(A('a3', 25) - .1, .06)
a, b = st('a_notgood'); [X.add(tick(1500), a + .15 + .35 * i, .03) for i in range(4)]; X.add(whoosh(.3), a + (b - a) * .70, .08, .3); X.add(boing(210, .3), a + (b - a) * .70, .04, .1); steps_out([a + (b - a) * .72 + .14 * i for i in range(5)], .08, .4)
a = st('a_rules')[0]; e_ = st('a_low')[0]; seg(a, e_, -31.0, 20, .40, ('stone', 'bass'), auto=[(a, 0), (st('a_count')[0], 0), (e_, -3)]); [tag_(A('a4', i) - .08, 400 + 50 * k, .08, -.3) for k, i in enumerate((8, 11, 14))]
X.add(click(1700), A('a4', 21) - .1, .09, -.4); X.add(lampclick(4), A('a4', 25) - .1, .10); X.add(shimmer([hz(m) for m in (77, 81, 84)], .06, 1.0), A('a4', 30) - .12, .035, .4); bad_(A('a4', 31) - .02, .06, .1); bad_(A('a4', 32) + .10, .05, .1); good(A('a4', 35) - .10, .08); bsn_((62, 65, 69), S1('a4') + .02, .06, .12, .10)
a, b = st('a_low'); [X.add(in_cave(cloth(.22, i), .4, d=1.2, tau=.3), a + .2 + .36 * i, .07, -.2 + .1 * i) for i in range(8)]; [X.add(cavedrip(1100 + 90 * i, seed=i + 1), a + .6 + 1.1 * i, .05, .5 - .5 * i) for i in range(3)]
a, b = st('a_stream'); [X.add(in_cave(plopp(300 + 40 * i), .4, d=1.4, tau=.4), a + .28 + .60 * i, .08, -.2 + .2 * i) for i in range(3)]
a, b = st('a_big'); steps([a + .15 + .45 * i for i in range(9)], .07, 0, .9); low(A('a5', 16) + .6, .14, 38, 3.0); vl((50, 57, 62), a + 1.0, 2.6, .05, 1.0, .4); [X.add(cavedrip(800 + 130 * i, wet=.8, seed=5 + i), a + 1.2 + 1.3 * i, .05, -.6 + 1.2 * i) for i in range(2)]
a, b = st('a_rain'); q = A('a6', 6) - .1; X.add(cavedrip(1190, seed=9), q + .3, .06, .3); a, b = st('a_outside'); q = A('a6', 12) - .05; X.add(pop(620), q, .06, .3); a, b = st('a_later'); X.add(en(rumble(3.0), 1.0, .05)[:int((b - a) * SR)] if 'rumble' in globals() else boom(2, 40), a, .26); [X.add(tick(1700 - 100 * i), b - .55 + .09 * i, .03, .5) for i in range(5)]
X.add(reverse_swell(filt(white(1.2), [80, 900], 'band'), 1.0, .4), T_ROAR - 1.0, .14); X.add(en(bigsplash_(2.6) if 'bigsplash_' in globals() else plunge(1.5), .01, .3), T_ROAR, .30); X.add(boom(2.4, 40), T_ROAR, .40); low(T_ROAR, .22, 33, 2.4)
a, b = st('a_little'); X.add(squeak(.25, 700), a + .3, .03, .3); a, b = st('a_door'); vl((50, 53, 57), a + .4, 4.4, .045, 1.4, .5, .5); q = A('a7', 20); low(q - .02, .22, 36, 1.6); bad_(q, .06, -.4)
X.add(plunge(1.5, 2), T_FLASH, .26); X.add(en(underwater(bubbling(2.4, 34, 240, 900, 5)), .1, .6), T_FLASH + .15, .22); [X.add(filt(buzz(), 1400), T_FLASH + .32 + .08 * i, .04) for i in range(3)]; X.add(power_down(.5, 160), T_FLASH + .52, .08)
# ================ Lucy ================
for i, a in enumerate(TICKS[:3]): tap_(a, .26, .75 - .25 * i, .7, i)
a, b = st('a_rescue'); vl((57, 60, 63), a - .5, .5, .05, .3, .6, .6); X.add(whoosh(.2), a + .02, .05, .4); [tap_(a + .25 + .45 * i, .10, .4, .5, i + 4) for i in range(5)]
seg(st('a_dont')[0], BONKS[0] - .02, -30.0, 10, .36, ('stone', 'bass', 'stick', 'knock'), r=.03); X.add(pop(500), A('a8', 8), .07, -.2); X.add(pop(640), S0('l3'), .07, .2); steps([S0('a9') + .30 * i for i in range(7)], .10, -.1, .3)
def bonk(t, k=0, g=.52): X.add(bonk11(k), t, g, .05); X.add(boing(150, .55), t + .02, .07); [X.add(ping_, t + .28 + .13 * i, .028, .3 * (-1) ** i) for i, ping_ in enumerate([triangle(.5, 3600 + 300 * j) if 'triangle' in globals() else ding(2600 + 200 * j) for j in range(4)])]
bonk(BONKS[0]); a, b = st('a_ooh'); [X.add(chirps(40 + i, 3400, 2), a + .15 + .5 * i, .03, .4 * (-1) ** i) for i in range(3)]
a, b = st('a_shine'); [(tag_(A('a10', i) - .06, 460 + 60 * k, .08, p)) for k, (i, p) in enumerate(((4, -.4), (6, .4), (9, -.4)))]; seg(a, b, -31.0, 0, .36, ('mar', 'bass', 'shake'), True); a, b = st('a_okay'); [X.add(pop(900 + 30 * i), a + .75 + .10 * i, .030, -.1) for i in range(7)]; bsn_((57, 56), S1('l5') + .1, .05, .2, .2)
a, b = st('a_lucy'); seg(a, st('a_lamp')[0], -29.5, 0, .40, ('stone', 'bass', 'stick', 'shake')); har((62, 66, 69, 74, 78), A('a11', 2) - .1, .10, .04); [tag_(A('a11', i) - .1, 420 + 50 * k, .08, -.3 + .6 * (k % 2)) for k, i in enumerate((6, 8, 10, 13))]; q = st('a_prepared')[0]; [X.add(p_, q + .15 + .16 * i, .07, .3) for i, p_ in enumerate((clunk(180, .2), cloth(.2), clunk(240, .2)))]
a, b = st('a_lamp'); drone((38, 45), a, st('a_say')[1], .055, .8, .8); X.add(lampclick(6), A('a12', 6) - .1, .09); X.add(click(1100), A('a12', 6) + .22, .05); tag_(A('a12', 6) - .05, 300, .09); a, b = st('a_mud'); [X.add(squeak(.12, 620 + 80 * (i % 2)), A('a12', 15) - .1 + .29 * i, .026, .3 * (-1) ** i) for i in range(6)]
a, b = st('a_say'); vl((50, 57, 60, 65), a + .2, 2.6, .045, .7, .4); X.add(squeak(.18, 480), a + 1.2, .035, .3)
a, b = st('a_upto'); q = A('a13', 6); seg(a, b, -30.0, 0, .34, ('stone', 'bass', 'knock', 'drum'), auto=[(a, -4), (q, 0), (A('a13', 12), -1), (A('a13', 13), -9), (Z('a13', 14) + .08, -9), (Z('a13', 14) + .3, 0)]); vl((50, 57, 62, 66), q + .1, 1.7, .05, .4, .6); tag_(A('a13', 9) - .06, 520, .08, -.3)
a, b = st('a_look'); vl((50, 57, 62), a, 3.2, .035, .8, .3); a, b = st('a_butter'); seg(a, b, -26.5, 0, .36, MORN, True, a=.01, r=.25); X.add(sizzle(2.0), a + .1, .035); X.add(whoosh(.3), a - .05, .06); a, b = st('a_like'); kal_((74, 78, 81), A('l7', 1) - .05, .08, .20)
a = st('a_up')[0]; e_ = st('a_mexico')[0]; seg(a, e_, -30.0, 0, .42, ('stone', 'bass', 'stick', 'harp'), auto=[(a, 0), (st('a_rulesl')[0], 0), (e_, -3)]); [tag_(A('a15', i) - .08, 400 + 70 * k, .09, -.4) for k, i in enumerate((9, 13, 17))]; [X.add(plip(500 + 60 * i), a + .5 + .3 * i, .04, -.3) for i in range(4)]
a = st('a_mexico')[0]; e_ = st('a_all')[0]; seg(a, e_, -31.0, 0, .46, ('kal', 'pads', 'bass'), auto=[(a, 0), (e_, 0)]); tag_(A('a16', 8) - .1, 400, .07); [tag_(A('a16', 9) - .05 + .05 * i, 480 + 40 * i, .05, .2) for i in range(3)]; q = A('a16', 21) - .1; [st_((62 + 2 * i,), q + (i + .5) * (A('a16', 25) + .30 - q) / 5, .10, wet=.3) for i in range(5)]
a, b = st('a_all'); seg(a, b, -26.0, 0, .33, BIG, True, r=.4); X.add(shouting('L11', 1.4, 5, n=12) if False else crowd(1.4), a + .3, .05); a, b = st('a_nights'); low(S0('l8') + 1.1, .12, 38, 2.0); st_((62, 62, 62, 65, 60), S1('l8') + .10, .11, .17)
# ================ night two: it breathes ================
cs = CS[2]; wh(cs + .05, T_STOPWH + .02, True, .034, 1.0, .10, 3); wh(cs, st('b_cave')[0] + .1, True, .085, .5, .5, 4, -.2); X.add(en(blow(1.6, 5, 200, 2600, .8) if 'blow' in globals() else whoosh(1.5), .3, .5), cs, .06); st_((62, 62, 62), cs + .5, .08, KN)
a, b = st('b_breath'); drone((38, 44), a, st('b_cave')[0], .10, 1.0, .1); a, b = st('b_big'); X.add(en(filt(white(b - a + .2), [90, 480], 'band'), 2.2, .12), a, .15); vl((50, 56, 62), a + 1.2, b - a - 1.2, .06, 1.4, .5, .7); X.add(boom(2.0, 38), a + .1, .22); a, b = st('b_cave'); X.add(clunk(300, .2), a + .1, .05); bsn_((62, 58, 55), S0('l9') + .05, .045, .16, .16); X.add(gulps(2), a + .02, .04)
a = st('b_in')[0]; seg(a, st('b_high')[0], -31.0, 0, .42, KIT2 + ('harp',), auto=[(a, 0), (st('b_out')[0], 0)]); tag_(A('b3', 6) - .1, 520, .08, .2); tag_(A('b3', 14) - .1, 340, .08, .2); X.add(thunder(2.2, 726, .3, .5), st('b_out')[0] + 1.0, .10, -.4)
wh(T_IN, A('b3', 20) - .04, True, .20, .10, .12, 7); wh(T_OUT, st('b_low')[1] - .02, False, .34, .12, .22, 8)
a, b = st('b_lantern'); [X.add(crackle(.12), T_LANT - .60 + .13 * i, .05) for i in range(4)]; X.add(poof(.5), T_LANT, .14); X.add(lampclick(9), T_LANT + .01, .06); seg(a, T_LANT - .05, -32.0, 20, .42, ('stone', 'bass', 'breath'), r=.05, auto=[(a, 0), (T_LANT, -8)]); low(T_LANT + .04, .14, 33, 1.4)
a, b = st('b_fine'); q = A('b4', 8) - .1; kal_((74, 78, 81, 86), q, .09, .09); X.add(shimmer([hz(m) for m in (77, 81, 84)], .06, 1.0), q, .025)
a, b = st('b_moon'); T_ = A('b5', 16) + .05; seg(a, T_, -30.0, 0, .44, ('kal', 'harp', 'pads', 'glass'), True, r=.06, auto=[(a, 0), (A('b5', 4), 0), (A('b5', 5) - .04, -9), (Z('b5', 5) + .10, -9), (Z('b5', 5) + .35, 0)]); [gl(86 - 2 * (i % 3), a + 2.2 + .55 * i, .03, .3 * (-1) ** i) for i in range(4)]; thud(T_ + .24, .52, 44); X.add(boom(1.8, 40), T_ + .24, .30); X.add(clunk(120, .5), T_ + .24, .12); vl((50, 53, 56), T_ + .4, 1.4, .05, .3, .5, .4)
a, b = st('b_less'); [(kal_((81 - 2 * i,), A('b5', 22) - .05 + .34 * i, .10 - .01 * i)) for i in range(5)]; a, b = st('b_ask'); vl((57, 62), a, 1.3, .03, .4, .3); a, b = st('b_pool'); q = A('b6', 7) - .30; X.add(cavedrip(920, wet=.7, seed=3), q, .24); [gl(m, q + .1 + .2 * i, .05, .2) for i, m in enumerate((74, 73))]; drone((38, 45), a, b, .05)
a, b = st('b_never'); q = A('b6', 13) - .05; tag_(q, 520, .10, -.3); bsn_((62, 61, 60), S1('b6') + .02, .05, .13, .12); a = st('b_fish')[0]; e_ = st('b_today')[0]; seg(a, e_, -31.5, 0, .38, ('mar', 'bass', 'breath'), auto=[(a, 0), (A('b7', 8) - .1, 0), (A('b7', 8), -7), (Z('b7', 10) + .05, -7), (Z('b7', 10) + .3, 0), (S0('l11') - .1, 0), (S0('l11'), -5)]); [X.add(plip(700 + 90 * (i % 4)), a + .5 + .42 * i, .035, .4 - .1 * i) for i in range(9)]
q = A('l11', 7) - .12; X.add(boing(260, .3), q, .06, -.2); X.add(woodblock(520), q, .10, -.2)
a, b = st('b_home'); q = A('b8', 11) - .05; seg(a, b, -30.0, 0, .52, ('kal', 'harp', 'pads'), True, auto=[(a, -3), (q, 0)]); steps_out([a + .2 + .5 * i for i in range(7)], .05, -.2); X.add(lampclick(4), q, .10, .2); gl(86, q + .03, .06, .2); a, b = st('b_goon'); vl((57, 62, 66), a, 1.2, .035, .4, .3)
q = T_STOPWH; X.add(tick(900), q + .02, .02); X.add(cavedrip(700, wet=.9, seed=7), q + 1.0, .05, .5); wh(T_LOWWH, S1('l14') + .6, False, .075, .5, .8, 11); a, b = st('b_low2'); wh(T_LOWWH, b, False, .30, .25, .5, 12); X.add(en(filt(white(2.2), [60, 420], 'band'), .25, .9), T_LOWWH, .20); X.add(boom(2.2, 36), T_LOWWH, .30); drone((33, 39), T_LOWWH, st('b_up')[1], .10, .6, .5)
a, b = st('b_up'); [X.add(in_cave(plopp(240 + 20 * i), .4), a + .3 + .5 * i, .06, .6) for i in range(5)]; tap_(A('l14', 1) - .1, .12, .2); st_((57, 57, 57, 60, 62), A('l14', 4) - .1, .12, .16)
# ================ night three: tk ================
tk_(CS[3] + .35, .34, -.3, 1.0, .5, 1); tk_(CS[3] + .75, .34, .3, 1.0, .5, 2); a = st('c_first')[0]; seg(a, BONKS[1] - .02, -30.0, 0, .40, KIT3, r=.03, auto=[(a, 0), (st('c_lead')[0], 0), (S0('l15') - .1, -2)]); a, b = st('c_lead'); steps([a + .2 + .45 * i for i in range(12)], .08, .1); [tap_(a + .42 + .90 * i, .10, -.3, .4, i) for i in range(5)]
bonk(BONKS[1], 1); X.add(plunge(1.2, 4), T_SPLASH, .30, .1); X.add(in_cave(plopp(260), .5), T_SPLASH, .22, .1)
for i, a in enumerate(TKSOFT): tk_(a, .13, .15 * (-1) ** i, .8, .45, i + 5)
for i, a in enumerate(CLICKS[:2]): tk_(a, .34, .0, 1.2, .55, i + 1)
a, b = st('c_nervous'); [X.add(pat_, a + .35 + .35 * i, .07, .2) for i, pat_ in enumerate([under(thump(120), 900)] * 4)]; bsn_((60, 59, 57), A('c2', 12) - .05, .06, .16, .16); a, b = st('c_food'); X.add(in_cave(plip(900), .5), a + 1.33, .08, .1); X.add(clunk(260, .25), a + .3, .06, .1); X.add(in_cave(clunk(330, .22), .5), A('c3', 4) + .42, .06, .1); X.add(in_cave(clunk(410, .15), .5), A('c3', 4) + .58, .03, .1); vl((50, 53, 57), a + .1, 1.4, .035, .3, .4); q = A('c3', 10) - .1; X.add(growl(1.0, 44, 60, .35, 4), q, .11, -.2)
for k, (nm, i, ms) in enumerate((('c_popcorn', 14, (74, 77)), ('c_bacon', 16, (76, 79)), ('c_straws', 19, (77, 81)))): a, b = st(nm); q = A('c3', i) - .06; tag_(q, 460 + 60 * k, .10); st_(ms, q, .13, .10, .3); X.add(whoosh(.18), a - .04, .05, .4 * (-1) ** k)
[X.add(pop(900 + 200 * (i % 3)), st('c_popcorn')[0] + .1 + .09 * i, .03, .6 * math.sin(i)) for i in range(8)]; X.add(sizzle(.9), st('c_bacon')[0], .05)
a, b = st('c_rock'); q = A('c3', 26) - .02; X.add(clink(1500, 3), q, .22); X.add(clunk(420, .3), q, .30); X.add(boing(190, .5), q + .05, .05); X.add(plip(1700), q + .75, .05, .5); seg(a, q - .05, -32.0, 0, .40, ('stone', 'bass', 'tk'), r=.03)
a = st('c_milk')[0]; e_ = st('c_wasnt')[0]; seg(a, e_ + .1, -31.5, 0, .50, ('stone', 'breath', 'bass', 'tk'), r=.05); tag_(A('c4', 8) - .1, 520, .06, .1); tag_(A('c4', 14) - .06, 420, .10, .2); [X.add(in_cave(plopp(200 + 20 * i), .4), a + 1.0 + 1.2 * i, .05, .5) for i in range(3)]; bsn_((58, 57, 50), A('c4', 18) + .05, .07, .18, .17)
a, b = st('c_pretty'); drone((38, 45, 50), a, st('c_hold')[1], .05, 1.0, .6); steps((a + .2, a + .7), .06, 0, .8); [X.add(cavedrip(1300 + 200 * i, wet=.9, seed=20 + i), a + .9 + 1.1 * i, .035, .6 * (-1) ** i) for i in range(3)]; a, b = st('c_hold'); q = Z('c5', 9) + .25; [gl((86, 88, 90, 93, 95)[i % 5], q + .10 * i, .035 + .006 * i, .7 * (-1) ** i, 1.6) for i in range(6)]
a, b = st('c_million'); X.add(np.asarray(grain11((74, 78, 81, 85, 86, 90), 3.4, 150, 3, .7)), a - .02, .24); X.add(reverse_swell(np.asarray(grain11((74, 78, 81), 1.0, 40, 5))[:, 0], .6, .3), a - .60, .10); vl((38, 50, 57, 62, 66, 69), a, 4.4, .14, .5, .8); low(a, .20, 38, 3.2); seg(a + .02, st('c_snow')[0], -26.0, 0, .52, ('kal', 'harp', 'glass', 'pads'), True, r=1.0, auto=[(a, -2), (S0('c5') + 3.6, 0), (st('c_moons')[0], 1.0), (st('c_snow')[0], 0)])
a, b = st('c_moons'); [gl((81, 85, 86, 88, 90, 93, 86, 90, 93)[i], A('c5', 19) - .25 + .11 * i, .05, .6 * math.sin(i * 2)) for i in range(9)]; a, b = st('c_snow'); vl((62, 66, 69, 73, 78), a, b - a + .1, .075, .3, .4); [gl(m, a + .3 + .9 * i, .045, .5 * (-1) ** i, 3.0) for i, m in enumerate((90, 93, 86, 97))]; X.add(np.asarray(grain11((86, 90, 93), 3.0, 34, 8, 1.2)), a, .05)
a, b = st('c_out'); vl((57, 62, 66), a, T_DARK - a, .06, .2, .4, .6); X.add(rewind(np.asarray(grain11((74, 78, 81, 86), 1.2, 60, 9))[:, 0], .8, 2.0), T_DARK - .78, .13); X.add(power_down(1.1, 240), T_DARK - .05, .12); X.add(boom(2.6, 34), T_DARK, .34); [X.add(pop(260), q, .012) for q in (T_DARK + .42, T_DARK + .62)]
drone((26, 38, 44), T_DARK + .9, CS[4] - .25, .040, 2.0, 1.2); a, b = st('c_last'); X.add(boom(2.0, 33), a + .1, .10); a = st('c_happy')[0]; kal_((74, 77, 74, 72, 69), a + .15, .035, .30, 1.0); a, b = st('c_ever'); [X.add(pop(900 + 30 * i), A('c9', 17) + .4 + .16 * i, .024, .3) for i in range(8)]
# ================ night four: one note ================
cs = CS[4]; X.add(boom(3.0, 31), cs + .02, .16); a, b = st('d_eyes'); [X.add(pop(240), q, .016) for q in (A('d1', 5) - .25, A('d1', 8) - .05)]; q = A('d1', 9) - .12; tag_(q, 380, .06, -.4); tag_(q + .16, 380, .06, .4)
heart(0, S0('d2') - .02, st('d_hum')[0] + 1.2, .24, -.25); heart(1, A('d2', 9) - .1, st('d_hum')[0] + 1.8, .24, .25); heart(0, st('d_cant')[0] - .5, st('d_yep')[1], .06, -.25)
H_ = np.asarray(en(cavehum(T_HUM, T_HSTOP, hum11), 1.6, .012), np.float32); k_ = np.arange(len(H_)) / SR + T_HUM; H_ *= np.interp(k_, [T_HUM, T_HUM + 3.5, S0('l19') - .1, S0('d5'), S0('l21'), S0('d8'), S0('l24'), S0('d12'), S0('l31'), S0('l33'), S0('l34'), T_HSTOP - 2.0, T_HSTOP], [.5, 1.0, .72, .80, .60, .62, .58, .62, .64, .55, .80, 1.12, 1.25])[:, None].astype(np.float32); M.add(H_, T_HUM, .200); del H_
def fillb(d, h0, h1, seed=1):
    """A bottle under a tap: the note goes up with the water."""
    n_ = int(d * SR); r = np.random.default_rng(seed); f = np.linspace(h0, h1, n_); f = 170 * 2 ** (f / 12); ph = 2 * np.pi * np.cumsum(f) / SR; z = lambda v: v / (v.std() + 1e-9); y = z(filt(r.normal(0, 1, n_), 14) * np.cos(ph) + filt(r.normal(0, 1, n_), 14) * np.sin(ph)) + .5 * z(filt(r.normal(0, 1, n_), 24) * np.cos(3 * ph) + filt(r.normal(0, 1, n_), 24) * np.sin(3 * ph)); g = z(two11(riverrun(d + .1, seed=30 + seed, near=1.0, dens=80.0, lo=400.0, hi=1800.0))[:n_]); return .8 * y[:, None] + .8 * g
a, b = st('d_fill'); q = A('l19', 4) - .1; X.add(en(fillb(S0('l20') - .28 - q, 0, 17), .1, .22), q, .085, .3); a, b = st('d_inside'); q = A('l20', 1) - .1; X.add(pop(420), q, .05); X.add(pop(520), q + .1, .05); low(A('l20', 4), .14, 36, 1.6)
a, b = st('d_boots'); [X.add(in_cave(plopp(230 + 30 * i), .4), a + .25 + .5 * i, .07, .4 * (-1) ** i) for i in range(3)]; a, b = st('d_yep'); q = S0('l23') + .42; X.add(squeak(.16, 520), q - .15, .035); X.add(clunk(520, .15), q + .12, .06); gl(74, q + .15, .05); gl(81, q + .55, .035)
for i, (w, m) in enumerate(((0, 62), (2, 62), (4, 62))): q = A('d8', w) - .06; X.add(whoosh(.16), q - .10, .07); low(q, .16, 38, .9); st_((m,), q, .14, wet=.3)
[tap_(A('d8', 4) + .10 + .45 * i, .14, .3, .35, i) for i in range(3)]; a, b = st('d_born'); X.add(whoosh(.2), A('l24', 8) - .1, .05, .4); tap_(S1('l24') + .06, .10, .4)
a, b = st('d_elbow'); q = S0('d10') - .06; M.add(pizz(50, .5), A('l25', 3) - .1, .07); M.add(pizz(57, .5), A('l25', 3) + .08, .07); X.add(pop(300), q, .05); a, b = st('d_isit'); q = S0('d11') - .05; vl((50, 57, 62, 66, 69), q, b - q + 1.0, .035, 1.2, .4); gl(81, S0('l27'), .04)
a, b = st('d_rescue'); q = A('l28', 2) - .16; X.add(cloth(.3), q, .10); st_((62, 66), q + .10, .13, .22, .5); a, b = st('d_monday'); X.add(whoosh(.16), a - .10, .07); tag_(A('l28', 8) - .06, 480, .08, -.3); [X.add(pop(640), a + .06, .06, .3)]
a, b = st('d_but'); q = A('d13', 7) - .1; knock3([q + .12 * i for i in range(3)], .07, -.3, .8); knock3(KNOCKS[6:9], .55, .15, 0, .16); [X.add(cavedrip(1000, seed=4 + i), a_ - .02, .10, .15) for i, a_ in enumerate(KNOCKS[6:9])]; q0, q1 = A('l29', 5), Z('l29', 10); [X.add(tick(1200 + 14 * i), lerp(q0, q1, i / 26), .022, -.3) for i in range(27)]; low(q1 + .02, .12, 38, 1.4)
a, b = st('d_save'); seg(a, b, -30.0, 0, .40, ('mar', 'harp', 'flutetune'), True, r=.15); X.add(plip(900), a + 1.1, .04, .2); a, b = st('d_shining'); [tag_(A('l30', 1) + .02 + .36 * i, 480 + 50 * i, .07, -.5 + 1.0 * (i % 2)) for i in range(4)]; a, b = st('d_conf'); q = A('l30', 12) - .12; [X.add(pop(700 + 36 * i), q + .75 * (i + .5) / 8.99, .045, -.5 + .13 * i) for i in range(8)]
a, b = st('d_look'); q = A('l30', 16) - .05; X.add(cloth(.35), q, .12, -.2); X.add(pop(380), q + .02, .05, -.2); a, b = st('d_hands'); vl((57, 62), a, 2.4, .025, .8, .3); a, b = S0('l31') + .15, A('l32', 2) + .10; [kal_((62, 64, 66, 69, 71, 74, 76, 78, 81)[i:i + 1], a + (i + .02) * (b - a) / 9.001, .085, wet=.35, pan=-.2 + .05 * i) for i in range(9)]
a, b = st('d_oh'); q = A('l33', 1) - .08; gl(86, q, .07); a, b = st('d_moon'); q = A('l33', 2) - .12; X.add(np.asarray(grain11((74, 78, 81, 85), 1.4, 70, 12, .8)), q, .12); [M.add(reverb(p9(kal(hz(m), 1.8)), 2.4, .8, 5200, .6, 29), q + .06 + .40 * i, .10) for i, m in enumerate((74, 74, 74, 78, 81, 79, 79))]; vl((50, 57, 62, 66), q, 3.2, .05, .5, .4)
# "Sorry": the note is gone, and for a moment there is really nothing
a, b = st('d_sorry'); X.add(tick(700), T_HSTOP, .012); q = S0('d17') - .02; X.add(pop(430), q, .07); bsn_((55,), S1('d17') + .05, .045, .3); a, b = st('d_nobody'); seg(a + .1, b + .6, -31.0, 0, .56, ('harp', 'kal', 'pads'), True, a=.6, r=1.0); [gl(86 + 2 * i, A('l36', 11) + .45 * i, .045, (-.4, .4, .3)[i]) for i in range(3)]
a, b = st('d_stop'); q = A('d18', 6) - .1; X.add(cavedrip(760, wet=1.0, seed=8), a + 1.15, .12, .2); X.add(cavedrip(700, wet=1.0, seed=9), q + 1.35, .09, -.2); vl((50, 57, 62, 66), q + .2, 2.4, .05, .9, .4); st_((62, 62, 62, 66, 69), q + 1.45, .09, .24, .7)
# ================ night five: shhh ================
cs = CS[5]; X.add(en(falls11s(1.7, 9), .03, .25), cs, .26); wh(cs + .4, S1('e2'), True, .040, .8, .4, 13); a = st('e_in')[0]; seg(a, st('e_close')[0], -30.0, 0, .40, KIT3 + ('harp',), auto=[(a, 0), (st('e_first')[0], -2), (st('e_close')[0], -6)], r=.4); tag_(A('e1', 13) - .1, 520, .09, -.1); X.add(thunder(2.0, 730, .2, .8), A('e1', 15) + .5, .08, -.5); X.add(en(gurgle_ := bubbling(3.0, 40, 180, 600, 11), .1, 1.0), a + .5, .06, -.2)
[tap_(S0('l37') - .02 + .45 * i, .16, -.2 + .15 * i, .5, i) for i in range(4)]; a, b = st('e_close'); bsn_((62, 60), S0('e2') + .05, .05, .2, .2); X.add(pop(230), A('l38', 2) + .05, .02)
for i, a in enumerate(CLICKS[2:5]):      # her tongue, and what the big room makes of it
    tk_(a, (.32, .38, .46)[i], .0, (1.0, 1.6, 2.2)[i], (.5, .8, 1.2)[i], i + 3); gm = ((74, 78, 81), (74, 78, 81, 85), (69, 74, 78, 81, 85, 90))[i]; X.add(np.asarray(grain11(gm, (.7, 1.0, 1.8)[i], (12, 26, 70)[i], 20 + i, .7)), a + .04, (.05, .08, .14)[i])
vl((38, 50, 57, 62, 66, 69), CLICKS[4] + .02, 2.0, .09, .5, .6)
tk_(CLICKS[5], .40, .35, .3, .15, 1); X.add(echo11(1, .10, 1.0), CLICKS[5], .24, -.7); tk_(CLICKS[6], .40, -.35, .5, .20, 2); X.add(echo11(2, 1.10, .9, 3, .21, 2600, .9), CLICKS[6], .17, .7)
a = st('e_magic')[0]; e_ = st('e_twenty')[0]; seg(a, e_, -30.0, 0, .36, ('mar', 'bass', 'tk', 'shake', 'kal'), True); q0, q1 = A('e3', 21) - .15, A('e3', 26) + .1; [X.add(pop(420 + 34 * i), lerp(q0, q1, (i + .3) / 10), .05, -.5 + .11 * i) for i in range(10)]; tag_(A('e3', 18) - .08, 420, .07, -.4); tag_(A('e3', 19) - .05, 500, .07, .4)
a, b = st('e_twenty'); [X.add(tick(1900 - 300 * (i % 2)), a + .25 + .25 * i, .06, .3) for i in range(8)]; bsn_((58, 57), A('e3', 30), .05, .2, .2)
for i, a in enumerate(CLICKS[7:9]): X.add(in_cave(tkdry(i + 4, f0=1000.0, f1=1850.0, f2=3700.0), .55, d=2.2, tau=.6, lo=4200), a, .34, -.2)
st_((62, 62, 62), S0('e4') + .02, .07, .16); a, b = st('e_low'); steps([S1('e4') - .3 + .4 * i for i in range(3)], .07, .1); a, b = st('e_look'); kal_((74, 78, 81, 86), S0('l40') + .05, .07, .10)
a, b = st('e_fall'); steps([a + .2 + .45 * i for i in range(4)], .08, -.3); q = A('e5', 6) - .1; X.add(reverse_swell(filt(white(1.4), [120, 3000], 'band'), 1.0, .4), q - 1.0, .10); X.add(boom(2.4, 36), q, .22); vl((50, 56, 62), q + .2, 2.0, .05, .5, .5, .6)
for i, a in enumerate(CLICKS[9:11]): X.add(filt(tkdry(i + 1), 2600), a, .16, -.1)
a, b = st('e_see'); q = A('e6', 6) - .12; gl(86, q, .10); gl(93, q + .12, .05, -.2); vl((62, 69, 74), q, 2.0, .05, .6, .4); a, b = st('e_roof'); X.add(shimmer([hz(m) for m in (74, 81, 86)], .10, 1.8), a + .1, .05, -.3); a = st('e_moon')[0]; e_ = T_FILL; seg(a, e_ + .1, -29.0, 0, .50, ('kal', 'harp', 'pads'), True, a=.4, r=.6, auto=[(a, -3), (st('e_get')[0], 0), (e_, 2)]); steps([A('e7', 22) + .1 + .42 * i for i in range(4)], .07, -.4, .6)
# ---------------- he fills up ----------------
d = T_FULL - T_FILL; nn = int((d + .05) * SR); f_ = 220 * 2 ** (np.linspace(0, 24, nn) / 12); ph = 2 * np.pi * np.cumsum(f_) / SR; X.add(np.stack([(np.sin(ph + c) + .4 * np.sin(2 * ph) + .2 * np.sin(3 * ph)) * np.linspace(.15, 1, nn) ** 1.6 for c in (0, .6)], 1), T_FILL, .07); vl((38, 45, 50, 57, 62, 66, 69), T_FILL - .1, d + .15, .15, 1.8, .9, .3); [gl((74, 78, 81, 85, 86, 90, 93, 97, 98, 102)[i], T_FILL + d * (i / 10) ** .8, .05 + .006 * i, .5 * (-1) ** i, 1.8) for i in range(10)]; X.add(reverse_swell(np.asarray(strings((62, 66, 69, 74, 78), 1.4, 3))[:, 0], 1.2, .5), T_FULL - 1.2, .20)
q = T_FULL; X.add(cymbals(2.6, 5, .4), q, .11); X.add(boom(2.6, 42), q, .36); har((38, 50, 57, 62, 66, 69, 74, 78), q, .26, .018, 3.2); X.add(np.asarray(grain11((74, 78, 81, 86, 90), 2.4, 110, 15, .8)), q, .16)
e_ = T_FADE[1]; seg(q, e_, -21.5, 0, .37, ALL5, True, r=.8, auto=[(q, 1.5), (S0('e8') - .1, 0), (S0('e8') + .1, -4.5), (S1('e8') + .05, -3.5), (S1('e8') + .4, .5), (S0('e9') - .1, -1), (S0('e9') + .1, -5), (S1('e9'), -7), (e_ - .2, -14), (e_, -26)]); X.add(under(clap() if 'clap' in globals() else pop(300), 900), st('e_hand')[0] + .42, .12); steps([st('e_go')[0] + .2 + .45 * i for i in range(16)], .08, .1, .3); X.add(power_down(1.2, 200), T_FADE[1] - .5, .05)
for i, a in enumerate(CLICKS[11:13]): tk_(a, .40, -.1, 1.4, .8, i + 1); X.add(echo11(i, .95, .8, 3, .2, 2600, .9), a, .12, .6)
a, b = st('e_turn'); st_((62, 62, 62, 66, 69), S1('l42') + .05, .11, .20, .7); steps([S1('l42') + .3 + .4 * i for i in range(3)], .06, .3, .8); [tap_(S1('l42') + .2 + .45 * i, .10, .3, .7, i) for i in range(3)]
# ================ morning ================
for i, (a, j) in enumerate(CHIRPS): X.add(reverb(chirps(60 + 7 * j, 2800 + 340 * j, (3, 4, 2, 5, 3)[j]), .9, .22, 6500, .20, 5), a, .13, (-.6, -.25, .4, -.9, .8)[j])
q = A('m1', 7); vl((50, 57, 62, 66, 69), q, 3.4, .06, 1.8, .4); [X.add(chirps(90 + i, 2700 + 260 * (i % 5), 3 + i % 3), 503.4 + 2.7 * i, .028, .7 * math.sin(i * 2.1)) for i in range(12)]; steps_out((S1('m1') + .5, S1('m1') + .85, S1('m1') + 1.2), .05, -.1)
def snores(a, b, g, pan=0.0, k0=0, gap=1.05): [X.add(snoring(.61, 1 + (k0 + i) % 4, (80.6, 96.0, 70.0)[k0 % 3]), a + gap * i, g, pan) for i in range(max(0, int((b - a) / gap)))]
a, b = st('m_guy'); snores(a + .1, b, .13, -.2); a, b = st('m_team'); snores(a + .1, b, .08, -.5, 1, 1.21); snores(a + .55, b, .09, .1, 2, 1.13); snores(a + .8, b, .08, .5, 0, 1.31); v = A('m2', 14) - .1; [X.add(tick(1100), v + .13 * i, .06, -.2 + .1 * i) for i in range(5)]; a, b = st('m_ago'); snores(a + .1, b, .10, -.5, 1, 1.21); snores(a + .6, b, .10, .3, 0, 1.31); X.add(big_yawn(.7), a + 1.5, .035, .4)
a = st('m_guy')[0]; seg(a, T_GOLD - .1, -31.0, 0, .42, ('mar', 'upr', 'strum'), True, auto=[(a, -2), (T_GOLD - .1, 0)], r=.4)
q = T_GOLD; vl((50, 57, 62, 66, 69, 74), q, 2.4, .10, .5, .6); har((50, 57, 62, 66, 69, 74), q, .12, .05); gl(86, q + .3, .05); q = S0('m3') - .04; e_ = st('m_form')[0]; seg(q, e_, -24.5, 0, .38, MORN, True, r=.5, auto=[(q, -5), (Z('m3', 0), -3), (S0('l44') - .05, -4), (S1('l44'), -4), (S0('m4') - .02, -5), (S1('m4') + .1, 0), (e_, 1)]); X.add(under(plopp(210), 1200), A('l44', 1) - .12, .14); X.add(sizzle(1.6), A('l44', 1) + .1, .025)
a = st('m_form')[0]; e_ = st('m_sub')[0]; seg(a, e_, -31.0, 20, .40, ('mar', 'upr', 'strum'), True, auto=[(a, 0), (S1('m5'), 0), (S0('l45'), -2), (e_, 0)]); paper_(a + .1, .12); [pen_(a + .6 + .5 * i, .22, .05, -.2, i) for i in range(3)]; tag_(A('m5', 8) - .1, 420, .08, -.2); q = A('l45', 1); X.add(boing(230, .3), S1('l45') - 3.2, .045, -.4); pen_(A('l45', 8) - .02, .45, .10, -.3, 5); good(S1('l45') + .02, .07, -.3)
a, b = st('m_sub'); seg(a, b, -27.5, 0, .38, MORN, True, auto=[(a, -3), (S1('m6'), -2), (S1('m6') + .2, 1), (b, 0)], r=.4); q = A('m6', 8) - .55; paper_(q - .05, .14); X.add(woodblock(420), q + .02, .20); X.add(woodblock(420), q + .20, .16); good(A('m6', 13) - .02, .07, -.4)
a, b = st('m_where'); [X.add(woodblock(300 + 20 * (i % 2)), S0('l46') + .15 + .45 * i, .055, -.1) for i in range(2)]; [M.add(reverb(norm(mbox(hz(m + 12), 2.2)), 2.4, .8, 4200, .6, 22), S1('l46') + .25 + .42 * i, .055) for i, m in enumerate((62, 62, 62, 66, 69, 67, 67, 67))]; q = A('m7', 5) + .75; gl(90, q, .07, .5); gl(95, q + .11, .05, .5)
a, b = st('m_three'); drone((38, 45, 50), a, st('m_fourth')[0] + .6, .05, .8, .6); [kal_((m,), A('m8', i) - .06, .10, pan=p) for m, i, p in ((74, 3, -.4), (78, 4, 0), (81, 5, .4))]; q = [A('m8', 10) + .02, A('m8', 13), A('m8', 15) - .02]; X.add(underwater(bubbling(.8, 14)), q[0], .10, -.4); X.add(poof(.35), q[1], .10); X.add(power_down(.7, 210), q[2], .10, .4)
q = A('m8', 21) - .15; e_ = st('m_close')[0]; vl((38, 50, 57, 62, 66, 69, 74), q, 2.8, .12, .5, .7); har((50, 57, 62, 66, 69, 74, 78), q, .15, .04); seg(q, e_, -27.5, 0, .46, ('kal', 'harp', 'pads', 'glass', 'flutetune'), True, a=.2, r=.8, auto=[(q, 0), (S0('m9') - .4, 0), (e_, -6)]); tag_(A('m8', 17) - .1, 520, .07, -.4); tag_(A('m8', 23) - .1, 600, .08, .4)
a, b = st('m_close'); q = A('m9', 5) + .1; X.add(lampclick(4), q, .12, .3); X.add(power_down(.6, 180), q, .05, .3); vl((50, 57, 62), a, q - a, .035, .4, .4)
# ---------------- closed eyes: where things are ----------------
knock3(KNOCKS[9:12], .50, -.85, 0, .12)
for i, a in enumerate(TICKS[3 + 2:]): tap_(a, .30, .85 - .45 * i, .75, i)
for i, a in enumerate(CLICKS[13:15]): tk_(a, .36, .45, 1.5, .8, i + 1)
steps((TICKS[-2] + .20, TICKS[-1] + .20, CLICKS[13] - .2), .06, .6, .8); wh(S1('m9') + .4, S0('l48') - .3, True, .022, .8, .5, 17); X.add(cavedrip(900, wet=1.0, seed=11), CLICKS[14] + .55, .06, -.5); bonk(BONKS[2], 2, .56)
q = S0('m10') - .10; X.add(reverse_swell(np.asarray(strings((62, 66, 69, 74), 1.0, 3))[:, 0], .6, .3), q - .6, .08); X.add(cymbals(2.2, 7, .4), q, .09); BF = .30; X.add(boom(2.0, 46), q, .26); seg(S1('m10') + .02, S1('m10') + .02 + 4.95 * BF, -20.5, 0, BF, BIG, True, r=.10); har((50, 57, 62, 66, 69, 74, 78), q, .16, .02); z = S1('m10') + .02 + 3 * BF; vl((38, 50, 57, 62, 66, 69, 74), z, TOT - z - .1, .13, .05, .7); [X.add(woodblock(f), z + BF * i, .12, .3) for i, f in enumerate((660, 880))]
def dip(a, b, g, r=.05):
    """Music and effects quieter from a to b."""
    i, j = int((a - r) * SR), int((b + r) * SR); e = np.interp(np.arange(i, j) / SR, [a - r, a, b, b + r], [1, g, g, 1])[:, None].astype(np.float32); [m.b.__setitem__(slice(i, j), m.b[i:j] * e) for m in (M, X)]
dip(S0('title') - .02, S1('title') - .02, .68)
if __name__ == '__main__':
    import sys
    k = int(.10 * SR); r_ = np.linspace(1, 0, k)[:, None].astype(np.float32); [m.b.__setitem__(slice(n - k, n), m.b[n - k:n] * r_) for m in (M, X, B)]
    if 'levels' in sys.argv: shot_levels(E, V, M, X, B, .80, 1.0)
    mixdown_long(E, 'L11', V, M, X, B, music=.80)
