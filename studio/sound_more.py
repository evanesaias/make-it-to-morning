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
def clear_words(E, V, M, X, B, want=7.5, most=9.0, music=.62, fx=1.02, more={}):
    """Turn music and effects down under the words of any line that would be less than `want` dB clear in the speech band. Call it right before mixdown. more: lines that need more than that, such as {'hook': 11}."""
    n = V.n; e = np.sqrt(np.maximum(1e-9, filt((V.b ** 2).sum(1), 6, 'low', 1))); duck = 1 / (1 + (e / .05) ** 1.3 * .95); duck = np.minimum(duck, np.roll(duck, -int(.05 * SR)))[:, None]; rest = M.b * music * (.40 + .60 * duck) + X.b * fx * (.52 + .48 * duck) + B.b * (.30 + .70 * duck); sp = lambda q: filt(q[:, 0], [300, 4000], 'band'); dip = np.zeros(n)
    for o in E.L.values():
        i, j = int(o.t0 * SR), int(o.t1 * SR); on = np.zeros(j - i, bool)
        for _, a, b in o.words: on[int(a * SR) - i:int(b * SR) - i] = True
        g = min(most, more.get(o.key, want) - 20 * np.log10(np.sqrt((sp(V.b[i:j])[on] ** 2).mean()) / np.sqrt((sp(rest[i:j])[on] ** 2).mean())))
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

# ---------- a flat sea, and what is in it (night 10) ----------
def lapping(d, seed=5):
    """Small water against a hull: soft, uneven, from both sides."""
    r = np.random.default_rng(seed); n = int(d * SR); out_ = np.zeros((n, 2)); t = 0.0
    while t < d - .1:
        L_ = r.uniform(.45, 1.1); k = int(t * SR); m = min(n - k, int(L_ * SR)); x = r.normal(0, 1, m); u = np.arange(m) / m; f = r.uniform(300, 620); y = filt(x, [f, f * 2.6], 'band') * np.sin(np.pi * u ** .6) ** 2 * r.uniform(.35, 1); p = r.uniform(-.7, .7); out_[k:k + m, 0] += y * (1 - p); out_[k:k + m, 1] += y * (1 + p)
        if r.random() < .5: b = blip(r.uniform(260, 620), r.uniform(.05, .11)) * r.uniform(.08, .22); j = k + int(r.uniform(.1, .5) * SR); m2 = min(len(b), n - j); (out_.__setitem__((slice(j, j + m2), 0), out_[j:j + m2, 0] + b[:m2] * (1 - p)), out_.__setitem__((slice(j, j + m2), 1), out_[j:j + m2, 1] + b[:m2] * (1 + p))) if m2 > 0 else None
        t += r.uniform(.30, .95)
    return out_
def gull(f=1450, n=3, seed=1):
    """A gull, far off."""
    r = np.random.default_rng(seed); q = []
    for i in range(n): d = r.uniform(.16, .26); t = T(d) / d; fr = f * (1 + .28 * np.sin(np.pi * np.clip(t * 1.3, 0, 1)) - .30 * t) * r.uniform(.94, 1.06); ph = 2 * np.pi * np.cumsum(fr) / SR; q += [np.tanh((np.sin(ph) + .6 * np.sin(2 * ph) + .4 * np.sin(3 * ph)) * 1.3) * adsr(d, .02, .08) * (1 - .18 * i), np.zeros(int(r.uniform(.05, .12) * SR))]
    return reverb(filt(np.concatenate(q), [700, 5200], 'band'), 1.4, .4, 5200, .45, 17)
def rotor(d, rate=12.0): t = T(d); return (filt(white(d), [60, 420], 'band') * 1.6 + filt(white(d), [420, 1800], 'band') * .35) * (.12 + .88 * np.clip(np.sin(2 * np.pi * rate * t), 0, 1) ** 2.2) + .25 * np.tanh(3 * np.sin(2 * np.pi * rate * 2 * t)) * .3      # helicopter blades
def flare_burn(d):
    """A hand flare: fierce hiss, spitting, a low roar under it."""
    return (filt(white(d), [2200, 9500], 'band') * .8 + crackle(d, 110) * .55 + filt(white(d), [140, 700], 'band') * .9) * (.86 + .14 * np.sin(2 * np.pi * 17 * T(d))) * adsr(d, .03, .12)
def deep_groan(d=2.4, f0=62, f1=38, seed=1, wet=.6):
    """Something very big, far down, moves its jaw."""
    r = np.random.default_rng(seed); n = int(d * SR); f = np.linspace(f0, f1, n) * (1 + .13 * np.interp(np.arange(n), np.linspace(0, n, 11), r.normal(0, 1, 11))); ph = 2 * np.pi * np.cumsum(f) / SR; x = np.tanh((np.sin(ph) + .7 * np.sin(2 * ph + .4) + .5 * np.sin(3.01 * ph) + .3 * np.sin(5.02 * ph)) * 1.8)
    return reverb(filt(x, 720) * adsr(d, d * .25, d * .45, 1.2) + filt(white(d), [70, 300], 'band') * .5 * adsr(d, d * .3, d * .5), 2.2, .7, 1800, wet, 23)
def chomp():
    """Two rows of teeth meet."""
    d = .55; x = np.zeros(int(d * SR))
    for t0, g in ((0, 1), (.014, .8), (.030, .55)): y = (tone(310, .2, (1, .7, .5, .4)) * decay(.2, .020) + filt(white(.2), [700, 5200], 'band') * decay(.2, .010) * 1.5) * g; k = int(t0 * SR); x[k:k + len(y)] += y
    b = boom(d, 58) * 1.4; x[:len(b)] += b[:len(x)]; return x
def twang(f=180, d=.7): t = T(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + .10 * np.sin(2 * np.pi * 9 * t) * np.exp(-t / .2))) / SR) * decay(d, .16) + .4 * np.sin(2 * np.pi * np.cumsum(f * 2.7 * (1 + .1 * np.sin(2 * np.pi * 9 * t))) / SR) * decay(d, .07)      # a bent rod let go
def reed(f, d):
    """Two reeds of a small concertina, a hair apart."""
    t = T(d); x = sum(np.sin(2 * np.pi * f * k * s * t + k) / k ** .95 for k in range(1, 8) for s in (.997, 1.003)); return filt(np.tanh(x * .55), [180, 2900], 'band') * adsr(d, .035, .07) * (.9 + .1 * np.sin(2 * np.pi * 5.2 * t))
SHANTY = ((293.7, 2), (349.2, 1), (440.0, 2), (587.3, 1), (523.3, 2), (440.0, 1), (392.0, 3), (349.2, 2), (392.0, 1), (440.0, 2), (349.2, 1), (329.6, 2), (277.2, 1), (293.7, 3))      # our own, four bars of 6/8 in D minor
def shanty(k=14, step_=.165, voice='reed', shift=1.0, major=False):
    x = np.zeros(int((sum(b for _, b in SHANTY[:k]) * step_ + 1.3) * SR)); pos = 0
    for f, b in SHANTY[:k]:
        f = {349.2: 370.0, 523.3: 554.4}.get(f, f) * shift if major else f * shift; y = reed(f, b * step_ * .96) * .8 if voice == 'reed' else pluck(f, .7, 2600) if voice == 'pluck' else mbox(f * 2, 1.1) * .8; i = int(pos * step_ * SR); m = min(len(y), len(x) - i); x[i:i + m] += y[:m]; pos += b
    return x
def mumble(d=1.2, f=150, seed=3):
    """A radio announcer heard through a hull and a lot of water: the tune of speech and none of the words."""
    r = np.random.default_rng(seed); x = np.zeros(int(d * SR)); t = 0.0
    while t < d - .12: L_ = r.uniform(.08, .17); y = sing(f * r.uniform(.85, 1.25), L_, int(r.integers(1, 99)), r.uniform(.8, 1.1)); k = int(t * SR); m = min(len(y), len(x) - k); x[k:k + m] += y[:m]; t += L_ * r.uniform(.95, 1.35)
    return filt(filt(x, 620), 620) * 1.6

def shot_levels(E, V, M, X, B, music=.62, fx=1.02):
    """One row per shot: how loud voice, music, effects and bed are (dB) and the highest peak of the sum. Finds shots that are too empty or too full without listening."""
    db = lambda x: f'{20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-6):6.1f}'
    print('shot            from   voice  music effects  bed   peak')
    for (a, f), b in zip(E.SHOTS, E.STARTS[1:]):
        s = slice(int(a * SR), int(b * SR)); print(f'{f.__name__:13s} {a:6.2f} {db(V.b[s])} {db(M.b[s] * music)} {db(X.b[s] * fx)} {db(B.b[s])} {np.abs(V.b[s] + M.b[s] * music + X.b[s] * fx + B.b[s]).max():6.2f}')

# ---------- desert (night 11) ----------
from scipy.signal import lfilter
def string(f, d=1.4, bright=.55, damp=.996, seed=1):
    """A plucked steel string: a burst of noise going round a loop."""
    r = np.random.default_rng(seed + int(f)); n = int(d * SR); N = max(2, int(SR / f - .5)); x = np.zeros(n); b = r.normal(0, 1, N); b = filt(np.tile(b, 3), 900 + 7000 * bright)[N:2 * N]; x[:N] = b - b.mean(); a = np.zeros(N + 2); a[0] = 1; a[N] = -.5 * damp; a[N + 1] = -.5 * damp
    y = lfilter([1.0], a, x); y = filt(y, 70, 'high'); return y / (np.abs(y).max() + 1e-9) * np.clip((d - T(d)[:n]) / .08, 0, 1)
def twangy(f, d=1.6, seed=1, wet=.40): return reverb(np.tanh(string(f, d, .7, .9965, seed) * 1.5) * (1 + .12 * np.sin(2 * np.pi * 5.5 * T(d)[:int(d * SR)])), 1.6, .45, 4200, wet, 19)      # the same string through an amplifier with a spring in it
def whistle(f, d, seed=1, slide_=.94):
    """Somebody whistles, a long way off."""
    t = T(d); fr = f * (slide_ + (1 - slide_) * np.clip(t / .09, 0, 1)) * (1 + .010 * np.sin(2 * np.pi * 5.4 * t) * np.clip((t - .15) / .2, 0, 1)); ph = 2 * np.pi * np.cumsum(fr) / SR; return (np.sin(ph) + .05 * np.sin(2 * ph) + filt(white(d), [f * .8, f * 1.5], 'band', 1) * .22) * adsr(d, .05, .10)
def boing(f=170, d=.6): t = T(d); ph = 2 * np.pi * np.cumsum(f * (1 + .55 * np.sin(2 * np.pi * 11 * t) * np.exp(-t / .22)) * (1 + .4 * t)) / SR; return (np.sin(ph) + .5 * np.sin(2 * ph) + .25 * np.sin(3 * ph)) * decay(d, .17)
def shaker(d, step_=.15, pat=(1, .4, .7, .4)):
    x = np.zeros(int((d + .1) * SR)); i = 0
    while i * step_ < d: y = filt(white(.06), [4200, 11000], 'band') * decay(.06, .014, .004) * pat[i % len(pat)]; k = int(i * step_ * SR); x[k:k + len(y)] += y; i += 1
    return x[:int(d * SR)]
def sizzle(d): return (filt(white(d), [2600, 9500], 'band') * .7 + crackle(d, 170) * .55) * adsr(d, .03, d * .4)
def heat_buzz(d): t = T(d); return filt(white(d), [3600, 6400], 'band') * (.25 + .75 * np.clip(np.sin(2 * np.pi * 47 * t), 0, 1)) * (.6 + .4 * np.sin(2 * np.pi * .35 * t))      # insects that love a hundred degrees
def gulps(n=4, gap=.24): x = np.zeros(int((n * gap + .3) * SR)); [x.__setitem__(slice(int(i * gap * SR), int(i * gap * SR) + int(.12 * SR)), sweep(190 - 8 * i, 420, .12, .7) * adsr(.12, .01, .06)) for i in range(n)]; return x
def pickup(d, f0=30, f1=22): return motor(d, f0, f1, .55) * adsr(d, .1, .25) + filt(white(d), [250, 1500], 'band') * .25 * adsr(d, .1, .4)
DESERT = ((440.0, 1.5), (523.3, .5), (659.3, 1), (587.3, 1), (523.3, .5), (493.9, .5), (440.0, 2))      # our own, for the cactus, A minor
def desert_tune(k=7, beat=.40, voice='string', shift=1.0):
    x = np.zeros((int((sum(b for _, b in DESERT[:k]) * beat + 2.4) * SR), 2)); pos = 0
    for i, (f, b) in enumerate(DESERT[:k]):
        f *= shift; y = twangy(f / 2, 1.5, i) if voice == 'string' else reverb(whistle(f * 1.0, b * beat * .94, i), 1.6, .5, 6000, .5, 13) if voice == 'whistle' else np.stack([string(f, .8, .8, .990, i)] * 2, 1); j = int(pos * beat * SR); m = min(len(y), len(x) - j); x[j:j + m] += y[:m]; pos += b
    return x

