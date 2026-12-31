"""Sounds of Night 53 (Gary, who is only a dummy, and three whistles). `tune53`: a ski hut tune in D for accordion, tuba, ukulele and wood, four bars, and the fourth bar is always the same: three whistled notes that everybody knows by heart. When the boots in the snow whistle three times, they do it exactly there, and so nobody notices. `fwee53`: a whistle with a pea in it, near and under the snow ('snow'), far away on a mountain ('far'), as the tune whistles it ('mouth'). `ski53`: somebody goes past on skis, `skistop53`: and stops. `sledgo53`, `jay53s` (the bird), `dig53`, `paint53`, `hihi53` (what they all say)."""
from sound_frog import *
from sound_pole import acc8
from sound import tuba, snowslide
from sound_more import peawhistle, scrape_snow, snow_thud, spoken, whistle
Q53 = .42      # one beat, and the time from one whistle to the next
CHO53 = ((38, 45, (62, 66, 69)), (43, 38, (62, 67, 71)), (45, 40, (61, 64, 67)), (38, 45, (62, 66, 69)), (38, 45, (62, 66, 69)), (43, 38, (62, 67, 71)), (45, 40, (61, 64, 67)), (38, 45, (62, 66, 69)))
MEL53 = {0: 74, 2: 78, 3: 81, 4: 86, 6: 81, 8: 83, 10: 79, 11: 83, 12: 88, 14: 83, 16: 81, 17: 83, 18: 81, 19: 78, 20: 76, 21: 78, 22: 76, 23: 73, 32: 74, 34: 78, 35: 81, 36: 86, 38: 81, 40: 83, 42: 79, 43: 83, 44: 88, 46: 86, 48: 85, 49: 83, 50: 81, 51: 79, 52: 78, 53: 76, 54: 73, 55: 76}
min53 = lambda m: m - 1 if m % 12 in (6, 11, 1) else m
def fwee53(kind='snow', seed=1, d=.27):
    """One whistle."""
    x = peawhistle(d, 2960.0, 44.0, seed, .20, .21, .030, .16)
    if kind == 'snow': y = .80 * filt(x, 4200) + .20 * x; return reverb(y, .5, .12, 4200, .16, 3)
    if kind == 'far': y = filt(filt(x, 3800), 800, 'high'); return reverb(y, 2.2, .55, 4200, .50, 9)
    if kind == 'mouth': return norm(whistle(1480.0, d * .9, seed, .97))
    return x
def ski53(d=.7, seed=1, size=1.0):
    """Two edges in the snow: it comes, it is there, it is gone, and it gets lower on its way out."""
    r = np.random.default_rng(seed); n = int(d * SR); u = np.arange(n) / n; w = r.normal(0, 1, n); e = np.exp(-((u - .42) / .17) ** 2) + .35 * np.exp(-((u - .55) / .30) ** 2); hi = filt(w, [1800, 7600], 'band'); lo = filt(r.normal(0, 1, n), [320, 1500], 'band'); m = int(d * 46) + 3; g = .90 + .10 * np.interp(np.arange(n), np.linspace(0, n, m), r.uniform(0, 1, m)); y = (hi * .75 * (1 - .60 * u) + lo * (.55 + .60 * u) * size) * e * g; return norm(y * np.minimum(1, np.minimum(u, 1 - u) * 14))
