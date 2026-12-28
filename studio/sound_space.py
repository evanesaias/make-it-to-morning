"""Sounds for Night 38, a night without a floor. Inside the helmet everything is close (`hbreath`, `fan38`, `tok38` for a glove on the glass, `hiss38` for air that leaves or comes), outside there is nothing at all. `beep38`: the short tone in front of a radio call. `wind38`: a reel with a pawl that winds itself up. `throughwater(x)`: what is left when the ears are full.
`float38`: our own waltz, in Lydian (a scale that never lands). ground=True gives it a bass and an F sharp that comes home: only for the Earth and for the moment there is air again."""
import math
from sound_seacave import *
from sound_fjord import strings, pizz
from sound_raft import singsaw, squelch, radioair, filling
from sound_put import choir7
from sound_rollbed import ratchet33
from sound_band import bassdrum
def n38(x): return x / (np.abs(x).max() + 1e-9)
def _box(x, wet=.45):
    """A small room of glass and plastic right around the head."""
    y = x.copy()
    for ms, g in ((3.1, .55), (5.3, -.42), (8.9, .30), (13.7, -.18)): k = int(ms * SR / 1000); y[k:] += x[:-k] * g * wet * 2
    return y
def hbreath(out=True, d=.95, seed=1, fear=0.0):
    """One breath in a helmet (settings from a search with the tagger: "Breathing" .65)."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / n; w = r.normal(0, 1, n); F = ((821, 75, 1.0), (1100, 115, 1.47), (2737, 210, .72)) if out else ((1242, 100, .7), (2046, 130, .345), (4700, 300, 1.125)); y = n38(sum(reson(w, a, b) * g for a, b, g in F)) + .015 * filt(w, [500, 6000], 'band'); e = np.clip(t / .10, 0, 1) * (1 - t) ** 1.25 if out else np.clip(t / .62, 0, 1) ** 1.4 * np.clip((1 - t) / .16, 0, 1); y = y * e * (1 - .30 * fear * (.5 + .5 * np.sin(2 * np.pi * 9.5 * t * d))); return n38(_box(y, .55))
def fan38(d, f=93.0, seed=3):
    """The little fan in the suit that moves the air."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + .004 * np.sin(2 * np.pi * .7 * t))) / SR; return n38(sum(np.sin(ph * k + k) / k for k in (1, 2, 3, 5, 7)) * .35 + filt(r.normal(0, 1, n), [500, 2600], 'band') * .8)
def beep38(f=2525.0, d=.20): return tone(f, d) * adsr(d, .004, .006)
def tok38(seed=1, f=1100.0):
    """A thick glove hits the glass, heard from the inside (from a search: "Knock" .79)."""
    r = np.random.default_rng(seed); n = int(.22 * SR); t = np.arange(n) / SR; y = sum(a * np.sin(2 * np.pi * f * m * r.uniform(.98, 1.02) * t) * np.exp(-t / q) for m, a, q in ((1, 1, .018), (1.3, .38, .0126), (3.25, .23, .0081))) + filt(r.normal(0, 1, n), [80, 900], 'band') * np.exp(-t / .030) * 2.64 + 1.71 * np.sin(2 * np.pi * 66.3 * t) * np.exp(-t / .044); return n38(y * np.clip(t / .0006, 0, 1))
def hiss38(d=1.2, lo=1700.0, hi=9000.0, res=3400.0, rq=700.0, rg=1.2, wob=.18, seed=5, a=.02, rel=.12):
    """Air through something small."""
    r = np.random.default_rng(seed); n = int(d * SR); w = r.normal(0, 1, n); y = filt(w, [lo, hi], 'band') + rg * reson(w, res, rq); k = max(4, int(d * 14)); y = y * (1 - wob + wob * 2 * np.interp(np.arange(n), np.linspace(0, n, k), r.random(k))); return n38(y * np.clip(np.arange(n) / SR / a, 0, 1) * np.clip((n - np.arange(n)) / SR / rel, 0, 1))
def wind38(d=1.4, v0=5.0, v1=13.0, seed=3, f=1480.0, thud=.35, rub=.10):
    """A reel that winds itself up: a pawl on small teeth, and the line that runs onto the drum."""
    r = np.random.default_rng(seed); n = int(d * SR); y = np.zeros(n); t = 0.0; i = 0
    while t < d - .06:
        m = int(.050 * SR); u = np.arange(m) / SR; k = filt(r.normal(0, 1, m), [1900, 9000], 'band') * np.exp(-u / .0045) * 1.3 + np.sin(2 * np.pi * f * r.uniform(.97, 1.03) * u) * np.exp(-u / .010) * .6 + thud * np.sin(2 * np.pi * 320 * u) * np.exp(-u / .012); j = int(t * SR); q = min(m, n - j); y[j:j + q] += k[:q] * (1 if i % 2 else .72); t += 1 / lerp_(v0, v1, t / d) * r.uniform(.93, 1.07); i += 1
    return n38(y + rub * filt(r.normal(0, 1, n), [600, 3000], 'band') * adsr(d, .05, .10))
