"""Sounds for Night 49 (a walk home of twelve minutes). A twelve-bar blues in G, one bar for each streetlight (`blues49`). At night it is in minor and starts with nothing but a bass; every neighbor who opens brings his own instrument (a harmonica, the drums, a piano), and because the last two streetlights are broken, it stops after bar ten. The last two bars come the next evening, when the two lights go on, and they lead back to the first note. The bridge to story.md: the six notes of the light begin on D, so they lie on top of the G that is missing. `piano49`: an upright piano in a warm kitchen."""
import math
from sound_more import *
from sound_fjord import strings, pizz
from sound_put import harmonica
from sound_band import wind, bassdrum, snare, cymbals, glock
from sound_run import lighttune
from sound_white import snowstep41, gust41
from mixkit import Kit, two, unit, cut, at_pitch
def p49(x): x = np.asarray(x, np.float64); return x / (np.abs(x).max() + 1e-9)
def m2(m): return 440.0 * 2 ** ((m - 69) / 12)
def piano49(m, d=.9, hard=.6, seed=1):
    """One key of an old upright piano: two strings that do not quite agree, and the felt of the hammer."""
    f = m2(m); L_ = d + .18; t = T(L_); r = np.random.default_rng(int(m) * 7 + seed); y = 0; B = .00035 * (1 + max(0, m - 60) * .06)
    for cents_ in (-2.6, 2.2):
        for k in range(1, 15):
            fk = f * 2 ** (cents_ / 1200) * k * math.sqrt(1 + B * k * k)
            if fk > 9500: break
            y = y + np.sin(2 * np.pi * fk * t + r.uniform(0, 6.28)) * (1 / k ** (1.55 - .5 * hard)) * np.exp(-t * (.9 + .55 * k + f / 520)) * (.35 + .65 * abs(math.sin(math.pi * k / 7.6)))
    n = filt(r.normal(0, 1, len(t)), [180, 1900], 'band') * np.exp(-t / .012) * .55; return p49((y + n) * np.clip(t / .0025, 0, 1) * np.where(t < d, 1, np.exp(-(t - d) / .045)))
