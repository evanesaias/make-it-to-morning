"""More sounds for the kit, also made from nothing: ice, water, breath (night 7); ski lift, waltz, singing, keys, penguins (night 6)."""
from sound import *
# ---------- new sounds: ice, water, breath ----------
def crackle_ice(d=.55, seed=1, big=1.0):
    """Ice giving way: one hard crack, then a run of smaller ones, with a low knock under it."""
    r = np.random.default_rng(seed); n = int(d * SR); x = np.zeros(n); t0 = 0.0; g = 1.0
    while t0 < d - .05:
        k = int(t0 * SR); L_ = min(n - k, int(r.uniform(.018, .060) * SR)); b = r.normal(0, 1, L_) * np.exp(-np.arange(L_) / SR / r.uniform(.003, .012)); x[k:k + L_] += b * g; t0 += r.exponential(.028) + .006; g *= r.uniform(.72, .98)
    y = filt(x, [700, 7800], 'band') * 1.5 + filt(x, [180, 900], 'band') * 1.3; m = min(n, int(.3 * SR)); y[:m] += (sweep(190, 60, .3) * decay(.3, .05))[:m] * .9 * big; return y / np.abs(y).max()
def groan_ice(d=1.6, f0=150, f1=62, seed=1):
    """The whole lake complains."""
    r = np.random.default_rng(seed); n = int(d * SR); f = np.linspace(f0, f1, n) * (1 + .10 * np.interp(np.arange(n), np.linspace(0, n, 14), r.normal(0, 1, 14))); ph = 2 * np.pi * np.cumsum(f) / SR
    return reverb(filt(np.tanh((np.sin(ph) + .6 * np.sin(2.01 * ph) + .35 * np.sin(3.98 * ph)) * 1.6), 900) * adsr(d, .12, d * .5, 1.4), 1.8, .6, 2600, .45, 7)
def blip(f=620, d=.07): return sweep(f, f * 1.9, d, .8) * adsr(d, .004, d * .7) * .9     # one bubble
def bubbling(d, n=20, lo=260, hi=900, seed=3):
    r = np.random.default_rng(seed); out_ = np.zeros((int(d * SR), 2))
    for _ in range(n): f = r.uniform(lo, hi); b = blip(f, r.uniform(.04, .12)) * r.uniform(.3, 1); i = int(r.uniform(0, max(.01, d - .13)) * SR); p = r.uniform(-.7, .7); m = min(len(b), len(out_) - i); out_[i:i + m, 0] += b[:m] * (1 - p); out_[i:i + m, 1] += b[:m] * (1 + p)
    return out_
def splashing(d=1.1, size=1.0, seed=2):
    """Something falls into water: slap, spray, and bubbles closing over it."""
    r = np.random.default_rng(seed); n = int(d * SR); t = T(d)[:n]; w = r.normal(0, 1, n); body = filt(w, [160, 1300], 'band') * np.exp(-t / (.13 * size)) * 1.7 + filt(w, [1300, 7000], 'band') * np.exp(-t / (.24 * size)) * np.clip(t / .02, 0, 1) * .75; x = np.stack([body, np.roll(body, 90)], 1); b = bubbling(d, int(16 * size), 240, 800, seed) * .30; x[:len(b)] += b[:n]
    k = sweep(150, 52, .30) * decay(.30, .07) * 1.1 * size; x[:min(n, len(k))] += k[:n, None]; x = x * adsr(d, .002, .12)[:n, None]; return x / np.abs(x).max()
def breath_in(d=.9, sharp=0.0):
    t = T(d) / d; x = white(d); return (filt(x, [700, 2600], 'band') * 1.1 + filt(x, [2600, 6500], 'band') * (.35 + .5 * sharp)) * np.clip(t / (.55 - .4 * sharp), 0, 1) ** 1.5 * np.clip((1 - t) / .14, 0, 1) * .55
def breath_out(d=1.1):
    t = T(d) / d; x = white(d); return (filt(x, [380, 1500], 'band') * 1.3 + filt(x, [1500, 4200], 'band') * .30) * np.clip(t / .10, 0, 1) * (1 - t) ** 1.5
def drip(f=1150): return reverb(sweep(f, f * 1.75, .045) * decay(.045, .014) + np.pad(sweep(f * .7, f * 1.3, .05) * decay(.05, .014) * .5, (0, 0))[:int(.045 * SR)], .7, .2, 6500, .5, 4)
def glass(f, d=1.6):
    """A wet finger on the rim of a glass, struck once."""
    return sum(a * tone(f * m, d) * decay(d, q, .004) for m, a, q in ((1, 1, .55), (2.76, .20, .22), (5.40, .07, .10), (.5, .18, .5)))
