"""Sounds for Night 42 (a swarm of bees). `swarm42`: thousands of wings, near or far, calm or angry ("Bee, wasp, etc." to the tagger); `hum42`: the same thousands on a tune; `onebee42`: one of them that flies by; `waggle42`: the short buzzes of the dance; `kazoo42`: the lead of the bee band; `move42`: their tune (it moves house: every two bars it stands somewhere else), as a march, as a waltz for the dance, and as a circle."""
import math
from mixkit import *
from sound_seacave import m2, clar, harp, marimba, woodblock, boop36
from sound_run import lighttune, LIGHT
from sound_fjord import strings, pizz
def p42(x): x = np.asarray(x, np.float64); return x / (np.abs(x).max() + 1e-9)
def saw42(ph, k=26):
    """A soft saw: what a wing does to the air."""
    y = np.zeros(len(ph))
    for i in range(1, k + 1): y += np.sin(ph * i) / i ** 1.05
    return y
def swarm42(d, n=34, f=232.0, spread=15.0, seed=42, wob=5.0, am=.55, lo=190, hi=4200, noise=.16, near=.35, rate=2.4):
    """n bees at once, each on a note of its own that wanders, each one near for a moment and far again."""
    r = np.random.default_rng(seed); N = int(d * SR); t = np.arange(N) / SR; y = np.zeros((N, 2))
    for i in range(int(n)):
        f0 = f + r.normal(0, spread); g = f0 + wob * np.sin(2 * np.pi * r.uniform(.3, 1.4) * t + r.uniform(0, 6.3)) + wob * .6 * np.sin(2 * np.pi * r.uniform(2, 6) * t + r.uniform(0, 6.3)); a = 1 - am + am * (.5 + .5 * np.sin(2 * np.pi * r.uniform(.2, 1.0) * rate * .5 * t + r.uniform(0, 6.3))) ** (1 + 3 * near); x = saw42(2 * np.pi * np.cumsum(g) / SR + r.uniform(0, 6.3), 18) * a; p = r.uniform(-.8, .8) + .2 * np.sin(2 * np.pi * r.uniform(.1, .6) * t); y[:, 0] += x * np.sqrt((1 - p) / 2 + 1e-6 * 0 + .02); y[:, 1] += x * np.sqrt((1 + p) / 2 + .02)
    y = np.stack([filt(q, [lo, hi], 'band') for q in y.T], 1); y = p42(y); w = np.stack([filt(r.normal(0, 1, N), [f * 1.6, 5200], 'band') for _ in (0, 1)], 1); return p42(y + noise * p42(w) * (.6 + .4 * np.sin(2 * np.pi * f * .5 * t))[:, None])
def hum42(notes, beat=.42, seed=7, n=30, oct_=1.0, spread=.012, wet=.22, tail=.35, lo=170, hi=4600):
    """Ten thousand bees hum it back. notes: (frequency, beats)."""
    r = np.random.default_rng(seed); D = sum(b for _, b in notes) * beat; N = int((D + tail) * SR); t = np.arange(N) / SR; f = np.zeros(N); e = np.zeros(N); a = 0.0
    for q, b in notes:
        i, j = int(a * SR), int((a + b * beat) * SR); f[i:j] = q * oct_; k = np.arange(j - i) / SR; e[i:j] = np.minimum(1, .25 + k / .06) * np.minimum(1, .35 + (b * beat - k) / .07); a += b * beat
    f[int(a * SR):] = notes[-1][0] * oct_; e[int(a * SR):] = np.linspace(.4, 0, N - int(a * SR)); e = smooth(e, .02); y = np.zeros((N, 2))
    for i in range(n):
        lag = r.uniform(0, .05); g = np.exp(smooth(np.log(np.roll(f, int(lag * SR))), .05)) * (1 + r.normal(0, spread)) * (1 + .006 * np.sin(2 * np.pi * r.uniform(4, 7) * t + r.uniform(0, 6))) * (2 if i % 5 == 0 else .5 if i % 7 == 0 else 1); x = saw42(2 * np.pi * np.cumsum(g) / SR + r.uniform(0, 6), 12) * (.75 + .25 * np.sin(2 * np.pi * r.uniform(9, 16) * t + r.uniform(0, 6))); p = r.uniform(-.9, .9); y += x[:, None] * np.array([math.sqrt((1 - p) / 2), math.sqrt((1 + p) / 2)])
    y = np.stack([filt(q, [lo, hi], 'band') for q in y.T], 1) * e[:, None]; return reverb(p42(y), 1.4, .4, 4200, wet, 5)[:N]
