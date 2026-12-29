"""Sounds for Night 43 (a roof in the city, forty-one pigeons). `coo43`: what a pigeon says ("Pigeon, dove" and "Coo" to the tagger), on any note, so that they can be in the band; `takeoff43`, `flock43s`: one of them goes up, and all of them; `beeps43`: an alarm clock; `yell43`: a real voice that falls eleven floors; `cityhum43`: a street far below; `roof43s`: the tune of the night, a slow city jazz in C minor that turns to C major when the sun comes up, with the pigeons on two and four; `muzak43`: the same in an elevator."""
import math
from mixkit import *
from sound_seacave import m2, clar, harp, marimba
from sound_run import lighttune, LIGHT
from sound_fjord import strings, pizz
from sound_more import spoken, repitch
from sound_band import snare, bassdrum, glock
def p43(x): x = np.asarray(x, np.float64); return x / (np.abs(x).max() + 1e-9)
COO43 = dict(      # found by trying a few thousand settings until the tagger said "Pigeon, dove" and "Coo" (.65 each)
 a=dict(d=(.395, .123), g=(.045, .10), p=(.845, .855), arc=(.205, .399), a=(.62, .82), sk=1.256, fall=.054, fm=.023, roll=22.2, dep=.394, sq=.80, kr=0, h2=.403, h3=.010, at=.051, re=.262, br=.100),
 b=dict(d=(.282, .379), g=(.065, .10), p=(1.167, .747), arc=(.174, .355), a=(.47, 1.2), sk=.722, fall=.018, fm=.022, roll=28.4, dep=.528, sq=2.37, kr=1, h2=.343, h3=.046, at=.061, re=.176, br=.014),
 c=dict(d=(.187, .049, .342, .325), g=(.105, .137, .132, .10), p=(1.092, .931, 1.268, .91), arc=(.255, .289, .221, .244), a=(.94, 1.26, .66, .33), sk=.848, fall=.015, fm=.018, roll=30.5, dep=.978, sq=.891, kr=3, h2=.009, h3=.171, at=.155, re=.292, br=.025))
def coo43(f=466.0, kind='a', seed=1, slow=1.0, only=None):
    """A pigeon. f: the note of its longest part. kind: a (rrooh-ho), b (ho-rrroo), c (hoo, ho, hooo, rrrr), roo (only the long part), hm (a short question)."""
    P = dict(COO43['a' if kind in ('roo', 'hm') else kind]); r = np.random.default_rng(seed); n_ = len(P['d']); ix = (0,) if kind in ('roo', 'hm') else range(n_); main = max(ix, key=lambda k: P['d'][k] * P['a'][k]); base = f / (P['p'][main] * (1 + .72 * P['arc'][main])); sl = slow * (1.5 if kind == 'roo' else .62 if kind == 'hm' else 1.0); D = sum((P['d'][k] + P['g'][k]) * sl for k in ix) + .12; y = np.zeros(int(D * SR)); a = .01
    for k in ix:
        d = P['d'][k] * sl; n = int(d * SR); u = np.linspace(0, 1, n); t = np.arange(n) / SR; q = base * P['p'][k] * (1 + P['arc'][k] * (np.sin(np.pi * u ** P['sk']) if kind != 'hm' else 1.35 * u ** 1.6)) * (1 - P['fall'] * u) * (1 + .01 * np.sin(2 * np.pi * 5 * t + r.uniform(0, 6))) * (1 + P['fm'] * np.sin(2 * np.pi * P['roll'] * t) * (k == P['kr'])); ph = 2 * np.pi * np.cumsum(q) / SR; x = np.sin(ph) + P['h2'] * np.sin(2 * ph + .4) + P['h3'] * np.sin(3 * ph); am = 1 - P['dep'] * (k == P['kr'] or kind in 'ac') * (.5 + .5 * np.sin(2 * np.pi * P['roll'] * t + 1)) ** P['sq']; e = np.minimum(1, u / P['at']) * np.minimum(1, (1 - u) / P['re']); nz = filt(r.normal(0, 1, n), [f * .6, f * 2.2], 'band'); i = int(a * SR); y[i:i + n] += (P['a'][k] * e * am * (x + P['br'] * p43(nz) * 3))[:len(y) - i]; a += d + P['g'][k] * sl
    return p43(y)
