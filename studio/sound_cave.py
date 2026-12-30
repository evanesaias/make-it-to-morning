"""Sounds of Long 11 (How's Your Head): a cave that is heard, because there is nothing to see.
The tune (`cave11`) is what he hears on the first night: three knocks and two ticks, five beats. The three are always one note three times (the drip), the two always go on from there (her stick). Every night one thing more plays along: stone, then breath, then her tongue; on the fourth night nobody plays at all, there is only one note that goes up for a minute and a half (`cavehum`).
`whispered`: a voice without its voice, but with a tenth of it left, so that one understands every word. `knock11`, `tap11`, `tk11s`: a drop on a hollow stone, a white stick, a tongue; `echo11`: what a wall and what a hole gives back; `whistle11`: air in a narrow place, high when it goes in and low when it comes out."""
from sound_leap import *
from sound_river import marimba, woodblock, riverrun, logdrum, plopp
from sound_fjord import strings, pizz, flood
from sound_lake import underwater
from sound_tent import kal
from sound_more import cave, in_cave, cavedrip, heartbeat, snoring, chirps, bubbling, plunge, rainfall, thunder, glass, footfall, boing, reson
lerp = lambda a, b, u: a + (b - a) * u
def two11(y): y = np.asarray(y, np.float64); return y if y.ndim == 2 else np.stack([y, y], 1)
def whispered(x, voiced=.10, sr=SR):
    """The same words, breathed. voiced: how much of the voice is left in it (the recognizer understood every line with .10, under drums .70). The breath is new every time."""
    import pyworld as pw
    q = sr // 24000 if sr >= 48000 else 1; y = resample_poly(np.asarray(x, np.float64), 1, q) if q > 1 else np.asarray(x, np.float64); s = sr // q; f0, t = pw.harvest(y, s, f0_floor=70, f0_ceil=400); sp = pw.cheaptrick(y, f0, t, s); w = pw.synthesize(np.zeros_like(f0), sp, np.ones_like(sp), s, 5.0); w = np.pad(w, (0, max(0, len(y) - len(w))))[:len(y)]
    if q > 1: w = resample_poly(w, q, 1); w = np.pad(w, (0, max(0, len(x) - len(w))))[:len(x)]
    w = filt(w, 300, 'high', 2) + .75 * filt(w, 2200, 'high', 1); r = lambda v: np.sqrt((v ** 2).mean()) + 1e-9; w = w * r(x) / r(w); return w * (1 - voiced) + x * voiced
# ---------------- the three voices of the cave ----------------
KNP = dict(f=80.36, t1=.0093, a2=1.133, r2=4.5, t2=.0194, ns=2.368, lo=124.8, hi=1260.8, tn=.0092, a3=1.483, t3=.0510, dv=2.766)      # by a search: "Knock" .86, before that it was "Trickle, dribble", which is what it really is
def knock11(i=0, wet=.23, d=.34, far=0.0, tau=.12, tail=.0):
    """A drop on a hollow stone. It sounds exactly like somebody who wants to get in. far: heard through a hill; tail: how much of the big cave answers."""
    P = KNP; t = T(d); r = np.random.default_rng(62 + i); f = P['f']; n1 = filt(r.normal(0, 1, len(t)), [P['lo'], P['hi']], 'band'); n2 = filt(r.normal(0, 1, len(t)), [60, P['lo'] + 100], 'band') / .2; y = np.sin(2 * np.pi * f * t) * np.exp(-t / P['t1']) + P['a2'] * np.sin(2 * np.pi * f * P['r2'] * t) * np.exp(-t / P['t2']) + P['ns'] * n1 * np.exp(-t / P['tn']) + P['a3'] * n2 * np.exp(-t / P['t3']); y = p9(np.tanh(p9(y) * P['dv'])) * (1.0, .8, .95)[i % 3]
    if far > 0: y = filt(y, lerp(9000, 900, far))
    q = in_cave(y, wet, d=1.2, tau=tau, lo=3000)
    if tail > 0: w = cave(y, d=2.6, tau=.7, lo=2600) * tail; m = max(len(q), len(w)); q = np.pad(q, ((0, m - len(q)), (0, 0))) + np.pad(w, ((0, m - len(w)), (0, 0)))
    return q
