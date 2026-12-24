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

# ---------- wolves (night 8) ----------
def ease_(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def howl(f=440, d=1.5, seed=1, fall=.30, breath=.10):
    """One wolf: the voice slides up into the note, holds it with a slow waver, and sinks at the end."""
    r = np.random.default_rng(seed); t = T(d); x = t / d; a = r.uniform(.16, .26); g = .58 + .42 * ease_(t / a); dr = 1 + .022 * np.sin(2 * np.pi * r.uniform(.45, .8) * t + r.uniform(0, 6)) + .006 * np.sin(2 * np.pi * r.uniform(4.8, 5.8) * t) * np.clip(t / .5, 0, 1); fr = f * g * dr * (1 - fall * np.clip((x - .72) / .28, 0, 1) ** 1.5); ph = 2 * np.pi * np.cumsum(fr) / SR
    s = np.sin(ph) + .46 * np.sin(2 * ph + .4) + .24 * np.sin(3 * ph + 1.1) + .11 * np.sin(4 * ph) + .05 * np.sin(5 * ph + .7); y = np.tanh(s * .85) + breath * filt(white(d), [f * .9, min(f * 3.2, 9000)], 'band', 1); return filt(y, 3000, 'low', 1) * np.clip(t / .09, 0, 1) * np.clip((d - t) / (d * .22), 0, 1) ** .8 * .8
CHORD = (329.6, 392.0, 493.9, 440.0, 587.3, 247.0)      # E minor, so a pack is a choir
def pack_howl(d=1.4, stop=None, seed=1, wet=.40, small=True, spread=.20, chord=CHORD, tail=1.8):
    """The whole pack, each a little late. stop: second at which they all shut up at once (the echo goes on)."""
    r = np.random.default_rng(seed); x = np.zeros((int((d + .1) * SR), 2)); V_ = list(chord) + ([880.0] if small else [])
    for i, f in enumerate(V_):
        dl = (0, .05, .11, .16, .08, .20, .26)[i % 7] * spread / .20; y = howl(f * r.uniform(.992, 1.008), max(.3, d - dl), seed * 10 + i, breath=.09) * (.50 if i < 5 else .34) * (.55 if f > 800 else 1); p = (-.7, .6, -.25, .35, .8, -.5, .1)[i % 7]; k = int(dl * SR); m = min(len(y), len(x) - k); x[k:k + m, 0] += y[:m] * (1 - p) * .7; x[k:k + m, 1] += y[:m] * (1 + p) * .7
    if stop is not None: t = np.arange(len(x)) / SR; x *= np.clip((stop - t) / .045, 0, 1)[:, None]
    return reverb(x, tail, .60, 3600, wet, 21) * .42
def aroo(f=760, d=.52):
    """The smallest one, late, and it sounds like a question."""
    t = T(d); x = t / d; fr = f * (.72 + .34 * ease_(x * 2.2) - .20 * ease_((x - .42) * 6) * (x < .72) + .30 * ease_((x - .66) * 3.4)) * (1 + .012 * np.sin(2 * np.pi * 9 * t)); ph = 2 * np.pi * np.cumsum(fr) / SR; y = np.sin(ph) + .42 * np.sin(2 * ph) + .24 * np.sin(3 * ph) + .10 * np.sin(4 * ph) + filt(white(d), [900, 4200], 'band') * .16; return np.tanh(y * .9) * adsr(d, .03, .12) * .55
def big_yawn(d=.9, f=300, seed=1):
    """A dog's yawn: air in, a thin whine that climbs, and a snap at the end."""
    t = T(d) / d; fr = f * (1 + .9 * np.sin(np.pi * np.clip(t * 1.05, 0, 1)) ** 1.4); ph = 2 * np.pi * np.cumsum(fr) / SR; w = np.sin(np.pi * np.clip((t - .1) / .85, 0, 1)); y = (sum(np.sin(ph * k) / k ** 1.3 for k in range(1, 8)) * .30 + filt(white(d), [700, 3600], 'band') * .38) * w; k = filt(white(.05), [300, 2400], 'band') * decay(.05, .012) * 1.4; y[-len(k):] += k; return y
def rings(d=.32, n=9, seed=4):
    """Curtain rings run along a rod."""
    r = np.random.default_rng(seed); x = filt(white(d + .1), [900, 6000], 'band') * adsr(d + .1, .03, .12) * .35
    for i in range(n): y = sum(tone(f, .12) * r.uniform(.3, 1) for f in r.uniform(2600, 6200, 4)) * decay(.12, .018, .001) / 3; k = int((i + r.uniform(0, .6)) * d / n * SR); m = min(len(y), len(x) - k); x[k:k + m] += y[:m] * r.uniform(.4, 1)
    return x
def clap(): return filt(white(.10), [500, 3800], 'band') * decay(.10, .016) * 1.6
def flutter(d, rate=15): return filt(white(d), [1200, 6500], 'band') * (.25 + .75 * np.abs(np.sin(np.pi * rate * T(d))) ** 2) * adsr(d, .05, .12)      # paper in the wind
def stamp_(): x = np.zeros(int(.3 * SR)); a, b = thump(74) * 1.1, clap() * .8; x[:len(a)] += a; x[:len(b)] += b; return x      # a rubber stamp on wood
def slide_whistle(f0, f1, d): t = T(d); fr = f0 * (f1 / f0) ** (t / d); ph = 2 * np.pi * np.cumsum(fr * (1 + .012 * np.sin(2 * np.pi * 7 * t))) / SR; return (np.sin(ph) + .18 * np.sin(3 * ph) + filt(white(d), [f0, 5000], 'band') * .06) * adsr(d, .02, .05)

# ---------- a house without power (night 9) ----------
def behind_door(x): return filt(filt(x, 1500, 'low', 2), 140, 'high') + .16 * filt(x, [1500, 3000], 'band')      # a voice through two inches of wood: dull, but every word can be followed
def fist_on_door(g=1.0, seed=1):
    """One knock with the side of a fist, heard from the hall: the panel booms, the chain jumps."""
    r = np.random.default_rng(seed); d = .5; x = np.zeros(int(d * SR)); k = thump(88) * 1.25; x[:len(k)] += k; x += (tone(168, d, (1, .4)) * decay(d, .045) + tone(247, d) * decay(d, .032) * .6) * .9; x += filt(white(d), [300, 2200], 'band') * decay(d, .010) * 1.3; j = int(.02 * SR); c = sum(tone(f, .2) * r.uniform(.3, 1) for f in r.uniform(3000, 6500, 5)) * decay(.2, .03) / 5; x[j:j + len(c)] += c * .30; return reverb(x * g, .8, .20, 2600, .35, 31)
def chain(d=.4, seed=2, n=9):
    """A door chain sliding into its plate."""
    r = np.random.default_rng(seed); x = np.zeros(int((d + .3) * SR))
    for i in range(n): y = sum(tone(f, .16) * r.uniform(.2, 1) for f in r.uniform(2400, 7000, 5)) * decay(.16, .014, .001) / 4; k = int((i + r.uniform(0, .7)) * d / n * SR); x[k:k + len(y)] += y * r.uniform(.5, 1)
    y = clunk(520, .25) * .5; k = int(d * SR); x[k:k + len(y)] += y; return x
def power_down(d=.55, f=118, seed=1):
    """A house going dark: a relay drops, the hum of everything in it sinks away."""
    x = np.tanh(sum(sweep(f * h, f * h * .28, d, .7) / h for h in (1, 2, 3, 5))) * decay(d, .20) * .55; k = clunk(150 + 20 * seed, .4) * .75; x[:min(len(x), len(k))] += k[:len(x)]; q = static(.07, 700) * .5; x[:len(q)] += q; return x
def power_up(d=.9): t = T(d); x = np.tanh(sum(np.sin(2 * np.pi * 60 * h * t + h) / h for h in (1, 2, 3, 4, 6))) * np.clip(t / .5, 0, 1) * np.clip((d - t) / .25, 0, 1) * .35; k = click(1700) * 1.2; x[:len(k)] += k; return x
def meow(f=560, d=.62, seed=1, up=.35):
    """'Mrr-ow': closed, open, closed."""
    t = T(d); x = t / d; fr = f * (1 + up * np.sin(np.pi * np.clip(x * 1.25, 0, 1)) - .22 * np.clip((x - .6) / .4, 0, 1)) * (1 + .010 * np.sin(2 * np.pi * 26 * t) * (x < .25) + .006 * np.sin(2 * np.pi * 6 * t)); ph = 2 * np.pi * np.cumsum(fr) / SR; s = sum(np.sin(ph * k + k) / k ** .85 for k in range(1, 16)); w = np.sin(np.pi * np.clip((x - .08) / .86, 0, 1)) ** 1.3
    return (filt(s, 850) * (1 - .75 * w) + filt(s, [900, 2300], 'band') * w * 1.2 + filt(s, [2300, 5200], 'band') * w * .35 + filt(white(d), [1500, 6000], 'band') * .05 * w) * adsr(d, .05, .16) * .42
def purr(d): t = T(d); return filt(white(d), [60, 520], 'band') * (.25 + .75 * np.clip(np.sin(2 * np.pi * 25 * t), 0, 1) ** 1.5) * (.65 + .35 * np.sin(2 * np.pi * .75 * t)) * adsr(d, .2, .3) * 1.5
def ringtone(n=2, gap=.95):
    """A phone nobody expected: a small marimba figure and the buzz of the case on wood."""
    x = np.zeros(int((n * gap + .6) * SR))
    for r_ in range(n):
        for i, f in enumerate((987.8, 784.0, 987.8, 1174.7)): y = tone(f, .28, (1, .0, .12)) * decay(.28, .07) * .8; k = int((r_ * gap + i * .115) * SR); x[k:k + len(y)] += y
        y = np.tanh(tone(172, .46, (1, .6, .4)) * 1.6) * (np.sin(2 * np.pi * 26 * T(.46)) > -.2) * adsr(.46, .01, .04) * .16; k = int(r_ * gap * SR); x[k:k + len(y)] += y
    return x
def toy_squeak(): a = squeak(.13, 1150) * 1.2; b = squeak(.18, 860); return np.concatenate([a, np.zeros(int(.03 * SR)), b])
def whoof(d=.7): t = T(d); return filt(white(d), [90, 900], 'band') * np.clip(t / .12, 0, 1) * np.exp(-t / .28) * 1.6      # a flame jumps up
def rewind(x, d=1.2, speed=2.6):
    """Any sound played backwards and fast, through a thin speaker: tape going back."""
    y = np.interp(np.arange(0, len(x) - 1, speed), np.arange(len(x)), x)[::-1]; y = y[:int(d * SR)]; return np.tanh(filt(y, [500, 3200], 'band') * 2.5) * .5