def gurgle38(d=1.6, seed=5, sl=.665, wet=.69):
    """Water that has nowhere to go (settings from a search: "Gurgling" .57, "Liquid" .15)."""
    return cavewater(d, seed, 3.69, 264.0, 959.0, .1035, 0.0, 768.6, 2538.5, wet, sl, 1.0)
def lerp_(a, b, t): return a + (b - a) * t
def throughwater(x, cut=900.0): return np.stack([filt(x[:, i], cut) * 1.18 + .05 * x[:, i] for i in (0, 1)], 1)
FLOAT = ((0, 69, 1), (1, 74, 1), (2, 78, 1), (3, 80, 2), (5, 78, 1), (6, 76, 1), (7, 81, 2), (9, 80, 3), (12, 69, 1), (13, 74, 1), (14, 78, 1), (15, 83, 2), (17, 81, 1), (18, 80, 1), (19, 78, 1), (20, 76, 1), (21, 74, 3))      # beat, note, beats: eight bars of three
CH38 = ((62, 66, 69), (64, 68, 71), (62, 66, 69), (64, 68, 71), (62, 66, 69), (64, 68, 71), (61, 64, 69), (62, 66, 69)); LOW38 = (38, 40, 38, 45, 38, 43, 45, 38)
def float38(b0=0, b1=8, beat=.36, lead='glass', ground=False, up=0, comp=1.0, seed=1, tail=2.2, wet=.34, low=1.0):
    """Bars b0 to b1. lead: glass, saw (a theremin), clar, harp, uke, choir."""
    m = Mix((b1 - b0) * 3 * beat + tail); fix = lambda k: (k - 1 if ground and k in (80, 68) else k) + up; r = np.random.default_rng(seed)
    N_ = [(b - b0 * 3, fix(k), l) for b, k, l in FLOAT if b0 * 3 <= b < b1 * 3]
    if lead == 'saw': y = n38(singsaw([(m2(k), b * beat, l * beat * .96) for b, k, l in N_], glide=.10, wet=.40)); m.add(y, 0, .52)
    else:
        for i, (b, k, l) in enumerate(N_): x = np.asarray({'glass': lambda: glass(m2(k), 2.0), 'clar': lambda: clar(m2(k), l * beat * .94, seed=i), 'harp': lambda: harp(m2(k), 1.7, i + 1), 'uke': lambda: uke(m2(k), 1.0, i + 1)}[lead]()); m.add(n38(x) * .50, max(0, b * beat + r.uniform(-.006, .006)), 1.0, .22 * math.sin(i * 1.7))
    for b in range(b0, b1):
        t = (b - b0) * 3 * beat; Q = CH38[b % 8]
        if comp: [m.add(n38(np.asarray(harp(m2(fix(k)), 1.3, 3 + j))) * .20 * comp, t + beat * (1 + j * .5), 1.0, -.4 + .4 * j) for j, k in enumerate(Q + (Q[0] + 12,))]
        if ground: m.add(n38(np.asarray(upright(m2(LOW38[b % 8]), 1.0, 3))) * .55 * low, t, 1.0, 0)
    return reverb(m.b, 2.4, .70, 5200, wet, 31)[:int(((b1 - b0) * 3 * beat + tail) * SR)]
def pull38(k=0, seed=1):
    """The line pulls: two notes that lean to the left."""
    y = np.zeros((int(2.2 * SR), 2)); a, b = n38(np.asarray(glass(m2(81 - 2 * k), 1.6))), n38(np.asarray(glass(m2(76 - 2 * k), 1.9)))
    y[:len(a), 1] += a * .8; y[:len(a), 0] += a * .4; j = int(.20 * SR); y[j:j + len(b), 0] += b; y[j:j + len(b), 1] += b * .25; w = np.asarray(twang(196, .6)); w = w if w.ndim == 1 else w.mean(1); w = n38(w) * .5; y[:len(w), 0] += w; y[:len(w), 1] += w * .6; return reverb(y, 1.6, .45, 5200, .25, 9)[:int(2.2 * SR)]
if __name__ == '__main__':
    from whatis import whatis
    br = np.concatenate([hbreath(False, .8, 1), hbreath(True, 1.0, 2), hbreath(False, .8, 3), hbreath(True, 1.0, 4)])
    for k, x in dict(breath=br, fast=np.concatenate([hbreath(i % 2 == 1, .45, i, 1) for i in range(6)]), fan=fan38(2), beep=beep38(), tok=np.concatenate([tok38(1), np.zeros(9000), tok38(2)]), hiss=hiss38(), reel=wind38(), slosh=slosh(1.2, 5, 1.0), water=cavewater(3), floatg=float38(0, 4), saw=float38(0, 4, lead='saw'), ground=float38(0, 4, lead='uke', ground=True), pull=pull38()).items(): print(f'{k:8s}', whatis(np.asarray(x)))
