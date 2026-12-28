"""Sounds for Night 39. The tune (`cone39`) belongs to the ice cream truck three streets away, and it is our own: every bar falls a third, waits, climbs three half steps and drops. Four bars of eight eighths, D major by day,
D minor at night. `truck39` puts it through the horn on the roof. Ash is not snow, one can hear it: `ash39` is a hush with grains of glass in it. `bigair39`: one breath of somebody ten feet tall. `radio39_`: a serious man on a small radio."""
import math
from sound_seacave import *
from sound_run import lighttune, LIGHT
from sound_raft import squelch, radioair
from sound_rollbed import barefoot
from sound_band import bassdrum
from sound_fjord import strings, pizz
from sound_put import choir7
def p39(x): x = np.asarray(x, np.float64); return x / (np.abs(x).max() + 1e-9)
CONE = ((0, 81, 1), (1, 78, 2), (3, 79, 1), (4, 80, 1), (5, 81, 2), (7, 74, 1), (8, 83, 1), (9, 79, 2), (11, 81, 1), (12, 82, 1), (13, 83, 2), (15, 76, 1), (16, 85, 1), (17, 81, 2), (19, 83, 1), (20, 85, 1), (21, 86, 2), (23, 81, 1), (24, 79, 1), (25, 78, 1), (26, 76, 1), (27, 73, 1), (28, 74, 4))      # eighth, note, eighths
LOWC = ((38, 62, 66), (43, 59, 62), (45, 61, 64), (38, 62, 66)); LOWM = ((38, 62, 65), (43, 58, 62), (45, 61, 64), (38, 62, 65))
def cone39(b0=0, b1=4, e=.15, lead='mbox', minor=False, low=1.0, comp=1.0, up=0, seed=1, wet=.22, tail=1.6, bend=None):
    """Bars b0 to b1 (round and round). lead: mbox, uke, harp, glass, pizz, marimba, whistle, clar, tuba."""
    m = Mix((b1 - b0) * 8 * e + tail); r = np.random.default_rng(seed); fx = lambda k: k - 1 if minor and k % 12 in (6, 11, 1) and k != 73 else k
    V_ = {'mbox': lambda k, d: mbox(m2(k), 1.3), 'uke': lambda k, d: uke(m2(k - 12), .9, k), 'harp': lambda k, d: harp(m2(k), 1.5, k), 'glass': lambda k, d: glass(m2(k), 1.8), 'pizz': lambda k, d: pizz(k - 12, .5, k), 'marimba': lambda k, d: marimba(m2(k), .8, .45, k), 'whistle': lambda k, d: whistle(m2(k + 5) if False else m2(k + 12), d * .95, k), 'clar': lambda k, d: clar(m2(k - 12), d * .95, seed=k), 'tuba': lambda k, d: tuba(m2(k - 36), min(.7, d))}
    for b in range(b0, b1):
        t0 = (b - b0) * 8 * e
        if lead: [m.add(p39(V_[lead](fx(k) + up, l * e)) * .55, t0 + (q - 8 * (b % 4)) * e + r.uniform(0, .006), 1.0, .15 * math.sin(q)) for q, k, l in CONE if 8 * (b % 4) <= q < 8 * (b % 4) + 8]
        C = (LOWM if minor else LOWC)[b % 4]
        if low: [m.add(p39(upright(m2(C[0] + (7 if i % 2 else 0)), .5, 3 + i)) * .42 * low, t0 + 4 * i * e, 1.0, -.05) for i in range(2)]
        if comp: [m.add(p39(pizz(k + 0, .3, 5 + i)) * .17 * comp, t0 + (2 + 4 * i) * e, 1.0, .3 - .3 * j) for i in range(2) for j, k in enumerate(C[1:])]
    return reverb(m.b, 1.8, .45, 5200, wet, 27)[:int(((b1 - b0) * 8 * e + tail) * SR)]
def truck39(x, far=.48):
    """Out of a horn on a roof, a little drunk (settings from a search: "Ice cream truck" .55, with cone39(e=.16, lead='marimba', low=0, comp=.6))."""
    y = np.asarray(x).mean(1) if np.asarray(x).ndim == 2 else np.asarray(x); n = len(y); t = np.arange(n) / SR; q = np.clip(np.arange(n) + SR * .0004 * np.sin(2 * np.pi * 1.1 * t), 0, n - 1); y = np.interp(q, np.arange(n), y); y = np.tanh(p39(filt(filt(y, 200, 'high'), 7000)) * 2.5) / 1.6; y = y + .49 * filt(y, [1100, 1900], 'band'); return reverb(np.stack([y, y], 1), 1.6, .42, lerp39(4200, 1800, far), .11 + .3 * far, 13)[:n]
