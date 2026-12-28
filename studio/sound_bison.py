"""Sounds for Night 40. The tune (`tour40`) is a conversation: a clarinet asks, always upward, and a tuba says no, always two notes down. Only once it says yes (`yes40`), when somebody has asked politely. `tailup40`: a tail that turns into a question mark. `herd40`: what forty-three bison say at the same time (from the voices of our narrators, two thirds as fast). `grunt40`, `hoof40`, `herdwalk40`."""
import math
from mixkit import *
from sound_seacave import m2, clar, harp, marimba, woodblock, boop36
from sound_run import lighttune, LIGHT
from sound_fjord import strings, pizz
from sound_ash import bigair39
from sound_rollbed import barefoot
def p40(x): x = np.asarray(x, np.float64); return x / (np.abs(x).max() + 1e-9)
ASK40 = {0: ((0, 60, 1), (1, 62, 1), (2, 65, 1), (4, 69, 1), (5, 72, 2.6)), 2: ((0, 62, 1), (1, 65, 1), (2, 67, 1), (4, 70, 1), (5, 74, 2.6)), 4: ((0, 64, 1), (1, 67, 1), (2, 69, 1), (4, 72, 1), (5, 76, 2.6)), 6: ((0, 77, 1), (1, 76, 1), (2, 74, 1), (3, 72, 1), (4, 70, 1), (5, 69, 1), (6, 67, 1), (7, 64, 1)), 7: ((0, 65, 2),)}
NO40 = {1: ((1, 53, 1.3), (3, 48, 2.4)), 3: ((1, 50, 1.3), (3, 46, 2.4)), 5: ((1, 55, 1.3), (3, 48, 2.4)), 7: ((3, 48, 1.2), (5, 41, 2.8))}
CH40 = ((41, 57, 60, 65), (41, 57, 60, 65), (46, 58, 62, 65), (46, 58, 62, 65), (48, 58, 60, 64), (48, 58, 60, 64), (43, 58, 62, 67), (41, 57, 60, 65))
def tour40(b0=0, b1=8, e=.21, ask='clar', no=1.0, low=1.0, comp=1.0, minor=False, seed=1, wet=.20, tail=1.6, up=0):
    """Bars b0 to b1, eight eighths each. ask: clar, whistle, harp, glass, marimba, pizz or None. minor: the same thing in the middle of the night."""
    m = Mix((b1 - b0) * 8 * e + tail); r = np.random.default_rng(seed); fx = lambda k: k - 1 if minor and k % 12 in (9, 4, 2) and k % 12 != 2 else k
    V_ = {'clar': lambda k, d: clar(m2(k), d * .95, seed=k), 'whistle': lambda k, d: whistle(m2(k + 12), d * .95, k), 'harp': lambda k, d: harp(m2(k + 12), 1.5, k), 'glass': lambda k, d: glass(m2(k + 12), 1.8), 'marimba': lambda k, d: marimba(m2(k), .8, .45, k), 'pizz': lambda k, d: pizz(k, .5, k)}
    for b in range(b0, b1):
        t0 = (b - b0) * 8 * e; q = b % 8; C = CH40[q]
        if ask: [m.add(p40(V_[ask](fx(k) + up, l * e)) * (.46 + .10 * (i == len(ASK40.get(q, ())) - 1)), t0 + p * e + r.uniform(0, .007), 1.0, .18) for i, (p, k, l) in enumerate(ASK40.get(q, ()))]
        if no: [m.add(p40(tuba(m2(fx(k) - 12), l * e)) * .62 * no, t0 + p * e, 1.0, -.15) for p, k, l in NO40.get(q, ())]
        if low: [m.add(p40(upright(m2(C[0] + (0 if i == 0 else 7 if C[0] < 45 else -5)), .55, 3 + i)) * .40 * low, t0 + 4 * i * e, 1.0, -.05) for i in range(2)]
        if comp: [m.add(p40(pizz(fx(k), .3, 5 + i)) * .17 * comp, t0 + (2 + 4 * i) * e, 1.0, .35 - .3 * j) for i in range(2) for j, k in enumerate(C[1:])]
    return reverb(m.b, 1.8, .45, 5200, wet, 27)[:int(((b1 - b0) * 8 * e + tail) * SR)]
