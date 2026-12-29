"""Sounds for Night 46 (a shell). `shell46`: one tune at two speeds. A banjo plays it for everybody who runs, .15 seconds to a note; a tuba plays the very same notes for the tortoise, .40 to a note, and in the morning both do it at once, in major. Its bars go down one step at a time (D minor, C, B flat, A): it is a tune that goes into a hole. `wildfire46`: a front of fire that comes, a great deal of air with wood in it. `inhole46`: the same thing from fifteen feet down. `sandrun46`: sand that trickles. `flame46s`: one small flame that tries it and goes out. `chew46`: somebody who has time. `grow46`: two weeks in a second and a half."""
import math
from scipy.signal import lfilter
from sound_seam import *
from sound_ash import ash39
from sound_band import wind, bassdrum, snare, glock, cymbals
from sound_bin import cornflow
from sound_lake import frostgrow
from sound_tent import chewing
def p46(x): x = np.asarray(x, np.float64); return x / (np.abs(x).max() + 1e-9)
TUNE46 = [74, 76, 77, 74, 81, 77, 76, 74, 72, 74, 76, 72, 79, 76, 74, 72, 70, 72, 74, 70, 77, 74, 72, 70, 69, 71, 73, 76, 81, 79, 76, 73]
MORN46 = [74, 76, 78, 74, 81, 78, 76, 74, 73, 74, 76, 73, 79, 76, 74, 73, 71, 73, 74, 71, 78, 74, 73, 71, 69, 71, 73, 76, 81, 79, 76, 73]
C46 = [(50, 57, 62, 65), (48, 55, 60, 64), (46, 53, 58, 62), (45, 52, 57, 61)]; CM46 = [(50, 57, 62, 66), (45, 55, 61, 64), (47, 54, 59, 62), (45, 52, 57, 61)]
def banjo46(m, d=.4, seed=1, lp=12264.0, pos=.18, soft_=.125, da=.996, tau=.45, g1=1.076, f1=315.9, b1=287.0, g2=.938, f2=2463.9, b2=422.0):
    """A string that is picked near its end, on a drum skin (settings from a search; the tagger calls it a plucked string)."""
    f = m2(m); r = np.random.default_rng(seed); n = int(max(.30, d) * SR); N = max(2, int(SR / f - .5)); b = r.normal(0, 1, N); b = filt(np.tile(b, 3), lp)[N:2 * N]; b = b - np.roll(b, max(1, int(N * pos))); x = np.zeros(n); x[:N] = b - b.mean(); a = np.zeros(N + 2); a[0] = 1; a[N] = -(1 - soft_) * da; a[N + 1] = -soft_ * da
    y = lfilter([1.0], a, x); y = p46(y); z = y + g1 * p46(reson(y, f1, b1)) + g2 * p46(reson(y, f2, b2)); t = np.arange(n) / SR; return filt(z * np.exp(-t / tau), 180, 'high') * np.clip((n / SR - t) / .04, 0, 1)
def lead46(kind, m, d, seed=1):
    f = m2(m)
    if kind == 'banjo': return banjo46(m, d * 1.6, seed)
    if kind == 'tuba': return tuba(f / 4, d * .86)
    if kind == 'sousa': return p46(wind([(0, d * .88, m - 24, 1.0)], d + .25, 'sousa', 0.0, seed))
    if kind == 'bsn': return bassoon(f / 4, min(.5, d * .80))
    if kind == 'clar': return clar(f / 2, d * .90)
    if kind == 'whistle': return whistle(f * 2, d * .94, seed, .97)
    if kind == 'glock': return glock(f * 2, max(.5, d))
    if kind == 'pizz': return pizz(m, min(.7, d + .15), seed % 5 + 1)
    if kind == 'pizzlow': return pizz(m - 24, min(.7, d + .15), seed % 5 + 1)
    if kind == 'harp': return harp(f, max(.9, d * 1.6), seed)
    if kind == 'glass': return glass(f * 2, 1.9)
    if kind == 'marimba': return marimba(f, .7, .5, 2)
    return pluck(f, d)