def tap11(i=0, wet=.30, g=1.0):
    """The tip of her stick on rock (settings from a search: "Tap", "Tick")."""
    t = T(.12); r = np.random.default_rng(60 + i); k = 1 + .05 * r.uniform(-1, 1); y = .147 * np.sin(2 * np.pi * 2844 * k * t) * np.exp(-t / .0023) + .584 * np.sin(2 * np.pi * 4514 * k * t) * np.exp(-t / .0069) + .10 * np.sin(2 * np.pi * 420 * k * t) * np.exp(-t / .010) + .486 * filt(r.normal(0, 1, len(t)), [1966, 9000], 'band') * np.exp(-t / .0035); return in_cave(p9(y) * g, wet, d=1.6, tau=.36, lo=5000)
TKP = dict(f0=1450.0, f1=2700.0, sl=.0054, t1=.0083, f2=5600.0, t2=.0062, a2=.60, ns=1.6, tn=.0045)      # by a search: "Clicking", "Tick"; darker it is a drop of water
def tkdry(i=0, **k):
    """A tongue that comes off the roof of a mouth."""
    P = {**TKP, **k}; t = T(.07); r = np.random.default_rng(90 + i); q = 1 + .04 * r.uniform(-1, 1); f = (P['f1'] - (P['f1'] - P['f0']) * np.exp(-t / P['sl'])) * q; y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / P['t1']) + P['a2'] * np.sin(2 * np.pi * P['f2'] * q * t) * np.exp(-t / P['t2']) + P['ns'] * filt(r.normal(0, 1, len(t)), [1200, 7500], 'band') * np.exp(-t / P['tn']); return p9(y * np.clip(t / .0006, 0, 1))
def tk11s(i=0, wet=.30, size=1.0): return in_cave(tkdry(i), wet, d=1.2 + 1.8 * size, tau=.22 + .50 * size, lo=5200, pre=.018 + .05 * size)
def echo11(i=0, gap=.09, g=.55, n=1, spread=0.0, cut=4200, wet=.35, fall=.55):
    """Only what comes back of a click: after gap seconds, n times."""
    y = np.zeros((int((gap + spread * n + 1.6) * SR), 2)); a = two11(in_cave(filt(tkdry(i), cut), wet, d=1.4, tau=.40, lo=3600, seed=43))
    for k in range(n): j = int((gap + spread * k) * SR); m = min(len(a), len(y) - j); y[j:j + m] += a[:m] * g * fall ** k * np.array([1 - .3 * (k % 2), .7 + .3 * (k % 2)])
    return y
