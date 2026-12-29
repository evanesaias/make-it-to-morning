"""Sounds of Long 9 (One for the Cow): a cow (the first one here that the tagger takes for a cow: Moo .84), our counting rhyme as a tune for many bands, a church bell, water that goes over an edge, a cattle tank, chalk, a ladder.
The rhyme (`rhyme9`): five lines of four beats, every beat has three parts. That is why it can be a hop (beat .56), a march for a tuba, a music box, and, at a beat of 1.5 seconds and more, a slow waltz (comp='waltz'). The notes are those of sing_L9.py, so sung lines and instruments fit on top of each other.
lines: '1' cow, '2' trout, '3' bell, 'W4' toad (falls and stops on the wrong step), 'R4' road (climbs and stops one step below home), '5' home, 'M5' moon, 'S5' spoon, '-' four beats of rest."""
from sound_pole import *
from sound_put import organ7, choir7, nyl
from sound_river import marimba, woodblock, riverrun
from sound_tent import kal, chewing
from sound_sink import bigsplash
from sound_raft import hullhit
import sing_L9 as SG
def p9(x): x = np.asarray(x, np.float64); return x / (np.abs(x).max() + 1e-9)

# ---------------- the cow ----------------
MOO = dict(d=1.577, f0=84.8, f1=197.3, f2=131.8, top=.66, fa=279.5, fb=902.6, fc=2518.0, fa2=424.0, fb2=1062.7, ba=68.2, bb=92.7, bc=108.2, open_=.62, close=.873, rough=.085, sub=.171, nas=453.1, breath=.092, jit=.034, seed=98, sat=3.19, tilt=.568)
def moo9(wet=.25, **k):
    """A cow says it. Found by a search with the sound tagger: the voice climbs an octave while the mouth opens, and closes again."""
    k = {**MOO, **k}; d, f0, f1, f2, top, sat = (k[q] for q in ('d', 'f0', 'f1', 'f2', 'top', 'sat')); r = np.random.default_rng(int(k['seed'])); n = int(d * SR); u = np.linspace(0, 1, n); f = np.interp(u, [0, top * .5, top, .75, 1], [f0, (f0 + f1) / 2 * 1.02, f1, (f1 + f2) / 2 * 1.02, f2]); m = max(4, int(d * 14)); f = f * (1 + k['jit'] * np.interp(np.arange(n), np.linspace(0, n, m), r.normal(0, 1, m))); ph = 2 * np.pi * np.cumsum(f) / SR
    s = sum(np.sin(ph * q + .4 * q) / q ** k['tilt'] for q in range(1, 40) if q * f1 < 7000) * (1 + k['sub'] * np.sin(ph * .5)); s = s * (1 + k['rough'] * np.interp(np.arange(n), np.linspace(0, n, int(d * 60)), r.normal(0, 1, int(d * 60)))) + k['breath'] * r.normal(0, 1, n) * 3; o = np.clip((u - .06) / k['open_'], 0, 1) * np.clip((1.0 - u) / (1.0 - k['close']), 0, 1); o = o * o * (3 - 2 * o); nr = lambda x: x / (np.sqrt((x ** 2).mean()) + 1e-9)
    cl = nr(reson(s, k['nas'], 70) + .25 * reson(s, 1100, 300)); a = nr(reson(s, k['fa'], k['ba']) + .8 * reson(s, k['fb'], k['bb']) + .3 * reson(s, k['fc'], k['bc'])); b = nr(reson(s, k['fa2'], k['ba']) + .8 * reson(s, k['fb2'], k['bb']) + .3 * reson(s, k['fc'] * 1.2, k['bc'])); w = np.clip((o - .5) * 2, 0, 1); q = np.clip(o * 1.6, 0, 1); y = cl * (1 - q) * .55 + (a * (1 - w) + b * w) * q * (.6 + .4 * o); y = p9(np.tanh(y * sat / 2.5)) * adsr(d, .10, .22)
    return reverb(y, 1.6, .45, 3500, wet, 9) if wet else y

