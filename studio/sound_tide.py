"""Sound for a sea that goes away and comes back (Night 29): the ebb as one long breath, the sea in a shell, water that trickles in from the side, mud that lets go and mud that does not, bare feet, a clarinet, a harp, and a tune in six that goes up and down like the tide."""
from sound_river import *
def norm(x, g=1.0): return x / (np.abs(x).max() + 1e-9) * g
def clar(f, d, vib=.004, breath=.05, bright=.5, seed=1):
    """A clarinet: almost only odd partials, a soft start and a little air."""
    r = np.random.default_rng(int(f) + seed); n = int(d * SR); t = np.arange(n) / SR; v = 1 + vib * np.sin(2 * np.pi * 5.1 * t) * np.clip((t - .18) / .25, 0, 1); ph = 2 * np.pi * np.cumsum(f * v) / SR; h = {1: 1.0, 2: .04, 3: .62 * (.6 + bright), 4: .05, 5: .30 * (.4 + 1.2 * bright), 6: .05, 7: .16 * (.3 + 1.4 * bright), 9: .10 * bright * 2, 11: .05 * bright * 2, 13: .03}
    x = sum(a * np.sin(ph * k + k * .7) for k, a in h.items() if f * k < 14000); e = np.clip(t / .028, 0, 1) ** 1.3 * np.clip((d - t) / .045, 0, 1) * (.86 + .14 * np.exp(-t / .12)); air = filt(r.normal(0, 1, n), [f * 1.5, min(9000, f * 9)], 'band') * breath * (.5 + 1.6 * np.exp(-t / .03)); return filt((x + air) * e, 5200) * .42
