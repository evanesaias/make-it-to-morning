"""The Marching Pickles, and a hundred people who moan. Made for L4 (zombie week).
wind(): one player of a wind instrument for a whole line of notes, z 0..1 from awake to zombie (late, out of tune, half asleep, but still in the band).
march(): the whole band on any clock (a function from beats to seconds), so the tempo can follow a drum. moan(), horde(), choir(): the people. stomp(): all their feet at once."""
from sound import *
from sound_more import *
hz_ = lambda m: 440.0 * 2 ** ((m - 69) / 12)

# kind: (formants [(Hz, width, gain)], how fast the overtones fall, attack s, vibrato, breath, only odd overtones)
# Settings of the trumpet and the trombone from a search. What makes the tagger say Trumpet and Trombone is a little bit of z: .12 is a small town band that is wide awake, .00 is a keyboard.
WIND = dict(trumpet=([(1050, 1235, 1.0), (2210, 1600, 1.09)], .54, .020, .0065, .028, 0), bone=([(620, 434, 1.0), (1680, 900, .87)], .66, .028, .0065, .028, 0), bsn=([(460, 260, 1.0), (1220, 420, .45)], .62, .022, .0020, .016, 0), althorn=([(480, 330, 1.0), (1200, 700, .30)], .95, .035, .0, .012, 0),
            sousa=([(210, 190, 1.0), (520, 300, .55)], .80, .040, .0, .020, 0), clar=([(1100, 900, .7), (2800, 1300, .5)], .80, .035, .0030, .022, 1), picc=([(2500, 2500, 1.0)], 2.2, .040, .0060, .040, 0))
def wind(notes, D, kind='trumpet', z=0.0, seed=1, gap=.10, hold=.72, bright=1.1):
    """notes: [(start s, length s, midi, loudness)], D: seconds in all. One breath for the whole line, so that it slides and wavers like one person."""
    F, roll, att, vib, br, odd = WIND[kind]; r = np.random.default_rng(seed); n = int(D * SR); f = np.zeros(n); e = np.zeros(n); vb = np.zeros(n); last = None
    for t0, d, m, g in notes:
        t0 = max(0, t0 + r.normal(0, .006) + z * abs(r.normal(0, .045))); i = int(t0 * SR); j = min(n, int((t0 + d * (1 - gap) + z * .06) * SR))
        if j - i < 200 or i >= n: continue
        k = np.arange(j - i) / SR; q = hz_(m); f[i:] = q; a = att * (1 + 1.6 * z); L_ = k[-1]; sc = 1 - (.030 + .05 * z) * np.exp(-k / (.030 + .06 * z)); f[i:j] = q * sc; e[i:j] = g * np.minimum(1, k / a) * (hold + (1 - hold) * np.exp(-k / .09)) * np.clip((L_ - k) / (.045 + .05 * z), 0, 1); vb[i:j] = np.clip((k - .22) / .30, 0, 1)
    if not len(notes): return np.zeros(n)
    f[f == 0] = hz_(notes[0][2]); T_ = np.arange(n) / SR; slow = lambda c, s: (lambda q: q / (q.std() + 1e-9))(filt(np.random.default_rng(seed * 31 + s).normal(0, 1, n), c)); f = np.exp(smooth(np.log(f), .012 + .05 * z)); f = f * (1 + vib * vb * np.sin(2 * np.pi * 5.3 * T_ + seed)) * 2 ** ((3 * slow(3, 1) + z * (26 * slow(.9, 2) + 22 * np.sin(2 * np.pi * (.55 + .07 * (seed % 5)) * T_ + seed) - 14)) / 1200)
    e = smooth(e, .008) * (1 + .03 * slow(9, 3) + z * .10 * slow(3, 4)); e = np.clip(e, 0, 1.4); ph = 2 * np.pi * np.cumsum(f) / SR; fm_ = np.median(f); K = int(min(26, 9500 / fm_)); y = np.zeros(n); q = 1.0 - .45 * z
    for k in range(1, max(2, K) + 1):
        if odd and k % 2 == 0: w0 = .10
        else: w0 = 1.0
        fk = fm_ * k; w = w0 * k ** -roll * (.30 + sum(g * np.exp(-((fk - c) / b) ** 2) for c, b, g in F)); w *= np.exp(-max(0, k - 1) * .10 * (1.2 - q * bright)); y += w * np.sin(ph * k + .4 * k) * np.power(e + 1e-6, 1 + .16 * (k - 1) ** .8)
    nz = filt(r.normal(0, 1, n), [min(6000, fm_ * 2), min(12000, max(3000, fm_ * 7))], 'band'); y = y / (np.abs(y).max() + 1e-9) + br * (1 + 2.5 * z) * nz / (nz.std() + 1e-9) * e * .5; return y / (np.abs(y).max() + 1e-9)