# ---------------- water, bell, things ----------------
def roar9(d, k=0, near=1.0):
    """Water that goes over an edge. near: 0 far away, only the low part of it."""
    r = np.random.default_rng(900 + k); n = int(d * SR); out = []
    for ch in (0, 1): w = r.normal(0, 1, n); sl = 1 + .16 * np.interp(np.arange(n), np.linspace(0, n, max(4, int(d * 3))), r.normal(0, 1, max(4, int(d * 3)))); out.append((filt(w, [55, 320], 'band') * 1.5 + filt(w, [320, 1500], 'band') * (.25 + .75 * near) + filt(w, [1500, 6000], 'band') * .55 * near ** 1.5) * sl)
    y = np.stack(out, 1); return y / (np.abs(y).max() + 1e-9)
BELLP = ((.497, .456, 6.0), (.992, .376, 2.33), (1.180, .705, .85), (1.5015, .478, .68), (2.0077, 1.686, .54), (2.491, .120, .58), (2.6585, .366, .29), (3.061, .518, .42), (4.120, .231, .36), (5.364, .590, .108), (6.805, .053, .063))
def toll9(f=440.0, d=4.6, far=0.0, seed=3):
    """The bell of a small white church (three strokes of it are a church bell for the tagger, .6; the bell in sound.py is none). far: 1 is down the valley, over water."""
    t = T(d); y = sum(a * np.sin(2 * np.pi * f * m * (1 + e) * t + i) * np.exp(-t / q) for i, (m, a, q) in enumerate(BELLP) for e in (-.0019, .0019)); y = p9(y) * np.clip(t / .0012, 0, 1) + .65 * (1 - far) * filt(np.random.default_rng(seed).normal(0, 1, len(t)), [1200, 7000], 'band') * np.exp(-t / .007)
    y = p9(filt(y, 3785 - 2700 * far)) * np.clip((d - t) / .5, 0, 1); return p9(reverb(y, 3.1 + far, .9 + .6 * far, 3000 - 1700 * far, .60 + .9 * far, 13))
def tankbong(f=92.0, d=1.8, seed=2): t = T(d); return p9(reverb(sum(a * np.sin(2 * np.pi * f * m * t + i) * np.exp(-t / q) for i, (m, a, q) in enumerate(((1, 1, .42), (1.59, .6, .34), (2.14, .45, .26), (2.92, .4, .2), (4.06, .25, .12), (5.4, .16, .08)))) + filt(np.random.default_rng(seed).normal(0, 1, len(t)), [200, 1600], 'band') * np.exp(-t / .016) * .7, 1.2, .35, 2600, .3, 5))      # something hollow, hit once
def chalk9(d=.35, seed=1, rate=5.0): r = np.random.default_rng(seed); n = int(d * SR); t = T(d)[:n]; e = .62 + .38 * np.abs(np.sin(np.pi * rate * t + r.uniform(0, 3))) ** .8; x = r.normal(0, 1, n); return p9((filt(x, [1700, 7600], 'band') + .8 * filt(x, [420, 1500], 'band') * (.6 + .4 * np.sin(2 * np.pi * 61 * t))) * e * adsr(d, .012, .05))
def wipe9(d=.45, seed=2): return p9(filt(np.random.default_rng(seed).normal(0, 1, int(d * SR)), [280, 2300], 'band') * (np.abs(np.sin(np.pi * 2.2 * T(d)[:int(d * SR)] / d)) ** .7) * adsr(d, .03, .08))
def rowing9(d, per=1.85, seed=4):
    """A shovel as a paddle."""
    n = int(d * SR); y = np.zeros((n, 2)); r = np.random.default_rng(seed); t = .15; k = 0
    while t < d - .5: s = np.asarray(bigsplash(1.1, seed + k)); s = s if s.ndim == 2 else np.stack([s, s], 1); s = np.stack([filt(s[:, j], 2400) for j in (0, 1)], 1); i = int(t * SR); m = min(len(s), n - i); y[i:i + m] += p9(s)[:m] * r.uniform(.6, 1); t += per * r.uniform(.93, 1.07); k += 1
    return y
def warn9(n=3, seed=1): e = np.concatenate([np.concatenate([(np.sign(np.sin(2 * np.pi * f * T(.13))) * .4 + np.sin(2 * np.pi * f * T(.13))) * adsr(.13, .004, .02), np.zeros(int(.035 * SR))]) for _ in range(n) for f in (740, 587, 740)]); return p9(filt(e, 4200))      # a phone that wants something; on purpose not the real alert tones

