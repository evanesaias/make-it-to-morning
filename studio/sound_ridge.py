"""Sounds for a night of thunder (Night 31): a steel guitar and a tune that is as long as the wait, fur that stands up, the crackle before a strike, lightning from very near, a car window that goes up, a dog's tail, a shout that a mountain gives back."""
from sound_tent import *
from sound_run import lighttune, LIGHT
G2_, C3_, G3_, B4s, G5_ = 98.0, 130.81, 196.0, 493.88, 783.99
def guitar(f, d=1.7, seed=1, hard=.42):
    """Two strings of a steel guitar, a hair apart, with a pick in front and some wood behind. (Settings from a search with the sound tagger; most others are an electric piano to it.)"""
    y = string(f, d, min(1, .531 * hard / .42), .9978, seed); y = y + .5 * string(f * 1.003, d, .531, .9978, seed + 7)[:len(y)]; t = np.arange(len(y)) / SR; r = np.random.default_rng(seed); z = y + filt(r.normal(0, 1, len(y)), [1400, 7000], 'band') * np.exp(-t / .004) * .34; z = z + .284 * filt(z, 260); q, q2 = reson(z, 104, 30), reson(z, 210, 50)
    z = z / np.abs(z).max() + .043 * q / (np.abs(q).max() + 1e-9) + .406 * q2 / (np.abs(q2).max() + 1e-9); z = np.tanh(z * 1.678); return z / np.abs(z).max() * np.clip(t / .0014, 0, 1)