def harp(f, d=1.6, seed=1): return norm(string(f, d, .46, .9975, seed)) * .8 * np.clip((d - T(d)[:int(d * SR)]) / .08, 0, 1)[:int(d * SR)] if False else norm(string(f, d, .46, .9975, seed)) * .8
ARP = {'Dm': (146.83, 220.0, 293.66, 349.23, 293.66, 220.0), 'C': (130.81, 196.0, 261.63, 329.63, 261.63, 196.0), 'Bb': (116.54, 174.61, 233.08, 293.66, 233.08, 174.61), 'A': (110.0, 164.81, 220.0, 277.18, 220.0, 164.81), 'Gm': (98.0, 146.83, 196.0, 233.08, 196.0, 146.83), 'D': (146.83, 220.0, 293.66, 369.99, 293.66, 220.0), 'G': (98.0, 146.83, 196.0, 246.94, 196.0, 146.83), 'Bm': (123.47, 185.0, 246.94, 293.66, 246.94, 185.0), 'AM': (110.0, 164.81, 220.0, 277.18, 220.0, 164.81)}
D4, E4, F4, Fs, G4, A4, A3, Bb, B3, C4, Cs = 293.66, 329.63, 349.23, 369.99, 392.0, 440.0, 220.0, 233.08, 246.94, 261.63, 277.18
MINOR = (('Dm', ((D4, 0, 3), (A3, 3, 2), (D4, 5, 1))), ('C', ((E4, 0, 2), (F4, 2, 1), (E4, 3, 2), (C4, 5, 1))), ('Bb', ((D4, 0, 3), (Bb, 3, 3))), ('A', ((A3, 0, 5),)), ('Dm', ((A4, 0, 3), (F4, 3, 2), (E4, 5, 1))), ('Gm', ((D4, 0, 2), (E4, 2, 1), (F4, 3, 2), (G4, 5, 1))), ('A', ((E4, 0, 3), (Cs, 3, 3))), ('Dm', ((D4, 0, 5),)))
MAJOR = (('D', ((D4, 0, 3), (A3, 3, 2), (D4, 5, 1))), ('AM', ((E4, 0, 2), (Fs, 2, 1), (E4, 3, 2), (Cs, 5, 1))), ('Bm', ((D4, 0, 3), (B3, 3, 3))), ('AM', ((A3, 0, 5),)), ('D', ((A4, 0, 3), (Fs, 3, 2), (E4, 5, 1))), ('G', ((D4, 0, 2), (E4, 2, 1), (Fs, 3, 2), (G4, 5, 1))), ('AM', ((E4, 0, 3), (Cs, 3, 3))), ('D', ((D4, 0, 5),)))
def tidetune(k0=0, k1=12, e=.20, lead='clar', major=False, low=1.0, comp=1.0, up=1.0, seed=1):
    """The tune of the tide, from eighth k0 to eighth k1, six to a bar: the harp runs up and down, the clarinet walks on top of it. lead: clar, whistle, mbox or None."""
    BARS = MAJOR if major else MINOR; d = (k1 - k0) * e + 2.0; m = Mix(d)
    for k in range(k0, k1):
        ch, mel = BARS[(k // 6) % 8]; i = k % 6; t = (k - k0) * e; A = ARP[ch]
        if comp: m.add(harp(A[i] * up, 1.3, seed + i), t, .34 * comp * (1.15 if i == 0 else .8), .3 * np.sin(i))
        if low and i in (0, 3): m.add(upright(A[0] / 2 if A[0] > 104 else A[0], .55), t, .50 * low * (1 if i == 0 else .62), -.05)
        for f, s, l in mel:
            if s == i and lead: L_ = min(l, k1 - k) * e * .96; m.add({'clar': lambda: clar(f * up, max(.10, L_)), 'whistle': lambda: whistle(f * 2 * up, max(.12, L_), seed), 'mbox': lambda: mbox(f * 2 * up, 1.5) * .8}[lead](), t, .50, .12)
    return reverb(m.b, 1.4, .34, 5200, .20, 31)[:int(d * SR)]
def ebb(d=1.75, seed=40, out=True, lo=422.0, hi=2046.0, c1=.333, w1=.368, c2=.369, w2=.293, hs=.25, peb=.147, rum=1.0, tail=.51):
    """The sea goes: broad and near at first, then thinner and farther, with the pull of the pebbles in it (settings from a search: with more hiss it is a radio, with more rumble a volcano). out False: it comes."""
    r = np.random.default_rng(seed); n = int(d * SR); u = np.arange(n) / n; z = []
    for ch in (0, 1): im = np.zeros(n); k = int(d * 400); np.add.at(im, np.minimum(n - 1, (r.beta(2, 2.4, k) * n).astype(int)), r.exponential(1, k)); z.append((filt(r.normal(0, 1, n), [60, lo], 'band') * np.exp(-u / .35) * rum + filt(r.normal(0, 1, n), [lo, hi], 'band') * np.exp(-((u - c1) / w1) ** 2) + filt(r.normal(0, 1, n), [hi, 9000], 'band') * np.exp(-((u - c2) / w2) ** 2) * hs + filt(im, [1200, 5000], 'band') * peb) * np.clip(u / .03, 0, 1) * np.clip((1 - u) / tail, 0, 1))
    y = norm(np.stack(z, 1)); return y if out else y[::-1].copy()
def inshell(d, seed=6):
    """The sea in a shell: a small room that hums."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; w = r.normal(0, 1, n); x = sum(g * filt(w, [f * .94, f * 1.06], 'band') for f, g in ((520, 1), (870, .7), (1310, .45), (1900, .22))) * (.55 + .45 * np.sin(2 * np.pi * t / 2.6 - 1.2)); return norm(x)
def suck(d=.55, f0=210.0, f1=96.0, seed=3, wet=1.0):
    """Mud that holds on: a wet hollow sound that gets lower."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; u = t / d; f = f0 * (f1 / f0) ** u; ph = 2 * np.pi * np.cumsum(f * (1 + .10 * np.sin(2 * np.pi * 17 * t))) / SR; x = np.tanh(np.sin(ph) * 1.6 + .5 * np.sin(2.7 * ph)) * .5 + filt(r.normal(0, 1, n), [260, 1500], 'band') * (.30 + .8 * (np.sin(2 * np.pi * 23 * t + 2 * np.sin(2 * np.pi * 5 * t)) > .2)) * wet; x *= np.sin(np.pi * np.clip(u, 0, 1) ** .7) ** .8
    for _ in range(int(16 * d)): o = r.uniform(.02, d - .08); y = blip(r.uniform(180, 620), r.uniform(.03, .07)) * r.uniform(.2, .6); k = int(o * SR); m = min(len(y), n - k); x[k:k + m] += y[:m]
    return norm(filt(x, 3000))
def letgo(f=190.0, seed=2):
    """And lets go: thwop."""
    a = suck(.16, f * .8, f * 1.5, seed) * .55; b = sweep(f, f * 3.4, .10, 1.7) * decay(.10, .045) * 1.3; c = splat(.5, seed + 9, drops=14) * .5; x = np.zeros(int(.72 * SR)); x[:len(a)] += a; k = int(.13 * SR); x[k:k + len(b)] += b; x[k:k + len(c)] += c[:len(x) - k]; return x
def squish(seed=1, f=300.0, g=1.0, a=.018, t1=.076, t2=.022, th=.146, suc=981.0, sg=.35, gap=.191, bl=3):
    """One foot in wet sand: it goes in, and the sand lets it go again (settings from a search: without the second half it is a drum)."""
    f = f * 1.9; r = np.random.default_rng(seed); d = .34; t = T(d); x = norm(filt(r.normal(0, 1, len(t)), [f, f * 4.86], 'band') * np.clip(t / a, 0, 1) * np.exp(-np.maximum(0, t - a) / t1)); x += th * sweep(90, 55, d) * decay(d, .04) + sg * norm(filt(r.normal(0, 1, len(t)), [suc, suc * 2.6], 'band') * np.clip((t - gap) / .02, 0, 1) * np.exp(-np.maximum(0, t - gap - .02) / t2))
    for _ in range(bl): o = r.uniform(0, .2); y = blip(r.uniform(300, 1100), r.uniform(.015, .04)) * r.uniform(.1, .35); k = int(o * SR); m = min(len(y), len(x) - k); x[k:k + m] += y[:m]
    return norm(x) * g
