"""Sounds for Night 35 (a rattlesnake in a backpack): her rattle, near (`rattler`, "Snake" .86 to the tagger) and through cloth (`through35`); a slow walk for a guitar with a spring in its amplifier, a double bass and a rattle that has the last word in every line (`snaketune`);
a small owl that asks the same thing as the bag, a mitten that is blown up, a voice from a phone at the bottom of a backpack (`bagged35`) and from the same phone when the bag is open (`phone35`), a body that slides through grass."""
from sound_eye import *
from sound_booth import earpiece
from sound_lake import hum6

def rattler(d=1.0, rate=37.0, jit=.40, lo=5500, hi=8900, res=4610, q=312, ring=.0022, body=0.0, seed=50, att=.03, rel=.085, dep=1.13, tone_=1.09):
    """Loose rings of horn that hit each other. (Settings from a search with the sound tagger: 6,800 tries, "Snake" .86. Regular beats are a machine to it, so they are not.)"""
    r = np.random.default_rng(seed); n = int(d * SR); x = np.zeros(n + 4800); t0 = 0.0; k = 0
    while t0 < d:
        L_ = int(r.uniform(.6, 1.4) * ring * 5 * SR); b = r.normal(0, 1, L_) * np.exp(-np.arange(L_) / SR / ring); i = int(t0 * SR); x[i:i + L_] += b * (1 if k % 2 == 0 else 1 - .45 * dep) * r.uniform(.6, 1); t0 += max(.004, r.normal(1, jit) / rate) * (.5 if r.random() < .06 else 1); k += 1
    x = x[:n]; w = r.normal(0, 1, n) * .05; y = filt(x + w * np.abs(x).max(), [lo, hi], 'band') + tone_ * reson(x, res, q) / 3 + (body * filt(x, [1100, 2600], 'band') if body else 0); y = y / (np.abs(y).max() + 1e-9); return np.tanh(y * 1.6) * adsr(d, min(att, d * .3), min(rel, d * .5))[:n]
def tss(d=.13, seed=50): return rattler(d, seed=seed, att=.006, rel=d * .6)
def through35(x, f=1500): return filt(filt(x, f), f) * 1.0 + .10 * x      # through a zipper and two layers of cloth
def bagged35(x): y = earpiece(x); return filt(filt(y, 2500), 210, 'high') + .34 * filt(y, [2300, 5200], 'band') + .10 * filt(x, [3300, 7000], 'band')
def phone35(x): y = earpiece(x); return y + .25 * filt(y, [1500, 3300], 'band')
TUNE35 = [(0, 1, 52), (1, .5, 55), (1.5, .5, 57), (2, 1, 59), (4, 1, 59), (5, .5, 57), (5.5, .5, 55), (6, 1, 52), (8, 1, 52), (9, .5, 55), (9.5, .5, 57), (10, 1, 62), (12, .5, 60), (12.5, .5, 59), (13, .5, 57), (13.5, .5, 55), (14, 1, 54),
          (16, 1, 64), (17, .5, 62), (17.5, .5, 59), (18, 1, 62), (20, 1, 60), (21, .5, 59), (21.5, .5, 57), (22, 1, 59), (24, .5, 57), (24.5, .5, 55), (25, .5, 54), (25.5, .5, 55), (26, .5, 57), (26.5, .5, 54), (27, 1, 51), (28, 2, 52)]