def onebee42(d=.8, f=236.0, near=.5, way=1, seed=1, turn=0.0):
    """One of them flies by. near: when it is next to the ear (0 to 1). turn: it circles."""
    r = np.random.default_rng(seed); N = int(d * SR); t = np.arange(N) / SR; u = (t / d - near) / .16; v = np.tanh(u); g = f * (1 - .055 * v) * (1 + .012 * np.sin(2 * np.pi * 6.2 * t + r.uniform(0, 6)) + .02 * np.sin(2 * np.pi * 1.7 * t)); x = saw42(2 * np.pi * np.cumsum(g) / SR, 22); a = 1 / (1 + (1.9 * u) ** 2) ** .75 + .05; x = filt(x, [210, 5200], 'band') * a; p = np.clip(way * v * .8, -1, 1) if not turn else .8 * np.sin(2 * np.pi * turn * t); return np.stack([x * np.sqrt((1 - p) / 2 + .02), x * np.sqrt((1 + p) / 2 + .02)], 1) / (np.abs(x).max() + 1e-9)
def waggle42(d=.6, f=268.0, rate=15.0, seed=1):
    """What the others hear of the dance: the wings buzz in short pulses, fifteen a second."""
    N = int(d * SR); t = np.arange(N) / SR; r = np.random.default_rng(seed); x = saw42(2 * np.pi * np.cumsum(f * (1 + .01 * np.sin(2 * np.pi * 7 * t))) / SR, 16); e = np.clip(np.sin(2 * np.pi * rate * t), 0, 1) ** .7; return p42(filt(x * e, [230, 4800], 'band') * np.clip(t / .03, 0, 1) * np.clip((d - t) / .04, 0, 1))
def kazoo42(f, d, seed=1, vib=.008, bright=1.0):
    """Somebody hums into a kazoo: a voice and a skin that rattles."""
    r = np.random.default_rng(int(f) + seed); N = int((d + .05) * SR); t = np.arange(N) / SR; g = f * (1 - .05 * np.exp(-t / .025)) * (1 + vib * np.sin(2 * np.pi * 5.8 * t + r.uniform(0, 6)) * np.clip(t / .12, 0, 1)); ph = 2 * np.pi * np.cumsum(g) / SR; x = np.sin(ph) + .5 * np.sin(2 * ph); y = np.tanh(3.2 * x + .8) - np.tanh(.8); y = filt(y, [380, 5200], 'band') + .7 * reson(y, 1150, 300) / 12 + bright * .5 * reson(y, 2700, 420) / 12; y = y * (1 + .10 * filt(r.normal(0, 1, N), 60) / .05 * .05); return p42(y) * np.clip(t / .012, 0, 1) * np.clip((d - t) / .035, 0, 1)
# ---- their tune: they are moving house, so it never stands still. D minor when he runs, D major when he knows better ----
TUNE42 = ((0, 1, 74), (1, 1, 73), (2, 1, 74), (3, 1, 76), (4, 2, 77), (6, 1, 76), (7, 1, 74), (8, 3, 81), (11, 1, 79), (12, 1, 77), (13, 1, 76), (14, 2, 74), (16, 1, 74), (17, 1, 73), (18, 1, 74), (19, 1, 76), (20, 2, 77), (22, 1, 81), (23, 1, 79), (24, 2, 76), (26, 2, 73), (28, 4, 74))
BASS42 = (38, 45, 41, 45, 43, 38, 45, 45, 38, 45, 43, 46, 45, 40, 38, 45)      # one every second eighth
CH42 = ((62, 65, 69), (62, 65, 69), (62, 67, 70), (61, 64, 69), (62, 65, 69), (62, 67, 70), (61, 64, 67), (62, 65, 69))      # one for every four eighths
def maj42(m): return m + 1 if m % 12 in (5, 10) else m      # F to F sharp, B flat to B
def lead42(kind, m, d, seed=1):
    f = m2(m); return {'kazoo': lambda: kazoo42(f, max(.07, d * .94), seed), 'clar': lambda: clar(f, max(.07, d * .92)), 'marimba': lambda: marimba(f, max(.5, d), .5, 2), 'pizz': lambda: pizz(m, .5, 3), 'uke': lambda: uke(f, .8, 2), 'whistle': lambda: whistle(f * 2, max(.1, d * .95), int(m)), 'harp': lambda: harp(f, 1.3, 4), 'mbox': lambda: mbox(f * 2, 1.2), 'glass': lambda: glass(f * 2, 1.4), 'tuba': lambda: tuba(f / 4, max(.12, d * .9)), 'bone': lambda: tuba(f / 2, max(.12, d * .9))}[kind]()
