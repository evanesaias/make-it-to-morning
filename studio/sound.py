"""Small synth: every sound is generated here, so nothing is licensed or borrowed."""
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly, fftconvolve
SR = 48000
rng = np.random.default_rng(7)
def T(d): return np.arange(int(d * SR)) / SR
def filt(x, f, kind='low', o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def white(d): return rng.normal(0, 1, int(d * SR))
def adsr(d, a=.005, r=.1, p=1.0):
    t = T(d); return np.clip(t / a, 0, 1) * np.clip((d - t) / r, 0, 1) ** p
def decay(d, tau, a=.002): t = T(d); return np.clip(t / a, 0, 1) * np.exp(-t / tau) * np.clip((d - t) / .01, 0, 1)
def sweep(f0, f1, d, p=1.0): t = T(d) / d; return np.sin(2 * np.pi * np.cumsum(f0 * (f1 / f0) ** (t ** p)) / SR)
def tone(f, d, h=(1,)): t = T(d); return sum(a * np.sin(2 * np.pi * f * (i + 1) * t) for i, a in enumerate(h))
class Mix:
    def __init__(s, d): s.n = int(d * SR); s.b = np.zeros((s.n, 2))
    def add(s, x, t, g=1.0, pan=0.0):
        i = int(t * SR); x = np.asarray(x)
        if x.ndim == 1: x = np.stack([x * min(1, 1 - pan), x * min(1, 1 + pan)], 1)
        if i < 0: x = x[-i:]; i = 0
        m = min(len(x), s.n - i)
        if m > 0: s.b[i:i + m] += x[:m] * g
def reverb(x, d=1.8, tau=.5, lo=5000, wet=.3, seed=1):
    r = np.random.default_rng(seed); t = T(d); out = []
    for ch in (0, 1): ir = filt(r.normal(0, 1, len(t)) * np.exp(-t / tau), lo); ir /= np.sqrt((ir ** 2).sum()); y = x if x.ndim == 1 else x[:, ch]; out.append(fftconvolve(y, ir)[:len(y) + int(d * SR)])
    w = np.stack(out, 1); dry = np.zeros_like(w); dry[:len(x)] = x[:, None] if x.ndim == 1 else x
    return dry + wet * w
# ---- one-shots ----
def boom(d=1.6, f=52): return (sweep(f * 2.6, f * .72, d, .28) * decay(d, .42) + filt(white(d), 180) * decay(d, .09) * 1.4)
def whoosh(d=.35, up=True):
    n = white(d); t = T(d) / d; e = np.sin(np.pi * t ** (1.6 if up else .6)) ** 2; return filt(n, [500, 5200], 'band') * e
def pop(f=520): return sweep(f, f * 2.1, .09) * decay(.09, .03)
def ding(f=1318.5): d = 1.1; return sum(a * tone(f * m, d) * decay(d, q) for m, a, q in ((1, 1, .34), (2, .45, .2), (3.01, .2, .1), (1.5, .5, .3)))
def buzz(): d = .22; return np.tanh(tone(116, d, (1, .7, .5, .4)) * 2) * adsr(d, .004, .08)
def tick(f=2100): d = .06; return (tone(f, d) + .6 * tone(f * 1.52, d)) * decay(d, .011) + filt(white(d), 3000, 'high') * decay(d, .004) * .5
def crunch(d=.17): n = white(d) * (rng.random(int(d * SR)) > .55); return filt(n, [350, 3600], 'band') * adsr(d, .012, .1, 1.6)
def step(): return filt(np.concatenate([crunch(.11), np.zeros(int(.02 * SR)), crunch(.09) * .6]), 2400)
def click(f=1500): d = .03; return filt(white(d), [f * .6, f * 2], 'band') * decay(d, .005) * 2.2
def heart(): return np.concatenate([sweep(78, 44, .16) * decay(.16, .06), np.zeros(int(.07 * SR)), sweep(70, 40, .18) * decay(.18, .06) * .75])
def ice(d=2.2, f=2600):  # lake ice sings: a fast falling chirp with a long tail
    return reverb(sweep(f, 90, .42, .33) * decay(.42, .11), 2.4, .7, 4200, .55, 3)
def crackle(d, dens=60):
    x = np.zeros(int(d * SR))
    for t in rng.random(int(dens * d)) * d: k = click(rng.uniform(2500, 6000)) * rng.uniform(.2, 1); i = int(t * SR); m = min(len(k), len(x) - i); x[i:i + m] += k[:m]
    return x
def dtmf(a, b, d=.10): return (tone(a, d) + tone(b, d)) * adsr(d, .004, .01) * .5
def motor(d, f0=27, f1=27, rough=.5):
    f = np.linspace(f0, f1, int(d * SR)); ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(ph * k + k) / k ** .8 for k in range(1, 12)); am = .65 + .35 * np.sin(ph * .5); return filt(np.tanh(x * am * .8) + filt(white(d), 500) * rough, 620)