WHP = {0: dict(bw=51.4, dr=.0012, kn=.888, h2=.261, lo=52.9, hi=854.2, air=1.9, ai2=.364, sw=.696, kg=2.887, pw=.96), 1: dict(bw=70.0, dr=.0041, kn=1.386, h2=.509, lo=386.1, hi=944.4, air=.70, ai2=.493, sw=1.0, kg=2.687, pw=.428)}
def whistle11(d, f=740.0, seed=3, low=0.0, steady=0.0):
    """Air that goes through a narrow place. f: high is in, low is out. A clean note is a police car to the tagger and a steady one a motor. What makes it wind (.46, by a search) are gusts, three a second, over a note that is fifty hertz wide. steady: fewer gusts, for a long time under a voice."""
    P = WHP[int(low > .5)]; n = int(d * SR); r = np.random.default_rng(seed); t = np.arange(n) / SR; z = lambda v: v / (v.std() + 1e-9); nb = lambda w: filt(r.normal(0, 1, n), w); k1, k2 = int(d * P['kn']) + 3, int(d * P['kg']) + 3; slow = np.interp(t, np.linspace(0, d, k1), r.uniform(-1, 1, k1)); gust = np.clip(1 + P['sw'] * (1 - .6 * steady) * np.interp(t, np.linspace(0, d, k2), r.uniform(-1, 1, k2)), .15, 2); ph = 2 * np.pi * np.cumsum(f * (1 + P['dr'] * slow)) / SR
    y = z(nb(P['bw']) * np.cos(ph) + nb(P['bw']) * np.sin(ph)) + P['h2'] * z(nb(P['bw'] * 2) * np.cos(2.01 * ph) + nb(P['bw'] * 2) * np.sin(2.01 * ph)); w = [z(filt(r.normal(0, 1, n), [P['lo'], P['hi']], 'band')) + P['ai2'] * z(filt(r.normal(0, 1, n), [1200, 5000], 'band')) for _ in (0, 1)]
    return np.stack([y * gust ** P['pw'] + P['air'] * w[c] * gust for c in (0, 1)], 1) / 6
def cavehum(t0, t1, half, f0=110.0, seed=5):
    """One note for a very long time, and it goes up: the air that is left in the cave, like the air in a bottle under a tap. half(t): half steps above f0. It is made of noise in a very narrow band, so it breathes."""
    n = int((t1 - t0) * SR); r = np.random.default_rng(seed); tt = np.linspace(t0, t1, 2000); f = f0 * 2 ** (np.interp(np.arange(n) / SR + t0, tt, [half(min(q, t1 - 1e-3)) or 0.0 for q in tt]) / 12); ph = 2 * np.pi * np.cumsum(f) / SR; z = lambda v: v / (v.std() + 1e-9); L_ = lambda w: filt(r.normal(0, 1, n), w); out_ = np.zeros((n, 2))
    for c in (0, 1):
        y = z(L_(1.6) * np.cos(ph) + L_(1.6) * np.sin(ph)) * .62 + np.sin(ph + c * .7) * .85      # the tube alone: a sine that wavers
        y += .44 * z(L_(5) * np.cos(3 * ph) + L_(5) * np.sin(3 * ph)) + .13 * z(L_(8) * np.cos(5.02 * ph) + L_(8) * np.sin(5.02 * ph)) + .24 * np.sin(2 * ph + c); out_[:, c] = y
    w = filt(r.normal(0, 1, n), [150, 900], 'band'); return (out_ * (.90 + .10 * np.sin(2 * np.pi * .37 * np.arange(n) / SR))[:, None] + .10 * z(w)[:, None]) / 3.2
def stream11(d, k=0, near=.8): return two11(riverrun(d + .05, seed=8 + k, near=near, dens=40.0))[:int(d * SR)]
def falls11s(d, k=0):
    """The same stream, a hundred times as much: one hears nothing else."""
    n = int(d * SR); r = np.random.default_rng(200 + k); out_ = np.zeros((n, 2)); q = two11(flood(d + .1, seed=4 + k, near=1.5, dens=90.0, hi=1900.0))[:n]; q = q / (q.std() + 1e-9)
    for c in (0, 1): w = r.normal(0, 1, n); out_[:, c] = filt(w, [110, 700], 'band') / .11 * .55 + filt(w, [700, 3800], 'band') / .34 * .48 + filt(w, [3800, 9500], 'band') / .46 * .20
    return (out_ * (1 + .10 * np.sin(2 * np.pi * .9 * np.arange(n) / SR))[:, None] + .75 * q) / 6