# ---------------- instruments ----------------
def toyp(f, d=1.2, seed=1): t = T(d); r = np.random.default_rng(seed + int(f)); return p9(np.sin(2 * np.pi * f * t) * np.exp(-t / .30) + .20 * np.sin(2 * np.pi * f * 2.003 * t) * np.exp(-t / .20) + .36 * np.sin(2 * np.pi * f * 2.62 * t) * np.exp(-t / .085) + .20 * np.sin(2 * np.pi * f * 5.05 * t) * np.exp(-t / .035) + filt(r.normal(0, 1, len(t)), [500, 3200], 'band') * np.exp(-t / .006) * .5) * np.clip(t / .001, 0, 1) * np.clip((d - t) / .05, 0, 1)      # a toy piano: small steel rods, plastic hammers
_NC = {}
def note9(name, m, d, seed=1):
    key = (name, m, round(d, 2), seed if name in ('harp', 'uke', 'pizz', 'str', 'saw') else 0)
    if key in _NC: return _NC[key]
    f = hz(m); mono = {'toy': lambda: toyp(f * 2) * .62, 'mel': lambda: p9(reed(f, max(.10, d * .92))) * .50, 'uke': lambda: p9(uke(f, min(1.0, max(.35, d * 1.3)), seed)) * .6, 'vibes': lambda: p9(vibes(f * 1, max(.7, d * 1.4))) * .5, 'epiano': lambda: p9(epiano(f, max(.8, d * 1.5))) * .55, 'flute': lambda: p9(flute(f * 2, max(.16, d * .95))) * .45, 'whistle': lambda: p9(whistle(f * 2, max(.12, d * .95), int(m))) * .40, 'tuba': lambda: p9(tuba(f / 2, max(.14, d * .85))) * .8, 'kal': lambda: p9(kal(f, 1.4)) * .6, 'marimba': lambda: p9(marimba(f, 1.0)) * .6, 'nyl': lambda: p9(nyl(m, 1.6, seed)) * .6, 'upr': lambda: p9(upright(f / 2, max(.35, d))) * .8, 'cello': lambda: p9(strings([m - 12], max(.2, d * .98), seed, .7, att=.06)) * .6}
    if name in mono: y = np.asarray(mono[name]()); y = y if y.ndim == 2 else np.stack([y, y], 1)
    elif name == 'acc': y = p9(acc8(m, max(.14, d * .95))); y = (y if y.ndim == 2 else np.stack([y, y], 1)) * .5
    elif name == 'organ': y = p9(organ7([m, m + 12], max(.3, d), seed)); y = np.stack([y, y], 1) * .5
    elif name == 'choir': y = p9(choir7([m], max(.4, d), 3, seed)) * .5
    else: y = ins6(name, m, d, seed)
    y = np.asarray(y, np.float32); _NC[key] = y; return y

# ---------------- the rhyme as a tune ----------------
CMAJ = {'A': (33, (57, 61, 64)), 'D': (38, (57, 62, 66)), 'E': (28, (56, 59, 64)), 'B': (35, (59, 62, 66)), 'F': (30, (57, 61, 66))}; CMIN = {'A': (33, (57, 60, 64)), 'D': (38, (57, 62, 65)), 'E': (28, (56, 59, 64)), 'B': (35, (59, 62, 65)), 'F': (29, (57, 60, 65))}
HARM = {'1': 'AADA', '2': 'AAEE', '3': 'AADA', 'W4': 'DEDE', 'R4': 'DADE', '5': 'AEAA', 'M5': 'ADAA', 'S5': 'ADAA', '-': 'AAAA'}
LN9 = {'1': SG.L1, '2': SG.L2, '3': SG.L3, 'W4': SG.W4, 'R4': SG.R4, '5': SG.L5, 'M5': SG.M5, 'S5': SG.S5, '-': []}
def melody9(nm, mn=False):
    L = SG.minor(LN9[nm]) if mn else LN9[nm]; return [(s[1], (s[3] if len(s) > 3 else (L[j + 1][1] if j + 1 < len(L) else 4) - s[1]), s[2]) for j, s in enumerate(L)]
