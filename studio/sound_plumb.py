"""Sounds for Night 47 (a picture that will not hang straight). `plumb47`: the tune of the night, a waltz for the harpsichord of a lady in a frame. Every phrase climbs straight up and then slips back, and each time it starts one step lower: that is the picture. `sag` is the house: everything under the melody goes flat by that many cents while the melody stays true, a little more in every scene, until only the melody is left (in the house it is the only straight thing, too). `cemb47`: one note of the harpsichord. `slip47`: the picture swings back: a creak and three notes. `nailin47`, `nailout47`: a nail goes in, a nail comes out. `quack47`: a duck who does not understand it. `housegroan47`: wood and stone under a house. `hillcomes47`: the hill comes down. `bounce47`: a basketball that rolls by itself."""
import math
from scipy.signal import lfilter
from sound_seam import *
from sound_fjord import rockfall, pizz, strings
from sound_put import nyl
from sound_tide import harp, clar
from sound_shell import banjo46, p46
from sound_band import bassdrum, snare, glock, cymbals, wind
from sound_rollbed import quakerumble, housecrash, casters
def cemb47(m, d=.6, seed=1):
    """Two choirs of strings, plucked with a quill, and a small damper at the end."""
    f = m2(m); n = int((d + .10) * SR); out = np.zeros(n); r = np.random.default_rng(seed)
    for k, g, o in ((1.0, 1.0, 0), (2.003, .55, 3), (1.0012, .5, 5)):
        N = max(2, int(SR / (f * k) - .5)); b = r.normal(0, 1, N); b = filt(np.tile(b, 3), 12500)[N:2 * N]; b = b - np.roll(b, max(1, int(N * .11))); x = np.zeros(n); x[:N] = b - b.mean(); a = np.zeros(N + 2); a[0] = 1; a[N] = -.90 * .9985; a[N + 1] = -.10 * .9985; y = lfilter([1.0], a, x); out += g * p46(y)
    t = np.arange(n) / SR; q = np.zeros(n); w = int(.004 * SR); q[:w] = r.normal(0, 1, w); out = p46(filt(out, 170, 'high')) + .16 * p46(filt(q, 2500, 'high')); return out * np.exp(-t / .75) * np.clip((n / SR - t) / .09, 0, 1)
UP47 = [67, 71, 74, 79, None, None, 78, None, 76, None, 72, None, 66, 69, 74, 78, None, None, 76, None, 74, None, 71, None, 64, 67, 72, 76, None, None, 74, None, 72, None, 69, None, 62, 66, 69, 72, 74, 78, 79, None, None, 67, None, None]
DN47 = [67, 70, 74, 79, None, None, 77, None, 75, None, 72, None, 66, 69, 74, 77, None, None, 75, None, 74, None, 70, None, 63, 67, 72, 75, None, None, 74, None, 72, None, 69, None, 62, 66, 69, 72, 74, 78, 79, None, None, 67, None, None]
CU47 = [(43, 59, 62, 67), (48, 60, 64, 67), (42, 57, 62, 66), (40, 59, 64, 67), (48, 60, 64, 67), (45, 57, 60, 64), (38, 57, 60, 66), (43, 59, 62, 67)]
CD47 = [(43, 58, 62, 67), (48, 60, 63, 67), (42, 57, 62, 66), (43, 58, 62, 67), (39, 58, 63, 67), (45, 57, 60, 63), (38, 57, 60, 66), (43, 58, 62, 67)]
def lead47(kind, m, d, seed=1):
    f = m2(m)
    if kind == 'cemb': return cemb47(m, d, seed)
    if kind == 'pizz': return pizz(m, min(.7, d + .1), seed % 5 + 1)
    if kind == 'harp': return harp(f, max(.9, d * 1.4), seed)
    if kind == 'glass': return glass(f * 2, 1.9)
    if kind == 'mbox': return mbox(f * 2, 1.6)
    if kind == 'whistle': return whistle(f * 2, d * .94, seed, .97)
    if kind == 'glock': return glock(f * 2, max(.5, d))
    if kind == 'clar': return clar(f / 2, d * .92)
    if kind == 'bsn': return bassoon(f / 4, min(.40, d * .8))
    if kind == 'strings': return strings([m], d + .05, seed, 1.0, att=.04, rel=.15)
    return pluck(f, d)
