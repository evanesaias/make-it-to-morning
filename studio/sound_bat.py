"""Sounds for Night 48 (a bat in the bedroom, and who is scared of whom). `tango48`: the tune of the night, a tango for two who do not take their eyes off each other: his part is a bassoon, the bat's part is an accordion high up, and in the morning it stands in major. It ends like every tango, with two chords, and the first one is a bite. `dream48s`: the first bar of the same tune, slow and in major, for a harp, strings and a glass: his dream of a peach (so the dream is the same event, only nicer). `eek48`: one word of the bat. `rrrip48`: tape comes off a roll. `inbox48s`: anything that happens inside the box. `scoot48`: the box moves away. `juicy48`: a bite into a peach. `slam48`: a window. `flap48`: wings of skin. `growl48`: his stomach."""
import math
from sound_plumb import *
from sound_pole import acc8
from sound_tide import harp, clar, squish
from sound_river import woodblock, marimba
from sound_band import bassdrum, snare, glock, cymbals
from sound_shell import p46
TG48 = [69, None, 72, None, 76, None, 75, 76, None, None, 72, None, 69, None, None, None, 68, None, 71, None, 74, None, 73, 74, None, None, 71, None, 68, None, None, None, 64, None, 68, None, 71, None, 70, 71, 74, None, 72, None, 71, None, 69, 68, 69, None, None, 72, None, None, 76, None, 81, None, None, None, 76, None, None, None,
        74, None, 77, None, 81, None, 80, 81, None, None, 77, None, 74, None, None, None, 72, None, 76, None, 81, None, 80, 81, None, None, 76, None, 72, None, None, None, 71, None, None, 74, None, None, 77, None, 76, None, 74, None, 71, None, 68, None, 69, None, None, None, 68, None, 69, None, None, None, None, None, None, None, None, None]
CH48 = [(45, 57, 60, 64)] * 2 + [(40, 56, 59, 62)] * 4 + [(45, 57, 60, 64)] * 2 + [(50, 57, 62, 65)] * 2 + [(45, 57, 60, 64)] * 2 + [(40, 56, 59, 62)] * 2 + [(45, 57, 60, 64)] * 2
MAJ48 = {0: 1, 5: 1, 8: 0, 10: 0}
def maj48(m): return None if m is None else m + (1 if m % 12 in (0, 5) else 0)
def lead48(kind, m, d, seed=1):
    f = m2(m)
    if kind == 'acc': return acc8(m, d * .92, 9, .85, 5600, seed)
    if kind == 'acchi': return acc8(m + 12, d * .80, 12, .95, 6800, seed)
    if kind == 'bsn': return bassoon(f / 2, min(.42, d * .85))
    if kind == 'clar': return clar(f, d * .9)
    if kind == 'pizz': return pizz(m, min(.6, d + .12), seed % 5 + 1)
    if kind == 'mbox': return mbox(f * 2, 1.4)
    if kind == 'glock': return glock(f * 2, max(.4, d))
    if kind == 'str': return strings([m], d + .04, seed, 1.0, att=.03, rel=.12)
    return pluck(f, d)
