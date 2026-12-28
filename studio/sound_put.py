"""Sounds of Long 7: one bell that says A once every four seconds, a harmonica, engines that are a chord, a rope that runs out, an anchor under water, a toaster; and a tune.
The tune (`put7`) has four beats to the bar and one bar is one flash of the buoy: the bell on one, and then four notes that fall ("one, two, three, four"). The bell is always the same A, and the chords walk around it: it is the root,
the third, the fifth and the ninth of whatever comes by, so that the one thing that stands still sounds different every time. When he makes the light himself, the four notes climb instead."""
import math
from scipy.signal import resample_poly
from sound_lake import *
from sound_ridge import guitar
from sound_raft import hullhit, swell, radioair, on_radio, shipbell
BAR = 4.0
CH7 = {'Am': (45, 52, 57, 60, 64), 'F': (41, 48, 57, 60, 64), 'Dm': (38, 50, 57, 60, 65), 'G': (43, 50, 57, 59, 62), 'C': (36, 52, 55, 57, 64), 'F2': (41, 53, 57, 60, 65), 'Bm': (47, 53, 57, 62, 65), 'E': (40, 52, 57, 59, 64),
       'A': (45, 52, 57, 61, 64), 'D': (38, 50, 57, 62, 66), 'Bn': (47, 54, 57, 62, 66), 'Es': (40, 52, 57, 59, 64), 'Fs': (42, 54, 57, 61, 66)}
MIN7, MAJ7 = ('Am', 'F', 'Dm', 'G', 'C', 'F2', 'Bm', 'E'), ('A', 'D', 'Bn', 'Es', 'Fs', 'D', 'Bn', 'A')
FALL = ((72, 71, 67, 64), (72, 71, 67, 65), (74, 72, 69, 65), (74, 71, 67, 62), (76, 74, 72, 67), (76, 72, 69, 65), (74, 72, 71, 65), (71, 68, 64, 64))
FALLM = ((73, 71, 69, 64), (74, 73, 69, 66), (74, 73, 71, 66), (76, 74, 71, 68), (76, 73, 71, 69), (78, 74, 73, 69), (76, 74, 73, 71), (73, 71, 68, 69))
RISE = ((64, 66, 68, 71), (66, 69, 71, 74), (66, 69, 73, 74), (68, 71, 73, 76), (69, 73, 74, 76), (69, 73, 74, 78), (71, 74, 76, 78), (73, 76, 78, 80))
FOUR = ((1.0, .92), (1.9, .80), (2.75, .70), (3.5, .46))      # when the four notes come, in seconds after the bell: the way he counts
def cents(f, c): return f * 2 ** (c / 1200)
def bell7(near=1.0, d=3.8, bend=0.0, f=880.0, seed=5):
    """The light, as a sound: soft metal, and a small click in front of it when one is near. bend: cents it slides while it rings."""
    t = T(d); fr = f * 2 ** (bend * np.clip(t / 1.6, 0, 1) / 1200); ph = 2 * np.pi * np.cumsum(fr) / SR; x = np.sin(ph) * np.exp(-t / 1.15) + .55 * np.sin(ph / 2 + .3) * np.exp(-t / 1.5) + .34 * np.sin(2.0 * ph + 1) * np.exp(-t / .55) + .20 * np.sin(2.756 * ph) * np.exp(-t / .26) + .08 * np.sin(5.40 * ph) * np.exp(-t / .08)
    x *= np.clip(t / .004, 0, 1) * np.clip((d - t) / .3, 0, 1); x[:int(.03 * SR)] += click(1500) * .22 * near; y = reverb(x, 2.6, .8, 5200 if near > .5 else 2600, .30 + .45 * (1 - near), 51); return y / (np.abs(y).max() + 1e-9)
