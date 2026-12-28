"""Sounds for Night 36: a cave with water in it (`cavewater`), a wave that breaks at its mouth (`crash36`), a piece of ocean with the voice of a young dog (`wetwhine`, `wag`, `boop36`), a harbor seal with one word (`urf`), and a tune in six (`tide36`) that stands as high as the water: lift is how many steps of the scale it has climbed. In minor in the cave, in major when it is let out."""
from sound_more import *
from sound_tide import clar, harp, ebb, squish
from sound_river import marimba, woodblock, plopp
from sound_fjord import strings, pizz, plunge32
from sound_lake import hum6
from sound_ridge import dogwhine
from sound_tent import st2, kal
m2 = lambda m: 440.0 * 2 ** ((m - 69) / 12)
def norm36(x): return x / (np.abs(x).max() + 1e-9)
def crash36(d=2.2, seed=84, lo=78.5, m1=362.0, m2_=2029.0, hi=11000.0, gl=1.064, gm=2.292, gh=1.6, at=.018, tl=.177, tm=.667, th=.996, dens=20.0, dg=1.019, mod=23.4, fizz=.976):
    """A wave runs into a cave: the blow, the white water, and the fizz that runs back (settings from a search: "Water" .37, "Slosh" .20)."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; w = lambda a, b: filt(r.normal(0, 1, n), [a, max(a * 1.3, b)], 'band'); e = lambda a, tau: np.clip(t / a, 0, 1) * np.exp(-np.maximum(0, t - a) / tau)
    x = w(lo, m1) * e(at, tl) * gl + w(m1, m2_) * e(at * 1.6, tm) * gm + w(m2_, hi) * e(at * 2.6, th) * gh; k_ = max(4, int(mod * d)); x = x * np.interp(t, np.linspace(0, d, k_), r.uniform(.45, 1.3, k_))
    for _ in range(int(dens * d)):
        i = int(r.uniform(.08, max(.2, d - .1)) * SR); f = r.uniform(500, 2600); L_ = int(r.uniform(.008, .03) * SR); u = np.arange(L_) / SR; k = np.sin(2 * np.pi * (f * u + f * 9 * u * u)) * np.exp(-u / .006) * r.uniform(.3, 1) * dg * np.exp(-i / SR / (.9 * fizz)); m = min(L_, n - i); x[i:i + m] += k[:m] * 2.2
    return norm36(np.stack([x, np.roll(x, 420)], 1))
def cavewater(d=4.0, seed=85, rate=1.5235, f0=356.8, f1=1667.7, size=.0921, wash=.8069, wl=339.8, wh=2292.3, wet=.5767, sl=.238, up=3.99):
    """The sea in a room of stone: small waves that slap and gurgle, and the room that says it again (settings from a search: "Ocean" .62, "Waves, surf" .56)."""
    r = np.random.default_rng(seed); n = int(d * SR); y = np.zeros(n); t = 0.0
    while t < d - .3:      # a slap is a handful of bubbles of different sizes, one after the other
        for _ in range(int(r.integers(4, 12))):
            i = int((t + r.uniform(0, size * 2.2)) * SR); f = f0 * (f1 / f0) ** r.random(); L_ = int(r.uniform(.02, .09) * SR); u = np.arange(L_) / SR; k = np.sin(2 * np.pi * (f * u + f * up * u * u * 2)) * np.exp(-u / (.010 + 4.5 / f)) * r.uniform(.3, 1) * np.clip(u / .002, 0, 1); m = min(L_, n - i); y[i:i + m] += k[:m] if m > 0 else 0
        t += r.uniform(.5, 1.5) / rate
    w = filt(r.normal(0, 1, n), [wl, max(wl * 1.5, wh)], 'band'); tt = np.arange(n) / SR; k_ = max(4, int(d * rate * 1.3)); w = w * np.interp(tt, np.linspace(0, d, k_), r.uniform(.15, 1, k_)) ** 1.5; z = norm36(y) * sl * 2 + norm36(w) * wash; return norm36(in_cave(z, wet)[:n])
def wetwhine(d=.5, f=720.0, up=.55, fall=.45, seed=3, wet=.8):
    """It would like something. Half of it is a young dog, the other half is water."""
    x = np.asarray(dogwhine(d, f, up, fall, seed)); x = x.mean(1) if x.ndim == 2 else x; n = len(x); t = np.arange(n) / SR; r = np.random.default_rng(seed); g = 1 - .45 * wet * np.clip(np.sin(2 * np.pi * np.cumsum(r.uniform(11, 19, n // 2400 + 1).repeat(2400)[:n]) / SR), 0, 1); b = np.asarray(bubbling(n / SR, 22, 420, 1500, seed)); b = (b.mean(1) if b.ndim == 2 else b)[:n]; b = np.pad(b, (0, n - len(b))); return norm36(norm36(x) * g + .22 * wet * norm36(b))
def wag(n=6, gap=.105, seed=2):
    """A tail made of water."""
    y = np.zeros(int((n * gap + .4) * SR))
    for i in range(n): s = np.asarray(slosh(.22, seed + i, .5)); s = s.mean(1) if s.ndim == 2 else s; s = filt(s, 380, 'high') * np.exp(-np.arange(len(s)) / SR / .06); j = int(i * gap * SR); y[j:j + len(s)] += norm36(s) * (1 if i % 2 else .7)
    return norm36(y)
def boop36():
    """A wet nose."""
    y = np.zeros(int(1.2 * SR)); a = np.asarray(plip(760)); y[:len(a)] += norm36(a); b = np.asarray(plip(1180)); y[int(.05 * SR):int(.05 * SR) + len(b)] += .6 * norm36(b); return y
def urf(f=240.0, d=.22, seed=41, fall=.596, rough=1.0, f1=805.0, f2=1302.0, bw=60.0, air=.38, rate=38.5):
    """A harbor seal says what it thinks: one short word, from the chest (settings from a search: "Grunt" .60)."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f * (1 - (1 - fall) * t / d) * (1 + .04 * filt(r.normal(0, 1, n), 60) / .05)) / SR; g = 1 - rough * (.5 + .5 * np.sin(2 * np.pi * rate * t)); s = sum(np.sin(ph * k) / k ** .7 for k in range(1, 22)) * g + air * r.normal(0, 1, n)
    y = sum(a * reson(s, ff, bw * b) for ff, a, b in ((f1, 1, 1), (f2, .6, 1.6), (2500, .25, 3))) + .2 * filt(s, 400); return norm36(y * np.clip(t / .018, 0, 1) * np.clip((d - t) / .07, 0, 1) ** 1.2)