MIN49 = ((43, 46, 50, 53), (48, 51, 55, 51), (43, 46, 50, 53), (55, 53, 50, 46), (48, 51, 55, 56), (58, 56, 55, 51), (43, 46, 50, 53), (55, 53, 50, 46), (50, 54, 57, 54), (48, 51, 55, 51), (43, 46, 48, 49), (50, 48, 45, 42))
MAJ49 = ((43, 47, 50, 52), (48, 52, 55, 52), (43, 47, 50, 52), (53, 52, 50, 47), (48, 52, 55, 57), (58, 57, 55, 52), (43, 47, 50, 52), (55, 52, 50, 47), (50, 54, 57, 54), (48, 52, 55, 51), (43, 47, 48, 49), (50, 48, 45, 42))
CHM49 = {'I': (58, 62, 65), 'IV': (58, 60, 63), 'V': (54, 60, 62)}; CHJ49 = {'I': (59, 62, 65), 'IV': (58, 60, 64), 'V': (54, 60, 62)}
FORM49 = ('I', 'IV', 'I', 'I', 'IV', 'IV', 'I', 'I', 'V', 'IV', 'I', 'V')
# what the band sings in the morning: (bar, beat of four, how many beats, note). Three times the same question, and an answer that goes down the stairs
TUNE49 = ((0, 0, 1, 71), (0, 1, 1, 74), (0, 2, 2, 76), (1, 0, 1, 76), (1, 1, 1, 74), (1, 2, 1.5, 72), (2, 0, 1, 71), (2, 1, 1, 74), (2, 2, 2, 79), (3, 0, 1, 77), (3, 1, 1, 74), (3, 2, 1.5, 71), (4, 0, 1, 72), (4, 1, 1, 76), (4, 2, 2, 79), (5, 0, 1, 81), (5, 1, 1, 79), (5, 2, 1.5, 76), (6, 0, 1, 74), (6, 1, 1, 71), (6, 2, 2, 74), (7, 0, 1, 71), (7, 1, 1, 69), (7, 2, 1.5, 67), (8, 0, 1, 78), (8, 1, 1, 78), (8, 2, 1, 81), (8, 3, 1, 78), (9, 0, 1, 76), (9, 1, 1, 76), (9, 2, 1, 79), (9, 3, 1, 76), (10, 0, 1, 74), (10, 1, 1, 71), (10, 2, 1, 72), (10, 3, 1, 73), (11, 0, 1.6, 74), (11, 2, 1.4, 69))
def blues49(b0, b1, bar=2.377, bass_=1.0, drums=0.0, keys=0.0, lead=(), major=False, snap_=0.0, brush_=0.0, seed=1, tail=1.4, wet=.16, end=None):
    """Bars b0 to b1 (0 to 12, then round again). bar: seconds for four beats. drums, keys, bass_, snap_, brush_: how loud; lead: who plays the tune ('trumpet', 'clar', 'harp', 'keys'). Two channels."""
    D = (b1 - b0) * bar; m = Mix(D + tail); q = bar / 4; W_ = MAJ49 if major else MIN49; CH_ = CHJ49 if major else CHM49; r = np.random.default_rng(seed); fast = bar < 1.4; sw = 0 if fast else .16; at = lambda b: (b - b0) * bar; ok = lambda t: -.001 <= t < D - .01
    for B in range(int(math.floor(b0)), int(math.ceil(b1))):
        k = B % 12
        for i in range(4):
            t = at(B + i / 4)
            if not ok(t): continue
            if bass_: m.add(p49(upright(m2(W_[k][i]), min(.62, q * 1.05), 3)), t, .60 * bass_, -.04); (m.add(p49(upright(m2(W_[k][i]), .16, 3)), t + q * (.5 + sw), .22 * bass_, -.04) if not fast and i == 3 else None)
            if snap_ and i % 2: m.add(p49(snap()), t, .16 * snap_, .18)
            if brush_: m.add(p49(filt(white(.16), [2200, 8000], 'band') * adsr(.16, .03, .10)), t, (.10 if i % 2 else .06) * brush_, .14)
            if drums:
                if i % 2 == 0: m.add(p49(bassdrum(.8, .5, 2)), t, .40 * drums, 0)
                else: m.add(p49(snare(.16, B * 4 + i, .3)), t, .26 * drums, .05)
                m.add(p49(tss49(.10, i)), t, .10 * drums, .24)
                if not fast or i % 2: m.add(p49(tss49(.06, i + 4)), t + q * (.5 + sw), .065 * drums, .24)
            if keys and (i % 2 == 1 or (not fast and i == 0)):
                h = .5 + sw if i == 1 and not fast else 0; [m.add(piano49(n, q * (.42 if i else .8), .5, n), t + q * h + .006 * j, .155 * keys, -.22) for j, n in enumerate(CH_[FORM49[k]])]
    N = [(at(B * 12 + b + s / 4), L_ * q, n) for B in range(int(b0 // 12), int(b1 // 12) + 1) for b, s, L_, n in TUNE49 if ok(at(B * 12 + b + s / 4))]; N = [(t, L_, n if major else {71: 70, 76: 77 if n == 76 and False else 75, 81: 80, 78: 78}.get(n, n)) for t, L_, n in N]
    for v in lead:
        if v in ('trumpet', 'clar', 'bone'): y = wind([(t, L_, n - (12 if v == 'bone' else 0), .9) for t, L_, n in N], D + .3, v, .0, seed); m.add(p49(y), 0, .52, .14)
        elif v == 'harp': y = harmonica([(t, L_ * .92, n) for t, L_, n in N], seed, .8, .2); m.add(p49(y), 0, .50, -.16)
        else: [m.add(piano49(n, L_ * .9, .8, n), t, .34, -.12) or m.add(piano49(n + 12, L_ * .9, .6, n), t, .13, -.12) for t, L_, n in N]
    return reverb(m.b, 1.3, .30, 4200, wet, 7)[:int((D + tail) * SR)]
def tss49(d=.10, seed=1): r = np.random.default_rng(40 + seed); return filt(r.normal(0, 1, int(d * SR)), 7200, 'high') * decay(d, d * .32)
def riff49(notes, who='harp', q=.594, seed=1, wah=.8):
    """A few notes by one of them, for a gap between two sentences. notes: (beat, beats, note)."""
    if who == 'harp': return harmonica([(b * q, d * q, n) for b, d, n in notes], seed, wah, .25)
    if who == 'keys': D = max(b + d for b, d, _ in notes) * q + .8; m = Mix(D); [m.add(piano49(n, d * q, .75, n), b * q, .5, -.1) for b, d, n in notes]; return reverb(m.b, 1.1, .25, 4200, .14, 9)
    D = max(b + d for b, d, _ in notes) * q + .3; return wind([(b * q, d * q, n, .9) for b, d, n in notes], D, who, 0, seed)
def fill49(q=.231, n=6, seed=3):
    """The drums say that something is about to begin."""
    m = Mix(n * q + .4); [m.add(p49(snare(.14, seed + i, .1)), i * q + dt, .30 + .07 * i, (-.2, .2)[i % 2]) for i in range(n) for dt in ((0,) if i % 3 else (0, q * .5))]; m.add(p49(bassdrum(1.0, .5, 2)), 0, .6); return m.b
def dies49(d=.55, seed=2):
    """A lamp and a band that both lose their electricity."""
    return p49(power_down(d, 98.0, seed)) * .8 + np.pad(p49(zap(min(.3, d), seed)) * .22, (0, max(0, int(d * SR) - len(zap(min(.3, d), seed)))))[:len(power_down(d, 98.0, seed))]
def needles49(d, gap=.209, seed=1):
    """Two knitting needles."""
    r = np.random.default_rng(seed); x = np.zeros(int((d + .1) * SR))
    for i in range(int(d / gap)): c_ = p49(tick(2500 + 500 * (i % 2)) * .6 + np.pad(click(3200), (0, int(.06 * SR) - int(.03 * SR)))[:len(tick(2500))]); k = int((i * gap + r.uniform(0, .008)) * SR); m = min(len(c_), len(x) - k); x[k:k + m] += c_[:m] * r.uniform(.7, 1)
    return x
def snowwalk49(i=0, snow_=.30, d=.6):
    """One step on dry snow: a soft heel, the sole a moment later, and a few grains that break. More grains than this is a fire to the tagger, a harder heel is a hammer."""
    from sound_band import foot4, sole4
    r = np.random.default_rng(i + 1); y = np.zeros(int(d * SR))
    def put(a, t, g): a = np.asarray(a, float); a = p49(a.mean(1) if a.ndim == 2 else a); k = int(t * SR); m = min(len(a), len(y) - k); y[k:k + m] += a[:m] * g
    def grains(w, n, lo, hi):
        x = np.zeros(int((w + .05) * SR))
        for t0 in w * r.random(n): L_ = int(r.uniform(.002, .007) * SR); k = int(t0 * SR); g = r.normal(0, 1, L_) * np.exp(-np.arange(L_) / (L_ * .3)) * r.uniform(.3, 1); m = min(L_, len(x) - k); x[k:k + m] += g[:m]
        return filt(x, [lo, hi], 'band')
    put(foot4(r, i % 2), 0, 1); put(sole4(r, i % 2), .13, .6); put(grains(.13, 40, 700, 4200), .01, snow_); put(grains(.10, 28, 910, 5040), .13, snow_ * .8); return p49(y)
def nosehonk49(d=.38, k=1.0):
    """A horn with a rubber ball: what a red nose sounds like. From a search with the tagger (horn .75)."""
    t = T(d); f = 421 * k * (1 - .0286 * np.exp(-t / .03)) * (1 - .0186 * t / d); ph = np.cumsum(f) / SR % 1; y = np.where(ph < .133, 1.0, -1.0) * .6 + (2 * ph - 1) * .4; y = np.tanh(filt(y, [686, 6344], 'band') * 2.64); y = y + 4.0 * filt(y, [2083 * .85, 2083 * 1.15], 'band'); n = filt(np.random.default_rng(1).normal(0, 1, len(t)), [600, 5000], 'band') * .03; return p49((y + n) * adsr(d, .008, .04))
def doorcreak49(d=.568, seed=3):
    """A door that is not opened often: a hinge that sticks and slips, faster in the middle. From two searches with the tagger; slower than this it is a frog."""
    n = int(d * SR); r = np.random.default_rng(seed); t = np.arange(n) / SR; k = np.interp(t, np.linspace(0, d, 5), (100.0, 175.4, 236.1, 245.9, 89.2)); ph = np.cumsum(k * (1 + .156 * filt(r.normal(0, 1, n), 60) * 20)) / SR; imp = np.diff(np.floor(ph), prepend=0) > 0; x = np.zeros(n); x[imp] = r.uniform(.5, 1, int(imp.sum())); y = 0
    for f, q, g in ((2300, 109.9, .436), (996.6, 65.2, .692), (1618.4, 41.8, .504)): y = y + reson(x, f, q) * g
    y = p49(y) + .0345 * filt(r.normal(0, 1, n), [400, 3000], 'band'); return p49(y * np.interp(t, np.linspace(0, d, 6), [0, 1, .7, 1, .8, 0]))