def no40(d=.20, g=1.0): m = Mix(1.4); m.add(p40(tuba(m2(41), d)), 0, .9); m.add(p40(tuba(m2(36), .55)), d + .02, 1.0); return reverb(m.b, 1.0, .25, 3000, .14, 5) * g
def yes40(): m = Mix(2.6); [m.add(p40(tuba(m2(k), d)), t, g) for k, t, d, g in ((36, 0, .24, .8), (41, .24, .24, .85), (45, .48, 1.0, 1.0))]; return reverb(m.b, 1.6, .5, 3200, .22, 5)
def tailup40(d=.42, k0=50, k1=65, curl=1.0, seed=1):
    """Up, over the top, and a little hook at the end: a question mark, if one draws it with a note. Settings from a look at the picture: the stem, the bend, the tuft."""
    n = int(d * SR); u = np.linspace(0, 1, n); m = k0 + (k1 - k0) * np.sin(np.clip(u / .72, 0, 1) * math.pi / 2) ** 1.4 + curl * 2.2 * np.sin(np.clip((u - .66) / .34, 0, 1) * math.pi) - curl * 1.2 * np.clip((u - .88) / .12, 0, 1); f = 440.0 * 2 ** ((m - 69) / 12) * (1 + .006 * np.sin(2 * np.pi * 7 * u * d)); ph = 2 * np.pi * np.cumsum(f) / SR; x = np.sin(ph) + .34 * np.sin(2 * ph) + .22 * np.sin(3 * ph) + .10 * np.sin(5 * ph); r = np.random.default_rng(seed); x = x + .10 * filt(r.normal(0, 1, n), [500, 2600], 'band')
    return reverb(x * np.clip(u / .06, 0, 1) * np.clip((1 - u) / .10, 0, 1) * (.6 + .4 * u), .9, .22, 4200, .16, 6)
def herd40(ep, text='Ooooooh!', name='ooh', k=.74, spread=.16, seed=2, who=('am_onyx', 'bf_emma', 'am_fenrir', 'af_kore', 'bm_lewis', 'am_santa', 'af_river', 'am_adam')):
    """All of them at the same time. k: how much lower than people."""
    r = np.random.default_rng(seed); Y = [at_pitch(unit(spoken(ep, f'{name}{i}', text, v, .92)), k * r.uniform(.90, 1.12)) for i, v in enumerate(who)]; m = Mix(max(len(y) for y in Y) / SR + spread + .5); [m.add(y, r.uniform(0, spread), .5, r.uniform(-.8, .8)) for y in Y]; return reverb(filt(m.b.T, 3400).T, 1.3, .35, 3400, .22, 8)
def grunt40(d=.42, f=72.0, seed=3): return p40(filt(np.asarray(moose_grunt(d, f, seed)), 1500))
def hoof40(seed=1, size=1.0, grass=.0):
    """One foot of half a ton (settings from a search with whatis.py: Horse .60, Clip-clop .79 when it gallops)."""
    r = np.random.default_rng(seed); n = int(.22 * SR); t = np.arange(n) / SR; w = lambda lo, hi: p40(filt(r.normal(0, 1, n), [lo, hi], 'band')); a = p40(w(39.6, 184) * np.exp(-t / .133) * np.clip(t / .003, 0, 1)); b = p40(w(304, 1241) * np.exp(-np.abs(t - .033) / .003)); g = p40(w(1800, 6000) * np.exp(-np.clip(t - .03, 0, 9) / .04) * np.clip(t / .03, 0, 1))
    return p40(.41 * size * a + .93 * b + grass * g)
def gallop40(d, per=.482, seed=1, t0=.03):
    """Three feet and a pause, three feet and a pause."""
    r = np.random.default_rng(seed); m = Mix(d + .4); t = t0; i = 0
    while t < d:
        for o, g in ((0, .7), (.113, .85), (.18, 1.0)): i += 1; m.add(hoof40(seed * 100 + i), t + o * per / .482 + r.uniform(-.006, .006), g * r.uniform(.85, 1.0), r.uniform(-.15, .15))
        t += per
    return m.b[:int(d * SR)]
def herdwalk40(d, n=9, rate=1.9, seed=4):
    """Many of them on their way, nobody in step."""
    r = np.random.default_rng(seed); m = Mix(d + .4)
    for i in range(n): g = r.uniform(.25, 1); p = r.uniform(-.8, .8); t = r.uniform(0, .5); q = rate * r.uniform(.85, 1.15); [m.add(hoof40(i * 31 + j, 1.0), t + j / q + r.uniform(-.03, .03), g, p) for j in range(int((d - t) * q))]
    return m.b[:int(d * SR)]
def polaroid40_(): a = np.asarray(shutter()); a = a if a.ndim == 1 else a.mean(1); return p40(a)
def slap40(seed=1): return p40(np.concatenate([click(900) * .6, np.zeros(int(.006 * SR)), filt(np.random.default_rng(seed).normal(0, 1, int(.07 * SR)), [250, 2600], 'band') * decay(.07, .014)]))
def swipe40(d=.16): return whoosh(d) * .8
if __name__ == '__main__':
    from whatis import whatis
    for q, x in dict(tour=tour40(0, 4), tail=tailup40(), no=no40(), yes=yes40(), grunt=grunt40(), hoofs=herdwalk40(2.0), ooh=herd40('ep40'), slap=slap40()).items(): print(q, whatis(x))
