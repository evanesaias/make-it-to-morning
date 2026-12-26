"""Sounds of a small cold river (night 28), and a tune made of wood: marimba, wood blocks, a hollow log and a bass that has something in mind."""
from sound_run import *
from sound_raft import rubbery, hullhit

def riverrun(d, seed=8, near=1.0, dens=46.0, lo=260.0, hi=1500.0, hiss=.30, bub=.62):
    """A river that runs over stones: a soft rush that never quite repeats, and a great many small round drops in it. near: how close; dens: drops a second."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; out_ = np.zeros((n, 2))
    for ch in (0, 1):
        w = filt(r.normal(0, 1, n), [lo, hi], 'band'); a = 1 + .22 * np.sin(2 * np.pi * .23 * t + ch) + .14 * np.sin(2 * np.pi * .71 * t + 2 * ch); h = filt(r.normal(0, 1, n), [1800, 6800], 'band'); out_[:, ch] += (w / (np.abs(w).std() + 1e-9) * .16 + hiss * h / (h.std() + 1e-9) * .10) * a
    for _ in range(int(dens * d * near)):
        f = r.uniform(320, 1500); L_ = r.uniform(.006, .026); m = int(L_ * 5 * SR); i = r.integers(0, max(1, n - m)); u = np.arange(m) / SR; y = np.sin(2 * np.pi * f * (u + r.uniform(1.5, 6) * u * u)) * np.exp(-u / L_) * np.clip(u / .0015, 0, 1) * r.uniform(.15, 1) ** 1.6 * bub; p = r.uniform(0, 1); out_[i:i + m, 0] += y * (1 - p); out_[i:i + m, 1] += y * p
    return out_ / np.abs(out_).max()
def marimba(f, d=1.0, hard=.45, seed=1):
    """One wooden bar and the tube under it."""
    t = T(d); tau = .34 * (220 / f) ** .55; r = np.random.default_rng(int(f) + seed); x = np.sin(2 * np.pi * f * t) * np.exp(-t / tau) + (.16 + .30 * hard) * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t / (tau * .20)) + .12 * hard * np.sin(2 * np.pi * f * 9.6 * t) * np.exp(-t / (tau * .07)); k = filt(r.normal(0, 1, int(.014 * SR)), [400, 2600], 'band') * decay(.014, .004); x[:len(k)] += k * (.35 + .5 * hard); return x * np.clip(t / .0008, 0, 1) * np.clip((d - t) / .02, 0, 1)
def woodblock(f=880.0, d=.12, g=1.0): t = T(d); return (np.sin(2 * np.pi * f * t) * np.exp(-t / .022) + .55 * np.sin(2 * np.pi * f * 1.47 * t) * np.exp(-t / .014) + filt(white(d), [f * .7, f * 2.6], 'band') * np.exp(-t / .005) * .8) * g
def logdrum(f=98.0, d=.6): t = T(d); return (np.sin(2 * np.pi * f * t) * np.exp(-t / .16) + .5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / .05) + filt(white(d), [220, 1400], 'band') * np.exp(-t / .010) * 1.1) * np.clip(t / .001, 0, 1)
def gnawing(d=.8, rate=6.2, seed=40, f=2500.0, lo=449.0, hi=7806.0, bw=147.0, res=1.47, L_=.12, pw=.883, dry=.211):
    """Teeth on wood. Settings from a search with the sound tagger: "Sawing" .42, "Wood" .15, which is what he does."""
    r = np.random.default_rng(seed); n = int(d * SR); x = np.zeros(n); t = 0.0; L_ = min(L_, d - .02)
    while t < d - L_ - .005: m = int(L_ * SR); w = filt(r.normal(0, 1, m) * (r.random(m) > dry), [lo, hi], 'band') * np.sin(np.pi * np.linspace(0, 1, m) ** pw) ** 1.3; i = int(t * SR); x[i:i + m] += (w + res * reson(w, f * r.uniform(.9, 1.1), bw)) * r.uniform(.6, 1); t += 1 / rate * r.uniform(.82, 1.2)
    return x / (np.abs(x).max() + 1e-9)
def tailslap(seed=4, echo=1.0):
    """A flat tail on flat water, at night: a crack like a plank, the spray, and the hills that give it back. ("Slosh" .55, "Water" .46.)"""
    r = np.random.default_rng(seed); n = int(1.5 * SR); x = np.zeros(n); a = filt(r.normal(0, 1, int(.2 * SR)), [895, 4172], 'band') * decay(.2, .028, .0006) * 3.35; x[:len(a)] += a; b = sweep(280, 95, .22, .5) * decay(.22, .023); x[:len(b)] += b; s = splat(1.3, seed, drops=30); k = int(.010 * SR); x[k:k + len(s)] += s[:n - k] * 1.3; x /= np.abs(x).max(); y = np.zeros((int(2.6 * SR), 2)); z = reverb(x, 2.0, .5, 3200, .077, 31); y[:min(len(z), len(y))] += z[:len(y)]; e = under(x[:int(.25 * SR)], 900)
    for q, g in ((.46, .22), (.80, .12)): i = int(q * SR); y[i:i + len(e)] += e[:, None] * g * echo
    return y
def plopp(f=300.0, g=1.0): a = sweep(f, f * 2.4, .11, 1.4) * adsr(.11, .004, .05) * 1.0; x = np.zeros(int(.5 * SR)); x[:len(a)] += a; s = splat(.45, int(f), drops=9); x[int(.02 * SR):int(.02 * SR) + len(s)] += s[:len(x) - int(.02 * SR)] * .45; return x * g
G2_, A2_, Bb2_, B2_, C3_, Cs3_, D3_, Fs2_, D2_, E3_, Eb3_ = 98.0, 110.0, 116.54, 123.47, 130.81, 138.59, 146.83, 92.5, 73.42, 164.81, 155.56
G4_, A4_, Bb4_, B4_, C5_, D5_, Eb5_, Fs4_, D4_, G5_, F4_, E5_, Fs5_, Cs5_ = 392.0, 440.0, 466.16, 493.88, 523.25, 587.33, 622.25, 369.99, 293.66, 783.99, 349.23, 659.26, 739.99, 554.37
WOODT = ((Bb4_, 2, 1), (A4_, 4, 1), (Bb4_, 5, 1), (D5_, 7, 2), (C5_, 10, 1), (Bb4_, 12, 1), (A4_, 13, 1), (G4_, 15, 2), (Fs4_, 18, 1), (A4_, 20, 1), (C5_, 21, 1), (Eb5_, 23, 2), (D5_, 26, 1), (C5_, 27, 1), (Bb4_, 28, 1), (A4_, 29, 1), (G4_, 30, 2))      # our own, four bars in G minor: somebody walks past a thing he would like to have, and does not look at it
WOODB = (G2_, 0, D3_, 0, G2_, 0, Fs2_, 0, G2_, 0, Bb2_, 0, C3_, 0, Cs3_, 0, D3_, 0, A2_, 0, D3_, 0, C3_, 0, Bb2_, 0, A2_, 0, D2_, 0, G2_, 0)
_MAJ = {Bb4_: B4_, Eb5_: E5_, Bb2_: B2_, Cs3_: C3_}
def woodtune(k0=0, k1=32, eighth=.20, lead='marimba', low=1.0, block=1.0, comp=.8, major=False, shift=1.0, swing=.10, gnaw=.0):
    """The beaver's tune from eighth k0 to k1. lead: marimba, bassoon, whistle, mbox or None. major: the sun is up."""
    x = np.zeros((int(((k1 - k0) * eighth + 1.6) * SR), 2)); mj = lambda f: _MAJ.get(f, f) if major else f
    def put(y, k, g=1.0, pan=0.0):
        i = int(((k - k0) + (swing if k % 2 else 0)) * eighth * SR); y = np.stack([y, y], 1) if y.ndim == 1 else y; m = min(len(y), len(x) - i)
        if m > 0 and i >= 0: x[i:i + m] += y[:m] * g * np.array([min(1, 1 - pan), min(1, 1 + pan)])
    for c in range(k0 // 32, -(-k1 // 32)):
        for f, p, n in WOODT:
            k = c * 32 + p; f = mj(f) * shift
            if not (k0 <= k < k1): continue
            if lead == 'marimba': put(marimba(f, .9, .5), k, .62, .18); put(marimba(f * .5, .9, .3), k, .26, -.1)
            elif lead == 'bassoon': put(bassoon(f * .5, n * eighth * .85), k, .62, .1)
            elif lead == 'whistle': put(whistle(f * 2, n * eighth * .92, 1, .96), k, .26, .15)
            elif lead == 'mbox': put(mbox(f * 2, 1.3), k, .30, .15)
    for k in range(k0, k1):
        q = k % 32; f = WOODB[q]
        if f and low: put(upright(mj(f) * shift, .45), k, .66 * low, -.06)
        if block:
            if q % 4 == 2: put(woodblock(930), k, .26 * block, .30)
            if q % 8 == 7: put(woodblock(690), k, .18 * block, -.30)
        if comp and q % 4 == 2: ch = {0: (G4_, Bb4_), 1: (G4_, C5_), 2: (Fs4_, C5_), 3: (G4_, Bb4_)}[q // 8]; [put(marimba(mj(z) * .5 * shift, .5, .25), k, .17 * comp, -.25 + .3 * i) for i, z in enumerate(ch)]
        if gnaw and q % 2 == 0: put(gnawing(.10, 11, q, 1300), k, .10 * gnaw, .35)
    return x
def giggles(ha=9, gap=.189, seed=37, who=2):
    """Small ones who laugh at the same time. Two are "Giggle" .33 to the sound tagger, three or higher voices a pond of frogs."""
    q = np.random.default_rng(3).normal(0, 1, (3, 40)); y = np.zeros(int((ha * gap + 1.2) * SR))
    for i in range(who): x = laughter([.1 + gap * j + .06 * i + q[i][j] * .02 for j in range(ha)], 'her', seed + i, p0=441.5 * (1 + .13 * (i - 1)), size=1.398 * (1 + .05 * (i - 1)), fall=.924, breathy=.228, run=6, rise=.179, d=.075); m = min(len(x), len(y)); y[:m] += x[:m] * (.8, 1, .7)[i]
    return y / np.abs(y).max()
