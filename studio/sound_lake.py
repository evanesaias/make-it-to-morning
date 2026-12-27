"""Sounds of Long 6: a frozen lake that sings, two inches of ice with somebody on it, the same from below, a hand drill, a swan made of plastic, an awning in a storm, ribbon, a voice that hums far away; and a round.
The round (`round6`) is a tune in three of which everybody knows only one half: he hums A F E D and A C B flat A in the car (his half), and the six notes of the light (sound_run.lighttune) fit on top of it, note for note. In minor it is lonely, in F major the same six notes are company.
back=True plays the light's half from its last note to its first: that is what is heard as long as the nights count backwards."""
import math
from sound_booth import *
from sound_rollbed import projector33, barefoot, ratchet33, casters, eeks, kaching
from sound_fjord import strings, pizz, rockcrack, logknock
from sound_tent import blizzard, flapping, st2, snowpop, rustle
from sound_tide import harp, clar, norm, suck, letgo
from sound_band import glock, bassdrum, triangle
from sound_raft import singsaw, rubbery, squelch
from sound_run import lighttune
HIS = (((69, 1), (65, 1), (64, 1)), ((62, 2.8),), ((69, 1), (72, 1), (70, 1)), ((69, 2.8),), ((69, 1), (65, 1), (64, 1)), ((62, 2.8),), ((67, 1), (64, 1), (61, 1)), ((62, 2.8),))
HISM = HIS[:6] + (((67, 1), (64, 1), (60, 1)), ((65, 2.8),))
LIT = (((62, .5), (69, 1.5), (67, .5), (64, .5)), ((65, 1), (62, 1.8)))
LITB = (((62, 2), (65, 1)), ((64, .5), (67, .5), (69, 1.5), (62, .5)))      # the same six, last one first
CH6 = {'Dm': (38, 45, 50, 53, 57, 53), 'Bb': (34, 46, 50, 53, 58, 53), 'F': (41, 48, 53, 57, 60, 57), 'Gm': (43, 50, 55, 58, 62, 58), 'A': (45, 52, 57, 61, 64, 61), 'C': (36, 48, 52, 55, 60, 55)}
MIN6, MAJ6 = ('Dm', 'Dm', 'F', 'F', 'Bb', 'Gm', 'A', 'Dm'), ('F', 'Dm', 'F', 'F', 'Bb', 'Gm', 'C', 'F')
def ins6(name, m, d, seed=1):
    f = hz(m)
    if name == 'clar': return st2(norm(clar(f, max(.12, d * .92)))) * .55
    if name == 'stac': return st2(norm(clar(f, min(d * .6, .20)))) * .55
    if name == 'bsn': return st2(norm(bassoon(f / 2, max(.12, min(d * .8, .5))))) * .55
    if name == 'mbox': return st2(norm(mbox(f * 2, 1.7))) * .50
    if name == 'glass': return st2(norm(glass(f * 2, 2.2))) * .50
    if name == 'glock': return st2(norm(glock(f * 2, 1.0))) * .34
    if name == 'harp': return st2(norm(harp(f, 1.8, seed))) * .60
    if name == 'pizz': return st2(norm(pizz(m, .5, seed))) * .55
    if name == 'str': y = strings([m, m + 12] if m < 66 else [m - 12, m], d * .97, seed, .8, att=.05); return y / (np.abs(y).max() + 1e-9) * .62
    if name == 'vla': y = strings([m], d * .97, seed, .5, att=.09); return y / (np.abs(y).max() + 1e-9) * .50
    if name == 'saw': y = singsaw(((f, d),), seed=seed); y = st2(np.asarray(y)); return y / (np.abs(y).max() + 1e-9) * .42
    if name == 'hum': return st2(norm(humming(((f / 2, 1.0),), d, 1.0, 77 + seed))) * .60