def horn(d=.7): return filt(np.tanh(sum(tone(f, d, (1, .7, .5, .35, .25)) for f in (233, 293.7, 349.2)) * .6), 2600) * adsr(d, .03, .12)
def pad(freqs, d, a=1.0, r=1.2, cut=900, det=.004):
    t = T(d); L_, R_ = 0, 0
    for i, f in enumerate(freqs):
        for s in (-1, 1): 
            ph = 2 * np.pi * f * (1 + s * det) * t + i * 1.7 + s; w = sum(np.sin(ph * k) / k for k in range(1, 9)); L_ = L_ + w * (.65 if s < 0 else .35); R_ = R_ + w * (.35 if s < 0 else .65)
    e = np.clip(t / a, 0, 1) * np.clip((d - t) / r, 0, 1); return np.stack([filt(L_, cut) * e, filt(R_, cut) * e], 1) / len(freqs)
def pluck(f, d=.5, cut=1800): return filt(tone(f, d, (1, .6, .45, .3, .2, .12)), cut) * decay(d, .13)
def bass(f, d=.24): return np.tanh(filt(tone(f, d, (1, .5, .33, .25)), 420) * 1.5) * decay(d, .10, .004)
# ---- metal, machines, bells ----
def clunk(f=170, d=1.2):  # something heavy and metal stops
    return sum(a * tone(f * m, d) * decay(d, q) for m, a, q in ((1, 1, .16), (2.41, .6, .11), (4.13, .45, .07), (6.7, .25, .04))) + filt(white(d), [200, 2400], 'band') * decay(d, .035) * 1.6
def creak(d=1.2, f0=180, f1=240, seed=2):  # cable or hinge under load
    r = np.random.default_rng(seed); n = int(d * SR); g = np.interp(np.arange(n), np.linspace(0, n, 9), r.uniform(.75, 1.25, 9)) * np.linspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(g) / SR
    x = np.sign(np.sin(ph)) * (.5 + .5 * np.sin(ph * .13)) + filt(white(d), [600, 2600], 'band') * .5; return filt(x, [260, 2600], 'band') * adsr(d, .15, .35)
def slide(d=.6):  # lift doors
    n = int(d * SR); return (filt(white(d), [300, 2600], 'band') * (.6 + .4 * np.sin(2 * np.pi * 23 * T(d))) + motor(d, 34, 30, .8) * .8) * adsr(d, .05, .08)
def static(d=.4, dens=220): return (filt(white(d), [900, 5000], 'band') * .5 + crackle(d, dens) * .6) * adsr(d, .01, .06)
def mbox(f, d=1.3):  # one tine of a music box
    return sum(a * tone(f * m, d) * decay(d, q, .001) for m, a, q in ((1, 1, .42), (2.0, .28, .22), (3.98, .22, .09), (6.6, .10, .04)))
def jingle(d=.35, seed=5): r = np.random.default_rng(seed); return filt(sum(tone(f, d) * r.uniform(.4, 1) for f in r.uniform(5200, 9800, 9)) * decay(d, .07), 4000, 'high') / 4
def steps(n, gap, f=900):  # boots on a hard floor
    x = np.zeros(int((n * gap + .5) * SR)); s = filt(white(.12), f) * decay(.12, .022) * 2 + np.pad(sweep(110, 55, .10) * decay(.10, .03), (0, int(.12 * SR) - int(.10 * SR)))
    for i in range(n): j = int(i * gap * SR); x[j:j + len(s)] += s * (1 if i % 2 else .8)
    return x
