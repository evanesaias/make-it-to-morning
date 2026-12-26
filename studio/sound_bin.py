"""Sounds of a corn bin (night 27): corn that runs, a crust that breaks, a steel room, wings, and a tune with a shaker full of corn in it."""
from sound_run import *

def cornflow(d, dens=700.0, seed=5, lo=1100.0, hi=7490.0, t0=.0012, t1=.0049, bed=.82, blo=435.0, bhi=6125.0, pw=3.0, a=.05, r=.08):
    """Corn runs over corn: a great many small hard taps, and the hiss that they make together. dens: taps a second. Settings from a search with the sound tagger ("Rain on surface" .75: that is what it is to somebody who cannot see it; pure sine taps were a jackhammer). A trickle: dens 90, bed .25."""
    q = np.random.default_rng(seed); n = int((d + .05) * SR); x = np.zeros(n); K = []
    for i in range(40): f = q.uniform(lo, hi); t = T(.030); K.append(filt(q.normal(0, 1, len(t)), [f * .75, min(20000, f * 1.35)], 'band') * np.exp(-t / q.uniform(t0, t1)) * np.clip(t / .0003, 0, 1))
    for tt in q.random(max(1, int(dens * d))) * d: k = K[q.integers(40)]; i = int(tt * SR); m = min(len(k), n - i); x[i:i + m] += k[:m] * q.uniform(.1, 1) ** pw
    x = x / np.sqrt((x ** 2).mean() + 1e-12); w = filt(q.normal(0, 1, n), [blo, bhi], 'band'); return (x + w / np.sqrt((w ** 2).mean()) * bed)[:int(d * SR)] * adsr(d, a, r) * .16
def cornburst(d=.7, seed=2, dens=700.0):
    """A handful of corn, thrown."""
    x = cornflow(d, dens, seed, a=.004, r=.03); return x * np.exp(-T(d)[:len(x)] / (d * .38)) * 1.6
def crustcrack(size=1.0, seed=1):
    """A crust of old corn breaks: dry, with something deep under it, and what falls down inside."""
    x = np.zeros((int(1.3 * SR), 2))
    def put(y, t, g): y = np.stack([y, y], 1) if y.ndim == 1 else y; i = int(t * SR); m = min(len(y), len(x) - i); x[i:i + m] += y[:m] * g
    put(snap(), 0, .8); put(crunch(.17), .0, .9); put(crunch(.17), .09, .5); put(woodcreak(.42, 170, 80, 60 + seed, .5, 10), .01, .55); put(blow(.5, seed, 60, 1300, .09), 0, .8 * size); put(boom(.8, 50), 0, .35 * size); put(cornburst(1.0, seed), .06, .7 * size); return x
def inbin(x, wet=.34, d=2.4):
    """The same thing inside a steel bin: it rings, and the wall answers twice."""
    y = x if x.ndim == 1 else x.mean(1); z = np.zeros(int((len(y) / SR + d) * SR) + 1); z[:len(y)] += y
    for t, g in ((.031, .42), (.052, -.30), (.083, .22)): i = int(t * SR); z[i:i + len(y)] += y * g
    z = z + .30 * reson(z, 318, 26) * .5 + .22 * reson(z, 507, 30) * .5; return reverb(z[:len(y) + int(.1 * SR)], d, .62, 4300, wet, 27)
def wingbeats(n=6, gap=.155, seed=3, size=1.0, up=True):
    """Big wings: air pushed down, feathers drawn up again. It is what one hears instead of steps."""
    q = np.random.default_rng(seed); x = np.zeros(int((n * gap + .4) * SR))
    for i in range(n):
        g = (1 - .09 * i) if up else (.55 + .09 * i); d = .115; w = filt(q.normal(0, 1, int(d * SR)), [170, 1500], 'band') * np.sin(np.pi * np.linspace(0, 1, int(d * SR)) ** .55) ** 1.4; k = int(i * gap * q.uniform(.94, 1.06) * SR); x[k:k + len(w)] += w * g * 1.5 * size
        v = filt(q.normal(0, 1, int(.06 * SR)), [1600, 6200], 'band') * np.sin(np.pi * np.linspace(0, 1, int(.06 * SR))) ** 2; j = k + int(.55 * gap * SR); x[j:j + len(v)] += v * g * .42 * size
    return x
def beak(g=1.0, seed=1):
    """A beak on a window pane."""
    return (stone(1900, .10, seed) * 1.1 + knock(640, .10)[:int(.10 * SR)] * .6) * g