def harmonica(notes, seed=1, wah=1.0, wet=.35, dark=0.0):
    """notes: (when, seconds, MIDI number or two of them). A small one, in cupped hands that open and close; every note is drawn up from below. Found by a search with the sound tagger (Harmonica 0.93; with softer reeds it is a trumpet)."""
    D = max(a + d for a, d, _ in notes) + .3; out = np.zeros(int((D + .2) * SR)); r = np.random.default_rng(seed)
    for a, d, ms in notes:
        t = T(d + .06); y = 0; hand = 1 - .47 * wah * np.clip((t - .15) / .2, 0, 1) * (.5 + .5 * np.cos(2 * np.pi * 5.415 * t))
        for j, m in enumerate(sum(((q, q + 12) for q in (ms if isinstance(ms, (tuple, list)) else (ms,))), ())):
            f = hz(m) * 2 ** (-88 * np.exp(-t / .045) / 1200); ph = np.cumsum(f) / SR
            for s_, dt in ((1.0, 0), (1.0004, .3)): q = (ph * s_ + dt) % 1.0; y = y + (np.where(q < .10, np.sin(np.pi * q / .10), 0) - .0637) * (.6 if j % 2 else 1)
        y = filt(np.tanh(y * 2.56), [192, 7700 - 4300 * dark], 'band'); y = y + .855 * filt(y, [801, 1252], 'band') + .09 * filt(y, [2640, 4120], 'band'); y = y + filt(r.normal(0, 1, len(t)), [1400, 6200], 'band') * .093 * np.abs(y).max(); lowp = filt(y, 1000); y = lowp * (1 - hand) + y * hand
        e = np.clip(t / .047, 0, 1) * np.clip((d + .06 - t) / .06, 0, 1); i = int(a * SR); m_ = min(len(y), len(out) - i); out[i:i + m_] += (y * e)[:m_]
    y = reverb(out, 1.4, .35, 5200, wet, 23); return y / (np.abs(y).max() + 1e-9)
def nyl(m, d=1.9, seed=1): y = string(hz(m), d, .34, .9968, seed); return y / (np.abs(y).max() + 1e-9) * np.clip((d - T(d)[:len(y)]) / .1, 0, 1)
def organ7(ms, d, seed=1):
    """An old reed organ, the kind one pumps with the feet: slow, a little out of breath."""
    t = T(d); y = sum(np.sin(2 * np.pi * hz(m) * k * s * t + k * 1.3 + i) * g for i, m in enumerate(ms) for k, g in ((1, 1.0), (2, .55), (3, .40), (4, .16), (5, .12)) for s in (.9985, 1.0015)); y = filt(np.tanh(y / len(ms) * .8), [90, 2300], 'band') * (.86 + .14 * np.sin(2 * np.pi * .55 * t + seed)); return y / (np.abs(y).max() + 1e-9) * adsr(d, min(.35, d * .3), min(.45, d * .3))
def ooh(m, d, seed=1):
    """One singer, on one note."""
    t = T(d); r = np.random.default_rng(seed); f = hz(m) * 2 ** ((9 * np.sin(2 * np.pi * (4.7 + r.uniform(0, .7)) * t + r.uniform(0, 6)) * np.clip(t / .7, 0, 1) - 40 * np.exp(-t / .09) + r.uniform(-7, 7)) / 1200); ph = 2 * np.pi * np.cumsum(f) / SR; F = ((330, 90, 1.0), (760, 110, .5), (2500, 220, .06)); y = 0
    for k in range(1, 22):
        fk = hz(m) * k
        if fk > 4500: break
        y = y + sum(g / (1 + ((fk - c0) / b) ** 2) for c0, b, g in F) / k ** .55 * np.sin(k * ph + r.uniform(0, 6))
    y = y + filt(r.normal(0, 1, len(t)), [300, 1800], 'band') * .02; e = np.clip(t / (.10 + r.uniform(0, .08)), 0, 1) * np.clip((d - t) / .5, 0, 1); return y / (np.abs(y).max() + 1e-9) * e
def choir7(ms, d, n=3, seed=1, wet=.5):
    y = np.zeros((int((d + .3) * SR), 2)); r = np.random.default_rng(seed)
    for i, m in enumerate(ms):
        for j in range(n): x = ooh(m, d, seed * 17 + i * 5 + j); a = int(r.uniform(0, .05) * SR); p = r.uniform(-.6, .6); y[a:a + len(x), 0] += x * (1 - p); y[a:a + len(x), 1] += x * (1 + p)
    y = np.stack([reverb(y[:, 0], 2.8, .9, 4200, wet, 61)[:, 0], reverb(y[:, 1], 2.8, .9, 4200, wet, 67)[:, 1]], 1); return y / (np.abs(y).max() + 1e-9)
