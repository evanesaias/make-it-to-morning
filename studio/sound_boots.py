"""Sounds for Night 44 (overboard). `boots44`: the tune of the night, for a lonely steel guitar in D minor and a small band in D major; its first bar is two boots that pop up (a fifth, then an octave). `diesel44`: the engine of a fishing boat, near or on its way; `snap44`: a plastic handle; `rotor44`: a rescue helicopter from outside, or from a seat in it (`inside=True`); `glug44`: air that is caught under water; `lap44`: water around somebody's neck; `steplight44`: a bare foot on the sea."""
import math
from mixkit import *
from sound_seacave import m2, clar, harp, marimba
from sound_run import lighttune, LIGHT
from sound_fjord import strings, pizz
from sound_ridge import guitar
from sound_put import nyl, ooh, harmonica, pour
from sound_band import snare, bassdrum, glock, triangle, cymbals
def p44(x): x = np.asarray(x, np.float64); return x / (np.abs(x).max() + 1e-9)
TUNE44 = [(0, .5, 62), (.5, 1.5, 69), (2, .5, 62), (2.5, 1.5, 74), (4, 1, 72), (5, 1, 70), (6, 2, 69), (8, .5, 62), (8.5, 1.5, 69), (10, .5, 62), (10.5, 1.5, 74), (12, 1, 76), (13, 1, 77), (14, 2, 76),
          (16, 1.5, 77), (17.5, .5, 76), (18, 1, 74), (19, 1, 72), (20, 1.5, 74), (21.5, .5, 72), (22, 1, 70), (23, 1, 69), (24, 1, 67), (25, 1, 69), (26, 1, 70), (27, 1, 72), (28, 3, 69)]
CMIN44 = [(38, 57, 62, 65), (46, 58, 62, 65), (38, 57, 62, 65), (45, 55, 61, 64), (41, 57, 60, 65), (46, 58, 62, 65), (43, 58, 62, 67), (45, 55, 61, 64)]
CMAJ44 = [(38, 57, 62, 66), (43, 59, 62, 67), (38, 57, 62, 66), (45, 55, 61, 64), (42, 57, 62, 66), (43, 59, 62, 67), (40, 59, 64, 67), (45, 55, 61, 64)]
def maj44(m): return m + 1 if m % 12 in (5, 10, 0) else m      # F, B flat and C go up: D major
def lead44(kind, m, d, seed=1):
    f = m2(m)
    if kind == 'guitar': return guitar(f, max(.8, d * 1.5), seed)
    if kind == 'whistle': return whistle(f * 2, d * .96, seed, .97)
    if kind == 'clar': return clar(f, d * .96)
    if kind == 'glock': return glock(f * 2, max(.5, d))
    if kind == 'pizz': return pizz(m, min(.6, d + .1), 3)
    if kind == 'mbox': return mbox(f * 2, max(.6, d * 1.3))
    if kind == 'tuba': return tuba(m2(m - 24), min(.5, d * .7))
    if kind == 'marimba': return marimba(f, .7, .5, 2)
    if kind == 'vibes': return vibes(f, max(.6, d))
    if kind == 'nyl': return nyl(m, max(.7, d * 1.4), seed)
    return pluck(f, d)