def lerp39(a, b, t): return a + (b - a) * t
def ash39(d, seed=5, dens=4.0):
    """Ash that comes down: a hush, and now and then a grain of glass (more than a few a second, and it is a frying pan)."""
    r = np.random.default_rng(seed); n = int(d * SR); w = np.stack([filt(r.normal(0, 1, n), [2600, 8200], 'band') for _ in (0, 1)], 1); k = max(4, int(d * 3)); e = .75 + .25 * np.interp(np.arange(n), np.linspace(0, n, k), r.random(k)); y = w / np.abs(w).max() * .30 * e[:, None]
    for _ in range(int(d * dens)): i = r.integers(0, max(1, n - 900)); m = r.integers(120, 420); u = np.arange(m) / SR; g = np.sin(2 * np.pi * r.uniform(3400, 8800) * u) * np.exp(-u / r.uniform(.0008, .003)) * r.uniform(.1, 1) ** 2; p = r.uniform(.15, .85); y[i:i + m, 0] += g * (1 - p); y[i:i + m, 1] += g * p
    return y / np.abs(y).max()
def bigair39(out=True, d=1.6, seed=1, rum=.45):
    """One breath of somebody ten feet tall: the breath of an animal, slower, with a floor under it."""
    x = np.asarray(animal_breath(d * .82, out, seed)); x = x.mean(1) if x.ndim == 2 else x; n = int(d * SR); y = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x); t = np.arange(n) / n; e = np.clip(t / .16, 0, 1) * (1 - t) ** .9 if out else np.clip(t / .7, 0, 1) * np.clip((1 - t) / .14, 0, 1); lo = np.sin(2 * np.pi * np.cumsum(48 + 6 * np.sin(np.pi * t)) / SR) * e * (.6 + .4 * np.sin(2 * np.pi * 21 * t * d)); return reverb(p39(p39(y) + rum * lo), .9, .20, 4200, .14, 7)[:int((d + .3) * SR)]
SAID39 = 'This is a public safety announcement. There is ash in the air. Close all windows, and all doors. Stay where you are, until we say that it is safe.'
def radio39_(off=0.0, d=99.0, name='rad1', text=SAID39, voice='bm_george', air=.05):
    """A serious man on a small radio, from second `off` of what he says."""
    x = np.asarray(spoken('ep39', name, text, voice, 1.0)); x = x.mean(1) if x.ndim == 2 else x; x = p39(filt(filt(x, [420, 2900], 'band'), 380, 'high')); x = np.tanh(x * 2.5) / 1.6; x = x[int(off * SR):][:int(d * SR)]; a = np.asarray(radioair(len(x) / SR + .1, 3)); a = a.mean(1) if a.ndim == 2 else a; return x + air * p39(a)[:len(x)]
def powder39(d=.8, seed=2):
    """Stone on stone, round and round, until it is dust."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; w = filt(r.normal(0, 1, n), [700, 5200], 'band'); g = (.35 + .65 * np.abs(np.sin(2 * np.pi * 2.1 * t)) ** 1.6) * np.linspace(1, .45, n); y = p39(w) * g
    for _ in range(int(60 * d)): i = int(r.uniform(0, max(1, n - 700)) ** 1.0); u = np.arange(600) / SR; y[i:i + 600] += np.sin(2 * np.pi * r.uniform(900, 2600) * u) * np.exp(-u / .0025) * r.uniform(.2, .9) * (1 - i / n)
    return p39(y * np.clip(t / .02, 0, 1) * np.clip((d - t) / .08, 0, 1))
def paper39(d=.5, seed=1, k=1.0):
    """A newspaper in hands that shake."""
    r = np.random.default_rng(seed); n = int(d * SR); y = np.zeros(n); t = 0.0
    while t < d - .03: m = int(r.uniform(.010, .035) * SR); u = np.arange(m) / m; g = filt(r.normal(0, 1, m), [1500, 7500], 'band') * np.sin(np.pi * u) ** .7 * r.uniform(.25, 1); i = int(t * SR); q = min(m, n - i); y[i:i + q] += g[:q]; t += r.uniform(.018, .060) / k
    return p39(y)
if __name__ == '__main__':
    from whatis import whatis
    for k, x in dict(truck=truck39(cone39(0, 4, .16, 'marimba', low=0, comp=.6)), day=cone39(0, 4, .15, 'uke'), night=cone39(0, 4, .20, 'harp', True), whistle=cone39(0, 2, .14, 'whistle', low=0, comp=0), ash=ash39(3), breath=np.concatenate([bigair39(False, 1.5, 1), bigair39(True, 1.8, 2)]), radio=radio39_(0, 3.0), powder=powder39(1.0), paper=paper39(.8), dying=tape_stop(truck39(cone39(0, 2, .16, 'marimba', low=0, comp=.6)).mean(1)[:int(2.4 * SR)], 1.1)).items(): print(f'{k:8s}', whatis(np.asarray(x))[:5])