def put7(k0, k1, style='lull', lead='mouth', major=False, notes=None, seed=1, c0=0, up=0, lg=1.0, tail=2.6, wet=.20, cg=1.0):
    """Bars k0 to k1 of the tune, four seconds each (one bar is one flash; the bell itself is laid on separately). style: lull, tip, organ, storm, pulse, full, uke, bare. lead: mouth (harmonica), bsn, clar, vla, mbox, str, None."""
    D = (k1 - k0) * BAR + tail; m = Mix(D); P = MAJ7 if major else MIN7; TH = notes or (FALLM if major else FALL); st = lambda y: y if y.ndim == 2 else np.stack([y, y], 1)
    for k in range(k0, k1):
        t = (k - k0) * BAR; i7 = (k - c0) % 8; c = tuple(q + up for q in CH7[P[i7]])
        if style == 'lull':
            for i, q in enumerate((0, 2, 3, 4, 3, 2, 4, 3)): m.add(nyl(c[q] if q else c[0] + (12 if c[0] < 42 else 0), 1.9, seed + i + k % 3), t + .5 * i, (.30 if i == 0 else .19) * cg, .38 * math.sin(i * 1.7))
            m.add(norm(upright(hz(c[0]), 1.2)), t, .34 * cg); y = strings([c[1], c[3]], BAR * .99, seed + k, .3, att=.5); m.add(st(y / (np.abs(y).max() + 1e-9)), t, .10 * cg)
        elif style == 'tip':
            for i in range(4): m.add(norm(upright(hz(c[0] if i % 2 == 0 else c[1]), .5)), t + i, .40 * cg); [m.add(norm(pizz(q, .30, seed + i + j)), t + i + .5, .15 * cg, -.3 + .25 * j) for j, q in enumerate(c[2:5])]
        elif style == 'organ':
            y = organ7([c[1], c[2], c[3], c[4]], BAR * 1.02, k); m.add(st(y), t, .34 * cg); y = organ7([c[0] if c[0] > 40 else c[0] + 12], BAR * 1.02, k + 3); m.add(st(y), t, .20 * cg)
        elif style == 'storm':
            for i in range(16): y = strings([c[0] + 12 if i % 4 == 0 else c[1] if i % 2 == 0 else c[1] - 1 if i % 4 == 3 else c[0] + 12], .21, seed + i, .6, att=.015, rel=.06); m.add(st(y / (np.abs(y).max() + 1e-9)), t + .25 * i, (.44 if i % 4 == 0 else .25) * cg, .25 * (-1) ** i)
            m.add(bassdrum(1.0), t, .60 * cg); m.add(bassdrum(.7), t + 2.5, .34 * cg); m.add(norm(upright(hz(c[0]), .9)), t, .42 * cg)
        elif style == 'pulse':
            for i in range(8): y = strings([c[0] + 12, c[1]], .34, seed + i, .4, att=.02, rel=.12); m.add(st(y / (np.abs(y).max() + 1e-9)), t + .5 * i, (.34 if i % 4 == 0 else .20) * cg, .2 * (-1) ** i)
            y = strings([c[3], c[4]], BAR * .98, seed + k, .4, att=.7, trem=.35); m.add(st(y / (np.abs(y).max() + 1e-9)), t, .12 * cg)
        elif style == 'full':
            y = strings([c[0], c[1], c[2], c[3], c[4]], BAR * 1.0, seed + k, .75, att=.10); m.add(st(y / (np.abs(y).max() + 1e-9)), t, .40 * cg); m.add(bassdrum(.9), t, .36 * cg); m.add(norm(upright(hz(c[0]), 1.0)), t, .40 * cg)
            for i, q in enumerate((0, 2, 3, 4, 3, 2, 4, 3)): m.add(norm(harp(hz(c[q] + (12 if q else 0)), 1.7, seed + i)), t + .5 * i, .17 * cg, .4 * math.sin(i * 1.7))
        elif style == 'uke':
            for i, (q, g, dn) in enumerate(((0, 1.0, True), (1, .7, True), (1.5, .55, False), (2.5, .60, False), (3, .8, True), (3.5, .5, False))): m.add(st(np.asarray(strum([hz(x + 12) for x in c[1:5]], .8, dn, .014, seed + i))), t + q, .24 * g * cg, -.2)
            [m.add(norm(upright(hz(c[0] if i == 0 else c[1]), .7)), t + 2 * i, .44 * cg) for i in (0, 1)]; [m.add(filt(white(.05), [3500, 9500], 'band') * decay(.05, .016), t + .5 * i, (.05 if i % 2 else .028) * cg, .35) for i in range(8)]
        elif style == 'bare': y = strings([c[0], c[1]], BAR * .99, seed + k, .3, att=.6); m.add(st(y / (np.abs(y).max() + 1e-9)), t, .22 * cg)
        if lead:
            four = TH[i7]
            if lead == 'mouth': m.add(harmonica([(a, d, q + up) for (a, d), q in zip(FOUR, four)], seed + k, wet=.18), t, .40 * lg, .12)
            else: [m.add(ins6(lead, q + up, d * (.9 if lead not in ('bsn', 'stac') else .6), seed + q), t + a, .50 * lg, .16) for (a, d), q in zip(FOUR, four)]
    return reverb(m.b, 2.2, .6, 5200, wet, 43)[:int(D * SR)]
