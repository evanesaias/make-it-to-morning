"""Sounds for Night 45 (the canyon that was stitched). `seam45`: the tune of the night, plucked, and all its notes are the same distance apart, like the trees. The same notes stand over A minor at night and over C major in the morning; `miss=True` leaves out every D (the tree that broke), `fill=True` plays it on glass (the ribbon). Its shaker is a sewing machine, from the first bar on. `sewing45`: that machine alone; `earth45`: something very big that groans; `sleeper45`: the same one, asleep again; `air45`: wind over a narrow place; `trunk45`: a tree that bends; `crack45`: and breaks; `ribbon45s`: a ribbon across a gap; `truck45s`: a small old truck."""
import math
from mixkit import *
from sound_seacave import m2, clar, harp, marimba
from sound_run import lighttune, LIGHT
from sound_fjord import strings, pizz
from sound_put import nyl, ooh
from sound_band import snare, bassdrum, glock, triangle, cymbals
def p45(x): x = np.asarray(x, np.float64); return x / (np.abs(x).max() + 1e-9)
TUNE45 = [69, 72, 74, 76, 79, 76, 74, 72, 69, 72, 74, 76, 74, 72, 74, 69, 65, 69, 74, 72, 76, 74, 72, 69, 67, 69, 72, 74, 76, 74, 72, 71]      # one note to a beat, always
CMIN45 = [(45, 57, 60, 64), (43, 57, 60, 64), (41, 57, 60, 65), (43, 55, 59, 62), (38, 57, 62, 65), (45, 57, 60, 64), (41, 57, 60, 65), (40, 56, 59, 64)]
CMAJ45 = [(48, 55, 60, 64), (45, 57, 60, 64), (41, 57, 60, 65), (43, 55, 59, 62), (41, 57, 60, 65), (40, 55, 60, 64), (38, 57, 60, 65), (43, 55, 59, 62)]
def lead45(kind, m, d, seed=1):
    f = m2(m)
    if kind == 'pizz': return pizz(m, min(.7, d + .15), seed % 5 + 1)
    if kind == 'harp': return harp(f, max(.9, d * 1.6), seed)
    if kind == 'marimba': return marimba(f, .7, .5, 2)
    if kind == 'whistle': return whistle(f * 2, d * .94, seed, .97)
    if kind == 'glock': return glock(f * 2, max(.5, d))
    if kind == 'glass': return glass(f * 2, 1.9)
    if kind == 'bsn': return bassoon(f / 4, min(.30, d * .8))
    if kind == 'clar': return clar(f / 2, d * .92)
    if kind == 'nyl': return nyl(m, max(.7, d * 1.4), seed)
    if kind == 'vibes': return vibes(f, max(.6, d))
    return pluck(f, d)
def stitch45(seed=1, hi=1.0, f=2150.0, body=410.0):
    """One stitch: the needle goes in, the needle comes out."""
    r = np.random.default_rng(seed); n = int(.10 * SR); t = np.arange(n) / SR; x = filt(r.normal(0, 1, n), [1500, 7800], 'band') * np.exp(-t / .0042) * .8 * hi + np.sin(2 * np.pi * body * t) * np.exp(-t / .012) * .55 + np.sin(2 * np.pi * f * t) * np.exp(-t / .006) * .30
    k = int(.045 * SR); y = np.zeros(n); y[k:] = (filt(r.normal(0, 1, n), [900, 4200], 'band') * np.exp(-t / .006) * .45 + np.sin(2 * np.pi * body * .72 * t) * np.exp(-t / .014) * .35)[:n - k]; return p45(x + y)