def round6(b0=0, b1=8, beat=.5, style='harp', major=False, a=None, b='mbox', back=False, low=1.0, seed=1, up=0, ga=1.0, gb=1.0, tail=2.6, wet=.22):
    """Bars b0 to b1 of the round, three beats each. a, b: who plays his half and the light's half (None: nobody). style: harp, tip (on tiptoe), waltz, storm, full, bare."""
    D = (b1 - b0) * 3 * beat + tail; m = Mix(D); P = MAJ6 if major else MIN6; hs = HISM if major else HIS
    for k in range(b0, b1):
        t = (k - b0) * 3 * beat; c = CH6[P[k % 8]]; c = tuple(q + up for q in c)
        if style in ('harp', 'full'):
            for i in range(6): m.add(norm(harp(hz(c[i]), 1.7, seed + i + k % 3)), t + i * beat / 2, .26 * (1.2 if i == 0 else .8) * (.8 if style == 'full' else 1), .35 * math.sin(i * 1.3))
        if style == 'tip':
            m.add(norm(upright(hz(c[0]), .5)), t, .46 * low); [m.add(norm(pizz(q, .32, seed + i + j)), t + i * beat, .15, -.25 + .2 * j) for i in (1, 2) for j, q in enumerate(c[2:5])]
        if style == 'waltz':
            m.add(norm(bassoon(hz(c[0]) if c[0] > 40 else hz(c[0] + 12), min(.34, beat * .7))), t, .40 * low); m.add(norm(upright(hz(c[0]), .5)), t, .40 * low); [m.add(norm(pizz(q, .3, seed + i + j)), t + i * beat, .17, -.25 + .2 * j) for i in (1, 2) for j, q in enumerate(c[2:5])]; [m.add(triangle(.6), t + i * beat, .035, .3) for i in (1, 2)]
        if style == 'storm':
            for i in range(6): y = strings([c[1] if i % 2 else c[0] + 12], beat * .33, seed + i, .55, att=.02, rel=.09); m.add(y / (np.abs(y).max() + 1e-9), t + i * beat / 2, .42 if i == 0 else .26, .2 * (-1) ** i)
            m.add(norm(upright(hz(c[0]), .6)), t, .40 * low)
        if style in ('full', 'harp') and low: y = strings([c[0], c[1], c[3]] if style == 'harp' else [c[0], c[1], c[2], c[3], c[4]], 3 * beat * .98, seed + k, .35 if style == 'harp' else .7, att=.16 if style == 'harp' else .08); m.add(y / (np.abs(y).max() + 1e-9), t, (.17 if style == 'harp' else .36) * low)
        if style == 'full': m.add(bassdrum(.7), t, .30); m.add(norm(upright(hz(c[0]), .7)), t, .42)
        for who, g, hf in ((a, ga, hs[k % 8]), (b, gb, (LITB if back else LIT)[k % 2])):
            if not who: continue
            s = 0.0
            for n_, q in hf:
                for w in (who if isinstance(who, tuple) else (who,)): m.add(ins6(w, n_ + up, q * beat, seed + n_), t + s * beat, .62 * g / (1 if not isinstance(who, tuple) else 1.25), -.18 if hf is hs[k % 8] else .22)
                s += q if q != int(q) + .8 else math.ceil(q)
    return reverb(m.b, 2.2, .6, 5200, wet, 41)[:int(D * SR)]
def hum6(notes, seed=77, far=0.0, wet=.16):
    """notes: (when, seconds, MIDI number, who). One voice, closed lips. far: 1 comes over the whole lake."""
    t0 = notes[0][0]; y = humming([(hz(m) / 2, d) for _, d, m, _ in notes], 1.0, 1.0, seed)
    return t0, (reverb(filt(filt(y, 1500), 150, 'high'), 3.0, .95, 2000, .85, 31) if far > .5 else reverb(y, 1.1, .25, 4500, wet, 15))
def sing6(g=1.0, f=2600, seed=1, d=2.6):
    """One note of the lake: the crack runs away under the ice, and its high part arrives first. Two channels."""
    x = sweep(f, 95, .50, .30) * decay(.50, .13); y = np.zeros(int(d * SR)); r = np.random.default_rng(seed); y[:len(x)] += x
    for i in range(5): k = int((.05 + .11 * i + r.uniform(0, .04)) * SR); q = sweep(f * (.75 - .11 * i), 80, .30, .33) * decay(.30, .07) * .55 ** (i + 1); y[k:k + len(q)] += q
    l = sweep(140, 48, .9, .6) * decay(.9, .30) * .5; y[:len(l)] += l; return norm(reverb(y, 2.6, .8, 4600, .62, 3 + seed)) * g