# ---------------- boats, ropes, an anchor ----------------
ENGCH = (33, 40, 45, 49, 52, 57, 61, 64, 69, 52, 45)      # eleven engines are one chord: A major, from the bottom up; the first is Pearl's
def putt(m, d, rate=26.0, seed=1, tone_=1.1):
    """A small diesel that stands and waits (from a search with the sound tagger: Idling, Engine). m: the note that is in it; tone_: how much of it one hears."""
    t = T(d); r = np.random.default_rng(seed); n = len(t); jit = np.cumsum(r.normal(0, 1, n)); jit = filt(jit - jit.mean(), 2.0, 'low', 1); jit = jit / (np.abs(jit).max() + 1e-9); ph = np.cumsum(rate * (1 + .03 * jit)) / SR; q = ph % 1.0; k = np.exp(-q / .373) * np.clip(q / .02, 0, 1) * (1 - .04 * (np.floor(ph) % 2))
    low = np.sin(2 * np.pi * hz(m) * t) + np.sin(2 * np.pi * 2 * hz(m) * t + 1) + .32 * np.sin(2 * np.pi * 3 * hz(m) * t + 2); y = np.tanh(low * 1.46) * (.02 + .98 * k) * tone_ + filt(r.normal(0, 1, n), [202, 2600], 'band') * k * 2.98 + filt(r.normal(0, 1, n), [900, 3800], 'band') * .06 * (.5 + .5 * k); y = filt(y, 3820); return y / (np.abs(y).max() + 1e-9)
def ropeout(d, seed=3):
    """A rope that runs over the rail, faster and then slower."""
    t = T(d); r = np.random.default_rng(seed); v = np.sin(np.pi * np.clip(t / d, 0, 1) ** .7) ** .6; ph = np.cumsum(38 + 60 * v) / SR; y = filt(r.normal(0, 1, len(t)), [500, 3600], 'band') * (.45 + .55 * np.abs(np.sin(np.pi * ph))) * v; return y / (np.abs(y).max() + 1e-9)
def ropetight(seed=2):
    """A wet rope takes the weight of a boat: a creak that climbs, and a deep note."""
    a = np.asarray(creak(.42, 150, 330, seed)); a = a if a.ndim == 1 else a.mean(1); y = np.zeros(int(1.9 * SR)); y[:len(a)] += norm(a) * .7; b = np.sin(2 * np.pi * np.cumsum(58 * (1 + .5 * np.exp(-T(1.4) / .05))) / SR) * np.exp(-T(1.4) / .35); i = int(.34 * SR); y[i:i + len(b)] += b; c = filt(white(.5), [900, 5200], 'band') * decay(.5, .11); y[i:i + len(c)] += c * .16; return y
def woodsplit(seed=2, d=1.2):
    """A small boat, bitten in two: a dozen dry knocks on top of a crack."""
    r = np.random.default_rng(seed); k = np.zeros(int(d * SR))
    for t in np.cumsum(r.uniform(.01, .07, 12)): q = knock(r.uniform(180, 460), .14) * r.uniform(.4, 1); i = int(t * SR); k[i:i + len(q)] += q
    c = np.asarray(crackle_ice(.55, seed + 1)); c = c if c.ndim == 1 else c.mean(1); k[:len(c)] += c[:len(k)] * .8; return k