def tape_stop(x, d):  # the last d seconds slow down to nothing
    n = int(d * SR); k = len(x) - n; u = np.linspace(0, 1, n); pos = k + np.cumsum((1 - u) ** 1.3) ; tail = np.interp(pos, np.arange(len(x)), x) * (1 - u) ** .4; return np.concatenate([x[:k], tail])
def reverse_swell(x, d=1.0, tau=.35):  # a ghost of the line that rises into it. Add it at t0 - d
    y = x[::-1]; w = reverb(y, d, tau, 4200, 1.0, 11); w[:len(y)] -= y[:, None]; return w[::-1]
# ---- voices in, everything out ----
ROOM = {'narrator': (.5, .09, 4500, .05), 'book': (1.2, .30, 3800, .16), 'ruth': (.35, .06, 5000, .04), 'speaker': (.4, .06, 4200, .10), 'mechanic': (1.1, .24, 3600, .15)}
GAIN = {'book': 1.0, 'ruth': 1.05, 'driver': 1.05, 'dispatcher': .82, 'speaker': .92, 'mechanic': 1.05}
EFFECT = {}      # who -> function(samples): what happens to a voice on its way to us, e.g. EFFECT['man'] = behind_door
def put_voices(E, V):
    out = {}
    for o in E.L.values():
        x, sr = sf.read(o.wav); x = resample_poly(x, SR, sr); act = np.abs(x) > .02; x = x / np.sqrt((x[act] ** 2).mean()) * .15
        if o.who == 'narrator': x = x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
        if o.who in EFFECT: r0 = np.sqrt((x[act] ** 2).mean()); x = EFFECT[o.who](x); x = x * r0 / np.sqrt((x[act] ** 2).mean())
        x = x * GAIN.get(o.who, 1.0); pk = np.tanh(x * 1.7) / 1.7 * 1.08; out[o.key] = pk; V.add(reverb(pk, *ROOM[o.who]) if o.who in ROOM else pk, o.t0)
    return out
def smooth(x, s=.06): return filt(np.concatenate([np.full(SR, x[0]), x]), 1 / (2 * np.pi * s), 'low', 1)[SR:]
def by_shot(E, levels, default=0.0):  # a level per shot, as one curve
    n = int(E.TOTAL * SR); e = np.zeros(n)
    for (a, f), b in zip(E.SHOTS, E.STARTS[1:]): e[int(a * SR):int(b * SR)] = levels.get(f.__name__, default)
    return smooth(e)
def mixdown(E, ep, V, M, X, B, music=.62, fx=1.02):
    n = V.n; vo = V.b; e = np.sqrt(np.maximum(1e-9, filt((vo ** 2).sum(1), 6, 'low', 1))); duck = 1 / (1 + (e / .05) ** 1.3 * .95); duck = np.minimum(duck, np.roll(duck, -int(.05 * SR)))[:, None]
    rest = M.b * music * (.40 + .60 * duck) + X.b * fx * (.52 + .48 * duck) + B.b * (.30 + .70 * duck); mix = vo + rest
    print('peak before limiting', round(np.abs(mix).max(), 2)); peaks(mix); mix = np.tanh(mix * 1.5) / 1.5; k = int((E.TOTAL - .025) * SR); mix[k:] *= np.linspace(1, 0, n - k)[:, None]
    sf.write(f'audio/{ep}/mix_raw.wav', mix.astype(np.float32), SR); sp = lambda q: filt(q[:, 0], [300, 4000], 'band'); db = lambda a, b: 20 * np.log10(np.sqrt((a ** 2).mean()) / np.sqrt((b ** 2).mean()))
    for o in E.L.values():
        i, j = int(o.t0 * SR), int(o.t1 * SR); on = np.zeros(j - i, bool)     # judged only while somebody is speaking, not in the pauses
        for _, a, b in o.words: on[int(a * SR) - i:int(b * SR) - i] = True
        print(f"{o.key:7s} voice over everything else: {db(vo[i:j][on], rest[i:j][on]):5.1f} dB   in the speech band: {db(sp(vo[i:j])[on], sp(rest[i:j])[on]):5.1f} dB")
    r = lambda x: round(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9), 1); print('rms dB  voice', r(vo), ' music', r(M.b * music), ' effects', r(X.b * fx), ' bed', r(B.b))