def plumb47(b0=0, b1=48, e=.19, lead=('cemb',), minor=False, sag=0.0, bass_=1.0, comp=1.0, up=0, kick=0.0, wet=.18, tail=1.4, seed=1, compv='nyl'):
    """Eighths b0 to b1 (six to a bar, 48, then round again), e seconds each. sag: cents by which the house is flat."""
    D = (b1 - b0) * e; m = Mix(D + tail); T_ = DN47 if minor else UP47; C = CD47 if minor else CU47; at = lambda b: (b - b0) * e; s = sag / 100.0; r = np.random.default_rng(seed)
    for K in range(int(b0), int(b1)):
        k = K % 48; ch = C[k // 6]; q = k % 6; t = at(K)
        if T_[k] is not None: L_ = next((j for j in range(1, 6) if T_[(k + j) % 48] is not None or K + j >= b1), 5); [m.add(p46(lead47(v, T_[k] + up, L_ * e, K * 2 + i + 1)), t, .56 / math.sqrt(len(lead)) * (1.0 if q in (0, 3) else .85), .14 * (-1) ** i) for i, v in enumerate(lead)]
        if bass_ and q == 0: m.add(p46(upright(m2(ch[0] - s), min(.9, e * 3), 5)), t + r.uniform(0, .006), .50 * bass_, -.05)
        if comp and q in (2, 4): [m.add(p46(nyl(n - s, .55, K + i) if compv == 'nyl' else pizz(n - s, .4, K + i)), t + .010 * i, .15 * comp, .25) for i, n in enumerate(ch[1:])]
        if kick and q == 0: m.add(p46(bassdrum(.8, .5, 3)), t, .28 * kick, 0)
    return reverb(m.b, 1.5, .45, 5200, wet, 31)[:int((D + tail) * SR)]
def slip47(size=1.0, minor=False, seed=3, g=1.0):
    """It swings back all by itself."""
    m = Mix(1.6); m.add(p46(woodcreak(.62, 180.0 / size, 620.0 / size, 7827 + seed)), 0, .30, 0); m.add(p46(rub(.30, 300, 1900)), .02, .16, 0); [(m.add(p46(cemb47(k, .3, i + seed)), .05 + .15 * i, .42 * g, 0), m.add(p46(pizz(k - 12, .4, i + 1)), .05 + .15 * i, .34 * g, 0)) for i, k in enumerate((77, 75, 72) if minor else (78, 76, 72))]; m.add(p46(knock(420, .09)), .60, .20, 0); m.add(p46(knock(420, .09)), .86, .09, 0); return m.b
def nailin47(i=0):
    """One blow, and the wall answers."""
    m = Mix(.8); m.add(p46(knock(150 + 14 * i, .20)), 0, .9, 0); m.add(p46(clank(1500 + 130 * i, .22)), .002, .22, 0); m.add(p46(thump(76)), 0, .5, 0); return m.b
def nailout47(i=0):
    """It comes out, and it is glad, too."""
    m = Mix(.8); m.add(p46(squeak(.17, 1250 + 160 * i)), 0, .30, 0); m.add(p46(woodcreak(.20, 260.0, 900.0, 7830 + i)), 0, .26, 0); m.add(p46(pop(420 + 60 * i)), .17, .34, 0); return m.b
def quack47(n=2, seed=1, gap=.313, k=1.0, d=.102, f0=324.1, up=.306, fall=.185, drv=3.283, am=.086, rate=40.65, nz=.575, a1=.263, f1=1631.7, b1=272.3, a2=.454, f2=1738.1, b2=184.1, a3=.501, f3=5983.4, b3=230.8, rel=.117):
    """A duck (settings from a search: "Quack" .73)."""
    m = Mix(.3 + n * gap)
    for i in range(n):
        D_ = d * (1 - .12 * i); N = int(D_ * SR); t = np.arange(N) / SR; u = t / D_; f = k * f0 * (1 + up * np.sin(np.pi * np.minimum(1, u / .5)) * .5) * (1 - fall * u ** 2) * (1 - .04 * i); ph = np.cumsum(f) / SR; g = np.random.default_rng(seed + i); s = np.tanh((2 * (ph % 1) - 1) * drv); s = s * (1 + am * np.sign(np.sin(2 * np.pi * rate * t))) + nz * g.normal(0, 1, N); y = a1 * reson(s, f1 * k, b1) + a2 * reson(s, f2 * k, b2) + a3 * reson(s, f3, b3); y = p46(y) * np.clip(t / .012, 0, 1) * np.clip((D_ - t) / rel, 0, 1) ** .7; m.add(y, .02 + i * gap, .8 * (1 - .15 * i), 0)
    return m.b
def housegroan47(d=1.8, seed=1):
    """Every board in the house turns over."""
    m = Mix(d + .6); m.add(p46(deep_groan(d, 74, 44, seed, .5)), 0, .60, 0); r = np.random.default_rng(seed); [m.add(p46(woodcreak(r.uniform(.4, .8), r.uniform(90, 200), r.uniform(380, 760), 7827 + i)), r.uniform(0, max(.1, d - .6)), r.uniform(.10, .24), r.uniform(-.6, .6)) for i in range(7)]; return m.b
def hillcomes47(d=2.2, seed=18):
    """All of it at once."""
    n = int(d * SR); m = Mix(d + .1); m.add(p46(avalanche(d + .3, 1.0, seed))[:n], 0, .8, 0); m.add(p46(rockfall(d, 5))[:n], .05, .5, 0); m.add(p46(boom(1.8, 34)), .02, .7, 0); r = np.random.default_rng(seed); [m.add(p46(crack45(60 + i)), r.uniform(.15, d - .4), r.uniform(.10, .30), r.uniform(-.7, .7)) for i in range(5)]; return m.b[:n]
def bounce47(d=1.8):
    """A ball that rolls over a wooden floor, slowly, and nobody has touched it."""
    n = int(d * SR); r = np.random.default_rng(2); t = np.arange(n) / SR; w = filt(r.normal(0, 1, n), [90, 420], 'band'); x = p46(w) * (.35 + .65 * np.abs(np.sin(np.pi * np.cumsum(1.2 + 2.2 * t / d) / SR)) ** 2); return x * np.interp(t, [0, d * .3, d], [.15, .7, 1.0])
if __name__ == '__main__':
    import soundfile as sf; from whatis import whatis
    for nm, x in (('waltz', plumb47(0, 24)), ('cemb', plumb47(0, 24, bass_=0, comp=0)), ('sag', plumb47(0, 24, sag=45)), ('slip', slip47()), ('nailin', nailin47()), ('nailout', nailout47()), ('quack', quack47()), ('groan', housegroan47()), ('hill', hillcomes47()), ('ball', bounce47())):
        x = np.asarray(x); print(nm, x.shape, whatis(x)[:5]); sf.write(f'out/{nm}47.wav', (x / np.abs(x).max() * .7).astype(np.float32), SR)
