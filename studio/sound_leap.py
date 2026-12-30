"""Sounds of Long 10 (The 29th): a night train, its whistle, a giant who writes with a pencil, a page of the calendar that is turned, one drop.
The tune (`night10`) is a month: twenty-eight beats, and then four in which nothing is played, only the wheels go on. Everybody hears that something is missing there. Four long ones on the whistle are exactly those four beats.
harm='F' is home, harm='D' the same notes over other basses (the whistle's chord F A C D is both). `polska10` is the tune in three, for a wedding in Sweden, and its last bar is empty as well: there they stamp."""
from sound_rhyme import *
from sound_put import harmonica
from sound_boots import diesel44
from sound_river import plopp, giggles
from sound_band import cymbals
lerp = lambda a, b, u: a + (b - a) * u
from sound_more import trainhorn, squeal, airbrake, blow
# ---------------- the tune ----------------
TUNE10 = [(0, 1, 69), (1, .5, 72), (1.5, .5, 74), (2, 1, 72), (3, 1, 69), (4, 1, 67), (5, .5, 69), (5.5, .5, 67), (6, 2, 65), (8, 1, 74), (9, .5, 77), (9.5, .5, 74), (10, 1, 72), (11, 1, 69), (12, 1, 67), (13, .5, 69), (13.5, .5, 72), (14, 2, 67),
          (16, 1, 74), (17, .5, 74), (17.5, .5, 77), (18, 1, 74), (19, 1, 70), (20, 1, 72), (21, .5, 74), (21.5, .5, 72), (22, 1, 69), (23, 1, 65), (24, 1, 67), (25, 1, 69), (26, 1, 70), (27, 1, 72)]
CH10 = {'F': (29, (60, 65, 69)), 'D': (38, (57, 62, 65)), 'C': (36, (58, 60, 64)), 'B': (34, (58, 62, 65)), 'G': (31, (58, 62, 67)), 'a': (33, (57, 60, 64)), 'A': (33, (57, 61, 64))}
HARM10 = {'F': 'FFFFDDCCBBFFGCFF', 'D': 'DDBBGGaaBBDDGaDD'}      # one letter for two beats
WHISTLE = (65, 69, 72, 74)
def two10(y): y = np.asarray(y, np.float64); return y if y.ndim == 2 else np.stack([y, y], 1)
def wheel10(k=0, soft_=0.0, seed=1):
    """One axle over the gap between two rails."""
    r = np.random.default_rng(seed + k); d = .20; t = T(d); y = np.sin(2 * np.pi * np.cumsum(92 * (1 + .5 * np.exp(-t / .012))) / SR) * np.exp(-t / .050) + .42 * filt(r.normal(0, 1, len(t)), [340, 1500 - 700 * soft_], 'band') * np.exp(-t / .022) + .16 * (1 - soft_) * np.sin(2 * np.pi * 655 * t) * np.exp(-t / .030) + .10 * (1 - soft_) * filt(r.normal(0, 1, len(t)), [2200, 6500], 'band') * np.exp(-t / .006); return p9(y)
