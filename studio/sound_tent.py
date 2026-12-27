"""Sounds for a tent under the snow (Night 30): a blizzard one can cut off with a knife, the same storm through three feet of snow, tent cloth, a sleeping bag that turns over, a thumb piano and its small tune, a whisper made out of any voice, five kinds of Shh, a goat, somebody who comes up out of the snow."""
from sound_tide import *
def st2(x): return x if x.ndim == 2 else np.stack([x, x], 1)
def slow_(n, hz, seed, lo=0.0, hi=1.0):
    """A curve that wanders between lo and hi, about hz times a second."""
    r = np.random.default_rng(seed); k = max(4, int(n / SR * hz) + 4); p = r.uniform(0, 1, k); x = np.linspace(0, k - 1.001, n); i = x.astype(int); f = x - i; f = f * f * (3 - 2 * f); return lo + (hi - lo) * (p[i] * (1 - f) + p[np.minimum(i + 1, k - 1)] * f)
def reso_(x, f, bw):
    """A band whose middle f moves (an array of Hz): the howl in the wind."""
    n = len(x); y = np.zeros(n); B = 2048; w = np.hanning(2 * B); t = np.arange(2 * B)
    for a in range(0, n - 2 * B, B): fc = f[a + B]; y[a:a + 2 * B] += filt(x[a:a + 2 * B] * w, [max(40, fc - bw / 2), fc + bw / 2], 'band', 2)
    return y
def blizzard(d, seed=30, howl_=.30, low=.945, grit=.10, bw1=234.0, bw2=986.0, f1=(167, 330), f2=(285, 800), g1=2.52, g2=2.32, mod=.40, body=.19, sl=1.15, tilt=1.0, whistle_=.045):
    """A storm with snow in it: a body of low wind, two howls that climb and fall, a thin whistle round the poles, and fine snow. Two channels. (Settings from a search with the sound tagger: narrow howls are a siren to it.)"""
    n = int(d * SR); r = np.random.default_rng(seed); out_ = np.zeros((n, 2)); g = slow_(n, sl, seed + 1, 1 - mod, 1.0) * slow_(n, 3.1, seed + 2, .8, 1.0)
    for ch in (0, 1):
        w = r.normal(0, 1, n); lo_ = filt(w, [60, 380], 'band') * 1.15 * low * tilt + filt(w, [380, 1200], 'band') * body; h1 = reso_(r.normal(0, 1, n), slow_(n, sl, seed + 3, *f1), bw1) * g1 * slow_(n, 1.0, seed + 4, .15, 1.0); h2 = reso_(r.normal(0, 1, n), slow_(n, sl * 1.3, seed + 5, *f2), bw2) * g2 * slow_(n, 1.2, seed + 6, .0, 1.0); sn = filt(w, [2600, 8800], 'band') * .16 * slow_(n, 5.0, seed + 7, .3, 1.0) * grit; wh = reso_(r.normal(0, 1, n), slow_(n, 1.6, seed + 8, 700, 1250), 60) * whistle_ * 6 * slow_(n, 1.5, seed + 9, 0, 1.0) ** 2; out_[:, ch] = (lo_ + (h1 + h2) * howl_ + sn + wh) * g
    return out_ / np.abs(out_).max()
def flapping(d, seed=5, rate=13.0):
    """Tent cloth in a gale: soft claps, never two alike."""
    r = np.random.default_rng(seed); n = int(d * SR); y = np.zeros(n + SR); t = 0.0
    while t < d: k = int(t * SR); L_ = r.uniform(.05, .11); c_ = filt(r.normal(0, 1, int(L_ * SR)), [r.uniform(140, 320), r.uniform(1100, 2600)], 'band') * np.exp(-T(L_)[:int(L_ * SR)] / (L_ * .28)) * r.uniform(.25, 1); y[k:k + len(c_)] += c_; t += r.exponential(1 / rate) + .02
    return y[:n] / np.abs(y).max()