def thincrack(k=1.0, seed=1):
    """Two inches of ice say something: a tick, a creak that runs off, and a low note."""
    r = np.random.default_rng(seed); y = np.zeros(int(1.6 * SR)); t = 0.0
    for i in range(int(7 + 9 * k)): q = click(r.uniform(1800, 5200)) * r.uniform(.3, 1) * (1 - i / 22); a = int(t * SR); y[a:a + len(q)] += q; t += r.exponential(.018)
    q = np.asarray(creak(.35, 520, 300, seed)) * .30; y[int(.04 * SR):int(.04 * SR) + len(q)] += q; s = sing6(1, 1900 + 200 * seed, seed, 1.5); s = s if s.ndim == 1 else s.mean(1); y[:len(s)] += s[:len(y)] * .55 * k; return y
def auger6(d, turn=.36, seed=2):
    """A hand drill in ice: one crunch for every half turn."""
    y = np.zeros(int((d + .4) * SR)); r = np.random.default_rng(seed); t = 0.0
    while t < d: q = filt(white(.24) * (r.random(int(.24 * SR)) > .5), [500, 4600], 'band') * adsr(.24, .05, .12); i = int(t * SR); y[i:i + len(q)] += q * r.uniform(.7, 1); k = np.asarray(creak(.16, 420, 520, int(r.integers(1, 9)))) * .16; y[i:i + len(k)] += k; t += turn
    return y
def swanslide(d, seed=3):
    """A plastic swan that is pushed over snow: a long rub, and now and then it says eek."""
    n = int(d * SR); r = np.random.default_rng(seed); g = .10 + .90 * np.abs(np.sin(np.pi * T(d)[:n] * 1.15)) ** 1.6; y = filt(white(d)[:n], [180, 1500], 'band') * g * .5 + filt(white(d)[:n] * (r.random(n) > .7), [600, 3400], 'band') * g * .25
    for t in np.arange(.3, d - .3, 1.15): k = rubbery(.16, 690 * r.uniform(.9, 1.12), int(r.integers(1, 9))); i = int(t * SR); m = min(len(k), n - i); y[i:i + m] += norm(k)[:m] * .16
    return y
def flutter(d, seed=5):
    """A ribbon in the wind."""
    return filt(flapping(d, seed, 26.0), 700, 'high')
def underwater(x, cut=520): x = np.asarray(x); return reverb(filt(filt(x if x.ndim == 1 else x.mean(1), cut), cut), 2.6, .9, 700, .9, 27)
def frostgrow(d, seed=4):
    """Ice flowers: many very small clicks that become more."""
    r = np.random.default_rng(seed); n = int(d * SR); y = np.zeros(n + 2000)
    for _ in range(int(70 * d)): t = d * r.random() ** .6; k = click(r.uniform(3500, 8000)) * r.uniform(.05, .5); i = int(t * SR); y[i:i + len(k)] += k
    return y[:n] + filt(white(d)[:n], 6000, 'high') * .02
if __name__ == '__main__':      # python3 sound_lake.py: listen to the pieces
    import soundfile as sf, os
    os.makedirs('audio/lake', exist_ok=True)
    for k, x in dict(harp=round6(0, 8, .5, 'harp'), back=round6(0, 4, .5, 'tip', b=('stac',), back=True), waltz=round6(0, 4, .42, 'waltz', True, 'stac', 'glock'), storm=round6(0, 4, .42, 'storm', b='vla'), full=round6(0, 8, .56, 'full', True, 'str', ('glass', 'mbox')), sing=sing6(), crack=thincrack(), auger=auger6(2.0), swan=swanslide(3.0), flutter=flutter(2.0), frost=frostgrow(3.0)).items(): sf.write(f'audio/lake/{k}.wav', np.asarray(x) / (np.abs(x).max() + 1e-9) * .7, SR)
