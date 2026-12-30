"""Sounds of Night 51 (black ice, and people who sweep). `pipes51`: bagpipes, a chanter over three drones; they play the six notes of the light, in major. `wheeze51`: the bag fills or runs empty. `stroke51`: one stroke of a corn broom on ice, `sweeping51`: two people at it, in time with the picture. `stone51`: something heavy that slides over ice, the sound that gave curling its name, the roaring game. `hush51`: tires on a wet road, and then none. `night51`, `day51`: the tune, whose shaker is the brooms."""
from sound_walk import *
from sound_fjord import strings, pizz, hz32, norm, cellos
from sound_river import woodblock, marimba
from sound_run import LIGHT, lighttune
import sound as _s
if 'bassdrum' not in globals(): from sound_band import bassdrum, snare, cymbals, glock
SW51 = 15.0; BT51 = 2 * np.pi / SW51      # how fast they sweep in the picture (radians a second), and so how long one beat is
PIPE51 = dict(tilt=.5123, f1=2200.0, b1=85.45, f2=4555.6, b2=406.0, g2=1.107, dr=.9646, air=.0264, jit=.0046, odd=-.331)      # by a search with the tagger: "Bagpipes" .93, made by hand it was .23 and "Ringtone" .40
def _reed51(f, n, tilt, odd, seed=1, jit=.0012):
    r = np.random.default_rng(seed); w = np.cumsum(f * (1 + jit * filt(r.normal(0, 1, n), 9) * 12)) / SR if np.ndim(f) else np.cumsum(np.full(n, f) * (1 + jit * filt(r.normal(0, 1, n), 9) * 12)) / SR; y = np.zeros(n); fm = float(np.mean(f)); K_ = int(min(26, 9500 / fm))
    for k in range(1, K_ + 1): y += np.sin(2 * np.pi * w * k + k * k * .7) * k ** -tilt * (1 - odd * (k % 2 == 0))
    return y
def chanter51(notes, P=None, seed=1, grace=True):
    """notes: (start, length, midi). It cannot be quiet and it cannot rest: every note goes on until the next one, and only grace notes separate them."""
    P = {**PIPE51, **(P or {})}; d = max(a + b for a, b, _ in notes); n = int(d * SR); f = np.zeros(n); N = sorted(notes)
    for i, (a, b, m) in enumerate(N): j = int(a * SR); k = int((N[i + 1][0] if i + 1 < len(N) else d) * SR); f[j:k] = hz32(m); g = int(.026 * SR); f[j:j + g] = hz32(m + (5 if i % 2 else 7)) if grace and i else f[j:j + g]
    f[f == 0] = hz32(N[0][2]); f = np.exp(filt(np.concatenate([np.full(2000, np.log(f[0])), np.log(f)]), 260, 'low', 1))[2000:]; y = _reed51(f, n, P['tilt'], P['odd'], seed, P['jit']); z = reson(y, P['f1'], P['b1']) + P['g2'] * reson(y, P['f2'], P['b2']) + .10 * y; return norm(z)
def drones51(d, root=50, P=None, seed=5, slide_=0.0):
    """Two tenors and a bass. slide_: seconds until the bag has its pressure."""
    P = {**PIPE51, **(P or {})}; n = int(d * SR); t = np.arange(n) / SR; b = 1 - .38 * np.exp(-t / max(.02, slide_ / 3)) if slide_ else 1.0; y = sum(a * _reed51(hz32(root + k) * (1 + e) * b * np.ones(n), n, .72, .15, seed + i, .0008) for i, (k, e, a) in enumerate(((0, .0012, .8), (0, -.0015, .8), (-12, 0, 1.0)))); return norm(reson(y, 620, 380) + .6 * reson(y, 1700, 700) + .25 * y)
def pipes51(notes, tail=0.0, root=50, start=0.0, P=None, seed=1):
    """Chanter and drones. start: how long the drones need to come up before the tune."""
    P = {**PIPE51, **(P or {})}; d = max(a + b for a, b, _ in notes); c = chanter51(notes, P, seed); D = drones51(d + start + tail, root, P, seed + 7, start); r = np.random.default_rng(seed); x = np.zeros(int((d + start + tail) * SR) + 8); i = int(start * SR); x[i:i + len(c)] += c; x[:len(D)] += P['dr'] * D; x += P['air'] * filt(r.normal(0, 1, len(x)), [300, 6000], 'band'); return reverb(norm(x), 1.0, .22, 6500, .10, 3)