def skistop53(d=.55, seed=1):
    """Sideways, with all the weight, and the snow flies."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; m = int(d * 90) + 3; g = .80 + .20 * np.interp(np.arange(n), np.linspace(0, n, m), r.uniform(0, 1, m) ** 1.6); a = filt(r.normal(0, 1, n), [900, 6800], 'band') * g * np.exp(-t / .16) * np.minimum(1, t / .035); b = filt(r.normal(0, 1, n), [260, 1300], 'band') * np.exp(-t / .22) * np.minimum(1, t / .05); c = filt(r.normal(0, 1, n), [2600, 9500], 'band') * np.exp(-np.abs(t - .24) / .10) * .30; return norm(a + .8 * b + c)
def sledgo53(d=1.2, seed=2):
    """A loaded sled that has understood which way is down."""
    r = np.random.default_rng(seed); n = int(d * SR); u = np.arange(n) / n; t = np.arange(n) / SR; v = .25 + .75 * u; ph = np.cumsum(9 + 26 * u) / SR; knock_ = np.where((ph % 1) < .10, 1.0, .0); y = filt(r.normal(0, 1, n), [240, 1900], 'band') * v + .5 * filt(r.normal(0, 1, n), [1900, 5200], 'band') * v ** 2 + .9 * filt(r.normal(0, 1, n) * knock_, [130, 620], 'band'); return norm(y * np.minimum(1, t / .10) * np.clip((d - t) / .35, 0, 1))
def jay53s(n=2, seed=1):
    """A gray jay: soft, round, and it wants something."""
    out_ = np.zeros(int((n * .20 + .25) * SR)); r = np.random.default_rng(seed)
    for i in range(n): d = .13; t = T(d); f = 2350 * (1 + .30 * np.exp(-t / .03) - .22 * t / d) * r.uniform(.97, 1.04); ph = 2 * np.pi * np.cumsum(f) / SR; y = (np.sin(ph) + .35 * np.sin(2 * ph) + .12 * np.sin(3 * ph)) * np.clip(t / .012, 0, 1) * np.clip((d - t) / .05, 0, 1); k = int(i * .20 * SR); out_[k:k + len(y)] += y
    return reverb(out_, .8, .2, 5200, .20, 5)
def dig53(seed=1): m = Mix(.55); m.add(scrape_snow(.17, seed % 9 + 1), 0, .9); m.add(norm(thump(72)), .05, .55); m.add(norm(snowslide(.22)), .20, .30); return m.b
def paint53(d=.52, seed=3, n=3):
    """A wet brush on a board, there and back and there."""
    r = np.random.default_rng(seed); m = Mix(d + .1); z = d / n
    for i in range(n): k = int(z * 1.05 * SR); u = np.arange(k) / k; w = r.normal(0, 1, k); a, b = filt(w, [700, 2400], 'band'), filt(w, [1800, 5200], 'band'); v = u if i % 2 == 0 else 1 - u; m.add(norm((a * (1 - v) + b * v) * np.sin(np.pi * u) ** .8), i * z, .9 - .1 * i)
    return m.b
WHO53 = (('af_sky', 1.0, 1.28), ('am_onyx', 1.0, 1.0), ('bf_emma', .92, .94), ('am_puck', 1.08, 1.0), ('af_nova', 1.0, 1.36), ('am_fenrir', 1.0, 1.0))
def hihi53(i, text='Hi, Gary!', name='hi'):
    """They all say it, and nobody means it. i: which one of the six."""
    v, sp, up = WHO53[i % 6]; x = spoken('ep53', f'{name}{i}', text, v, sp); x = np.asarray(x, np.float64); j = np.where(np.abs(x) > .02)[0]; x = x[max(0, j[0] - 400):j[-1] + 2400]
    if up != 1.0: n = int(len(x) / up); x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)
    return norm(x)
def tune53(b0, b1, lead=('acc',), wh='mouth', major=True, bass_=1.0, comp=1.0, perc=1.0, up=0, when=None, wet=.14, tail=1.0, seed=1, stac=.80, q0=Q53):
    """Beats b0 to b1. wh: who whistles the fourth bar (None: nobody, and it is quiet there)."""
    W_ = when or (lambda b: (b - b0) * q0); m = Mix(W_(b1) + tail + .6); mj = (lambda q: q) if major else min53
    for b in range(int(np.ceil(b0 - 1e-6)), int(np.ceil(b1 - 1e-6))):
        t = W_(b); q = W_(b + 1) - t; lo, hi, P = CHO53[(b // 4) % 8]; four = (b // 4) % 4 == 3
        if bass_ and b % 2 == 0: m.add(norm(tuba(hz32(mj(lo if b % 4 == 0 else hi)), min(.40, q * .85))), t, .62 * bass_)
        if comp and b % 2 == 1: [m.add(norm(uke(hz32(mj(n)), .30, seed + n)), t + .006 * i, .20 * comp, -.25 + .16 * i) for i, n in enumerate(P)]
        if perc: m.add(woodblock(760 if b % 2 == 0 else 980, .06), t, (.13 if b % 2 else .09) * perc, .25); m.add(woodblock(1180, .05), t + q * .5, .055 * perc, .25)
        if wh and four and b % 4 < 3: m.add(fwee53(wh, 1 + b % 4, .24), t, .30, -.1); (m.add(norm(glass(hz32(90), .8)), t, .10, .1) if wh == 'mouth' else None)
    for e in range(int(np.ceil(b0 * 2 - 1e-6)), int(np.ceil(b1 * 2 - 1e-6))):
        k = MEL53.get(e % 64)
        if k is None or not lead: continue
        t = W_(e / 2); q = W_(e / 2 + .5) - t; nx = next((j for j in range(1, 9) if (e + j) % 64 in MEL53), 4)
        for w in lead: d = q * min(nx, 2) * stac; m.add(norm(acc8(mj(k) + up, d, 9, .85, 5400, seed + e)) if w == 'acc' else lead52(w, mj(k) + up, d, seed + e), t, .42 if w == 'acc' else .5, .10)
    return reverb(m.b, 1.1, .3, 6200, wet, 53 + seed)[:int((W_(b1) + tail) * SR)]
if __name__ == '__main__':      # python3 sound_gary.py out.wav: everything once, and what the tagger says to it
    import sys; from whatis import whatis
    L_ = [('whistle, near', fwee53('snow')), ('whistle, far', fwee53('far')), ('three far', np.concatenate([np.asarray(fwee53('far', i + 1))[:int(.42 * SR)] for i in range(3)])), ('ski', ski53()), ('stop', skistop53()), ('sled', sledgo53()), ('jay', jay53s()), ('dig', dig53()), ('paint', paint53()), ('hi', hihi53(0)), ('tune', tune53(0, 16)), ('tune, low', tune53(0, 12, major=False, lead=('clar',)))]
    m = Mix(sum(len(x) / SR + .3 for _, x in L_) + 1); t = 0
    for n, x in L_: print(f'{n:16s}', whatis(np.asarray(x), SR)[:4]); m.add(x / np.abs(x).max(), t, .6); t += len(x) / SR + .3
    sf.write(sys.argv[1], m.b / np.abs(m.b).max() * .9, SR)