def shell46(b0=0, b1=32, e=.151, lead=('banjo',), major=False, bass_=1.0, comp=1.0, brush_=1.0, kick=0.0, up=0, wet=.16, tail=1.2, seed=1, slow=False):
    """Notes b0 to b1 of the tune (32, then round again), e seconds each. slow: the tortoise's way of keeping time (a drum on one, a soft pah on three)."""
    D = (b1 - b0) * e; m = Mix(D + tail); C = CM46 if major else C46; T_ = MORN46 if major else TUNE46; r = np.random.default_rng(seed); late = r.uniform(0, .007 if not slow else .014, 200); at = lambda b: (b - b0) * e + late[int(b) % 200]
    for K in range(int(b0), int(b1)):
        k = K % 32; ch = C[k // 8]; t = at(K); q = k % 8
        [m.add(p46(lead46(v, T_[k] + up, e, K * 2 + i + 1)), t, (.62 if v in ('tuba', 'bsn', 'sousa') else .50) / math.sqrt(len(lead)) * (1.0 if q % 4 == 0 else .82), .16 * (-1) ** i) for i, v in enumerate(lead)]
        if slow:
            if bass_ and q in (0, 4): m.add(p46(bassdrum(.8, .6, 3)), t, .26 * bass_, 0)
            if comp and q in (2, 6): [m.add(p46(clar(m2(n), min(.30, e * .6), seed=i + 2)), t + .006 * i, .09 * comp, .25 - .2 * i) for i, n in enumerate(ch[1:])]
        else:
            if bass_ and q in (0, 4): m.add(p46(upright(m2(ch[0] - (0 if q == 0 else 5)), min(.5, e * 3), 5)), t, .50 * bass_, -.05)
            if comp and q in (2, 6): [m.add(p46(banjo46(n + 12, .16, K + i)), t + .005 * i, .16 * comp, -.3) for i, n in enumerate(ch[1:])]
            if brush_: m.add(p46(snare(.07, K % 9 + 1, .8)), t, (.10 if q % 2 else .045) * brush_, .3)
            if kick and q in (0, 4): m.add(p46(bassdrum(.7, .35, 3)), t, .30 * kick, 0)
    return reverb(m.b, 1.4, .4, 5200, wet, 31)[:int((D + tail) * SR)]
def wildfire46(d, seed=5):
    """From near: a roar that breathes, a wind of its own, and wood that bursts."""
    n = int(d * SR); r = np.random.default_rng(seed); out = []; k = max(4, int(d * 1.3)); gust = np.interp(np.arange(n), np.linspace(0, n, k), r.uniform(.55, 1.0, k))
    for s in (0, 1): w = r.normal(0, 1, n); x = housefire(d, seed + 40 + s, .75, 11.0)[:n]; x = p46(x) * .60; y = filt(w, [38, 160], 'band'); z = filt(w, [420, 2600], 'band'); out.append(x + p46(y) * .55 * gust + p46(z) * .20 * gust ** 2)
    return np.stack(out, 1)
def inhole46(x, cut=300): return np.stack([filt(filt(x[:, i], cut), cut) for i in (0, 1)], 1)
def sandrun46(d, seed=3): return cornflow(d, 420.0, seed, 2600.0, 9000.0, .0006, .002, .9, 1500.0, 8000.0, 2.2, .06, .2)
def flame46s(d=1.0, out_=.55, seed=8):
    """One small flame, and the sand."""
    n = int(d * SR); t = np.arange(n) / SR; x = p46(housefire(d, seed, 1.0, 26.0)[:n]); x = filt(x, 240, 'high'); y = p46(sizzle(d)[:n]) if len(sizzle(d)) >= n else np.pad(p46(sizzle(d)), (0, n - len(sizzle(d)))); e = np.interp(t, [0, .05, out_, out_ + .30, d], [0, 1, 1, .0, 0]); g = np.interp(t, [0, out_ - .02, out_ + .03, out_ + .35, d], [0, 0, 1, .25, 0]); return x * e * .7 + y * g * .8
def chew46(n=2, gap=.34, seed=2):
    """A flower, slowly."""
    m = Mix(n * gap + .4); [m.add(p46(cut(chewing(.6, 3.0, seed + i), .24, .06)), i * gap, .9, 0) for i in range(n)]; return m.b
def grow46(d=1.4):
    """Black ground, and green tips that come through it."""
    n = int(d * SR); x = p46(frostgrow(d, 4)[:n]); t = np.arange(len(x)) / SR; x = x * np.interp(t, [0, d * .8, d], [.15, 1, .3]); m = Mix(d + 1.2); m.add(x, 0, .40, 0); K_ = [57, 61, 62, 64, 66, 69, 73, 74, 76, 78, 81, 85, 86, 88, 90, 93]; [m.add(p46(harp(m2(k), 1.2, i)), d * (1 - (1 - i / 16) ** 1.35), .20 + .012 * i, -.5 + .065 * i) for i, k in enumerate(K_)]; return m.b
if __name__ == '__main__':
    import sys, soundfile as sf; from whatis import whatis
    for nm, x in (('banjo', shell46(0, 16)), ('tuba', shell46(0, 8, .40, ('tuba',), slow=True)), ('fire', wildfire46(5)), ('hole', inhole46(wildfire46(5))), ('sand', sandrun46(1.5)), ('flame', flame46s()), ('chew', chew46()), ('grow', grow46()), ('both', shell46(0, 32, .151, major=True))):
        x = np.asarray(x); print(nm, x.shape, whatis(x)); sf.write(f'out/{nm}46.wav', (x / np.abs(x).max() * .7).astype(np.float32), SR)
