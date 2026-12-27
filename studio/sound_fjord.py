"""Sounds of Night 32 (a wave in a fjord): strings that can be a clock and a love song, a mountain that comes loose, water that runs uphill, three people who snore in a chord.
The tune of the root (`roottune`) is four notes, one for every word of "You hate that root": a bassoon plays them grumpily, and at the end, in major and with a big jump, all the strings do ("You love that root")."""
from sound_ridge import *
from sound_run import lighttune, LIGHT
from sound_raft import bowed, swell, on_radio, radioair
from sound_band import bassdrum, snare, cymbals, glock, triangle, wind
hz32 = lambda m: 440 * 2 ** ((m - 69) / 12)
def strings(notes, d, seed=1, bright=1.0, trem=0.0, att=.07, rel=.22):
    """A few violins and cellos. notes: MIDI numbers that sound together for d seconds. trem: they shiver."""
    r = np.random.default_rng(seed); n = int((d + rel + .1) * SR); t = np.arange(n) / SR; out_ = np.zeros((n, 2))
    for m in notes:
        f0 = hz32(m)
        for j in range(4):
            det = 1 + r.normal(0, .0026); ph = 2 * np.pi * np.cumsum(f0 * det * (1 + .0045 * np.sin(2 * np.pi * r.uniform(4.6, 5.8) * t + r.uniform(0, 6)) * np.clip(t / .35, 0, 1))) / SR; K = int(min(22, 7600 / f0)); y = sum(np.sin(ph * k + r.uniform(0, 6)) / k ** (1.12 - .18 * bright) for k in range(1, K + 1)); y = filt(y, 900 + 2600 * bright) + .10 * filt(r.normal(0, 1, n), [f0 * 2, min(9000, f0 * 8)], 'band'); q = r.uniform(-.8, .8); y = y * (1 + .10 * np.sin(2 * np.pi * r.uniform(3, 6) * t))
            if trem > .01: y = y * (1 - trem + trem * (.5 + .5 * np.sign(np.sin(2 * np.pi * 7.2 * t + j))) )
            out_[:, 0] += y * (1 - q); out_[:, 1] += y * (1 + q)
    e = np.clip(t / att, 0, 1) * np.where(t < d, 1, np.exp(-(t - d) / (rel * .4))) * np.clip((n / SR - t) / .05, 0, 1); return reverb(out_ * e[:, None] / (np.abs(out_).max() + 1e-9), 1.3, .32, 5200, .30, 81)[:n + int(.6 * SR)]
def pizz(m, d=.5, seed=1): return norm(string(hz32(m), d, .40, .986, seed) * np.exp(-T(d)[:int(d * SR)] / .16))
def cellos(k0, k1, e=.25, notes=(38, 45, 41, 45), low=True, seed=1, hard=1.0):
    """Short strokes that go on and on: a clock that runs toward something."""
    m = Mix((k1 - k0) * e + 1.0)
    for k in range(k0, k1):
        q = notes[k % len(notes)]; y = strings([q], e * .62, seed + k % 5, .55, att=.022, rel=.10); m.add(y / (np.abs(y).max() + 1e-9), (k - k0) * e, (.62 if k % 4 == 0 else .40) * hard, .2 * (-1) ** k)
        if low and k % 4 == 0: m.add(norm(upright(hz32(q - 12), .5)), (k - k0) * e, .55)
    return m.b
ROOT = ((57, 0, .8), (65, 1, 1.6), (64, 2.6, .8), (62, 3.4, 2.0))      # you - HATE - that - ROOT, in D minor; in major the second note is an F sharp
def roottune(beat=.26, mood='hate', up=0):
    """The four notes of the root. mood: hate (a bassoon on tiptoe, low), love (everybody)."""
    m = Mix(6.2 * beat + 3.0)
    for i, (q, s, l) in enumerate(ROOT):
        if mood == 'hate': m.add(norm(bassoon(hz32(q - 12 + up), max(.10, l * beat * .62))), s * beat, .9, -.1); m.add(pizz(q - 24 + up, .5, i), s * beat, .5)
        else:
            q = {65: 66}.get(q, q) + 12 + up; y = strings([q, q - 12], l * beat * 1.02, 5 + i, 1.0, att=.05, rel=.30); m.add(y / (np.abs(y).max() + 1e-9), s * beat, .62 + .2 * (i == 1), .1)
    if mood == 'love':
        for s, ch, l in ((1, (38, 54, 57, 62), 2.3), (3.4, (38, 50, 57, 66), 2.2)): y = strings(ch, l * beat, 9, .5, att=.08, rel=.5); m.add(y / (np.abs(y).max() + 1e-9), s * beat, .42, -.1)
        for i, q in enumerate((62, 66, 69, 74, 78, 81, 86)): m.add(harp(hz32(q), 1.8, i), (3.4 + .16 * i) * beat, .20 + .02 * i, -.5 + .16 * i)
    return m.b
def snoretrio(d, seed=3, wet=.18):
    """Three sleepers in a chord: low, middle, high, each in his own time."""
    m = Mix(d + 1.2)
    for f0, per, off, p, g in ((73.4, 2.30, .05, -.4, 1.0), (110.0, 1.95, .9, .45, .62), (146.8, 2.6, 1.6, .1, .42)):
        t, k = off, 0
        while t < d - .3: y = snoring(.72, seed + k % 4, f0); m.add(y, t, g, p); m.add(norm(whistle(hz32(74 + (k % 2) * 3) if f0 > 100 else 440.0, .34, seed + k)), t + .92, .05 * g, p); t += per; k += 1
    return reverb(m.b, .8, .16, 4200, wet, 82)[:int((d + .6) * SR)]
