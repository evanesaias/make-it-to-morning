"""Sounds of Long 8, and its tune: a slow waltz for two that is a mirror. Her line climbs away from D, his is the same line upside down (`HERS8`, his = the same steps downwards). In D Dorian that works note for note,
because this scale is the same from above and from below: her minor chords are his major ones, one's night is the other's day. mode 'dor': the mirror; 'maj': the same in D major; 'swap': the sun changes sides, he climbs and she falls;
'par': at the end both go the same way, a third apart. Winds are played in one breath (`wind8`): the pitch glides, the tone never stops between two notes."""
import math
from scipy.signal import resample_poly
from sound_lake import *
from sound_raft import radioair, on_radio
from sound_put import nyl, choir7, putt, toastpop
from sound_more import strum, lapping, drip
from sound_tent import blizzard, flapping, rustle
BEAT8 = 60 / 104; BAR8 = 3 * BEAT8
HERS8 = (((0, 1), (1, 1), (2, 1)), ((4, 3),), ((3, 2), (2, 1)), ((1, 3),), ((0, 1), (2, 1), (4, 1)), ((7, 2), (6, 1)), ((5, 2), (4, 1)), ((4, 3),), ((2, 1), (3, 1), (4, 1)), ((6, 3),), ((5, 2), (3, 1)), ((4, 3),), ((2, 1), (4, 1), (6, 1)), ((8, 2), (7, 1)), ((6, 1), (5, 1), (3, 1)), ((7, 3),))
DOR, MAJ8 = (0, 2, 3, 5, 7, 9, 10), (0, 2, 4, 5, 7, 9, 11)
def deg8(k, sc=DOR, root=62): return root + 12 * (k // 7) + sc[k % 7]
CH8 = {'Dm': (38, 45, 50, 53, 57), 'Ds': (38, 45, 50, 55, 57), 'G7': (43, 50, 53, 59, 62), 'C': (36, 48, 52, 55, 60), 'Dm7': (38, 48, 53, 57, 60), 'Am7': (45, 52, 55, 60, 64), 'F': (41, 48, 53, 57, 60),
       'D': (38, 45, 50, 54, 57), 'A7': (33, 45, 49, 55, 61), 'G': (43, 50, 55, 59, 62), 'A': (45, 52, 57, 61, 64), 'Bm': (47, 54, 59, 62, 66), 'Fs': (42, 49, 54, 57, 61)}
P_DOR = ('Dm', 'Ds', 'G7', 'C', 'G7', 'Dm7', 'G7', 'Ds', 'G7', 'C', 'G7', 'Ds', 'Am7', 'C', 'F', 'Dm')
P_MAJ = ('D', 'A7', 'G', 'A', 'G', 'D', 'G', 'A7', 'G', 'A', 'G', 'A7', 'A7', 'A', 'A7', 'D')
P_PAR = ('D', 'D', 'G', 'A', 'D', 'Bm', 'G', 'D', 'D', 'Fs', 'G', 'A', 'Bm', 'A', 'A7', 'D')
def lines8(mode, k0, k1, oh=0, ol=0):
    """Both voices of bars k0 to k1: lists of (beat, beats, MIDI number). oh, ol: octaves up for hers and his."""
    sc = DOR if mode in ('dor', 'dorswap') else MAJ8; up_, dn = [], []
    for k in range(k0, k1):
        b = 3.0 * (k - k0)
        for d, q in HERS8[k % 16]:
            up_.append((b, q, deg8(d, sc))); dn.append((b, q, deg8(-d if mode != 'par' else (d - 2 if not (k % 16 == 15) else 2), sc))); b += q
    if mode in ('swap', 'dorswap'): up_, dn = [(a, q, m) for a, q, m in dn], [(a, q, m) for a, q, m in up_]; oh, ol = oh + 1, ol - 1
    return [(a, q, m + 12 * oh) for a, q, m in up_], [(a, q, m + 12 * ol) for a, q, m in dn]
WIND = {'flute': (((1, 1.0), (2, .42), (3, .16), (4, .08), (5, .03)), .050, 14, (900, 6500)), 'clar': (((1, 1.0), (2, .04), (3, .50), (4, .05), (5, .27), (6, .03), (7, .15), (8, .02), (9, .09), (11, .05), (13, .02)), .020, 5, (500, 3600)),
        'cello': (tuple((k, 1.0 / k ** 1.15) for k in range(1, 19)), .030, 13, (300, 2400)), 'reed': (tuple((k, 1.0 / k ** .9) for k in range(1, 13)), .010, 3, (500, 3000)), 'saw': (((1, 1.0), (2, .10), (3, .03)), .012, 26, (900, 4000))}
def wind8(notes, beat=BEAT8, kind='flute', up=0, seed=1, wet=.24, end=.35, soft=0.0):
    """One line in one breath. notes: (beat, beats, MIDI number)."""
    H_, br, vib, band = WIND[kind]; r = np.random.default_rng(seed); notes = sorted(notes); D = max(a + q for a, q, _ in notes) * beat + end + .1; n = int(D * SR); t = np.arange(n) / SR; lf = np.full(n, math.log2(hz(notes[0][2] + up))); e = np.zeros(n); v = np.zeros(n)
    for i, (a, q, m) in enumerate(notes):
        t0 = a * beat + r.uniform(-.008, .008); nxt = notes[i + 1] if i + 1 < len(notes) else None; sl = nxt is not None and nxt[0] - a - q < .05; t1 = nxt[0] * beat if sl else (a + q) * beat - .02; i0, i1 = max(0, int(t0 * SR)), min(n, int(t1 * SR)); lf[i0:] = math.log2(hz(m + up)); prev = i > 0 and a - notes[i - 1][0] - notes[i - 1][1] < .05
        u = np.arange(i1 - i0) / SR; g = np.clip(u / (.030 if prev else .060 + .05 * soft), 0, 1) * (.45 if prev else 1) + (.55 if prev else 0); g = g * (.84 + .16 * np.exp(-u / .22)) * (1 + .10 * np.sin(np.pi * np.clip(u / max(.2, t1 - t0), 0, 1))); g = g * (1 - .30 * np.clip((u - (t1 - t0) + .045) / .045, 0, 1) if sl else 1); e[i0:i1] = g; v[i0:i1] = np.clip((u - .18) / .35, 0, 1)
        if not sl: k = min(n - i1, int(end * SR)); e[i1:i1 + k] = g[-1] * np.exp(-np.arange(k) / SR / (end * .28)) if len(g) else 0
    lf = filt(np.concatenate([np.full(SR // 4, lf[0]), lf]), 1 / (2 * np.pi * (.030 if kind == 'saw' else .010)), 'low', 1)[SR // 4:]; e = smooth(e, .006); f = 2 ** (lf + v * vib / 1200 * np.sin(2 * np.pi * (4.9 + .3 * math.sin(seed)) * t + seed) + .004 * filt(r.normal(0, 1, n), 6) / (filt(r.normal(0, 1, n), 6).std() + 1e-9) * .15); ph = 2 * np.pi * np.cumsum(f) / SR
    y = sum(g * np.sin(k * ph + k * 1.1) * (f * k < 12000) for k, g in H_)
    if kind == 'reed': y = y + sum(g * np.sin(k * ph * 1.004 + k) for k, g in H_)
    if kind == 'cello': y = filt(y, 2300) + .8 * filt(y, [200, 520], 'band')
    y = y / (np.sqrt((y ** 2).mean()) + 1e-9) * .30 + filt(r.normal(0, 1, n), band, 'band') * br * (1.0 + .5 * v); y = y * e; y = reverb(y, 1.8, .45, 5600, wet, 29 + seed % 7)[:n + int(.9 * SR)]; return y / (np.abs(y).max() + 1e-9)
def acc8(m, d, det=10, roll=.8, cut=5200, seed=1):
    """An accordion: three reeds that are not quite in tune."""
    t = T(d); r = np.random.default_rng(seed); y = 0
    for c in (-det, 0, det): f = hz(m) * 2 ** (c / 1200); y = y + sum(np.sin(2 * np.pi * f * k * t + r.uniform(0, 6)) / k ** roll * (1 if k % 2 else .8) for k in range(1, int(min(24, 9000 / f)) + 1))
    y = filt(y, cut) + .25 * filt(y, [1200, 2600], 'band'); return y / (np.abs(y).max() + 1e-9) * adsr(d, .035, .07)
def st8(y): return y if y.ndim == 2 else np.stack([y, y], 1)
def waltz8(k0, k1, style='harp', his=None, hers=None, mode='dor', up=0, beat=BEAT8, seed=1, tail=2.4, wet=.18, gh=1.0, gj=1.0, gc=1.0, oh=0, ol=0, wide=.30, stop=None):
    """Bars k0 to k1 (three beats each). style: harp, tip (bass and pizzicato), full (everything), grand, band (with an accordion), bare (a held chord), uke, None. his, hers: 'clar', 'flute', 'cello', 'reed', 'saw' or an instrument of ins6 ('mbox', 'glass', 'glock', 'pizz', 'bsn' ...). stop: silent from this beat on (he stops at the best part)."""
    D = (k1 - k0) * 3 * beat + tail; m = Mix(D); P = P_DOR if mode in ('dor', 'dorswap') else P_PAR if mode == 'par' else P_MAJ; L_ = (k1 - k0) * 3 if stop is None else stop
    for k in range(k0, k1):
        b0 = 3 * (k - k0); t = b0 * beat; c = tuple(q + up for q in CH8[P[k % 16]]); lo = c[0] if c[0] > 35 else c[0] + 12
        if b0 >= L_: break
        if style in ('harp', 'full', 'grand'):
            for i, q in enumerate((0, 1, 2, 4, 3, 2)):
                if b0 + i / 2 < L_: m.add(norm(harp(hz(c[q] + (12 if q else 0)), 1.7, seed + i + k % 3)), t + i * beat / 2, (.26 if i == 0 else .17) * gc * (.8 if style != 'harp' else 1), .36 * math.sin(i * 1.4))
        if style in ('tip', 'full', 'grand', 'uke', 'band'):
            m.add(norm(upright(hz(lo), .6)), t, .42 * gc)
            for i in (1, 2):
                if b0 + i >= L_: continue
                if style == 'band': [m.add(acc8(q + 12, .30, seed=i), t + i * beat, .10 * gc, .2) for q in c[2:5]]; continue
                if style == 'uke': m.add(strum([hz(q + 12) for q in c[1:5]], .7, i == 1, .014, seed + i), t + i * beat, .26 * gc, .15)
                else: [m.add(norm(pizz(q + (12 if q < 50 else 0), .32, seed + i + j)), t + i * beat, .14 * gc, -.3 + .28 * j) for j, q in enumerate(c[2:5])]
        if style in ('full', 'grand', 'band'): y = strings([c[1], c[2], c[3], c[4]] + ([c[2] + 12, c[4] + 12] if style == 'grand' else []), 3 * beat * .99, seed + k, .5 if style == 'full' else .75, att=.10); m.add(st8(y / (np.abs(y).max() + 1e-9)), t, (.40 if style == 'grand' else .24) * gc); [m.add(triangle(.7), t + i * beat, .022 * gc, .4) for i in (1, 2)]
        if style == 'grand': m.add(bassdrum(.8), t, .30 * gc); m.add(norm(upright(hz(lo - 12), .9)), t, .30 * gc)
        if style in ('bare', 'harp'): q = min(3.0, L_ - b0); y = strings([lo, c[1] if c[1] != lo else c[2], c[3]], q * beat * .99, seed + k, .28, att=.45); m.add(st8(y / (np.abs(y).max() + 1e-9)), t, (.20 if style == 'bare' else .11) * gc)
    up_, dn = lines8(mode, k0, k1, oh, ol)
    for who, N_, g, pan in ((his, dn, gh, -wide), (hers, up_, gj, wide)):
        if not who: continue
        N_ = [(a, min(q, L_ - a), q_) for a, q, q_ in N_ if a < L_ - .01]
        for w in (who if isinstance(who, tuple) else (who,)):
            if w in WIND: y = wind8(N_, beat, w, up, seed); m.add(y * np.array([1 - pan, 1 + pan])[None, :], 0, .42 * g)
            else: [m.add(ins6(w, q_ + up, q * beat, seed + q_), a * beat, .58 * g, pan) for a, q, q_ in N_]
    return reverb(m.b, 2.0, .55, 5200, wet, 43)[:int(D * SR)]
def glide8(K, d, kind='saw', wet=.5, seed=2):
    """One tone that follows a curve. K: [(second, MIDI number)]."""
    n = int(d * SR); t = np.arange(n) / SR; H_ = WIND[kind][0]; lf = np.interp(t, [a for a, _ in K], [math.log2(hz(m)) for _, m in K]); lf = filt(np.concatenate([np.full(SR // 2, lf[0]), lf]), 4, 'low', 1)[SR // 2:]; ph = 2 * np.pi * np.cumsum(2 ** (lf + 14 / 1200 * np.sin(2 * np.pi * 5.2 * t))) / SR
    y = sum(g * np.sin(k * ph + k) for k, g in H_) * adsr(d, min(.25, d * .2), min(.4, d * .3))[:n]; y = reverb(y, 2.2, .6, 4600, wet, 31); return y / (np.abs(y).max() + 1e-9)
def oldrecord(x, seed=3, crack=1.0):
    """A dance band from a shellac record: narrow, a little uneven, with dust on it."""
    x = x.mean(1) if x.ndim == 2 else x; n = len(x); t = np.arange(n) / SR; w = t + .0011 * np.sin(2 * np.pi * 1.3 * t) + .0004 * np.sin(2 * np.pi * 7.1 * t); y = np.interp(w, t, x); y = np.tanh(filt(y, [240, 3900], 'band') / (np.abs(y).max() + 1e-9) * 2.2) / 2.2; return y / (np.abs(y).max() + 1e-9) + dust8(n / SR + .01, seed)[:n] * .10 * crack
def dust8(d, seed=3):
    """The groove of an old record: crackles, and one deep scratch each time round (78 turns a minute)."""
    r = np.random.default_rng(seed); n = int(d * SR); y = crackle(d, 34)[:n] * .7 + filt(r.normal(0, 1, n), [500, 5000], 'band') * .055
    for t in np.arange(r.uniform(0, .5), d - .02, 60 / 78): q = click(r.uniform(900, 1700)) * .9; i = int(t * SR); m = min(len(q), n - i); y[i:i + m] += q[:m]
    return y / (np.abs(y).max() + 1e-9)
def needle8():
    """The needle finds the groove: a bump, a short scrape, and then dust."""
    y = np.zeros(int(1.2 * SR)); a = thump(70) * 1.0; y[:len(a)] += a; b = filt(white(.16), [900, 5200], 'band') * adsr(.16, .01, .12) * .55; i = int(.05 * SR); y[i:i + len(b)] += b; c = dust8(1.0, 5) * .30 * np.linspace(1, .6, SR); y[int(.2 * SR):int(.2 * SR) + len(c)] += c[:len(y) - int(.2 * SR)]; return y
def flip8(n=6, gap=.075, end=True, seed=1, f=560):
    """The counter: little wheels with teeth that turn a number."""
    r = np.random.default_rng(seed); y = np.zeros(int((n * gap + .5) * SR))
    for i in range(n): q = np.concatenate([knock(f * r.uniform(.94, 1.06), .05) * .8, np.zeros(int(.02 * SR))]); q[:int(.03 * SR)] += click(2300) * .5; j = int(i * gap * SR); y[j:j + len(q)] += q * (.6 + .4 * i / n)
    if end: q = knock(210, .2) + np.pad(clank(420, .2).mean(1)[:int(.18 * SR)] * .25, (0, int(.02 * SR)))[:int(.2 * SR)]; j = int((n * gap + .02) * SR); m = min(len(q), len(y) - j); y[j:j + m] += q[:m] * 1.3
    return y / (np.abs(y).max() + 1e-9)
def prop8(d, f=30.0, near=1.0, seed=3):
    """The ski plane: a turboprop with three blades, wind in it, and a thin whine on top."""
    n = int(d * SR); r = np.random.default_rng(seed); t = np.arange(n) / SR; w = f * (1 + .008 * np.sin(2 * np.pi * .7 * t)); ph = 2 * np.pi * np.cumsum(w) / SR; am = .55 + .45 * np.sin(3 * ph) ** 2; y = np.tanh(sum(np.sin(3 * k * ph + k) / k ** .8 for k in range(1, 8)) * .7) * .55 + filt(r.normal(0, 1, n), [90, 1300], 'band') * am * 1.1 + filt(r.normal(0, 1, n), [1300, 4200], 'band') * am * .22 * near + .06 * near * np.sin(2 * np.pi * 2350 * t + 3 * np.sin(ph)); y = y if near > .5 else filt(filt(y, 700), 900); return y / (np.abs(y).max() + 1e-9)
def polewind(d, k=0, low=1.0):
    """Wind over a plain with nothing on it: no whistle, only a long low breath."""
    n = int(d * SR); r = np.random.default_rng(700 + k); t = np.arange(n) / SR; g = .60 + .24 * np.sin(2 * np.pi * .043 * t + k) + .16 * np.sin(2 * np.pi * .117 * t + 2 * k); y = np.stack([filt(r.normal(0, 1, n), [70, 330 * low], 'band') * 1.0 + filt(r.normal(0, 1, n), [420, 1500], 'band') * .10 for _ in (0, 1)], 1) * g[:, None]; return y / (np.abs(y).max() + 1e-9)
def aurorahum(d, k=0):
    """What one would hear if one could: a few glasses, very far away, that beat against each other."""
    n = int(d * SR); t = np.arange(n) / SR; r = np.random.default_rng(800 + k); y = np.zeros((n, 2))
    for i, m in enumerate((74, 81, 86, 88, 93)):
        for ch in (0, 1): f = hz(m) * (1 + r.uniform(-.0016, .0016)); y[:, ch] += np.sin(2 * np.pi * f * t + r.uniform(0, 6)) * (.5 + .5 * np.sin(2 * np.pi * r.uniform(.05, .16) * t + r.uniform(0, 6))) ** 2 / (1 + .5 * i)
    return y / (np.abs(y).max() + 1e-9)
def heater8s(d, k=0): r = np.random.default_rng(900 + k); n = int(d * SR); return filt(r.normal(0, 1, n), [50, 210], 'band') * .8 * (1 + .25 * np.sin(2 * np.pi * 7.3 * np.arange(n) / SR)) + crackle(d + .01, 5)[:n] * .10
def meltwater(d, k=0):
    """Summer at the other pole: small water under the ice, a drop now and then."""
    y = np.asarray(lapping(d, 9 + k)); y = y if y.ndim == 2 else np.stack([y, np.roll(y, 330)], 1); y = y[:int(d * SR)] / (np.abs(y).max() + 1e-9) * .55; r = np.random.default_rng(k + 40)
    for t in np.arange(.8, d - 1, 1.9): q = np.asarray(drip(r.uniform(900, 1500))); i = int((t + r.uniform(0, 1.2)) * SR); m = min(len(q), len(y) - i); y[i:i + m] += (q[:m] if q.ndim == 2 else np.stack([q[:m]] * 2, 1)) * .10
    return y
def knobclicks(d, n_=9, seed=4):
    """A knob with ten steps."""
    y = np.zeros(int((d + .1) * SR)); r = np.random.default_rng(seed)
    for i in range(n_): q = click(1200 + 90 * i) * .9 + knock(700 + 40 * i, .03) * .5; j = int(d * (i + .5 * r.random()) / n_ * SR); y[j:j + len(q)] += q
    return y / (np.abs(y).max() + 1e-9)
def radiohiss8(d, seed=1):
    """An empty channel. Steady noise with nothing under 1200 Hz: found by a search with the sound tagger (static 0.67; with crackles in it, it is rain on a roof)."""
    r = np.random.default_rng(seed); x = sosfilt(butter(4, [1200, 7000], 'band', fs=SR, output='sos'), r.normal(0, 1, int(d * SR) + 400))[400:]; return np.tanh(x / x.std() * 3) / 3
def knuckle8(door=False, seed=1, d=.28):
    """One knuckle on wood (settings from a search: knock 0.51 on the door, 0.38 on the floor)."""
    f1, f2, hi, t3, body = (130, 340, 1900, .012, 0) if door else (90, 231, 1900, .006, .5); r = np.random.default_rng(seed); u = T(d); return np.tanh((np.sin(2 * np.pi * f1 * u * (1 + .15 * np.exp(-u / .01))) * np.exp(-u / .013) + .7 * np.sin(2 * np.pi * f2 * u) * np.exp(-u / .020) + 1.1 * filt(r.normal(0, 1, len(u)), [300, hi], 'band') * np.exp(-u / t3) + body * np.sin(2 * np.pi * f1 * .72 * u) * np.exp(-u / .05)) * .9)
def twice8(door=False, gap=.30):
    """Knock, knock."""
    y = np.zeros(int((gap + .5) * SR)); q = knuckle8(door); [y.__setitem__(slice(int(i * gap * SR), int(i * gap * SR) + len(q)), y[int(i * gap * SR):int(i * gap * SR) + len(q)] + q * (1 if i == 0 else .88)) for i in (0, 1)]; return reverb(y, .7, .15, 3800, .5 if door else .15, 9)
def stem8(seed=1, up=1.0): return norm(rubbery(.20, 520 * up, seed))      # a green stem that turns its head
if __name__ == '__main__':      # python3 sound_pole.py: listen to the pieces
    import soundfile as sf, os
    os.makedirs('audio/pole', exist_ok=True); from sound_more import strum, lapping, drip
    for k, x in dict(mirror=waltz8(0, 16, 'harp', 'clar', 'flute'), his=waltz8(0, 8, 'tip', 'clar'), hers=waltz8(0, 8, 'harp', None, 'flute'), full=waltz8(0, 8, 'full', 'clar', 'flute', 'maj'), par=waltz8(8, 16, 'grand', ('clar', 'cello'), 'flute', 'par'), record=oldrecord(waltz8(0, 8, 'band', 'clar', 'flute', 'maj')), box=waltz8(0, 8, None, None, 'mbox', 'dorswap'), uke=waltz8(0, 4, 'uke', None, 'saw', 'maj'), needle=needle8(), flip=flip8(), plane=prop8(3.0), wind=polewind(6.0), aurora=aurorahum(6.0), knob=knobclicks(.8), glide=glide8([(0, 74), (2, 38), (4, 74)], 4.0)).items(): sf.write(f'audio/pole/{k}.wav', np.asarray(x) / (np.abs(x).max() + 1e-9) * .7, SR)