def flaps43(d, seed, rate, lo, hi, dc, lg, jit, att, hw):
    """A row of wing strokes. att: how soft each one begins; lg: how much air it pushes; hw: the feathers on the way back."""
    r = np.random.default_rng(seed); y = np.zeros(int((d + .25) * SR)); t = 0.0
    while t < d:
        g = (1 - .5 * t / d) * r.uniform(.6, 1.1); n = int(.10 * SR); q = np.arange(n) / SR; c = (filt(r.normal(0, 1, n), [lo, hi], 'band') + lg * filt(r.normal(0, 1, n), [90, 420], 'band')) * np.exp(-q / dc) * np.minimum(1, q / att); k = int(t * SR); y[k:k + n] += (c * g)[:max(0, len(y) - k)]
        if hw: m = int(.08 * SR); w = filt(r.normal(0, 1, m), [1000, 3800], 'band') * np.sin(np.pi * np.linspace(0, 1, m)) ** 2 * hw; j = k + int(.5 / rate * SR); y[j:j + m] += (w * g)[:max(0, len(y) - j)]
        t += 1 / rate * r.uniform(1 - jit, 1 + jit)
    return p43(y)
def takeoff43(d=1.0, seed=1, rate=6.4, far=0.0):
    """One pigeon goes up ("Flap" .75 to the tagger, found by trying)."""
    y = flaps43(d, seed, rate, 170, 2740, .0224, .027, .018, .045, .72); return p43(filt(y, 6500 - 5000 * far)) if far else y
def flock43s(d=2.4, n=12, seed=15, sp=.836, far=0.0):
    """All of them at once, from all sides ("Flap" .8 with seed 15; 17 is good, too, most others are firecrackers). sp: how many seconds until the last one is up. More than a dozen turns into wind."""
    r = np.random.default_rng(seed); m = Mix(d + .4)
    for i in range(n): t = r.uniform(0, sp); m.add(flaps43(max(.4, (d - t) * r.uniform(.6, 1)), i + seed, 4.3547 * r.uniform(.88, 1.12), 114.5, 1551.7, .0179, 1.8907, .0131, .0151, .0709), t, r.uniform(.2, 1) ** 1.8255, r.uniform(-.9, .9))
    y = m.b[:int(d * SR)]; q = np.arange(len(y)) / SR; y = np.stack([filt(v, 5200 - 4000 * far) for v in y.T], 1) if far else y; return p43(y) * np.minimum(1, (d - q) / .3)[:, None]
def beeps43(n=2, f=1980.0, d=.075, gap=.115):
    y = np.zeros(int((n * gap + .1) * SR))
    for i in range(n): m = int(d * SR); t = np.arange(m) / SR; x = np.sign(np.sin(2 * np.pi * f * t)) * .5 + np.sin(2 * np.pi * f * t); k = int(i * gap * SR); y[k:k + m] += filt(x, 5200) * np.minimum(1, np.minimum(t, d - t) / .003)
    return y
def yell43(ep, name='hey', text='Heeeey!', voice='am_michael', d=1.05, f0=250, drop=.62, wet=.30):
    """Somebody yells, and his voice falls away: the pitch goes down, it gets quieter, and the street answers."""
    x = p43(repitch(spoken(ep, f'yell_{name}', text, voice, .9), lambda u: f0 * (1 + .1 * math.sin(math.pi * min(1, 2 * u))) * drop ** max(0, (u - .35) / .65), d)); u = np.linspace(0, 1, len(x)); y = x * (1 - .75 * u ** 1.3) + .3 * filt(x, 1100) * u; return reverb(y, 2.2, .55, 2600, wet, 9)
def cityhum43(d, seed=4, night=True):
    """The street, eleven floors down: tires, an engine, now and then a horn far away."""
    r = np.random.default_rng(seed); N = int(d * SR); q = np.arange(N) / SR; y = np.stack([filt(r.normal(0, 1, N), [60, 420], 'band') * (1 + .35 * np.sin(2 * np.pi * r.uniform(.05, .12) * q + k)) + .35 * filt(r.normal(0, 1, N), [420, 1500], 'band') * (.6 + .4 * np.sin(2 * np.pi * r.uniform(.08, .2) * q + k)) for k in (0, 2)], 1); y = p43(y); t = r.uniform(2, 4)
    while t < d - 2:
        h = reverb(filt(horn(r.uniform(.18, .5)), 900), 2.2, .7, 900, .8, 5); h = h if h.ndim == 2 else np.stack([h, h], 1); k = int(t * SR); m = min(len(h), N - k); y[k:k + m] += .10 * p43(h)[:m] * np.array([r.uniform(.4, 1), r.uniform(.4, 1)]); t += r.uniform(5, 11)
    return y