WH = [(0, 1.0), (.32, .62)]
def night10(b0=0.0, b1=32.0, beat=.46, lead=('acc',), comp=None, low_='upr', perc=('rail',), harm='F', up=0, tail=1.6, wet=.18, seed=1, gl=1.0, gc=1.0, gb=1.0, gp=1.0, hold=False, toots=0.0, pads=0.0, third=0, room=1.6, lo=5600, late=.004, soft_=.35, legato=1.0):
    """The tune from beat b0 to b1 (32 beats, round and round). lead: who plays it. comp: 'uke', 'arp', 'pah', 'bossa'. perc: 'rail' (the wheels, also in the empty bar), 'shake', 'brush', 'block', 'claps', 'stomp', 'drum'. toots: the last bar is not empty any more."""
    D = (b1 - b0) * beat; m = Mix(D + tail); r = np.random.default_rng(seed); at = lambda b: (b - b0) * beat; SC = [65, 67, 69, 70, 72, 74, 76, 77]
    put = lambda y, t, g, pan=0.0: m.add(y, max(0.0, t), g, pan) if t > -.02 else None
    for rnd in range(int(b0 // 32), int((b1 - .01) // 32) + 1):
        for q, L_, n in TUNE10:
            B_ = 32 * rnd + q
            if not b0 - .01 <= B_ < b1 - .02: continue
            L2 = min(L_, b1 - B_) if hold else L_
            for i, w in enumerate(lead): put(note9(w, n + up, L2 * beat * legato, seed + int(3 * q)), at(B_) + r.normal(0, late), .62 * gl / math.sqrt(len(lead)) * (1.0 if abs(q - round(q)) < .01 else .80), (.14 * (-1) ** i) if len(lead) > 1 else 0)
            if third:
                j = [s for s in range(8) if SC[s] % 12 == n % 12]
                if j: n2 = n - {2: (3, 4, 4, 3, 3, 3, 4, 3)[j[0]], 5: (8, 9, 9, 8, 8, 9, 9, 8)[j[0]]}[third]; put(note9(lead[-1], n2 + up, L2 * beat * legato, seed + 7), at(B_) + .008, .36 * gl, -.3)
        for q in range(32):
            B_ = 32 * rnd + q
            if not b0 - .01 <= B_ < b1 - .02: continue
            t = at(B_); empty = q >= 28; nm = HARM10[harm][q // 2]; ro, tr = CH10[nm]; ro += up; tr = [v + up for v in tr]; same = q % 2 and HARM10[harm][q // 2] == nm
            if 'rail' in perc: [put(wheel10(q * 2 + i, soft_), t + beat * a, .30 * g * gp, .10 * (-1) ** q) for i, (a, g) in enumerate(WH)]
            if 'shake' in perc: [put(p9(filt(r.normal(0, 1, int(.05 * SR)), [4200, 11000], 'band') * decay(.05, .012)), t + beat * z, (.05 if z == 0 else .075 if z == .5 else .03) * gp, .35) for z in (0, .5, .75)]
            if 'brush' in perc: put(p9(filt(r.normal(0, 1, int(.22 * SR)), [1500, 7000], 'band') * decay(.22, .06, .02)), t, (.10 if q % 2 else .045) * gp, .25)
            if empty:
                if toots and q % 4 < 4: put(toot10(beat * .74), t, .42 * toots, .2); (put(p9(upright(hz(29 + 12), beat * .9)), t, .40 * gb) if low_ and q % 2 == 0 else None)
                continue
            if low_ in ('pizz', 'tuba', 'upr'): n_ = ro + (12 if low_ == 'pizz' or ro < 33 else 0) + (7 if same and ro < 36 else -5 if same else 0); put({'pizz': lambda: p9(pizz(n_, .5, seed)), 'tuba': lambda: p9(tuba(hz(n_), beat * .72)), 'upr': lambda: p9(upright(hz(n_), beat * .95))}[low_](), t, .42 * gb, -.04)
            if low_ == 'cello' and q % 2 == 0: put(p9(strings([ro + (12 if ro < 36 else 0)], 2 * beat * .98, seed + B_, .6, att=.10)), t, .34 * gb)
            if comp == 'uke': (put(p9(strum([hz(v) for v in tr], .5, True, .012, seed + q)), t, .22 * gc, .18) if q % 2 else None); put(p9(strum([hz(v) for v in tr], .3, False, .010, seed + q + 5)), t + beat * .5, .12 * gc, .18)
            if comp == 'arp': A_ = [ro + (24 if ro < 36 else 12), *tr]; [put(note9('harp', A_[(i + q % 2 * 2) % 4] + (12 if i == 1 and q % 2 else 0), .6, seed + i), t + beat * i / 2, .24 * gc, -.3 + .5 * i) for i in range(2)]
            if comp == 'pah': [put(note9('acc', v, beat * .34, seed), t + beat * .5, .13 * gc, .1 * j - .1) for j, v in enumerate(tr)]
            if comp == 'bossa': [[put(note9('nyl', v, beat * .4, seed), t + beat * z, .14 * gc, -.15 + .15 * j) for j, v in enumerate(tr)] for z in ((0, .75) if q % 2 == 0 else (.5,))]
            if pads and q % 2 == 0: put(p9(strings([ro + (24 if ro < 36 else 12), *tr], min(2 * beat, (b1 - B_) * beat) * .99, seed + B_, .8, att=.10, rel=.18)), t, .34 * pads)
            if 'claps' in perc and q % 2: [put(p9(clap()), t + r.uniform(0, .022), .16 * gp, r.uniform(-.8, .8)) for _ in range(6)]
            if 'stomp' in perc and q % 2 == 0: put(p9(thump(72)), t, .30 * gp); put(p9(filt(white(.08), [200, 1500], 'band') * decay(.08, .02)), t, .09 * gp)
            if 'drum' in perc and q % 4 == 0: put(p9(bassdrum(.9, .7, seed)), t, .40 * gp)
            if 'block' in perc: put(p9(woodblock(880 if q % 2 else 660)), t, .10 * gp, -.3)
    return np.asarray(reverb(m.b, room, .5, lo, wet, 31)[:int((D + tail) * SR)], np.float32)
POL10 = [[(0, .75, 69), (.75, .25, 72), (1, .5, 74), (1.5, .5, 72), (2, 1, 69)], [(0, .75, 67), (.75, .25, 69), (1, .5, 67), (1.5, .5, 65), (2, 1, 65)], [(0, .75, 74), (.75, .25, 77), (1, .5, 74), (1.5, .5, 72), (2, 1, 69)], [(0, .75, 67), (.75, .25, 69), (1, .5, 72), (1.5, .5, 69), (2, 1, 67)], [(0, .75, 74), (.75, .25, 74), (1, .5, 77), (1.5, .5, 74), (2, 1, 70)], [(0, .75, 72), (.75, .25, 74), (1, .5, 72), (1.5, .5, 69), (2, 1, 65)], [(0, 1, 67), (1, 1, 70), (2, 1, 72)], []]
FIP = dict(dr=.129, vib=.012, sc=.012, jit=.0058, f1=330.0, f2=380.0, f3=3664.0, a1=.149, a2=.612, a3=1.8, dry=.192, bn=.287, at=.055, cut=4100.0)      # by a search: Violin, fiddle .3
def fiddle10(notes, D, seed=1, drone=57, **k):
    """A country fiddle: one bow on two strings, a body of wood, a hand that shakes. notes: (when, seconds, MIDI)."""
    P = {**FIP, **k}; out = np.zeros(int((D + .3) * SR)); r = np.random.default_rng(seed)
    for i, (a, d, m) in enumerate(notes):
        t = T(d * .97 + .03); n = len(t); y = 0
        for mm, g in ((m, 1.0), (drone if drone else m, P['dr'])): f = hz(mm) * (1 + P['vib'] * np.sin(2 * np.pi * 5.6 * t + i) * np.clip((t - .10) / .1, 0, 1)) * (1 - P['sc'] * np.exp(-t / .022)) * (1 + P['jit'] * filt(r.normal(0, 1, n), 40) / .06); q = (np.cumsum(f) / SR + r.uniform()) % 1.0; y = y + g * filt(2 * q - 1, min(9000, hz(mm) * 30))
        y = p9(y); y = p9(P['dry'] * y + sum(gg * p9(reson(y, ff, bb)) for ff, bb, gg in ((P['f1'], 60, P['a1']), (P['f2'], 110, P['a2']), (P['f3'], 500, P['a3'])))) + P['bn'] * p9(filt(r.normal(0, 1, n), [1800, 8000], 'band')) * (.25 + np.exp(-t / .03)); e = np.clip(t / min(P['at'], d * .3), 0, 1) * (.72 + .28 * np.exp(-t / .10)) * np.clip((t[-1] - t) / .035, 0, 1); k_ = int(a * SR); q = min(n, len(out) - k_); out[k_:k_ + q] += (y * e)[:q]
    return p9(filt(filt(out, P['cut']), 200, 'high'))
def polska10(b0=0, b1=8, beat=.40, stamps=1.0, n=2, seed=1, tail=1.4, wet=.24, low=1.0, stop=None):
    """The tune in three, bars b0 to b1: fiddles, a drone, feet on two and three. stop: at this second every bow stops."""
    D = (b1 - b0) * 3 * beat; m = Mix(D + tail); N = [((3 * (k - b0) + a) * beat, d * beat, mm) for k in range(b0, b1) for a, d, mm in POL10[k % 8]]
    for i in range(n): y = fiddle10([(a + .004 * i, d, mm) for a, d, mm in N], D, seed + i, (57, 62)[i % 2]); m.add(y, .008 * i, .50 / math.sqrt(n), -.3 + .6 * i / max(1, n - 1))
    for k in range(b0, b1):
        t = (k - b0) * 3 * beat; e = k % 8 == 7; ro = CH10[HARM10['F'][(k % 8) * 2]][0]
        if low and not e: m.add(p9(strings([ro + (12 if ro < 36 else 0)], 3 * beat * .95, seed + k, .5, att=.05)), t, .30 * low)
        for q, g in ((1, .55), (2, 1.0)) if not e else ((0, 1.0), (1, 1.0), (2, 1.25)): [m.add(p9(thump(78 + 9 * j)), t + q * beat + .012 * j, .17 * g * stamps, -.5 + .5 * j) for j in range(3)]; m.add(p9(filt(white(.09), [240, 1900], 'band') * decay(.09, .022)), t + q * beat, .13 * g * stamps)
    y = np.asarray(m.b)
    if stop is not None: i = int(stop * SR); y[i:] *= np.exp(-np.arange(len(y) - i) / SR / .012)[:, None]
    return np.asarray(reverb(y, 1.5, .4, 5200, wet, 33)[:int((D + tail) * SR)], np.float32)
# ---------------- the train ----------------
WHP = dict(at=.1855, rl=.05, b0=.20, bt=.1698, b1=.1341, vib=.0003, det=.0109, roll=.7514, even=.5859, drv=1.4293, br=.5901, lo=677.0, hi=4682.0, cut=1800.0)      # found by a search with the sound tagger: Train whistle .6, Steam whistle .5
def whis10(d=1.22, far=0.0, seed=5, wet=.4575, k=1.0, rd=4.0):
    """One long one. Four notes that belong together, steam, and a voice that climbs into them. far: 0 here, 1 on the other side of the paper. k: a small train has a high one."""
    P = WHP; r = np.random.default_rng(seed); t = T(d + .25); n = len(t); at = min(P['at'], d * .3); e = np.clip(t / at, 0, 1) * np.clip((d + .06 - t) / P['rl'], 0, 1); bend = 1 - P['b0'] * np.exp(-t / min(P['bt'], d * .25)) - P['b1'] * np.clip((t - d + .10) / .16, 0, 1); y = 0
    for i, m in enumerate(WHISTLE): f = hz(m) * k * bend * (1 + P['vib'] * np.sin(2 * np.pi * (4.6 + .4 * i) * t + i)) * (1 + P['det'] * (i - 1.5)); ph = 2 * np.pi * np.cumsum(f) / SR + r.uniform(0, 6); y = y + sum(np.sin(h * ph + h) / h ** P['roll'] * (1 if h % 2 else P['even']) for h in range(1, 12)) * (1.0, .9, .95, .75)[i]
    y = np.tanh(p9(y) * P['drv']) + P['br'] * filt(r.normal(0, 1, n), [P['lo'], P['hi']], 'band') * (.55 + .45 * np.clip(1 - t / .3, 0, 1)); c = P['cut'] * k ** .7 * (1 - .62 * far); y = filt(p9(y * e), c); y = filt(y, c) if far > .2 else y
    return p9(reverb(y, rd, rd * .28, 4200 - 2600 * far, wet + 1.2 * far, 19))
def toot10(d=.34): return whis10(d, 0, 6, .22, 2.0, 1.4)
BRP = dict(seed=51, nv=3, f=3523.0, dr=.073, wb=.0272, roll=.876, sq=1.319, ns=.165, ru=1.459, wh=.287, g0=.233, gm=1.0, wet=.80)      # by a search: Train .35, Squeal .2
def brake10(d=3.6, **k):
    """Steel on steel, with everything that hangs on it."""
    P = {**BRP, **k}; t = T(d); u = t / d; r = np.random.default_rng(P['seed']); y = 0
    for j in range(P['nv']): f = P['f'] * r.uniform(.8, 1.35) * (1 - P['dr'] * u) * (1 + P['wb'] * filt(r.normal(0, 1, len(t)), 25) / .05); y = y + sum(np.sin(2 * np.pi * q * np.cumsum(f) / SR) / q ** P['roll'] for q in (1, 2, 3)) * np.clip(.4 + .6 * filt(r.normal(0, 1, len(t)), 9) / .03, 0, 2)
    ns, rum = filt(r.normal(0, 1, len(t)), [300, 5200], 'band'), filt(r.normal(0, 1, len(t)), [50, 380], 'band'); w = np.zeros(len(t)); a = 0.0; g = P['g0']
    while a < d - .1: q = wheel10(int(a * 10), 0); i = int(a * SR); m = min(len(q), len(w) - i); w[i:i + m] += q[:m]; a += g; g *= P['gm']
    y = p9(y) * P['sq'] + p9(ns) * P['ns'] + p9(rum) * P['ru'] * (1 - .7 * u) + w * P['wh']; return p9(reverb(y * np.clip(t / .05, 0, 1) * np.clip((d - t) / .08, 0, 1), 1.4, .4, 5200, P['wet'], 8))
def stop10(d=2.3, seed=15):
    """A whole train that brakes: the wheels run slower under the squeal (Train .68, Train wheels squealing .38)."""
    f = lambda y: p9(two10(y)[:int(d * SR)]); a, b = f(brake10(d, seed=seed)), f(outside10(d + .2)); m = min(len(a), len(b)); return p9(a[:m] + 1.2 * b[:m] * (np.clip((m - np.arange(m)) / m, 0, 1) ** .6)[:, None])
def hiss10(d=1.1): return p9(airbrake(d))
def idle10(d, k=0): y = np.asarray(diesel44(d, 24.0, 4 + k, 1.0)); return y
def inside10(d, beat=.46, k=0):
    """A car that rolls, from the inside: soft, round, and the joints of the rails."""
    n = int(d * SR); r = np.random.default_rng(40 + k); y = filt(r.normal(0, 1, n), [45, 260], 'band') * 1.5 + filt(r.normal(0, 1, n), [260, 900], 'band') * .22; y = y / np.abs(y).max() * .7; return np.stack([y, np.roll(y, 311)], 1)
def outside10(d, k=0): y = np.asarray(ftrain25(d, 1.0, seed=24 + k)); return y
def start10(d=2.6):
    """Slack: one car pulls at the next."""
    x = np.zeros(int((d + .4) * SR)); r = np.random.default_rng(3)
    for i, a in enumerate((0, .16, .30, .42, .53)): y = p9(clunk(210 + 25 * i, .3)); j = int(a * SR); m = min(len(y), len(x) - j); x[j:j + m] += y[:m] * (1 - .12 * i)
    return p9(reverb(x, 1.2, .35, 3600, .3, 6))
# ---------------- paper, pencil, water ----------------
def pencil10s(d=.5, seed=1, big=1.0):
    """A pencil. big: 0 on a desk (Writing .5, by a search), 1 as long as a street, heard from the paper: slower, lower, and the ground shakes a little."""
    k = 1.0 - .42 * big; D = d * k; r = np.random.default_rng(14 + seed); n = int(D * SR); x = np.zeros(n); t = 0.0
    while t < D - .02:
        L_ = min(r.uniform(.024, .117) * (1 + .7 * big), D - t); m = min(int(L_ * SR), n - int(t * SR))
        if m < 60: break
        q = np.arange(m) / SR; g = 1 + .32 * filt(r.normal(0, 1, m), 265) / .1; x[int(t * SR):int(t * SR) + m] += filt(r.normal(0, 1, m), [705, 2371], 'band') * np.clip(g, .1, 3) * np.sin(np.pi * np.clip(q / L_, 0, 1)) ** .633 * r.uniform(.5, 1); t += L_ * r.uniform(.9, 1.25) + r.uniform(0, .129) * (1 - .8 * big)
    lo = filt(r.normal(0, 1, n), [80, 400], 'band') * np.abs(x) / (np.abs(x).max() + 1e-9); y = p9(x) + (.47 + .5 * big) * p9(lo); m = int(d * SR); y = np.interp(np.linspace(0, n - 1, m), np.arange(n), y); return p9(reverb(y, .5 + 1.2 * big, .12 + .25 * big, 5000 - 1800 * big, .20 + .10 * big, 11))
def crumb10(seed=1): return p9(knock(260 + 60 * (seed % 5), .10))
def page10s(d=2.4, seed=29, up=True, big=1.0):
    """A page as big as the sky (by a search: Whoosh .4, Rustle .3). up=False: it comes down, so it is loudest at the end anyway."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; u = t / d; e = np.sin(np.pi * u ** (1.35 if up else 2.0)) ** (1.5 if up else 2.2); k = 1 - .35 * big; y = filt(r.normal(0, 1, n), [223 * k, 3600 * k], 'band') * e * (1 + .30 * np.sin(2 * np.pi * np.cumsum(2.5 + 9.4 * u) / SR)); y = p9(y); c = np.zeros(n)
    for _ in range(int(103 * d)): a = int(r.uniform(.05, .95) * n); m = min(int(r.uniform(.004, .03) * SR), n - a); c[a:a + m] += r.normal(0, 1, m) * np.exp(-np.arange(m) / SR / .006) * r.uniform(.2, 1) * e[a]
    c = p9(filt(c, [900, 9000], 'band')); lo = p9(filt(r.normal(0, 1, n), [38, 150], 'band') * e); return p9(reverb(y + .22 * c + .35 * big * lo, 1.0 + .8 * big, .28 + .2 * big, 4500 - 800 * big, .10 + .10 * big, 12))
def flop10(seed=1):
    """The page lies on the wall again."""
    a = p9(thump(58)); b = p9(filt(np.random.default_rng(seed).normal(0, 1, int(.5 * SR)), [160, 2600], 'band') * decay(.5, .07)); x = np.zeros(int(.8 * SR)); x[:len(a)] += a * .9; x[:len(b)] += b * .7; return p9(reverb(x, 2.2, .6, 2200, .45, 14))
def drop10s():
    """One drop, as big as a bathtub."""
    a = np.asarray(bigsplash(1.8, 5)); a = a.mean(1) if a.ndim == 2 else a; b = np.asarray(plopp(150.0)); x = np.zeros(int(2.2 * SR)); x[:len(a)] += p9(a)[:len(x)] * .8; m = min(len(b), len(x)); x[:m] += p9(b)[:m] * .9; t = thump(48); x[:len(t)] += p9(t) * .8; return p9(reverb(x, 1.8, .5, 3600, .30, 9))
def lamp10s(seed=1): return p9(np.concatenate([p9(click(900)) * .5, p9(filt(np.random.default_rng(seed).normal(0, 1, int(.42 * SR)), [200, 2600], 'band') * decay(.42, .09, .01))]))      # a flame goes out: pff
def clock10(n=8, beat=.80, wet=.27, seed=0):
    """A wall clock in a quiet room (by a search: Tick-tock .5, Clock .3)."""
    x = np.zeros(int((n * beat + .6) * SR)); t = T(.09)
    for i in range(n): r = np.random.default_rng(i + seed); y = np.sin(2 * np.pi * 5068 * t) * np.exp(-t / .0031) + 1.06 * np.sin(2 * np.pi * 5068 * 3.04 * t) * np.exp(-t / .0242) * .6 + .96 * filt(r.normal(0, 1, len(t)), [2000, 9000], 'band') * np.exp(-t / .003); y = y * (1 if i % 2 == 0 else .72); j = int(i * beat * SR) + 400; x[j:j + len(y)] += y; j += int(.0693 * SR); m = min(len(y), len(x) - j); x[j:j + m] += y[:m] * .134
    return p9(reverb(x + .030 * filt(np.random.default_rng(1).normal(0, 1, len(x)), [80, 2200], 'band'), 1.0, .25, 4000, wet, 15))
def coffee10(d=3.0, seed=2): y = np.asarray(bubbling(d, int(9 * d), 220, 620, seed)); y = y if y.ndim == 1 else y.mean(1); s = filt(np.random.default_rng(seed).normal(0, 1, len(y)), [900, 4200], 'band') * .10 * (.5 + .5 * np.sin(2 * np.pi * .9 * np.arange(len(y)) / SR)); return p9(p9(y) + s)
def rumble(d=2.0, seed=3): t = T(d); return p9(filt(np.random.default_rng(seed).normal(0, 1, len(t)), [26, 120], 'band') * np.clip(t / .08, 0, 1) * np.clip((d - t) / .2, 0, 1))
def cloth(d=.3, seed=3): t = T(d); r = np.random.default_rng(seed); return p9(filt(r.normal(0, 1, len(t)), [260, 2400], 'band') * np.sin(np.pi * t / d) ** .8 * (.6 + .4 * np.abs(filt(r.normal(0, 1, len(t)), 14)) / .03))
def through10(x, cut=900): y = np.asarray(x, np.float64); y = y.mean(1) if y.ndim == 2 else y; return p9(reverb(filt(filt(y, cut), 140, 'high'), 1.6, .45, cut * 1.4, .55, 16))      # what comes through a hole in the sky
def swing10s(i=0): y = np.asarray(squeak(.24, 900 + 60 * (i % 2))); return p9(filt(y, 2600) * adsr(len(y) / SR, .04, .10))
def flaps10(d=.8, seed=1):
    r = np.random.default_rng(seed); x = np.zeros(int((d + .1) * SR)); a = 0.0
    while a < d: y = p9(knock(r.uniform(900, 1500), .03)) * r.uniform(.4, 1); j = int(a * SR); m = min(len(y), len(x) - j); x[j:j + m] += y[:m]; a += r.uniform(.012, .034)
    return p9(filt(x, 5200))
if __name__ == '__main__':
    import sys, time; from whatis import whatis
    for nm, y, w in (('whistle', whis10(), ('Train whistle', 'Train horn', 'Steam whistle', 'Air horn, truck horn', 'Train')), ('four', np.concatenate([np.pad(two10(whis10())[:int(1.5 * SR)], ((0, int(.12 * SR)), (0, 0))) for _ in range(3)]), ('Train whistle', 'Train horn', 'Steam whistle', 'Train')), ('whistle far', whis10(1.2, .8), ('Train whistle', 'Train horn', 'Steam whistle')), ('horn', trainhorn(1.2, tuple(hz(m) for m in WHISTLE)), ('Train horn', 'Train whistle', 'Air horn, truck horn')),
                     ('brakes', brake10(), ('Train', 'Squeal', 'Air brake', 'Railroad car, train wagon', 'Skidding', 'Train wheels squealing')), ('outside', outside10(4), ('Train', 'Clickety-clack', 'Rail transport')), ('inside', inside10(4), ('Train', 'Rail transport', 'Vehicle')), ('pencil', pencil10s(2.0, 1, .4), ('Writing', 'Scratch', 'Scrape', 'Rub')), ('pencil big', pencil10s(2.0, 1, 1), ('Writing', 'Scrape', 'Rumble', 'Thunder')), ('page', page10s(), ('Whoosh, swoosh, swish', 'Wind', 'Crumpling, crinkling', 'Tearing')), ('drop', drop10s(), ('Splash, splatter', 'Water', 'Drip')),
                     ('clock', clock10(), ('Clock', 'Tick-tock', 'Tick')), ('coffee', coffee10(), ('Boiling', 'Water', 'Bubble')), ('fiddle', polska10(0, 4), ('Fiddle', 'Violin, fiddle', 'Folk music', 'Music')), ('harmonica', harmonica([(a * .5, d * .5, m) for a, d, m in TUNE10[:12]]), ('Harmonica', 'Music'))):
        q = whatis(two10(y), want=w); print(f'{nm:12s}', q, whatis(two10(y))[:3], flush=True)
    t0 = time.time(); y = night10(0, 16, .46, ('acc', 'glock'), 'uke', 'upr', ('rail', 'shake')); print('band', round(time.time() - t0, 1), 's', whatis(y)[:5])