def wheeze51(d=.6, up=True, seed=2):
    """The bag: it fills, or somebody sits down on it."""
    n = int(d * SR); u = np.arange(n) / n; f = hz32(50) * (.52 + .48 * u ** .5 if up else 1.02 - .55 * u ** 1.4); y = _reed51(f, n, .7, .2, seed, .004) + .8 * _reed51(f * 2.98, n, .8, .2, seed + 1, .004); w = np.random.default_rng(seed).normal(0, 1, n); z = reson(y, PIPE51['f1'], PIPE51['b1'] * 2) + PIPE51['g2'] * reson(y, PIPE51['f2'], PIPE51['b2']) + .5 * reson(y, 700, 400) + .10 * filt(w, [400, 5000], 'band'); return norm(z * (np.clip(u * 8, 0, 1) if up else np.clip((1 - u) * 3, 0, 1) * np.clip(u * 40, 0, 1)))
STR51 = dict(lo=1500.0, hi=7600.0, pw=1.25, bite=.45, grit=.30, low=.10)
def stroke51(d=.19, seed=1, P=None):
    """One stroke of a corn broom on ice."""
    P = {**STR51, **(P or {})}; r = np.random.default_rng(seed); n = int(d * SR); u = np.arange(n) / n; w = filt(r.normal(0, 1, n), [P['lo'], P['hi']], 'band'); e = np.sin(np.pi * u ** P['pw']) ** 1.1 + P['bite'] * np.exp(-u / .06); g = 1 - P['grit'] + P['grit'] * (r.random(n) > .5); return norm(w * e * g + P['low'] * filt(r.normal(0, 1, n), [250, 900], 'band') * e)
def sweeping51(t0, d, g1=1.0, g2=.8, hard=1.0, half=BT51 / 2):
    """Two people sweep from the second t0 of the film on. The strokes fall on the beats of the picture."""
    x = Mix(d + .3); k = int(np.ceil(t0 / half - 1e-6))
    while k * half < t0 + d - .05: q = k * half - t0; x.add(stroke51(.18, 1 + k % 7), q, (1.0 if k % 2 == 0 else .72) * g1 * hard, -.35); x.add(stroke51(.16, 11 + k % 5, dict(lo=2100.0, hi=8800.0)), q + .012, (.62 if k % 2 == 0 else .85) * g2 * hard, .35); k += 1
    return x.b
STO51 = dict(lo=70.0, hi=520.0, peb=26.0, bump=.55, hum=92.0, hg=.22, hiss=.10)
def stone51(d, v0=1.0, v1=1.0, seed=3, P=None):
    """Something heavy on pebbled ice. v0, v1: how fast it is at the beginning and at the end."""
    P = {**STO51, **(P or {})}; r = np.random.default_rng(seed); n = int(d * SR); u = np.linspace(v0, v1, n); w = r.normal(0, 1, n); y = filt(w, [P['lo'], P['hi']], 'band'); y = y / y.std(); ph = np.cumsum(P['peb'] * u) / SR; b = np.zeros(n); k = np.flatnonzero(np.diff(np.floor(ph + .25 * filt(r.normal(0, 1, n), 14) * 8)) > 0); b[k] = r.uniform(.4, 1, len(k)); b = lfilter([1], [1, -np.exp(-1 / (.012 * SR))], b); y = y * (1 - P['bump'] + P['bump'] * 2.2 * b / (b.max() + 1e-9)); y += P['hg'] * reson(w, P['hum'], 30) / (reson(w, P['hum'], 30).std() + 1e-9) + P['hiss'] * filt(w, [1800, 6000], 'band') / filt(w, [1800, 6000], 'band').std() * u; return norm(y * u ** .8)