def sewing45(d, rate=12.88, seed=3): return sewp(d, rate, 606.6, 3072.0, 6733.9, 66.8, .123, 320.0, .479, .713, .113, .691, .067, 741.0, 3797.0, .106, 885.0, .0149, seed, .0159)      # settings from search_sound.py ("Sewing machine")
def seam45(b0=0.0, b1=32.0, beat=.42, lead=('pizz',), major=False, miss=False, fill=False, bass_=1.0, comp=1.0, sew=1.0, kick=0.0, clap_=0.0, low=0.0, compv='nyl', up=0, wet=.24, tail=1.6, seed=1):
    """Beats b0 to b1 of the tune (32, then round again)."""
    D = (b1 - b0) * beat; m = Mix(D + tail); C = CMAJ45 if major else CMIN45; r = np.random.default_rng(seed); at = lambda b: (b - b0) * beat
    for K in range(int(math.ceil(b0 - .01)), int(math.ceil(b1 - .01))):
        t = at(K); kk = K % 32; n = TUNE45[kk]; ch = C[kk // 4]; gone = n % 12 == 2 and (miss or fill)
        if not gone: [m.add(p45(lead45(v, n + up, beat, seed + K * 2 + i)), t, .60 / math.sqrt(len(lead)) * (.92 if kk % 2 else 1.0), .16 * (-1) ** i) for i, v in enumerate(lead)]
        elif fill: m.add(p45(glass(m2(n + 12), 2.2)), t, .30, .2)
        if bass_ and kk % 2 == 0: m.add(p45(upright(m2(ch[0] if kk % 4 == 0 else ch[0] + (7 if ch[0] < 43 else -5)), min(.8, beat * 1.7), 5)), t, .52 * bass_, -.05)
        if comp and K + .5 < b1: [m.add(p45(nyl(q, .5, K + i) if compv == 'nyl' else epiano(m2(q), beat * .6) if compv == 'epiano' else pizz(q, .3, K + i)), at(K + .5) + .009 * i, .12 * comp * (1.0 if kk % 2 else .7), .25) for i, q in enumerate(ch[1:])]
        if sew: [m.add(stitch45(K * 4 + h + 1, .8 + .3 * (h == 0)), at(K + h / 4), (.115, .055, .080, .055)[h] * sew, .28) for h in range(4) if K + h / 4 < b1]
        if kick and kk % 4 == 0: m.add(p45(bassdrum(.8, .5, 3)), t, .30 * kick, 0)
        if clap_ and kk % 4 == 2: m.add(p45(clap()), t, .15 * clap_, .1)
        if low and kk % 4 == 0: m.add(p45(strings([ch[0]] + list(ch[1:]), min(4.0, b1 - K) * beat, 5, .8, att=.20, rel=.25)), t, .34 * low, 0)
    return reverb(m.b, 1.7, .5, 5200, wet, 31)[:int((D + tail) * SR)]
def earth45(ep, d=2.0, f=88.0, k=.33, wet=.14, up=.30, fall=.20, lo=2000.0, sub=.37, drive=2.1):
    """Something the size of a mountain turns over in its sleep: a voice at a third of its speed, with the ground under it ("Roar" .77; at two thirds it is a pig)."""
    from sound_band import groan
    x = at_pitch(groan(ep, 'am_onyx', 'ugh', f, d * k, up, fall), k); x = x.mean(1) if x.ndim == 2 else x; x = p45(x); n = len(x); t = np.arange(n) / SR; x = filt(x, lo) * .8 + x * .2; y = np.tanh(drive * (p45(x) + sub * np.sin(2 * np.pi * np.cumsum(46 - 10 * t / t[-1]) / SR) * np.abs(np.sin(np.pi * t / t[-1])) ** .7)); c_ = cave(y, d + 2.4, .8, 2400, 41); o = np.zeros((n + int(1.4 * SR), 2)); o[:n] += y[:, None]; m = min(len(o), len(c_)); o[:m] += p45(c_)[:m] * wet; return o
def sleeper45(d=1.0, k=.72, seed=3, wet=.35):
    """The same one, asleep again."""
    x = p45(at_pitch(snoring(d * k, seed), k)); n = len(x); t = np.arange(n) / SR; y = x + .45 * p45(filt(x, 170)); c_ = cave(y, d + 2.2, .7, 2000, 43); o = np.zeros((n + int(1.0 * SR), 2)); o[:n] += y[:, None]; m = min(len(o), len(c_)); o[:m] += p45(c_)[:m] * wet; return o
def trunk45(d=2.6, seed=4, n=12):
    """A tree trunk that bends: it creaks three times, each time higher, and small parts of it let go."""
    m = Mix(d + 1.2); r = np.random.default_rng(seed); [m.add(p45(at_pitch(woodcreak(1.14), k)), t * d, g, p) for t, k, g, p in ((0, .80, .55, -.25), (.36, .92, .75, .25), (.68, 1.10, 1.0, -.1))]; [m.add(p45(knock(r.uniform(300, 900), .07)), d * (i / n) ** .7, .08 + .22 * i / n, r.uniform(-.5, .5)) for i in range(n)]; return m.b[:int((d + .5) * SR)]
def crack45(seed=61, low=.35):
    """And there it goes ("Breaking")."""
    return crackp(.45, 420.0, .0613, .05, 1445.5, 4183.7, 15, .0179, 826.3, low, seed, .08)
def ribbon45s(d=.34, up=1.0, seed=3):
    """A ribbon that runs across a gap and is pulled tight."""
    n = int(d * SR); t = np.arange(n) / SR; r = np.random.default_rng(seed); x = filt(r.normal(0, 1, n), [1400 * up, 6800 * up], 'band') * np.sin(np.pi * t / d) ** .8 * (.6 + .4 * np.sin(2 * np.pi * 46 * t)); m = Mix(d + .5); m.add(p45(x), 0, .8); m.add(p45(sweep(300 * up, 520 * up, .10) * adsr(.10, .01, .06)), d - .02, .35); return m.b
def truck45s(d, stop=.8, f0=62.0, f1=36.0, seed=95):
    """A small old truck that comes in, slows down and stands there shaking ("Vehicle, Engine, Car"). stop: when it stands."""
    n = int(d * SR); t = np.arange(n) / SR; r = np.random.default_rng(seed); fr = np.where(t < stop, f0 + (f1 - f0) * np.clip(t / stop, 0, 1) ** 1.6, f1) * (1 + .04 * np.sin(2 * np.pi * 1.1 * t) + .02 * np.sin(2 * np.pi * 3.7 * t)); ph = 2 * np.pi * np.cumsum(fr) / SR; k = np.clip(np.sin(ph), 0, 1) ** 2; no = r.normal(0, 1, n)
    y = filt(no, [89, 412], 'band') * k * 2.4 + 1.45 * filt(np.tanh(2 * sum(np.sin(ph * h + h) / h for h in (1, 2, 3, 4, 6))) * (.3 + .7 * k), 900) + .25 * filt(no, [2100, 3400], 'band') * k ** 2 + .13 * filt(no, [2400, 7000], 'band') * np.clip(np.sin(ph * 2.03), 0, 1) ** 8 + .19 * np.sin(ph * 8.27) * (1 + .5 * np.sin(ph)); return p45(y * np.interp(t, (0, .25, stop, d), (.4, 1, .75, .6)))
def crackp(first=.5, body=170.0, bt=.05, nt=.012, lo=700.0, hi=9000.0, bits=12, spread=.035, bb=420.0, low=.5, seed=1, wet=.25):
    """Settings for crack45, found with search_sound.py."""
    r = np.random.default_rng(int(seed)); m = Mix(1.9); n = int(.25 * SR); t = np.arange(n) / SR; m.add(p45(filt(r.normal(0, 1, n), [lo, hi], 'band') * np.exp(-t / nt)), 0, 1.0); m.add(p45((np.sin(2 * np.pi * body * t * (1 - .25 * t / .25)) + .5 * np.sin(2 * np.pi * body * 2.7 * t)) * np.exp(-t / bt)), .001, first); m.add(p45(boom(.8, 58)), .004, low)
    for i in range(int(bits)): k = int(.07 * SR); q = np.arange(k) / SR; f = bb * r.uniform(.6, 2.2); m.add((np.sin(2 * np.pi * f * q) + .6 * np.sin(2 * np.pi * f * 2.3 * q)) * np.exp(-q / .010) * .6 + filt(r.normal(0, 1, k), [f, min(11000, f * 7)], 'band') * np.exp(-q / .006), .03 + spread * i * r.uniform(.6, 1.4), .7 * .88 ** i * r.uniform(.5, 1), r.uniform(-.5, .5))
    return reverb(m.b, 1.4, .4, 5000, wet, 9)[:int(1.9 * SR)].mean(1)
def sewp(d=3.0, rate=11.0, r1=1200.0, r2=2500.0, r3=4100.0, q=60.0, thump_=.5, tf=140.0, p2=.33, p3=.62, g2=.6, g3=.4, bed=.15, blo=700.0, bhi=5200.0, whine_=.05, wf=620.0, jit=.01, seed=3, tau=.012):
    """Settings for a sewing machine: search_sound.py, "Sewing machine"."""
    n = int(d * SR); t = np.arange(n) / SR; r = np.random.default_rng(int(seed)); per = SR / rate; ex = np.zeros(n + SR); L_ = int(.05 * SR); qn = np.arange(L_) / SR; K = np.arange(0, n, per)
    for i, a in enumerate(K):
        for ph, g in ((0, 1.0), (p2, g2), (p3, g3)): b = int(a + ph * per + r.normal(0, jit) * per); b = max(0, b); ex[b:b + L_] += g * r.uniform(.8, 1.1) * r.normal(0, 1, L_) * np.exp(-qn / tau)
    ex = ex[:n]; y = reson(ex, r1, r1 / q * 6) + .8 * reson(ex, r2, r2 / q * 6) + .6 * reson(ex, r3, r3 / q * 6) + .10 * ex; y = p45(y); k = (t * rate) % 1; y = y + thump_ * np.sin(2 * np.pi * tf * (k / rate)) * np.exp(-(k / rate) / .018) + bed * p45(filt(r.normal(0, 1, n), [blo, bhi], 'band')) * (.5 + .5 * np.abs(np.sin(np.pi * k))) + whine_ * (np.sin(2 * np.pi * wf * t) + .5 * np.sin(2 * np.pi * wf * 2 * t)) * (.8 + .2 * np.sin(2 * np.pi * rate * t)); return p45(y)
def air45(d, seed=7):
    """Wind far above a narrow place: it blows across it like across a bottle."""
    n = int(d * SR); t = np.arange(n) / SR; r = np.random.default_rng(seed); x = r.normal(0, 1, n); e = .55 + .45 * smooth(r.normal(0, 1, n), 1.1)[:n] * 160; e = np.clip(e, .15, 1.4); y = .5 * filt(x, [90, 420], 'band') + 1.0 * reson(x, 212.0, 26) + .6 * reson(x, 331.0, 34) + .10 * filt(x, [1500, 5200], 'band'); return p45(y * e)