def anchorhit(size=1.0, seed=1):
    """Iron on rock, twenty feet down: a dull ring, and sand."""
    y = np.zeros(int(1.6 * SR)); r = np.random.default_rng(seed); k = sum(a * tone(f, 1.2) * decay(1.2, q, .001) for f, a, q in ((212, 1, .20), (371, .7, .15), (598, .5, .10), (940, .3, .05))); y[:len(k)] += k; b = thump(52); y[:len(b)] += b * 1.2; s = filt(r.normal(0, 1, int(1.2 * SR)), [150, 1000], 'band') * decay(1.2, .28, .03); y[:len(s)] += s * .55 * size; return underwater(y, 1500)
def anchordrag(d, seed=4):
    """And the same iron, pulled over stones."""
    r = np.random.default_rng(seed); t = T(d); g = np.interp(t, np.linspace(0, d, int(d * 11) + 2), r.uniform(.15, 1, int(d * 11) + 2)); y = filt(r.normal(0, 1, len(t)), [160, 1500], 'band') * g; a = np.asarray(creak(d, 170, 120, seed)); a = a if a.ndim == 1 else a.mean(1); y[:min(len(a), len(y))] += norm(a)[:len(y)] * .9
    for q in np.arange(.05, d - .1, .17): k = clank(300 * r.uniform(.8, 1.3), .4); k = k if k.ndim == 1 else k.mean(1); i = int(q * SR); m_ = min(len(k), len(y) - i); y[i:i + m_] += k[:m_] * r.uniform(.2, .6)
    return underwater(y * adsr(d, .03, .12), 1700)
def toastpop():
    """Spring, two slices, and a bell that nobody needs."""
    y = np.zeros(int(1.3 * SR)); a = clank(520, .3); a = a if a.ndim == 1 else a.mean(1); y[:len(a)] += a * .7; b = boing(300, .35); y[:len(b)] += b * .35; k = thump(120) * .5; y[:len(k)] += k; c = ding(1568); i = int(.10 * SR); y[i:i + len(c)] += c * .35; return y[:int(1.3 * SR)]
def surfon(d, seed=2):
    """Water that breaks over something one cannot see."""
    y = lakeshore(d, seed, per=3.1, lo=220, hi=2600, fizz=.62, base=.30, peb=0.0); return y / (np.abs(y).max() + 1e-9)
def pour(d, seed=4):
    """Water runs off a rock that has just come out of the sea."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; y = filt(r.normal(0, 1, n), [500, 5200], 'band') * np.exp(-t / (d * .35)); im = np.zeros(n); np.add.at(im, r.integers(0, n, int(170 * d)), r.exponential(1, int(170 * d))); y += filt(im, [900, 7000], 'band') * 3 * np.exp(-t / (d * .6)); return y / (np.abs(y).max() + 1e-9) * np.clip(t / .08, 0, 1) * np.clip((d - t) / .3, 0, 1)
if __name__ == '__main__':      # python3 sound_put.py: listen to the pieces
    import soundfile as sf, os
    os.makedirs('audio/put', exist_ok=True)
    for k, x in dict(bell=bell7(), far=bell7(.2), lull=put7(0, 4), tip=put7(0, 2, 'tip', 'bsn'), organ=put7(0, 4, 'organ', 'mbox', True), storm=put7(0, 2, 'storm', None), pulse=put7(0, 2, 'pulse', None), full=put7(0, 4, 'full', 'str', True, RISE), uke=put7(0, 4, 'uke', 'mouth', True), mouth=harmonica([(0, 1.4, 64), (1.5, 2.2, 69)]),
                     choir=choir7((45, 57, 64, 69), 3.0), engine=putt(33, 3), rope=ropeout(3), tight=ropetight(), hit=anchorhit(), drag=anchordrag(1.6), toast=toastpop(), surf=surfon(4), pour=pour(3)).items(): x = np.asarray(x); sf.write(f'audio/put/{k}.wav', (x / (np.abs(x).max() + 1e-9) * .7).astype(np.float32), SR)