def bonk11(k=0):
    """A head against a cave."""
    t = T(.42); r = np.random.default_rng(7 + k); y = np.sin(2 * np.pi * np.cumsum(318 * (1 - .10 * np.clip(t / .2, 0, 1)) * (1 + .35 * np.exp(-t / .006))) / SR) * np.exp(-t / .075) + .5 * np.sin(2 * np.pi * 318 * 2.72 * t) * np.exp(-t / .028) + 1.0 * filt(r.normal(0, 1, len(t)), [300, 2600], 'band') * np.exp(-t / .006); return in_cave(p9(y), .30, d=1.8, tau=.45, lo=3400)
def grain11(ms, d=2.6, n=60, seed=1, tau=.5):
    """A great many small glasses."""
    r = np.random.default_rng(seed); x = np.zeros((int((d + 1.6) * SR), 2)); g_ = {}
    for i in range(n):
        m = ms[int(r.integers(len(ms)))] + 12 * int(r.integers(0, 2)); q = (r.random() ** 1.7) * d; y = g_.setdefault(m, p9(glass(hz(m), 1.4))); j = int(q * SR); p = r.uniform(-.8, .8); L_ = min(len(y), len(x) - j); a = r.uniform(.3, 1) * np.exp(-q / (d * tau * 2)); x[j:j + L_, 0] += y[:L_] * a * (1 - p) / 1.4; x[j:j + L_, 1] += y[:L_] * a * (1 + p) / 1.4
    return p9(reverb(x, 2.6, .9, 6500, .5, 31))
# ---------------- the tune: three knocks and two ticks ----------------
MIN11, MAJ11 = (0, 2, 3, 5, 7, 8, 10), (0, 2, 4, 5, 7, 9, 11)
def deg11(k, mode=MIN11, root=62): return root + 12 * (k // 7) + mode[k % 7]
# each bar: the note that knocks three times, and the two that go on (None: only the stick)
TUNE11 = [(0, (2, 4)), (3, (2, 1)), (0, (2, 6)), (4, None), (5, (4, 3)), (4, (2, 0)), (3, (2, 1)), (0, None)]
CH_MIN = [('i', 'i'), ('iv', 'V'), ('i', 'III'), ('V', 'V'), ('iv', 'VII'), ('III', 'i'), ('iv', 'V'), ('i', 'i')]
CH_MAJ = [('I', 'vi'), ('IV', 'V'), ('I', 'iii'), ('V', 'V'), ('IV', 'V'), ('I', 'vi'), ('ii', 'V'), ('I', 'I')]
CHN = {'i': (0, 3, 7), 'iv': (5, 8, 12), 'V': (7, 11, 14), 'III': (3, 7, 10), 'VII': (10, 14, 17), 'I': (0, 4, 7), 'vi': (9, 12, 16), 'IV': (5, 9, 12), 'iii': (4, 7, 11), 'ii': (2, 5, 9)}
def stone11(m, d=1.1, hard=.6, seed=1):
    """One stone of a stone marimba: darker than wood, and it stops sooner."""
    f = hz(m); t = T(d); r = np.random.default_rng(int(f) + seed); tau = .30 * (220 / f) ** .5; y = np.sin(2 * np.pi * f * t) * np.exp(-t / tau) + .34 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / (tau * .32)) + .22 * hard * np.sin(2 * np.pi * f * 5.40 * t) * np.exp(-t / (tau * .12)) + .55 * hard * filt(r.normal(0, 1, len(t)), [700, 4200], 'band') * np.exp(-t / .0038); return p9(y)
def breath11f(m, d, seed=1, air=.55):
    """A wooden flute that is mostly air."""
    f = hz(m); t = T(d + .12); r = np.random.default_rng(seed + int(m)); v = 1 + .007 * np.sin(2 * np.pi * 4.9 * t) * np.clip((t - .25) / .3, 0, 1); ph = 2 * np.pi * np.cumsum(f * v * (1 - .018 * np.exp(-t / .03))) / SR; y = np.sin(ph) + .17 * np.sin(2 * ph) + .07 * np.sin(3 * ph) + air * filt(r.normal(0, 1, len(t)), [f * .8, f * 2.8], 'band') * (.7 + .9 * np.exp(-t / .05)); a = min(.09, d * .3); return p9(y * np.clip(t / a, 0, 1) * np.clip((d + .12 - t) / .14, 0, 1))