# ---- night outdoors ----
def crickets(d, seed=4, n=5):
    r = np.random.default_rng(seed); out_ = np.zeros((int(d * SR), 2))
    for k in range(n):
        f = r.uniform(3900, 5200); per = r.uniform(.38, .62); pan = r.uniform(-.9, .9); g = r.uniform(.4, 1); p = tone(f, .018) * adsr(.018, .004, .008); ch = np.concatenate([np.concatenate([p, np.zeros(int(.014 * SR))]) for _ in range(3 + k % 2)]); t = r.uniform(0, per)
        while t < d - .2:
            i = int(t * SR); a = g * r.uniform(.7, 1); out_[i:i + len(ch), 0] += ch * a * min(1, 1 - pan); out_[i:i + len(ch), 1] += ch * a * min(1, 1 + pan); t += per * r.uniform(.96, 1.05)
    return out_ / 2
def owl(f=392): h = lambda f, d: (sweep(f, f * .9, d) + .25 * sweep(2 * f, 1.8 * f, d) + filt(white(d), [f * .8, f * 1.3], 'band', 1) * .4) * adsr(d, .06, .12); return np.concatenate([h(f, .20), np.zeros(int(.10 * SR)), h(f * .94, .55)])
def growl(d=1.2, f0=34, f1=46, bite=.5, seed=3):
    r = np.random.default_rng(seed); n = int(d * SR); f = np.linspace(f0, f1, n) * (1 + .06 * np.interp(np.arange(n), np.linspace(0, n, 24), r.normal(0, 1, 24))); ph = 2 * np.pi * np.cumsum(f) / SR; pulse_ = np.clip(np.sin(ph), 0, 1) ** 3
    x = (filt(white(d), [90, 700], 'band') * 2.2 + filt(white(d), [700, 2600], 'band') * bite) * (.12 + pulse_) + np.tanh(sum(np.sin(ph * k) / k for k in (2, 3, 4, 5)) * 1.4) * .22; return filt(np.tanh(x * 1.3), [70, 3200], 'band') * adsr(d, .12, .3)
def hiss(d=.6): return filt(white(d), [1500, 7000], 'band') * adsr(d, .06, .35) * (.7 + .3 * np.sin(2 * np.pi * 31 * T(d)))
def snap(): return reverb(np.concatenate([click(1900) * 1.4, np.zeros(int(.018 * SR)), click(900), filt(white(.05), [600, 3000], 'band') * decay(.05, .012)]), 1.2, .32, 3800, .55, 9)
def drum(f=78, d=.55): return sweep(f * 1.9, f, d, .35) * decay(d, .13) + filt(white(d), 900) * decay(d, .018) * .9
def flute(f, d=1.4): v = 1 + .006 * np.sin(2 * np.pi * 4.8 * T(d)) * np.clip(T(d) / .5, 0, 1); ph = 2 * np.pi * np.cumsum(f * v) / SR; return (np.sin(ph) + .22 * np.sin(2 * ph) + .08 * np.sin(3 * ph) + filt(white(d), [f * .9, f * 2.4], 'band', 1) * .35) * adsr(d, .14, .45)
def bird(f=3200, seed=1):
    r = np.random.default_rng(seed); return np.concatenate([np.concatenate([sweep(f * r.uniform(.8, 1.3), f * r.uniform(.8, 1.3), .07) * adsr(.07, .01, .03), np.zeros(int(r.uniform(.02, .07) * SR))]) for _ in range(int(r.integers(3, 7)))])
