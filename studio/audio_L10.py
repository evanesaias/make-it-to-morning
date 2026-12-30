"""Sound for Long 10. Everything is one tune (sound_leap.night10): twenty-eight beats and then four in which only the wheels go on, a month with empty boxes at its end.
In the opening the empty beats lie under "You know those empty boxes". On the 29th it is a music box under a sheet, on the 30th it is in three and danced to, on the 31st there is no music, because there never was any: one tone for each swing of a lantern.
Alone on the 33rd its last bar climbs once more, as slowly as somebody waits, one note in 1.62 seconds. The four empty beats after it are four long ones on the whistle. From then on the tune is whole.
Side to side (two notes that rub) and up and down (a fourth, up and back) are heard whenever a lantern, a light or a head says no or yes."""
from sound_leap import *
from singkit import aged
import L10 as E
from L10_base import S0, S1, A, Z, CS, TOTAL, SWING, T_LIGHT, T_BRAKE, T_HALT, WRITE1, WRITE2, T_UP, T_DOWN, T_SPLASH, T_DROP, NODS, NOD2, T_TURN, T_OPEN, T_SHUT, WHIS, WLEN, T_LIFT, T_GOLD, CARD, written
from L10_e import T_OUT1, T_OUT2, T_MOON, T_LAND, SGN, T_PAGE, MSTEP
from L10_f import NODG, NODH
TOT = E.TOTAL; n = int(TOT * SR); BT = .46
class PeakMix(LongMix):
    """Everything that comes in is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0):
        x = np.asarray(x, np.float64); m = np.abs(x).max()
        if t < 0: x = x[int(-t * SR):]; t = 0
        super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = LongMix(TOT), PeakMix(TOT), PeakMix(TOT), LongMix(TOT)
NAMES = [f.__name__ for _, f in E.SHOTS]; ST = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; st = lambda name: ST[name]
def rng10(a, b, v, **more):
    """The same level for all shots from a to b, with exceptions."""
    i, j = NAMES.index(a), NAMES.index(b); return {q: more.get(q, v) for q in NAMES[i:j + 1] if more.get(q, v) > 0}
# ---------------- voices ----------------
nar = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
ROOM.update(hush=(.7, .13, 4200, .08), jim=(.5, .09, 4800, .05), wren=(.5, .10, 5000, .06), conductor=(.55, .11, 5000, .08), gus=(.8, .18, 4400, .10), dad=(.5, .10, 5000, .07)); GAIN.update(hush=1.05, jim=1.02, wren=.96, conductor=1.0, gus=1.05, dad=1.0); EFFECT['hush'] = nar; EFFECT['gus'] = lambda x: np.pad(aged(x, SR, low=.95, tremor=.016, breath=1.25, slow=1.0), (0, 2000))[:len(x)].astype(np.float64)
def borrow():
    """The "yeah" in n4i is heard as "Yefen"; the one in n3g is a yeah. So n4i borrows it (once: the first recording is kept as n4i_first.wav)."""
    import soundfile as sf, os, shutil
    if os.path.exists('audio/L10/n4i_first.wav'): return
    x, sr = sf.read('audio/L10/n4i.wav'); y, _ = sf.read('audio/L10/n3g.wav'); shutil.copy('audio/L10/n4i.wav', 'audio/L10/n4i_first.wav'); w = y[int(3.17 * sr):int(3.60 * sr)].copy(); m = int(.012 * sr); w[:m] *= np.linspace(0, 1, m); w[-2 * m:] *= np.linspace(1, 0, 2 * m); x[int(1.05 * sr):int(1.72 * sr)] = 0; i = int(1.10 * sr); x[i:i + len(w)] = w; sf.write('audio/L10/n4i.wav', x, sr)
borrow(); put_voices(E, V)
# ---------------- beds, by shot ----------------
idle_ = {'a_in': .55, 'a_same': .30, 'b_stop': .5, 'b_short': .35, 'b_walk': .35, 'b_rule': .3, 'b_cake': .2, 's_arrive': .25, **rng10('v_stop', 'v_back', .42, v_back=.22, v_you=.3), 'v_lie': .20, 'v_long': .30, 'w_card': .40, 'x_moving': .5, 'm_clock': .30}
inside_ = {'o_ticket': .35, 'o_boxes': .30, **rng10('a_man', 'a_read', .55), 'b_card': .30, 's_card': .25, 'v_card': .40, 'v_rails': .55, 'v_light': .60, 'v_side': .60, 'x_moving': .45}
outside_ = {'o_2027': .12, 'o_march': .30, 'o_light': .45, 'a_leave': .55, 'b_closed': .10, 'v_nothing': .35, 'x_page': .60, 'x_see': .10, 'y_run': .0}
wind_ = {'a_town': .06, 'a_every': .16, 'a_wrong': .12, 'a_four': .20, 'a_in': .12, **rng10('b_closed', 'b_every', .15, b_short=.06, b_walk=.06, b_hours=.05), **rng10('s_arrive', 's_stops', .42, s_only=.10, s_mixed=.10, s_real=.18), 'x_taught': .20, 'x_yes': .16, 'x_nodfar': .16, 'x_corner': .24, 'v_donkey': .20}
crowd_ = {'a_in': .25, 'b_cake': .30, 'b_only': .25, 'b_two': .45, 's_swedish': .30, 's_wed': .5, 's_anniv': .45, 's_gifts': .35, 's_way': .30, 's_early': .2, 's_ask': .3, 'w_car': .25, 'x_1952': .35, 'x_moving': .30, 'x_man': .2, 'y_faint': .55, 'm_clock': .55, 'm_board': .40, 'm_dad': .25, 'm_roll': .55, 'm_you': .30, 'y_nod': .3}
room_ = {'x_yes': .4, 'x_nodfar': .4, 'm_next': .9, 'm_last': .9, 'x_boy': .3, 'x_1952': .3}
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
def fridge(d, k=0): t = T(d); y = sum(a * np.sin(2 * np.pi * 60 * h * t + h) for h, a in ((1, .8), (2, 1), (3, .4), (4, .35), (6, .15))); return y + .4 * filt(np.random.default_rng(k).normal(0, 1, len(t)), [100, 700], 'band') / .2
def beds(): air(); lay(idle_, idle10, .11); lay(inside_, lambda d, k: inside10(d, BT, k), .16); lay(outside_, outside10, .20); lay(wind_, lambda d, k: polewind(d, k), .16); lay(crowd_, lambda d, k: crowd(d, 6 + k), .10); lay(room_, fridge, .030)
import hashlib, os
_key = hashlib.sha1(repr((E.STARTS, NAMES, idle_, inside_, outside_, wind_, crowd_, room_, 4)).encode()).hexdigest()[:12]; _bf = f'audio/L10/_bed_{_key}.npy'      # the beds take a minute, so they are kept
if os.path.exists(_bf): B.b[:] = np.load(_bf)
else: beds(); np.save(_bf, B.b)
# ---------------- small sounds ----------------
def en(y, a=.02, r=.3):
    """Fade in and out, one channel or two."""
    y = np.asarray(y, np.float64); k = np.arange(len(y)) / SR; e = np.clip(k / a, 0, 1) * np.clip((len(y) / SR - k) / r, 0, 1); return y * (e if y.ndim == 1 else e[:, None])
def thud(t, g=.5, f=60, pan=0): X.add(thump(f), t, g, pan); X.add(filt(white(.12), [150, 1200], 'band') * decay(.12, .03), t, g * .5, pan)
def tag_(t, f=420, g=.10, pan=0): X.add(pop(f), t, g, pan); X.add(filt(white(.05), [300, 2200], 'band') * decay(.05, .012), t + .02, g * .7, pan)
def good(t, g=.07, pan=.2): X.add(ding(1760), t, g, pan); X.add(pop(600), t, g * 1.5, pan)
def paper_(t, g=.20, pan=.2, d=.26): X.add(filt(white(d), [900, 6500], 'band') * adsr(d, .06, d * .6) * (.6 + .4 * np.sin(2 * np.pi * 17 * T(d))), t, g, pan)
def pen_(t, d=.2, g=.05, pan=.1, s=1): X.add(pencil10s(d, s, 0.0), t, g, pan)
def big_(t, d=.22, g=.16, pan=0.0, s=1): X.add(pencil10s(d, s, 1.0), t, g, pan)
def number_(cs, g=.12): [pen_(cs + a, d, g, .1, i) for i, (a, d) in enumerate(((.10, .24), (.36, .18), (.56, .20), (.74, .12)))]; X.add(whoosh(.3), cs + .98, .05, .4)      # the child writes the number of the day
def drone(ms, t0, t1, g=.10, a=.8, r=.8, cut=900): d = t1 - t0; M.add(pad([hz(m) for m in ms], d, min(a, d * .45), min(r, d * .45), cut, .005), t0, g * 1.5)
def low(t, g=.30, m=33, d=1.6): M.add(np.tanh(filt(tone(hz(m), d, (1, .7, .5, .3, .2)), 300) * 1.4) * decay(d, d * .33, .006), t, g); X.add(boom(d, hz(m) * .95), t, g * .7)
def vl(ms, t, d=1.6, g=.12, a=.05, br=.5, trem=0.0): M.add(strings(list(ms), d, 3, br, trem, att=a), t, g)
def gl(m, t, g=.10, pan=.2, d=2.2): M.add(reverb(glass(hz(m), d), 2.4, .8, 5200, .6, 23), t, g, pan)
def har(ms, t, g=.12, gap=.05, d=2.4): [M.add(reverb(norm(harp(hz(m), d, i + 1)), 2.0, .6, 4200, .5, 19), t + i * gap, g / (1 + .2 * (len(ms) - 1)), -.15 + .3 * i / max(1, len(ms) - 1)) for i, m in enumerate(ms)]
def bsn_(ms, t, g=.10, d=.22, gap=.17): [M.add(reverb(bassoon(hz(m), d), .8, .2, 4000, .2), t + gap * i, g) for i, m in enumerate(ms)]
def toy_(ms, t, g=.12, gap=.30, wet=.35, pan=0): [M.add(reverb(toyp(hz(m), 1.4), 1.6, .5, 5200, wet, 29), t + gap * i, g, pan) for i, m in enumerate(ms)]
def vib_(ms, t, g=.12, gap=.24, d=1.6, wet=.5, pan=0): [M.add(reverb(norm(vibes(hz(m), d)), 2.2, .7, 4600, wet, 27), t + gap * i, g, pan) for i, m in enumerate(ms)]
def feet_(ts, g=.10, pan=0, low_=.9):
    for i, q in enumerate(ts): X.add(footfall(np.random.default_rng(i + 5), low_), q, g * (.85 + .15 * (i % 2)), pan)
def harm_(notes, t, g=.12, beat=.5, pan=0, wet=.35, dark=.2, seed=1): M.add(harmonica([(a * beat, d * beat * .96, m) for a, d, m in notes], seed, 1.0, wet, dark), t, g, pan)
def music(x, t0, length, db, auto=None, a=.02, r=.30):
    """db: how loud it is on average, in the finished mix, while it plays. auto: [(second of the film, more or less dB)]."""
    x = np.asarray(x, np.float32); x = x if x.ndim == 2 else np.stack([x, x], 1); m = max(1, int(length * SR)); q = np.sqrt((x[:m] ** 2).mean()) + 1e-9; k = np.arange(len(x)) / SR; e = np.clip(k / a, 0, 1)
    if auto: e = e * 10 ** (np.interp(t0 + k, [p for p, _ in auto], [v for _, v in auto]) / 20)
    if r and len(x) > int((length + r) * SR): e = e * np.clip((length + r - k) / r, 0, 1)
    LongMix.add(M, x * e[:, None].astype(np.float32), t0, 10 ** (db / 20) / .80 * 1.21 / q)
def seg(t0, t1, db=-29.0, start=0.0, beat=BT, a=.02, r=.35, auto=None, treat=None, **k):
    """The tune from t0 to t1; beat `start` is at t0."""
    x = night10(start, start + (t1 - t0) / beat, beat, **k); x = treat(x) if treat else x; music(x, t0, t1 - t0, db, auto, a, r)
def sheet_(x): return np.asarray(reverb(filt(filt(x.mean(1), 1050), 1050), 1.2, .3, 1600, .25, 7), np.float32)      # under a dust sheet
def far_(x, cut=700): return np.asarray(through10(x, cut), np.float32)
def old_(x): return np.asarray(oldrecord(x), np.float32)
TRAIN = dict(lead=('acc', 'glock'), comp='uke', low_='upr', perc=('rail', 'shake')); BAND = dict(lead=('acc', 'str', 'glock'), comp='uke', low_='upr', perc=('rail', 'shake', 'drum'), pads=.8, hold=True); SOFT = dict(lead=('vibes',), comp='arp', low_='upr', perc=())
def no_(t, per=SWING / 2, k=2, g=.10, up=0, pan=.3): [vib_((65 + up - (i % 2),), t + per * i, g, d=1.3, pan=pan * (-1) ** i) for i in range(k)]      # side to side: two notes that rub
def yes_(t, t2, g=.12, up=0): vib_((69 + up,), t - .02, g * .7, d=1.3); vib_((74 + up,), t + .10, g, d=1.8); vib_((69 + up,), t2, g * .8, d=2.0)      # up, and down
def ask_(t, g=.10, gap=.20, up=0, who='vibes'): (vib_([m + up for m in WHISTLE], t, g, gap, 2.2) if who == 'vibes' else vl([m + up - 12 for m in WHISTLE], t, 2.4, g, .3, .5))      # is everybody in: the chord of the whistle, one after the other
# ================ the opening ================
X.add(np.concatenate([click(1500), np.zeros(int(.05 * SR)), knock(300, .10)]), .06, .22); X.add(whis10(1.0, .75), .05, .13, .4); paper_(.10, .10)
T0 = A('h4', 0) - 28 * BT; seg(T0, st('o_light')[0], -26.5, 0, BT, auto=[(T0, 0), (S0('h4') - .1, 0), (S0('h4') + 4 * BT + .2, -2), (A('h4', 11), -9), (st('o_light')[0], -14)], **{**TRAIN, 'perc': ('rail', 'shake')})      # beat 28 falls on "You know those empty boxes"
a, b = st('o_2027'); tag_(A('h2', 1) - .1, 400, .12); q = A('h2', 5) - .1; bsn_((60, 58, 53), q, .11, .22, .16); X.add(boing(170, .5), q + .5, .05)
a, b = st('o_march'); X.add(page10s(.9, 3, big=.5), A('h3', 3) - .1, .20); [X.add(pop(300 + 40 * i), A('h3', 4) + .11 * i, .04, -.4 + .13 * i) for i in range(6)]; X.add(whis10(.45, .2), A('h3', 9) - .1, .16, -.2)
a, b = st('o_boxes'); [tag_(A('h4', 3) + .12 * i, 380 + 26 * i, .07, -.5 + .2 * i) for i in range(6)]
a, b = st('o_light'); drone((38, 45, 50), a, b, .10, 1.2, .2); q = A('h5', 4) - .1; [vib_((65 - i % 2,), q + .86 * i, .09, d=1.2, pan=.3 * (-1) ** i) for i in range(4)]; low(A('h5', 9) - .05, .26, 38); X.add(en(brake10(1.6, seed=17), .5, .05), b - 1.35, .10, .1); X.add(reverse_swell(np.asarray(strings((50, 57, 62, 65), 1.0, 3))[:, 0], .8, .35), b - .82, .12)
q = st('o_title')[0]; X.add(boom(2.0, 49), q, .34); har((41, 53, 60, 65, 69, 74), q + .02, .20, .025, 3.0); [M.add(reverb(norm(glock(hz(m + 12), 1.3)), 1.8, .6, 5200, .5, 9), S0('title') + .30 * i, .07, -.2 + .13 * i) for i, m in enumerate((67, 69, 70, 72))]; vl((50, 57, 60, 65), q + .05, 2.4, .08, .3)
# ================ the setup ================
seg(st('a_town')[0], st('a_wrong')[0], -29.0, 0, .4647, lead=('acc',), comp='uke', low_='upr', perc=('shake',), auto=[(26.4, 0), (st('a_every')[0], 0), (st('a_every')[0] + .1, .5)]); [X.add(chirps(3 + i, 3000 + 300 * i, 5), 27.0 + 1.1 * i, .022, .4 - .4 * i) for i in range(2)]; q = st('a_roll')[0]; gl(77, q + .15, .06); X.add(sizzle(.8), q + .2, .02)
a, b = st('a_every'); [X.add(start10(.9), a + p, .05, .1) for p in (.9, 2.5)]; [good(a + p, .05, .1) for p in (1.0, 2.6, 4.1)]
a, b = st('a_wrong'); [tag_(A('a2', i) - .02, 420 - 40 * k, .12, -.2 + .2 * k) for k, i in enumerate((23, 24, 25))]; q = A('a2', 27) - .02; bsn_((58, 57, 52), q, .11, .20, .16); X.add(boing(130, .5), q + .4, .05)
a, b = st('a_same'); seg(a, b, -30.0, 16, .50, treat=old_, lead=('clar',), comp='pah', low_='tuba', perc=()); [X.add(squeaky(.16, 1500 + 200 * (i % 2)), a + .5 + .55 * i, .022, .4) for i in range(6)]; gl(84, A('a2b', 7), .06, .3)
a, b = st('a_four'); har((53, 60, 65, 69), a + .15, .09); q = A('a3', 5); bsn_((57, 56), q, .08, .2, .22); pen_(a + .5, .3, .03)
a, b = st('a_in'); X.add(hiss10(1.2), a, .16, -.2); ask_(S0('c1') + .05, .07, .19); feet_((b - .75, b - .42), .10, .3)
seg(st('a_man')[0], st('a_leave')[0], -31.0, 0, .47, lead=('pizz',), comp=None, low_='pizz', perc=('rail', 'block'), gp=.6, soft_=.8, auto=[(52.8, 0), (st('a_dad')[0], 0), (st('a_dad')[0] + .1, -3), (st('a_wren')[0], 0)]); [X.add(tick(2300 - 300 * (i % 2)), 53.1 + .23 * i, .035, .3) for i in range(9)]; tag_(A('a4', 6), 420, .09)
a, b = st('a_dad'); q = A('a4', 13); X.add(big_yawn(.7), a + .35, .06); X.add(snoring(.61, 1), q + .25, .10); X.add(snoring(.61, 2), q + 1.35, .08)
a, b = st('a_wren'); toy_((72, 76, 79, 84), a + .15, .10, .09); a, b = st('a_bday'); [tag_(A('a4', 32) - .2 + .16 * i, 400 + 40 * i, .06, -.5 + .2 * i) for i in range(6)]; good(A('a4', 37) - .1, .08)
a, b = st('a_read'); paper_(a + .3, .10); toy_((69, 72, 74), A('a5', 8) - .1, .08, .14)
a, b = st('a_leave'); [X.add(whis10(.30, .1, 5 + i, .4), a + .02 + .46 * i, .20, .1) for i in range(2)]; X.add(start10(), a + .2, .26); X.add(hiss10(.8), a, .08)
# ================ February 29: a music box under a sheet ================
cs = CS[1]; number_(cs); X.add(under(whoosh(.7, False), 700), cs + .02, .10); clk = 0
seg(S0('n1a') - .1, st('b_stop')[0] + 2.2, -29.5, 0, .66, treat=sheet_, lead=('mbox',), comp=None, low_=None, perc=(), auto=[(70, 0), (S0('n1c') - .2, 0), (S0('n1c'), -3), (st('b_stop')[0] + 1.4, -3), (st('b_stop')[0] + 2.2, -40)])
q = A('n1a', 5) - .1; X.add(squeak(.35, 500), q, .05, .1); X.add(clunk(300, .3), q + .02, .12, .1); [X.add(flapping(.9, 5 + i), p, .03, .3) for i, p in enumerate((75.0, 77.6, 79.5))]; [tag_(A('n1b', i) - .05, 320 - 20 * k, .06, -.4 + .4 * k) for k, i in enumerate((7, 9, 11))]
a, b = st('b_hours'); [X.add(tick(1500), a + .5 + .06 * i, .025) for i in range(24)]; q = A('n1c', 6) - .1; tag_(q, 460, .09); bsn_((60, 59), A('n1c', 10), .07, .2, .2)
a, b = st('b_save'); [X.add(plip(500 + 120 * i), A('n1c', 16) + .55 * i, .09, -.4 + .25 * i) for i in range(4)]; har((60, 65, 69, 72), A('n1c', 26) - .1, .11); q = A('n1c', 30) - .1; [tag_(q + .13 * i, 420 + 60 * i, .08) for i in range(3)]; bsn_((52,), q + .75, .08, .3)
q = A('n1d', 7) - .05; X.add(brake10(1.5, seed=9), q - .55, .22, .1); X.add(hiss10(1.2), q + .75, .15); X.add(start10(), q + .72, .16); X.add(drip(700), q + 1.9, .03, .4)
a, b = st('b_short'); vib_((72, 67), a + .02, .10, .26, 1.0, .3); a, b = st('b_walk'); feet_((a + .3, a + .62, a + .94), .09, .2); q = A('n1e', 12) - .05; X.add(doorslam(.6), q, .10, .3); bsn_((55, 50), q + .1, .09, .22, .2)
a, b = st('b_rule'); drone((41, 48, 53), a, b, .07); [tag_(A('n1e', i) - .08, f, .10, p) for i, f, p in ((15, 420, -.3), (21, 480, 0), (25, 560, .2))]; good(A('n1e', 27) - .05, .08)
a, b = st('b_every'); tag_(A('n1e', 31), 440, .08); har((53, 60, 65), A('n1e', 34), .08); q = A('n1e', 41) - .05; [X.add(whis10(.30, .3, 7 + i, .5), q + .16 * i, .07, -.5 + .5 * i) for i in range(3)]; [tag_(q + .16 * i, 380 + 60 * i, .07, -.5 + .5 * i) for i in range(3)]
a, b = st('b_cake'); seg(a, st('b_two')[0], -30.0, 0, .46, lead=('toy',), comp='uke', low_='pizz', perc=('block',)); q = A('n1f', 8) - .1; X.add(poof(.5), q, .10); har((65, 69, 72, 77), q, .10, .05); X.add(fuse_(.4), q + .4, .04)
a, b = st('b_only'); tag_(A('n1f', 14), 380, .08)
a, b = st('b_two'); X.add(blow(.5, 3, 200, 2200, .12), S0('w1') - .45, .16); X.add(partyhorn(.9), S1('w1') + .02, .12, -.4); X.add(partyhorn(.8, 415.0), S1('w1') + .14, .10, .4); X.add(shouting('L10', 1.3, 3, n=14), S1('w1') + .05, .13); [X.add(pop(500 + 60 * i), S1('w1') + .05 + .08 * i, .08, -.5 + .2 * i) for i in range(6)]; seg(S1('w1') + .05, b, -23.5, 16, .33, lead=('toy', 'acc', 'glock'), comp='uke', low_='tuba', perc=('claps', 'stomp', 'shake'))
# ================ February 30: in three, and somebody stamps ================
cs = CS[2]; number_(cs); X.add(toll9(392.0, 4.6, .3), cs + 1.35, .15, .3); PB = .40; q0 = st('s_arrive')[0] + .05; q1 = A('n2f', 13) - .02; bars = int(math.ceil((q1 - q0) / (3 * PB)))
x = polska10(0, bars, PB, 1.0, 2, 1, stop=q1 - q0); music(x, q0, q1 - q0, -26.5, [(q0, -3), (st('s_only')[0] - .2, -2), (st('s_only')[0] + .3, -12), (st('s_real')[0], -12), (st('s_wed')[0] - .1, -8), (st('s_wed')[0] + .4, 0), (A('n2c', 9), -2), (st('s_early')[0], -3), (st('s_early')[0] + .8, -9), (st('s_ask')[0], -9), (st('s_ask')[0] + .4, -3), (q1, -3)], r=.05)
X.add(hiss10(1.0), st('s_arrive')[0], .08, -.3); [feet_((A('n2a', i) - .1,), .07) for i in (7, 10)]
a, b = st('s_only'); q = A('n2b', 4) - .1; paper_(a + .1, .14); tag_(q, 440, .10); har((53, 57, 60, 65), A('n2b', 10) - .1, .08); a, b = st('s_mixed'); [X.add(flips_, p, .06, .2) for flips_ in [flaps10(.5, 4)] for p in (a + .3, a + 1.2)]; q = A('n2b', 24) - .1; X.add(boing(200, .5), q, .06); tag_(q, 480, .11); pen_(q + .2, .3, .06); X.add(rewind(np.asarray(har_ := flaps10(.8, 6)), .8), A('n2b', 30) - .1, .07)
a, b = st('s_real'); good(A('n2b', 37) - .05, .09); X.add(click(1300), A('n2b', 40), .07); a, b = st('s_wed'); [X.add(toll9(f, 3.2, .1), a + .1 + .55 * i, .09, .2) for i, f in enumerate((523.3, 440.0, 392.0))]; good(A('n2c', 9) - .05, .07); paper_(A('n2c', 13) - .1, .10)
a, b = st('s_anniv'); bsn_((57, 55, 50), A('n2c', 20) - .1, .08, .2, .18); q = A('n2c', 24) - .1; [X.add(pop(360 + 34 * i), q + .085 * i, .06, -.6 + .1 * i) for i in range(14)]
a, b = st('s_gifts'); X.add(cloth(.4), a + .3, .14); q = A('n2d', 10) - .1; thud(q + .05, .34, 52, .1); X.add(boing(90, .6), q + .1, .06); a, b = st('s_way'); feet_((a + .4, a + .8, a + 1.2), .06, .3); q = A('n2d', 18) - .1; bsn_((58, 57), q, .09, .24, .24); a, b = st('s_early'); [X.add(footfall(np.random.default_rng(i), .8), A('n2e', 8) - .2 + .42 * i, .08 * (1 - .12 * i), .1 + .1 * i) for i in range(7)]; tag_(a + .4, 420, .08); vl((50, 57, 62, 65), A('n2e', 7), 3.0, .06, .6); toy_((77, 74), S1('n2e') + .05, .06, .24)
X.add(knock(200, .15), q1 + .02, .10, -.3); low(q1 + .45, .16, 38, 2.0)
# ================ February 31: there never was any music ================
cs = CS[3]; number_(cs, .10); a, b = st('v_nothing'); X.add(en(pencil10s(2.4, 9, .5), .1, .6), a + .4, .10, .2); drone((38, 45), a, a + 3.4, .05)
a, b = st('v_rails'); [X.add(wheel10(i, .1), a + .46 * i + s_, .13 * g, .06) for i in range(int((b - a) / .46)) for s_, g in WHX] if (WHX := [(0, 1.0), (.147, .62)]) else None; [X.add(knock(180 - 8 * i, .12), A('n3b', 9) + .9 * i, .05) for i in range(3)]
a, b = st('v_light')[0], st('v_side')[1]; [X.add(wheel10(i, .3), a + .40 * i + s_, .12 * g) for i in range(int((T_BRAKE - a) / .40)) for s_, g in ((0, 1.0), (.13, .62))]; k = 0
while T_LIGHT + SWING * (.25 + .5 * k) < T_BRAKE: q = T_LIGHT + SWING * (.25 + .5 * k); g = .06 + .06 * min(1, k / 7); vib_((65 - k % 2,), q - .05, g, d=1.4, pan=.35 * (-1) ** k, wet=.8); X.add(swing10s(k), q - .10, .018 + .010 * min(1, k / 7), .35 * (-1) ** k); k += 1
q = A('n3c', 16) - .08; low(q, .24, 38, 1.8); X.add(brakes(.35), q + .02, .06); vl((50, 56, 62, 65), q, 1.0, .09, .02, .8, .4); d = T_HALT - T_BRAKE; X.add(en(stop10(d + .1), .04, .12), T_BRAKE, .50, .1); X.add(start10(), T_HALT + .02, .34); X.add(hiss10(1.6), T_HALT + .30, .22, -.3); X.add(squeak(.4, 500), T_HALT + .25, .05)
a, b = st('v_edge'); drone((26, 38), a, b, .12, 1.4, .8, 500); q = A('n3d', 14); [X.add(under(plip(300 - 20 * i), 900), q + 1.0 + .7 * i, .05 / (1 + .5 * i), .5) for i in range(4)]; tag_(A('n3d', 15), 400, .09, .3); vl((49, 55, 58, 64), A('n3d', 21) - .1, 2.0, .06, .4, .6, .3)
a, b = st('v_you'); q = A('n3e', 5); tag_(q, 380, .07); toy_((69, 68), q + .35, .07, .26); a, b = st('v_down'); X.add(hiss10(.4), a, .05); feet_((a + .35, a + .62, a + .95, a + 1.25), .10, .1); X.add(swing10s(1), a + .9, .03)
a, b = st('v_jim'); q = A('n3f', 10) - .15; vl((50, 57, 62), q, 3.4, .05, .8, .4)
JT = [(0, 1, 74), (1, .5, 77), (1.5, .5, 74), (2, 1, 72), (3, 1, 69), (4, 1, 67), (5, .5, 69), (5.5, .5, 72), (6, 2.4, 67)]; harm_(JT, S0('j1') - .1, .085, .62); vl((50, 57, 60, 65), S0('j1') - .1, 2.6, .05, .6, .4); vl((43, 55, 58, 62), S0('j1') + 2.5, 2.6, .05, .5, .4)      # the brothers' part of the tune, on what fits into a pocket
q = A('n3g', 10); gl(74, q + .05, .06); toy_((65, 69), A('n3g', 12), .05, .2)
a, b = st('v_flag')[0], st('v_law')[0]; seg(a, b, -31.0, 0, .47, lead=('clar',), comp='pah', low_='tuba', perc=('block',), auto=[(a, 0), (A('n3h', 9) - .15, 0), (A('n3h', 9) - .1, -8), (A('n3h', 13), 0)]); tag_(A('n3h', 2) - .05, 420, .09); tag_(A('n3h', 5) - .05, 480, .10); q = A('n3h', 9) - .1; X.add(brakes(.4), q - .2, .08); X.add(honk(415, .2), q, .06); tag_(A('n3h', 18) - .1, 520, .10); [X.add(footfall(np.random.default_rng(i), 1), A('n3h', 13) + .24 * i, .045, .5 - .12 * i) for i in range(9)]
a, b = st('v_next'); X.add(en(outside10(1.9), .2, .4), a + .1, .12, -.4); X.add(brakes(.6), A('n3h', 25) + .6, .10, -.2); q = A('n3h', 37); tag_(q - .3, 420, .09, -.3); tag_(A('n3h', 42) - .1, 480, .09, .3); X.add(toot10(.45), A('n3h', 43) + .05, .08, .3)
a, b = st('v_law'); X.add(thump(80), a + .30, .18); paper_(a + .1, .12); q = A('n3h', 50) - .1; thud(q + .06, .40, 70); X.add(clunk(200, .25), q + .06, .14)
a, b = st('v_donkey'); seg(a, b, -28.5, 16, .44, treat=old_, lead=('clar', 'acc'), comp='pah', low_='tuba', perc=('block',)); q = A('j2', 3); X.add(boing(120, .6), q, .08, .2); bsn_((50, 45), q + .02, .10, .18, .2); [X.add(knock(900 if i % 2 else 760, .05), q + .9 + .21 * i, .05, .3) for i in range(5)]
a, b = st('v_four'); q = A('j2', 14); [(X.add(under(knock(500, .09), 1400), q + .10 + .16 * i, .07, .1 + .14 * i)) for i in range(4)]; harm_([(0, 1, 67), (1, 1, 69), (2, 1, 70), (3, 1.6, 72)], A('j2', 19), .055, .42)      # the end of the tune, and then what is missing
a, b = st('v_long'); drone((38, 45, 50), a, b, .05); toy_((69, 67), S0('j3') + .02, .07, .22); a, b = st('v_paper'); paper_(a + .5, .16, -.1, .4); paper_(A('n3j', 6) - .4, .12, .1, .3); q = A('n3j', 6) - .1; X.add(reverse_swell(np.asarray(strings((49, 55, 58, 64), 1.0, 3))[:, 0], .7, .3), q - .7, .12); low(q + .1, .30, 38, 2.0); vl((50, 56, 62, 65), q + .1, 2.0, .06, .05, .6, .3)
a, b = st('v_left'); [X.add(knock(900 if i % 2 else 760, .05), A('n3k', 1) + .15 * i, .04, .4) for i in range(6)]; X.add(start10(), A('n3k', 4) - .05, .10, .3); X.add(en(outside10(2.0), .1, .9), A('n3k', 4) + .2, .10, .5); q = A('n3k', 10) - .25; X.add(page10s(1.0, 5, False), q, .34); X.add(flop10(2), q + .82, .30)
a, b = st('v_notjim'); harm_([(0, 1.5, 65), (2, 1.5, 69), (4, 1, 72), (5, 3.0, 74)], a + .3, .075, .52, wet=.9, dark=.6); [feet_((p, p + .3), .05, .1) for p in (A('n3k', 23) - .3, A('n3k', 29) - .3)]
a, b = st('v_75'); tag_(A('n3k', 35), 420, .09, -.3); q = A('n3k', 38) - .1; [X.add(tick(1200 + 14 * i), q + .3 + (A('n3k', 41) - .35 - q) * (i / 37) ** .9, .035, .3) for i in range(38)]; q = A('n3k', 41); low(q - .05, .28, 38, 2.2); vl((50, 57, 60, 65), q, 2.6, .08, .4, .5); harm_([(0, 3, 69)], q + .6, .05, .6, wet=.9, dark=.6)
# ================ February 32: cold, and somebody makes coffee ================
cs = CS[4]; number_(cs, .10); a, b = st('w_off'); q = A('n4a', 5) - .1; X.add(power_down(1.5, 70), q - .1, .30); [X.add(lampclick(3 + i), q + .11 * i * 1.5, .06, .3 - .15 * i) for i in range(5)]; X.add(frostgrow(2.0), A('n4a', 9), .06); [X.add(tick(3100 - 200 * i), q + 1.3 + .5 * i, .025, .4) for i in range(5)]; vl((57, 64, 69), A('n4a', 10), 2.0, .035, .9, .3)
seg(st('w_car')[0], st('w_bulb')[0], -30.5, 0, .72, lead=('mbox',), comp='arp', low_=None, perc=()); [X.add(cloth(.3), st('w_car')[0] + .12 + .09 * i, .08, -.5 + .16 * i) for i in range(7)]
a, b = st('w_bulb'); q = A('n4b', 21); gl(77, q, .10); X.add(ping(1200, .3), q, .04); q = A('n4b', 27) - .25; q2 = S1('n4b') + .25; [M.add(reverb(norm(glock(hz((65, 67, 69, 72, 74)[i % 5] + 12 * (i // 10)), .8)), 1.2, .4, 5200, .4, 9), lerp(q, q2, i / 29), .030 + .0008 * i, -.6 + .13 * (i % 10)) for i in range(30)]; har((53, 60, 65, 69, 72, 77), q2, .12, .03)
a, b = st('w_cake'); harm_([(0, 1.5, 69), (2, 2.4, 67)], S0('n4c') + .2, .05, .5, wet=.7, dark=.5); q = A('n4c', 6) - .1; toy_((69, 72, 74, 72, 69), q + .05, .09, .20); feet_((q + .1, q + .4), .05, -.3)
a, b = st('w_old'); toy_((69, 72, 74), S1('w2') + .02, .08, .11); harm_([(0, .7, 65), (.8, .9, 69)], S1('j4') + .02, .06, .30); a, b = st('w_tall'); q = S1('w3') + .04; bsn_((60, 65), q, .08, .14, .13); X.add(giggles(7, .15), q + .06, .055, -.3) if 'giggles' in globals() else None
a, b = st('w_moon'); vl((53, 60, 65, 69), a + .2, 3.6, .045, 1.0, .3); gl(77, A('n4d', 9), .06, .4); a, b = st('w_while'); [X.add(tick(1400), a + .5 + .62 * i, .02) for i in range(4)]; a, b = st('w_know'); bsn_((57, 55), a + .25, .08, .18, .2)
a, b = st('w_hole'); q = A('n4e', 3) - .1; X.add(whoosh(.35), q - .25, .10); X.add(shimmer([hz(m) for m in (77, 81, 84)], .06, 1.2), q, .035); q = A('n4e', 7) + .1; X.add(clunk(420, .35), q, .22); X.add(ping(1650, .6), q, .08); a, b = st('w_hear'); X.add(clock10(6, .94), A('n4e', 11), .10, .35); X.add(through10(coffee10(2.6), 1500), A('n4e', 23) - .1, .12, .35); seg(a, st('w_behind')[0] + .1, -36.0, 0, .60, treat=far_, lead=('acc',), comp=None, low_=None, perc=())
a, b = st('w_behind'); q = A('n4f', 11) - .1; vl((53, 60, 65, 69), a + .2, q - a, .05, .8, .4); X.add(page10s(1.3, 7), q, .16, .1); har((65, 69, 72, 77, 81), q + .25, .09, .08); [X.add(chirps(9 + i, 3200, 5), q + .3 + .7 * i, .035, .7) for i in range(2)]
def strokes_(W_, g=.19, s0=0):
    """One letter after the other, as loud as furniture."""
    L_ = [ch for w in W_[2] for ch in w]; dt = W_[1] / len(L_)
    for i, ch in enumerate(L_):
        if ch != ' ': big_(W_[0] + dt * i, dt * .92, g * (1 if i % 3 else 1.15), -.5 + i / len(L_), i + s0); X.add(under(crumb10(i), 1500), W_[0] + dt * i + .45 + .1 * (i % 3), .055, .3 * (-1) ** i)
a, b = st('w_write'); drone((29, 41, 48), a + 1.2, b, .12, 2.0, .4, 700); vl((53, 57, 60, 65), WRITE1[0] - .3, WRITE1[1] + .8, .05, 1.6, .5, .5); strokes_(WRITE1)
a, b = st('w_gus'); seg(a + .02, b, -27.5, 0, .36, lead=('acc', 'glock'), comp='uke', low_='pizz', perc=('shake',), auto=[(a, 0), (A('j5', 5), -2), (b, -6)]); tag_(A('j5', 12) - .1, 520, .09, -.3); toy_((76, 72), A('j5', 14), .06, .2)
a, b = st('w_shake'); [X.add(under(knock(140, .1), 400), a + .10 * i, .035 + .01 * (i % 3), .2 * (-1) ** i) for i in range(16)]; vl((50, 57, 62, 65), a, b - a, .055, .5, .5, .7); a, b = st('w_eighty'); vl((50, 57, 60, 65), a + .1, 2.6, .05, .6, .4); vl((46, 53, 58, 62, 65), A('n4h', 8) - .1, 2.4, .06, .6, .4); q = A('n4h', 14) - .05; X.add(toll9(349.2, 4.0, .5), q, .12); vl((41, 53, 57, 60, 65), q, 2.8, .07, .5, .5); big_(q + .5, .3, .10, .3, 5); a, b = st('w_prob'); harm_([(0, 1.2, 69), (1.3, 2.6, 65)], A('n4i', 2) - .05, .055, .5, wet=.9, dark=.5)
# ================ February 33: one light, one question ================
cs = CS[5]; number_(cs, .10); a, b = st('x_shout'); [X.add(under(pop(700), 1500), q, .045, .1) for q in (A('n5a', 4), A('n5a', 7))]; a, b = st('x_light'); q = A('n5a', 12) - .1; X.add(swing10s(0), q - .2, .035); gl(77, q, .09); harm_([(0, .8, 69), (1, 1.5, 74)], q + .02, .05, .4)
a, b = st('x_taught'); seg(a, b, -32.0, 8, .55, lead=('nyl',), comp='bossa', low_='upr', perc=()); [vib_((65 - i % 2,), SGN[0] + 1.02 * (.25 + .5 * i), .11, d=1.0, pan=.3 * (-1) ** i) for i in range(3)]; q = SGN[1]; vib_((74,), q + .24, .12, d=1.2); vib_((69,), q + .80, .11, d=1.6); tag_(A('n5a', 26) - .08, 330, .09); good(A('n5a', 31) - .08, .08)
a, b = st('x_head'); [M.add(pizz(65 - i % 2, .3), A('n5a', 32) + .10 + .21 * i, .09, .2 * (-1) ** i) for i in range(3)]; M.add(pizz(74, .5), A('n5a', 35) + .02, .12); M.add(pizz(69, .5), A('n5a', 35) + .34, .11)
a, b = st('x_up'); vl((50, 57), a, b - a + 1.0, .035, 1.0, .3); yes_(T_UP + .20, T_DOWN + .30, .15); X.add(swing10s(0), T_UP, .035); X.add(swing10s(1), T_DOWN, .035); a, b = st('x_wait'); [X.add(under(knock(130, .1), 400), a + .10 * i, .03 + .003 * i, .3 * (-1) ** i) for i in range(14)]
q = T_DROP - .3; X.add(np.asarray(singsaw(((1244.5, 0, .5), (440.0, .5, .55)), glide=.5, seed=3)), q, .05, .1); X.add(drop10s(), T_SPLASH - .02, .60); [X.add(drip(900 + 110 * (i % 4)), T_SPLASH + .55 + .23 * i, .05 * (1 - .08 * i), -.5 + .15 * i) for i in range(7)]; vl((46, 53, 57, 62, 65), T_SPLASH + .35, 2.0, .07, .5, .5)
a, b = st('x_in'); drone((38, 45, 50), a, b, .09, 1.0, .4); strokes_(WRITE2, .19, 40); q = WRITE2[0] + WRITE2[1]; ask_(q - .1, .055, .16, -12)
a, b = st('x_1952'); g = A('n5d', 4) + .12; seg(a, g + .9, -28.0, 0, .42, treat=old_, lead=('clar', 'acc'), comp='pah', low_='tuba', perc=()); X.add(ping(660, .7), A('n5d', 2), .05, .4); X.add(page10s(.8, 6, False, .4), g + .20, .34); X.add(flop10(3), g + .92, .24); a, b = st('x_boy'); [M.add(reverb(norm(mbox(hz(m + 12), 2.0)), 2.0, .7, 4200, .6, 22), a + .5 + .62 * i, .085) for i, m in enumerate((67, 69, 70, 72))]; vl((46, 53, 58), a + .2, 2.6, .04, .8, .3); [vib_((53 - i % 2,), a + 1.2 + .92 * i, .04, d=1.2, wet=1.0) for i in range(3)]
a, b = st('x_yes'); vl((41, 48, 53, 57), a, 2.2, .06, .6, .4); vl((43, 50, 55, 58), a + 2.1, 2.1, .06, .5, .4); X.add(clock10(4, .94), a + .2, .05, .4)
a, b = st('x_little'); X.add(en(rumble(3.0), .3, 1.5), a, .12); [gl(84 - 3 * i, a + .5 + .45 * i, .035, .3 * (-1) ** i) for i in range(5)]; vl((60, 65, 69, 72), a + 1.4, 2.2, .04, 1.2, .3); a, b = st('x_mile'); [vib_((62 + (7 if i % 2 else 0),), MSTEP[0] + 1.05 * (.25 + .5 * i), .035 + .012 * i, d=1.0, pan=lerp(.4, -.5, i / 9)) for i in range(9)]; [X.add(tick(1500 - 20 * i), MSTEP[1] + .06 * i, .025, .4 - .05 * i) for i in range(18)]; tag_(A('n5e', 26) - .1, 480, .09, -.1); good(MSTEP[3] - .05, .08, -.4)
a, b = st('x_isnt'); drone((38, 45), a, b, .08, .8, .6); tag_(A('n5e', 31) - .1, 520, .10, -.4); q = A('n5e', 36) - .05; tag_(q, 300, .12, .4); low(q, .18, 38); a, b = st('x_job'); harm_([(0, .6, 65), (.7, 1.6, 69)], a + .1, .06, .45); X.add(swing10s(1), a + .1, .03); X.add(cloth(.2), a + .85, .10)
a, b = st('x_rule'); [vib_((65 - i % 2,), S0('n5f') + .05 + .155 + .31 * i, .085, d=.8, pan=-.3 + .2 * (-1) ** i) for i in range(5)]; a, b = st('x_us'); X.add(thump(80), a + .22, .14); paper_(a + .05, .12); tag_(A('n5f', 13) - .1, 420, .08); q = A('n5f', 16) + .36; pen_(q, .28, .09); good(q + .2, .08)
a, b = st('x_done'); vl((46, 53, 58, 62), A('n5f', 17), 1.5, .08, .3, .4); vl((41, 53, 57, 60, 65), A('n5f', 20), 2.2, .09, .3, .5); harm_([(0, 1, 72), (1, 1.6, 69)], A('n5f', 17) + .1, .05, .5); X.add(lamp10s(1), T_OUT1 - .03, .20, .3)
X.add(swing10s(0), S1('j8') + .05, .03); X.add(lamp10s(2), T_OUT2 - .03, .24, -.3); [X.add(click(1900), T_OUT2 + p, .05, s_) for p, s_ in ((.10, .4), (.24, -.4))]; q = T_MOON; X.add(shimmer([hz(m) for m in (77, 81, 84, 86)], .06, 1.6), q, .05); vl((53, 60, 65, 69), q + .05, 2.8, .055, .5, .3)
seg(st('x_walk')[0], st('x_true')[0] + .2, -30.0, 8, .92, lead=('vibes',), comp=None, low_='cello', perc=(), harm='D', wet=.5, auto=[(st('x_turn')[0] + .7, 0), (S0('n5g') + 6.0, -4), (st('x_true')[0], -14)]); a, b = st('x_walk'); feet_(np.arange(a + .12, b + .7, .342), .10, 0, .8); ask_(A('n5g', 21) - .05, .06, .20, -12)
for i, (q, g) in enumerate(((NODS[0], .20), (NODS[1], .13))): vib_((57,), q + .10, g * .8, d=1.6, wet=.9); vib_((62,), q + .50, g, d=2.2, wet=.9)
[X.add(heartbeat(), p, .13) for p in (S1('n5h') - 2.05, S1('n5h') - 1.05)]; a, b = st('x_nodfar'); X.add(clock10(2, .94), a, .05, .5)
a, b = st('x_corner'); X.add(page10s(4.6, 8), T_TURN - .02, .22, .3); X.add(woodcreak(), T_TURN, .05, .4); vl((46, 53, 58, 62, 65), a + .2, 2.6, .07, 1.4, .5); vl((48, 55, 58, 64, 67, 72), S1('n5i') + .1, S0('c3') + 1.05 - S1('n5i'), .12, 1.8, .8, .5)
q = A('c3', 1) - .02; har((41, 53, 60, 65, 69, 72, 77), q, .18, .02, 3.0); X.add(start10(), q, .24); t1 = st('x_see')[0]; seg(q, t1, -21.0, 0, .44, auto=[(q, -3), (S1('c3'), -3), (S1('c3') + .3, 0), (t1, 0)], **BAND); X.add(page10s(3.3, 9), T_PAGE + .02, .40, .1); X.add(cymbals(2.4, 3, .5), T_PAGE + .5, .06); [X.add(chirps(20 + i, 3000 + 220 * i, 6), T_PAGE + 1.4 + .5 * i, .04, .5 - .3 * i) for i in range(4)]; X.add(shouting('L10', 1.2, 5, n=8), A('c3', 3) + .1, .06)
b0 = (t1 - q) / .44; e_ = st('x_man')[0]; seg(t1, e_, -30.0, b0, .44, treat=lambda x: far_(x, 900), **BAND); seg(e_, S0('g1') - .05, -29.0, b0 + (e_ - t1) / .44, .62, lead=('acc',), comp='arp', low_='upr', perc=('rail',), gp=.5, auto=[(e_, 0), (S0('g1') - 1.2, 0), (S0('g1') - .05, -9)]); X.add(en(brake10(1.6, seed=17), .1, .1), e_ + .2, .05, -.3); X.add(hiss10(1.0), e_ + 1.7, .07, -.4); gl(77, A('n5j', 22), .06)
a, b = st('x_late'); vl((46, 53, 58, 62, 65), S0('g1') - .1, 1.9, .10, .4, .4); vl((48, 55, 58, 64, 67), S0('j10') - .15, 1.5, .11, .3, .5); q = st('x_hug')[0] + .30; vl((41, 53, 57, 60, 65, 69), q, 2.2, .13, .12, .7); seg(q, T_LAND, -24.0, 16, .58, lead=('str', 'acc'), comp='arp', low_='upr', perc=(), pads=.8, r=.012, auto=[(q, 0), (S0('n5k') - .1, 0), (T_SHUT, -4), (T_LAND, -12)]); X.add(cloth(.3), q - .1, .12); X.add(page10s(1.25, 10, False), T_SHUT - .10, .34, .4); X.add(flop10(5), T_LAND - .02, .52, .2); X.add(boom(1.8, 46), T_LAND, .24)
# ================ alone ================
CLB = WHIS[0] - 4 * 1.62; [M.add(reverb(norm(mbox(hz(m + 12), 2.6)), 3.0, 1.0, 3600, .9, 22), CLB + 1.62 * i, .075) for i, m in enumerate((67, 69, 70, 72))]      # the last bar of the tune climbs, and then it waits
a, b = st('y_quiet'); X.add(swing10s(1), a + 1.4, .012); X.add(drip(620), a + 3.6, .02, .4); a, b = st('y_next'); X.add(en(whoosh(1.3), .3, .3), a + .1, .05); [X.add(under(plip(300 - 30 * i), 800), b - .75 + .3 * i, .03, .4) for i in range(2)]; a, b = st('y_half'); X.add(thump(80), a + .25, .10); tag_(A('n6b', 11) - .1, 420, .07); a, b = st('y_1952'); tag_(A('n6c', 4) - .15, 380, .07, .3); [X.add(tick(1200 + 12 * i), A('n6c', 5) + .12 + .016 * i * 4, .022, .3) for i in range(18)]; X.add(poof(.3), S1('n6c') - .10, .09, .3)
a, b = st('y_faint'); [X.add(chirps(30 + i, 3000 + 260 * i, 6), a + .1 + .42 * i, .05, -.4 + .3 * i) for i in range(4)]; seg(a, b, -29.0, 0, .46, lead=('acc',), comp='uke', low_='upr', perc=('shake',), r=.04)
for i, q in enumerate(WHIS): X.add(whis10(WLEN, (.26, .16, .08, 0)[i], 5 + i), q, (.40, .46, .50, .54)[i], .35 - .05 * i); X.add(under(rumble(WLEN), 160), q, .10); [X.add(knock(1200 + 90 * j, .03), q + .1 + .083 * j, .016, -.5 + .1 * j) for j in range(12)] if i in (1, 2) else None
g0 = WHIS[3] + 1.62; w_, c_ = st('y_waited'), st('y_cord'); BR = .4133      # bar one, and nothing is missing any more
seg(g0, st('y_ask')[0] - .1, -23.5, 0, BR, auto=[(g0, 0), (w_[0] - .1, 0), (w_[0] + .2, -11), (w_[1] - .15, -9), (c_[0] + .05, 0), (st('y_count')[0], -1), (st('y_count')[0] + .3, -7), (st('y_ask')[0] - .6, -8), (st('y_ask')[0] - .1, -16)], toots=.0, **BAND); feet_(np.arange(g0, w_[0], .21), .10, 0, .9); X.add(cymbals(2.0, 2, .4), g0, .07)
harm_([(0, 1, 74), (1, .5, 77), (1.5, .5, 74), (2, 1, 72), (3, 1.6, 69)], w_[0] + .3, .07, .62, wet=.9, dark=.5); [X.add(tick(1200 + 12 * i), A('n6e', 1) + (A('n6e', 3) + .25 - A('n6e', 1)) * i / 30, .025) for i in range(31)]; X.add(hiss10(1.6), c_[0], .14, .3); X.add(squeak(.3, 620), c_[0] + .05, .06); X.add(sizzle(1.4), c_[0], .04)
q = T_LIFT - .15; X.add(page10s(1.5, 12), q, .36, .3); X.add(shouting('L10', 1.2, 9, n=10), q + .95, .07, .4); har((53, 60, 65, 69, 74, 77), q + .5, .13, .06); a, b = st('y_count'); q0, q1 = A('n6f', 10) - .25, A('n6f', 11) + .55; [X.add(pop(380 + 12 * i), lerp(q0, q1, i / 29), .045, -.5 + .1 * (i % 10)) for i in range(29)]; q = A('n6f', 15) - .1; bsn_((58, 53), q, .10, .22, .18); tag_(q, 520, .12, .4)
a, b = st('y_ask'); vl((46, 53, 58, 62), a + .1, 1.9, .06, .4, .4); ask_(S1('g2') + .03, .085, .17); a, b = st('y_nod'); q = NOD2[0]; vib_((57,), q + .10, .15, d=1.4); vib_((62,), q + .48, .18, d=2.2); X.add(cloth(.3), a + .2, .10); X.add(reverse_swell(np.asarray(strings((53, 60, 65, 69), 1.2, 3))[:, 0], .9, .4), T_GOLD - .9, .14)
# ================ March: the tune is whole ================
q = T_GOLD - .02; e_ = A('m1', 12) - .04; BM = (e_ - q) / 14; X.add(cymbals(2.4, 5, .5), q, .10); har((41, 53, 60, 65, 69, 72, 77, 81), q, .24, .025, 3.2); X.add(roar(3.0, 11, 80, 2), q + .30, .16); X.add(shouting('L10', 1.8, 13, n=16), S1('n6g') + .05, .10); seg(q, e_ + 4 * BM, -20.5, 14, BM, toots=1.0, r=.5, auto=[(q, -1), (S1('n6g') + .1, 1.5), (S0('m1') - .2, 0), (S0('m1') + .1, -6), (S0('m1') + 2.8, -6), (e_ - .1, -3), (e_ + 4 * BM, -4)], **{**BAND, 'perc': ('rail', 'shake', 'drum', 'claps')})      # the four toots are "on time"
a, b = st('m_board'); X.add(flaps10(.9, 2), S0('m1') + 1.5, .05); X.add(flaps10(.8, 3), A('m1', 12) - .55, .10); good(A('m1', 12) + .1, .08)
a, b = st('m_dad'); X.add(big_yawn(.6), a - .02, .05); q = S1('d1') + .06; X.add(laughter([.12 * i for i in range(6)], 'him', 4), q, .06, -.4); X.add(laughter([.13 * i for i in range(5)], 'him', 7, p0=330), q + .10, .06, .4)
a, b = st('m_pic'); x = polska10(0, 5, .42, .5, 1, 3); music(old_(np.asarray(x)), a + .1, b - a - .3, -29.0, None, .4, .6); q = A('m2', 9) - .1; X.add(sleigh(.4), q + .2, .03); toy_((77, 81), A('m2', 11), .06, .12)
a, b = st('m_roll'); m1 = st('m_ticket')[0]; seg(a, m1, -27.5, 0, .4433, lead=('acc', 'glock'), comp='uke', low_='upr', perc=('shake', 'block'), auto=[(a, 1), (S0('m3') + .2, -1), (A('m3', 8), -2), (m1 - .3, -3), (m1, -14)]); X.add(chewing(1.6), a + .2, .05); [tag_(A('m3', 12) - .1 + .12 * i, 420 + 50 * i, .07, .1) for i in range(4)]; [tag_(A('m3', 17) - .1 + .12 * i, 600 + 50 * i, .07, .4) for i in range(3)]; q = A('m3', 19); tag_(q, 520, .13, -.3); good(q + .1, .08, -.3)
a, b = st('m_ticket'); paper_(a + .3, .14); vib_((65, 69, 72, 74), a + .9, .06, .5, 2.0); a, b = st('m_s'); pen_(A('m4', 14) - .10, .40, .12, .2, 3); pen_(A('m4', 17) - .10, .40, .12, .1, 4); vl((50, 57, 60, 65), A('m4', 14), 1.9, .05, .4, .4); har((65, 69, 72, 74, 77), A('m4', 17) + .3, .11, .07)
a = st('m_gus')[0]; e_ = st('m_you')[0]; seg(a, e_, -29.5, 0, .47, lead=('clar',), comp='pah', low_='tuba', perc=('block',), auto=[(a, 0), (st('m_four')[0], 0), (e_ - .4, -3), (e_, -14)]); q = A('m5', 9) - .15; [X.add(tick(1500 + 16 * i), q + .03 * i, .022, -.6 + .08 * (i % 15)) for i in range(60)]; good(q + 1.9, .06); tag_(A('m5', 6) - .1, 440, .08, -.3)
a, b = st('m_early'); q = A('m5', 27) - .15; X.add(en(clack(1.5, 1.0, .5, .22, True), .05, .2), q, .06); X.add(toot10(.25), q, .06, -.4); gl(77, A('m5', 22) - .1, .06, .2); tag_(A('m5', 32) - .1, 500, .10); a, b = st('m_good'); pen_(A('m5', 37) - .15, .55, .13, .1, 6); good(A('m5', 40), .06); a, b = st('m_four'); q = A('m5', 45) - .22; pen_(q, .22, .16, .3, 7); pen_(q + .22, .20, .15, .3, 8); X.add(kaching(), q + .55, .10, .3)
a, b = st('m_you'); vl((46, 53, 58, 62, 65), a + .1, 2.2, .085, .5, .4); vl((43, 55, 58, 62, 67), a + 2.2, 1.0, .085, .4, .4); vl((41, 53, 57, 60, 65, 69), A('m6', 8), 2.6, .10, .25, .6); har((65, 69, 72, 77), A('m6', 8), .10, .07); vib_((69,), NODG[0] + .05, .07, d=1.0); vib_((74,), NODG[0] + .40, .08, d=1.4); vib_((69,), NODH[0] + .05, .06, d=1.0); vib_((74,), NODH[0] + .40, .07, d=1.6)
# ================ at home ================
a, b = st('m_next')[0], st('m_last')[1]; X.add(clock10(12, .92, .3), a + .2, .075, -.4); [M.add(reverb(norm(mbox(hz(m + 12), 2.4)), 2.4, .8, 4200, .6, 22), a + .5 + .84 * i, .080 if i < 8 else .07) for i, m in enumerate((74, 77, 74, 70, 72, 69, 65))]; paper_(A('m7', 5) - .1, .13, .4, .5)
q = A('m7', 17) - .05; X.add(shimmer([hz(m) for m in (77, 81)], .10, 1.4), q, .035); [vib_((65 - i % 2,), A('m7', 17) + 1.30 * (.25 + .5 * i), .085, d=1.2, pan=.25 * (-1) ** i, wet=.9) for i in range(6)]; X.add(paper_x := page10s(.7, 14, False, .2), A('m7', 23) + 1.0, .10, .4)
u0 = A('m7', 26) + 1.55; [X.add(whis10(.40, .90, 5 + i, .6), u0 + .56 * (i - .15), .11, .1) for i in range(4)]; vl((53, 60, 65, 69), u0, 2.2, .045, .6, .3)
if __name__ == '__main__':
    import sys
    k = int(.10 * SR); r_ = np.linspace(1, 0, k)[:, None].astype(np.float32); [m.b.__setitem__(slice(n - k, n), m.b[n - k:n] * r_) for m in (M, X, B)]
    if 'levels' in sys.argv: shot_levels(E, V, M, X, B, .80, 1.0)
    mixdown_long(E, 'L10', V, M, X, B, music=.80)