def tango48(b0=0, b1=64, e=.130, lead=('bsn',), major=False, bass_=1.0, comp=1.0, up=0, clap_=0.0, wet=.16, tail=1.3, lg=1.0, seed=1):
    """Sixteenths b0 to b1 (eight to a bar, 128, then round again). Long, short short, long: the bass falls on 0, 3, 4 and 6."""
    D = (b1 - b0) * e; m = Mix(D + tail); q = maj48 if major else (lambda v: v); r = np.random.default_rng(seed)
    for K_ in range(int(b0), int(b1)):
        k = K_ % 128; t = (K_ - b0) * e; ch = [q(v) for v in CH48[k // 8]]; j = k % 8; n = TG48[k]
        if n is not None: L_ = next((i for i in range(1, 9) if TG48[(k + i) % 128] is not None), 8); [m.add(p46(lead48(v, q(n) + up, min(4, L_) * e, K_ * 2 + i + 1)), t + r.uniform(0, .005), .52 * lg / math.sqrt(len(lead)) * (1.0 if j in (0, 4) else .82), .18 * (-1) ** i) for i, v in enumerate(lead)]
        if bass_ and j in (0, 3, 4, 6): m.add(p46(upright(m2(ch[0] - 12 + (7 if j == 4 else 0) + 12), .42, 4)), t, bass_ * (.62 if j == 0 else .40 if j == 4 else .30), 0)
        if comp and j in (2, 6): [m.add(p46(pizz(v, .32, K_ + i)), t + .006 * i, .17 * comp, .28) for i, v in enumerate(ch[1:])]
        if clap_ and j in (4,): m.add(p46(snare(.10, K_ % 3 + 1)), t, .11 * clap_, -.2)
    return reverb(m.b, 1.4, .40, 5200, wet, 37)[:int((D + tail) * SR)]
def cadence48(gap=.30, major=False):
    """Cha. Cha."""
    m = Mix(1.8)
    for i, (t, ch, g) in enumerate(((0, (40, 52, 56, 59, 62, 68, 74), 1.0), (gap, (45, 57, 61 if major else 60, 64, 69), .60))): [(m.add(p46(pizz(v, .5, i + j + 1)), t, .30 * g, -.3 + .1 * j), m.add(p46(acc8(v, .13, 10, .85, 5200, j + 1)), t, .20 * g, .3 - .1 * j) if v > 50 else None) for j, v in enumerate(ch)]; m.add(p46(upright(m2(ch[0]), .6, 4)), t, .75 * g, 0); m.add(p46(snare(.12, i + 1)), t, .12 * g, 0)
    return reverb(m.b, 1.5, .45, 5200, .20, 41)
def dream48s(d, hit=None, sweet=1.0):
    """The dream lasts d seconds and stops dead (hit: when he bites)."""
    m = Mix(d + 1.0); [m.add(p46(harp(m2(v), 1.8, i + 1)), .012 + .045 * i, .30, -.5 + .08 * i) for i, v in enumerate((45, 52, 57, 61, 64, 68, 71, 73, 76, 80, 83, 85))]; m.add(p46(strings([57, 61, 64, 68, 71], d + .1, 5, .75, trem=0.0, att=.18, rel=.04)), 0, .34, 0); n = (69, 73, 76, 75, 76, 81); s = (d - .16) / len(n) if hit is None else (hit - .12) / len(n)
    [(m.add(p46(glass(m2(v + 12), 1.8)), .16 + s * i, .30 * sweet, .2), m.add(p46(strings([v], s * 1.2, i + 2, 1.1, att=.05, rel=.12)), .16 + s * i, .30, -.1)) for i, v in enumerate(n)]; y = reverb(m.b, 2.2, .7, 5600, .34, 43); n_ = int(d * SR); y = y[:n_]; f = int(.02 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None]; return y
def eek48(kind='eek', seed=1, k=1.0):
    """It is small, and its voice sits at the top of what we can hear."""
    r = np.random.default_rng(seed); W_ = {'eek': ((0, .16, 2300, 4100, 1.0),), 'no': ((0, .055, 3100, 2300, 1.0), (.085, .055, 3100, 2300, .95), (.17, .055, 3050, 2250, .9), (.255, .055, 3000, 2200, .85), (.34, .07, 2950, 2000, .8)), 'please': ((0, .08, 2100, 2700, .8), (.13, .17, 2300, 3500, .9)), 'hm': ((0, .12, 1900, 1650, .8),), 'aha': ((0, .06, 2000, 2300, .8), (.10, .16, 2700, 3700, 1.0)), 'oh': ((0, .20, 3300, 1700, .8),), 'chat': tuple((.07 * i, .045, r.uniform(2300, 3400), r.uniform(2000, 3600), r.uniform(.6, 1)) for i in range(7))}[kind]; D = max(a + d for a, d, *_ in W_) + .25; x = np.zeros(int(D * SR))
    for a, d, f0, f1, g in W_:
        n = int(d * SR); u = np.linspace(0, 1, n); f = k * (f0 + (f1 - f0) * np.sin(u * np.pi / 2)) * (1 + .035 * np.sin(2 * np.pi * 38 * u * d)); ph = 2 * np.pi * np.cumsum(f) / SR; y = np.sin(ph) + .42 * np.sin(2 * ph + .4) + .16 * np.sin(3 * ph) + .20 * filt(r.normal(0, 1, n), [2500, 9000], 'band'); i = int(a * SR); x[i:i + n] += y * g * np.clip(u / .10, 0, 1) * np.clip((1 - u) / .25, 0, 1)
    return p46(x)
def rrrip48(d=.42, seed=1, k=1.0):
    """Packing tape, pulled off its roll, and torn at the end."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; u = t / d; f = k * (150 + 190 * u ** 1.4) * (1 + .06 * np.interp(t, np.linspace(0, d, 40), r.normal(0, 1, 40))); ph = np.cumsum(f) / SR; am = (1 - (ph % 1)) ** 2.2; x = filt(r.normal(0, 1, n), [1100, 11000], 'band') * (.12 + am) + .5 * filt(r.normal(0, 1, n), [500, 2600], 'band') * am; x = x * np.clip(t / .02, 0, 1) * (.55 + .45 * u); s = filt(r.normal(0, 1, int(.06 * SR)), [1800, 12000], 'band') * decay(.06, .010) * 2.6; return p46(np.concatenate([x, s]))
def inbox48s(x, cut_=1500): x = np.asarray(x, np.float64); x = x if x.ndim == 1 else x.mean(1); return p46(.9 * filt(x, cut_) + .5 * filt(x, [280, 620], 'band'))
def scoot48(seed=1, d=.17):
    """Cardboard on wood, in a hurry."""
    m = Mix(d + .4); m.add(p46(rub(d, 260, 1900)), 0, .8, 0); m.add(p46(knock(150 + 12 * seed, .14)), 0, .40, 0); m.add(p46(knock(118, .16)), d - .02, .50, 0); return m.b
def juicy48(seed=1):
    """Skin, then a lot of juice."""
    m = Mix(.9); r = np.random.default_rng(seed); m.add(p46(filt(r.normal(0, 1, int(.05 * SR)), [900, 5200], 'band') * decay(.05, .014)), 0, .55, 0); m.add(p46(squish(seed) if squish.__code__.co_argcount else squish()), .012, .8, 0); m.add(p46(thump(92)), .005, .35, 0); m.add(p46(slurp(.30)), .13, .22, 0); return m.b
def slam48():
    """The window comes down."""
    m = Mix(1.2); m.add(p46(rub(.10, 400, 3000)), 0, .3, 0); m.add(p46(knock(120, .22)), .09, 1.0, 0); m.add(p46(thump(64)), .09, .8, 0); m.add(p46(dishes(.35, 6, 3)), .11, .16, .2); m.add(p46(click(1700)), .30, .30, 0); return m.b
def flap48(d=1.0, rate=11.0, seed=1):
    """Wings of skin, not of feathers."""
    r = np.random.default_rng(seed); m = Mix(d + .2); t = 0.0
    while t < d - .05: n = int(.055 * SR); y = filt(r.normal(0, 1, n), [220, 2400], 'band') * np.hanning(n) ** .7 + .7 * filt(r.normal(0, 1, n), 420) * np.hanning(n); m.add(p46(y), t, .8 * r.uniform(.8, 1), .1); t += 1 / rate * r.uniform(.92, 1.08)
    return m.b
def growl48(seed=1, d=.62): y = tummy(d, 66.0 + 8 * seed, seed + 2); return p46(filt(y, 60, 'high'))
def fanair48(d, seed=3):
    """A ceiling fan that has a little knock in it."""
    n = int(d * SR); r = np.random.default_rng(seed); t = np.arange(n) / SR; x = filt(r.normal(0, 1, n), [90, 700], 'band') * (.62 + .38 * np.sin(2 * np.pi * 2.1 * t) ** 2); m = Mix(d); m.add(p46(x), 0, .7, 0); [m.add(p46(tick(700)), .952 * i + .2, .035, .2) for i in range(int(d / .952))]; return m.b

def TAPE48(seed=0, P=dict(d=.4282, f0=283, f1=254, pw=1.0319, jit=.2841, sh=7.9015, dc=.236, lo=3490, hi=13406, mid=1.265, mh=4425, cr=69, cg=1.6, att=.1007, env=1.0, sd=.04, sn=.4547), k=1.0):
    """Packing tape off its roll (settings from a search: Tearing, Zipper, Crumpling .22 together, everything by hand was static)."""
    r = np.random.default_rng(3 + seed); d = P['d'] * (1 + .12 * (seed % 3)); n = int(d * SR); t = np.arange(n) / SR; u = t / d; m = int(60 * d) + 3; f = k * (1 + .06 * (seed % 3)) * (P['f0'] + (P['f1'] - P['f0']) * u ** P['pw']) * (1 + P['jit'] * np.interp(t, np.linspace(0, d, m), r.normal(0, 1, m))); ph = np.cumsum(f) / SR; am = (1 - (ph % 1)) ** P['sh']
    x = filt(r.normal(0, 1, n), [P['lo'], P['hi']], 'band') * (P['dc'] + am) + P['mid'] * filt(r.normal(0, 1, n), [400, P['mh']], 'band') * am; ck = np.zeros(n)
    for i in range(int(P['cr'] * d)): j = int(r.random() * (n - 400)); L_ = int(r.uniform(60, 380)); ck[j:j + L_] += filt(r.normal(0, 1, L_ + 80), [1200, 9000], 'band')[:L_] * np.hanning(L_) * r.uniform(.3, 1)
    x = (x + P['cg'] * ck * 3) * np.clip(t / P['att'], 0, 1) * (1 - P['env'] + P['env'] * u); s = filt(r.normal(0, 1, int(.09 * SR)), [1500, 12000], 'band') * decay(.09, P['sd']) * P['sn']; return p46(np.concatenate([x, s]))
def BITE48s(seed=1):
    """Teeth go through a skin, and then it is soft: a dozen small cracks in a tenth of a second, and the wet part."""
    from sound_tent import chewing
    r = np.random.default_rng(seed); m = Mix(.8); x = np.zeros(int(.16 * SR))
    for i in range(16): j = int(r.random() ** 1.5 * .10 * SR); L_ = int(r.uniform(.002, .009) * SR); x[j:j + L_] += filt(r.normal(0, 1, L_ + 100), [900 + 60 * i, 7800], 'band')[:L_] * np.hanning(L_) * r.uniform(.35, 1)
    m.add(p46(x), 0, .85, 0); m.add(p46(sweep(190, 90, .05) * decay(.05, .02)), 0, .55, 0); m.add(p46(chewing(.40, 5.0, seed + 3)), .07, .60, 0); return m.b

def ZIP48(seed=0):
    """What one hears in the film: the crackle of the tape, the rasp of the roll under it, and the snap at the end, pressed together until it is as loud as it is in a quiet house."""
    m = Mix(.75); m.add(p46(np.tanh(3.2 * TAPE48(seed))), 0, .62, 0); m.add(p46(np.tanh(2.0 * rrrip48(.40 + .04 * (seed % 3), seed + 1, 1 + .10 * (seed % 3)))), .02, .42, 0); m.add(p46(tear(.16, seed + 2)), .40 + .04 * (seed % 3), .5, 0); return m.b