# ---------------- what is hit ----------------
def bassdrum(size=1.0, d=1.0, seed=1, hard=1.0):
    """The big drum: a felt head on a skin as wide as a door (settings from a search with the sound tagger: a falling sine alone is a drum machine). hard: how much of the stroke one hears on a phone, which has no bass."""
    t = T(d); r = np.random.default_rng(seed); y = 0; u = lambda q: q / (np.abs(q).max() + 1e-9)
    for m, a, q in ((1, 1, .33), (1.59, .42, .20), (2.14, .10, .13), (2.65, .50, .10)): f = 55 * size * m * (1 + .16 * np.exp(-t / .03)); y = y + a * np.sin(2 * np.pi * np.cumsum(f) / SR + m) * decay(d, q, .003)
    return u(y + 1.15 * hard * u(filt(r.normal(0, 1, len(t)), [80, 1300], 'band') * decay(d, .045, .002)) + .14 * hard * u(filt(r.normal(0, 1, len(t)), [900, 4200], 'band') * decay(d, .012, .001)))
def snare(d=.16, seed=1, soft_=0.0): r = np.random.default_rng(seed); t = T(d); y = filt(r.normal(0, 1, len(t)), [1400, 8500 - 3500 * soft_], 'band') * decay(d, .035 + .02 * soft_, .001) + .35 * np.sin(2 * np.pi * 196 * t) * decay(d, .03, .001); return y / np.abs(y).max()
def cymbals(d=1.6, seed=1, soft_=0.0):
    """Two brass plates."""
    r = np.random.default_rng(seed); t = T(d); y = filt(r.normal(0, 1, len(t)), [2600, 13000 - 5000 * soft_], 'band') * decay(d, .30, .004 + .02 * soft_) * 1.2; y += sum(np.sin(2 * np.pi * f * t + r.uniform(0, 6)) * decay(d, q, .003) for f, q in zip(r.uniform(1800, 7600, 14), r.uniform(.15, .6, 14))) * .10; return y / np.abs(y).max()
def triangle(d=1.4, f=4180.0): t = T(d); y = sum(a * np.sin(2 * np.pi * f * m * t) * decay(d, q, .001) for m, a, q in ((1, 1, .40), (1.47, .5, .30), (2.09, .35, .2), (.61, .15, .5))); return y / np.abs(y).max()
def glock(f, d=1.0): t = T(d); y = np.sin(2 * np.pi * f * t) * decay(d, .30, .001) + .30 * np.sin(2 * np.pi * f * 2.756 * t) * decay(d, .07, .001) + .10 * np.sin(2 * np.pi * f * 5.4 * t) * decay(d, .03, .001); return y / np.abs(y).max()

