"""Sounds of Long 12 (Far Enough): a tune that is written like a letter.
`mail12`: eight bars full of small notes (his letters: he writes too much). What comes back in the morning is the same tune with nearly everything rubbed out: only fourteen of the sixty-four notes are left, at the same places, and somebody blows them over an empty bottle (part 'bottle'). Part 'ghost' plays only the notes that are missing. `Q12`: the seven notes of "Can you make it to morning"; without the first one it is the answer.
`bottle12s`: a note over the neck of a bottle; `pen12s`: a felt pen; `thumb12s`: a wet thumb on paper; `stamp12s`: a post office; `clack12s`: a switch as big as a door; `lens12s`: a lighthouse lamp that turns, from inside; `night12s`: the sea under it; `storm12s`; `crabs12s`: nineteen pairs of small hard feet."""
from sound_cave import *
from sound_put import surfon, nyl, ooh, choir7, pour
from sound_pole import prop8, polewind, radiohiss8
from sound_booth import phonebell
from sound_more import steelpan, gull, surfbed, lakeshore, stamp_, squeaky, squeak, flutter, upright, slosh, clink, whoof, strum, sparkle
from sound import cork, creak, clunk, thump, click, whoosh, boom, tick
from sound_tent import rustle
MAJ12, MIN12 = (0, 2, 4, 5, 7, 9, 11), (0, 2, 3, 5, 7, 8, 10)
def d12(k, root=62, mode=MAJ12): return root + 12 * (k // 7) + mode[k % 7]
_ = None
LETTER12 = [4, 5, 7, 5, 4, 5, 7, 8, 9, 8, 7, 6, 5, 4, 5, 6,
            7, 6, 7, 5, 6, 5, 4, 2, 3, 4, 5, 3, 4, 5, 7, _,
            8, 8, 7, 8, 5, 7, 8, 10, 9, 8, 6, 4, 5, 6, 8, _,
            9, 8, 7, 5, 4, 5, 6, 4, 7, _, 4, 5, 7, _, _, _]
LEFT12 = (2, 8, 12, 16, 20, 24, 29, 32, 36, 40, 44, 48, 52, 56)      # what is still on the page in the morning
CHO12 = ['I', 'V', 'vi', 'IV', 'ii', 'V', 'I', 'I']; CHD12 = {'I': (0, 4, 7), 'V': (-5, -1, 2), 'vi': (-3, 0, 4), 'IV': (-7, -3, 0), 'ii': (2, 5, 9), 'iii': (4, 7, 11)}
Q12 = [4, 5, 7, 6, 7, 8, 9]      # Can you make it to morn-ing? The last note hangs over a chord it does not belong to; in the end the same note comes to rest
# ---------------- instruments ----------------
def bottle12s(m, d=1.0, seed=1, air=.30, soft=0.0):
    """Somebody blows over an empty bottle: nearly a clean sine, with breath around it, a little late and a little flat at first."""
    f = hz(m); n = int((d + .22) * SR); t = np.arange(n) / SR; r = np.random.default_rng(seed + int(m * 7)); a = .075 + .06 * soft; v = 1 - .022 * np.exp(-t / .055) + .0035 * np.sin(2 * np.pi * 4.6 * t + seed) * np.clip((t - .3) / .4, 0, 1); ph = 2 * np.pi * np.cumsum(f * v) / SR
    y = np.sin(ph) + .16 * np.sin(2 * ph + .4) + .07 * np.sin(3 * ph); q = filt(r.normal(0, 1, n), [f * .75, f * 1.35], 'band'); q = q / (q.std() + 1e-9) * .28; w = filt(r.normal(0, 1, n), [900, 4200], 'band'); w = w / (w.std() + 1e-9)
    e = np.clip(t / a, 0, 1) ** 1.3 * np.clip((d + .20 - t) / .18, 0, 1); chiff = np.exp(-t / .035) * np.clip(t / .006, 0, 1); return p9(y * e * (1 + q * air * 2) + w * (air * .20 * e + .16 * chiff))
def bottles12(ms, d=1.4, wet=.5, seed=1, air=.30, gap=0.0):
    """A chord of bottles, or with gap one after the other."""
    x = np.zeros((int((d + gap * len(ms) + 2.4) * SR), 2))
    for i, m in enumerate(ms): y = bottle12s(m, d, seed + i, air); j = int(gap * i * SR); p = (-.5 + i / max(1, len(ms) - 1)) * .9; x[j:j + len(y), 0] += y * (1 - p); x[j:j + len(y), 1] += y * (1 + p)
    return p9(reverb(x, 2.2, .65, 4200, wet, 27))
def uke12(m, d=.7, seed=1): y = string(hz(m), d, .50, .9925, seed); return p9(y)
def mail12(e0=0.0, e1=64.0, eighth=.24, parts=('uke', 'bass'), minor=False, root=62, keep=None, tail=2.4, wet=.24, seed=1, g=None, late=.006):
    """The tune from eighth e0 to e1 (it goes round after 64). keep: fn(i) -> is note i still there (for the tune, not for the bottles).
    parts, the tune: 'mar' marimba, 'uke' plucked, 'steel' steel drum, 'glock', 'str' strings, 'kal', 'mbox', 'fl' flute, 'pizz'; 'bottle': only what is left of it, blown; 'ghost': only what is missing, on a music box; under it: 'strum', 'bass' pizzicato, 'upr', 'pads', 'harp', 'shake', 'claps', 'drum', 'low' cellos that push."""
    D = (e1 - e0) * eighth; m = Mix(D + tail); r = np.random.default_rng(seed); P = set(parts); G = dict(g or {}); mode = MIN12 if minor else MAJ12; keep = keep or (lambda i: True)
    def put(y, e, gg, pan=0.0):
        if e0 - .01 <= e < e1 - .02: m.add(np.asarray(y), max(0.0, (e - e0) * eighth + r.normal(0, late)), gg, pan)
    for e in range(int(e0), int(np.ceil(e1))):
        i = e % 64; k = LETTER12[i]
        if k is None: continue
        n = d12(k, root, mode); acc = 1.0 if i % 4 == 0 else .84 if i % 2 == 0 else .70; v = acc * r.uniform(.92, 1.05)
        if keep(i):
            if 'mar' in P: put(p9(marimba(hz(n), .8)), e, .46 * v * G.get('mar', 1), -.12)
            if 'uke' in P: put(uke12(n, .6, i + 1), e, .46 * v * G.get('uke', 1), -.18)
            if 'steel' in P: put(p9(steelpan(hz(n), .9)), e, .40 * v * G.get('steel', 1), .16)
            if 'glock' in P: put(p9(glock(hz(n + 12), .7)), e, .15 * v * G.get('glock', 1), .3)
            if 'kal' in P: put(p9(kal(hz(n), 1.1)), e, .42 * v * G.get('kal', 1), .05)
            if 'mbox' in P: put(p9(mbox(hz(n + 12), 1.4)), e, .30 * v * G.get('mbox', 1), .1)
            if 'pizz' in P: put(p9(pizz(n - 12, .5, i + 1)), e, .50 * v * G.get('pizz', 1), -.05)
            if 'fl' in P: L_ = 2 if (LETTER12[(i + 1) % 64] is None) else 1; put(breath11f(n + 12, .92 * eighth * L_, i, .35), e, .30 * v * G.get('fl', 1), .22)
            if 'str' in P: put(p9(strings([n], .95 * eighth + .04, seed + i, .95, att=.02, rel=.09)), e, .34 * v * G.get('str', 1), .0)
        if 'ghost' in P and i not in LEFT12: put(p9(mbox(hz(n + 12), 1.2)), e, .26 * v * G.get('ghost', 1), .35 * (-1) ** i)
        if 'bottle' in P and i in LEFT12: nx = min([q for q in LEFT12 if q > i] + [64 + LEFT12[0]]) - i; put(bottle12s(n - 12, min(3.2, .92 * nx) * eighth, i, .32), e, .50 * G.get('bottle', 1), .10)
    for b in range(int(e0 // 8), int(np.ceil(e1 / 8))):
        c_ = CHD12[CHO12[b % 8]]; o = 8 * b; c_ = tuple(q - 1 if minor and q % 12 in (4, 9, 11) else q for q in c_); lo = root - 24 + c_[0]; lo += 12 if lo < 36 else 0
        if 'bass' in P: [put(p9(pizz(lo + q, .6, b * 3 + j)), o + p, .50 * v * G.get('bass', 1)) for j, (p, q, v) in enumerate(((0, 0, 1), (3, 7, .7), (4, 0, .85), (6, 7, .6)))]
        if 'upr' in P: [put(p9(upright(hz(lo + q), eighth * L_)), o + p, .50 * v * G.get('upr', 1)) for p, q, v, L_ in ((0, 0, 1, 2.6), (3, 7, .7, 1), (4, 12, .8, 2.4), (7, 7, .6, 1))]
        if 'strum' in P: [put(p9(strum([hz(root + 12 + q - 12) for q in (c_[0], c_[1], c_[2], c_[0] + 12)], .4, dn, .011, b + j)), o + p, v * G.get('strum', 1), .24) for j, (p, dn, v) in enumerate(((0, True, .20), (2, True, .15), (3, False, .11), (5, False, .11), (6, True, .17), (7, False, .10)))]
        if 'pads' in P: put(p9(strings([root - 12 + q for q in c_] + [root - 24 + c_[0]], 7.9 * eighth, seed + b, .55, att=.35, rel=.5)), o, .34 * G.get('pads', 1))
        if 'harp' in P: [put(p9(harp(hz(root - 12 + (c_ + (c_[0] + 12,))[(0, 1, 2, 3, 2, 1)[j % 6]]), 1.8, j + 1)), o + j, .24 * G.get('harp', 1), -.35 + .1 * j) for j in range(8)]
        if 'low' in P: [put(p9(cellos_(lo, .40 * eighth + .06, b * 8 + j)), o + j, .30 * (1.0 if j in (0, 3, 6) else .62) * G.get('low', 1)) for j in range(8)]
        if 'shake' in P: [put(p9(filt(r.normal(0, 1, int(.05 * SR)), [4200, 11000], 'band') * decay(.05, .012)), o + j, (.085 if j in (2, 6) else .045) * G.get('shake', 1), .3) for j in range(8)]
        if 'claps' in P: [[put(p9(clap()), o + p + r.uniform(0, .05), .13 * G.get('claps', 1), r.uniform(-.8, .8)) for _ in range(5)] for p in (2, 6)]
        if 'drum' in P: [put(p9(bassdrum(.9, .6, seed + b)), o + p, v * G.get('drum', 1)) for p, v in ((0, .42), (3, .24), (4, .34))]
        if 'conga' in P: [put(p9(logdrum(f, .35)), o + p, .20 * v * G.get('conga', 1), -.35) for p, f, v in ((0, 150, 1), (3, 200, .8), (4, 150, .9), (6, 230, .7), (7, 200, .6))]
    return np.asarray(reverb(m.b, 1.8, .5, 4800, wet, 31)[:int((D + tail) * SR)], np.float32)
def cellos_(m, d, seed=1): return strings([m, m + .06], d, seed, .8, att=.012, rel=.05)
def question12(ts, fn, root=62, oc=0, first=True):
    """The seven notes at the times ts (one for every syllable): [(when, samples)]. first=False: the first one is rubbed out."""
    return [(t, fn(d12(k, root) + oc, i)) for i, (k, t) in enumerate(zip(Q12, ts)) if first or i]
# ---------------- paper, pen, thumb, post office ----------------
def pen12s(d=.3, seed=1):
    """A felt pen on paper ("Scratch" .30 to the tagger): soft strokes, no squeak."""
    return filt(pencil10s(max(.12, d), seed, 0.0), 3600)
THP = dict(base=.103, nl=723.5, nh=4628.0, sharp=.915, jit=.555, cp=.2, ca=1.044, cf=767.2, tilt=.093)      # by a search: "Rub", "Sanding"; even strokes are a machine gun and a clean squeak is a siren
def thumb12s(d=1.0, seed=1, rate=34.0, **k):
    """A wet thumb that goes back and forth on paper (the picture moves with sin(34 t)); now and then a stroke squeaks."""
    P = {**THP, **k}; n = int(d * SR); t = np.arange(n) / SR; r = np.random.default_rng(seed); q_ = int(d * 11) + 3; amp = np.interp(t, np.linspace(0, d, q_), 1 + P['jit'] * r.uniform(-1, 1, q_)); e = (P['base'] + (1 - P['base']) * np.abs(np.cos(rate * t)) ** P['sharp']) * amp; y = filt(r.normal(0, 1, n), [P['nl'], P['nh']], 'band'); y = y / y.std(); y2 = filt(r.normal(0, 1, n), [P['nl'] * 2, 9200], 'band'); y = (y + P['tilt'] * y2 / y2.std()) * e; s = np.pi / rate
    for i in range(int(d / s)):
        if r.random() < P['cp']:
            L_ = int(s * r.uniform(.35, .8) * SR); f = P['cf'] * r.uniform(.8, 1.25); ph = 2 * np.pi * np.cumsum(f * (1 + .25 * r.uniform(-1, 1) * np.linspace(0, 1, L_))) / SR; q = np.sign(np.sin(ph)) * .3 + np.sin(ph) + .5 * np.sin(2 * ph + 1); q = filt(q, 4800) * np.sin(np.pi * np.arange(L_) / L_) ** .8 * (.7 + .3 * np.sin(2 * np.pi * 61 * np.arange(L_) / SR)); j = int((i + r.uniform(.1, .4)) * s * SR); m_ = min(L_, n - j)
            if m_ > 0: y[j:j + m_] += P['ca'] * q[:m_]
    return p9(y * np.clip(t / .02, 0, 1) * np.clip((d - t) / .04, 0, 1))
def stamp12s(seed=1):
    """A date stamp comes down on an envelope, on a wooden counter."""
    x = np.zeros((int(1.0 * SR), 2)); a = p9(thump(96)); b = p9(filt(np.random.default_rng(seed).normal(0, 1, int(.06 * SR)), [500, 4200], 'band') * decay(.06, .010)); c = p9(clunk(330, .2)); c = c if c.ndim == 1 else c.mean(1); x[:len(a)] += a[:, None] * .9; x[:len(b)] += b[:, None] * .8; x[:len(c)] += c[:, None] * .25; return p9(reverb(x, .7, .16, 3800, .30, 7))
def clack12s():
    """A switch as big as a door, and what stops when it is off."""
    x = np.zeros((int(2.6 * SR), 2))
    def add(y, t, g): y = np.asarray(y, np.float64); y = two11(y); j = int(t * SR); m_ = min(len(y), len(x) - j); x[j:j + m_] += p9(y[:m_]) * g
    r = np.random.default_rng(5); add(filt(r.normal(0, 1, int(.05 * SR)), [900, 5200], 'band') * decay(.05, .007), 0, .9); add(thump(84), .004, 1.0); add(clunk(190, .8), .008, .55); add(filt(r.normal(0, 1, int(.04 * SR)), [700, 3600], 'band') * decay(.04, .007), .052, .5); add(boom(1.4, 46), .01, .5); return p9(reverb(x, 1.9, .55, 3000, .42, 15))
def lens12s(d, k=0):
    """The lamp room: a motor that turns two tons of glass, one gentle tooth after the other."""
    n = int(d * SR); t = np.arange(n) / SR; r = np.random.default_rng(40 + k); y = .55 * np.sin(2 * np.pi * 60 * t) + .30 * np.sin(2 * np.pi * 120 * t + .7) + .10 * np.sin(2 * np.pi * 180 * t); y = y * (1 + .10 * np.sin(2 * np.pi * .66 * t)) + .5 * filt(r.normal(0, 1, n), [90, 420], 'band') * (1 + .4 * np.sin(2 * np.pi * 1.33 * t)); q = np.zeros(n)
    for a in np.arange(.1, d, .75): z = p9(filt(tone(410 + 30 * r.uniform(-1, 1), .09, (1, .5, .3)) * decay(.09, .018), 1600)); j = int(a * SR); m_ = min(len(z), n - j); q[j:j + m_] += z[:m_] * r.uniform(.5, .9)
    return np.stack([y + .30 * q, y + .22 * np.roll(q, 400)], 1)
def night12s(d, k=0): return two11(surfbed(d + .1, 60 + k, 6.6, .55, 80, 900, .30, 1.9, 2.4, .34, .6, 1500, 5200))[:int(d * SR)]
def day12s(d, k=0): return two11(surfbed(d + .1, 24 + k, 5.2, .9))[:int(d * SR)]
def storm12s(d, k=0):
    """Wind, rain and a sea that does not fit into the bay."""
    n = int(d * SR); w = two11(polewind(d + .1, k))[:n]; w = w / (w.std() + 1e-9); r = two11(rainfall(d + .1, 31 + k))[:n]; r = r / (r.std() + 1e-9); s = two11(surfbed(d + .1, 80 + k, 3.6, 1.0, 70, 1900, .5, 1.0, 1.4, .5, 1.0))[:n]; s = s / (s.std() + 1e-9); return (.9 * w + .45 * r + .9 * s) / 6
def crabs12s(d=1.2, n=19, seed=3):
    """Nineteen pairs of small hard feet."""
    x = np.zeros((int((d + .3) * SR), 2)); r = np.random.default_rng(seed)
    for i in range(n * 5): q = r.uniform(0, d); y = p9(woodblock(r.uniform(900, 2300), .05)) * r.uniform(.25, 1); j = int(q * SR); p = r.uniform(-.9, .9); x[j:j + len(y), 0] += y * (1 - p) / 2; x[j:j + len(y), 1] += y * (1 + p) / 2
    return p9(reverb(x, .6, .15, 6000, .15, 11))
def leaf12s(d=.6, seed=1): return rustle(d, 60 + seed)
def plane12s(d, k=0, near=1.0): return p9(prop8(d, 27.0, near, 3 + k))
if __name__ == '__main__':      # python3 sound_mail.py: listen to the pieces
    import soundfile as sf, os
    os.makedirs('audio/mail', exist_ok=True)
    for k, x in dict(bottle=reverb(bottle12s(62, 1.2), 1.4, .4, 4000, .3), chord=bottles12((50, 57, 62, 66)), letter=mail12(0, 64, .24, ('mar', 'uke', 'bass')), answer=mail12(0, 64, .24, ('bottle', 'pads')), ghost=mail12(0, 64, .24, ('bottle', 'ghost')), band=mail12(0, 64, .22, ('steel', 'strum', 'upr', 'shake', 'claps', 'conga')), storm=mail12(0, 32, .20, ('str', 'low', 'drum'), True), pen=np.concatenate([pen12s(.3, i) for i in range(8)]), thumb=thumb12s(1.6), stamp=stamp12s(), clack=clack12s(), lens=lens12s(4), night=night12s(8), day=day12s(8), stormbed=storm12s(8), crabs=crabs12s(), leaf=leaf12s(), plane=plane12s(4), bell=phonebell(1.5)).items(): x = np.asarray(x, np.float64); sf.write(f'audio/mail/{k}.wav', (x / (np.abs(x).max() + 1e-9) * .7).astype(np.float32), SR)