def rockcrack(size=1.0, seed=1):
    """Stone under strain lets go: one dry crack with small ones after it."""
    r = np.random.default_rng(seed); d = .9; n = int(d * SR); x = np.zeros(n); t = np.arange(n) / SR; x += filt(r.normal(0, 1, n), [180, 3800], 'band') * np.exp(-t / .020) * 1.4 + filt(r.normal(0, 1, n), [60, 300], 'band') * np.exp(-t / .07) * 1.5 * size
    for _ in range(9): o = r.uniform(.03, .5); y = stone(r.uniform(300, 900), .09, int(r.integers(1, 99))) * r.uniform(.1, .5); i = int(o * SR); m = min(len(y), n - i); x[i:i + m] += y[:m]
    return reverb(norm(x), 2.2, .6, 3600, .35, 83)
def rockfall(d=2.6, seed=3, w1=3.44, w2=.47, w3=.09, blk=5.1, bl=70.0, bh=1735.0, g=.52, nb=22.0, att=.37):
    """A mountainside on its way down: weight, thunder in the walls, and big blocks in it."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; u = t / d; e = np.clip(u / att, 0, 1) ** 1.5 * np.clip((1 - u) / .10, 0, 1); x = filt(r.normal(0, 1, n), [28, 150], 'band') * w1 + filt(r.normal(0, 1, n), [120, 900], 'band') * w2 + filt(r.normal(0, 1, n), [800, 3600], 'band') * w3
    for _ in range(int(nb * d)): o = r.beta(2.2, 1.4) * d; m = int(.35 * SR); a = np.arange(m) / SR; y = filt(r.normal(0, 1, m), [bl * r.uniform(.6, 1.6), bh * r.uniform(.6, 1.4)], 'band') * np.exp(-a / r.uniform(.03, .10)) * r.exponential(1); i = int(o * SR); k = min(m, n - i); x[i:i + k] += y[:k] * blk
    y = norm(np.tanh(np.stack([x * e, np.roll(x, 700) * e], 1) * g)); h = thunder(d + .4, 726, .12)[:n]; h = np.stack([h, h], 1) if h.ndim == 1 else h; y[:len(h)] += norm(h) * .55 * np.clip(u[:len(h)] / .3, 0, 1)[:, None]; return norm(y)
def plunge32(d=3.0, seed=4):
    """And into the water with it: a blow without a note, then a wall of spray."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; a = filt(r.normal(0, 1, n), [26, 130], 'band') * np.exp(-t / .40) * 4.5; b = filt(r.normal(0, 1, n), [130, 1100], 'band') * np.exp(-t / .22) * 2.0; z = [filt(np.random.default_rng(seed + q).normal(0, 1, n), [500, 7600], 'band') * np.clip(t / .35, 0, 1) * np.exp(-np.maximum(0, t - .5) / .85) * .85 for q in (1, 2)]; k = np.clip(t / .005, 0, 1) * np.clip((d - t) / .5, 0, 1); return norm(np.tanh(np.stack([(a + b + q) * k for q in z], 1) * .6))
def flood(d, seed=4, a=.94, b=.48, cc=.30, near=1.4, dens=79.0, hi=1530.0, big=1.02, lowg=.12):
    """Water that comes through a forest: broad, fast, with wood in it (settings from a search: noise alone is a radio, a river over the open sea is a waterfall)."""
    n = int(d * SR); r = np.random.default_rng(seed); D = max(d, 1.2); q = riverrun(D, near=near, dens=dens, hi=hi)[:n]; s = swell(max(d, 3.0), 1, big)[:n]; z = np.zeros((n, 2)); z[:len(q)] += norm(q) * a; z[:len(s)] += norm(s) * b
    for i in range(int(3 * d)): y = norm(splat(1.0, int(r.integers(1, 99)))); k = int(r.uniform(0, d) * SR); m = min(len(y), n - k); z[k:k + m] += (y[:m] * cc * r.uniform(.3, 1))[:, None]
    z += np.stack([filt(r.normal(0, 1, n), [40, 240], 'band') for _ in (0, 1)], 1) * lowg; t = np.arange(n) / SR; return norm(z) * (np.clip(t / .15, 0, 1) * np.clip((d - t) / .10, 0, 1))[:, None]
def logknock(seed=1): return under(knock(150 + 40 * (seed % 3), .16), 900) * 1.2
def pebbles(n=5, seed=2):
    """A handful of small stones on rock, then one in the water."""
    r = np.random.default_rng(seed); x = np.zeros(int(1.6 * SR)); t = 0.0
    for i in range(n): y = stone(r.uniform(600, 1500), .08, seed + i) * r.uniform(.4, 1); k = int(t * SR); x[k:k + len(y)] += y; t += r.uniform(.05, .16)
    return x
def pebblestep(seed=1):
    """A bare foot on a pebble beach."""
    r = np.random.default_rng(seed); x = squish(seed, 220.0, .5); x = np.pad(x, (0, int(.2 * SR)))
    for i in range(5): y = stone(r.uniform(700, 1500), .05, seed * 7 + i) * r.uniform(.10, .30); k = int(r.uniform(.01, .22) * SR); x[k:k + len(y)] += y[:len(x) - k]
    return norm(x)
def shiphorn(d=1.9, f=87.3, wet=.5): return reverb(np.tanh(sum(np.sin(2 * np.pi * f * k * T(d) * q + k) / k ** .9 for k in range(1, 10) for q in (1, 1.498)) * .55) * adsr(d, .09, .30), 2.6, .8, 1700, wet, 84)
def gulp_(x, a=.004, r=.02): n = len(x); e = np.minimum(1, np.minimum(np.arange(n) / (a * SR), (n - np.arange(n)) / (r * SR))); return x * (e if x.ndim == 1 else e[:, None])