C4_, D4_, E4_, F4_, Fs4_, G4_, A4_, B4_, C5_, Cs5_, D5_, Cs4_ = 261.6, 293.7, 329.6, 349.2, 370.0, 392.0, 440.0, 493.9, 523.3, 554.4, 587.3, 277.2
CORNT = ((D4_, 0, 2), (F4_, 2, 1), (G4_, 3, 1), (A4_, 4, 2), (G4_, 6, 1), (F4_, 7, 1), (G4_, 8, 2), (E4_, 10, 1), (C4_, 11, 1), (D4_, 12, 3), (A4_, 16, 1), (C5_, 17, 1), (A4_, 18, 1), (G4_, 19, 1), (F4_, 20, 2), (D4_, 22, 2), (C4_, 24, 1), (E4_, 25, 1), (G4_, 26, 1), (E4_, 27, 1), (D4_, 28, 3))      # our own, four bars in D: a farm where everything is fine
CORNC = {0: (73.42, (220.0, 293.7, 349.2)), 1: (65.41, (196.0, 261.6, 329.6)), 2: (87.31, (220.0, 261.6, 349.2)), 3: (55.0, (220.0, 277.2, 329.6))}      # Dm, C, F, A
CORNB = (0, 0, 1, 0, 2, 0, 1, 0)
def corntune(k0=0, k1=32, eighth=.19, lead='whistle', low=1.0, comp=1.0, shake_=1.0, major=False, shift=1.0):
    """The tune of the farm from eighth k0 to k1. lead: whistle, string, mbox, ep, bsn or None. The shaker is a tin with corn in it. major: the sun is up."""
    x = np.zeros((int(((k1 - k0) * eighth + 1.8) * SR), 2)); up = {F4_: Fs4_, C5_: Cs5_, C4_: Cs4_, 349.2: 370.0, 261.6: 277.2}
    def put(y, k, g=1.0, pan=0.0):
        i = int((k - k0) * eighth * SR); y = np.stack([y, y], 1) if y.ndim == 1 else y; m = min(len(y), len(x) - i)
        if m > 0 and i >= 0: x[i:i + m] += y[:m] * g * np.array([min(1, 1 - pan), min(1, 1 + pan)])
    for c in range(k0 // 32, -(-k1 // 32)):
        for f, p, n in CORNT:
            k = c * 32 + p; f = (up.get(f, f) if major else f) * shift
            if not (k0 <= k < k1): continue
            if lead == 'whistle': put(whistle(f * 4, n * eighth * .94, 1, .95), k, .26, .2)
            elif lead == 'string': put(string(f * 2, .8, .75, .992, 5), k, .42, .15)
            elif lead == 'mbox': put(mbox(f * 2, 1.3), k, .34, .15)
            elif lead == 'ep': put(epiano(f * 2, 1.3), k, .30, .15)
            elif lead == 'bsn': put(bassoon(f * .5, n * eighth * .8), k, .55, .1)
    for k in range(k0, k1):
        root, ch = CORNC[CORNB[(k % 32) // 4]]; q = k % 4
        if major: root, ch = {73.42: (73.42, (220.0, 293.7, 370.0)), 65.41: (55.0, (220.0, 277.2, 392.0)), 87.31: (98.0, (246.9, 293.7, 392.0))}.get(root, (root, ch))
        if low and q in (0, 2): put(upright(root * shift * (1 if q == 0 else 1.5), .5), k, .62 * low)
        if comp and q in (1, 3): [put(string(f * shift, .34, .45, .985, 9), k + .06 * i, .13 * comp, -.3 + .2 * i) for i, f in enumerate(ch)]
        if shake_: y = cornburst(.10, k % 7, 900) * (1, .45, .75, .45)[q]; put(y, k, .42 * shake_, .3)
    return x
MOTIF = ((A4_, 0), (F4_, 1), (G4_, 2), (D4_, 3))
def saysagain(beat=.16, voice='twangy', up=.5, g=1.0):
    """Four notes that come after every sentence from the hatch, always the same four, always the same way. Later one understands why."""
    x = np.zeros((int((4 * beat + 2.0) * SR), 2))
    for f, k in MOTIF: y = twangy(f * up, 1.5, 3) if voice == 'twangy' else mbox(f * up * 4, 1.3) * .8 if voice == 'mbox' else epiano(f * up * 2, 1.4); y = np.stack([y, y], 1) if y.ndim == 1 else y; i = int(k * beat * SR); m = min(len(y), len(x) - i); x[i:i + m] += y[:m] * g
    return x