def hush51(d, stop, seed=4):
    """Tires on a wet road. After the second stop they are on ice, and one hears nothing any more."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; w = r.normal(0, 1, n); y = filt(w, [700, 6500], 'band') * (.85 + .15 * np.sin(2 * np.pi * 7 * t)) + .8 * filt(w, [90, 500], 'band'); return norm(y * np.clip((stop - t) / .05, 0, 1))
def tok51(m=62, g=1.0): """A car has found its place.""" ; return norm(marimba(hz32(m), .9)[:int(.9 * SR)] + .5 * np.pad(knock(300, .08), (0, int(.9 * SR) - int(.08 * SR))))
CH51 = {False: ((38, (62, 65, 69, 65)), (36, (60, 64, 67, 64)), (38, (62, 65, 69, 65)), (33, (57, 60, 64, 60))), True: ((38, (62, 66, 69, 66)), (43, (62, 67, 71, 67)), (45, (61, 64, 69, 64)), (38, (62, 66, 69, 66)))}
TUNE51 = ((0, .5, 74), (.5, 1.5, 81), (2, .5, 79), (2.5, .5, 76), (3, 1, 78), (4, 2, 74), (6, .5, 76), (6.5, .5, 78), (7, .5, 79), (7.5, .5, 76), (8, .5, 74), (8.5, 1.5, 81), (10, .5, 79), (10.5, .5, 76), (11, 1, 78), (12, .5, 76), (12.5, .5, 73), (13, 2, 74), (15, .5, 78), (15.5, .5, 81))      # the six notes of the light, and what a piper makes of them
def tune51(b0, b1, major=False, bass_=1.0, off=1.0, fid=0.0, drums=0.0, lead=None, seed=1, up=0, wet=.10, beat=BT51):
    """Beats b0 to b1. Bass on one and three, something plucked in between, a fiddle that saws in eighths (fid), a pipe band's drums; lead: 'pipes', 'uke', 'glass' or 'marimba'."""
    m = Mix((b1 - b0) * beat + 1.4); C = CH51[major]
    for b in range(int(np.ceil(b0 - 1e-6)), int(np.ceil(b1 - 1e-6))):
        t = (b - b0) * beat; lo, P = C[(b // 4) % 4]
        if bass_ and b % 2 == 0: m.add(norm(upright(hz32(lo if b % 4 == 0 else lo + 7 if lo < 40 else lo - 5), .5)), t, .78 * bass_)
        if off and b % 2 == 1: [m.add(norm(uke(hz32(n + up), .4, seed + n)), t + .008 * i, .24 * off, -.2 + .15 * i) for i, n in enumerate(P[:3])]
        if drums: m.add(bassdrum(1.1, .7, 1 + b % 3), t, .50 * drums) if b % 2 == 0 else None; [m.add(snare(.10, 5 + b * 4 + i, .3), t + q * beat, g * .30 * drums, .15) for i, (q, g) in enumerate(((0, .55), (.25, .35), (.5, 1.0), (.75, .45)) if b % 2 else ((0, .9), (.5, .55), (.75, .7), (.875, .5)))]
        for e in (0, .5) if fid else ():
            n = P[(2 * (b % 4) + (1 if e else 0)) % 4] - 0; y = strings([n + (12 if e else 0)], beat * .36, seed + b % 5, .8, att=.012, rel=.05); m.add(norm(y), t + e * beat, (.50 if e else .36) * fid, .25)
    if lead:
        N = [((a + 16 * r_ - b0) * beat, L_ * beat, k + (0 if major or k not in (78, 73) else -1)) for r_ in range(int(b0 // 16), int(b1 // 16) + 1) for a, L_, k in TUNE51 if b0 - 1e-6 <= a + 16 * r_ < b1 - 1e-6]
        if N and lead == 'pipes': y = pipes51([(a, L_, k) for a, L_, k in N], 0); m.add(y, 0, .85)
        elif N: [m.add(norm({'uke': lambda: uke(hz32(k), .9, k), 'glass': lambda: glass(hz32(k + 12), 1.8), 'marimba': lambda: marimba(hz32(k), .7)}[lead]()), a, .62, .1) for a, L_, k in N]
    return reverb(m.b, 1.2, .3, 6000, wet, 11 + seed)[:int(((b1 - b0) * beat + 1.2) * SR)]