# ---- the tune: C minor at night, C major in the first sun ----
TUNE43 = ((0, 1.5, 67), (1.5, .5, 72), (2, 2, 75), (4, 1, 74), (5, .5, 72), (5.5, .5, 70), (6, 2, 72), (8, 1.5, 67), (9.5, .5, 72), (10, 1.5, 75), (11.5, .5, 77), (12, 3, 79), (15, .5, 77), (15.5, .5, 75),
          (16, 1.5, 74), (17.5, .5, 75), (18, 1, 74), (19, 1, 70), (20, 1, 72), (21, .5, 70), (21.5, .5, 68), (22, 2, 67), (24, 1.5, 68), (25.5, .5, 72), (26, 1, 75), (27, 1, 74), (28, 3.5, 72))
WALK43 = (36, 39, 43, 46, 43, 41, 38, 43, 36, 38, 39, 43, 39, 43, 46, 43, 43, 45, 46, 38, 41, 44, 43, 41, 44, 43, 41, 38, 36, 43, 48, 43)
COMP43 = ((51, 55, 58, 62), (53, 58, 62, 65), (51, 55, 60, 62), (50, 55, 58, 63), (53, 57, 58, 62), (51, 53, 56, 60), (51, 55, 56, 60), (51, 55, 58, 62))
def major43(m): return m + 1 if m % 12 in (3, 8, 10) else m
def voice43(kind, m, d, seed=1):
    f = m2(m); return {'clar': lambda: clar(f, max(.10, d * .96)), 'vibes': lambda: vibes(f, max(.6, d * 1.2)), 'epiano': lambda: epiano(f, max(.5, d * 1.1)), 'harp': lambda: harp(f, 1.4, 4), 'mbox': lambda: mbox(f * 2, 1.2), 'glass': lambda: glass(f * 2, 1.4), 'pizz': lambda: pizz(m, .5, 3), 'whistle': lambda: whistle(f * 2, max(.12, d * .95), int(m)), 'glock': lambda: glock(f * 2, .9), 'coo': lambda: coo43(f if f < 620 else f / 2, 'roo' if d > .6 else 'hm', seed), 'strings': lambda: strings([m, m + 12], max(.2, d), 3, 1.1, att=.04, rel=.14)}[kind]()
