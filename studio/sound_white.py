"""Sounds for Night 41 (a whiteout). The tune (`climb41`) goes up one step with every step he takes, and it never gets any higher: every note is played in all octaves at once, the high ones fade out while the low ones fade in (a Shepard scale). `sink41` is the same trick downward, for a field that goes down. `snowstep41`: a boot in cold snow (Walk, footsteps .39 for whatis.py). `pfff41`: a stick that goes through a cloud. `crumbs41`: bits of snow that fall for a long time."""
import math
from mixkit import *
from sound_seacave import m2, clar, harp, marimba, woodblock, boop36
from sound_run import lighttune, LIGHT
from sound_fjord import strings, pizz
from sound_pole import polewind
from sound_rollbed import barefoot
from sound_tent import blizzard
def p41(x): x = np.asarray(x, np.float64); return x / (np.abs(x).max() + 1e-9)
MAJ = (0, 2, 4, 5, 7, 9, 11)
def deg41(k): return 12 * (k // 7) + MAJ[k % 7]
def shep41(fn, m, mid=66.0, wide=9.5):
    """One note in all octaves. fn(midi) makes the sound, mid is where it is loudest."""
    b = m % 12; L_ = [(b + 12 * o, math.exp(-((b + 12 * o - mid) / wide) ** 2)) for o in range(2, 9)]; X_ = [(p41(fn(k)), g) for k, g in L_ if g > .04]; n = max(len(x) for x, _ in X_); y = np.zeros(n)
    for x, g in X_: y[:len(x)] += x * g
    return y
def climb41(d, e=.167, g0=0, voice='pizz', low=1.0, down=False, key=60, seed=1, wet=.18, one=False):
    """do re mi do, re mi fa re, mi fa sol mi: up and up, and never higher. e: one note (two notes to a step). one: only one note per step, a plain scale."""
    m = Mix(d + 1.6); r = np.random.default_rng(seed); i = 0
    V_ = {'pizz': lambda k: pizz(k, .5, 3), 'marimba': lambda k: marimba(m2(k), .8, .45, 2), 'harp': lambda k: harp(m2(k), 1.3, 4), 'glass': lambda k: glass(m2(k), 1.3), 'clar': lambda k: clar(m2(k), e * .9)}[voice]
    while i * e < d - .02:
        g, j = divmod(i, 4); k = g0 + (g + (0, 1, 2, 0)[j] if not one else i); k = -k if down else k
        m.add(shep41(V_, key + deg41(k)) * (1.0 if j == 0 else .72), i * e + r.uniform(0, .006), .55, .22 * (-1) ** i)
        if low and j % 2 == 0: b = key + deg41(-g - g0 if down else g + g0) - 24 + (0 if j == 0 else 7); m.add(shep41(lambda q: upright(m2(q), .5, 5), b, 38.0, 7.0), i * e, .42 * low, -.05)
        i += 1
    return reverb(m.b, 1.6, .4, 5400, wet, 31)[:int((d + 1.6) * SR)]
def sink41(d, rate=.10, mid=62.0, seed=3, chord_=(0, 4, 7)):
    """Everything goes down, all the time, and never arrives. rate: octaves per second."""
    n = int(d * SR); t = np.arange(n) / SR; y = np.zeros((n, 2)); r = np.random.default_rng(seed)
    for a in chord_:
        for o in range(7): m_ = 24 + a + 12 * ((o - rate * t) % 7); g = np.exp(-((m_ - mid) / 11.0) ** 2); f = 440.0 * 2 ** ((m_ - 69) / 12) * (1 + .003 * np.sin(2 * np.pi * r.uniform(3.6, 5.2) * t + r.uniform(0, 6))); ph = 2 * np.pi * np.cumsum(f) / SR; w = (np.sin(ph) + .35 * np.sin(2 * ph) + .15 * np.sin(3 * ph)) * g; pan = r.uniform(-.7, .7); y += w[:, None] * np.array([1 - pan, 1 + pan]) * .5
    return reverb(y, 2.2, .7, 3600, .40, 7)[:n]
def snowstep41(seed=1, gap=.23, size=1.0):
    """A boot in cold snow: small breaks under the heel, then under the toe (settings from a search)."""
    r = np.random.default_rng(seed); n = int((gap + .24) * SR); y = np.zeros(n + 3000)
    for i in range(42):
        toe = r.random() < .42; t = r.beta(1.85, 2.78) * (.144 if toe else .05) + (gap if toe else 0) * r.uniform(.96, 1.04); m = int(r.uniform(.4, 1.6) * .0038 * SR); u = np.arange(m) / SR; f = math.exp(r.uniform(math.log(303), math.log(3158))); g = (np.sin(2 * np.pi * f * u + r.uniform(0, 6)) * .74 + r.normal(0, 1, m) * .26) * np.exp(-u / .00114) * r.uniform(.15, 1) ** 1.5; j = int(t * SR); y[j:j + m] += g
    h = p41(filt(r.normal(0, 1, n), [900, 5200], 'band')) * (np.exp(-((np.arange(n) / SR - .03) / .03) ** 2) + .7 * np.exp(-((np.arange(n) / SR - gap - .05) / .05) ** 2)); return p41(p41(filt(y[:n], [212, 4736], 'band')) + .20 * size * h)
def pfff41(d=.55, seed=2):
    """Nothing there."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; c = np.linspace(1, 0, n); return p41(filt(r.normal(0, 1, n), [380, 2600], 'band') * c ** 2 * np.clip(t / .02, 0, 1) + .5 * filt(r.normal(0, 1, n), [2600, 7000], 'band') * np.exp(-t / .07) * np.clip(t / .008, 0, 1))
def crumbs41(d=1.7, n=17, seed=3):
    """Bits of snow break off and fall, and one hears them hit something once or twice, farther and farther down."""
    r = np.random.default_rng(seed); m = Mix(d + 1.2)
    for i in range(n): u = (i / n) ** .75; f = 3600 * (1 - .62 * u) * r.uniform(.8, 1.2); q = int(.05 * SR); w = np.arange(q) / SR; x = (np.sin(2 * np.pi * f * w) + .5 * np.sin(2 * np.pi * f * 1.52 * w)) * np.exp(-w / .007) + .6 * r.normal(0, 1, q) * np.exp(-w / .003); m.add(p41(filt(x, 7000 * (1 - .75 * u))), d * u + r.uniform(0, .05), (1 - u) ** 1.4 * r.uniform(.5, 1), r.uniform(-.5, .5))
    return reverb(m.b, 2.6, .8, 3600, .55, 19)
def shovel41(seed=1):
    """In, up, and over the wall."""
    r = np.random.default_rng(seed); m = Mix(1.0); n = int(.24 * SR); t = np.arange(n) / SR; m.add(p41(filt(r.normal(0, 1, n), [900, 5400], 'band') * np.sin(np.pi * t / .24) ** .7 * (.7 + .3 * np.sin(2 * np.pi * 34 * t))), 0, .8); m.add(p41(snowstep41(seed + 9, .08)), .05, .5); n2 = int(.30 * SR); t2 = np.arange(n2) / SR; m.add(p41(filt(r.normal(0, 1, n2), [260, 1700], 'band') * np.exp(-t2 / .09) * np.clip(t2 / .015, 0, 1)), .42, .55, -.4); return m.b
def gust41(d=1.4, seed=5, peak=.45):
    """One breath of wind that goes by."""
    x = blizzard(d, seed, howl_=.55); t = np.linspace(0, 1, len(x)); e = np.where(t < peak, (t / peak) ** 1.6, ((1 - t) / (1 - peak)) ** 1.3); return x * e[:, None]
def valley41(d, k=2):
    """The air over something very deep."""
    x = polewind(d, k, 1.6); y = polewind(d, k + 5, .7); return reverb(x[:, :] * .8 + y * .5, 3.0, 1.0, 2600, .6, 11)[:int(d * SR)]
def hush41(d, seed=4):
    """Snow swallows everything: only a very soft hiss is left."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; y = np.stack([filt(r.normal(0, 1, n), [250, 2400], 'band') for _ in (0, 1)], 1); return p41(y * (.8 + .2 * np.sin(2 * np.pi * .13 * t))[:, None])
