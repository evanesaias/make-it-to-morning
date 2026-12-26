"""Sounds of Long 3: a life raft, an old sailing boat, a radio. And our own boat song in 6/8 (barca): every bar of it is short-LONG-short-short, the way you call "Pe-NEL-o-pe".
By night it stands in A minor and a singing saw plays it (that is the ship). In the morning it stands in A major and a small accordion plays it, and at the very end both of them do."""
from sound import *
from sound_more import *
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

# ---------------- things ----------------
def shipbell(f=880.0, d=3.6, far=0.0, seed=3, wet=.35):
    """A small brass bell on a mast. far: 1 is somewhere in the dark."""
    t = T(d); r = np.random.default_rng(seed); x = np.zeros(len(t))
    for m, a, q in ((.5, .30, 1.5), (1.0, 1.0, 1.15), (1.19, .34, .80), (1.5, .26, .60), (2.0, .62, .62), (2.52, .30, .36), (3.02, .24, .28), (4.17, .20, .17), (5.43, .14, .10), (6.8, .10, .06)):
        for s in (.9992, 1.0011): x += a * .5 * np.sin(2 * np.pi * f * m * s * t + r.uniform(0, 6)) * np.exp(-t / q)
    x = x * np.clip(t / .0012, 0, 1) * np.clip((d - t) / .1, 0, 1); k = filt(r.normal(0, 1, len(t)), [2200, 9000], 'band') * np.exp(-t / .005) * .55; y = x + k
    if far > .02: y = filt(y, 5200 - 3600 * far)
    return reverb(y / np.abs(y).max(), 1.6 + 1.6 * far, .45 + .55 * far, 6000 - 3200 * far, wet + .75 * far, 51)
def singsaw(notes, vib=5.3, depth=.0105, glide=.15, tail=1.3, wet=.50, air=.05, seed=1, bright=1.0):
    """A singing saw: one long bent tone that slides from note to note. notes: (frequency, start, seconds)."""
    D = max(s + d for _, s, d in notes) + tail; n = int(D * SR); t = np.arange(n) / SR; f = np.zeros(n); a = np.zeros(n); N_ = sorted(notes, key=lambda q: q[1])
    for i, (q, s, d) in enumerate(N_):
        j = int(s * SR); e = int((N_[i + 1][1] if i + 1 < len(N_) else D) * SR); f[j:e] = np.log(q); m = int((s + d) * SR); a[j:min(n, m)] = 1.0
    f[:int(N_[0][1] * SR)] = np.log(N_[0][0] * .94); f = smooth(f, glide / 2.6); a = np.clip(smooth(a, .055), 0, 1) ** 1.2; r = np.random.default_rng(seed)
    fr = np.exp(f) * (1 + depth * np.sin(2 * np.pi * vib * t + .5 * np.sin(2 * np.pi * .4 * t)) * smooth(np.clip(a * 1.2 - .2, 0, 1), .25)); ph = 2 * np.pi * np.cumsum(fr) / SR
    y = (np.sin(ph) + .16 * bright * np.sin(2 * ph) + .06 * bright * np.sin(3.01 * ph) + air * filt(r.normal(0, 1, n), [500, 3200], 'band') * 2) * a * (.88 + .12 * np.sin(2 * np.pi * vib * t + 1)); return reverb(y, 2.6, .85, 4200, wet, 53)
def bowed(f, d, rel=.12):
    """A bow on a low string."""
    t = T(d + .5); v = 1 + .004 * np.sin(2 * np.pi * 5.1 * t) * np.clip(t / .3, 0, 1); ph = 2 * np.pi * np.cumsum(f * v) / SR; x = sum(np.sin(k * ph + k) / k ** 1.05 for k in range(1, 10)); return filt(x, 1500) * np.clip(t / .07, 0, 1) * np.where(t < d, 1, np.exp(-(t - d) / rel)) * np.clip((d + .5 - t) / .05, 0, 1) * .5
def footpump(d=3.0, per=.476, tired=0.0, seed=2, size=1.0, lo=632, hi=5165, up=.491, lo2=1176, hi2=4816, a1=.289, a2=.278, thud=.017, sq=.209, sqf=619, jit=.106, press=.838, clk=.277):
    """A rubber foot pump: air pushed out, a squeak, air drawn in (settings from a search with the sound tagger; even strokes are a drum machine). tired: 0..1 the strokes get weaker."""
    r = np.random.default_rng(seed); n = int(d * SR); x = np.zeros(n); t = 0.0
    while t < d - .2:
        g = r.uniform(.75, 1) * (1 - .6 * tired * t / d); a = int(a1 * r.uniform(.85, 1.15) * SR); u = np.arange(a) / a; y = filt(r.normal(0, 1, a), [lo, hi], 'band') * np.sin(np.pi * u ** press) ** 1.2 * g; b = int(a2 * r.uniform(.85, 1.15) * SR); v = np.arange(b) / b; z = filt(r.normal(0, 1, b), [lo2, hi2], 'band') * np.sin(np.pi * v ** .7) ** 1.3 * up * g; q = squeak(.16, sqf * r.uniform(.85, 1.15)) * sq * g; k = thump(80) * thud; c_ = click(1200) * clk * g; o = a / SR
        for w, oo in ((y, 0), (k, o - .03), (q, o), (z, o), (c_, o)): j = int((t + oo) * SR); m = min(len(w), n - j); x[j:j + max(0, m)] += w[:max(0, m)]
        t += per * r.uniform(1 - jit, 1 + jit)
    return x * size