# ---------- round and round (night 12) ----------
ROUND = ((146.8, 220.0, 293.7, 349.2, 293.7, 220.0), (116.5, 174.6, 233.1, 293.7, 233.1, 174.6), (98.0, 146.8, 196.0, 233.1, 196.0, 146.8), (110.0, 164.8, 220.0, 277.2, 220.0, 164.8))      # D minor, B flat, G minor, A: six notes up and down again
WHIRL = ((698.5, 1), (659.3, 1), (698.5, 1), (880.0, 2), (698.5, 1), (587.3, 1), (554.4, 1), (587.3, 1), (698.5, 2), (587.3, 1), (466.2, 1), (440.0, 1), (466.2, 1), (587.3, 2), (466.2, 1), (440.0, 1), (554.4, 1), (659.3, 1), (784.0, 2), (659.3, 1), (587.3, 6))      # our own: every bar turns on the spot one step lower
def roundabout(d, step0=.25, step1=None, voice='pluck', shift=1.0, bar0=0, major=False, swing=.0):
    """The six notes for d seconds. The time between two notes goes from step0 to step1, like a merry-go-round that will not stop."""
    step1 = step1 or step0; x = np.zeros(int((d + 1.4) * SR)); t, i = 0.0, 0
    while t < d - .02:
        f = ROUND[(i // 6 + bar0) % 4][i % 6] * shift; f = f * 1.0595 if major and abs(f / shift - 349.2) < 1 else f; st = step0 * (step1 / step0) ** (t / d); g = (1.0, .55, .7, .85, .6, .5)[i % 6]
        y = {'pluck': lambda: pluck(f, .6, 1900), 'mbox': lambda: mbox(f * 4, .9) * .55, 'string': lambda: string(f, .9, .75, .994, i % 5) * .8, 'reed': lambda: reed(f * 2, max(.06, st * .92)) * .7}[voice](); k = int((t + swing * st * (i % 2)) * SR); m = min(len(y), len(x) - k); x[k:k + m] += y[:m] * g; t += st; i += 1
    return x
def fairground(beat=.095, organ=1.0):
    """The same turn at full speed: melody on two reeds, bass and pah-pah under it."""
    x = np.zeros(int((sum(b for _, b in WHIRL) * beat + 1.0) * SR)); pos = 0
    def put(y, t): k = int(t * SR); m = min(len(y), len(x) - k); x[k:k + m] += y[:m] if m > 0 else 0
    for f, b in WHIRL: y = reed(f, b * beat * .96) + .5 * reed(f * 2, b * beat * .96); put(y * .8 * organ, pos * beat); put(mbox(f * 2, .5) * .20, pos * beat); pos += b
    for bar in range(5):
        c_ = ROUND[bar % 4]
        for h in (0, 1): t = (bar * 6 + h * 3) * beat; put(bass(c_[0 if h == 0 else 1] * (1 if c_[0] > 100 else 2) / 1.0, beat * 2.2) * .8, t); [put(np.tanh((tone(c_[2], beat * .6, (1, .5, .2)) + tone(c_[3], beat * .6, (1, .5, .2))) * .8) * adsr(beat * .6, .004, .03) * .34, t + beat * q) for q in (1, 2)]
    return x
def oink(f=170, d=.30, seed=1, rough=44):
    """One grunt: a rough low voice pushed through a nose."""
    r = np.random.default_rng(seed); t = T(d); x = t / d; n = len(t); fr = f * (.80 + .55 * np.sin(np.pi * np.clip(x * 1.2, 0, 1)) ** 1.4) * (1 + .05 * np.interp(np.arange(n), np.linspace(0, n, 14), r.normal(0, 1, 14))); ph = 2 * np.pi * np.cumsum(fr) / SR; g = .35 + .65 * np.clip(np.sin(2 * np.pi * rough * t), 0, 1) ** .6; src = (sum(np.sin(ph * k + k) / k ** .65 for k in range(1, 15)) + r.normal(0, .9, n)) * g
    return np.tanh((filt(src, [280, 620], 'band') * 1.1 + filt(src, [900, 1500], 'band') * .9 + filt(src, [2100, 2900], 'band') * .35) * .55) * adsr(d, .025, .09)
def snort(d=.26, rate=30, seed=2): r = np.random.default_rng(seed); t = T(d); return filt(r.normal(0, 1, len(t)), [420, 2600], 'band') * (.15 + .85 * np.clip(np.sin(2 * np.pi * rate * t), 0, 1) ** 1.5) * adsr(d, .05, .08) * 1.5
def maelstrom(d, seed=6):
    """A lot of water going the wrong way: a low roar with gurgles in it, from both sides."""
    r = np.random.default_rng(seed); n = int(d * SR); out_ = np.zeros((n, 2)); k = max(4, int(d * 3))
    for ch in (0, 1):
        w = r.normal(0, 1, n); y = filt(filt(w, 260), 260) * 2.6
        for f in (210, 340, 520, 790): e = np.interp(np.arange(n), np.linspace(0, n, k), r.uniform(0, 1, k) ** 2); y += filt(w, [f * .86, f * 1.16], 'band') * e * 1.5
        out_[:, ch] = y + filt(w, [1200, 4200], 'band') * .10
    return out_
def slurp(d=1.1):
    """The last of the bath water."""
    r = np.random.default_rng(9); n = int(d * SR); x = np.zeros(n); t = 0.0
    while t < d - .10: u = t / d; L_ = .095 - .045 * u; y = sweep(210 + 160 * u, 95 + 60 * u, L_, .6) * adsr(L_, .006, .03) * (1 - .3 * u) + filt(r.normal(0, 1, int(L_ * SR)), [300 + 500 * u, 1300 + 1500 * u], 'band') * adsr(L_, .01, .04) * (.35 + .7 * u); k = int(t * SR); m = min(len(y), n - k); x[k:k + m] += y[:m]; t += L_ * r.uniform(.80, 1.02)
    y = sweep(260, 1250, .22, 1.6) * adsr(.22, .03, .03) * .45 + filt(r.normal(0, 1, int(.22 * SR)), [700, 3600], 'band') * adsr(.22, .05, .02) * .9; x[-len(y):] += y; return np.tanh(x * 1.2)
def foghorn(d=1.5, f=87.3): x = np.tanh(sum(np.sin(2 * np.pi * f * k * T(d) + k) / k ** .8 for k in range(1, 9)) * .9) * (1 - .06 * np.clip((T(d) - d * .8) / (d * .2), 0, 1)); return reverb(filt(x, 520) * adsr(d, .12, .35), 2.6, .8, 1500, .8, 29)
def squeaky(d=.22, f=1700, seed=3):
    """A felt pen on plastic."""
    r = np.random.default_rng(seed); t = T(d); n = len(t); fr = f * (1 + .35 * np.sin(np.pi * t / d)) * (1 + .03 * np.interp(np.arange(n), np.linspace(0, n, 30), r.normal(0, 1, 30))); ph = 2 * np.pi * np.cumsum(fr) / SR; return (np.sin(ph) * .5 + .25 * np.sin(2 * ph) + filt(r.normal(0, 1, n), [2200, 7600], 'band') * .55) * (.5 + .5 * np.abs(np.sin(2 * np.pi * 21 * t))) * adsr(d, .02, .04)
def flaps(n=8, gap=.045, f=950):
    """The numbers on an old departure board turning over."""
    x = np.zeros(int((n * gap + .15) * SR))
    for i in range(n): y = np.concatenate([click(f * (1 + .15 * (i % 3))) * .9, np.zeros(200)]) + 0; k = int(i * gap * SR); x[k:k + len(y)] += y; z = filt(white(.03), [300, 1500], 'band') * decay(.03, .008) * .7; x[k:k + len(z)] += z
    return x
def tape_zip(d=.5):
    """A steel tape measure pulled out."""
    t = T(d); fr = np.linspace(120, 420, len(t)); ph = np.cumsum(fr) / SR; saw = 1 - 2 * (ph % 1); return (filt(saw, [700, 4200], 'band') * .7 + filt(white(d), [2500, 8000], 'band') * .35 * np.linspace(.3, 1, len(t))) * adsr(d, .02, .02)
def pass_by(d=1.0, lo=150, hi=1300, seed=1, way=1):
    """Something big goes past, from the left to the right (way -1: back)."""
    r = np.random.default_rng(seed); t = T(d); x = t / d; w = r.normal(0, 1, len(t)); e = np.sin(np.pi * x) ** 2.2; y = filt(w, [lo, hi], 'band') * e * 1.2 + filt(w, 170) * e * 1.5; p = way * np.clip((x - .5) * 2.4, -1, 1); return np.stack([y * (1 - p) * .7, y * (1 + p) * .7], 1)
def ping(f=880, d=.8): return under(reverb(tone(f, .10, (1, .3)) * adsr(.10, .004, .05), d, .22, 5200, .8, 27), 1500)      # sound under water

# ---------- a very small railroad (night 13) ----------
LOOPT = ((493.9, 1), (659.3, 1), (392.0, 1), (370.0, 2), (493.9, 1), (440.0, 1), (523.3, 1), (329.6, 1), (311.1, 3), (392.0, 1), (493.9, 1), (659.3, 1), (587.3, 2), (392.0, 1), (523.3, 1), (440.0, 1), (370.0, 1), (329.6, 3))      # our own, for the model railroad: E minor, three in a bar, 8 bars
LOOPC = ((82.4, 196.0, 246.9), (123.5, 185.0, 220.0), (110.0, 220.0, 261.6), (123.5, 185.0, 220.0), (82.4, 196.0, 246.9), (98.0, 196.0, 246.9), (110.0, 185.0, 261.6), (82.4, 196.0, 246.9))
def loopline(beat=.30, bar0=0, bars=8, voice='mbox', comp=True, ring=1.4, slow=0.0, major=False, ratchet=0.0):
    """The clockwork tune. slow: 1 means that it runs down and the last beat is twice as long as the first. ratchet: how loud the works are."""
    N = bars * 3; at = lambda p: beat * (p + slow * p * p / (2 * N)); x = np.zeros(int((at(N) + ring + .4) * SR)); pos = 0; up = lambda f: f * 1.0595 if major and min(abs(f / 392.0 - 1), abs(f / 196.0 - 1), abs(f / 587.3 - 1)) < .004 else f
    def put(y, t): k = int(t * SR); m = min(len(y), len(x) - k); x[k:k + m] += y[:m] if m > 0 else 0
    for f, b in LOOPT:
        p = pos - bar0 * 3; pos += b
        if 0 <= p < N: f = up(f); put({'mbox': lambda: mbox(f * 2, ring), 'low': lambda: mbox(f, ring), 'pluck': lambda: pluck(f, .6, 2600) * .8, 'string': lambda: string(f, .9, .75, .994, b), 'reed': lambda: reed(f, (at(p + b) - at(p)) * .95) * .8}[voice](), at(p))
    for i in range(bars if comp else 0): lo, a, c_ = LOOPC[(bar0 + i) % 8]; put(mbox(lo * 4, .9) * .34, at(i * 3)); put(pluck(lo * 2, .35, 1100) * .5, at(i * 3)); [put((mbox(up(a) * 2, .5) + mbox(c_ * 2, .5)) * .15, at(i * 3 + q)) for q in (1, 2)]
    for i in range(N if ratchet > 0 else 0): put(tick(3100 + 500 * (i % 3 == 0)) * ratchet, at(i))
    return x
def clack(d, v0=1.0, v1=1.0, gap=.40, toy=False):
    """Wheels over rail joints, two and two. v0, v1: speed at the start and at the end. toy: the same train, 87 times smaller."""
    x = np.zeros(int((d + .3) * SR)); t, s, i = 0.0, .72, 0; dt = .001; pat = (0, .17, .52, .69)
    big = lambda g: np.concatenate([(thump(86) * .9 + np.pad(clunk(390, .16) * .20, (0, int(.22 * SR) - int(.16 * SR)))) * g])
    while t < d:
        s0 = s; s += (v0 + (v1 - v0) * t / d) * dt / gap; t += dt
        for j, p in enumerate(pat):
            if (s0 - p) // 1 != (s - p) // 1: y = (click(3400) * .5 + 0) * (1, .7, .9, .65)[j] if toy else big((1, .72, .9, .66)[j]); k = int(t * SR); m = min(len(y), len(x) - k); x[k:k + m] += y[:m]
    return x
def brakes(d=.7, f=2150, seed=4):
    """Steel on steel, and not for much longer."""
    r = np.random.default_rng(seed); t = T(d); n = len(t); wob = 1 + .012 * np.interp(np.arange(n), np.linspace(0, n, 26), r.normal(0, 1, 26)); y = 0
    for m, a in ((1, 1), (1.343, .7), (1.871, .5), (2.43, .32), (.52, .35)): fl = .45 + .55 * np.interp(np.arange(n), np.linspace(0, n, 18), r.uniform(0, 1, 18)); y = y + a * fl * np.sin(2 * np.pi * np.cumsum(f * m * wob * (1 - .16 * (t / d) ** 3)) / SR + m)
    return (np.tanh(y * .8) * .6 + filt(r.normal(0, 1, n), [1800, 7000], 'band') * .35) * adsr(d, .05, .16, 1.4)
def zap(d=.42, seed=3):
    """A lot of electricity finds a shorter way."""
    r = np.random.default_rng(seed); t = T(d); n = len(t); g = (r.random(n // 260 + 1) > .42).repeat(260)[:n] * 1.0; x = filt(r.normal(0, 1, n), [900, 9000], 'band') * (.35 + .9 * filt(g, 900, 'low', 1)) + np.tanh(6 * np.sin(2 * np.pi * 120 * t)) * filt(g, 500, 'low', 1) * .40; x *= np.exp(-t / (d * .45)); k = click(2600) * 2.2; x[:len(k)] += k; b = boom(d, 60) * .8; x += b[:n]; return x
def mains(d, f=60.0, bright=1.0): t = T(d); return filt(sum(a * np.sin(2 * np.pi * f * h * t + h) for h, a in ((1, .5), (2, 1.0), (3, .3), (4, .55), (6, .30 * bright), (8, .22 * bright), (12, .10 * bright))), 1800) * (1 + .05 * np.sin(2 * np.pi * 7.3 * t)) * .5
def dishes(d=.6, n=16, seed=2, fall=1.0):
    """Cups on saucers, after a jolt."""
    r = np.random.default_rng(seed); x = np.zeros(int((d + .3) * SR))
    for i in range(n): u = (i + r.uniform(0, .8)) / n; f = r.choice((1850, 2240, 2790, 3350, 4180)) * r.uniform(.97, 1.03); y = (tone(f, .16, (1, .35)) * decay(.16, r.uniform(.012, .034), .001) + np.pad(click(f), (0, int(.16 * SR) - int(.03 * SR))) * .25) * r.uniform(.35, 1) * (1 - fall * .85 * u); k = int(u ** 1.25 * d * SR); x[k:k + len(y)] += y
    return x * .6
def bigpurr(d, rate=23.5, seed=8):
    """The same purr when one is an inch tall: from everywhere, and mostly in the floor."""
    r = np.random.default_rng(seed); t = T(d); n = len(t); br = .5 + .5 * np.sin(2 * np.pi * .42 * t - .8); fr = rate * (1 + .07 * np.sign(np.sin(2 * np.pi * .42 * t - .8))); ph = 2 * np.pi * np.cumsum(fr) / SR; pu = np.clip(np.sin(ph), 0, 1) ** 1.7; out_ = np.zeros((n, 2))
    for ch in (0, 1): w = r.normal(0, 1, n); out_[:, ch] = (filt(w, [38, 190], 'band') * 2.6 + filt(w, [190, 620], 'band') * 1.0 + filt(w, [620, 1700], 'band') * .22) * (.10 + pu) + np.sin(ph * 2 + ch * .3) * pu * .55 + np.sin(ph * 3) * pu * .25
    return np.tanh(out_ * (.62 + .38 * br)[:, None] * .9) * adsr(d, .25, .4)[:, None]
def lampclick(seed=5, chain_=True):
    """A pull on a bead chain, and the switch in the lamp: down, and up again."""
    r = np.random.default_rng(seed); x = np.zeros(int(.55 * SR))
    def put(y, t, g=1.0): k = int(t * SR); m = min(len(y), len(x) - k); x[k:k + m] += y[:m] * g
    if chain_: [put(tone(r.uniform(5200, 8600), .05) * decay(.05, .007, .0006), .012 * i + r.uniform(0, .006), r.uniform(.05, .16)) for i in range(5)]
    put(click(1250), .06, 1.7); put(clunk(610, .20), .06, .42); put(thump(150), .06, .30); put(click(2300), .125, .8); put(clunk(840, .15), .125, .22); return x
def toot(f=740.0, d=.34, seed=2):
    """The whistle of a train that one could put in a pocket."""
    t = T(d); v = 1 + .010 * np.sin(2 * np.pi * 7 * t); br = filt(np.random.default_rng(seed).normal(0, 1, len(t)), [f, f * 3.5], 'band') * .16; return (sum(np.sin(2 * np.pi * np.cumsum(f * m * v) / SR) * a for m, a in ((1, .8), (1.26, .7), (1.5, .45), (2, .22), (3, .10))) * .5 + br) * adsr(d, .025, .07)
def toymotor(d, f0=90, f1=210, seed=3):
    """A small electric motor with nylon gears."""
    n = int(d * SR); f = np.linspace(f0, f1, n); ph = np.cumsum(f) / SR; saw = 2 * (ph % 1) - 1; g = 2 * ((ph * 2.75) % 1) - 1; return (filt(saw, [260, 2600], 'band') * .6 + filt(g, [900, 5200], 'band') * .35 + filt(white(d)[:n], [2500, 7000], 'band') * .08) * (.85 + .15 * np.sin(2 * np.pi * ph * .5)) * adsr(d, .08, .12)
def cuckoo(n=2, gap=.62):
    """Somewhere in the house it is seven."""
    x = np.zeros(int((n * gap + .5) * SR))
    for i in range(n):
        for f, t0, L_ in ((740.0, 0, .17), (587.3, .22, .26)): y = flute(f, L_) * .8; k = int((i * gap + t0) * SR); x[k:k + len(y)] += y
    return reverb(x, 1.0, .30, 3200, .45, 33)
def plip(f=1150, g=1.0): y = sweep(f, f * 1.7, .034, .7) * adsr(.034, .002, .018); y[:int(.006 * SR)] += filt(white(.006), [f, f * 3], 'band')[:int(.006 * SR)] * .5; return y * g      # an eyelid
def smear(d=.42, seed=6):
    """A mitten drags wet paint over metal."""
    r = np.random.default_rng(seed); t = T(d); n = len(t); g = np.interp(np.arange(n), np.linspace(0, n, 24), r.uniform(.2, 1, 24)); return (filt(r.normal(0, 1, n), [350, 2600], 'band') * g * 1.1 + np.sin(2 * np.pi * np.cumsum(520 + 260 * np.sin(np.pi * t / d) + 60 * g) / SR) * g * .35) * adsr(d, .03, .12)
def bigsniff(d=.24, seed=1): r = np.random.default_rng(seed); t = T(d); w = r.normal(0, 1, len(t)); return (filt(w, [240, 900], 'band') * 1.2 + filt(w, [900, 3000], 'band') * .75) * np.clip(t / (d * .7), 0, 1) ** 1.3 * np.clip((d - t) / (d * .18), 0, 1) * (.8 + .2 * np.sin(2 * np.pi * 41 * t))

# ---------- a moose, snow, and 1991 (night 14) ----------
def moose_grunt(d=.55, f=92, seed=1, bend=0.0, mouth=.385):
    """Short, deep and not impressed, through a very long nose. bend: .5 ends higher, like a question; -.3 falls, like a sigh. Found by a search with whatis.py: it hears a grunt here, where the first version was a car."""
    r = np.random.default_rng(seed); n = int(d * SR); u = np.arange(n) / n; w = np.interp(np.arange(n), np.linspace(0, n, 14), r.normal(0, 1, 14)); ph = np.cumsum(f * 1.1026 * (1 + bend * (u - .35) + .45 * np.sin(np.pi * u)) * (1 + .0736 * w)) / SR; pul = np.exp(-(ph % 1) * 13.9); src = np.diff(np.concatenate([[0], pul])) * 3 * (1 - .79 * (np.floor(ph) % 2)) + r.normal(0, 1, n) * .142 * (.25 + .75 * pul); op = np.sin(np.pi * np.clip(u * 1.1, 0, 1)) ** 1.2
    y = reson(src, 301, 45) * (1 - op) + reson(src, 301 * (1 + mouth), 45) * op + (reson(src, 1150, 65) * (1 - .5 * op) + reson(src, 1150 * (1 + .6 * mouth), 65) * .5 * op) * .62 + reson(src, 2316, 100) * .63; return np.tanh(y / np.abs(y).max() * 3.54) * np.clip(u / .139, 0, 1) ** 1.2 * np.clip((1 - u) / .10, 0, 1) ** 1.2
def animal_breath(d=.34, out=True, seed=1, voice=.24):
    """One breath of something with a big chest, in or out. Several in a row, .28 apart, are panting."""
    r = np.random.default_rng(seed); n = int(d * (1 if out else .92) * SR); u = np.arange(n) / n; w = r.normal(0, 1, n); k = 1 if out else 1.23; y = reson(w, 430 * k, 152) + reson(w, 1009 * k, 120) * .55 + reson(w, 3671 * k, 232) * 1.09; y = y / np.abs(y).max()
    if out: y = y + reson(np.diff(np.concatenate([[0], np.exp(-(np.cumsum(110 * (1 - .2 * u)) / SR % 1) * 6)])) * 3, 430, 200) * voice
    return y * np.sin(np.pi * u ** .72) ** 2.2 * (1 if out else .5)
def scrape_snow(d=.28, seed=2):
    """A hoof drags through the snow: it starts low, ends bright, and has no beat in it that could pass for clapping."""
    r = np.random.default_rng(seed); n = int(d * SR); u = np.arange(n) / n; w = r.normal(0, 1, n); m = int(d * 60) + 3; g = .25 + .75 * np.interp(np.arange(n), np.linspace(0, n, m), r.uniform(0, 1, m) ** 1.3); y = (filt(w, [700, 5000], 'band') * (1 - u) + filt(w, [1260, 9000], 'band') * u) * g; return y / np.abs(y).max() * np.sin(np.pi * u ** 1.2) ** 1.3
def snow_gallop(d, bpm=400): return under(hooves(d, bpm), 700) * 1.1 + np.concatenate([np.concatenate([crunch(.10) * .5, np.zeros(max(1, int((60 / bpm - .10) * SR)))]) for _ in range(int(d * bpm / 60) + 2)])[:int(d * SR)] * .55
def snow_thud(size=1.0): x = np.zeros(int(.7 * SR)); a = thump(58) * 1.1 * size; b = snowslide(.5) * .35; k = knock(330, .16) * .5; x[:len(a)] += a; x[:len(b)] += b; x[:len(k)] += k; return x
def pip_pip(f=3950, n=2): return np.concatenate([np.concatenate([tone(f, .055, (1, .10)) * adsr(.055, .002, .006), np.zeros(int(.075 * SR))]) for _ in range(n)])      # a digital watch
def bones(n=6, seed=4): r = np.random.default_rng(seed); return np.concatenate([np.concatenate([(click(r.uniform(700, 1500)) * 1.5 + knock(r.uniform(300, 620), .03)[:int(.03 * SR)] * .7) * r.uniform(.5, 1), np.zeros(int(r.uniform(.02, .075) * SR))]) for _ in range(n)])      # somebody stretches after a long time
def poof(d=.6): return filt(white(d), [220, 3600], 'band') * decay(d, .13, .006) * 1.3 + np.pad(pop(300) * .9, (0, int(d * SR) - int(.09 * SR)))
def shimmer(notes, step_=.045, d=1.4, up=True): x = np.zeros(int((len(notes) * step_ + d + .1) * SR)); [x.__setitem__(slice(int(i * step_ * SR), int(i * step_ * SR) + int(d * SR)), x[int(i * step_ * SR):int(i * step_ * SR) + int(d * SR)] + mbox(f, d)) for i, f in enumerate(notes if up else notes[::-1])]; return x
PLOD = ((196.0, 1), (233.1, 1), (220.0, 1), (196.0, 1), (293.7, 2), (261.6, 1), (233.1, 1), (220.0, 2), (185.0, 2), (196.0, 3), (146.8, 1))      # our own: something heavy walks through deep snow, G minor
PLODB = (98.0, 73.4, 98.0, 146.8 / 2, 116.5, 87.3, 73.4, 92.5, 98.0, 73.4, 98.0, 73.4, 98.0, 73.4, 98.0, 73.4)
def plod(beat=.36, k=99, voice='reed', low=True, shift=1.0, pos0=0, major=False):
    """The moose theme from beat pos0 on, k beats long. voice: reed (its own), pluck, mbox or tuba."""
    n = min(k, 16 - pos0); x = np.zeros(int((n * beat + 1.5) * SR)); pos = 0
    def put(y, t): i = int(t * SR); m = min(len(y), len(x) - i); x[i:i + m] += y[:m] if m > 0 else 0
    for f, b in PLOD:
        p = pos - pos0; pos += b
        if 0 <= p < n: f = f * shift * (1.0595 if major and f == 233.1 else 1); d = b * beat; put({'reed': lambda: reed(f, d * .86) * .9, 'pluck': lambda: pluck(f * 2, .5, 2600), 'mbox': lambda: mbox(f * 4, 1.2) * .7, 'tuba': lambda: tuba(f / 2, d * .8)}[voice](), p * beat)
    if low: [put(tuba(PLODB[(pos0 + i) % 16] * shift / (1 if PLODB[(pos0 + i) % 16] < 80 else 2) * 1.0, beat * .55) * .85, i * beat) for i in range(n)]
    return x
def gated(d=.17): x = reverb(filt(white(.12), [180, 6500], 'band') * decay(.12, .05) + np.pad(sweep(240, 150, .10) * decay(.10, .04), (0, int(.02 * SR))), .5, .5, 7000, 1.1, 41)[:int(d * SR)]; return x * np.clip((d - T(d)) / .012, 0, 1)[:, None]      # the snare everybody had
def fm(f, d, idx=2.2, ratio=1.0, tau=.35): t = T(d); return np.sin(2 * np.pi * f * t + idx * np.exp(-t / tau) * np.sin(2 * np.pi * f * ratio * t))
def orch_hit(root=196.0, d=.42): x = sum(np.sign(np.sin(2 * np.pi * root * m * (1 + e) * T(d))) * a for m, a in ((1, 1), (1.189, .8), (1.498, .9), (2, .8), (2.378, .5), (3, .4)) for e in (-.004, .004)); return filt(x, 3400) * decay(d, .12, .003) * .16 + filt(white(d), [500, 5000], 'band') * decay(d, .03) * .5
def ninetyone(bars=2, beat=.262, lead=True, seed=9):
    """Two bars of a radio hit that never was: drum machine, rubber bass, glass piano. beat: an eighth is half of it. Stereo."""
    N = bars * 4; x = np.zeros((int((N * beat + .9) * SR), 2)); e8 = beat / 2
    def put(y, t, g=1.0, pan=0.0): y = np.stack([y * min(1, 1 - pan), y * min(1, 1 + pan)], 1) if y.ndim == 1 else y; i = int(t * SR); m = min(len(y), len(x) - i); x[i:i + m] += y[:m] * g if m > 0 else 0
    for b in range(bars):
        o = b * 4 * beat; root = (98.0, 77.8, 87.3, 116.5)[b % 4]
        for s_ in (0, 3, 5): put(drum(56, .30), o + s_ * e8 * (1 if s_ != 3 else 1.0), .85)
        for s_ in (2, 6): put(gated(), o + s_ * e8, .40)
        for i in range(8): put(filt(white(.04), 7000, 'high') * decay(.04, .010), o + i * e8 + (.022 if i % 2 else 0), .22 if i % 2 else .34, .3)
        for s_, m in ((0, 1), (1.5, 1), (3, 1.189), (4, 1), (5, 1.498), (7, 1.782)): put(np.tanh(fm(root / 1 * m, .16, 3.2, 1.0, .07) * 1.3) * adsr(.16, .003, .04), o + s_ * e8, .42)
        ch = [root * 2 * m for m in ((1, 1.189, 1.498, 1.782) if b % 4 in (0,) else (1, 1.26, 1.498, 1.888))]
        for s_ in (0, 3, 6): [put(fm(f, .5, 1.4, 14.0, .05) * decay(.5, .20, .002) + fm(f, .5, 1.0, 1.0, .3) * decay(.5, .22, .002) * .8, o + s_ * e8, .085, -.4 + .27 * j) for j, f in enumerate(ch)]
        if lead: [put(fm(f, .22, 1.8, 2.0, .10) * adsr(.22, .004, .06), o + s_ * e8, .10, .25) for s_, f in (((1, 784.0), (2, 932.3), (3, 880.0), (5, 784.0), (7, 587.3)) if b % 2 == 0 else ((0, 698.5), (2, 784.0), (4, 932.3), (5, 880.0), (6, 784.0)))]
    return x

# ---------- a cave that answers (night 15) ----------
def reson(x, f, bw): r = np.exp(-np.pi * bw / SR); return lfilter([1 - r], [1, -2 * r * np.cos(2 * np.pi * f / SR), r * r], x) * 2 * np.sin(np.pi * f / SR) ** .3      # one resonance of a throat, a pipe or a box
def cave(x, d=3.0, tau=.80, lo=3600, seed=41, pre=.045):
    """Only what a big dark room gives back: not the sound itself, and a little late."""
    w = reverb(x, d, tau, lo, 1.0, seed); w[:len(x)] -= x[:, None] if x.ndim == 1 else x; return np.concatenate([np.zeros((int(pre * SR), 2)), w])
def in_cave(x, wet=.6, **k): w = cave(x, **k) * wet; w[:len(x)] += x[:, None] if x.ndim == 1 else x; return w
def cavedrip(f=1190.0, wet=.40, d=2.2, tau=.66, seed=1):
    """A drop falls into a puddle a long way off: the tap, and 30 ms later the bubble that sings upward."""
    r = np.random.default_rng(seed); t = T(.05); y = np.zeros(int(.085 * SR)); y[:len(t)] += filt(r.normal(0, 1, len(t)) * np.exp(-t / .0032), [900, 7000], 'band') * 1.5; k = int(.030 * SR); ph = 2 * np.pi * np.cumsum(f * (1 + 1.15 * (1 - np.exp(-t / .041)))) / SR; y[k:k + len(t)] += np.sin(ph) * np.exp(-t / .0101) * np.clip(t / .001, 0, 1); return in_cave(y, wet, d=d, tau=tau, lo=6600, seed=43)
def stone(f=620.0, d=.12, seed=1):
    """A pebble hits rock: a short dry tap with no note in it."""
    r = np.random.default_rng(seed); t = T(d); y = sum(a * np.sin(2 * np.pi * f * m * r.uniform(.97, 1.03) * t + r.uniform(0, 6)) * np.exp(-t / q) for m, a, q in ((1, 1, .011), (1.83, .8, .008), (2.76, .7, .006), (4.31, .5, .004), (6.12, .35, .003))); return (y + filt(r.normal(0, 1, len(t)), [f * .8, min(9500, f * 9)], 'band') * np.exp(-t / .0045) * 1.6) * np.clip(t / .0004, 0, 1) * .7
def peawhistle(d=.25, f=3360.0, trill=37.8, seed=1, breath=.09, glide=.21, fm=.0375, two=.16):
    """A whistle with a pea in it. Lower, slower and with more breath it is somebody else's."""
    r = np.random.default_rng(seed); t = T(d); m = np.sin(2 * np.pi * trill * (1 + .06 * r.normal()) * t + r.uniform(0, 6)); ph = 2 * np.pi * np.cumsum(f * (1 - glide * np.exp(-t / .018)) * (1 + fm * m)) / SR
    return (np.sin(ph) + two * np.sin(2 * ph) + filt(r.normal(0, 1, len(t)), [f * .6, min(9500, f * 2.2)], 'band') * breath) * np.clip(t / .012, 0, 1) * np.clip((d - t) / .03, 0, 1) * .75
def crinkle(d=.16, seed=1, rest=.19):
    """A plastic bag that only wanted to help: bursts of very short ticks, few of them loud, and the film hissing under them."""
    r = np.random.default_rng(seed); n = int(d * SR); x = np.zeros(n); t = 0.0
    while t < d - .03:
        L_ = .199 * r.uniform(.4, 1.6); g = r.uniform(.25, 1) ** 1.5
        for q in np.sort(r.random(int(56 * r.uniform(.4, 1.6)) + 2)) ** .87:
            j = int((t + q * L_) * SR); m = int(r.uniform(.4, 1.6) * .0047 * SR) + 4; f = np.exp(r.uniform(6.64, 8.464)); w = r.normal(0, 1, m) * 1.5 + np.sin(2 * np.pi * f * np.arange(m) / SR + r.uniform(0, 6))
            if j + m < n: x[j:j + m] += w * np.exp(-np.arange(m) / (m * .28)) * g * min(6, r.pareto(3.6))
        t += L_ + r.exponential(rest)
    y = filt(filt(x, 1140, 'high'), 14000); k = max(3, int(d * 14)); e = np.interp(np.arange(n), np.linspace(0, n, k), r.uniform(0, 1, k) ** 2); return (y / (np.abs(y).max() + 1e-9) + filt(r.normal(0, 1, n), [765, 14000], 'band') * e * .109) * adsr(d, .008, .05)
def heartbeat(hi=1.0, seed=1, top=.12, low=320):
    """Lub-dub from the inside. The upper half (top) is there for phones, which have no bass."""
    r = np.random.default_rng(seed); th = lambda f, d, g: (np.sin(2 * np.pi * np.cumsum(f * (1 + .59 * np.exp(-T(d) / .02))) / SR) * np.exp(-T(d) / .022) + filt(r.normal(0, 1, int(d * SR)), [60, 190], 'band') * np.exp(-T(d) / .057) * 1.03 + top * (np.sin(2 * np.pi * np.cumsum(f * 2.6 * (1 + .5 * np.exp(-T(d) / .015))) / SR) * np.exp(-T(d) / .026) + filt(r.normal(0, 1, int(d * SR)), [180, 620], 'band') * np.exp(-T(d) / .030) * .8)) * np.clip(T(d) / .010, 0, 1) * g
    x = np.zeros(int(.55 * SR)); a, b = th(71 * hi, .30, 1.0), th(87 * hi, .25, .62); x[:len(a)] += a; k = int(.21 * SR); x[k:k + len(b)] += b; return filt(np.tanh(x * 1.5), low) * .9
def chatter(n, gap=.085, seed=1): r = np.random.default_rng(seed); x = np.zeros(int((n * gap + .1) * SR)); [x.__setitem__(slice(int(i * gap * SR), int(i * gap * SR) + int(.05 * SR)), knock(r.uniform(900, 1300), .05) * r.uniform(.6, 1)) for i in range(n)]; return x      # teeth
def spoken(ep, name, text, voice, speed=1.0):
    """One extra word from the voice model, for a laugh or a shout that is not a line of the script. Made once, then kept in audio/epNN."""
    import os; f = f'audio/{ep}/{name}.wav'
    if not os.path.exists(f): from kokoro_onnx import Kokoro; a, sr = Kokoro('/home/claude/models/kokoro/kokoro-v1.0.onnx', '/home/claude/models/kokoro/voices-v1.0.bin').create(text, voice=voice, speed=speed, lang='en-us'); sf.write(f, a, sr)
    a, sr = sf.read(f); return resample_poly(a, SR, sr)
def snoring(d=.61, seed=1, f0=80.6):
    """Somebody who can sleep anywhere."""
    r = np.random.default_rng(seed); n = int(d * SR); u = np.arange(n) / n; ph = np.cumsum(f0 * (1 + .26 * np.sin(np.pi * u)) * (1 + .05 * np.interp(np.arange(n), np.linspace(0, n, 20), r.normal(0, 1, 20)))) / SR % 1; pul = np.exp(-ph * 5.66); src = np.diff(np.concatenate([[0], pul])) * 2 + r.normal(0, 1, n) * (.11 + 1.1 * pul); y = reson(src, 664, 120) + reson(src, 1166, 187) * .7 + reson(src, 2952, 294) * .4; y = y / np.abs(y).max() * np.clip(u / .33, 0, 1) ** 1.2 * np.clip((1 - u) / .10, 0, 1) ** 1.2
    m = int(.244 * SR); w = r.normal(0, 1, m); out_ = (reson(w, 996, 300) + reson(w, 1700, 500) * .5) * np.sin(np.pi * (np.arange(m) / m) ** .6) ** 1.5 * .05; return np.concatenate([y, np.zeros(int(.04 * SR)), out_])      # and the air comes out again
def gasp(d=.42, seed=1, voice=.13):
    """Air in, fast."""
    r = np.random.default_rng(seed); n = int(d * SR); u = np.arange(n) / n; w = r.normal(0, 1, n); y = reson(w, 1300, 120) + reson(w, 2119, 150) * 1.16 + reson(w, 4364, 300) * .56; v = reson(np.diff(np.concatenate([[0], np.sin(2 * np.pi * np.cumsum(259 * (1 + .5 * u)) / SR) ** 3])) * 9, 1300, 160) * voice; return (y / np.abs(y).max() + v) * np.sin(np.pi * u ** .82) ** 1.8
def chirps(seed=1, f=3620.0, n=6):
    """A real bird this time: every note bends, no two are alike."""
    r = np.random.default_rng(seed); x = np.zeros(int((n * .11 + .1) * SR)); q = 0.0
    for _ in range(n): d = .0502 * r.uniform(.7, 1.3); t = T(d); u = t / d; ph = 2 * np.pi * np.cumsum(f * r.uniform(.85, 1.2) * (1 + .72 * r.choice((-1, 1)) * (u - .5) + .5 * np.sin(np.pi * u)) * (1 + .018 * np.sin(2 * np.pi * 86 * t))) / SR; y = (np.sin(ph) + .15 * np.sin(2 * ph)) * np.sin(np.pi * u) ** .9; k = int(q * SR); m = min(len(y), len(x) - k); x[k:k + m] += y[:m]; q += d + .052 * r.uniform(.6, 1.5)
    return x
def repitch(x, want, d=None, lo=85, hi=420):
    """The same voice on another note, without turning into a mouse (PSOLA). want(u): the pitch at u = 0..1; d: the new length."""
    y = filt(x, 900); w = int(.030 * SR); hop = int(.005 * SR); f = []
    for i in range(0, len(x), hop):
        s = y[max(0, i - w // 2):i + w // 2]; s = s - s.mean(); r = np.correlate(s, s, 'full')[len(s) - 1:]; a, b = int(SR / hi), min(len(s) - 2, int(SR / lo)); k = a + int(np.argmax(r[a:b])) if b > a else a; f.append(SR / k if b > a and r[0] > 1e-2 and r[k] > .35 * r[0] else 0)
    f = np.array(f); on = np.where(f > 0)[0]
    if len(on) < 3: return x
    i0, i1 = on[0] * hop, min(len(x) - 1, on[-1] * hop); med = np.median(f[on]); per = lambda i: SR / (lambda q: q if q > 0 and .6 < q / med < 1.6 else med)(f[min(len(f) - 1, int(i / hop))]); m = [i0 + int(np.argmax(y[i0:i0 + int(per(i0))]))]
    while m[-1] + 1.3 * per(m[-1]) < i1: p = per(m[-1]); a = int(m[-1] + .78 * p); m.append(a + int(np.argmax(y[a:a + max(2, int(.44 * p))])))
    m = np.array(m); d_ = (m[-1] - m[0]) / SR if d is None else d; out_ = np.zeros(int((m[0] / SR + d_ + .05) * SR)); on_ = x[:m[0]] * np.clip((m[0] - np.arange(m[0])) / (.006 * SR), 0, 1); out_[:len(on_)] += on_; t = 0.0
    while t < d_:
        u = t / d_; j = m[int(np.argmin(np.abs(m - (m[0] + u * (m[-1] - m[0])))))]; p = int(per(j)); g = x[max(0, j - p):j + p]; g = g * np.hanning(len(g)); k = int(m[0] + t * SR) - min(j, p); q = max(0, -k); e = min(len(g), len(out_) - k); out_[k + q:k + e] += g[q:e]; t += 1 / want(u)
    return out_
# The settings were found by a search: whatis.py had to call the result a laugh. Man, woman, and something large.
LAUGH = {'him': dict(run=8, fall=.94, d=.098, jit_t=.008, jit_p=.048, soft=.031, rise=.321, drop=.6, att=.203, rel=.328, breathy=.38, h=.05, h_d=.096, gasp=.12, bw=1.154, f1=621, f2=1665, a2=1.2, p0=257.6, size=.946),
         'her': dict(run=8, fall=.939, d=.103, jit_t=.014, jit_p=.037, soft=.039, rise=.257, drop=.285, att=.433, rel=.426, breathy=.732, h=.05, h_d=.102, gasp=.194, bw=.905, f1=563, f2=1507, a2=1.223, p0=304, size=1.15),
         'deep': dict(run=7, fall=1.0, d=.083, jit_t=.018, jit_p=.08, soft=.052, rise=.344, drop=.05, att=.362, rel=.578, breathy=.091, h=.05, h_d=.06, gasp=.094, bw=.7, f1=608, f2=1792, a2=.649, p0=131.9, size=.886)}
def laughter(times, who='him', seed=1, **k):
    """Somebody laughs: one 'ha' per time, each a little lower than the last, then up again. Add it at times[0] - .16. who: a name from LAUGH; single settings can be changed, such as p0=300 (pitch) or size=.8 (a longer throat)."""
    P = {**LAUGH[who], **k}; r = np.random.default_rng(seed); n = int((times[-1] - times[0] + .96) * SR); src, nz = np.zeros(n), np.zeros(n)
    def put(b, y, j): a = max(0, -j); e = min(len(y), n - j); b[j + a:j + e] += y[a:e] if e > a else 0
    for i, q in enumerate(times):
        c = i % P['run']; q = q - times[0] + .16 + r.normal(0, P['jit_t']); m = int(P['d'] * r.uniform(.85, 1.15) * (1.25 if c == 0 else 1) * SR); p = P['p0'] * P['fall'] ** c * r.uniform(1 - P['jit_p'], 1 + P['jit_p']); g = (1 - P['soft'] * c) * r.uniform(.8, 1); u = np.arange(m) / m; ph = np.cumsum(p * (1 + P['rise'] * np.sin(np.pi * np.clip(u * 1.6, 0, 1)) - P['drop'] * u)) / SR % 1
        pul = np.diff(np.concatenate([[0], np.where(ph < .55, np.sin(np.pi * ph / .55) ** 2, 0)])) * 14 * (200 / p) ** .5; env = np.clip(u / P['att'], 0, 1) ** 1.2 * np.clip((1 - u) / P['rel'], 0, 1) ** 1.1; j = int(q * SR); put(src, pul * env * g, j); put(nz, r.normal(0, 1, m) * env * P['breathy'] * (.4 + .6 * np.sin(np.pi * ph)) * g, j)
        mh = int(P['h_d'] * r.uniform(.8, 1.2) * SR); put(nz, r.normal(0, 1, mh) * np.sin(np.pi * (np.arange(mh) / mh) ** .8) ** 1.2 * P['h'] * g, j - int(mh * .82))
        if c == P['run'] - 1 and P['gasp']: mg = int(.20 * SR); put(nz, r.normal(0, 1, mg) * np.sin(np.pi * (np.arange(mg) / mg) ** 1.4) ** 1.5 * P['gasp'], j + m + int(.02 * SR))
    y = sum(reson(src + nz, f * P['size'], bw * P['bw']) * a for f, bw, a in ((P['f1'], 110, 1.0), (P['f2'], 130, P['a2']), (2650, 190, .42), (3650, 260, .25))) + nz * .02; y = filt(y, 5200, 'low', 1); return y / np.abs(y).max()
ASK = (((370.0, 1), (493.9, 1), (587.3, 2)), ((392.0, 1), (493.9, 1), (659.3, 2)), ((370.0, 1), (466.2, 1), (554.4, 2)), ((293.7, 1), (370.0, 1), (493.9, 2)))      # our own, B minor: three notes, and the cave says them again
ASK_D = (((220.0, 1), (293.7, 1), (370.0, 2)), ((246.9, 1), (293.7, 1), (392.0, 2)), ((220.0, 1), (277.2, 1), (329.6, 2)), ((293.7, 1), (370.0, 1), (440.0, 2)))      # the same in D major
def tune_(voice, f, d): return {'pluck': lambda: pluck(f, max(.35, d), 2300), 'mbox': lambda: mbox(f * 2, 1.1) * .55, 'reed': lambda: reed(f, d * .92), 'flute': lambda: flute(f, d * 1.1) * .6, 'string': lambda: string(f, .9, .7, .994, 3) * .7}[voice]()
def callback(beat=.2, bars=1, bar0=0, voice='pluck', back='mbox', major=False, low=True, far=.75, gap=0.0):
    """The tune of the cave. Left: three notes. Right, an octave up and far away: the same three."""
    S_ = ASK_D if major else ASK; bar = 8 * beat + gap; x = np.zeros((int((bars * bar + 3.2) * SR), 2)); z = np.zeros((len(x), 2))
    def put(b_, y, t, p): k = int(t * SR); m = min(len(y), len(b_) - k); b_[k:k + m, 0] += y[:m] * min(1, 1 - p); b_[k:k + m, 1] += y[:m] * min(1, 1 + p)
    for b in range(bars):
        pos = 0; S = S_[(b + bar0) % 4]
        for f, l in S: put(x, tune_(voice, f * (2 if major else 1), l * beat), b * bar + pos * beat, -.35); put(z, tune_(back, f * (2 if major else 1) * (1 if back == 'mbox' else 2), l * beat), b * bar + gap / 2 + (pos + 4) * beat, .45) if back else None; pos += l
        if low: put(x, bass(S[0][0] / (2 if major else 4) * 1.0, beat * 3.4), b * bar, 0); put(x, bass(S[1][0] / (2 if major else 4), beat * 3.4), b * bar + 4 * beat + gap / 2, 0)
    return x + z * .8 + cave(z, d=2.2, tau=.6, lo=6000)[:len(x)] * far
def together(beat=.16, bars=4, shift=1.0):
    """The same tune when there are two of them: both at once, in thirds, over a small band."""
    x = np.zeros((int((bars * 4 * beat + 1.0) * SR), 2)); T3 = {220.0: 293.7, 246.9: 293.7, 277.2: 329.6, 293.7: 370.0, 329.6: 392.0, 370.0: 440.0, 392.0: 493.9, 440.0: 587.3}
    def put(y, t, p=0.0): k = int(t * SR); m = min(len(y), len(x) - k); x[k:k + m, 0] += y[:m] * min(1, 1 - p); x[k:k + m, 1] += y[:m] * min(1, 1 + p)
    for b in range(bars):
        S = ASK_D[b % 4]; pos = 0; t0 = b * 4 * beat
        for f, l in S: put(reed(f * 2 * shift, l * beat * .9) * .75, t0 + pos * beat, -.4); put(reed(T3[f] * 2 * shift, l * beat * .9) * .55, t0 + pos * beat, .4); put(mbox(f * 4 * shift, .5) * .22, t0 + pos * beat, .4); pos += l
        for h in (0, 1): put(bass(S[h][0] / 2 * shift, beat * 1.4) * .9, t0 + 2 * h * beat); put(np.tanh(sum(tone(q[0] * shift, beat * .5, (1, .5, .2)) for q in S) * .5) * adsr(beat * .5, .004, .03) * .34, t0 + (2 * h + 1) * beat); put(filt(white(.05), 5000, 'high') * decay(.05, .012) * .16, t0 + (2 * h + 1) * beat, .2)
    return x

# ---------- New Year's Eve (night 16). Settings found with the tagger in whatis.py as the judge ----------
def firework(seed=1, wet=.468, far=0.0):
    """One firework a few streets away: a crack, and a tail of crackle that rains down. far: 0..1 duller. The tagger says Fireworks to several of them in a row."""
    r = np.random.default_rng(seed); d = 2.2; n = int(d * SR); t = np.arange(n) / SR; w = r.normal(0, 1, n); x = filt(w, [60, 1279], 'band') * np.exp(-t / .11) * .60 + sweep(148, 54, d, .3)[:n] * np.exp(-t / .16) * .34 + filt(w, [1279, 6500], 'band') * np.exp(-t / .035) * 1.185; c = np.zeros(n); m = int(.012 * SR); e = np.exp(-np.arange(m) / (.0022 * SR))
    for q in r.random(300) ** 1.3 * 1.5 + .22: i = int(q * SR); k = filt(r.normal(0, 1, m), [1800, 7500], 'band') * e * r.uniform(.2, 1) * np.exp(-(q - .22) / 1.3); j = min(m, n - i); c[i:i + j] += k[:j]
    y = reverb(x + c * 2.16, 2.8, 1.6, 4200 * (1 - .7 * far), wet, seed + 20); return np.stack([filt(y[:, i], 6500 * (1 - .82 * far)) for i in (0, 1)], 1) / 3
def peak1(x): return x / (np.abs(x).max() + 1e-9)
def fuse_(d, dens=190): return peak1((filt(white(d), [2600, 9500], 'band') * .7 + crackle(d, dens) * .8) * adsr(d, .02, .05))
def sparkle(d): return peak1((filt(white(d), [3200, 12000], 'band') * .45 * (.7 + .3 * np.sin(2 * np.pi * 19 * T(d))) + crackle(d, 240) * .9) * adsr(d, .05, .1))
def torchroar(d, start=True):
    """A blowtorch: a hard hiss with a flutter in it. start: the pop when it catches."""
    x = (filt(white(d), [1642, 2464], 'band') * 1.335 + filt(white(d), [2464, 17000], 'band') * 1.6 + filt(white(d), [160, 900], 'band') * .8 + motor(d, 62, 62, .1) * .065) * (.96 + .04 * np.sin(2 * np.pi * 28.9 * T(d))) * adsr(d, .03, .1)
    if start: k = poof(.35) * 1.6; m = min(len(k), len(x)); x[:m] += k[:m]
    return peak1(x)
def flint(flame=1.0):
    """A thumb on the wheel of a lighter, and the flame."""
    r = np.random.default_rng(1); n = int(.076 * SR); b = filt(r.normal(0, 1, n), [2566, 4276], 'band') * (.5 + .5 * np.sign(np.sin(2 * np.pi * 140 * np.arange(n) / SR))) * 5.0; c = filt(r.normal(0, 1, int(.30 * SR)), [90, 1554], 'band') * adsr(.30, .05, .2) * .9 * flame; return peak1(np.concatenate([click(2600) * .5, np.zeros(int(.02 * SR)), b, c]))
def eggring(d=1.1, rate=21.0):
    """A small mechanical bell that has waited for this for twenty minutes."""
    n = int(d * SR); x = np.zeros(n); L_ = int(.35 * SR); t = np.arange(L_) / SR; h = np.sin(2 * np.pi * 2100 * t) * np.exp(-t / .096) + .533 * np.sin(2 * np.pi * 5668 * t) * np.exp(-t / .058) + .2 * np.sin(2 * np.pi * 14166 * t) * np.exp(-t / .038); r = np.random.default_rng(2)
    for i in range(int(d * rate)): j = int(i / rate * SR); m = min(L_, n - j); x[j:j + m] += h[:m] * r.uniform(.8, 1); k = click(3500) * .42; m = min(len(k), n - j); x[j:j + m] += k[:m]
    return x * adsr(d, .004, .12) / 3
def plunge(d=1.5, seed=2, size=1.0):
    """Something falls into a bucket."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; w = r.normal(0, 1, n); mod = np.interp(np.arange(n), np.linspace(0, n, int(d * 15.6) + 2), r.uniform(.2, 1, int(d * 15.6) + 2)); x = filt(w, [634, 1036], 'band') * np.exp(-t / .228) * 1.26 + filt(w, [1036, 8294], 'band') * np.exp(-t / .5) * np.clip(t / .03, 0, 1) * mod * .79; k = sweep(168, 84, .28, .5) * adsr(.28, .01, .12) * .9 * size; x[:len(k)] += k
    for _ in range(26): q = r.uniform(.12, d - .15); i = int(q * SR); f = r.uniform(500, 2600); k = sweep(f, f * r.uniform(1.2, 2.0), .05, .8) * decay(.05, .012) * .48 * np.exp(-q * 1.4) * r.uniform(.3, 1); m = min(len(k), n - i); x[i:i + m] += k[:m]
    return peak1(x * adsr(d, .002, .2))
def partyhorn(d=.9, f=330.0):
    """The paper kind that rolls out."""
    t = T(d); g = f * (1 + .36 * np.sin(np.pi * np.clip(t / d, 0, 1))); ph = 2 * np.pi * np.cumsum(g * (1 + .02 * np.sign(np.sin(2 * np.pi * 31 * t)))) / SR; return filt(np.tanh(sum(np.sin(ph * k) / k for k in range(1, 9)) * 1.6), [300, 3600], 'band') * adsr(d, .05, .12) * .5
def cardboard(x, k=1.0):
    """A voice from inside a paper tube. k: how much of the tube one hears."""
    n = int(SR / 265); y = filt(x, 180, 'high'); z = y.copy(); z[n:] += .42 * k * y[:-n]; z[2 * n:] += .18 * k * y[:-2 * n]; return filt(z, 6500 - 2200 * k)
def sneeze(ep, voice='am_michael', seed=1, air=.22):
    """Ah, choo! In somebody's own voice, with a little more wind in the choo. Returns the samples and the second at which the choo starts. Do not cut the "oo" short: a version that did was heard as a swear word."""
    a = spoken(ep, 'achoo_', 'Ah, choo!', voice, 1.0); i = np.where(np.abs(a) > .02 * np.abs(a).max())[0]; a = a[max(0, i[0] - 300):i[-1] + 600]; a = a / np.abs(a).max(); hf = np.convolve(np.abs(filt(a, [3500, 9000], 'band')), np.ones(960) / 960, 'same'); ch = np.argmax(hf) / SR; t = np.arange(len(a)) / SR
    r = np.random.default_rng(seed); y = a * np.where(t < ch - .05, .9, 1.3) * np.exp(-np.maximum(0, t - ch - .30) / .10); o = int((ch - .03) * SR); n = int(.22 * SR); u = np.arange(n) / SR; b = filt(r.normal(0, 1, n), [2500, 9500], 'band') * np.clip(u / .006, 0, 1) * np.exp(-np.maximum(0, u - .03) / .05) * .6; y = np.concatenate([y, np.zeros(max(0, o + n - len(y)))]); y[o:o + n] += b; y = np.concatenate([gasp(air, seed, .13) * .17, y]); return y / np.abs(y).max(), air + ch - .04
CLIMB = ((293.7, 1), (329.6, 1), (370.0, 1), (440.0, 1), (493.9, 1), (554.4, 2), (440.0, 1), (370.0, 1), (329.6, 1), (293.7, 2))      # our own: it climbs, stops one note before the top and comes down again
def moontune(beat=.2, k=99, voice='pluck', low=True, shift=1.0, minor=False, top=False, pos0=0):
    """The tune of the rocket from note pos0 on, k notes long. top: this once it gets there."""
    S = list(CLIMB[pos0:pos0 + k]); S = S[:6 - pos0] + [(587.3, 4)] if top else S; x = np.zeros(int((sum(b for _, b in S) * beat + 1.8) * SR)); pos = 0
    for f, b in S:
        f = {370.0: 349.2, 493.9: 466.2}.get(f, f) if minor else f; y = tune_(voice, f * shift, b * beat); i = int(pos * beat * SR); m = min(len(y), len(x) - i); x[i:i + m] += y[:m]
        if low and pos % 2 < .5: y = bass((73.4, 110.0)[int(pos / 2) % 2] * shift, beat * 1.7) * .8; m = min(len(y), len(x) - i); x[i:i + m] += y[:m]
        pos += b
    return x

# ---------- a freight train and a deputy (night 17) ----------
def trainhorn(d=1.0, chord=(311.1, 392.0, 440.0, 523.3, 622.3), seed=74, wet=.5, far=0.0):
    """Five trumpets on a locomotive. The chord is C minor with a sixth, so that it fits the music of the deputy. far: 0..1 a long way off."""
    r = np.random.default_rng(seed); t = T(d); n = len(t); y = 0
    for f in chord: ph = 2 * np.pi * np.cumsum(f * r.uniform(.994, 1.006) * (1 - .046 * np.exp(-t / .07))) / SR; y = y + sum(np.sin(k * ph + r.uniform(0, 6)) / k ** .55 for k in range(1, 18)) * r.uniform(.8, 1.1)
    y = filt(np.tanh(y / len(chord) * 3.2), [300, 4400], 'band') + filt(r.normal(0, 1, n), [700, 6000], 'band') * .06; y = peak1(y * adsr(d, .06, min(.3, d * .3))); return reverb(filt(filt(y, 4400 - 3300 * far), 4400 - 3300 * far) if far else y, 1.6, .45 + .4 * far, 4200, wet + 1.4 * far, 17)
def rails(d, v=1.0, seed=2):
    """Four thousand tons on two strips of steel: diesel, wind and weight. v: speed, a number or a curve."""
    n = int(d * SR); r = np.random.default_rng(seed); v = np.interp(np.arange(n), np.linspace(0, n, len(v)), v) if np.ndim(v) else np.full(n, float(v)); w = r.normal(0, 1, n); dies = motor(d, 24, 24, .4); return peak1(filt(w, [50, 260], 'band') * 2.4 * v + filt(w, [260, 1500], 'band') * .60 * v ** 1.5 + dies * .28) * adsr(d, .02, .05)
def blow(d=.7, seed=3, lo=60, hi=1800, tau=.09):
    """A very heavy thing meets a light one: a thud made of noise. A boom() with its falling note turns a crash into dance music (the tagger said Dubstep)."""
    r = np.random.default_rng(seed); t = T(d); return peak1(np.tanh((filt(r.normal(0, 1, len(t)), [lo, 240], 'band') * 2.6 * np.exp(-t / (tau * 1.8)) + filt(r.normal(0, 1, len(t)), [200, hi], 'band') * np.exp(-t / tau)) * 2.0))
def carcrash(d=1.8, seed=11, glass_=1.6, bang=.2):
    """A car stops being a car: a blow, sheet metal folding, and the windows raining down after it. Even in a mix the tagger hears Smash, Breaking and Explosion."""
    r = np.random.default_rng(seed); n = int(d * SR); x = np.zeros(n)
    def put(y, t, g=1.0):
        i = int(t * SR); m = min(len(y), n - i)
        if m > 0: x[i:i + m] += y[:m] * g
    put(blow(.8, seed), 0, 1.5); put(filt(r.normal(0, 1, int(.6 * SR)), [140, 5200], 'band') * decay(.6, .10, .001), 0, 1.2); put(boom(.6, 50), 0, bang)
    for i in range(60): q = r.random() ** 1.7 * .8; f = r.uniform(260, 3300); L_ = r.uniform(.05, .20); m_ = T(L_); put(filt(r.normal(0, 1, len(m_)), [f, min(11000, f * r.uniform(1.15, 1.8))], 'band', 2) * decay(L_, L_ * .26, .001) * 2.2 + .22 * sum(np.sin(2 * np.pi * f * m * m_ + m) * a for m, a in ((1, 1), (1.47, .7), (2.09, .5), (2.94, .4))) * decay(L_, L_ * .2, .001), q, .36 * (1 - q))
    for i in range(int(90 * glass_)): q = .03 + r.random() ** 1.3 * (d - .25); f = r.uniform(2800, 11000); L_ = r.uniform(.015, .07); put((np.sin(2 * np.pi * f * T(L_)) + .6 * np.sin(2 * np.pi * f * 1.37 * T(L_))) * decay(L_, L_ * .3, .0005), q, .15 * (1 - q / d) ** 1.2)
    return peak1(np.tanh(x * 1.1)) * np.clip((d - T(d)) / .1, 0, 1)
def squeal(d=2.0, seed=83, f=1060.0, bw=.083, wob=.087, noise=.22):
    """Steel wheels that hold still on steel rails: a howl that cannot keep its note, with a lot of grit in it. Over rails() the tagger hears a heavy engine and vibration; add a little brakes() for the scream."""
    r = np.random.default_rng(seed); n = int(d * SR); w = r.normal(0, 1, n); dr = np.cumsum(filt(r.normal(0, 1, n), 9)); dr = dr / (np.abs(dr).max() + 1e-9); ph = 2 * np.pi * np.cumsum(f * (1 + wob * dr)) / SR; jit = filt(w, f * bw * 2); jit = jit / jit.std(); y = np.zeros(n)
    for m, a in ((1, 1), (1.503, .7), (2.01, .8), (2.99, .4), (4.1, .2)): y += a * (.35 + .65 * np.clip(filt(r.normal(0, 1, n), 14) * 16, 0, 1)) * np.sin(ph * m + 1.1 * jit * m)
    g = filt(w, [700, 8000], 'band'); return peak1(np.tanh(y * .9) + noise * g / g.std()) * adsr(d, .05, .25)
def hubcap(d=1.5, f=1275.0, seed=44):
    """A hubcap that goes round and round on its rim, faster and flatter, until it lies still."""
    r = np.random.default_rng(seed); x = np.zeros(int((d + .2) * SR)); t = 0.0; m_ = T(.085)
    while t < d - .012: u = t / d; g = (.5 + .5 * (1 - u) ** .8) * r.uniform(.6, 1); ff = f * r.uniform(.97, 1.03); y = .645 * sum(np.sin(2 * np.pi * ff * m * m_ + m) * a * np.exp(-m_ / z) for m, a, z in ((1, .5, .041), (1.62, 1, .037), (2.71, .9, .029), (4.3, .7, .016), (6.1, .5, .012))) + filt(r.normal(0, 1, len(m_)), [f, 9000], 'band') * np.exp(-m_ / .006) * 1.6; k = int(t * SR); x[k:k + len(y)] += y * g; t += .221 * (1 - u) ** .913 + .011
    return peak1(filt(x, 400, 'high')) * .9
def airbrake(d=.9, seed=98): r = np.random.default_rng(seed); t = T(d); x = filt(r.normal(0, 1, len(t)), [950, 9400], 'band') * np.clip(t / .049, 0, 1) * np.exp(-t / (d * .486)); i = int(.55 * d * SR); x[i:] += .34 * filt(r.normal(0, 1, len(t) - i), [1250, 9400], 'band') * np.exp(-t[:len(t) - i] / (d * .10)); return peak1(x * np.clip((d - t) / .1, 0, 1))
def vibes(f, d=1.3, trem=5.6): t = T(d); return (np.sin(2 * np.pi * f * t) + .28 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t / .10) + .10 * np.sin(2 * np.pi * f * 9.9 * t) * np.exp(-t / .02)) * np.exp(-t / .5) * (.75 + .25 * np.sin(2 * np.pi * trem * t)) * np.clip(t / .002, 0, 1) * np.clip((d - t) / .05, 0, 1)
def upright(f, d=.5, seed=1): r = np.random.default_rng(int(f) + seed); y = pluck(f, d, 1100) + .45 * pluck(f * 2, d, 1500) * np.exp(-T(d) / .20) + .16 * pluck(f * 3.01, d, 2200) * np.exp(-T(d) / .10); k = filt(r.normal(0, 1, int(.02 * SR)), [700, 2600], 'band') * decay(.02, .005); y[:len(k)] += k * .5; return y      # one finger on a double bass, still there on a phone
WALK = (65.4, 77.8, 87.3, 92.5, 98.0, 116.5, 130.8, 98.0, 87.3, 103.8, 130.8, 123.5, 116.5, 98.0, 92.5, 73.4)
def walking(pos, n, beat=.32, cool=True):
    """The deputy's bass, n notes from place pos on: a slow walk around the car with a notebook. cool: somebody snaps the fingers on two and four, and there is a brush. Returns the samples and the next place."""
    x = np.zeros((int((n * beat + 1.4) * SR), 2))
    def put(y, t, g=1.0): y = np.stack([y, y], 1) if y.ndim == 1 else y; i = int(t * SR); m = min(len(y), len(x) - i); x[i:i + m] += y[:m] * g
    for i in range(n):
        q = pos + i; put(upright(WALK[q % 16]), i * beat, 1.0)
        if q % 4 == 3: put(upright(WALK[q % 16], .2), i * beat + beat * .66, .5)
        if cool and q % 2: put(snap(), i * beat, .20); put(filt(white(.10), [2400, 8000], 'band') * decay(.10, .03), i * beat, .22)
        elif cool: put(filt(white(.16), [2000, 7000], 'band') * adsr(.16, .06, .08), i * beat + .02, .07)
    return x, pos + n
def tapejump(x, d=.20, way=-1, speed=3.4):
    """What was just said, run back (-1) or on (1) through a tape head. x: some mono sound of the last second."""
    y = np.interp(np.arange(0, len(x) - 1, speed), np.arange(len(x)), x); y = (y[::-1] if way < 0 else y)[-int(d * SR):]; y = np.tanh(filt(y, [600, 3600], 'band') * 3) * .5; t = T(len(y) / SR)[:len(y)]; y = y + .12 * np.sin(2 * np.pi * np.cumsum(np.linspace(900, 2400, len(y)) if way > 0 else np.linspace(2400, 900, len(y))) / SR); return y * np.clip(np.minimum(np.arange(len(y)), np.arange(len(y))[::-1]) / (.012 * SR), 0, 1)

# ---------- an avalanche and a search party (night 18) ----------
def avalanche(d=3.0, v=1.0, seed=18):
    """A mountainside comes down. No note in it anywhere: noise in three floors that tumbles, heavy blows inside, and grit on top. v: how much of it, a number or a curve."""
    n = int(d * SR); r = np.random.default_rng(seed); v = np.interp(np.arange(n), np.linspace(0, n, len(v)), v) if np.ndim(v) else np.full(n, float(v)); roll = lambda k, a: 1 - a + a * np.interp(np.arange(n), np.linspace(0, n, int(d * k) + 3), r.uniform(0, 1, int(d * k) + 3)); x = filt(r.normal(0, 1, n), [34, 150], 'band') * 3.4 * roll(7, .5) + filt(r.normal(0, 1, n), [150, 800], 'band') * 1.25 * roll(11, .6) + filt(r.normal(0, 1, n), [800, 5200], 'band') * .34 * roll(17, .7) * v
    for q in np.sort(r.uniform(0, max(.05, d - .3), int(d * 9))): b = blow(.35, int(q * 991) % 97 + 1, 45, 900, .05) * r.uniform(.4, 1.3); i = int(q * SR); m = min(len(b), n - i); x[i:i + m] += b[:m] * 1.1
    return peak1(np.tanh(x * .9) * v) * adsr(d, .015, .06)
def alphorn(f, d=1.2, seed=1, soft_=0.0):
    """Twelve feet of wood on a mountain: the lips find the note from below, it opens slowly, and only then it trembles. soft_: 1 is far away."""
    r = np.random.default_rng(int(f) + seed); t = T(d); n = len(t); op = np.clip(t / .20, 0, 1) ** .7 * (1 - .40 * np.clip((t - d * .55) / (d * .45), 0, 1)) * (1 - .45 * soft_); ph = 2 * np.pi * np.cumsum(f * (1 - .055 * np.exp(-t / .032)) * (1 + .0036 * np.sin(2 * np.pi * 4.7 * t) * np.clip((t - .35) / .4, 0, 1))) / SR
    y = sum(np.sin(k * ph + .3 * k) * k ** -.35 * np.exp(-(k - 1) * (1.05 - .80 * op)) for k in range(1, 15)) + filt(r.normal(0, 1, n), [f * .8, min(9000, f * 4)], 'band') * .10 * np.exp(-t / .10); return peak1(y * np.clip(t / .055, 0, 1) ** 1.3 * np.clip((d - t) / min(.24, d * .4), 0, 1))
def answers(x, gap=.46, n=3, fall=.42, cut=1500, stop=None):
    """What the mountains say to that: the same again, later, duller, from another side. Only the echoes, not the sound itself. stop: the second at which it is suddenly quiet."""
    out_ = np.zeros((int(len(x) + (gap * n + 1.2) * SR), 2))
    for i in range(1, n + 1): y = filt(filt(x, cut / i ** .5), 160, 'high'); y = reverb(y, .9, .22, cut, .5, 50 + i); p = (-.6, .55, -.3)[i % 3]; k = int(gap * i * SR); m = min(len(y), len(out_) - k); out_[k:k + m, 0] += y[:m, 0] * fall ** i * (1 - p); out_[k:k + m, 1] += y[:m, 1] * fall ** i * (1 + p)
    if stop: j = int(stop * SR); out_ = out_[:j] * np.clip((j - np.arange(min(j, len(out_)))) / (.02 * SR), 0, 1)[:, None]
    return out_
SEEK = ((293.7, 1), (392.0, 1), (493.9, 2), (440.0, 1), (392.0, 1), (587.3, 2), (493.9, 1), (440.0, 1), (392.0, 2), (440.0, 1), (493.9, 1), (392.0, 2))      # our own, for the search: notes a horn without keys can play
SEEKC = ((82.4, (196.0, 246.9)), (130.8, (196.0, 329.6)), (98.0, (246.9, 293.7)), (146.8, (220.0, 370.0)))      # E minor, C, G, D: half a bar each
SEEKJ = ((98.0, (246.9, 293.7)), (130.8, (261.6, 329.6)), (98.0, (246.9, 392.0)), (146.8, (293.7, 370.0)))      # the same at sunrise: G, C, G, D
def worksong(beat=.26, n=16, pos0=0, lead=None, low=True, comp=True, dig=1.0, major=False, shift=1.0):
    """What one sings with a shovel in the hand. n: how many eighths, from eighth pos0 on. lead: 'horn', 'reed', 'mbox', 'flute' or None. dig: how loud the shovels are, on two and four."""
    x = np.zeros((int((n * beat + 2.2) * SR), 2))
    def put(y, t, g=1.0, p=0.0): y = np.stack([y * (1 - p), y * (1 + p)], 1) if y.ndim == 1 else y; i = int(t * SR); m = min(len(y), len(x) - i); x[i:i + m] += y[:m] * g if m > 0 else 0
    C_ = SEEKJ if major else SEEKC
    for i in range(n):
        q = pos0 + i; root, ch = C_[(q // 4) % 4]; t = i * beat
        if low and q % 4 in (0, 2): put(upright(root * (1 if q % 4 == 0 else 1.5) * shift, beat * 1.9), t, .95)
        if comp and q % 2 == 1: [put(pluck(f * shift, .26, 2600), t, .20, .25 * (-1) ** j) for j, f in enumerate(ch)]
        if dig and q % 4 == 2: put(scrape_snow(.20, q % 5 + 1), t - .03 if t > .03 else t, .34 * dig, -.2); put(clank(520, .5), t, .05 * dig, .2)
        if dig and q % 4 == 0: put(crunch(.12), t, .30 * dig, .2)
    if lead:
        pos = 0; tot = sum(b for _, b in SEEK)
        for r_ in range((pos0 + n) // tot + 1):
            for f, b in SEEK:
                if pos >= pos0 and pos < pos0 + n: d = b * beat; put({'horn': lambda: reverb(alphorn(f * shift, d * 1.05 + .10), 1.6, .5, 3000, .35, 61), 'reed': lambda: reed(f * shift, d * .95), 'mbox': lambda: mbox(f * 2 * shift, 1.1) * .5, 'flute': lambda: flute(f * shift, d * 1.15) * .7}[lead](), (pos - pos0) * beat, .60)
                pos += b
    return x
def shouting(ep, d=1.6, seed=3, words=('Yeah!', 'Woo hoo!', 'Yay!', 'Woo!', 'Hooray!', 'Yes!'), n=16, wet=.35, name='sh'):
    """A dozen people who are very glad, each in their own voice and at their own moment."""
    r = np.random.default_rng(seed); V_ = ('am_fenrir', 'af_bella', 'am_puck', 'af_nicole', 'am_eric', 'af_sky', 'am_liam', 'bf_emma', 'bm_lewis', 'af_sarah'); x = np.zeros((int((d + 1.2) * SR), 2))
    for i in range(n): w, v = words[i % len(words)], V_[(i * 3) % len(V_)]; y = peak1(spoken(ep, f'{name}{i % len(words)}_{v}', w, v, 1.0)); k = int(r.uniform(0, d * .55) * SR) if i > 1 else int(.04 * i * SR); m = min(len(y), len(x) - k); p = r.uniform(-.8, .8); g = r.uniform(.45, 1); y = resample_poly(y, 100, int(100 * r.uniform(.94, 1.10))); m = min(len(y), len(x) - k); x[k:k + m, 0] += y[:m] * g * (1 - p); x[k:k + m, 1] += y[:m] * g * (1 + p)
    y = reverb(x, 1.0, .25, 5000, wet, 63); return y / np.abs(y).max()
def shutter(): return np.concatenate([click(2400) * 1.3, np.zeros(int(.045 * SR)), click(1300) * 1.1, filt(white(.05), [1200, 7000], 'band') * decay(.05, .012) * .6])      # a camera
# The three below were found by a search with whatis.py as the judge (Dog .46 and Bark .44, Animal .53 and Dog .29, Applause .24 and Crowd .23 and Cheering .17), after the first tries were a pig and a speech
def bark(d=.19, f0=240.0, seed=1, peak=2.06, end=.97, at=.495, noise=.74, f1=670.0, f1b=1.51, f2=1039.0, f3=2690.0, bw=1.1, rough=.21, sat=6.0, att=.0214, dec=.53, hi=.23):
    """A big dog says it once. Two of them .32 apart is what the tagger was sure of. f0=337 is a smaller dog."""
    r = np.random.default_rng(seed); n = int(d * SR); u = np.arange(n) / n; f = f0 * np.where(u < at, .75 + (peak - .75) * np.sin(np.pi / 2 * u / at), peak + (end - peak) * (np.maximum(0, u - at) / (1 - at)) ** .8); w = np.interp(np.arange(n), np.linspace(0, n, 12), r.normal(0, 1, 12)); ph = np.cumsum(f * (1 + .03 * w)) / SR; pul = np.exp(-(ph % 1) * 7); x = np.diff(np.concatenate([[0], pul])) * 3 * (1 - rough * (np.floor(ph) % 2)) + r.normal(0, 1, n) * noise * (.3 + .7 * pul) * .35
    op = np.sin(np.pi * np.clip(u * 1.15, 0, 1)) ** .8; y = reson(x, f1, 90 * bw) * (1 - op) + reson(x, f1 * f1b, 110 * bw) * op + reson(x, f2, 140 * bw) * .8 + reson(x, f3, 220 * bw) * hi; return np.tanh(y / np.abs(y).max() * sat) * np.clip(u * d / att, 0, 1) * np.clip((1 - u) / dec, 0, 1) ** 1.1
def panting(d=1.4, rate=4.2, seed=1):
    """A dog that has run up a mountain and would do it again."""
    r = np.random.default_rng(seed); x = np.zeros(int((d + .4) * SR)); i = 0
    while i / rate < d:
        for q, L_, k, g in ((0, .1026, 1.0, 1.0), (.5 / rate, .1072, 1.25, .4255)): n = int(L_ * r.uniform(.9, 1.1) * SR); u = np.arange(n) / n; w = r.normal(0, 1, n); y = reson(w, 1100 * k, 202) + reson(w, 1896 * k, 243) * 1.16 + reson(w, min(9000, 6447 * k), 404) * .86; y = y / np.abs(y).max() + .28 * np.sin(2 * np.pi * 170 * np.arange(n) / SR) * (k == 1); j = int((i / rate + q) * SR); x[j:j + n] += y * np.sin(np.pi * u ** .8) ** 1.6 * g * r.uniform(.8, 1)
        i += 1
    return x
def roar(d=1.8, seed=1, claps=56, wh=1, warble=.73, lo=.22):
    """A lot of happy people from a little way off: breath, long vowels, clapping, one of them can whistle. Lay some shouting() over it."""
    r = np.random.default_rng(seed); n = int(d * SR); w = r.normal(0, 1, n); m_ = int(d * 9) + 2; y = sum(filt(w, [a, a * 1.595], 'band') * b * (1 - warble + warble * np.interp(np.arange(n), np.linspace(0, n, m_), r.uniform(0, 1, m_))) for a, b in ((520, 1), (1050, .8), (1900, .5), (3000, .3)))
    for _ in range(28): L_ = r.uniform(.4, min(1.1, d * .8)); k = int(r.uniform(0, max(.01, d - L_)) * SR); t = T(L_); f0 = r.uniform(190, 520); ph = np.cumsum(f0 * (1 + r.uniform(-.15, .3) * t / L_ + .02 * np.sin(2 * np.pi * r.uniform(4, 7) * t))) / SR; s = np.diff(np.concatenate([[0], np.exp(-(ph % 1) * 6)])) * 3; v = reson(s, r.uniform(600, 900), 110) + reson(s, r.uniform(1100, 1700), 140) * .8 + reson(s, 2700, 220) * .4; v = v / np.abs(v).max() * np.sin(np.pi * t / L_) ** .7 * r.uniform(.2, 1) * lo; m = min(len(v), n - k); y[k:k + m] += v[:m]
    for _ in range(int(claps * d / 1.8)): k = int(r.uniform(0, max(.01, d - .1)) * SR); c = clap() * r.uniform(.1, .5); m = min(len(c), n - k); y[k:k + m] += c[:m]
    for i in range(wh): L_ = r.uniform(.3, .5); k = int(r.uniform(0, max(.01, d - L_)) * SR); v = whistle(r.uniform(1900, 2700), L_, i, .8) * .30; m = min(len(v), n - k); y[k:k + m] += v[:m]
    return y / np.abs(y).max() * np.clip(np.arange(n) / SR / .02, 0, 1) * np.clip((d - np.arange(n) / SR) / .3, 0, 1)

# ---------- a house fire (night 19) ----------
# The settings of the fire and the creak were found by a search: whatis.py had to say "Fire" and "Squeak, Creak".
def smokebeep(d=.26, f=2640.0, wet=.30):
    """One beep of a smoke alarm in a bedroom. Real ones sit near 3,100 Hz; this one is a little lower, because it goes on for a minute."""
    x = (tone(f, d, (1, .0, .30, .0, .10)) + .16 * np.sign(tone(f, d))) * adsr(d, .004, .010); return reverb(x, .7, .16, 9000, wet, 63)
def housefire(d, seed=93, near=1.0, dens=13.5, shut=False):
    """A room on fire: a low roar that breathes, with wood cracking in it. shut: with a door in between."""
    r = np.random.default_rng(seed); n = int(d * SR); w = r.normal(0, 1, n); k = max(4, int(d * 5)); br = np.interp(np.arange(n), np.linspace(0, n, k), r.uniform(.66, 1.0, k)); x = (filt(w, [45, 190], 'band') * 1.35 + filt(w, [190, 700], 'band') * .55 + filt(w, [700, 3800], 'band') * .22 * near) * br; c = np.zeros(n)
    for q in r.random(int(dens * d)) * d:
        i = int(q * SR); m = min(int(.06 * SR), n - i)
        if m < 300: continue
        u = np.arange(m) / SR; big = r.random() < .084; f = r.uniform(600, 1500) if big else r.uniform(1800, 6000); c[i:i + m] += filt(r.normal(0, 1, m), [f * .6, f * 1.7], 'band') * np.exp(-u / (.0139 if big else .004)) * (r.uniform(1, 2) * 5.5 if big else r.uniform(.2, 1.3))
    x = x + c * near; return filt(filt(x, 620), 620) * 1.25 if shut else x
def woodcreak(d=1.14, f0=142.6, f1=742.0, seed=7827, wob=.469, nw=14, rough=.943, fs=(1140, 1576, 2678, 2687, 5000), bw=39.0, noise=.08, gap=.137, up=2.29, wet=.28):
    """Old wood that has to move: a rough saw that slides up through the resonances of a plank."""
    r = np.random.default_rng(seed); n = int(d * SR); i = np.arange(n); u = i / n; f = np.interp(i, np.linspace(0, n, nw), r.uniform(1 - wob, 1 + wob, nw)) * (f0 * (f1 / f0) ** (u ** up)); f *= 1 + .16 * smooth(r.normal(0, 1, n), .004); ph = np.cumsum(f) / SR; src = np.where(np.diff(np.concatenate([[0], np.floor(ph)])) > 0, 1.0, 0.0) * (1 - rough * r.random(n)) + noise * r.normal(0, 1, n) * .02
    y = sum(reson(src, q, bw * q / 900) * g for q, g in zip(fs, (1, .9, .7, .5, .4))) * smooth(np.interp(i, np.linspace(0, n, nw * 2), np.where(r.random(nw * 2) < gap, .08, r.uniform(.5, 1, nw * 2))), .006); y /= np.abs(y).max() + 1e-9; return reverb(y * np.clip(i / (.01 * SR), 0, 1) * np.clip((n - i) / (.05 * SR), 0, 1), .8, .2, 5200, wet, 23)
def floorboard(d=.457, k=1.0):
    """Somebody shifts his weight on an old floor. k: lower for a heavier somebody. (With resonances above 3,000 Hz the tagger heard a mosquito.)"""
    return woodcreak(d, 212.3 * k, 446.1 * k, 7326, .503, 13, .600, (552, 1008, 1162, 2063, 2207), 116.9, .181, .402, 1.171, .26)
def doorslam(d=.8, seed=56):
    """A bedroom door falls shut: the air, the wood, the frame, the latch."""
    r = np.random.default_rng(seed); n = int(d * SR); u = np.arange(n) / SR; w = r.normal(0, 1, n); x = filt(w, [40, 180], 'band') * 3.715 * np.exp(-u / .161) + filt(w, [180, 900], 'band') * 2.0 * np.exp(-u / .060) + filt(w, [900, 5000], 'band') * .948 * np.exp(-u / .0136) + (np.sin(2 * np.pi * 71.6 * u) * np.exp(-u / .06) + .6 * np.sin(2 * np.pi * 288.5 * u) * np.exp(-u / .045)) * .8
    for k in range(3): i = int((.03 + .0741 * k * r.uniform(.7, 1.3)) * SR); q = knock(r.uniform(300, 900), .06) * .5 * .7 ** k; m = min(len(q), n - i); x[i:i + m] += q[:m]
    y = filt(w, [1500, 6000], 'band') * np.exp(-u / .006) * 1.573; i = int(.045 * SR); x[i:] += y[:n - i]; x = np.tanh(x * 1.5); return reverb(x / np.abs(x).max(), 1.0, .115, 3500, .20, 23)
def knocks(n_=2, gap=.264, seed=62):
    """Knuckles on the bedroom door, from the other side."""
    r = np.random.default_rng(seed); x = np.zeros(int((gap * n_ + .35) * SR))
    for k in range(n_): m = int(.25 * SR); u = np.arange(m) / SR; y = np.sin(2 * np.pi * 108.2 * u * (1 + .15 * np.exp(-u / .01))) * np.exp(-u / .0129) + .7 * np.sin(2 * np.pi * 231.3 * u) * np.exp(-u / .0202) + 1.11 * filt(r.normal(0, 1, m), [300, 1950], 'band') * np.exp(-u / .008); i = int(k * gap * SR); x[i:i + m] += np.tanh(y * .815) * r.uniform(.8, 1)
    return reverb(x / np.abs(x).max(), .8, .108, 3500, .48, 23)
def firesiren(d=2.2, far=0.0):
    """A fire engine somewhere in the streets. far: 0 near, 1 on the other side of town."""
    t = T(d); f = 516 + 981 * (.5 - .5 * np.cos(2 * np.pi * (t / 4.833 + .1845))); ph = 2 * np.pi * np.cumsum(f) / SR; x = np.tanh(sum(np.sin(k * ph) * .836 ** (k - 1) for k in range(1, 9)) * 2.74) * (.832 + .168 * np.sin(2 * np.pi * 7 * t)); cut = 1915 - 900 * far; return reverb(filt(x, cut) * adsr(d, .1, .3), 2.0, .34 + .4 * far, cut, .37 + .6 * far, 5)
def smallcough(k=1.0, seed=27):
    """Somebody very small has swallowed smoke. k: size, 1 a person, .7 a clock."""
    r = np.random.default_rng(seed); out_ = []
    for d in (.141, .141): n = int(d * SR); u = np.arange(n) / n; w = r.normal(0, 1, n); p = np.cumsum(290 / k * (1.15 - .4 * u)) / SR % 1; src = w * (np.exp(-u * 5) + .25 * np.sin(np.pi * u)) + .747 * np.exp(-p * 5) * np.sin(np.pi * u) ** .7; y = reson(src, 673 / k, 98) + .8 * reson(src, 1754 / k, 128) + .5 * reson(src, 3536 / k, 196); y = y / np.abs(y).max(); out_ += [y * np.clip((n - np.arange(n)) / (.03 * SR), 0, 1), np.zeros(int(.088 * SR))]
    return np.concatenate(out_)
def hummed(ep, notes, beat=.30, low=1.0, voice='af_nicole', text='Hmmm.', name='hm'):
    """Somebody hums a tune with closed lips: one 'hmm' from the voice model, moved to every note. notes: (frequency, beats), 0 is a rest."""
    a = spoken(ep, name, text, voice, .7); out = np.zeros(int((sum(b for _, b in notes) * beat + 1.2) * SR)); t = 0.0
    for f, b in notes:
        if f: y = repitch(a, lambda u: f * low * (1 - .04 * np.exp(-u * 14)) * (1 + .006 * np.sin(2 * np.pi * 5 * u * b * beat)), b * beat * .96, 70, 420); i = int(t * SR); m = min(len(y), len(out) - i); out[i:i + m] += y[:m]
        t += b * beat
    return out / (np.abs(out).max() + 1e-9)

# ---------- a canal in Florida (night 20) ----------
def steelpan(f, d=1.1, hard=1.0, tau=.156, up_=2.7, third=.42, late=.100, seed=1):
    """One note of a steel drum. What makes it one (found by a search, with the sound tagger as the judge): the note itself is short, and the octave above it swells up a moment later and is much stronger."""
    t = T(d); r = np.random.default_rng(int(f * 10) + seed); v = 1 + .0006 * np.sin(2 * np.pi * 5.9 * t + r.uniform(0, 6)) + .012 * np.exp(-t / .03); ph = 2 * np.pi * np.cumsum(f * v) / SR
    x = np.sin(ph) * np.exp(-t / (tau * .40)) + up_ * np.sin(2.0056 * ph + .4) * (1 - np.exp(-t / late)) * np.exp(-t / tau) + third * np.sin(3.011 * ph + 1) * (1 - np.exp(-t / (late * .7))) * np.exp(-t / (tau * .36)); k = filt(r.normal(0, 1, len(t)), [400, 840], 'band') * np.exp(-t / .007) * .85 * hard
    return np.tanh((x + k) * 1.03) / 1.03 * np.clip(t / .0016, 0, 1) * np.clip((d - t) / .04, 0, 1) * .8
A_, AS_, B_, C_, CS_, D_, E_, F_, FS_, G_, GS_ = 220.0, 233.1, 246.9, 261.6, 277.2, 293.7, 329.6, 349.2, 370.0, 392.0, 415.3
CANAL = ((A_ * 2, 0, 1.5), (C_ * 2, 1.5, 1.5), (E_ * 2, 3, 1), (D_ * 2, 4.5, .5), (C_ * 2, 5, 1), (B_ * 2, 6, 1), (C_ * 2, 7, 1), (A_ * 2, 8, 1.5), (C_ * 2, 9.5, 1.5), (F_ * 2, 11, 1), (E_ * 2, 12.5, .5), (D_ * 2, 13, 1), (GS_, 14, 2),
         (A_ * 2, 16, 1.5), (C_ * 2, 17.5, 1.5), (E_ * 2, 19, 1), (A_ * 4, 20.5, .5), (G_ * 2, 21, 1), (E_ * 2, 22, 1), (D_ * 2, 23, 1), (F_ * 2, 24, 1.5), (E_ * 2, 25.5, 1.5), (B_ * 2, 27, 1), (A_ * 2, 28, 4))      # our own: (note, eighth where it starts, eighths), four bars of eight, A minor, leaning on 3 + 3 + 2
CANALB = ((A_ / 2, E_ / 2, A_ / 2), (F_ / 2, C_ / 2, F_ / 2), (A_ / 2, E_ / 2, G_ / 2), (D_ / 2, E_ / 2, A_ / 2))
CANALC = ((A_, C_, E_), (A_, C_, F_), (A_, C_, E_), (GS_, B_, D_))
def canal_tune(eighth=.150, k0=0, k1=32, lead='pan', bass_=1.0, comp=1.0, shake_=1.0, major=False, wood=1.0, up=1.0, seed=3):
    """The tune from eighth k0 to k1. lead: pan, mbox, whistle, reed or None. major: everybody is fine."""
    r = np.random.default_rng(seed); x = np.zeros((int(((k1 - k0) * eighth + 1.8) * SR), 2)); M_ = {C_: CS_, C_ * 2: CS_ * 2, F_: FS_, F_ * 2: FS_ * 2, G_ * 2: GS_ * 2, G_ / 2: GS_ / 2, C_ / 2: CS_ / 2, F_ / 2: FS_ / 2}; fx_ = lambda f: M_.get(f, f) if major else f
    def put(y, k, g=1.0, pan=0.0):
        i = int((k - k0) * eighth * SR); m = min(len(y), len(x) - i)
        if m > 0 and i >= 0: x[i:i + m, 0] += y[:m] * g * min(1, 1 - pan); x[i:i + m, 1] += y[:m] * g * min(1, 1 + pan)
    if lead:
        for f, p, n in CANAL:
            if k0 <= p < k1: f = fx_(f) * up; d = n * eighth; put({'pan': lambda: steelpan(f, max(.7, d * 1.6)), 'mbox': lambda: mbox(f * 2, 1.1) * .5, 'whistle': lambda: whistle(f * 2, max(.12, d * .92)) * .55, 'reed': lambda: reed(f, d * .92) * .7}[lead](), p, r.uniform(.88, 1.0), .16)
    for b in range(k0 // 8, -(-k1 // 8)):
        for i, (h, w) in enumerate(((0, 1.0), (3, .75), (6, .85))):
            if bass_ and k0 <= b * 8 + h < k1: put(upright(fx_(CANALB[b % 4][i]), .42), b * 8 + h, .62 * w * bass_, -.06)
        for h, w in ((2, .7), (5, .9), (7, .5)):
            if comp and k0 <= b * 8 + h < k1: [put(steelpan(fx_(f) * up, .35, .5, .10), b * 8 + h, .15 * w * comp, -.35) for f in CANALC[b % 4]]
        for h in range(8):
            if shake_ and k0 <= b * 8 + h < k1: put(filt(white(.06), [4600, 12000], 'band') * decay(.06, .013, .005), b * 8 + h, .16 * (1, .45, .7, .5, .9, .45, .75, .6)[h] * shake_, .4)
            if wood and h in (0, 3, 6) and k0 <= b * 8 + h < k1: put(knock(820 if h == 0 else 1040, .06), b * 8 + h, .10 * wood, -.5)
    return x
def brassbell(f=2045.0, d=.83, hits=2, gap=.121, seed=633, ring=.454):
    """The little bell on a fishing rod. hits: how often the clapper strikes for one tug."""
    r = np.random.default_rng(seed); x = np.zeros(int((d + .16 * hits) * SR)); t0, g = 0.0, 1.0
    for _ in range(hits): y = sum(a * tone(f * m, d) * decay(d, q, .001) for m, a, q in ((1, 1, ring), (2.0069, .378, ring * .7), (3.0261, .525, ring * .4), (3.5638, .20, ring * .2))) + filt(r.normal(0, 1, int(d * SR)), 5000, 'high') * decay(d, .004) * .4; i = int(t0 * SR); m = min(len(y), len(x) - i); x[i:i + m] += y[:m] * g; t0 += gap * r.uniform(.8, 1.3); g *= .547
    return x / np.abs(x).max()
def clink(f=3100.0, seed=1, wet=.12):
    """A small metal hook that touches a tooth."""
    r = np.random.default_rng(seed); d = .30; y = sum(a * tone(f * m * r.uniform(.99, 1.01), d) * decay(d, q, .0008) for m, a, q in ((1, 1, .055), (1.62, .7, .040), (2.33, .5, .026), (3.1, .3, .015))) + filt(r.normal(0, 1, int(d * SR)), 2500, 'high') * decay(d, .003) * .7; return reverb(y / np.abs(y).max(), .5, .12, 9000, wet, 15)
def gatorhiss(d=1.0, seed=727, rum=.12):
    """Something very big lets the air out."""
    r = np.random.default_rng(seed); t = T(d); n = len(t); w = r.normal(0, 1, n); m = .80 + .20 * np.sin(2 * np.pi * np.cumsum(np.linspace(75, 57, n)) / SR) ** 3; x = (filt(w, [938, 1962], 'band') * .69 + filt(w, [1962, 13400], 'band') * 2.3 + filt(w, [160, 938], 'band') * .80) * m + np.tanh(sum(np.sin(2 * np.pi * np.cumsum(np.linspace(41, 33, n)) / SR * k) / k for k in range(1, 7))) * rum; x = x * np.clip(t / .15, 0, 1) * np.clip((d - t) / (d * .56), 0, 1) ** .8
    return x / np.abs(x).max()
def pigoink(f=412.0, d=.209, seed=762, n=2, gap=.10):
    """What a small pig says (oink() above was heard as something else entirely)."""
    out_ = []
    for i in range(n):
        g = f * (1 - .08 * i); r = np.random.default_rng(seed); t = T(d); u = t / d; k = len(t); fr = g * (1 + .613 * np.sin(np.pi * np.clip(u * 1.1, 0, 1)) ** 1.2) * (1 + .05 * np.interp(np.arange(k), np.linspace(0, k, 14), r.normal(0, 1, 14))); ph = 2 * np.pi * np.cumsum(fr) / SR; e = .05 + .95 * np.clip(np.sin(2 * np.pi * 109.9 * t), 0, 1) ** .7; src = (sum(np.sin(ph * h + h) / h ** .7 for h in range(1, 16)) + r.normal(0, 2.22, k)) * e
        y = reson(src, 367.5, 143.6) + .8 * reson(src, 1107.8, 100.4) + .45 * reson(src, 4002.6, 655.3); y /= np.abs(y).max() + 1e-9; out_ += [np.tanh(y * 2) * adsr(d, .034, d * .3), np.zeros(int(gap * SR))]
    return np.concatenate(out_)
def reelscream(d=.9, f0=62.0, f1=118.0, seed=1):
    """The line runs out: the ratchet of a fishing reel, faster than anybody can count."""
    r = np.random.default_rng(seed); n = int(d * SR); u = np.linspace(0, 1, n); rate = (f0 + (f1 - f0) * np.clip(u * 3.2, 0, 1) ** .7) * (1 - .30 * np.clip((u - .72) / .28, 0, 1)) * (1 + .03 * np.sin(2 * np.pi * 9 * u * d)); ph = np.cumsum(rate) / SR; k = ph % 1; e = np.exp(-k * 9.0); w = r.normal(0, 1, n)
    return (filt(w * e, [1500, 7200], 'band') * 1.5 + np.sin(2 * np.pi * np.cumsum(rate * 21) / SR) * e * .35 + filt(w * e, [500, 1300], 'band') * .5) * adsr(d, .008, d * .25)
def reeltick(n=5, gap=.045): x = np.zeros(int((n * gap + .06) * SR)); [x.__setitem__(slice(int(i * gap * SR), int(i * gap * SR) + int(.03 * SR)), x[int(i * gap * SR):int(i * gap * SR) + int(.03 * SR)] + click(2900 + 160 * (i % 2)) * .8) for i in range(n)]; return x
def neonhum(d, start=True, f=120.0, seed=2):
    """A sign made of glass letters: it stutters, then it hums."""
    r = np.random.default_rng(seed); t = T(d); n = len(t); x = filt(np.sign(np.sin(2 * np.pi * f * t)) * .5 + sum(np.sin(2 * np.pi * f * k * t + k) / k for k in (2, 4, 6, 10)), [200, 3600], 'band') * .5 + filt(r.normal(0, 1, n), [3500, 9000], 'band') * (.5 + .5 * np.sign(np.sin(2 * np.pi * f * t))) * .06; g = np.ones(n)
    if start: g[:int(.20 * SR)] = np.repeat(r.random(20) > .45, int(.01 * SR))[:int(.20 * SR)]
    return x * g * np.clip((d - t) / .05, 0, 1)
def leaves(d=.6, seed=249, dens=104):
    """Somebody small goes through a bush."""
    r = np.random.default_rng(seed); n = int(d * SR); x = np.zeros(n)
    for t0 in r.random(int(dens * d)) * d:
        L_ = int(r.uniform(.0087, .152) * SR); i = int(t0 * SR); m = min(L_, n - i); f = r.uniform(1722, 4855)
        if m > 60: x[i:i + m] += (filt(r.normal(0, 1, L_), [f, min(f * 3.58, 20000)], 'band') * np.hanning(L_))[:m] * r.uniform(.3, 1)
    x = (x + .51 * filt(r.normal(0, 1, n), [1722, 9000], 'band')) * adsr(d, .03, .12); return x / np.abs(x).max()
def tummy(d=.8, f=74.0, seed=1):
    """A stomach that has something to say."""
    r = np.random.default_rng(seed); n = int(d * SR); g = np.interp(np.arange(n), np.linspace(0, n, 11), r.uniform(.6, 1.7, 11)); ph = 2 * np.pi * np.cumsum(f * g) / SR; e = np.interp(np.arange(n), np.linspace(0, n, 13), r.uniform(.15, 1, 13)); x = np.tanh((np.sin(ph) + .6 * np.sin(2 * ph) + .3 * np.sin(3 * ph)) * 1.8) * e; b = bubbling(d, int(9 * d), 130, 330, seed)[:, 0]; return (filt(x, 420) + b[:n] * .5) * adsr(d, .06, .25)
def in_belly(x): return filt(filt(x, 760), 760) * 1.5 + .30 * filt(x, [760, 1900], 'band') + .22 * filt(x, 230)      # a voice from inside something: the words are just there
def whine(d=.4, f=690.0, seed=1):
    """A puppy that is sad (or somebody who thinks of one)."""
    t = T(d); u = t / d; fr = f * (1 + .28 * np.sin(np.pi * np.clip(u * 1.1, 0, 1)) - .20 * u) * (1 + .012 * np.sin(2 * np.pi * 8 * t)); ph = 2 * np.pi * np.cumsum(fr) / SR; x = np.sin(ph) + .35 * np.sin(2 * ph) + .12 * np.sin(3 * ph) + filt(white(d), [900, 4200], 'band') * .10; return x * adsr(d, .06, d * .4) * .5

# ---------- a car in the rain, and somebody in it (night 21) ----------
def rainfall(d, seed=21, inside=False):
    """Rain that is heard as rain and not as a broken radio (settings found by a search over many seeds): noise that is not too bright, with a few hundred single drops a second on top. inside: from the seat of a car, dull, with the edges gone."""
    r = np.random.default_rng(seed); n = int(d * SR); out_ = np.zeros((n, 2)); k_ = int(d * 6) + 3; dens, lo, hi, drops, fa, fb, fl, big, tilt = (483.7, 865, 7576, .739, 3412, 10555, .157, 0, .649) if inside else (346.8, 307, 5847, 1.249, 6372, 20000, .227, .427, .86)
    for ch in (0, 1):
        def imp(q): y = np.zeros(n); m = max(1, int(q * d)); np.add.at(y, r.integers(0, n, m), r.exponential(1.0, m) * r.choice((-1, 1), m)); return y
        c = filt(imp(dens), [fa, fb], 'band'); w = filt(r.normal(0, 1, n), [lo, hi], 'band'); w = w / w.std() * (1 + fl * np.interp(np.arange(n), np.linspace(0, n, k_), r.normal(0, 1, k_))); b = reson(imp(54), 2613, 500) + reson(imp(54), 4442, 700); y = w + drops * c / c.std() + big * b / b.std(); y = y + tilt * filt(y, 700) * 2; y = under(y, 1700) + .16 * y if inside else y; out_[:, ch] = y / y.std() / 6
    return out_
def rain_in(d, seed=21): return rainfall(d, seed, True)
def thunder(d=3.2, seed=726, crack=.44, far=0.0):
    """Ten blows that fall over each other. far: 1 is only a long low rumble."""
    r = np.random.default_rng(seed); n = int(d * SR); x = np.zeros(n); t = np.arange(n) / SR
    for i in range(10): q = 0 if i == 0 else r.exponential(.774); L_ = int(r.uniform(.5, 1.6) * SR); s = np.arange(L_) / SR; b = filt(r.normal(0, 1, L_), [27, r.uniform(.4, 1.3) * 451], 'band') * np.clip(s / r.uniform(.01, .08), 0, 1) * np.exp(-s / (.627 * r.uniform(.5, 1.4))) * (r.uniform(.3, 1) if i else 1.2); k = int(q * SR); m = min(L_, n - k); x[k:k + max(0, m)] += b[:max(0, m)]
    x = x / np.abs(x).max(); c = filt(r.normal(0, 1, n), [300, 6000], 'band') * np.exp(-t / .12) * r.random(n) ** 2 * crack * (1 - far); g = .4 + .6 * np.interp(np.arange(n), np.linspace(0, n, int(d * 14)), r.uniform(0, 1, int(d * 14))); y = np.tanh((x * 1.6 + c) * g) * np.clip((d - t) / (d * .4), 0, 1); y = filt(y, 240) * 1.4 if far > .5 else y; return peak1(y)
def frogcroak(d=.219, f0=259.9, seed=825):
    """One word from a frog."""
    r = np.random.default_rng(seed); t = T(d); n = len(t); u = t / d; ph = 2 * np.pi * np.cumsum(f0 * (1 + .50 * u) * (1 + .03 * np.interp(np.arange(n), np.linspace(0, n, 9), r.normal(0, 1, 9)))) / SR; s = (sum(np.sin(ph * k + k) / k ** .5 for k in range(1, 26)) + r.normal(0, .45, n)) * (.062 + .938 * np.clip(np.sin(2 * np.pi * 56.3 * t), 0, 1) ** .8)
    return peak1(np.tanh(peak1(reson(s, 288, 147) + .7 * reson(s, 1422, 58) + .3 * reson(s, 1907, 116)) * 2)) * adsr(d, .12, d * .3)
def beltchime(f=1174.7, d=.9, tau=.138):
    """Ding. Your passenger is not buckled in."""
    t = T(d); return (np.sin(2 * np.pi * f * t) + .565 * np.sin(4 * np.pi * f * t) + .06 * np.sin(2 * np.pi * 3.01 * f * t) + .59 * np.sin(np.pi * f * t) + .14 * np.sin(2 * np.pi * f * 1.211 * t)) * np.clip(t / .014, 0, 1) * np.exp(-t / tau) * np.clip((d - t) / .08, 0, 1) * .55
def kaching(f=1166.7, seed=512, drawer=.35):
    """An old cash register: the lever, the bell, the drawer."""
    r = np.random.default_rng(seed); n = int(1.1 * SR); x = np.zeros(n)
    def put(y, q, g=1.0): i = int(q * SR); m = min(len(y), n - i); x[i:i + m] += y[:m] * g
    put(filt(r.normal(0, 1, int(.07 * SR)), [500, 3000], 'band') * decay(.07, .016), 0, 1.1); put(knock(300, .08), .012, .73); [put(sum(a * tone(ff * k, .9) * decay(.9, .33 * z, .001) for k, a, z in ((1, 1, 1), (2.76, .55, .45), (5.4, .67, .22), (1.004, .5, 1))), q, .5) for q, ff in ((.039, f), (.051, f * 1.273))]; put(filt(r.normal(0, 1, int(.22 * SR)), [260, 2400], 'band') * adsr(.22, .05, .05) * (.6 + .4 * np.sin(2 * np.pi * 31 * T(.22))), .12, drawer); put(clunk(240, .3), .34, drawer * .7); return peak1(x)
def beltreel(d=.45, seed=332, r0=40.0, r1=95.0):
    """A seat belt comes out of its reel."""
    r = np.random.default_rng(seed); n = int(d * SR); e = np.exp(-(np.cumsum(np.linspace(r0, r1, n)) / SR % 1) * 6); w = r.normal(0, 1, n); return peak1(filt(w * e, [1995, 8837], 'band') + .30 * filt(w, [220, 900], 'band') * (.4 + .6 * e)) * adsr(d, .03, d * .2)
def buckle(seed=509, big=1.0):
    """The tongue goes in, and it holds: two clicks, and the second one has a body."""
    r = np.random.default_rng(seed); n = int(.45 * SR); x = np.zeros(n)
    def put(y, q, g=1.0): i = int(q * SR); m = min(len(y), n - i); x[i:i + m] += y[:m] * g
    put(filt(r.normal(0, 1, int(.03 * SR)), [1200, 5200], 'band') * decay(.03, .006, .0006), 0, .9); put(filt(r.normal(0, 1, int(.09 * SR)), [420, 2600], 'band') * decay(.09, .016, .0006), .046, 1.9); put(filt(r.normal(0, 1, int(.02 * SR)), [2600, 9000], 'band') * decay(.02, .003, .0004), .046, .9); put(tone(196, .12, (1, .5, .25)) * decay(.12, .022, .0008), .046, .9 * big); put(sweep(150, 70, .12) * decay(.12, .035), .046, .9 * big); put(sum(tone(q, .2) * decay(.2, .03, .001) for q in (2077, 2965)), .047, .14); return peak1(x)
def drain(d=1.0, f0=380.0, f1=110.0, seed=759):
    """The plug is out."""
    r = np.random.default_rng(seed); n = int(d * SR); x = np.zeros(n); q = 0.0; k_ = int(d * 22) + 3
    while q < d - .10: u = q / d; L_ = r.uniform(.07, .13); f = (f0 + (f1 - f0) * u) * r.uniform(.85, 1.2); y = sweep(f, f * r.uniform(1.5, 2.3), L_, .8) * adsr(L_, .006, L_ * .7); i = int(q * SR); m = min(len(y), n - i); x[i:i + m] += y[:m] * r.uniform(.5, 1); q += r.uniform(.6, 1.4) / (9.4 * (1 + .8 * u))
    w = r.normal(0, 1, n); e = np.interp(np.arange(n), np.linspace(0, n, k_), r.uniform(0, 1, k_)) ** 2; s = peak1(reson(w * e, 420, 345) + .6 * reson(w * e, 900, 690)); return peak1(x + .39 * filt(w, [300, 2600], 'band') * e + 1.5 * s * np.linspace(.2, 1, n)) * adsr(d, .02, .12)
def wiping(d, t0=0.0, per=1.10, seed=2, old=.14, thud=.55):
    """The wipers of an old car from second t0 of the film on, in step with their picture: a swish that is as fast as the arm, a tired squeak on the way back, a soft thud where they turn. They are the drummer."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR + t0; ph = (t % per) / per; v = np.abs(np.sin(2 * np.pi * ph)); back = ph >= .5; w = filt(r.normal(0, 1, n), [595, 6500], 'band'); x = w * v ** 1.4 * np.where(back, .78, 1) * .30; j = filt(r.normal(0, 1, n), 30); s = np.tanh(np.sin(2 * np.pi * np.cumsum(690 * (1 + .10 * v + .02 * j / j.std())) / SR) * 2.2) * v ** 4 * np.where(back, 1, .3) * old; x += filt(s, [400, 4000], 'band'); k = int(np.ceil(t0 / (per / 2) - 1e-6))
    while k * per / 2 < t0 + d - .12: i = int((k * per / 2 - t0) * SR); y = sweep(150, 74, .10) * decay(.10, .028); y[:int(.03 * SR)] += filt(r.normal(0, 1, int(.03 * SR)), [700, 2600], 'band') * decay(.03, .005) * .8; x[i:i + len(y)] += y[:len(x) - i] * thud * (1 if k % 2 == 0 else .75); k += 1
    p = -.45 * np.cos(2 * np.pi * ph); return np.stack([x * (1 - np.clip(p, 0, 1)), x * (1 + np.clip(p, -1, 0))], 1)
def projector(d=1.6, rate=16.0, seed=27):
    """A film projector at the back of the classroom."""
    r = np.random.default_rng(seed); n = int(d * SR); x = np.zeros(n); q, i_ = 0.0, 0
    while q < d - .04: y = filt(r.normal(0, 1, int(.03 * SR)), [1804, 8315], 'band') * decay(.03, .0033, .0008) * (1 if i_ % 2 == 0 else .68) * r.uniform(.8, 1.1); i = int(q * SR); m = min(len(y), n - i); x[i:i + m] += y[:m]; q += .5 / rate; i_ += 1
    return peak1(x + .05 * filt(tone(120, d, (1, .6, .4, .3)), 700) + .06 * filt(r.normal(0, 1, n), [400, 4000], 'band')) * adsr(d, .02, .05)
def wetskid(d=1.0, seed=295):
    """Somebody has seen it just in time."""
    r = np.random.default_rng(seed); n = int(d * SR); j = filt(r.normal(0, 1, n), 24); ph = 2 * np.pi * np.cumsum(np.linspace(1214, 813, n) * (1 + .0616 * j / j.std())) / SR; g = .5 + .5 * np.clip(filt(r.normal(0, 1, n), 18) * 14, 0, 1); w = filt(r.normal(0, 1, n), [1114, 3382], 'band'); return peak1(1.62 * np.tanh((np.sin(ph) + .313 * np.sin(2.02 * ph) + .4 * np.sin(3.1 * ph)) * 1.6) * g + .46 * w / w.std()) * adsr(d, .04, d * .35)
def blinker(d, gap=.3667, g=1.0):
    """Tick, tock: the turn signal."""
    x = np.zeros(int((d + .1) * SR)); [x.__setitem__(slice(int(i * gap * SR), int(i * gap * SR) + int(.07 * SR)), (knock(1500 if i % 2 == 0 else 1120, .07) * .6 + np.pad(click(2600 if i % 2 == 0 else 1900), (0, int(.07 * SR) - int(.03 * SR)))) * g) for i in range(int(d / gap) + 1)]; return x
def carspeaker(x): return np.tanh((filt(filt(x, [230, 4600], 'band'), 700, 'low', 1) * .5 + filt(x, [230, 4600], 'band')) * 1.5) / 1.5      # a voice that seems to come out of the dashboard
def epiano(f, d=1.6, tau=.95):
    """An electric piano late at night: nearly a pure note, with a little glass in it."""
    t = T(d); return np.tanh((np.sin(2 * np.pi * f * t + .184 * np.exp(-t / .33) * np.sin(2 * np.pi * f * t)) + .469 * np.sin(4 * np.pi * f * t) * np.exp(-t / (tau * .5)) + .06 * np.exp(-t / .105) * np.sin(2 * np.pi * min(f * 6, 9000) * t)) * .506) / .506 * np.exp(-t / tau) * np.clip(t / .003, 0, 1) * np.clip((d - t) / .06, 0, 1) * .7
def humming(notes, beat=.275, up=1.0, seed=77):
    """Somebody hums with closed lips and thinks nobody hears it. Built from scratch, because a voice model that says "hmm" on every note (hummed()) is heard as talking; these settings, from a search, are heard as humming. notes: (frequency, beats), 0 is a breath. Best between 170 and 260 Hz."""
    r = np.random.default_rng(seed); D = sum(b for _, b in notes) * beat; n = int((D + .3) * SR); f = np.zeros(n); e = np.zeros(n); t = 0.0; last = next(q for q, _ in notes if q)
    for q, b in notes:
        i, j = int(t * SR), int((t + b * beat) * SR); k = np.arange(j - i) / SR
        if q: last = q; e[i:j] = np.minimum(1, .38 + .62 * k / .048) * np.minimum(1, .38 + .62 * (b * beat - k) / .05)
        f[i:j] = last * up; t += b * beat
    f[int(t * SR):] = last * up; T_ = np.arange(n) / SR; j_ = filt(r.normal(0, 1, n), 20); s_ = filt(r.normal(0, 1, n), 12); f = np.exp(smooth(np.log(f), .0395)) * (1 + .0154 * np.sin(2 * np.pi * 6.9 * T_ + r.uniform(0, 6)) * np.clip(T_ / .4, 0, 1)) * (1 + .0067 * j_ / j_.std()); e = smooth(e, .02) * (1 + .11 * s_ / s_.std()); ph = 2 * np.pi * np.cumsum(f) / SR; s = sum(np.sin(ph * k + .3 * k) / k ** 3.65 for k in range(1, int(min(28, 6000 / f.max())) + 1)) + .09 * r.normal(0, 1, n); u = lambda q: q / q.std()
    y = u(reson(s, 439.5, 193)) + .30 * u(reson(s, 1099, 170)) + .51 * u(reson(s, 3285, 198)) + .385 * u(s); return peak1(y * e * np.clip((D + .1 - T_) / .18, 0, 1))
_Bb, _A, _G, _F, _Fs, _Eb, _D, _C = 466.2, 440.0, 392.0, 349.2, 370.0, 311.1, 293.7, 261.6
TURN = ((_Bb, 0, 2), (_A, 2, 1), (_G, 3, 3), (_G, 8, 2), (_F, 10, 1), (_Eb, 11, 3), (_D, 14, 1), (_Eb, 15, 1), (_Eb, 16, 2), (_D, 18, 1), (_C, 19, 3), (_Fs, 24, 2), (_A, 26, 1), (_D * 2, 27, 4),
        (_D * 2, 32, 2), (_C * 2, 34, 1), (_Bb, 35, 3), (_A, 38, 1), (_Bb, 39, 1), (_C * 2, 40, 2), (_Bb, 42, 1), (_G, 43, 3), (_Eb * 2, 48, 2), (_D * 2, 50, 1), (_C * 2, 51, 3), (_Bb, 56, 2), (_A, 58, 1), (_Fs, 59, 1), (_G, 60, 4))      # our own: a long, a short, a long, the way one says "turn around"; (note, eighth, eighths), G minor, eight bars of eight
TURNC = ((98.0, (_G / 2, _Bb / 2, _D)), (77.8, (_G / 2, _Bb / 2, _D)), (65.4, (_G / 2, _Bb / 2, _Eb)), (73.4, (_Fs / 2, _A / 2, _C)), (98.0, (_Bb / 2, _D, _G)), (77.8, (_G / 2, _Bb / 2, _Eb)), (65.4, (_G / 2, _C, _Eb)), (73.4, (_Fs / 2, _A / 2, _D)))
TURNJ = ((_D * 2, 0, 2), (_C * 2, 2, 1), (_Bb, 3, 3), (_C * 2, 8, 2), (_D * 2, 10, 1), (_F * 2, 11, 4), (_G * 2, 16, 2), (_F * 2, 18, 1), (_D * 2, 19, 3), (_C * 2, 24, 2), (_D * 2, 26, 1), (_Bb, 27, 4))      # the same at sunrise: B flat major
TURNJC = ((58.3, (_Bb / 2, _D, _F)), (87.3, (_A / 2, _C, _F)), (77.8, (_G / 2, _Bb / 2, _Eb)), (87.3, (_A / 2, _C, _Eb)))
def turntune(k0=0, k1=64, eighth=.275, lead='ep', low=1.0, comp=1.0, tap=1.0, major=False, shift=1.0):
    """The tune of a car that knows the way, from eighth k0 to k1. Its beat is the wiper (one eighth is a quarter of a wipe), its top note is the chime of the seat belt light. lead: ep, mbox, flute, reed or None. tap: a thumb on the steering wheel."""
    x = np.zeros((int(((k1 - k0) * eighth + 2.0) * SR), 2)); mel, ch = (TURNJ, TURNJC) if major else (TURN, TURNC); N = 32 if major else 64; trem = lambda y, q: np.stack([y * (1 + .28 * np.sin(2 * np.pi * 4.6 * (T(len(y) / SR)[:len(y)] + q))), y * (1 - .28 * np.sin(2 * np.pi * 4.6 * (T(len(y) / SR)[:len(y)] + q)))], 1)
    def put(y, k, g=1.0, pan=0.0):
        i = int((k - k0) * eighth * SR); y = np.stack([y, y], 1) if y.ndim == 1 else y; m = min(len(y), len(x) - i)
        if m > 0 and i >= 0: x[i:i + m] += y[:m] * g * np.array([min(1, 1 - pan), min(1, 1 + pan)])
    for c in range(k0 // N, -(-k1 // N)):
        for f, p, n in mel:
            if lead and k0 <= c * N + p < k1: d = n * eighth; put(trem({'ep': lambda: epiano(f * shift, d + .9, .55 + .3 * d), 'mbox': lambda: mbox(f * 2 * shift, 1.2) * .5, 'flute': lambda: flute(f * shift, d * .95) * .45, 'reed': lambda: reed(f * shift, d * .92) * .6}[lead](), p * eighth), c * N + p, .55, .10)
    for b in range(k0 // 8, -(-k1 // 8)):
        r_, hs = ch[b % len(ch)]
        for h, w, f in ((0, 1.0, r_), (3, .55, r_), (4, .80, r_ * 1.5), (7, .45, r_ * 2)):
            if low and k0 <= b * 8 + h < k1: put(upright(f * shift, .55), b * 8 + h, .62 * w * low, -.05)
        for h, w in ((0, 1.0), (5, .55)):
            if comp and k0 <= b * 8 + h < k1: [put(trem(epiano(f * shift, 1.5, .6), (b * 8 + h) * eighth), b * 8 + h, .15 * w * comp, -.25) for f in hs]
        for h, w in ((2, .8), (5, .5), (6, 1.0)):
            if tap and k0 <= b * 8 + h < k1: put(under(thump(120), 900) * .5 + np.pad(click(1000) * .35, (0, len(thump(120)) - len(click(1000)))), b * 8 + h, .30 * w * tap, .25)
    return x
def lotjingle(d=2.48, step_=.1375):
    """Two seconds of a commercial that cost forty dollars: tuba, plucked strings, clapping, everybody smiles."""
    x = np.zeros((int((d + 1.2) * SR), 2)); M_ = ((_F, 0), (_Bb, 1), (_D * 2, 2), (_Bb, 3), (_F, 4), (_Eb, 5), (_D, 6), (_Eb, 7), (_F, 8), (_G, 9), (_A, 10), (_Bb, 11), (_C * 2, 12), (_A, 13), (_Bb, 14), (_Bb, 16)); r = np.random.default_rng(4)
    def put(y, k, g=1.0, pan=0.0): i = int(k * step_ * SR); m = min(len(y), len(x) - i); x[i:i + m, 0] += y[:m] * g * min(1, 1 - pan); x[i:i + m, 1] += y[:m] * g * min(1, 1 + pan)
    for f, k in M_: put(string(f * 2, .7, .8, .994, int(f)), k, .34, .25); put(mbox(f * 4, .5), k, .08, -.3)
    for k in range(0, 17, 4): put(tuba((116.5, 87.3)[(k // 4) % 2] / 2, .22), k, .55); [put(string(f, .3, .5, .98, 3), k + 2, .16, -.35) for f in (_D, _F, _Bb)]; put(clap(), k + 2, .30, .3); put(clap() * .7, k + 2.12, .22, -.3)
    return x

# ---------- the fire tower (long 2) ----------
# The settings of the splash and the shore were found by a search with the sound tagger as the judge: "Splash", "Waves, surf", "Water". splashing() and lapping() above were a drum machine to it.
def splat(d=1.3, seed=3, lo=611, hi=1678, t1=.215, t2=.248, drops=37, df=1421, dl=.007, dg=.772, sg=1.777, mod=161, low=.24):
    """A boot goes into the lake: the slap, the spray, and a few dozen drops that fall back."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; w = r.normal(0, 1, n); k = max(4, int(d * mod)); am = np.interp(t, np.linspace(0, d, k), r.uniform(0, 1, k) ** 2)
    x = filt(w, [lo, hi], 'band') * np.exp(-t / t1) * np.clip(t / .004, 0, 1) + sg * filt(r.normal(0, 1, n), [2200, 10000], 'band') * np.clip(t / .03, 0, 1) * np.exp(-t / t2) * (.25 + 1.5 * am) + low * filt(r.normal(0, 1, n), [60, 260], 'band') * np.exp(-t / .06) * 2
    for _ in range(int(drops)):
        q = .05 + r.exponential(.26); L_ = r.uniform(.6, 1.6) * dl; f = df * r.uniform(.5, 2.0); m = int(L_ * 5 * SR); i = int(q * SR)
        if i + m >= n: continue
        u = np.arange(m) / SR; x[i:i + m] += dg * r.uniform(.2, 1) * np.sin(2 * np.pi * f * (u + 3 * u * u)) * np.exp(-u / L_) * np.clip(u / .001, 0, 1)
    x *= np.clip((d - t) / .1, 0, 1); return x / np.abs(x).max()
def lakeshore(d=6.0, seed=5, per=2.99, lo=161, hi=1009, fizz=.362, base=.268, up=.676, down=1.604, peb=.516, fl=3220):
    """Small waves run up on pebbles and pull back."""
    r = np.random.default_rng(seed); n = int(d * SR); out_ = np.zeros((n, 2)); tt = np.arange(n) / SR
    for ch in (0, 1): out_[:, ch] += base * (filt(r.normal(0, 1, n), [200, 900], 'band') + .4 * filt(r.normal(0, 1, n), [1500, 5000], 'band')) * (.7 + .3 * np.sin(tt * .9 + ch))
    t = -r.uniform(0, per)
    while t < d:
        L_ = up + down + r.uniform(.2, .6); g = r.uniform(.55, 1); p = r.uniform(-.5, .5); m = int(L_ * SR); u = np.arange(m) / SR; w = r.normal(0, 1, m); e = np.where(u < up, (u / up) ** 1.6, np.exp(-(u - up) / (down * .45))); y = filt(w, [lo, hi], 'band') * e + fizz * filt(r.normal(0, 1, m), [fl, 9500], 'band') * np.roll(e, int(.12 * SR)) * np.clip(u / .2, 0, 1)
        y += peb * filt(r.normal(0, 1, m) * (r.random(m) > .985), [1200, 5000], 'band') * 6 * np.where(u > up, np.exp(-(u - up) / .5), 0); i = int(t * SR); a, b = max(0, -i), min(m, n - i)
        if b > a: out_[i + a:i + b, 0] += y[a:b] * g * (1 - p); out_[i + a:i + b, 1] += y[a:b] * g * (1 + p)
        t += per * r.uniform(.7, 1.3)
    return out_ / np.abs(out_).max()
def babble(ep, d=6.0, seed=3, n=14, cut=1700, wet=.5):
    """Two hundred people who talk quietly in a big room: real sentences in many voices, on top of each other, so that no word is left."""
    W_ = ('Did you feed the dog before we left?', 'I think I left the kitchen light on.', 'They said maybe Thursday, maybe sooner.', 'Is this your blanket or is it mine?', 'We drove past it twice in the smoke.', 'There is soup on the table by the door.', 'He slept in the car the whole way down.', 'Could you hold this for a second, please?'); V_ = ('am_eric', 'af_bella', 'am_liam', 'af_nicole', 'bm_lewis', 'af_sky', 'bf_emma', 'am_puck'); r = np.random.default_rng(seed); x = np.zeros((int((d + 1.5) * SR), 2))
    for i in range(n):
        y = peak1(spoken(ep, f'bab{i % 8}', W_[i % 8], V_[i % 8], 1.0)); y = resample_poly(y, 100, int(100 * r.uniform(.90, 1.14))); t = r.uniform(-1.2, .8); p = r.uniform(-.9, .9); g = r.uniform(.35, 1)
        while t < d: k = int(max(0, t) * SR); z = y[int(max(0, -t) * SR):]; m = min(len(z), int(d * SR) - k); (x.__setitem__((slice(k, k + m), 0), x[k:k + m, 0] + z[:m] * g * (1 - p)), x.__setitem__((slice(k, k + m), 1), x[k:k + m, 1] + z[:m] * g * (1 + p))) if m > 0 else None; t += len(y) / SR + r.uniform(.4, 1.8)
    y = reverb(filt(x.T, cut).T, 1.6, .45, 2600, wet, 64)[:int(d * SR)]; return y / np.abs(y).max()

# ---------- a basement, a gas van and a warm hill (night 22) ----------
def bassoon(f, d=.2):
    """A small dry bassoon: somebody who walks on tiptoe and thinks nobody hears it."""
    t = T(d); ph = 2 * np.pi * np.cumsum(f * (1 + .004 * np.sin(2 * np.pi * 5.1 * t))) / SR; x = sum(np.sin(ph * k + .3 * k) / k ** .55 for k in range(1, 30) if f * k < 6500); y = reson(x, 460, 120) + .42 * reson(x, 1180, 200) + .10 * reson(x, 2400, 400); y = y / (np.abs(y).max() + 1e-9) + .22 * filt(x, 260) / (np.abs(filt(x, 260)).max() + 1e-9); return np.tanh(y * 1.1) * .62 * adsr(d, .010, min(.05, d * .3))
SNEAK = ((164.8, 0, 1.4), (196.0, 2, .8), (246.9, 3, .8), (233.1, 4, 1.6), (196.0, 6, 1.2), (220.0, 8, 1.4), (185.0, 10, .8), (155.6, 11, .8), (164.8, 12, 2.4), (164.8, 16, 1.4), (196.0, 18, .8), (246.9, 19, .8), (261.6, 20, 1.6), (246.9, 22, 1.2), (185.0, 24, 1.4), (220.0, 26, .8), (155.6, 27, .8), (123.5, 28, 2.6),
         (196.0, 32, 1.4), (246.9, 34, .8), (329.6, 35, .8), (311.1, 36, 1.6), (246.9, 38, 1.2), (261.6, 40, 1.4), (220.0, 42, .8), (185.0, 43, .8), (196.0, 44, 2.4), (220.0, 48, 1.4), (261.6, 50, .8), (246.9, 51, .8), (185.0, 52, 1.6), (155.6, 54, 1.2), (164.8, 56, 2.2), (123.5, 59, .8), (82.4, 60, 2.6))      # our own, eight bars in E minor
SNEAKC = ((82.4, (246.9, 329.6)), (110.0, (220.0, 311.1)), (82.4, (246.9, 392.0)), (61.7, (220.0, 311.1)), (98.0, (246.9, 329.6)), (110.0, (261.6, 329.6)), (61.7, (246.9, 311.1)), (82.4, (246.9, 329.6)))
def sneaktune(k0=0, k1=64, eighth=.205, lead='bsn', low=1.0, comp=1.0, shake_=1.0, shift=1.0, major=False):
    """The tune of Night 22 from eighth k0 to k1: bassoon on tiptoe, plucked strings after the beat, and for once an egg shaker that is there for a reason. lead: bsn, flute, mbox, vib or None. shift: every hour of the night it stands a little higher."""
    x = np.zeros((int(((k1 - k0) * eighth + 1.8) * SR), 2)); up = {196.0: 207.7, 261.6: 277.2, 233.1: 246.9, 392.0: 415.3, 98.0: 103.8} if major else {}
    def put(y, k, g=1.0, pan=0.0):
        i = int((k - k0) * eighth * SR); m = min(len(y), len(x) - i)
        if m > 0 and i >= 0: x[i:i + m, 0] += y[:m] * g * min(1, 1 - pan); x[i:i + m, 1] += y[:m] * g * min(1, 1 + pan)
    for c in range(k0 // 64, -(-k1 // 64)):
        for f, p, n in SNEAK:
            if lead and k0 <= c * 64 + p < k1: f = up.get(f, f) * shift; d = n * eighth * .82; put({'bsn': lambda: bassoon(f, d), 'flute': lambda: flute(f * 4, d + .14) * .32, 'mbox': lambda: mbox(f * 4, 1.1) * .42, 'vib': lambda: vibes(f * 2, .9) * .5}[lead](), c * 64 + p, .60, .08)
    for b in range(k0 // 8, -(-k1 // 8)):
        r_, hs = SNEAKC[b % 8]
        for h, w, m in ((0, 1.0, 1), (4, .85, 1.5)):
            if low and k0 <= b * 8 + h < k1: put(upright(up.get(r_, r_) * m * shift, .42), b * 8 + h, .60 * w * low, -.05)
        for h, w in ((2, .9), (3, .5), (6, 1.0)):
            if comp and k0 <= b * 8 + h < k1: [put(string(up.get(f, f) * shift, .30, .42, .982, 3), b * 8 + h, .17 * w * comp, -.35) for f in hs]
    if shake_: y = shaker((k1 - k0) * eighth, eighth, (1, .30, .62, .34)); x[:len(y)] += y[:, None] * .15 * shake_ * np.array([.7, 1.0])
    return x
def eggcrack(d=.30, seed=4, n=7):
    """A shell gives way: a few dry ticks, closer and closer, and a soft one at the end."""
    r = np.random.default_rng(seed); x = np.zeros(int((d + .12) * SR)); t = 0.0
    for i in range(n): y = stone(r.uniform(900, 2300), .05, seed + i) * r.uniform(.5, 1) + filt(r.normal(0, 1, int(.05 * SR)), [1800, 8000], 'band') * decay(.05, .0035) * .9; k = int(t * SR); m = min(len(y), len(x) - k); x[k:k + m] += y[:m]; t += d / n * r.uniform(.4, 1.5)
    return x / (np.abs(x).max() + 1e-9)
def burrow(d=1.6, seed=528, rate=10.92, lo=803.0, hi=6334.0, soft_=.851, bed=.119, L0=.106, L1=.191):
    """Something in a hurry under the snow. Settings from a search with the sound tagger ("Rub", "Sanding"); short hard bursts were a machine gun to it."""
    r = np.random.default_rng(seed); x = np.zeros(int((d + .3) * SR)); t = 0.0
    while t < d: L_ = r.uniform(L0, L1); m = int(L_ * SR); y = filt(r.normal(0, 1, m), [lo, hi * r.uniform(.7, 1.3)], 'band') * np.sin(np.pi * (np.arange(m) / m) ** soft_) ** 1.5 * r.uniform(.4, 1); k = int(t * SR); m = min(m, len(x) - k); x[k:k + m] += y[:m]; t += r.uniform(.6, 1.4) / rate
    g = r.normal(0, 1, len(x)); g = np.sign(g) * np.maximum(0, np.abs(g) - 2.2); x += filt(g, [lo, 5200], 'band') * bed; return x[:int(d * SR)] * adsr(d, .08, .08)
def bigbaby(d=.886, f=91.8, up=1.077, end=.717, jit=.032, rough=.101, f1a=467.0, f1b=936.8, f2a=704.6, f2b=1789.9, breath=.21, seed=290, tilt=.457, sub=.426, att=.107, wet=.25):
    """The first word of something the size of a house. Found by a search: the tagger hears cattle. A chick's peep made slower and lower was a siren."""
    t = T(d); u = t / d; r = np.random.default_rng(seed); n = len(t); wob = np.interp(np.arange(n), np.linspace(0, n, 18), r.normal(0, 1, 18)); ph = 2 * np.pi * np.cumsum(f * np.interp(u, [0, .45, 1], [1, up, end]) * (1 + jit * wob)) / SR
    src = sum(np.sin(ph * k + .2 * k) / k ** tilt for k in range(1, 28)) * (1 + sub * np.sin(ph * .5)) * (1 + rough * np.sign(np.sin(2 * np.pi * 27 * t)) * .5) + breath * r.normal(0, 1, n); m = np.clip(np.interp(u, [0, .35, .8, 1], [0, 1, 1, .3]), 0, 1)
    A = reson(src, f1a, 110) + .7 * reson(src, f2a, 160) + .2 * reson(src, 2500, 350); B = reson(src, f1b, 130) + .7 * reson(src, f2b, 180) + .25 * reson(src, 2900, 380); y = A * (1 - m) + B * m; y = y / (np.abs(y).max() + 1e-9); return reverb(np.tanh(y * 1.6) * np.clip(t / att, 0, 1) * np.clip((d - t) / (d * .3), 0, 1), 1.2, .32, 3800, wet, 23)
def doorwind(d, seed=8): r = np.random.default_rng(seed); n = int(d * SR); tt = np.arange(n) / SR; w = r.normal(0, 1, n); return (filt(w, [160, 620], 'band') * .27 + filt(w, [620, 1500], 'band') * .085) * (.62 + .38 * np.sin(tt * .9) * np.sin(tt * .37 + 1))

# ---------- a hotel with an elevator that wants him (night 23) ----------
LIFTM = ((740.0, 0, 1.4), (659.3, 1.5, 1.4), (554.4, 3, 2.6), (659.3, 6, .9), (740.0, 7, .9), (659.3, 8, 1.4), (587.3, 9.5, 1.4), (493.9, 11, 3.4), (587.3, 15, .9), (587.3, 16, 1.4), (523.3, 17.5, 1.4), (440.0, 19, 2.6), (523.3, 22, .9), (587.3, 23, .9), (554.4, 24, 2.8), (466.2, 27, .9), (440.0, 28, 3.8),
         (880.0, 32, 2.8), (740.0, 35, .9), (659.3, 36, 2.6), (554.4, 39, .9), (784.0, 40, 2.8), (659.3, 43, .9), (587.3, 44, 2.6), (493.9, 47, .9), (698.5, 48, 2.8), (587.3, 51, .9), (523.3, 52, 2.6), (440.0, 55, .9), (466.2, 56, 2.4), (554.4, 59, .9), (587.3, 60, 1.4), (659.3, 61.5, 2.2))      # our own, eight bars in D; every bar of it falls
LIFTC = ((73.4, (277.2, 329.6, 370.0)), (65.4, (246.9, 293.7, 329.6)), (58.3, (220.0, 261.6, 293.7)), (55.0, (196.0, 233.1, 277.2)))      # and so does the bass: D, C, B flat, A
def rim(): return click(1750) * .9 + knock(820, .05)[:int(.03 * SR)] * .7      # a stick across the rim of a drum
def bossa(k0=0, k1=64, eighth=.19, lead='flute', low=1.0, comp=1.0, shake_=1.0, shift=1.0):
    """What the elevator plays, from eighth k0 to k1: a bossa nova that only ever goes down. lead: flute, vib, mbox, ep or None. shift: a half step lower on every floor."""
    x = np.zeros((int(((k1 - k0) * eighth + 2.0) * SR), 2))
    def put(y, k, g=1.0, pan=0.0):
        i = int((k - k0) * eighth * SR); m = min(len(y), len(x) - i)
        if m > 0 and i >= 0: x[i:i + m, 0] += y[:m] * g * min(1, 1 - pan); x[i:i + m, 1] += y[:m] * g * min(1, 1 + pan)
    for c in range(k0 // 64, -(-k1 // 64)):
        for f, p, n in LIFTM:
            if lead and k0 <= c * 64 + p < k1: d = n * eighth; put({'flute': lambda: flute(f * shift, d + .10) * .46, 'vib': lambda: vibes(f * shift, 1.2) * .6, 'mbox': lambda: mbox(f * shift * 2, 1.2) * .5, 'ep': lambda: epiano(f * shift, d + .5, .5) * .8}[lead](), c * 64 + p, .56, .10); (put(vibes(f * shift, .9), c * 64 + p, .13, -.2) if lead == 'flute' else None)
    for b in range(k0 // 8, -(-k1 // 8)):
        r_, hs = LIFTC[b % 4]
        for h, w, m in ((0, 1.0, 1), (3, .50, 1.5), (4, .85, 1.5), (7, .45, 1)):
            if low and k0 <= b * 8 + h < k1: put(upright((LIFTC[(b + 1) % 4][0] if h == 7 else r_) * m * shift, .55), b * 8 + h, .66 * w * low, -.05)
        for h, w in (((0, 1.0), (3, .8), (6, .9)) if b % 2 == 0 else ((2, .9), (5, 1.0))):
            if k0 <= b * 8 + h < k1: ([put(epiano(f * shift, .62, .30), b * 8 + h, .15 * w * comp, -.28) for f in hs] if comp else None); (put(rim(), b * 8 + h, .13 * w * shake_, .30) if shake_ else None)
    if shake_: y = shaker((k1 - k0) * eighth, eighth, (1, .34, .60, .34)); x[:len(y)] += y[:, None] * .11 * shake_ * np.array([1.0, .7])
    return x
def liftding(n=2, shift=1.0, gap=.27, wet=.28):
    """The bell of the elevator: once is up, twice is down."""
    x = np.zeros(int((gap * n + 1.2) * SR))
    for i in range(n): y = ding((1174.7, 932.3)[i % 2] * shift); k = int(i * gap * SR); m = min(len(y), len(x) - k); x[k:k + m] += y[:m] * (1, .9)[i % 2]
    return reverb(x, 1.8, .42, 5200, wet, 61)
def hotelalarm(d):
    """The low alarm of a hotel: three beeps at 520 hertz and a pause."""
    x = np.zeros(int(d * SR)); y = tone(520, .5, (1, 0, .30, 0, .14)) * adsr(.5, .012, .04); t = 0.0
    while t < d: [x.__setitem__(slice(int((t + i) * SR), int((t + i) * SR) + len(y)), y) for i in range(3) if int((t + i) * SR) + len(y) < len(x)]; t += 4.0
    return reverb(x, 1.6, .4, 2600, .35, 62)
def liftdoor(d=.34, bump=1.0): y = slide(d); z = under(thump(104), 900); x = np.zeros(int((d + .26) * SR)); x[:len(y)] += y; k = int((d - .02) * SR); m = min(len(z), len(x) - k); x[k:k + m] += z[:m] * bump; return x      # two brass doors, and the soft bump at the end
def footfall(r, low=1.0, t1=.0215, t2=.0122):
    """One shoe on a stair: the heel, then the sole. Settings from a search with the sound tagger; thumps alone are a drum to it."""
    x = np.zeros(int(.22 * SR)); m = int(.12 * SR); a = np.arange(m) / SR
    for k, (g, lo, hi, tau) in enumerate(((1.0, 202 * low, 923 * low, t1), (.776, 1286 * low, 3768 * low, t2))): y = filt(r.normal(0, 1, m), [lo * r.uniform(.85, 1.15), hi * r.uniform(.85, 1.15)], 'band') * np.exp(-a / tau) * np.clip(a / .005, 0, 1); y /= np.abs(y).max() + 1e-9; i = int(k * .071 * r.uniform(.8, 1.2) * SR); n = min(m, len(x) - i); x[i:i + n] += y[:n] * g * r.uniform(.8, 1)
    b = sweep(234 * low, 156 * low, .10) * decay(.10, .022); x[:len(b)] += b * .135; return x
def footsteps(d, rate=3.6, seed=1, jit=.10, low=1.0, wet=.22, many=1):
    """Shoes in a stairwell, rate a second. many: that many people, low: heavier boots."""
    x = np.zeros(int((d + .4) * SR))
    for w in range(many):
        r = np.random.default_rng(seed + 17 * w); t = .02 + (r.uniform(0, 1 / rate) if w else 0)
        while t < d: y = footfall(r, low * r.uniform(.94, 1.06)); k = int(t * SR); n = min(len(y), len(x) - k); x[k:k + n] += y[:n] * r.uniform(.7, 1); t += r.uniform(1 - jit, 1 + jit) / rate
    return reverb(x / (np.abs(x).max() + 1e-9), 1.4, .32, 4660, wet, 65)
def pushbar(): a, b = clank(420, .5), knock(170, .2); x = np.zeros((max(len(a), int(.09 * SR) + len(b)), 2)); x[:len(a)] += a * .5; k = int(.09 * SR); x[k:k + len(b)] += b[:, None]; return x      # the bar of an emergency exit

# ---------- a beach where somebody waves back (night 24) ----------
def surfbed(d, seed=24, per=5.2, near=1.0, lo=90, hi=1500, hiss=.55, up=1.5, down=1.9, base=.30, rum=.8, fl=1900, fh=9000):
    """Real surf: every few seconds a wave stands up (a low rumble that grows), falls over (a broad crash) and runs up the sand (hiss that thins out)."""
    r = np.random.default_rng(seed); n = int(d * SR); out_ = np.zeros((n, 2)); tt = np.arange(n) / SR
    for ch in (0, 1): out_[:, ch] += base * (filt(r.normal(0, 1, n), [120, 1100], 'band') + .25 * filt(r.normal(0, 1, n), [1500, 6000], 'band')) * (.75 + .25 * np.sin(tt * .7 + ch))
    t = -r.uniform(0, per)
    while t < d:
        L_ = up + down + 1.2; m = int(L_ * SR); u = np.arange(m) / SR; g = r.uniform(.6, 1.0); pan = r.uniform(-.5, .5)
        e1 = np.where(u < up, (u / up) ** 2.2, np.exp(-(u - up) / (down * .45))); e2 = np.where(u < up * .92, (u / up) ** 5 * .6, np.exp(-np.maximum(0, u - up * .92) / (down * .62))) * np.clip((L_ - u) / .8, 0, 1)
        for ch in (0, 1):
            w = r.normal(0, 1, m); x = rum * filt(w, [lo, 420], 'band') * e1 * 1.3 + filt(w, [300, hi], 'band') * e1 + hiss * filt(r.normal(0, 1, m), [fl, fh], 'band') * e2; x *= g * (1 - pan if ch == 0 else 1 + pan); i = int(t * SR); a = max(0, -i); k = min(m, n - i)
            if k > a: out_[i + a:i + k, ch] += x[a:k]
        t += per * r.uniform(.75, 1.25)
    if near < 1: out_ = np.stack([filt(out_[:, c], 700 + 5000 * near) for c in (0, 1)], 1)
    return out_ / (np.abs(out_).max() + 1e-9)
def steel(notes, vib=5.24, depth=.0075, glide=.16, bright=.72, damp=.9984, tail=.9, seed=1, drive=1.5, body=(720, 2960)):
    """A Hawaiian steel guitar. notes: (frequency, seconds) or (frequency, seconds, from); 0 is a rest. A real plucked string, whose pitch is then bent like with a steel bar."""
    D = sum(q[1] for q in notes) + tail; n = int(D * SR); out_ = np.zeros(n); t = 0.0; last = None; N_ = list(notes)
    for i, q in enumerate(N_):
        f, b = q[0], q[1]; fr = q[2] if len(q) > 2 else last
        if f:
            L_ = b + (tail if i == len(N_) - 1 else .05); m = int(L_ * SR); k = np.arange(m) / SR; fr = fr or f * .94; g = np.clip(k / glide, 0, 1); g = g * g * (3 - 2 * g); fq = fr * (f / fr) ** g * (1 + depth * np.sin(2 * np.pi * vib * k) * np.clip((k - .12) / .25, 0, 1)); base = f; x0 = string(base, L_ * 1.35 + .2, bright, damp, seed + i); pos = np.cumsum(fq / base); y = np.interp(pos, np.arange(len(x0)), x0)
            y = np.tanh(y * (1 + drive)) / np.tanh(1 + drive); y = y + .4 * reson(y, body[0], 200) + .25 * reson(y, body[1], 300); y *= np.clip((L_ - k) / (.05 if i < len(N_) - 1 else tail * .8), 0, 1); j = int(t * SR); m = min(m, n - j); out_[j:j + m] += y[:m] / np.abs(y).max(); last = f
        t += b
    return out_ / (np.abs(out_).max() + 1e-9)
def uke(f, d=.9, seed=1):
    """One nylon string of a ukulele: short, round, with the little box behind it."""
    y = string(f, d, .28, .985, seed); y = y + .55 * reson(y, 310, 90) + .35 * reson(y, 560, 140); y = filt(y, 5200); return y / np.abs(y).max() * np.exp(-T(d)[:len(y)] / .34)
def strum(chord, d=.9, down=True, gap=.016, seed=1):
    x = np.zeros(int((d + gap * 4 + .05) * SR)); Q = chord if down else chord[::-1]
    for i, f in enumerate(Q): y = uke(f, d, seed + i); k = int(i * gap * SR); x[k:k + len(y)] += y * (1 - .10 * i)
    return x / np.abs(x).max()
def yoohoo(up=1.0, d=.30, tail=.7, wet=.32, far=0.0, seed=1):
    """Two notes that everybody knows from across the street, on a steel guitar: somebody out there says hello."""
    y = steel([(784.0 * up, d, 720.0 * up), (659.3 * up, d * 1.2)], tail=tail, seed=seed); y = under(y, 1500) * .8 if far > .5 else y; return reverb(y, 1.6, .45, 4600, wet + .3 * far, 71)
UKE = {'C': (392.0, 261.6, 329.6, 523.3), 'F': (440.0, 261.6, 349.2, 440.0), 'G7': (392.0, 293.7, 349.2, 493.9), 'Am': (440.0, 261.6, 329.6, 440.0), 'Dm': (440.0, 293.7, 349.2, 440.0), 'E7': (415.3, 293.7, 329.6, 493.9)}
UKEB = {'C': (65.4, 98.0), 'F': (87.3, 65.4), 'G7': (98.0, 73.4), 'Am': (110.0, 82.4), 'Dm': (73.4, 110.0), 'E7': (82.4, 61.7)}
BEACHN = (('Am', 'Dm', 'Am', 'E7', 'Am', 'F', 'E7', 'Am'), ((440.0, 0, 1.5), (523.3, 1.5, 1.5), (659.3, 3, 3), (587.3, 6, 1), (523.3, 7, 1), (587.3, 8, 3), (440.0, 11, 1), (698.5, 12, 2), (659.3, 14, 1), (587.3, 15, 1), (523.3, 16, 1.5), (493.9, 17.5, 1.5), (440.0, 19, 3), (329.6, 22, 1), (440.0, 23, 1), (493.9, 24, 3), (587.3, 27, 1), (415.3, 28, 3),
          (440.0, 32, 1.5), (523.3, 33.5, 1.5), (659.3, 35, 2), (784.0, 37, 1), (880.0, 38, 2), (880.0, 40, 1), (784.0, 41, 1), (698.5, 42, 2), (523.3, 44, 2), (698.5, 46, 2), (659.3, 48, 2), (587.3, 50, 1), (523.3, 51, 1), (493.9, 52, 2), (329.6, 54, 1), (415.3, 55, 1), (440.0, 56, 5)))      # our own, eight bars: by night in A minor
BEACHD = (('C', 'F', 'C', 'G7', 'C', 'F', 'G7', 'C'), ((523.3, 0, 1.5), (659.3, 1.5, 1.5), (784.0, 3, 3), (698.5, 6, 1), (659.3, 7, 1), (880.0, 8, 3), (698.5, 11, 1), (880.0, 12, 2), (784.0, 14, 1), (698.5, 15, 1), (659.3, 16, 1.5), (587.3, 17.5, 1.5), (523.3, 19, 3), (392.0, 22, 1), (523.3, 23, 1), (587.3, 24, 3), (698.5, 27, 1), (493.9, 28, 3),
          (523.3, 32, 1.5), (659.3, 33.5, 1.5), (784.0, 35, 2), (880.0, 37, 1), (1046.5, 38, 2), (1046.5, 40, 1), (880.0, 41, 1), (698.5, 42, 2), (659.3, 44, 2), (698.5, 46, 2), (784.0, 48, 2), (698.5, 50, 1), (659.3, 51, 1), (587.3, 52, 2), (392.0, 54, 1), (493.9, 55, 1), (523.3, 56, 5)))      # and the same way of walking in C, once the sun is up
def beachtune(k0=0, k1=64, eighth=.195, major=False, lead='steel', low=1.0, comp=1.0, beat=0.0, shift=1.0):
    """From eighth k0 to k1. lead: steel, surf (picked twice as fast, on a wet electric guitar), uke, whistle or None. beat: drums for a match on the beach."""
    ch, mel = BEACHD if major else BEACHN; x = np.zeros((int(((k1 - k0) * eighth + 2.0) * SR), 2))
    def put(y, k, g=1.0, pan=0.0):
        i = int((k - k0) * eighth * SR); m = min(len(y), len(x) - i)
        if m > 0 and i >= 0: (x.__setitem__(slice(i, i + m), x[i:i + m] + y[:m] * g) if y.ndim == 2 else (x.__setitem__((slice(i, i + m), 0), x[i:i + m, 0] + y[:m] * g * min(1, 1 - pan)), x.__setitem__((slice(i, i + m), 1), x[i:i + m, 1] + y[:m] * g * min(1, 1 + pan))))
    for c in range(k0 // 64, -(-k1 // 64)):
        prev = None
        for f, p, n in mel:
            if lead and k0 <= c * 64 + p < k1:
                d = n * eighth
                if lead == 'steel': put(steel([(f * shift, d, (prev or f * .94) * shift)], tail=.35, glide=min(.14, d * .4)), c * 64 + p, .62, .12)
                elif lead == 'surf': [put(np.tanh(string(f * shift, eighth * .8, .8, .995, 5 + j) * 1.8) * (1 if j % 2 == 0 else .62), c * 64 + p + j * .5, .34, .12) for j in range(int(n * 2))]
                elif lead == 'uke': put(uke(f * shift, max(.5, d)), c * 64 + p, .62, .12)
                else: put(globals()['whistle'](f * shift, d, 3), c * 64 + p, .20, .12)
            prev = f
    for b in range(k0 // 8, -(-k1 // 8)):
        h = ch[b % 8]; B_ = UKEB[h]
        for q, i, w in ((0, 0, 1.0), (3, 0, .5), (4, 1, .85), (7, 0, .45)) if not beat else ((0, 0, 1.0), (2, 0, .7), (4, 1, .95), (6, 1, .7)):
            if low and k0 <= b * 8 + q < k1: put(upright(B_[i] * shift, .5), b * 8 + q, .62 * w * low, -.05)
        for q, dn, w in ((0, 1, .9), (2, 1, .8), (3, 0, .6), (5, 0, .75), (6, 1, .85), (7, 0, .55)):
            if comp and k0 <= b * 8 + q < k1: put(strum([f * shift for f in UKE[h]], .55, bool(dn), .010, b), b * 8 + q, .30 * w * comp, -.25)
        if beat:
            for q, w in ((0, 1.0), (4, .9), (5, .6)): put(thump(66), b * 8 + q, .55 * w * beat) if k0 <= b * 8 + q < k1 else None
            for q, w in ((2, 1.0), (6, .9), (7, .55)): put(filt(white(.16), [900, 7000], 'band') * decay(.16, .045) + tone(210, .16) * decay(.16, .03) * .5, b * 8 + q, .22 * w * beat, .1) if k0 <= b * 8 + q < k1 else None
    if beat: y = shaker((k1 - k0) * eighth, eighth, (1, .5, .8, .5)); x[:len(y)] += y[:, None] * .12 * beat * np.array([1.0, .7])
    return x
def slosh(d=.9, seed=3, big=1.0):
    """Water in something, looking for a way over the edge."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; w = r.normal(0, 1, n); e = (np.sin(2 * np.pi * (2.3 / big) * t) ** 2) * np.exp(-t / (d * .55)); x = filt(w, [260, 1500], 'band') * e + .35 * filt(w, [1500, 5200], 'band') * e ** 2; y = bubbling(d, int(14 * big), 220 / big, 760 / big, seed); return np.stack([x, np.roll(x, 200)], 1) * .8 + y * .6
def incoming_(d=1.0, f0=1500.0, f1=420.0): t = T(d); u = t / d; fr = f0 * (f1 / f0) ** (u ** 1.3) * (1 + .012 * np.sin(2 * np.pi * 9 * t)); ph = 2 * np.pi * np.cumsum(fr) / SR; return (np.sin(ph) + .2 * np.sin(2 * ph)) * np.clip(u / .25, 0, 1) * (.25 + .75 * u) * np.clip((d - t) / .03, 0, 1)      # something falls out of the sky and takes its time
def tweet(d=.70):
    """A lifeguard's whistle: a short one and a long one. (One long note alone was a cricket to the tagger.)"""
    k = dict(f=3084.0, trill=44.4, seed=39, breath=.109, glide=.249, fm=.0255, two=.144); return reverb(np.concatenate([peawhistle(.18, **k), np.zeros(int(.05 * SR)), peawhistle(d, **k)]), 1.0, .3, 7000, .16, 12)
def gull24(n=4, seed=41, f=1455.0):
    """A sea bird that the sound tagger takes for a bird (it called the older gull() a siren)."""
    q = []; r = np.random.default_rng(seed)
    for i in range(n): d = r.uniform(.123, .155); t = T(d) / d; fr = f * (1 + .392 * np.sin(np.pi * np.clip(t * 1.3, 0, 1)) - .011 * t) * r.uniform(.94, 1.06) * (1 + .036 * np.sin(2 * np.pi * 38 * T(d))); ph = 2 * np.pi * np.cumsum(fr) / SR; y = np.tanh(sum(np.sin(ph * m) / m ** 1.245 for m in range(1, 9)) * 1.63) + .128 * r.normal(0, 1, len(t)); y = reson(y, 1850, 450) + .104 * reson(y, 2747, 630) + .15 * y; q += [y / np.abs(y).max() * adsr(d, .02, .08) * (1 - .12 * i), np.zeros(int(r.uniform(.6, 1.4) * .131 * SR))]
    return reverb(filt(np.concatenate(q), [770, 4260], 'band'), 1.4, .4, 5200, .316, 17)

# ---------- a tornado night (night 25) ----------
LULL = ((587.3, 2), (440.0, 1), (523.3, 2), (440.0, 1), (466.2, 1), (440.0, 1), (392.0, 1), (440.0, 3), (587.3, 2), (440.0, 1), (523.3, 2), (349.2, 1), (392.0, 1), (349.2, 1), (329.6, 1), (293.7, 3))      # our own: a slow lullaby in three, D minor
LULLB = ((73.4, 174.6, 220.0), (87.3, 174.6, 261.6), (98.0, 196.0, 233.1), (110.0, 220.0, 277.2), (73.4, 174.6, 220.0), (87.3, 174.6, 261.6), (110.0, 196.0, 277.2), (73.4, 174.6, 220.0))
def _maj(f): return f * 1.05946 if min(abs(f / q - 1) for q in (174.6, 349.2, 523.3, 261.6, 466.2, 233.1)) < .004 else f      # the same tune in D major, for the morning
def lull25(beat=.36, k0=0, k1=16, voice='mbox', major=False, shift=1.0, comp=0.0, ring=1.8):
    """The lullaby, from note k0 to note k1. voice: mbox, glass, epiano, vibes. comp: how loud the left hand is."""
    N = LULL[k0:k1]; p0 = sum(b for _, b in LULL[:k0]); d = sum(b for _, b in N) * beat; x = np.zeros(int((d + ring + .2) * SR)); up = (lambda f: _maj(f)) if major else (lambda f: f)
    def put(y, t, g): k = int(t * SR); m = min(len(y), len(x) - k); x[k:k + max(0, m)] += y[:max(0, m)] * g
    t = 0.0
    for f, b in N: f = up(f) * shift; put({'mbox': lambda: mbox(f * 2, ring), 'glass': lambda: glass(f, ring), 'epiano': lambda: epiano(f, ring), 'vibes': lambda: vibes(f, ring)}[voice](), t, 1); t += b * beat
    if comp:
        for q in range(int(p0), int(p0 + d / beat + .01)):
            lo, a, c_ = LULLB[(q // 3) % 8]; tt = (q - p0) * beat
            if tt >= 0: (put(pluck(up(lo) * 2 * shift, .8, 900), tt, .8 * comp) if q % 3 == 0 else [put(mbox(up(v) * 2 * shift, .8), tt, .22 * comp) for v in (a, c_)])
    return x
def windsing25(notes, bw=15.0, glide=.16, seed=1, air=.35):
    """Wind that howls a tune. notes: (frequency, seconds). A narrow band of noise that slides from note to note."""
    d = sum(b for _, b in notes); n = int(d * SR); r = np.random.default_rng(seed); f = np.concatenate([np.full(int(b * SR) + 1, float(q)) for q, b in notes])[:n]; f = np.resize(f, n) if len(f) < n else f; k = max(1, int(glide * SR)); ff = np.exp(smooth(np.log(f), glide / 2)) * (1 + .010 * np.sin(2 * np.pi * .9 * np.arange(n) / SR + seed)); ph = 2 * np.pi * np.cumsum(ff) / SR
    a, b = filt(r.normal(0, 1, n), bw), filt(r.normal(0, 1, n), bw); y = a * np.cos(ph) + b * np.sin(ph); a, b = filt(r.normal(0, 1, n), bw * 1.6), filt(r.normal(0, 1, n), bw * 1.6); y = y / y.std() + .30 * (lambda z: z / z.std())(a * np.cos(2 * ph) + b * np.sin(2 * ph)); w = filt(r.normal(0, 1, n), [260, 1500], 'band'); y = y + air * w / w.std(); return y / 6 * np.clip(np.arange(n) / SR / .12, 0, 1) * np.clip((n - np.arange(n)) / SR / .20, 0, 1)
def hum25(notes, beat=.42, seed=1, size=1.0, breath=.05):
    """Somebody very large hums with closed lips. notes: (frequency, beats); a pair of frequencies slides from the first to the second."""
    out = np.zeros(int((sum(b for _, b in notes) * beat + 1.4) * SR)); t0 = 0.0; r = np.random.default_rng(seed)
    for q, b in notes:
        d = b * beat * .97 + .10; t = T(d); f0, f1 = q if isinstance(q, tuple) else (q, q); fr = np.interp(t, [0, d * .35, d * .85], [f0, f0, f1]) * (1 - .05 * np.exp(-t / .05)) * (1 + .009 * np.sin(2 * np.pi * 4.4 * t + seed) * np.clip(t / .3, 0, 1)); ph = 2 * np.pi * np.cumsum(fr) / SR
        s = sum(np.sin(ph * k + k * .7) / k ** 1.15 for k in range(1, 26)) + breath * 6 * filt(r.normal(0, 1, len(t)), 900); y = reson(s, 235 / size, 90) * 1.0 + reson(s, 1050 / size, 160) * .10 + reson(s, 2200 / size, 260) * .035 + filt(s, 170) * .8; y = y / np.abs(y).max() * np.clip(t / .09, 0, 1) * np.clip((d - t) / .14, 0, 1); i = int(t0 * SR); m = min(len(y), len(out) - i); out[i:i + m] += y[:m]; t0 += b * beat
    return reverb(out / (np.abs(out).max() + 1e-9), 2.2, .55, 1900, .42, 9)
def stormsiren25(d, up=0.0, down=0.0, f=466.0, turn=2.1, phase=0.0, far=.5, seed=4):
    """The big yellow horn on the pole: two choppers a minor third apart, turning. up / down: seconds it takes to start and to run out. far: 1 is the next town."""
    n = int(d * SR); t = np.arange(n) / SR; fr = np.full(n, 1.0)
    if up: fr = np.minimum(fr, 1 - .82 * np.exp(-t / (up * .36)))
    if down: q = np.clip((t - (d - down)) / down, 0, 1); fr = fr * (1 - .80 * q ** .8)
    ph = 2 * np.pi * np.cumsum(f * fr) / SR; x = sum(np.sin(ph * k) * a for k, a in ((1, 1), (2, .42), (3, .40), (4, .16), (5, .17), (7, .08))) + .62 * sum(np.sin(ph * 1.1875 * k) * a for k, a in ((1, 1), (2, .36), (3, .34), (5, .12))); x = np.tanh(x * .7); rot = (.5 + .5 * np.cos(turn * t + phase)); am = .34 + .66 * rot ** 1.6; lvl = np.clip(fr * 1.25 - .12, 0, 1); cut = 2600 - 1500 * far; y = filt(x, cut) * am * lvl
    y = reverb(y, 1.9, .42 + .3 * far, cut, .34 + .35 * far, seed); e = np.zeros_like(y); k = int(.31 * SR); e[k:] = y[:-k] * .30 * (.4 + far); y = y + e; return y / np.abs(y).max() * np.clip(np.arange(len(y)) / SR / .04, 0, 1)[:, None]
def shh25(d=.9, seed=2): r = np.random.default_rng(seed); t = T(d); n = r.normal(0, 1, len(t)); return peak1(filt(n, [2300, 7200], 'band') + .30 * filt(n, [500, 1600], 'band')) * np.clip(t / .10, 0, 1) * np.clip((d - t) / (d * .55), 0, 1) ** 1.3      # the wind says shh
def giantstep25(d=2.4, seed=3, size=1.0):
    """A foot as wide as a house comes down in a field. No melody in it, only weight, and the ground after it."""
    r = np.random.default_rng(seed); t = T(d); a = filt(r.normal(0, 1, len(t)), [24, 95], 'band') * np.exp(-t / (.34 * size)) * 5.5; b = filt(r.normal(0, 1, len(t)), [90, 420], 'band') * np.exp(-t / .13) * 2.0; c = filt(r.normal(0, 1, len(t)), [300, 2600], 'band') * np.exp(-t / .05) * .7; g = filt(r.normal(0, 1, len(t)), [35, 160], 'band') * np.exp(-t / .75) * 1.5 * (.55 + .45 * np.sin(2 * np.pi * 9 * t + 1)); k = np.sin(2 * np.pi * np.cumsum(46 * np.exp(-t / .5) + 27) / SR) * np.exp(-t / .30) * 1.1; return peak1(np.tanh((a + b + c + g + k) * .9)) * np.clip(t / .004, 0, 1) * np.clip((d - t) / .3, 0, 1)
def lampsout25(n=8, gap=.17, seed=6):
    """Lamp after lamp goes out along a road."""
    r = np.random.default_rng(seed); x = np.zeros(int((n * gap + .5) * SR))
    for i in range(n): y = click(700 * 2 ** (-i * .10)) * .9 + (sweep(210 * .93 ** i, 70, .03) * decay(.03, .012)); k = int((i * gap + r.uniform(-.02, .02) + .03) * SR); x[k:k + len(y)] += y; z = filt(tone(120, .12, (1, .5, .4, .3)), 900) * decay(.12, .035) * .35; x[k:k + len(z)] += z
    return x
def ftrain25(d, per=1.175, lo=50.2, mid=1122.6, hi=2027.2, roar=3.142, rum=.357, clk=.659, res=877.7, q=.081, am=.132, seed=24):
    """A freight train that goes by right outside (settings found by a search: the tagger says "Train" .77 and "Clickety-clack" .38; rails() alone is only a "Vehicle")."""
    n = int(d * SR); r = np.random.default_rng(seed); w = r.normal(0, 1, n); e, x = np.zeros(n), np.zeros(n); L_ = int(.16 * SR); s = np.arange(L_) / SR; k0 = 0
    while k0 * per < d:
        for j, p in enumerate((0, .12, .5, .62)):
            k = int((k0 + p) * per * SR)
            if k >= n: continue
            b = filt(r.normal(0, 1, L_), [res * .45, res * 2.6], 'band') * np.exp(-s / q) * 2 + np.sin(2 * np.pi * res * .31 * s) * np.exp(-s / (q * 1.6)) * .5 + filt(r.normal(0, 1, L_), [60, 200], 'band') * np.exp(-s / .05) * 3; m = min(L_, n - k); x[k:k + m] += b[:m] * (1, .75, .95, .7)[j] * r.uniform(.8, 1.1); e[k:k + m] += np.exp(-s / .10)[:m]
        k0 += 1
    y = filt(w, [lo * .6, lo * 3.2], 'band') * 2.6 * rum + filt(w, [lo * 3.2, mid], 'band') * 1.1 * roar + filt(w, [mid, hi], 'band') * .55 * roar; return peak1(np.tanh((y * (1 - am + am * 2 * np.clip(e, 0, 1)) + x * clk) * .5))