def rhyme9(lines, beat=.56, lead=('toy',), comp=None, low_=None, perc=(), mn=False, up=0, b0=0.0, b1=None, tail=1.6, wet=.18, seed=1, gl=1.0, gc=1.0, gb=1.0, gp=1.0, hold=False, late=.004, lo=5200, room=1.8, third=0, pads=0.0):
    """lines from beat b0 to b1. lead: who plays the tune (one or more). comp: 'uke' (strums on two and four and a small one before each beat), 'waltz' (one, two, three in every beat), 'arp', 'pah', 'stab'. low_: 'pizz', 'tuba', 'upr', 'waltz'. perc: 'clap' (two, four), 'claps' (every beat), 'stomp' (one, three), 'shake', 'rope', 'snare', 'drum'. third: a second voice that many scale steps lower. pads: strings under it."""
    b1 = b1 if b1 is not None else 4 * len(lines); D = (b1 - b0) * beat; m = Mix(D + tail); CH_ = CMIN if mn else CMAJ; r = np.random.default_rng(seed); at = lambda b: (b - b0) * beat; SC = [57, 59, 60 if mn else 61, 62, 64, 65 if mn else 66, 67 if mn else 68, 69]
    put = lambda y, t, g, pan=0.0: m.add(y, max(0.0, t), g, pan) if t > -.02 else None
    for k, nm in enumerate(lines):
        for q, L_, n in melody9(nm, mn):
            B_ = 4 * k + q
            if not b0 - .01 <= B_ < b1 - .02: continue
            L2 = min(L_, b1 - B_) if hold else L_
            for i, w in enumerate(lead): put(note9(w, n + up, L2 * beat, seed + int(3 * q)), at(B_) + r.normal(0, late), .62 * gl / math.sqrt(len(lead)) * (1.0 if abs(q - round(q)) < .01 else .80), (.14 * (-1) ** i) if len(lead) > 1 else 0)
            if third:
                j = [s for s in range(8) if SC[s] == n]
                if j: n2 = SC[(j[0] - third) % 7] - (12 if j[0] - third < 0 else 0); put(note9(lead[-1], n2 + up, L2 * beat, seed + 7), at(B_) + .008, .36 * gl, -.3)
        for q in range(4):
            B_ = 4 * k + q
            if not b0 - .01 <= B_ < b1 - .02: continue
            ro, tr = CH_[HARM[nm][q]]; ro += up; tr = [v + up for v in tr]; t = at(B_)
            if low_ in ('pizz', 'tuba', 'upr'): n_ = ro + (12 if low_ == 'pizz' or ro < 33 else 0) + (7 if q % 2 and HARM[nm][q] == HARM[nm][q - 1] else 0); put({'pizz': lambda: p9(pizz(n_, .5, seed)), 'tuba': lambda: p9(tuba(hz(n_), beat * .72)), 'upr': lambda: p9(upright(hz(n_), beat * .95))}[low_](), t, .42 * gb, -.04)
            if low_ == 'waltz': put(p9(upright(hz(ro + (12 if ro < 33 else 0)), beat * .8)), t, .42 * gb); put(p9(strings([ro + 12, ro + 19], beat * .98, seed + B_, .4, att=.12)), t, .16 * gb)
            if comp == 'uke': (put(p9(strum([hz(v + 12 if v < 60 else v) for v in tr], .6, True, .012, seed + q)), t, .26 * gc, .18) if q % 2 else None); put(p9(strum([hz(v + 12 if v < 60 else v) for v in tr], .35, False, .010, seed + q + 5)), t + beat * 2 / 3, .12 * gc, .18)
            if comp == 'waltz': [[put(note9('epiano' if i else 'epiano', v, beat / 3, seed), t + beat * i / 3 + .006 * j, .13 * gc, -.2 + .2 * j) for j, v in enumerate(tr)] for i in (1, 2)]
            if comp == 'arp': A_ = [ro + 12 if ro > 32 else ro + 24, *tr]; [put(note9('harp', A_[(i + (q % 2)) % 4] + (12 if i == 2 else 0), .6, seed + i), t + beat * i / 3, .24 * gc, -.3 + .3 * i) for i in range(3)]
            if comp == 'pah': (([put(note9('acc', v, beat * .34, seed), t, .15 * gc, .1 * j - .1) for j, v in enumerate(tr)] if q % 2 else None), [put(note9('acc', v, beat * .22, seed), t + beat * 2 / 3, .08 * gc, .1 * j - .1) for j, v in enumerate(tr)])
            if comp == 'stab': [put(note9('str', v, beat * .5, seed), t, .13 * gc, .15 * j - .15) for j, v in enumerate(tr)]
            if comp == 'bossa': [[put(note9('nyl', v, beat * .3, seed), t + beat * z, .14 * gc, -.15 + .15 * j) for j, v in enumerate(tr)] for z in ((0, 2 / 3) if q % 2 == 0 else (1 / 3,))]
            if pads and q % 2 == 0: put(p9(strings([ro + 12 if ro > 30 else ro + 24, *tr], min(2 * beat, (b1 - B_) * beat) * .99, seed + B_, .8, att=.10, rel=.18)), t, .34 * pads)
            if 'clap' in perc and q % 2: [put(p9(clap()), t + r.uniform(0, .018), .20 * gp, r.uniform(-.6, .6)) for _ in range(4)]
            if 'claps' in perc: [put(p9(clap()), t + r.uniform(0, .022), .17 * gp, r.uniform(-.8, .8)) for _ in range(6)]
            if 'stomp' in perc and q % 2 == 0: put(p9(thump(72)), t, .34 * gp); put(p9(filt(white(.08), [200, 1500], 'band') * decay(.08, .02)), t, .10 * gp)
            if 'drum' in perc and q % 2 == 0: put(p9(bassdrum(.9, .7, seed)), t, .40 * gp)
            if 'shake' in perc: [put(p9(filt(r.normal(0, 1, int(.05 * SR)), [4200, 11000], 'band') * decay(.05, .012)), t + beat * z, (.07 if z else .045) * gp, .35) for z in (0, 1 / 3, 2 / 3)]
            if 'rope' in perc: put(p9(filt(r.normal(0, 1, int(.07 * SR)), [900, 5200], 'band') * decay(.07, .010)), t, .10 * gp, .3 * (-1) ** q)
            if 'block' in perc: put(p9(woodblock(880 if q % 2 else 660)), t, .12 * gp, -.3)
    return np.asarray(reverb(m.b, room, .5, lo, wet, 31)[:int((D + tail) * SR)], np.float32)