def thump(f=60): return sweep(f * 1.7, f, .22) * decay(.22, .055) + filt(white(.22), 420) * decay(.22, .03) * .8
# ---- Christmas, alarms, fire engine ----
def sleigh(d=.42, seed=1, bright=1.0):
    """One shake of a strap of sleigh bells: many small bells, each a little late."""
    r = np.random.default_rng(seed); out_ = np.zeros((int(d * SR), 2)); t = T(d)
    for _ in range(26):
        f = r.uniform(2500, 7600) * bright; dl = r.exponential(.012); k = int(dl * SR); y = np.zeros(len(t)); m = len(t) - k; tt_ = t[:m]; y[k:] = (np.sin(2 * np.pi * f * tt_) + .5 * np.sin(2 * np.pi * f * 1.51 * tt_)) * np.exp(-tt_ / r.uniform(.035, .12)) * np.clip(tt_ / .001, 0, 1); p = r.uniform(-.6, .6); out_[:, 0] += y * (1 - p); out_[:, 1] += y * (1 + p)
    return out_ / 14
def sleigh_run(d, step_=.25, pat=(1, .42, .66, .42), seed=1, fade=(.0, .0)):
    """Sleigh bells at a trot for d seconds. fade: seconds of fade in and out."""
    out_ = np.zeros((int(d * SR), 2)); i = 0
    while i * step_ < d - .05:
        x = sleigh(.42, seed + i % 7) * pat[i % len(pat)]; k = int(i * step_ * SR); m = min(len(x), len(out_) - k); out_[k:k + m] += x[:m]; i += 1
    t = T(d)[:len(out_)]; e = np.clip(t / max(1e-3, fade[0]), 0, 1) * np.clip((d - t) / max(1e-3, fade[1]), 0, 1); return out_ * e[:, None]
def beeper(d=.10, f=2900): return (tone(f, d, (1, .22, .10))) * adsr(d, .004, .012)
def muffled(x, f=1500): return filt(filt(x, f), f)
def tear(d=.5, seed=2):  # thick paper ripped open
    r = np.random.default_rng(seed); n = int(d * SR); g = np.interp(np.arange(n), np.linspace(0, n, 40), r.uniform(.2, 1, 40) ** 2); return (filt(white(d), [900, 7500], 'band') * g + crackle(d, 260) * .5) * adsr(d, .01, .12)
def siren(d, f0=560, f1=1250, per=1.5):  # a rising and falling wail
    t = T(d); f = f0 + (f1 - f0) * (.5 - .5 * np.cos(2 * np.pi * t / per)); ph = 2 * np.pi * np.cumsum(f) / SR; return filt(np.tanh((np.sin(ph) + .4 * np.sin(2 * ph) + .2 * np.sin(3 * ph)) * 1.2), 3200) * adsr(d, .15, .4)
def bell(f=196, d=3.2):  # church or hall clock striking
    return sum(a * tone(f * m, d) * decay(d, q, .002) for m, a, q in ((.5, .5, 1.3), (1, 1, 1.0), (1.19, .55, .7), (1.5, .35, .55), (2.0, .6, .5), (2.74, .3, .3), (4.07, .16, .16)))
def cork(): return np.concatenate([sweep(240, 900, .05, .6) * adsr(.05, .002, .012) * 1.2, filt(white(.10), [300, 2600], 'band') * decay(.10, .02)])
def tuba(f=58, d=.7): return filt(np.tanh(tone(f, d, (1, .8, .6, .42, .3, .2)) * 1.2), 700) * adsr(d, .03, .22)
def snowslide(d=1.0): return filt(white(d), [250, 2600], 'band') * adsr(d, .04, .8, 1.8)
def peaks(x, top=8, win=.25):
    """Where the mix is loudest: time and level, to find effects that would be crushed by the limiter."""
    m = np.abs(x).max(1); w = int(win * SR); k = len(m) // w; v = m[:k * w].reshape(k, w).max(1); print('loudest:', ', '.join(f'{i * win:.2f}s {v[i]:.2f}' for i in np.argsort(-v)[:top]))
# ---- spring night, bears, camp things ----
def peepers(d, seed=3, n=9):
    """Little frogs in a wet meadow: short rising peeps from many places."""
    r = np.random.default_rng(seed); out_ = np.zeros((int(d * SR), 2))
    for k in range(n):
        f = r.uniform(2350, 3050); per = r.uniform(.85, 1.6); pan = r.uniform(-.95, .95); g = r.uniform(.25, 1); p = sweep(f * .90, f * 1.05, .11, .7) * adsr(.11, .02, .05); t = r.uniform(0, per)
        while t < d - .2: i = int(t * SR); a = g * r.uniform(.6, 1); out_[i:i + len(p), 0] += p * a * min(1, 1 - pan); out_[i:i + len(p), 1] += p * a * min(1, 1 + pan); t += per * r.uniform(.88, 1.14)
    return out_ / 2