def under(x, f=420): return filt(filt(x, f), f) * 1.6 if x.ndim == 1 else np.stack([filt(filt(x[:, i], f), f) * 1.6 for i in (0, 1)], 1)
def rub(d, lo=260, hi=2400): return filt(white(d), [lo, hi], 'band') * adsr(d, .03, d * .6, 1.3)

# ---------- a step before mixdown ----------
def clear_words(E, V, M, X, B, want=7.5, most=9.0, music=.62, fx=1.02):
    """Turn music and effects down under the words of any line that would be less than `want` dB clear in the speech band. Call it right before mixdown."""
    n = V.n; e = np.sqrt(np.maximum(1e-9, filt((V.b ** 2).sum(1), 6, 'low', 1))); duck = 1 / (1 + (e / .05) ** 1.3 * .95); duck = np.minimum(duck, np.roll(duck, -int(.05 * SR)))[:, None]; rest = M.b * music * (.40 + .60 * duck) + X.b * fx * (.52 + .48 * duck) + B.b * (.30 + .70 * duck); sp = lambda q: filt(q[:, 0], [300, 4000], 'band'); dip = np.zeros(n)
    for o in E.L.values():
        i, j = int(o.t0 * SR), int(o.t1 * SR); on = np.zeros(j - i, bool)
        for _, a, b in o.words: on[int(a * SR) - i:int(b * SR) - i] = True
        g = min(most, want - 20 * np.log10(np.sqrt((sp(V.b[i:j])[on] ** 2).mean()) / np.sqrt((sp(rest[i:j])[on] ** 2).mean())))
        if g > 0:
            print(f'{o.key}: {g:.1f} dB lower under the words')
            for _, a, b in o.words: dip[max(0, int((a - .05) * SR)):int((b + .05) * SR)] = np.maximum(dip[max(0, int((a - .05) * SR)):int((b + .05) * SR)], g)
    k = 10 ** (-np.maximum(smooth(dip, .03), 0) / 20)[:, None]; X.b *= k; M.b *= k; B.b *= k

# ---------- the lift and its loudspeaker ----------
G4, B4, D5, G5 = 392.0, 493.9, 587.3, 784.0
WALTZ = ((G4, 1), (B4, 1), (D5, 1), (G5, 2), (740.0, 1), (659.3, 1), (523.3, 1), (440.0, 1), (D5, 3), (740.0, 1), (659.3, 1), (D5, 1), (B4, 2), (D5, 1), (440.0, 1), (370.0, 1), (440.0, 1), (G4, 3))
OOM = ((98.0, 196.0, 246.9), (146.8, 220.0, 293.7), (110.0, 220.0, 261.6), (146.8, 220.0, 370.0), (146.8, 220.0, 293.7), (98.0, 196.0, 246.9), (146.8, 220.0, 370.0), (98.0, 196.0, 246.9))
def waltz(beat=.235, bar0=0, bars=4, organ=True):
    """Our own ski lift waltz, one loop is 8 bars. organ: cheap keyboard; False: a music box."""
    x = np.zeros(int((bars * 3 * beat + 1.6) * SR)); pos = 0
    def put(y, t): i = int(t * SR); m = min(len(y), len(x) - i); x[i:i + m] += y[:m] if m > 0 else 0
    for f, k in WALTZ:
        t = (pos - bar0 * 3) * beat; pos += k
        if -1e-6 <= t < bars * 3 * beat: d = k * beat; put((np.tanh(tone(f, d, (1, .45, .30, .12)) * (1 + .10 * np.sin(2 * np.pi * 6.2 * T(d))) * 1.3) * adsr(d, .012, .06)) * .55 if organ else mbox(f * 2, max(.9, d * 1.6)) * .8, t)
    for b in range(bars):
        lo, a, c_ = OOM[(b + bar0) % 8]; t = b * 3 * beat
        if organ: put(bass(lo, beat * .9) * .7, t); [put(np.tanh((tone(a, beat * .5, (1, .4)) + tone(c_, beat * .5, (1, .4))) * .7) * adsr(beat * .5, .006, .05) * .30, t + beat * q) for q in (1, 2)]
        else: put(mbox(lo * 4, 1.2) * .35, t); [put((mbox(a * 2, .7) + mbox(c_ * 2, .7)) * .16, t + beat * q) for q in (1, 2)]
    return x