def under9(x): return np.asarray(underwater(x, 620), np.float32)
if __name__ == '__main__':
    import sys, time; from whatis import whatis
    for nm, y, w in (('moo', moo9(), ('Moo', 'Cattle, bovinae')), ('moo2', moo9(seed=35, f0=95, f1=185, d=1.3), ('Moo', 'Cattle, bovinae')), ('roar', roar9(4), ('Waterfall', 'Stream', 'Rain', 'Wind', 'Ocean')), ('roar far', roar9(4, 1, .1), ('Waterfall', 'Wind', 'Thunder', 'Rumble')), ('toll', toll9(), ('Church bell', 'Bell', 'Change ringing (campanology)')), ('toll far', toll9(far=.8), ('Church bell', 'Bell')), ('bong', tankbong(), ('Gong', 'Thump, thud', 'Bell')), ('chalk', chalk9(1.2), ('Writing', 'Scratch', 'Scrape')), ('row', rowing9(5), ('Splash, splatter', 'Rowboat, canoe, kayak', 'Water')), ('warn', warn9(), ('Alarm', 'Telephone', 'Beep, bleep'))): print(nm, whatis(y, want=w), whatis(y)[:3])
    t0 = time.time(); D9 = dict(beat=.56, lead=('toy', 'glock'), comp='uke', low_='pizz', perc=('clap', 'shake')); y = rhyme9(['1', '2', '3', 'W4', '5'], **D9); print('band', round(time.time() - t0, 1), 's', whatis(y)[:5]); y = rhyme9(['1', '2'], 1.6, ('epiano',), 'waltz', 'waltz'); print('waltz', whatis(y)[:5])