def cave11(b0=0.0, b1=40.0, beat=.40, parts=('stone', 'bass', 'stick'), major=False, root=62, tail=2.2, wet=.24, seed=1, room=2.0, lo=4600, gs=1.0, gb=1.0, gp=1.0, gc=1.0, late=.004, swell=None):
    """The tune from beat b0 to b1 (eight bars of five, round and round).
    parts: 'stone' the tune, 'mar' the tune on wood, 'str' the tune on strings, 'glock' on top; 'bass' pizzicato, 'upr' upright; 'stick' two ticks, 'knock' three low ones, 'tk' her tongue between the beats, 'shake', 'claps', 'drum'; 'breath' a flute with long notes, 'flutetune' the flute has the tune; 'harp' broken chords, 'strum' a ukulele, 'pads' long strings, 'glass' small bells on the ticks."""
    D = (b1 - b0) * beat; m = Mix(D + tail); r = np.random.default_rng(seed); mode = MAJ11 if major else MIN11; CH = CH_MAJ if major else CH_MIN; P_ = set(parts); at = lambda b: (b - b0) * beat
    def put(y, b, g, pan=0.0):
        if b0 - .01 <= b < b1 - .02: m.add(np.asarray(y), max(0.0, at(b) + r.normal(0, late)), g, pan)
    for bar in range(int(b0 // 5), int((b1 - .01) // 5) + 1):
        k = bar % 8; o = 5 * bar; kn, two = TUNE11[k]; n3 = deg11(kn, mode, root); tw_ = None if two is None else [deg11(q, mode, root) for q in two]; c1, c2 = CHN[CH[k][0]], CHN[CH[k][1]]; low = root - 24
        for who, g, oc in (('stone', .60, 0), ('mar', .50, 0), ('glock', .16, 12), ('kal', .34, 0)):
            if who in P_:
                fn = {'stone': lambda q, L_: stone11(q, L_, .6), 'mar': lambda q, L_: p9(marimba(hz(q), L_)), 'glock': lambda q, L_: p9(glock(hz(q), L_)), 'kal': lambda q, L_: p9(kal(hz(q), L_))}[who]
                [put(fn(n3 + oc, .9), o + i, g * gs * (1.0, .78, .88)[i], -.10) for i in range(3)]
                if tw_: [put(fn(q + oc, 1.2), o + 3 + i, g * gs * (.95, .90)[i], .12) for i, q in enumerate(tw_)]
        if 'str' in P_:
            put(p9(strings([n3], 2.9 * beat, seed + bar, .9, att=.06)), o, .42 * gs)
            [put(p9(strings([n3], .30 * beat + .10, seed + bar + i, 1.1, att=.02, rel=.08)), o + i, .20 * gs) for i in (1, 2)]
            if tw_: [put(p9(strings([q], .95 * beat, seed + bar + 3 + i, .9, att=.04)), o + 3 + i, .42 * gs) for i, q in enumerate(tw_)]
        if 'flutetune' in P_: put(breath11f(n3 + 12, 2.7 * beat, seed), o, .30 * gs, .2); (([put(breath11f(q + 12, .85 * beat, seed), o + 3 + i, .30 * gs, .2) for i, q in enumerate(tw_)]) if tw_ else None)
        if 'breath' in P_: a = {0: 4, 1: 3, 2: 4, 3: 6, 4: 5, 5: 4, 6: 3, 7: 2}[k]; put(breath11f(deg11(a, mode, root), 4.6 * beat, seed + bar, .9), o, .22 * gs, .35)
        for i, (b_, c_) in enumerate(((0, c1), (3, c2))):
            nb = low + c_[0] % 12 + (12 if c_[0] % 12 < 3 else 0)
            if 'bass' in P_: put(p9(pizz(nb, .7, seed + i)), o + b_, .52 * gb)
            if 'upr' in P_: put(p9(upright(hz(nb), beat * (2.6 if i == 0 else 1.8))), o + b_, .50 * gb); (put(p9(upright(hz(nb + 7), beat * .9)), o + 2, .30 * gb) if i == 0 else None)
            if 'pads' in P_: put(p9(strings([low + 12 + q for q in c_], beat * (2.95 if i == 0 else 1.95), seed + bar * 2 + i, .7, att=.12, rel=.22)), o + b_, .34 * gc)
            if 'harp' in P_: [put(p9(harp(hz(low + 24 + c_[(j + i) % 3] + (12 if j == 2 else 0)), 1.6, j + 1)), o + b_ + .5 * j, .26 * gc, -.3 + .2 * j) for j in range(5 if i == 0 else 4)]
            if 'strum' in P_: [put(p9(strum([hz(low + 24 + q) for q in c_], .4, dn, .012, seed + j)), o + b_ + z, (.26 if dn else .15) * gc, .2) for j, (z, dn) in enumerate(((0, True), (1, True), (1.5, False), (2, True)) if i == 0 else ((0, True), (.5, False), (1, True)))]
        if 'knock' in P_: [put(p9(logdrum(74 + 6 * (i == 0), .5)), o + i, .26 * gp * (1.0, .7, .8)[i], -.25) for i in range(3)]
        if 'stick' in P_: [put(p9(two11(tap11(bar * 2 + i, .10)).mean(1)), o + 3 + i, .17 * gp, .45 - .25 * i) for i in (0, 1)]
        if 'tk' in P_: [put(p9(tkdry(bar + i)), o + b_, .15 * gp * (1 if b_ % 1 else .7), .5 * (-1) ** i) for i, b_ in enumerate((.5, 1.5, 2.5, 3.5, 4.5) if k % 2 else (1.5, 2.5, 4.5))]
        if 'shake' in P_: [put(p9(filt(r.normal(0, 1, int(.05 * SR)), [4200, 11000], 'band') * decay(.05, .012)), o + .5 * i, (.085 if i in (0, 6) else .05) * gp, .3) for i in range(10)]
        if 'claps' in P_: [[put(p9(clap()), o + b_ + r.uniform(0, .02) / beat, .15 * gp, r.uniform(-.8, .8)) for _ in range(5)] for b_ in (3, 4)]
        if 'drum' in P_: put(p9(bassdrum(.9, .7, seed)), o, .42 * gp); put(p9(bassdrum(.7, .4, seed + 1)), o + 3, .26 * gp)
        if 'glass' in P_ and tw_: [put(p9(glass(hz(q + 12), 1.8)), o + 3 + i, .20 * gs, .3 - .6 * i) for i, q in enumerate(tw_)]
    y = np.asarray(reverb(m.b, room, .5 * room / 1.6, lo, wet, 31)[:int((D + tail) * SR)], np.float32); return y
if __name__ == '__main__':      # python3 sound_cave.py: the tune as it is on every night, one after the other
    import soundfile as sf
    seq = [cave11(0, 20, .40, ('stone', 'bass', 'stick', 'knock')), cave11(0, 20, .42, ('stone', 'bass', 'stick', 'breath')), cave11(0, 20, .40, ('stone', 'bass', 'stick', 'breath', 'tk', 'harp')), cave11(0, 40, .40, ('str', 'stone', 'pads', 'harp', 'bass', 'glass')), cave11(0, 40, .36, ('mar', 'flutetune', 'strum', 'upr', 'shake', 'claps', 'glock'), True)]
    y = np.concatenate([p9(q) * .5 for q in seq]); sf.write('out/cave11.wav', y, SR); print(len(y) / SR)