# The tune is a wait: sixteen steps up to the last note, and the last note is home. Thunder always comes before that one. (Its last three notes D, A, G are the first three of the light.)
RIDGE = [D4_, G4_, B4s, 0, A4, G4_, A4, 0, B4s, D5_, E5, D5_, B4s, 0, A4, 0]
RIDGEB = [D5_, 0, E5, D5_, B4s, 0, G4_, 0, A4, B4s, A4, G4_, E4, 0, D4_, 0]
HARM = [(G2_, 146.83, 196.0, 246.94), (82.41, 123.47, 196.0, 246.94), (65.41 * 2, 164.81, 196.0, 261.63), (73.42 * 2, 146.83, 220.0, 369.99)]
HARMB = [(82.41, 164.81, 196.0, 246.94), (130.81, 164.81, 196.0, 261.63), (110.0, 164.81, 196.0, 261.63), (73.42 * 2, 146.83, 220.0, 369.99)]
def ridgetune(k0=0, k1=16, e=.20, lead=1.0, low=1.0, comp=0.0, reed_=0.0, swing=.10, form=(0,), tail=1.9, seed=1, brush=0.0, wet=.08):
    """Steps k0 to k1 of the tune (eighths). form: which half comes when (0 the first, 1 the second). low: a bass string on every fourth step; comp: the strings in between; reed_: a mouth organ plays along; brush: a soft beat."""
    m = Mix((k1 - k0) * e + tail)
    for k in range(k0, k1):
        b = form[(k // 16) % len(form)]; q = k % 16; f = (RIDGEB if b else RIDGE)[q]; H_ = (HARMB if b else HARM)[q // 4]; t = (k - k0) * e + (swing * e if k % 2 else 0)
        if f and lead: n = 1; n += next((j for j in range(1, 4) if (RIDGEB if b else RIDGE)[(q + j) % 16]), 4) - 1; m.add(guitar(f, 1.5, k, .50), t, .60 * lead, .12)
        if f and reed_: n = next((j for j in range(1, 5) if (RIDGEB if b else RIDGE)[(q + j) % 16]), 4); m.add(filt(reed(f, max(.16, n * e * .94)), 2600), t, .22 * reed_, -.25)
        if low and q % 4 == 0: m.add(guitar(H_[0], 1.7, k + 40, .30), t, .62 * low, -.08)
        if low and q % 4 == 2: m.add(guitar(H_[0] * 1.5 if H_[0] < 120 else H_[0], 1.2, k + 41, .25), t, .30 * low, -.08)
        if comp and q % 2 == 1: [m.add(guitar(x, .8, k + 60 + i, .35), t + .008 * i, .20 * comp, .28) for i, x in enumerate(H_[1:])]
        if brush and q % 4 == 2: m.add(filt(white(.10), [1800, 7000], 'band') * decay(.10, .030, .004), t, .10 * brush, .15)
        if brush and q % 2 == 0: m.add(under(thump(70), 300), t, .10 * brush) if q % 4 == 0 else None
    return reverb(m.b, 1.1, .26, 5200, wet, 9)[:len(m.b)]
def strum(notes=(98.0, 146.83, 196.0, 246.94, 293.66, 392.0), gap=.022, d=2.6, seed=3):
    """All strings, one after the other: home."""
    m = Mix(len(notes) * gap + d); [m.add(guitar(f, d, seed + i, .50), i * gap, .42, -.25 + .1 * i) for i, f in enumerate(notes)]; return reverb(m.b, 1.4, .36, 5200, .22, 9)[:len(m.b)]
def fwump(d=.42, seed=4):
    """Every hair of a big dog stands up at once."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; x = filt(r.normal(0, 1, n), [260, 2600], 'band') * np.clip(t / .012, 0, 1) * np.exp(-t / .055); c = rustle(d, seed + 1, 2200, 6000, 700) * np.exp(-t / .13) * .55; y = x / np.abs(x).max() + c[:n]; p = sweep(170, 420, .11, .7) * decay(.11, .045); y[:len(p)] += p * .8; return peak1(y)
def stelmo(d, seed=6, dens=46):
    """The air before a strike: a thin buzz on the tips of things, with small snaps in it."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; b = np.tanh(np.sin(2 * np.pi * 120 * t) * 5) * .5 + r.normal(0, 1, n) * .35; y = filt(b * (.35 + .65 * np.clip(np.sin(2 * np.pi * 120 * t), 0, 1)), [2400, 8800], 'band'); y = y / np.abs(y).max() * .35
    for _ in range(int(dens * d)): k = int(r.uniform(0, max(.001, d - .02)) * SR); L_ = int(r.uniform(.002, .009) * SR); y[k:k + L_] += filt(r.normal(0, 1, L_ + 64), 2600, 'high')[64:64 + L_] * np.linspace(1, 0, L_) * r.uniform(.15, .8)
    return y * np.clip(t / .05, 0, 1) * np.clip((d - t) / .03, 0, 1)
def strike31(d=3.2, seed=726, near=1.0):
    """Lightning. near: 1 it hits a few steps away: a rip first, and then the mountain. (Too much crack and too much bass is a gun or a bomb to the tagger, so there is little of both.)"""
    r = np.random.default_rng(728); n = int(d * SR); x = thunder(d, seed, .44); c = np.zeros(n)
    for i in range(4): k = int(.013 * i * r.uniform(.6, 1.9) * SR); L_ = int(r.uniform(.04, .22) * SR); q = filt(r.normal(0, 1, L_), [500, 8460], 'band') * np.exp(-np.arange(L_) / SR / r.uniform(.015, .06)) * r.uniform(.4, 1); c[k:k + L_] += q[:max(0, n - k)]
    b = boom(min(d, 1.8), 46); y = x * 1.4 + .34 * near * c / np.abs(c).max(); y[:len(b)] += b[:n] * .16 * near; return peak1(np.tanh(y * 1.3))
def cutoff(x, hold=.45, rel=.28, floor=.05, low=.75):
    """Room for the next word: full for `hold` seconds, then all of it dies away but the deep end, which is not in the way."""
    t = np.arange(len(x)) / SR; e = floor + (1 - floor) * np.exp(-np.maximum(0, t - hold) / rel); lo_ = lambda q: q * e + filt(filt(q, 190), 190) * (1 - e) * low; return lo_(x) if x.ndim == 1 else np.stack([lo_(x[:, i]) for i in (0, 1)], 1)
def winmotor(d=.7, seed=4):
    """The little motor that pulls a car window up, and the rubber at the top."""
    r = np.random.default_rng(seed); t = T(d); f = 121.9 * (1 - .002 * t / d) * (1 + .01 * np.sin(2 * np.pi * 7 * t)); ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(ph * k + k) / k ** .9 for k in range(1, 9)) * (.858 + .142 * np.sin(2 * np.pi * 20.1 * t)); x = peak1(x) + r.normal(0, .3, len(t)) * 1.314; x = peak1(filt(x, [177, 6745], 'band') * adsr(d, .03, .05)); y = np.zeros(int((d + .16) * SR)); y[:len(x)] += x * .8; q = rubbery(.14, 330, 3); i = len(x) - int(.03 * SR); m = min(len(q), len(y) - i); y[i:i + m] += q[:m] * .8; return peak1(y)
def tailthump(n=5, gap=.24, seed=3):
    """A heavy tail on the floor of a car."""
    r = np.random.default_rng(seed); x = np.zeros(int((n * gap + .3) * SR))
    for i in range(n): k = int((i * gap + r.uniform(-.012, .012)) * SR) if i else 0; y = thump(86) * .9 + filt(white(.22), [300, 1500], 'band') * decay(.22, .018) * .35; x[k:k + len(y)] += y * r.uniform(.75, 1)
    return peak1(x)
def gallop(d=.6, rate=2.9, seed=2):
    """Four paws in grass, as fast as they go."""
    r = np.random.default_rng(seed); x = np.zeros(int((d + .3) * SR)); i = 0
    while i / rate < d:
        for q, g in ((0, 1), (.055, .8), (.150, .9), (.205, .7)): k = max(0, int((i / rate + q * 2.9 / rate + r.uniform(-.006, .006)) * SR)); y = (thump(92) * .7 + filt(white(.22), [500, 3800], 'band') * decay(.22, .030) * .6) * g; m = max(0, min(len(y), len(x) - k)); x[k:k + m] += y[:m]
        i += 1
    return peak1(x)
def giveback(x, gaps=((.46, .42, 1700), (.90, .20, 1100))):
    """What a mountain gives back when one shouts at it. Two channels."""
    x = x if x.ndim == 1 else x.mean(1); n = len(x) + int(1.6 * SR); y = np.zeros((n, 2)); y[:len(x)] += x[:, None]
    for i, (t, g, c) in enumerate(gaps): k = int(t * SR); e = filt(x, c) * g; y[k:k + len(e), i % 2] += e * 1.3; y[k:k + len(e), 1 - i % 2] += e * .6
    return y
def flick(f=420, seed=1):
    """An ear goes up."""
    x = sweep(f, f * 2.4, .06, .6) * adsr(.06, .003, .03); y = filt(white(.05), [900, 5000], 'band') * decay(.05, .010) * .5; z = np.zeros(int(.09 * SR)); z[:len(x)] += x; z[:len(y)] += y; return z
def dogwhine(d=.752, f=801.0, up=.509, fall=.578, seed=180):
    """A dog who would like something and may not ("Animal" .57, "Domestic animals" .51, "Whimper" .19)."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; u = t / d; w = np.interp(np.arange(n), np.linspace(0, n, 14), r.normal(0, 1, 14)); at = .3148; fr = f * (1 + up * np.sin(np.pi / 2 * np.clip(u / at, 0, 1)) - fall * np.clip((u - at) / (1 - at), 0, 1) ** 1.5) * (1 + .0275 * np.sin(2 * np.pi * 12.23 * t)) * (1 + .0055 * w); ph = 2 * np.pi * np.cumsum(fr) / SR
    x = np.sin(ph) + .8966 * np.sin(2 * ph) + .5906 * np.sin(3 * ph) + .2424 * filt(r.normal(0, 1, n), [f * .8, min(9000, f * 5)], 'band'); return peak1(x * np.sin(np.pi * np.clip(u, 0, 1) ** .7) ** .8 * (1 + .035 * w))
CHASE = [82.41, 82.41, 123.47, 82.41, 98.0, 82.41, 110.0, 123.47, 82.41, 82.41, 146.83, 82.41, 123.47, 110.0, 98.0, 92.5]
def chase31(k0=0, k1=32, e=.125, stab=1.0, brush=1.0, seed=1):
    """Down the hill: a muted bass string that runs, and chords that fall in between."""
    m = Mix((k1 - k0) * e + 1.0)
    for k in range(k0, k1):
        t = (k - k0) * e; f = CHASE[k % 16]; y = guitar(f, .30, k, .30); y = y * np.exp(-np.arange(len(y)) / SR / .085); m.add(y, t, .62, -.05); m.add(filt(white(.05), [2200, 8000], 'band') * decay(.05, .014, .002), t, (.10 if k % 2 else .05) * brush, .2)
        if k % 4 == 0: m.add(under(thump(64), 340), t, .26 * brush)
        if stab and k % 16 in (0, 6, 12): [m.add(guitar(q * (1.0 if k % 32 < 16 else 1.0595), .55, k + 9 * i, .55), t + .006 * i, .26 * stab, .25) for i, q in enumerate((164.81, 246.94, 329.63, 392.0))]
    return reverb(m.b, .7, .16, 5000, .12, 8)[:len(m.b)]
