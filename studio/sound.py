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