MIN36, MAJ36 = (0, 2, 3, 5, 7, 8, 10), (0, 2, 4, 5, 7, 9, 11)
def deg36(k, major=False, root=62): s = MAJ36 if major else MIN36; return root + 12 * (k // 7) + s[k % 7]
BAR36 = ((0, 2, 4, 5, 4, 2), (1, 3, 5, 6, 5, 3), (0, 2, 4, 7, 4, 2), (-1, 1, 4, 6, 4, 1))      # up and over, like a wave
def tide36(k0, k1, e=.19, lift=0, major=False, lead='marimba', low=1.0, comp=.5, root=62, seed=1, tail=1.4, drip=0.0):
    """Eighths k0 to k1, six to a bar. lift: how high the water stands. lead: marimba, harp, kal, clar, uke, glass."""
    n = k1 - k0; m = Mix(n * e + tail); r = np.random.default_rng(seed)
    voc = dict(marimba=lambda f, i: marimba(f, .9, .45, i), harp=lambda f, i: harp(f, 1.3, i), kal=lambda f, i: kal(f, 1.1, i), clar=lambda f, i: clar(f, e * .92, seed=i), uke=lambda f, i: uke(f, .8, i), glass=lambda f, i: glass(f, 1.3))[lead]
    for k in range(k0, k1):
        b, i = divmod(k, 6); q = BAR36[b % 4][i] + lift; t = (k - k0) * e + r.uniform(-.006, .006) * (k > k0); g = (1.0, .62, .74, .92, .60, .66)[i]; x = np.asarray(voc(m2(deg36(q, major, root)), k % 7 + 1)); m.add(norm36(x) * g * .5, max(0, t), 1.0, .25 * math.sin(k * .9))
        if i == 0 and low: x = np.asarray(upright(m2(deg36((0, 1, 0, 4)[b % 4] + 0, major, root - 24)), .8, 3)); m.add(norm36(x) * .55 * low, max(0, t), 1.0, 0)
        if i == 3 and comp: [m.add(norm36(np.asarray(pizz(deg36(q_, major, root - 12), .4, k % 5))) * .24 * comp, max(0, t), 1.0, -.3 + .3 * j) for j, q_ in enumerate(((0, 2, 4), (1, 3, 5), (0, 2, 4), (-1, 1, 4))[b % 4])]
        if drip and i in (2, 5): m.add(np.asarray(plip(m2(deg36(q + 7, major, root)))) * .20 * drip, max(0, t), 1.0, .4)
    return reverb(m.b, 1.6, .40, 5200, .22, 11)[:int((n * e + tail) * SR)]
import math
if __name__ == '__main__':
    from whatis import whatis
    for k, x in dict(crash=crash36(), water=cavewater(3), whine=wetwhine(), whine2=wetwhine(.7, 620, .8, .2, 5), wag=wag(), boop=boop36(), urf=np.concatenate([urf(), np.zeros(9000), urf(160, 7)]), tune=tide36(0, 24), major=tide36(0, 24, .16, 0, True, 'clar')).items(): print(f'{k:8s}', whatis(np.asarray(x)))