# ---------------- the tune ----------------
# "The Slowest Parade", in B flat: (beat, length, midi). Eight bars of four, with one note before the first bar.
TUNE = [(-1, 1, 65), (0, 1, 70), (1, 1, 69), (2, 1, 70), (3, 1, 65), (4, 2, 67), (6, 2, 62), (8, 1, 63), (9, 1, 62), (10, 1, 63), (11, 1, 60), (12, 3, 65), (15, 1, 65), (16, 1, 70), (17, 1, 69), (18, 1, 70), (19, 1, 65), (20, 1, 67), (21, 1, 69), (22, 1, 70), (23, 1, 72), (24, 2, 74), (26, 1, 72), (27, 1, 69), (28, 3, 70)]
UNDER = [(0, 4, 62), (4, 2, 62), (6, 2, 58), (8, 4, 55), (12, 2, 57), (14, 1, 60), (15, 1, 57), (16, 4, 62), (20, 2, 63), (22, 2, 64), (24, 2, 65), (26, 2, 63), (28, 3, 62)]      # what the trombones do meanwhile
HALF = [((58, 62, 65), 34, 41), ((58, 62, 65), 34, 41), ((58, 62, 67), 43, 38), ((58, 62, 67), 43, 38), ((58, 63, 67), 39, 46), ((57, 60, 63), 36, 41), ((57, 60, 63), 41, 36), ((57, 60, 63), 41, 41), ((58, 62, 65), 34, 41), ((58, 62, 65), 34, 41), ((58, 63, 67), 39, 43), ((58, 60, 64), 36, 40), ((58, 62, 65), 41, 41), ((57, 60, 63), 41, 41), ((58, 62, 65), 34, 41), ((58, 62, 65), 34, 34)]      # for every half bar: the chord of the horns, the bass now, the bass if it is the second half
def march(clock, b0, b1, z=.12, parts=('trumpet', 'clar', 'bone', 'althorn', 'sousa', 'glock'), seed=1, wet=.14, room=1.4, drum_=0.0, plates=0.0, snare_=0.0, obl=0.0, tail=1.5, lo=9000):
    """The band from beat b0 to beat b1 on any clock (clock(beat) -> seconds). z: 0 awake, 1 zombies. Beat b0 is at second 0 of what comes back. Two channels, peak 1."""
    t0 = clock(b0); D = clock(b1) - t0 + tail; out = np.zeros((int(D * SR), 2)); tm = lambda b: clock(b) - t0; inn = lambda b: b0 - 1e-6 <= b < b1 - 1e-6; r = np.random.default_rng(seed)
    def rep(P): return [(b + 32 * q, d, m) for q in range(int((b0 - 32) // 32), int(b1 // 32) + 2) for b, d, m in P if inn(b + 32 * q)]
    def put(y, g, pan):
        m = min(len(y), len(out)); out[:m, 0] += y[:m] * g * min(1, 1 - pan); out[:m, 1] += y[:m] * g * min(1, 1 + pan)
    def line(P, kind, g, pan, up=0, sd=0, gap=.10, short=None): put(wind([(tm(b), (tm(min(b + d, b1)) - tm(b)) * (short or 1), m + up, 1.0 if b % 4 < .01 else .88) for b, d, m in P], D, kind, z, seed * 100 + sd, gap), g, pan)
    mel = rep(TUNE)
    if 'trumpet' in parts: line(mel, 'trumpet', .42, -.25, 0, 1); line(mel, 'trumpet', .26, .15, 0, 2)
    if 'clar' in parts: line(mel, 'clar', .24, .45, 12, 3)
    if 'bone' in parts: line(rep(UNDER), 'bone', .32, .30, 0, 4, .05)
    if 'solo' in parts: line(mel, 'clar', .40, 0, 0, 5, .06)
    hb = [(2 * q, HALF[q % 16]) for q in range(int(b0 // 2) - 1, int(b1 // 2) + 1)]
    if 'sousa' in parts: line([(b, 1, bs) for b, (c, bs, b2) in hb if inn(b)] , 'sousa', .50, .05, 0, 6, .22)
    if 'althorn' in parts: [line([(b + 1, .5, c[i]) for b, (c, bs, b2) in hb if inn(b + 1)], 'althorn', .17, -.45 + .3 * i, 0, 7 + i, .15) for i in range(3)]
    if 'glock' in parts: [(lambda y, i: put(np.concatenate([np.zeros(i), y]), .10, .5))(glock(hz_(m + 24), .9), int(max(0, tm(b) + z * abs(r.normal(0, .05))) * SR)) for b, d, m in mel]
    if obl: ob = [(b + h, .5, (c[(i + int(2 * h)) % 3] + (24 if (i % 2) else 12)) + (12 if c[(i + int(2 * h)) % 3] < 60 else 0)) for i, (b, (c, bs, b2)) in enumerate(hb) for h in (0, .5, 1, 1.5) if inn(b + h)]; line(ob, 'picc', .16 * obl, -.6, 0, 11, .25)
    hit = lambda y, t, g, pan=0: (lambda i, m: (out.__setitem__((slice(i, i + m), 0), out[i:i + m, 0] + y[:m] * g * min(1, 1 - pan)), out.__setitem__((slice(i, i + m), 1), out[i:i + m, 1] + y[:m] * g * min(1, 1 + pan))))(int(max(0, t) * SR), min(len(y), max(0, len(out) - int(max(0, t) * SR))))
    if snare_: [hit(snare(.13, int(b * 4) % 9, .3), tm(b) + r.normal(0, .003), .16 * snare_ * (1 if h == 0 else .45), .2) for q in range(int(b0), int(b1) + 1) for h in (0, .5, .75) for b in (q + h,) if inn(b) and (h < .7 or q % 4 == 3)]
    if drum_: [hit(bassdrum(1.0, .7, 3), tm(b), .62 * drum_) for q in range(int(b0 // 2), int(b1 // 2) + 1) for b in (2 * q,) if inn(b)]
    if plates: [hit(cymbals(1.1, q % 5, .3), tm(b), .20 * plates * (1 if q % 2 == 0 else .55), -.3) for q in range(int(b0 // 2), int(b1 // 2) + 1) for b in (2 * q,) if inn(b)]
    y = reverb(filt(out.T, lo).T, room, room * .30, 5200, wet, 71)[:len(out)]; return y / (np.abs(y).max() + 1e-9)
# "On Tiptoe", the tune under the first four nights: G minor, and B flat when things go well. The march itself is kept for the parade.
TIP = [(0, .5, 55), (.5, .5, 58), (1, 1, 62), (2, .5, 61), (2.5, .5, 62), (3, 1, 58), (4, .5, 60), (4.5, .5, 63), (5, 1, 67), (6, .5, 66), (6.5, .5, 67), (7, 1, 63), (8, .5, 55), (8.5, .5, 58), (9, 1, 62), (10, .5, 61), (10.5, .5, 62), (11, 1, 58), (12, .5, 60), (12.5, .5, 57), (13, 1, 54), (14, 1.5, 55)]
TOP = [(0, .5, 58), (.5, .5, 62), (1, 1, 65), (2, .5, 64), (2.5, .5, 65), (3, 1, 62), (4, .5, 60), (4.5, .5, 63), (5, 1, 67), (6, .5, 66), (6.5, .5, 67), (7, 1, 63), (8, .5, 58), (8.5, .5, 62), (9, 1, 65), (10, .5, 64), (10.5, .5, 65), (11, 1, 62), (12, .5, 60), (12.5, .5, 63), (13, 1, 57), (14, 1.5, 58)]
TIPH = [((58, 62, 67), 43, 38), ((58, 62, 67), 43, 38), ((60, 63, 67), 36, 43), ((60, 63, 67), 36, 43), ((58, 62, 67), 43, 38), ((58, 62, 67), 43, 38), ((57, 60, 62), 38, 45), ((58, 62, 67), 43, 43)]
TOPH = [((58, 62, 65), 46, 41), ((58, 62, 65), 46, 41), ((58, 63, 67), 39, 46), ((58, 63, 67), 39, 46), ((58, 62, 65), 46, 41), ((58, 62, 65), 46, 41), ((57, 60, 63), 41, 36), ((58, 62, 65), 46, 46)]
def tiptoe(beat, b0, b1, lead='bsn', major=False, z=.10, pizz=1.0, low=1.0, tick_=0.0, up=0, seed=1, tail=1.2, wet=.25):
    """Sixteen beats, round and round. beat: seconds. lead: a kind of WIND, 'glock', 'uke' or None. tick_: a drum stick on the rim. Two channels, peak 1."""
    D = (b1 - b0) * beat + tail; out = np.zeros((int(D * SR), 2)); tm = lambda b: (b - b0) * beat; P = [(b + 16 * q, d, m + up) for q in range(int(b0 // 16) - 1, int(b1 // 16) + 2) for b, d, m in (TOP if major else TIP) if b0 - 1e-6 <= b + 16 * q < b1 - 1e-6]; r = np.random.default_rng(seed)
    def hit(y, t, g, pan=0.0):
        k = int(max(0, t) * SR); m = min(len(y), len(out) - k)
        if m > 0: out[k:k + m, 0] += y[:m] * g * min(1, 1 - pan); out[k:k + m, 1] += y[:m] * g * min(1, 1 + pan)
    if lead in WIND: y = wind([(tm(b), d * beat, m, 1.0 if b % 1 < .1 else .8) for b, d, m in P], D, lead, z, seed * 10 + 3, .30, .8); hit(y, 0, .44, -.12)
    elif lead: [hit((glock if lead == 'glock' else uke)(hz_(m + (12 if lead == 'glock' else 0)), .8), tm(b), .34, -.12) for b, d, m in P]
    for q in range(int(b0 // 2) - 1, int(b1 // 2) + 1):
        c, bs, b2 = (TOPH if major else TIPH)[q % 8]
        for b, m in ((2 * q, bs), (2 * q + 1, None)):
            if not b0 - 1e-6 <= b < b1 - 1e-6: continue
            if m and low: hit(pluck(hz_(m), .55, 1500), tm(b), .46 * low, .05)
            if not m and pizz: [hit(uke(hz_(n), .30, 3 + i), tm(b) + .012 * i, .15 * pizz, .35) for i, n in enumerate(c)]
            if tick_: hit(rim(), tm(b + .5), .10 * tick_, -.4)
    y = reverb(out, 1.1, .3, 5000, wet, 77)[:len(out)]; return y / (np.abs(y).max() + 1e-9)
def faraway(x, cut=850, d=3.4, wet=1.1): """Over the roofs, at night."""; y = filt(x.T, cut).T if x.ndim == 2 else filt(x, cut); y = reverb(y, d, d * .30, cut * 1.6, wet, 72); return y / (np.abs(y).max() + 1e-9)

# ---------------- people ----------------
# Groans made from nothing were a chainsaw to the tagger. A real voice that says "Ohhhhh", bent down and pulled long, is a groan to it (.23) and a grunt (.48).
SOUNDS = dict(uh='Uhhhhh.', ugh='Uuuugh.', mm='Mmmmmh.', oh='Ohhhhh.', ah='Aaaahh.', ngh='Urrrgh.', aw='Awwwww.')
def groan(ep, voice='bm_lewis', kind='oh', f=88.0, d=1.9, up=.12, fall=.22):
    """Somebody who has been awake for five days and wants something. Best: bm_lewis with oh, ngh, ugh, uh; am_onyx with uh, ngh."""
    return peak1(repitch(spoken(ep, f'mo_{kind}_{voice}', SOUNDS[kind], voice, .6), lambda u: f * (1 + up * np.sin(np.pi * min(1, u * 1.6)) - fall * u), d))
WHO_ = (('bm_lewis', 'oh', 88), ('bm_lewis', 'ngh', 80), ('am_onyx', 'uh', 92), ('bm_lewis', 'ugh', 96), ('af_nicole', 'oh', 168), ('bm_lewis', 'uh', 104), ('am_onyx', 'ngh', 84), ('bf_emma', 'ngh', 180), ('bm_lewis', 'aw', 90), ('am_onyx', 'oh', 100), ('af_nicole', 'ah', 190), ('am_fenrir', 'uh', 110))
_groans = {}
def horde(ep, d, n=16, seed=3, far=0.0, wet=.35, calm=0.0):
    """Many of them for d seconds, near and far. n: how many groans in six seconds. calm: they stand still and only mumble. far: 0 in front of us, 1 behind a wall or down the street."""
    r = np.random.default_rng(seed); out = np.zeros((int((d + 2.8) * SR), 2))
    if ep not in _groans: _groans[ep] = [groan(ep, v, k, f, d_, u_, w_) for i, (v, k, f) in enumerate(WHO_) for d_, u_, w_ in ((1.5 + .1 * (i % 5), .12, .22), (2.3 - .1 * (i % 4), .05, .12))]
    Y = _groans[ep]
    for i in range(int(n * d / 6) + 1):
        y = Y[int(r.integers(0, len(Y) // 2)) * 2 + int(r.uniform() < .3 + .6 * calm)]; y = resample_poly(y, 100, int(100 * r.uniform(.88, 1.14))); k = int(max(0, r.uniform(-.3, d)) * SR); m = min(len(y), len(out) - k); p = r.uniform(-.95, .95); g = r.uniform(.25, 1.0); out[k:k + m, 0] += y[:m] * g * min(1, 1 - p); out[k:k + m, 1] += y[:m] * g * min(1, 1 + p)
    y = reverb(filt(out.T, 5200 - 4400 * far).T, 1.6, .45, 2600, wet + .5 * far, 73)[:int(d * SR)]; k = np.arange(len(y)) / SR; y = y * (np.clip(k / .25, 0, 1) * np.clip((d - k) / .35, 0, 1))[:, None]; return y / (np.abs(y).max() + 1e-9)
def sung(a, notes, D, oc=0, det=1.0, seed=1, lag=0.0, vib=.006, scoop=.05):
    """One recorded voice moved to every note. notes: [(start s, length s, midi, loudness)]."""
    r = np.random.default_rng(seed); out = np.zeros(int((D + 1.0) * SR)); C = {}
    for t0, d, m, g in notes:
        f = hz_(m + oc) * det; k = (round(f, 1), round(d, 2))
        if k not in C: C[k] = peak1(repitch(a, lambda u, f=f, d=d: f * (1 - scoop * np.exp(-u * d / .07)) * (1 + vib * np.sin(2 * np.pi * 5 * u * d + seed)), max(.12, d * .95), 70, 440))
        y = C[k] * g; i = int(max(0, t0 + lag + r.normal(0, .012)) * SR); n_ = min(len(y), len(out) - i)
        if n_ > 60: e = np.minimum(1, np.arange(n_) / (.03 * SR)) * np.minimum(1, (n_ - np.arange(n_)) / (.08 * SR)); out[i:i + n_] += y[:n_] * e
    return out
SINGERS = (('bm_lewis', 'oh', -12), ('am_onyx', 'mm', -12), ('af_nicole', 'oh', 0), ('am_fenrir', 'mm', -12), ('bf_emma', 'mm', 0), ('bm_lewis', 'oh', -24), ('am_eric', 'oh', -12), ('af_bella', 'mm', 0), ('am_liam', 'mm', -12), ('am_onyx', 'oh', -12))
def choir(ep, notes, D, n=6, seed=2, late=.03, off=.006, wet=.40, cut=4200, first=0):
    """A lot of people hum the same tune, more or less (the tagger says Chant and Mantra). notes: [(start s, length s, midi, loudness)], written an octave above the men. late, off: how far apart they are in time and in tune."""
    r = np.random.default_rng(seed); out = np.zeros((int((D + 1.0) * SR), 2))
    for i in range(first, first + n):
        v, k, o = SINGERS[i % len(SINGERS)]; y = sung(peak1(spoken(ep, f'mo_{k}_{v}', SOUNDS[k], v, .6)), notes, D, o, 1 + r.normal(0, off), i + 1, abs(r.normal(0, late))); q = -.8 + 1.6 * ((i * .37) % 1); g = r.uniform(.6, 1); m = min(len(y), len(out)); out[:m, 0] += y[:m] * g * min(1, 1 - q); out[:m, 1] += y[:m] * g * min(1, 1 + q)
    y = reverb(filt(out.T, cut).T, 1.8, .5, 3600, wet, 74)[:len(out)]; return y / (np.abs(y).max() + 1e-9)
def foot4(r, side=0):
    """A slipper on a road: heel, toe, and a little scuff of the sole. From four searches with the sound tagger on the rhythm of the film (left, left, left right left), alone AND with the narrator on top. A sharper step is a hammer as soon as somebody speaks over it, one with more scuff is a whip, many sharp ones together are a firecracker."""
    n = int(.40 * SR); x = np.zeros(n); u = lambda q: q / (np.abs(q).max() + 1e-9)
    for g, lo, hi, at, ta, t0 in ((1.0, 184, 816, .024, .010, 0.0), (.511, 444, 4986, .0331, .0297, .1139)):
        m = int(.26 * SR); a = np.arange(m) / SR; y = filt(r.normal(0, 1, m), [lo * r.uniform(.85, 1.15) * (1 if side else .9), hi * r.uniform(.85, 1.15)], 'band') * np.clip(a / at, 0, 1) * np.exp(-np.clip(a - at, 0, 9) / ta); i = int(t0 * r.uniform(.8, 1.2) * SR); e = min(m, n - i); x[i:i + e] += u(y)[:e] * g * r.uniform(.8, 1)
    a = np.arange(n) / SR; x += u(filt(r.normal(0, 1, n), [1704, 7944], 'band') * np.clip((a - .0244) / .04, 0, 1) * np.exp(-np.clip(a - .0244, 0, 9) / .0849)) * .090; return u(x)
def sole4(r, side=0):
    """The same step from somebody farther back: no click in it. Many hard steps at once are a firecracker, many soft ones are a crowd that walks (from a second search)."""
    u = lambda q: q / (np.abs(q).max() + 1e-9); n = int(.34 * SR); a = np.arange(n) / SR; y = u(filt(r.normal(0, 1, n), [240 * r.uniform(.85, 1.15) * (1 if side else .9), 1775 * r.uniform(.8, 1.2)], 'band') * np.clip(a / .045, 0, 1) * np.exp(-np.clip(a - .045, 0, 9) / .030)); g = int(.121 * r.uniform(.8, 1.2) * SR); z = np.zeros(n); z[g:] = y[:n - g] * .058
    return u(y + z + .284 * u(filt(r.normal(0, 1, n), [1500, 5437], 'band') * np.clip(a / .035, 0, 1) * np.exp(-a / .0724)))
def stomp(i=0, n=8, many=.12, near=.658, tight=.0108, d=.72):
    """One step of everybody: a slipper right in front of us and the town behind it. i: the how manieth step (even: the left foot), n: how many people, many: how loud they are (.07 a few, .18 a town)."""
    r = np.random.default_rng(900 + i); s = i % 2; out = np.zeros((int(d * SR), 2)); a = foot4(np.random.default_rng(93 + i % 5), s); m = min(len(a), len(out)); out[:m, 0] += a[:m] * (1 if not s else .6); out[:m, 1] += a[:m] * (.6 if not s else 1); c = np.zeros((int(d * SR), 2)); K = [sole4(np.random.default_rng(40 + j + 9 * (i % 4)), s) for j in range(9)]
    for j in range(n):
        y = resample_poly(K[j % 9], 100, int(100 * r.uniform(.82, 1.25))); q = r.uniform(-.9, .9); k = int(max(0, .02 + r.normal(0, tight)) * SR); m = min(len(y), len(c) - k); g = r.uniform(.3, 1); c[k:k + m, 0] += y[:m] * g * min(1, 1 - q); c[k:k + m, 1] += y[:m] * g * min(1, 1 + q)
    y = reverb(out * near + c / np.abs(c).max() * many, .7, .16, 4500, .217, 75)[:len(out)]; return y / (np.abs(y).max() + 1e-9)
def pins(d=1.2, seed=5):
    """Ten pins fall over."""
    r = np.random.default_rng(seed); out = np.zeros((int(d * SR), 2)); c = clack_ = None
    for i in range(26): t = abs(r.normal(0, .10)) + .010 * i; y = knock(r.uniform(520, 1500), .09) * r.uniform(.3, 1) * (1 - i / 34); y = y + .5 * stone(r.uniform(900, 1900), .09, i)[:len(y)] if len(stone(900, .09, 1)) >= len(y) else y; k = int(t * SR); m = min(len(y), len(out) - k); p = r.uniform(-.7, .7); (out.__setitem__((slice(k, k + m), 0), out[k:k + m, 0] + y[:m] * (1 - p)), out.__setitem__((slice(k, k + m), 1), out[k:k + m, 1] + y[:m] * (1 + p))) if m > 0 else None
    y = reverb(out, 1.0, .28, 5200, .25, 76)[:len(out)]; return y / (np.abs(y).max() + 1e-9)
def tap(d, seed=3):
    """Water runs from a tap into a sink."""
    r = np.random.default_rng(seed); n = int(d * SR); y = filt(r.normal(0, 1, n), [500, 5200], 'band') * (.8 + .2 * smooth(r.uniform(0, 1, n), .01) * 2) + .5 * np.asarray(bubbling(d + .1, int(16 * d), 420, 1600, seed)).reshape(-1)[:n]; return y / np.abs(y).max() * adsr(d, .05, .12)