def roof43s(b0=0.0, b1=32.0, beat=.60, lead=('clar',), major=False, bass_=1.0, comp=1.0, brush_=1.0, coo=0.0, low=0.0, up=0, swing=.64, wet=.20, tail=1.6, seed=1, kick=0.0, compv='epiano', drum_=0.0):
    """Beats b0 to b1 of the tune (32, then round again). coo: pigeons on two and four. low: strings that hold the chord."""
    D = (b1 - b0) * beat; m = Mix(D + tail); q = major43 if major else (lambda v: v); r = np.random.default_rng(seed); sw = lambda b: math.floor(b) + (swing if abs(b % 1 - .5) < .01 else b % 1); at = lambda b: (sw(b) - sw(b0)) * beat
    for c in range(int(b0 // 32) - 1, int(b1 // 32) + 1):
        for k, L_, n in TUNE43:
            K = c * 32 + k
            if not b0 - .01 <= K < b1 - .01: continue
            for i, v in enumerate(lead): m.add(p43(voice43(v, q(n) + up, min(L_, b1 - K) * beat, seed + int(K * 2) + i)), max(0, at(K) + r.uniform(0, .008)), .60 / math.sqrt(len(lead)) * (1.0 if K % 2 == 0 else .86), .16 * (-1) ** i)
    for K in range(int(math.ceil(b0 - .01)), int(math.ceil(b1 - .01))):
        t = at(K); kk = K % 32
        if bass_: m.add(p43(upright(m2(q(WALK43[kk])), min(.62, beat * 1.05), 5)), t, .56 * bass_, -.05)
        if comp and kk % 2 == 1: [m.add(p43((epiano if compv == 'epiano' else vibes)(m2(q(n)), beat * .9)), t + .006 * i, .13 * comp, .22) for i, n in enumerate(COMP43[kk // 4])]
        if comp and kk % 4 == 2 and K + .5 < b1: [m.add(p43((epiano if compv == 'epiano' else vibes)(m2(q(n)), beat * .5)), at(K + .5) + .006 * i, .09 * comp, .22) for i, n in enumerate(COMP43[kk // 4])]
        if brush_: m.add(p43(filt(r.normal(0, 1, int(.16 * SR)), [2400, 8500], 'band') * np.exp(-np.arange(int(.16 * SR)) / SR / (.055 if kk % 2 else .03))), t, (.10 if kk % 2 else .05) * brush_, .3); m.add(p43(filt(r.normal(0, 1, int(.06 * SR)), [3800, 9500], 'band') * np.exp(-np.arange(int(.06 * SR)) / SR / .014)), at(K + .5) if K + .5 < b1 else t, .045 * brush_, .3)
        if coo and kk % 2 == 1: n_ = q(COMP43[kk // 4][1 if kk % 4 == 1 else 2]); m.add(coo43(m2(n_ + (12 if n_ < 66 else 0)), 'roo' if kk % 4 == 3 else 'hm', seed + kk, .8), t, .26 * coo, (-.45, .45)[kk // 2 % 2])
        if kick and kk % 4 == 0: m.add(p43(bassdrum(.8, .5, 3)), t, .30 * kick, 0)
        if drum_ and kk % 2 == 1: m.add(p43(snare(.14, 3, .6)), t, .20 * drum_, .1)
        if low and kk % 4 == 0: m.add(p43(strings([q(COMP43[kk // 4][0]) - 12] + [q(n) for n in COMP43[kk // 4]], min(4.0, b1 - K) * beat, 5, .9, att=.20, rel=.25)), t, .40 * low, 0)
    return reverb(m.b, 1.7, .5, 5200, wet, 31)[:int((D + tail) * SR)]
def muzak43(b0=0.0, b1=8.0, beat=.42, seed=1):
    """The same tune, as the elevator plays it: a small organ, a shaker, and too happy."""
    D = (b1 - b0) * beat; m = Mix(D + .6); T_ = lambda d: np.arange(int(d * SR)) / SR
    def org(f, d): t = T_(d); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) + .25 * np.sin(6 * np.pi * f * t)) * (1 + .12 * np.sin(2 * np.pi * 6.4 * t)) * np.minimum(1, t / .012) * np.minimum(1, (d - t) / .03)
    for k, L_, n in TUNE43:
        if b0 <= k < b1: m.add(p43(org(m2(major43(n) + 12), min(L_, b1 - k) * beat * .86)), (k - b0) * beat, .42, .1)
    for K in range(int(b0), int(b1)):
        t = (K - b0) * beat; [m.add(p43(org(m2(major43(n)), beat * .26)), t + h * beat, .10, -.2) for n in COMP43[K % 32 // 4][1:] for h in ((.5,) if K % 2 else (0, .5))]; m.add(p43(org(m2(major43(WALK43[K % 32]) + 12), beat * .5)), t, .26, 0)
        for h in (0, .5): r = np.random.default_rng(K); m.add(p43(filt(r.normal(0, 1, int(.05 * SR)), 5200, 'high') * np.exp(-T_(.05) / .015)), t + h * beat, .05, .4)
    return np.stack([filt(v, [320, 3400], 'band') for v in reverb(m.b, .5, .12, 3000, .22, 3).T], 1)
if __name__ == '__main__':
    import sys; from whatis import whatis
    W_ = ('Pigeon, dove', 'Coo', 'Bird', 'Flap', 'Bird flight, flapping wings', 'Owl'); two_ = lambda k, f=466: np.concatenate([coo43(f, k), np.zeros(9000), coo43(f * .97, k, 3)])
    for nm, x in (('a', two_('a')), ('b', two_('b')), ('c', two_('c')), ('a 392', two_('a', 392)), ('a 523', two_('a', 523)), ('b 440', two_('b', 440)), ('roo', two_('roo', 440)), ('hm', two_('hm', 440)), ('takeoff', takeoff43(1.6)), ('flock', flock43s()), ('flock far', flock43s(2.4, far=.6)), ('yell', yell43('ep43')), ('help', yell43('ep43', 'help', 'Help!')), ('hello', yell43('ep43', 'hello', 'Hello!')), ('beeps', beeps43(4))): print(f'{nm:10s}', whatis(x, top=4), whatis(x, want=W_))