def through_snow(x, cut=230): return np.stack([filt(filt(x[:, i], cut), cut) for i in (0, 1)], 1) * 2.0
def rustle(d=.9, seed=60, lo=2434, hi=4495, dens=385):
    """Nylon that turns over: many tiny crackles in slow waves."""
    r = np.random.default_rng(seed); n = int(d * SR); e = slow_(n, 5.0, seed, .15, 1.0) * adsr(d, .08, .25); y = np.zeros(n + SR // 5)
    for _ in range(int(dens * d)): k = int(r.uniform(0, d) * SR); L_ = r.uniform(.006, .034); m = int(L_ * SR); y[k:k + m] += r.normal(0, 1, m) * np.hanning(m) * r.uniform(.2, 1) * e[min(n - 1, k)]
    b = r.normal(0, 1, n) * e; return peak1(filt(y[:n], [lo, hi], 'band') * 1.0 + filt(b, [lo * .8, hi * .7], 'band') * .16)
def kal(f, d=1.3, seed=1, hard=.5):
    """One tongue of a thumb piano."""
    t = T(d); r = np.random.default_rng(int(f) + seed); y = np.sin(2 * np.pi * f * t) * np.exp(-t / .38) + .16 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t / .20) + .24 * np.sin(2 * np.pi * f * 5.42 * t) * np.exp(-t / .045) + .10 * np.sin(2 * np.pi * f * 9.1 * t) * np.exp(-t / .02); k = int(.02 * SR); y[:k] += filt(r.normal(0, 1, k), [500, 3200], 'band') * np.linspace(1, 0, k) * .30 * hard; b = np.sin(2 * np.pi * 168 * t) * np.exp(-t / .05) * .22; return (y + b) * np.clip(t / .0015, 0, 1) * np.clip((d - t) / .05, 0, 1) * .8
D3, E3, F3, G3, A3, B3, C4, D4_, E4, F4, G4_, A4, B4_, C5, D5_, E5, F5, A5 = 146.83, 164.81, 174.61, 196.0, 220.0, 246.94, 261.63, 293.66, 329.63, 349.23, 392.0, 440.0, 493.88, 523.25, 587.33, 659.26, 698.46, 880.0
TENT = [D4_, 0, F4, 0, A4, 0, G4_, F4,  E4, 0, 0, A3, 0, 0, C4, 0,  D4_, 0, F4, 0, A4, 0, C5, A4,  G4_, 0, E4, 0, D4_, 0, 0, 0]
LOW30 = [D3 / 2, 0, 0, 0, A3 / 2, 0, 0, 0,  A3 / 2, 0, 0, 0, E3 / 2, 0, 0, 0,  D3 / 2, 0, 0, 0, F3 / 2, 0, 0, 0,  G3 / 2, 0, 0, 0, D3 / 2, 0, A3 / 2, 0]
def tenttune(k0=0, k1=32, e=.19, major=False, low=1.0, up=1.0, swing=.16, lead=True, comp=0.0, seed=1):
    """The tune of the tent, step k0 to k1 (eighths), on a thumb piano and a plucked bass. major: the morning."""
    M_ = {F4: 369.99, C5: 554.37, C4: 277.18, F3 / 2: 92.5} if major else {}; m = Mix((k1 - k0) * e + 1.8)
    for k in range(k0, k1):
        t = (k - k0) * e + (swing * e if k % 2 else 0); f = TENT[k % 32]; b = LOW30[k % 32]
        if f and lead: f = M_.get(f, f) * up; m.add(kal(f, 1.3, k, .5), t, .50, .16 * np.sin(k * 1.3))
        if b and low: m.add(upright(M_.get(b, b), .55), t, .62 * low, 0)
        if comp and k % 4 == 2: [m.add(kal(q * up, .5, k, .2), t + .01 * i, .16 * comp, .3 * (-1) ** i) for i, q in enumerate((D4_, 369.99 if major else F4, A4))]
        if major and k % 2 == 1: m.add(filt(white(.05), 5200, 'high') * decay(.05, .012), t, .05, .3)
    return reverb(m.b, .9, .20, 4600, .16, 5)[:len(m.b)]
def whisper(x, sr=SR, breath=1.0):
    """The same words without a voice in them."""
    try: import pyworld as pw
    except ImportError: import subprocess, sys; subprocess.run([sys.executable, '-m', 'pip', 'install', '--break-system-packages', '--root-user-action=ignore', '-q', 'pyworld'], check=True); import pyworld as pw
    y = resample_poly(np.asarray(x, np.float64), 1, 2); s = sr // 2; f0, t = pw.harvest(y, s, f0_floor=70, f0_ceil=400); sp = pw.cheaptrick(y, f0, t, s); w = pw.synthesize(np.zeros_like(f0), sp, np.ones_like(sp), s, 5.0); w = resample_poly(w, 2, 1); w = filt(w, 260, 'high') + .55 * filt(w, 1800, 'high') * breath; n = min(len(w), len(x)); out_ = np.zeros(len(x)); out_[:n] = w[:n]; return out_ / (np.abs(out_).max() + 1e-9) * np.abs(x).max()