def filling(d=.8, f0=551.0, f1=1104.0, seed=4, bw=176, nb=43, blo=1.03, hiss=.168, hl=2570, hh=7529, res=.137, r2=.269, drops=63.5, dg=.333):
    """A thin stream of water fills something: the fuller it is, the higher it sings (settings from a search)."""
    r = np.random.default_rng(seed); n = int(d * SR); w = r.normal(0, 1, n); y = np.zeros(n); K = 14; L_ = n // K + 1
    for i in range(K): q = f0 * (f1 / f0) ** (i / (K - 1)); a = max(0, i * L_ - L_ // 2); b = min(n, (i + 1) * L_ + L_ // 2); s = w[a:b]; z = reson(s, q, bw) + r2 * reson(s, q * 2.7, bw * 2.2); y[a:b] += z * np.sin(np.pi * np.arange(b - a) / (b - a))
    y = res * y / np.abs(y).max() + hiss * filt(w, [hl, hh], 'band') * (.5 + .5 * r.random(n))
    for _ in range(int(nb * d) + 2): t = r.uniform(0, max(.01, d - .08)); q = f0 * (f1 / f0) ** (t / d) * r.uniform(.8, 2.6) * blo; b_ = blip(q, r.uniform(.02, .06)) * r.uniform(.2, 1) * .5; j = int(t * SR); m = min(len(b_), n - j); y[j:j + m] += b_[:m]
    im = np.zeros(n); np.add.at(im, r.integers(0, n, int(drops * d) + 1), r.exponential(1, int(drops * d) + 1)); y += dg * filt(im, [1500, 7000], 'band') * 8; return y * np.clip(np.arange(n) / SR / .03, 0, 1) * np.clip((n - np.arange(n)) / SR / .10, 0, 1)
def squelch(d=.11, seed=1, tail=True):
    """A radio opens its mouth: a click and a breath of noise."""
    r = np.random.default_rng(seed); t = T(d); x = filt(r.normal(0, 1, len(t)), [900, 4200], 'band') * np.clip(t / .003, 0, 1) * np.clip((d - t) / .004, 0, 1); k = click(1800) * 1.1; x[:len(k)] += k[:len(x)]; return x
def radioair(d, seed=1):
    """The empty channel: quiet hiss with small crackles."""
    r = np.random.default_rng(seed); n = int(d * SR); x = filt(r.normal(0, 1, n), [700, 3800], 'band') * (.7 + .3 * np.interp(np.arange(n), np.linspace(0, n, int(d * 9) + 2), r.uniform(0, 1, int(d * 9) + 2))); return x * .5 + crackle(d, 26)[:n] * .5
def on_radio(x):
    """A voice from the little speaker on the wall."""
    return np.tanh((filt(x, [330, 3700], 'band') + .35 * filt(x, [1700, 3700], 'band')) * 3.0) / 3.0
def in_fog(x):
    """The same voice through a hull and three hundred feet of fog: soft, wide, a little too low, and it comes back."""
    y = resample_poly(x, 100, 93); y = filt(y, [240, 2300], 'band'); m = 1 + .22 * np.sin(2 * np.pi * 3.1 * np.arange(len(y)) / SR); return y[:len(x)] * m[:len(x)]
def hullhit(size=1.0, seed=1, d=1.9, kf=180, kg=.083, wg=.683, bg=.659, sg=1.165, slo=332, shi=5302, att=.131, dec=.618, drops=215, dg=.207, blobs=14):
    """A wave runs into a wooden boat: a dull blow, planks, water that falls back (settings from a search: with more of the blow it is a drum machine)."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; x = filt(r.normal(0, 1, n), [30, 170], 'band') * np.clip(t / .015, 0, 1) * np.exp(-t / .22) * 3 * bg; k = knock(kf, .3) * kg; w = np.asarray(woodcreak(.7, 120, 260, seed + 40, wet=.0)); w = w[:, 0] if w.ndim > 1 else w
    for y, o, g in ((k, .01, 1), (w, .16, wg)): j = int(o * SR); m = min(len(y), n - j); x[j:j + m] += y[:m] * g
    x += filt(r.normal(0, 1, n), [slo, shi], 'band') * np.clip(t / att, 0, 1) ** 1.5 * np.exp(-np.maximum(0, t - att) / dec) * sg; im = np.zeros(n); np.add.at(im, np.minimum(n - 1, (r.gamma(2, .28, int(drops)) * SR).astype(int) + int(.1 * SR)), r.exponential(1, int(drops))); x += dg * filt(im, [900, 6000], 'band') * 8
    for _ in range(int(blobs)): o = r.uniform(.25, d - .15); y = blip(r.uniform(250, 900), r.uniform(.04, .1)) * .3; j = int(o * SR); m = min(len(y), n - j); x[j:j + m] += y[:m]
    x *= size * np.clip((d - t) / .2, 0, 1); return np.stack([x, np.roll(x, 190)], 1)
def swell(d, seed=1, big=.0):
    """The open sea around a raft: no beach, only slow water. big: 0 a calm night .. 1 a gale."""
    a = lakeshore(d, seed, per=2.7 - .7 * big, lo=150, hi=820 + 700 * big, fizz=.10 + .30 * big, base=.34, peb=0.0); n = len(a); tt = np.arange(n) / SR; r = np.random.default_rng(seed + 9); low = np.stack([filt(r.normal(0, 1, n), [50, 260], 'band') * (.6 + .4 * np.sin(2 * np.pi * tt / (6.3 - 2 * big) + q)) for q in (0, .7)], 1); low /= np.abs(low).max(); return a * .75 + low * (.40 + .5 * big)
def rubbery(d=.5, f=230.0, seed=2):
    """Somebody moves on wet rubber."""
    r = np.random.default_rng(seed); t = T(d); f_ = f * (1 + .35 * np.interp(t, np.linspace(0, d, 7), r.uniform(-1, 1, 7))); ph = 2 * np.pi * np.cumsum(f_) / SR; x = np.tanh(np.sin(ph) + .6 * np.sin(2 * ph) + .4 * np.sin(3 * ph)) * (.4 + .6 * np.abs(np.sin(2 * np.pi * 13 * t))); return filt(x, [260, 2400], 'band') * adsr(d, .05, d * .4)

# ---------------- the boat song ----------------
E = .31      # one eighth. Six of them are one bar, the bell on the mast rings in the same time
NA = ((-1, 1, 64), (0, 2, 69), (2, 1, 67), (3, 2, 64), (5, 1, 64), (6, 2, 72), (8, 1, 71), (9, 2, 69), (11, 1, 69), (12, 2, 74), (14, 1, 72), (15, 2, 69), (17, 1, 69), (18, 2, 71), (20, 1, 69), (21, 2, 68),
      (23, 1, 64), (24, 2, 69), (26, 1, 67), (27, 2, 64), (29, 1, 69), (30, 2, 76), (32, 1, 74), (33, 2, 72), (35, 1, 72), (36, 2, 71), (38, 1, 69), (39, 2, 68), (41, 1, 64), (42, 5, 69))
NB = ((-1, 1, 69), (0, 2, 77), (2, 1, 76), (3, 2, 72), (5, 1, 72), (6, 2, 76), (8, 1, 74), (9, 2, 71), (11, 1, 71), (12, 2, 74), (14, 1, 72), (15, 2, 69), (17, 1, 69), (18, 2, 72), (20, 1, 71), (21, 2, 68),
      (23, 1, 69), (24, 2, 77), (26, 1, 76), (27, 2, 72), (29, 1, 76), (30, 2, 81), (32, 1, 79), (33, 2, 76), (35, 1, 74), (36, 2, 77), (38, 1, 76), (39, 2, 71), (41, 1, 68), (42, 5, 69))
AM, FF, DM, EE, CC, GG = (45, 57, 60, 64), (41, 57, 60, 65), (38, 57, 62, 65), (40, 56, 59, 64), (36, 55, 60, 64), (43, 55, 59, 62)      # bass and three notes of the chord
CA = (AM, FF, DM, EE, AM, CC, EE, AM); CB = (FF, GG, AM, EE, FF, AM, EE, AM)
MAJ = {60: 61, 72: 73, 65: 66, 77: 78, 67: 68, 79: 80, 55: 56, 41: 42, 36: 37, 43: 44, 48: 49}      # C, F and G go up a half step: A major
def barca(k0=0, k1=48, e=E, lead='reed', low=1.0, comp='uke', major=False, shift=0, gl=1.0, gc=1.0, tail=1.8, part=None, seed=1, kick=0.0):
    """The boat song from eighth k0 to k1 (48 are eight bars, then the second part, 48 more, and round again). lead: saw, reed, mbox, uke, bowed, bsn, whistle, flute, duet or None; comp: uke, harp, pad or None. shift: half steps."""
    n = int(((k1 - k0) * e + tail) * SR); x = np.zeros((n, 2)); up = (lambda m: MAJ.get(m, m) + shift) if major else (lambda m: m + shift)
    def put(y, k, g=1.0, pan=0.0):
        i = int((k - k0) * e * SR); y = np.asarray(y); y = y if y.ndim == 2 else np.stack([y * min(1, 1 - pan), y * min(1, 1 + pan)], 1); y = y[-i:] if i < 0 else y; i = max(0, i); m = min(len(y), n - i)
        if m > 0: x[i:i + m] += y[:m] * g
    S = []
    for c in range(k0 // 48, -(-k1 // 48) + 1):
        p = (c % 2) if part is None else part
        for q, l, m in (NA, NB)[p]:
            k = c * 48 + q
            if not k0 - 1 <= k < k1: continue
            f = hz(up(m)); d = min(l, k1 - k) * e
            if lead in ('saw', 'duet'): S.append((f, (k - k0 + 1) * e, d * .97))
            if lead in ('reed', 'duet'): put(reed(f, d * .96), k, .62 * gl, .10)
            if lead == 'duet': pass
            elif lead == 'mbox': put(reverb(mbox(f * 2, 1.2), 1.2, .4, 6000, .35), k, .50 * gl, .10)
            elif lead == 'uke': put(uke(f, max(.5, d + .3), m), k, .60 * gl, .10)
            elif lead == 'bowed': put(reverb(bowed(f / 2, d * .95), 1.8, .5, 2600, .35), k, .62 * gl, .05)
            elif lead == 'bsn': put(bassoon(f / 4, min(.24, d * .7)), k, .80 * gl, .08)
            elif lead == 'whistle': put(reverb(whistle(f * 2, d * .95, m), 1.2, .35, 5000, .3), k, .40 * gl, .12)
            elif lead == 'flute': put(reverb(flute(f * 2, d + .15), 1.6, .45, 4600, .4), k, .40 * gl, .10)
    if S: y = singsaw(S, seed=seed); put(y, k0 - 1, (.55 if lead == 'saw' else .34) * gl)
    for b in range(k0 // 6, -(-k1 // 6)):
        r_, *h = ((CA, CB)[((b // 8) % 2) if part is None else part])[b % 8]
        for j, w in ((0, 1.0), (3, .72)):
            if low and k0 <= b * 6 + j < k1: put(upright(hz(up(r_) + (7 if j and r_ < 41 else 0)), min(.8, (k1 - b * 6 - j) * e + .2)), b * 6 + j, .62 * w * low, -.05)
            if kick and k0 <= b * 6 + j < k1: put(drum(70, .4), b * 6 + j, kick * w)
        if comp == 'pad' and k0 <= b * 6 < k1: d = min(6, k1 - b * 6) * e; put(pad([hz(up(m)) for m in h], d + .5, .25, .5, 1500, .005), b * 6, .55 * gc)
        elif comp:
            for j, i, w in ((1, 0, .8), (2, 1, 1.0), (4, 2, .85), (5, 1, .9)) if comp == 'uke' else ((0, 0, .7), (1, 1, .7), (2, 2, .9), (3, 1, .8), (4, 2, .7), (5, 1, .6)):
                if k0 <= b * 6 + j < k1: put(uke(hz(up(h[i])), .8, i + 3) if comp == 'uke' else string(hz(up(h[i]) + 12), .9, .5, .992, i + 3), b * 6 + j, (.24 if comp == 'uke' else .15) * w * gc, -.3)
    return x
def callname(t_=0.0, f=(64, 69, 67, 64), e=E, lead='saw', shift=0, major=False, tail=1.4):
    """Only her name: four notes, short-LONG-short-short."""
    q = [(m if not major else MAJ.get(m, m)) + shift for m in f]; N_ = list(zip((0, 1, 3, 4), (1, 2, 1, 2.6), q))
    if lead == 'saw': return singsaw([(hz(m), k * e, l * e * .97) for k, l, m in N_], tail=tail)
    x = np.zeros((int((7 * e + tail) * SR), 2)); fn = {'mbox': lambda f, d: reverb(mbox(f * 2, 1.4), 1.4, .45, 6000, .4), 'bowed': lambda f, d: reverb(bowed(f / 2, d * .95), 1.8, .5, 2600, .4), 'reed': lambda f, d: reverb(reed(f, d * .96), 1.0, .3, 4000, .25), 'uke': lambda f, d: uke(f, d + .5)}[lead]
    for k, l, m in N_: y = fn(hz(m), l * e); y = y if y.ndim == 2 else np.stack([y, y], 1); i = int(k * e * SR); m_ = min(len(y), len(x) - i); x[i:i + m_] += y[:m_]
    return x