BASS35 = (40, 47, 40, 43, 40, 47, 36, 35, 40, 47, 36, 43, 33, 35, 40, 40)      # two for every four beats
def maj35(m): return m + 1 if m % 12 in (7, 2, 0) else m
def snaketune(k0=0, k1=32, beat=.42, lead=1.0, low=1.0, answer=1.0, foot=.5, major=False, up=0, seed=1, tail=1.4, wet=.20, swing=.10):
    """Beats k0 to k1. Three beats belong to the guitar, on the fourth the snake answers: tss, tss. answer: how loud (0: it has nothing to say)."""
    m = Mix((k1 - k0) * beat + tail); mm = lambda q: m2((maj35(q) if major else q) + up); sw = lambda b: (b - k0) * beat + (swing * beat if (b * 2) % 2 == 1 else 0)
    for a, l, q in TUNE35:
        for j in (0, 32):
            if k0 <= a + j < k1 and lead: m.add(twangy(mm(q), max(.5, l * beat * 2.2), seed + int(a * 2), wet), sw(a + j), .52 * lead, .12)
    for i in range(2 * 16):
        b = i * 2
        if k0 <= b < k1 and low: m.add(upright(mm(BASS35[i % 16]), .7, i + seed), (b - k0) * beat, .50 * low, -.08)
        if k0 <= b + 1 < k1 and foot: m.add(filt(thump(92), 900) * .8, (b + 1 - k0) * beat, .16 * foot, .05)
    for b in range(0, 64, 4):
        for d_ in (3, 3.5):
            if k0 <= b + d_ < k1 and answer: x = tss(min(.15, beat * .45), 50 + (b // 4) % 3); m.add(x / np.abs(x).max(), sw(b + d_), .085 * answer * (1 if d_ == 3 else .75), .35)
    return m.b
def owlasks(f=312.6, d1=.3475, gap=.2, d2=.26, fall=.817, breath=.55, h2=.43, low=.903, vib=2.68, rnd=.834, wet=.193):
    """Hoo, hoo. (Settings from a search: "Owl" .92, "Hoot" .76.)"""
    def h(f_, d): n = int(d * SR); t = np.arange(n) / SR; k = t / d; fr = f_ * (1 - rnd * .3 * np.exp(-t / .025)) * (fall + (1 - fall) * np.sin(np.pi * np.clip(k * 1.05, 0, 1))) * (1 + vib * .02 * np.sin(2 * np.pi * 7 * t)); ph = 2 * np.pi * np.cumsum(fr) / SR; return (np.sin(ph) + h2 * np.sin(2 * ph) + breath * filt(white(d), [f_ * .7, f_ * 1.6], 'band', 1)[:n]) * adsr(d, min(.05, d * .3), min(.14, d * .5))
    x = np.concatenate([h(f, d1), np.zeros(int(gap * SR)), h(f * low, d2)]); return reverb(x, 1.2, .3, 3200, wet, 12)
def blownup(d=.34, f0=700.0, seed=3, big=0.0):
    """One breath into a rubber thing: air that gets tighter, and a creak at the end."""
    n = int(d * SR); r = np.random.default_rng(seed); w = r.normal(0, 1, n); k = np.linspace(0, 1, n); a = filt(w, [500, 1500], 'band') * (1 - k) + filt(w, [1200, 4200], 'band') * k; a = a / np.abs(a).max() * np.sin(np.pi * k ** .8) ** .7; q = squeaky(min(.16, d * .5), f0, seed); a[-len(q):] += q / np.abs(q).max() * (.45 + .3 * big); return a
def slither(d=1.9, seed=24, lo=398, hi=6482, rate=2.15, deep=.40, ru=.877, rlo=3103, rhi=4586, dens=800):
    """A long body goes through dry grass, in waves."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; e = 1 - deep + deep * np.clip(np.sin(2 * np.pi * rate * t + .4), 0, 1) ** 1.5; x = filt(r.normal(0, 1, n), [lo, hi], 'band') * e; q = rustle(d + .02, seed + 60, rlo, rhi, dens)[:n]; y = x / np.abs(x).max() * (1 - ru) + q / (np.abs(q).max() + 1e-9) * ru * (.4 + .6 * e); return y * adsr(d, .12, .3)[:n]
def dial35(i, d=.10): a, b = ((852, 1477), (697, 1209), (697, 1209))[i]; return dtmf(a, b, d)