def shush(ep, voice='am_fenrir', d=.55, seed=2, up=1.0, text='Hush.'):
    """Shh, as this voice does it: the sound at the end of its "hush", made as long as one likes. up: a smaller or a bigger mouth. (Noise that was only filtered was "Sanding" to the tagger.)"""
    a = spoken(ep, 'hush_' + voice.replace('+', '_'), text, voice, .9); N = 1024; W_ = np.hanning(N); fr = np.fft.rfftfreq(N, 1 / SR); P = np.array([np.abs(np.fft.rfft(a[i:i + N] * W_)) ** 2 for i in range(0, len(a) - N, 256)]); hf = P[:, (fr > 1900) & (fr < 9000)].sum(1) / (P.sum(1) + 1e-9); en = P.sum(1); ok = (hf > .75) & (en > en.max() * 1e-4); ok[:len(ok) // 3] = False; sp = np.sqrt(P[ok].mean(0)) if ok.sum() > 2 else np.exp(-((fr - 3600) / 1900) ** 2)
    r = np.random.default_rng(seed); n = int(d * SR); F = np.fft.rfft(r.normal(0, 1, n)); f = np.fft.rfftfreq(n, 1 / SR); y = np.fft.irfft(F * np.interp(f / up, fr, sp), n); t = np.arange(n) / SR; e = np.clip(t / .045, 0, 1) ** .7 * np.clip((d - t) / (d * .55), 0, 1) ** 1.2 * (1 + .10 * slow_(n, 14, seed, -1, 1)); return peak1(y * e)
def bleat(ep, k=1.0, tr=10.66, dep=.668, ps=1.047, vib=.044, hp=268.0, pw=.70):
    """What a goat has to say: a voice that says "Mehh!", and a throat that shakes it ("Bleat" .59, "Sheep" .38). k: higher is a smaller goat."""
    a = spoken(ep, 'meh', 'Mehh!', 'am_echo', .75); i = np.where(np.abs(a) > .02)[0]; a = a[i[0]:i[-1]]; ps = ps * k; t = np.arange(int(len(a) / ps)) / SR; q = .5 - .5 * np.cos(2 * np.pi * tr * t); pos = np.cumsum(ps * (1 + vib * (q - .5) * 2)); return peak1(filt(np.interp(pos, np.arange(len(a)), a, right=0) * (1 - dep * q ** pw), hp, 'high'))
def snowpop(f=D4_, seed=1):
    """Somebody comes up out of the snow."""
    x = np.zeros(int(.9 * SR)); a = filt(white(.16), [300, 2600], 'band') * decay(.16, .035, .002); b = kal(f * 2, .8, seed, .3) * .55; c_ = sweep(150, 340, .07) * decay(.07, .03) * .7; x[:len(a)] += a * .8; x[int(.012 * SR):int(.012 * SR) + len(b)] += b; x[:len(c_)] += c_; return x
def chewing(d=1.0, rate=3.6, seed=4):
    """A goat and a book."""
    r = np.random.default_rng(seed); x = np.zeros(int((d + .3) * SR)); t = 0.0; i = 0
    while t < d: y = peak1(filt(rustle(r.uniform(.13, .20), seed + i, 1200, 6500, 260), 900, 'high')) * r.uniform(.6, 1); k = int(t * SR); m = min(len(y), len(x) - k); x[k:k + m] += y[:m]; t += r.uniform(.85, 1.15) / rate; i += 1
    return x
def marching(d, n=8, seed=6, rate=1.9):
    """Eight people who walk in fresh snow, not in step."""
    r = np.random.default_rng(seed); out_ = np.zeros((int((d + .4) * SR), 2))
    for j in range(n):
        t = r.uniform(0, .5); g = r.uniform(.35, 1); p = r.uniform(-.8, .3)
        while t < d: y = np.concatenate([crunch(r.uniform(.10, .15)), crunch(.07) * .5]) * g; k = int(t * SR); m = min(len(y), len(out_) - k); out_[k:k + m, 0] += y[:m] * min(1, 1 - p); out_[k:k + m, 1] += y[:m] * min(1, 1 + p); t += r.uniform(.92, 1.08) / rate
    return out_ / np.abs(out_).max()