def bear_breath(d=1.5, out=True, seed=1):
    """One slow breath of a big animal."""
    r = np.random.default_rng(seed); n = int(d * SR); x = filt(r.normal(0, 1, n), [130, 620], 'band') * 1.6 + filt(r.normal(0, 1, n), [620, 1700], 'band') * .35; fl = 1 + .35 * np.sin(2 * np.pi * np.cumsum(np.linspace(23, 17, n)) / SR); rum = np.tanh(sum(np.sin(2 * np.pi * np.cumsum(np.linspace(52, 41, n)) / SR * k) / k for k in range(1, 6))) * .30
    return (x * fl + (rum if out else 0)) * adsr(d, d * (.25 if out else .55), d * (.6 if out else .3), 1.4)
def huff(): return (filt(white(.24), [160, 1100], 'band') * 1.4 + sweep(120, 62, .24) * .5) * decay(.24, .06, .012)
def sniff(n=3, seed=2):
    r = np.random.default_rng(seed); return np.concatenate([np.concatenate([filt(white(.13), [900 + 200 * i, 3600], 'band') * adsr(.13, .05, .05), np.zeros(int(r.uniform(.05, .10) * SR))]) for i in range(n)])
def small_yawn(d=1.05):
    """A cub opens its mouth: a thin voice that goes up and then falls away."""
    t = T(d) / d; f = 430 + 420 * np.sin(np.pi * np.clip(t * 1.15, 0, 1)) ** 1.2 - 150 * t; f = f * (1 + .012 * np.sin(2 * np.pi * 7 * T(d))); ph = 2 * np.pi * np.cumsum(f) / SR; v = sum(np.sin(ph * k) / k ** 1.25 for k in range(1, 9)); br = filt(white(d), [900, 4200], 'band') * .30
    w = np.clip((t - .1) / .35, 0, 1) * np.clip((1 - t) / .35, 0, 1); return (filt(v, 900) * (1 - .5 * w) + filt(v, [700, 2600], 'band') * w + br * (.4 + .6 * w)) * adsr(d, .10, .34, 1.3) * .5
def scribble(d=.30, seed=4): r = np.random.default_rng(seed); n = int(d * SR); g = np.abs(np.sin(np.cumsum(np.interp(np.arange(n), np.linspace(0, n, 12), r.uniform(50, 130, 12))) / SR * np.pi)); return filt(white(d), [1700, 6500], 'band') * (.25 + g) * adsr(d, .012, .05)
def zipper(d=.7, up=True):
    n = int(d * SR); rate = np.linspace(38, 120, n) if up else np.linspace(110, 40, n); ph = np.cumsum(rate) / SR; saw = 1 - (ph % 1); lo, hi = (1200, 5200); x = white(d) * saw ** 3; a, b = filt(x, [lo, 2600], 'band'), filt(x, [2600, hi], 'band'); m = np.linspace(0, 1, n) if up else np.linspace(1, 0, n); return (a * (1 - m) + b * m + .10 * np.sin(2 * np.pi * np.cumsum(rate * 6) / SR)) * adsr(d, .03, .06)
def clank(f=310, d=1.0): return reverb(sum(a * tone(f * m, d) * decay(d, q, .001) for m, a, q in ((1, .9, .20), (1.73, .7, .17), (2.62, .55, .13), (4.21, .4, .09), (6.4, .28, .05))) + filt(white(d), [500, 5200], 'band') * decay(d, .018) * 1.6, .9, .22, 5200, .30, 5)
def hooves(d, bpm=430):  # three beats and a gap
    x = np.zeros(int((d + .3) * SR)); g = 60 / bpm; t = 0; k = 0
    while t < d:
        if k % 4 != 3: h = np.concatenate([filt(white(.05), [500, 2400], 'band') * decay(.05, .010) * 1.4, np.zeros(int(.05 * SR))]) + sweep(190, 90, .10) * decay(.10, .024) * 1.2; i = int(t * SR); x[i:i + len(h)] += h * (1, .75, .9, 0)[k % 4]
        t += g; k += 1
    return x[:int(d * SR)]