def move42(k0=0, k1=32, e=.15, lead=('kazoo',), major=False, low=1.0, comp=1.0, up=0, block=.0, seed=1, wet=.16, tail=1.4, bassv='upright'):
    """Eighths k0 to k1 (32, then round again)."""
    m = Mix((k1 - k0) * e + tail); q = maj42 if major else (lambda v: v); r = np.random.default_rng(seed)
    for c in range(k0 // 32 - 1, k1 // 32 + 1):
        for k, L_, n in TUNE42:
            K = c * 32 + k
            if not k0 <= K < k1: continue
            t = (K - k0) * e
            for i, v in enumerate(lead): y = p42(lead42(v, q(n) + up, min(L_, k1 - K) * e, seed + i)); m.add(y, t + r.uniform(0, .004), .55 / math.sqrt(len(lead)) * (1.0 if k % 4 == 0 else .82), .18 * (-1) ** i)
    for K in range(k0, k1):
        t = (K - k0) * e; kk = K % 32
        if low and kk % 2 == 0: b = q(BASS42[kk // 2]); m.add(p42(upright(m2(b), .42, 5) if bassv == 'upright' else tuba(m2(b), e * 1.7)), t, .50 * low, -.05)
        if comp and kk % 2 == 1: [m.add(p42(uke(m2(q(n)), .35, n)), t + .008 * i, .15 * comp, .25) for i, n in enumerate(CH42[kk // 4])]
        if block and kk % 4 in (0, 3): m.add(p42(woodblock(780 if kk % 4 == 0 else 1040, .1)), t, .16 * block, -.3)
    return reverb(m.b, 1.3, .35, 5400, wet, 31)[:int(((k1 - k0) * e + tail) * SR)]
WAL42 = ((0, .5, 74), (.5, .5, 73), (1, 1, 74), (2, 1, 76), (3, 2, 77), (5, .5, 76), (5.5, .5, 74), (6, 2, 81), (8, 1, 79), (9, 1, 77), (10, 1, 76), (11, 1, 74), (12, .5, 74), (12.5, .5, 73), (13, 1, 74), (14, 1, 76), (15, 1, 77), (16, 1, 81), (17, 1, 79), (18, 1, 76), (19, 1, 73), (20, 1, 76), (21, 3, 74))
WB42 = ((38, 0), (45, 0), (38, 1), (45, 1), (38, 0), (43, 2), (45, 3), (38, 0)); WC42 = ((65, 69), (67, 70), (65, 69), (64, 67))
def waltz42(b0=0, b1=8, q=.3175, lead=('marimba',), major=False, low=1.0, comp=1.0, up=0, seed=1, wet=.20, tail=1.6):
    """The same tune in three, for a dance. Bars b0 to b1, q: seconds for one beat."""
    m = Mix((b1 - b0) * 3 * q + tail); j = maj42 if major else (lambda v: v)
    for c in range(b0 // 8 - 1, b1 // 8 + 1):
        for bt, L_, n in WAL42:
            B_ = c * 24 + bt
            if b0 * 3 <= B_ < b1 * 3: [m.add(p42(lead42(v, j(n) + up, L_ * q, seed)), (B_ - b0 * 3) * q, .55 / math.sqrt(len(lead)), .16 * (-1) ** i) for i, v in enumerate(lead)]
    for b in range(b0, b1):
        t = (b - b0) * 3 * q; r_, ch = WB42[b % 8]; (m.add(p42(upright(m2(j(r_)), .6, 5)), t, .46 * low, 0), [m.add(p42(pizz(j(n), .4, 3)), t + k * q, .16 * comp, .2 * (-1) ** i) for k in (1, 2) for i, n in enumerate(WC42[ch])]) if low else None
    return reverb(m.b, 1.5, .42, 5200, wet, 33)[:int(((b1 - b0) * 3 * q + tail) * SR)]
RND42 = (74, 76, 77, 81, 77, 76)
def round42s(n=2, per=.87, lead=('mbox',), major=False, up=0, low=0.0, seed=1, wet=.24, tail=1.4):
    """A circle: six notes that come back to where they were. n: how many times round, per: seconds for one round."""
    m = Mix(n * per + tail); j = maj42 if major else (lambda v: v)
    for i in range(int(n * 6 + .5)): [m.add(p42(lead42(v, j(RND42[i % 6]) + up, per / 6, seed)), i * per / 6, .50 / math.sqrt(len(lead)) * (1 if i % 6 == 0 else .72), .5 * math.sin(i * math.pi / 3 + a)) for a, v in enumerate(lead)]
    if low: [m.add(p42(upright(m2(38 if i % 2 == 0 else 45), .6, 5)), i * per / 2, .42 * low, 0) for i in range(int(n * 2 + .5))]
    return reverb(m.b, 1.5, .45, 5200, wet, 35)[:int((n * per + tail) * SR)]