def tinny(x): return np.tanh(filt(filt(x, [520, 3300], 'band'), 520, 'high') * 2.4) * .55      # an old horn loudspeaker on a pole
def spin_up(x, d):
    """The tape gets going: speed rises from nothing to normal over the first d seconds."""
    n = int(d * SR); u = np.linspace(0, 1, n); pos = np.cumsum(u ** 1.4); return np.concatenate([np.interp(pos, np.arange(len(x)), x) * u ** .3, x[int(pos[-1]):]])
def lift_hum(d, f=46, rattle=.5):
    """Motor, rope and wheels of a running lift."""
    x = motor(d, f, f, .35) * .8 + .12 * np.sin(2 * np.pi * 100 * T(d)); w = np.zeros(len(x)); t = .05
    while t < d - .1: k = int(t * SR); y = click(700) * .5; m = min(len(y), len(w) - k); w[k:k + m] += y[:m]; t += .118
    return x + rattle * w
def breaker(f=120, seed=1):
    """A big switch thrown somewhere up the hill, and the lamp dying after it."""
    r = np.random.default_rng(seed); d = .9; x = np.zeros(int(d * SR)); k = thump(f) * 1.1; x[:len(k)] += k; q = click(1500) * 1.3; x[:len(q)] += q; x += sum(np.sin(2 * np.pi * 100 * h * T(d)) / h for h in (1, 2, 3)) * np.exp(-T(d) / .10) * .12; return reverb(x + clunk(f * 1.7, d) * .35, 1.4, .42, 3600, .5, int(r.integers(1, 99)))
def keyring(d=.6, seed=3, rate=14):
    """Keys shaken on a ring."""
    r = np.random.default_rng(seed); x = np.zeros(int((d + .4) * SR)); t = 0.0
    while t < d: y = sum(tone(f, .22) * r.uniform(.3, 1) for f in r.uniform(3100, 8200, 5)) * decay(.22, r.uniform(.018, .05), .001) / 4; i = int(t * SR); x[i:i + len(y)] += y * r.uniform(.4, 1); t += r.uniform(.5, 1.5) / rate
    return x
def sing(f, d, seed=1, dark=1.0):
    """One sung 'la'. dark: 1 a man, .8 a bigger man."""
    r = np.random.default_rng(seed); t = T(d); fr = f * (1 + .012 * np.sin(2 * np.pi * 5.6 * t + seed) * np.clip(t / .12, 0, 1)) * (1 - .05 * np.exp(-t / .03)); ph = 2 * np.pi * np.cumsum(fr) / SR; src = sum(np.sin(ph * k) / k ** .9 for k in range(1, 22)) + r.normal(0, .12, len(t))
    y = sum(filt(src, [fc * dark * (1 - bw), fc * dark * (1 + bw)], 'band') * g for fc, bw, g in ((730, .16, 1.0), (1090, .12, .75), (2440, .08, .35), (3400, .08, .18))) + filt(src, 420) * .25; return np.tanh(y * .8) * adsr(d, .03, .07)
def honk(f=520, d=.16, seed=1):
    """A penguin with an opinion."""
    r = np.random.default_rng(seed); t = T(d); fr = f * (1 + .10 * np.sin(np.pi * t / d)) * (1 + .03 * np.sign(np.sin(2 * np.pi * 34 * t))); ph = 2 * np.pi * np.cumsum(fr) / SR; return filt(np.tanh(sum(np.sin(ph * k) / k ** .6 for k in range(1, 10)) * .8) + r.normal(0, .10, len(t)), [420, 3200], 'band') * adsr(d, .012, .05)
def knock(f=240, d=.18): return (tone(f, d, (1, .5, .3)) * decay(d, .030) + filt(white(d), [500, 2600], 'band') * decay(d, .010)) * .9      # wood on wood
def snore(d=1.0): t = T(d); return filt(white(d), [120, 900], 'band') * (.35 + .65 * np.clip(np.sin(2 * np.pi * np.linspace(24, 31, len(t)) * t), 0, 1) ** 2) * adsr(d, d * .5, d * .25) * 1.5
def squeak(d=.5, f=900): t = T(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + .30 * np.sin(np.pi * t / d)) * (1 + .02 * np.sin(2 * np.pi * 60 * t))) / SR) * (.6 + .4 * np.sin(2 * np.pi * 47 * t)) * adsr(d, .08, .2)