def crowd(d, seed=6): r = np.random.default_rng(seed); n = int(d * SR); e = np.interp(np.arange(n), np.linspace(0, n, 16), r.uniform(.6, 1, 16)); return sum(filt(r.normal(0, 1, n), [f, f * 1.7], 'band') * a for f, a in ((420, 1), (800, .8), (1500, .45))) * e * adsr(d, .10, .25)
def brush(d, rate=8.3): return filt(white(d), [1500, 6200], 'band') * np.abs(np.sin(np.pi * rate * T(d))) ** 1.5 * adsr(d, .05, .1)


# ---- long videos: the same mix in pieces, so nine minutes fit in memory ----
class LongMix(Mix):
    def __init__(s, d): s.n = int(d * SR); s.b = np.zeros((s.n, 2), np.float32)
def mixdown_long(E, ep, V, M, X, B, music=.62, fx=1.0, bed=1.0, piece=30, want=9.0, most=9.0):
    """Like mixdown, a piece at a time. A line that is less than `want` dB over the rest in the speech band gets the rest turned down under its words (at most `most` dB)."""
    n = V.n; e = np.sqrt(np.maximum(1e-9, filt((V.b.astype(np.float64) ** 2).sum(1), 6, 'low', 1))); duck = (1 / (1 + (e / .05) ** 1.3 * .95)).astype(np.float32); duck = np.minimum(duck, np.roll(duck, -int(.05 * SR))); rest = np.zeros((n, 2), np.float32); pk = 0; del e
    for a in range(0, n, piece * SR):
        s = slice(a, min(n, a + piece * SR)); d = duck[s][:, None]; rest[s] = M.b[s] * music * (.40 + .60 * d) + X.b[s] * fx * (.52 + .48 * d) + B.b[s] * bed * (.30 + .70 * d)
    sp = lambda q: filt(q[:, 0].astype(np.float64), [300, 4000], 'band'); db = lambda a, b: 20 * np.log10(np.sqrt((a ** 2).mean()) / (np.sqrt((b ** 2).mean()) + 1e-9))
    def score(o):
        i, j = int(o.t0 * SR), int(o.t1 * SR); on = np.zeros(j - i, bool)
        for _, a, b in o.words: on[int(a * SR) - i:int(b * SR) - i] = True
        return db(sp(V.b[i:j])[on], sp(rest[i:j])[on])
    dip = np.zeros(n, np.float32)
    for o in E.L.values():
        q = score(o)
        if q < want:
            g = min(most, want - q); print(f"{o.key:7s} was {q:5.1f} dB, music and effects {g:.1f} dB lower under its words")
            for _, a, b in o.words: i, j = max(0, int((a - .05) * SR)), min(n, int((b + .06) * SR)); dip[i:j] = np.maximum(dip[i:j], g)
    dip = np.maximum(smooth(dip, .035), 0).astype(np.float32); rest *= (10 ** (-dip / 20))[:, None]
    with sf.SoundFile(f'audio/{ep}/mix_raw.wav', 'w', SR, 2, 'FLOAT') as f:
        for a in range(0, n, piece * SR):
            s = slice(a, min(n, a + piece * SR)); m = V.b[s] + rest[s]; pk = max(pk, float(np.abs(m).max())); f.write((np.tanh(m * 1.5) / 1.5).astype(np.float32))
    print('peak before limiting', round(pk, 2)); peaks(V.b + rest, 12); low = 99
    for o in E.L.values(): q = score(o); low = min(low, q); print(f"{o.key:7s} speech band {q:5.1f} dB" + ('   <-- too close' if q < 6 else '')) if q < 7.5 else None
    print('closest line', round(low, 1), 'dB'); r = lambda x: round(20 * np.log10(np.sqrt((x.astype(np.float64) ** 2).mean()) + 1e-9), 1); print('rms dB  voice', r(V.b), ' music', r(M.b * music), ' effects', r(X.b * fx), ' bed', r(B.b * bed))