def boots44(b0=0.0, b1=32.0, beat=.5, lead=('guitar',), major=False, bass_=1.0, comp=1.0, shake_=0.0, kick=0.0, clap_=0.0, low=0.0, up=0, wet=.24, tail=1.6, seed=1, compv='nyl'):
    """Beats b0 to b1 of the tune (32, then round again)."""
    D = (b1 - b0) * beat; m = Mix(D + tail); q = maj44 if major else (lambda v: v); C = CMAJ44 if major else CMIN44; r = np.random.default_rng(seed); at = lambda b: (b - b0) * beat
    for c in range(int(b0 // 32) - 1, int(b1 // 32) + 1):
        for k, L_, n in TUNE44:
            K = c * 32 + k
            if not b0 - .01 <= K < b1 - .01: continue
            for i, v in enumerate(lead): m.add(p44(lead44(v, q(n) + up, min(L_, b1 - K) * beat, seed + int(K * 2) + i)), max(0, at(K) + r.uniform(0, .008)), .58 / math.sqrt(len(lead)) * (.80 if k % 2 == 0 and L_ < 1 else 1.0), .15 * (-1) ** i)
    for K in range(int(math.ceil(b0 - .01)), int(math.ceil(b1 - .01))):
        t = at(K); kk = K % 32; ch = C[kk // 4]
        if bass_ and kk % 2 == 0: m.add(p44(upright(m2(ch[0] if kk % 4 == 0 else ch[0] + (7 if ch[0] < 43 else -5)), min(.9, beat * 1.7), 5)), t, .55 * bass_, -.05)
        if comp and kk % 2 == 1: [m.add(p44(nyl(n, .7, K + i) if compv == 'nyl' else epiano(m2(n), beat * .9) if compv == 'epiano' else pizz(n, .4, K + i)), t + .011 * i, .15 * comp, .25) for i, n in enumerate(ch[1:])]
        if comp and kk % 4 == 3 and K + .5 < b1: [m.add(p44(nyl(n, .5, K + i) if compv == 'nyl' else epiano(m2(n), beat * .5) if compv == 'epiano' else pizz(n, .3, K + i)), at(K + .5) + .008 * i, .10 * comp, .25) for i, n in enumerate(ch[1:])]
        if shake_:
            for h, g in ((0, .055), (.5, .10)):
                if K + h < b1: m.add(p44(filt(r.normal(0, 1, int(.07 * SR)), [4200, 11000], 'band') * np.exp(-np.arange(int(.07 * SR)) / SR / .020)), at(K + h), g * shake_, .3)
        if kick and kk % 4 == 0: m.add(p44(bassdrum(.8, .5, 3)), t, .30 * kick, 0)
        if clap_ and kk % 4 == 2: m.add(p44(clap()), t, .16 * clap_, .1)
        if low and kk % 4 == 0: m.add(p44(strings([ch[0]] + list(ch[1:]), min(4.0, b1 - K) * beat, 5, .8, att=.22, rel=.25)), t, .36 * low, 0)
    return reverb(m.b, 1.7, .5, 5200, wet, 31)[:int((D + tail) * SR)]
def diesel44(d, f=29.0, seed=4, near=1.0, wob=.03):
    """A fishing boat at cruising speed: slow heavy strokes, and what they do to the wheelhouse. near: 1 on board, 0 far off."""
    n = int(d * SR); t = np.arange(n) / SR; r = np.random.default_rng(seed); fr = f * (1 + wob * np.sin(2 * np.pi * .23 * t) + .012 * smooth(r.normal(0, 1, n), .08)[:n] * 20); ph = 2 * np.pi * np.cumsum(fr) / SR
    k = np.clip(np.sin(ph), 0, 1) ** 5 + .55 * np.clip(np.sin(ph * .5 + 1.1), 0, 1) ** 7; no = filt(r.normal(0, 1, n), [60, 420], 'band') * k * 2.2; to = np.tanh(1.8 * sum(np.sin(ph * h + h) / h ** .8 for h in (1, 2, 3, 4, 6))) * (.35 + .65 * k); rat = filt(r.normal(0, 1, n), [900, 2600], 'band') * k ** 2 * .30 * near
    y = .62 * filt(to, 260 + 700 * near) + no + rat; return y / (np.abs(y).max() + 1e-9)
def snap44(seed=29, f=1536.0, body=.763, bf=545.6, bt=.0253, nt=.0192, nlo=1205.6, nhi=8696.0, bits=7, wet=.1335, second=.09):
    """Hard plastic that has had enough."""
    r = np.random.default_rng(int(seed)); m = Mix(.7); m.add(p44(filt(r.normal(0, 1, int(.012 * SR)), 1500, 'high') * np.exp(-np.arange(int(.012 * SR)) / SR / .0022)), .0, 1.0); m.add(p44(filt(r.normal(0, 1, int(.09 * SR)), [nlo, nhi], 'band') * np.exp(-np.arange(int(.09 * SR)) / SR / nt)), .001, .85)
    for t, q, g in ((.0, f, .5), (.003, f * 1.58, .35), (.0, bf, body)): m.add(tone(q, .12) * decay(.12, bt, .0005), t, g)
    for i in range(int(bits)): m.add(click(r.uniform(1800, 4800)), second + .028 * i + r.uniform(0, .02), .22 * .78 ** i, r.uniform(-.4, .4))
    y = m.b.mean(1); return reverb(y, .8, .16, 6000, wet, 5).mean(1) if wet > .01 else y
def rotor44(d=2.4, rate=12.8, inside=False, seed=8, tau=.0689, lo=87.6, hi=870.0, low=1.08, air=1.2, ahi=1340.0, tur=.0148, wob=.0369):
    """A big helicopter: blades that slap the air, and a turbine above them. inside: from a seat behind the wall."""
    n = int(d * SR); t = np.arange(n) / SR; r = np.random.default_rng(int(seed)); ph = np.cumsum(rate * (1 + wob * np.sin(2 * np.pi * .7 * t))) / SR; k = ph % 1; sl = np.exp(-k / tau) * np.clip(k / .012, 0, 1); no = r.normal(0, 1, n); slap = filt(no, [lo, hi], 'band') * sl * 2.6 + low * np.sin(2 * np.pi * np.cumsum(62 + 40 * np.exp(-k / .05)) / SR) * sl; a_ = filt(no, [500, ahi], 'band') * (.16 + sl) * air * .6; tu = np.sin(2 * np.pi * 2350 * t + 2 * np.sin(2 * np.pi * 5 * t)) + .7 * np.sin(2 * np.pi * 3130 * t)
    y = filt(slap, 420) * 1.5 + .22 * filt(no, [120, 900], 'band') + .5 * .035 * tu if inside else slap + a_ + tur * tu
    return y / (np.abs(y).max() + 1e-9)
def glug44(d=.9, seed=2):
    """Air under a boot: three big bubbles, then it holds."""
    r = np.random.default_rng(seed); m = Mix(d + .3)
    for i, t in enumerate((.0, .15, .27, .37)): f = 210 + 62 * i; m.add(sweep(f, f * 1.9, .12, .8) * adsr(.12, .006, .07), t, .9 - .13 * i, .1 * (-1) ** i)
    for i in range(12): m.add(blip(r.uniform(500, 1400), r.uniform(.03, .06)), r.uniform(0, d * .7), r.uniform(.05, .16), r.uniform(-.5, .5))
    return m.b
def lap44(d, seed=6, rate=.9):
    """Small waves against somebody who is in them up to the neck."""
    r = np.random.default_rng(seed); m = Mix(d + 1); t = 0
    while t < d: L_ = r.uniform(.5, .9); x = r.normal(0, 1, int(L_ * SR)); e = np.sin(np.pi * np.linspace(0, 1, len(x)) ** .7) ** 2; m.add(p44(filt(x, [380, 1900], 'band') * e), t, r.uniform(.25, .6), r.uniform(-.6, .6)); [m.add(blip(r.uniform(380, 900), .05), t + r.uniform(.1, L_), r.uniform(.05, .18), r.uniform(-.5, .5)) for _ in range(3)]; t += r.uniform(.6, 1.2) / rate
    return m.b[:int(d * SR)]
def steplight44(i=0): return p44(glass(LIGHT[i % 6][0] * 2, 1.4)[:int(1.3 * SR)]) * .8 + np.pad(p44(sweep(520, 980, .06) * decay(.06, .02)) * .25, (0, int(1.3 * SR) - int(.06 * SR)))
if __name__ == '__main__':
    from whatis import whatis
    for nm, x in (('diesel near', diesel44(3)), ('diesel far', diesel44(3, near=0)), ('snap', np.concatenate([np.zeros(9000), snap44(), np.zeros(9000)])), ('rotor', rotor44(3)), ('rotor inside', rotor44(3, inside=True)), ('glug', glug44()), ('lap', lap44(4)), ('tune', boots44(0, 8, .5)), ('tune major', boots44(0, 8, .42, ('whistle', 'glock'), True, shake_=1, kick=1))): print(f'{nm:14s}', whatis(np.asarray(x), top=5))
