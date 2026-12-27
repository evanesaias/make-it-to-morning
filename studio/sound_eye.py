"""Sounds for Night 34 (the eye of a hurricane, and a pelican in it): a wall of wind that goes round one's head, always to the left; her tune for a trombone with a rubber plunger in front of it, a double bass and a brush;
the three notes that say what she is (`three34`: PEL-i-can); what one hears when she says something (air, and no note); webbed feet, a bill that shuts."""
from sound_rollbed import *
from sound_band import wind, snare, glock, cymbals, bassdrum
from sound_bin import wingbeats
m2 = lambda m: 440.0 * 2 ** ((m - 69) / 12)

def turningwall(d, seed=34, v=.23, near=0.0, rain=.05, lg=.8, mg=1.0, hg=2.4, lo0=76, bw=370):
    """The wall from the middle: a deep roar with rain in it, whose loudest place wanders from right to left behind one's ears. near: 1 stands over the house."""
    n = int(d * SR); r = np.random.default_rng(seed); t = np.arange(n) / SR; ph = 2 * np.pi * v * t; L_ = .62 + .38 * np.sin(ph) + .12 * np.sin(2.7 * ph + 1); R_ = .62 - .38 * np.sin(ph) + .12 * np.sin(3.1 * ph); out_ = np.zeros((n, 2)); g = slow_(n, 1.3, seed + 1, .72, 1.0)
    for ch, e in ((0, L_), (1, R_)):
        w = r.normal(0, 1, n); lo = filt(w, [lo0, 260 + 160 * near], 'band') * lg; mid = filt(w, [260, 900 + 900 * near], 'band') * (mg + .30 * near); h = reso_(r.normal(0, 1, n), slow_(n, .9, seed + 3 + ch, 190, 420), bw) * (hg + .8 * near) * slow_(n, .8, seed + 5 + ch, .2, 1); out_[:, ch] = (lo + mid + h) * e * g
    ra = rainfall(d, seed + 9)[:n]; out_ = out_ / out_.std() + rain * (1 + near) * ra / ra.std() * np.stack([L_, R_], 1)[:len(ra)]; return out_ / np.abs(out_).max()
def plunger(x, op):
    """A trombone behind a rubber plunger. op: 0 shut, 1 open, for every sample."""
    n = len(x); op = np.clip(op[:n], 0, 1); a = filt(x, 430) * 1.5 + .7 * reson(x, 380, 120); b = filt(x, [420, 1500], 'band') * 1.5 + .8 * reson(x, 900, 260) + .35 * filt(x, 1500, 'high'); return a * (1 - op) + b * op + .12 * x
def wah(notes, D, seed=3, z=.10, wet=.16, open_=1.0):
    """notes: (start s, length s, midi, loudness). Every note goes wah: shut, open, nearly shut."""
    x = wind(notes, D, 'bone', z, seed); n = len(x); op = np.zeros(n)
    for t0, d, m, g in notes: i, j = int(t0 * SR), min(n, int((t0 + d) * SR)); k = np.linspace(0, 1, max(1, j - i)); op[i:j] = np.clip(np.interp(k, [0, .18, .45, 1], [.05, .95, .80, .12]), 0, 1) * open_
    y = plunger(x, smooth(op, .012)); y = y / (np.abs(y).max() + 1e-9); return reverb(y, 1.1, .30, 4800, wet, 36)
PEL = ((0, .20, 57, 1.0), (.21, .12, 55, .7), (.34, .46, 50, .95))
def three34(up=0, slow=1.0, seed=3, **k):
    """PEL-i-can. It is the only comment she has."""
    return wah([(a * slow, b * slow, m + up, g) for a, b, m, g in PEL], 1.05 * slow + .1, seed, **k)
TUNE34 = [(0, 1.5, 57), (1.5, .5, 55), (2, 1, 53), (3, 1, 52), (4, 1.5, 53), (5.5, .5, 52), (6, 2, 50), (8, 1, 50), (9, 1, 53), (10, 1, 57), (11, 1, 60), (12, 1.5, 58), (13.5, .5, 57), (14, 1, 55), (15, 1, 57), (16, 1.5, 57), (17.5, .5, 55), (18, 1, 53), (19, 1, 52), (20, 1.5, 53), (21.5, .5, 55), (22, 2, 57), (24, 1.5, 62), (25.5, .5, 60), (26, 1, 58), (27, 1, 55), (28, 1, 57), (29, 1, 49), (30, 2, 50)]
BASS34 = (38, 41, 43, 45, 38, 36, 34, 33, 38, 41, 45, 48, 46, 45, 43, 45, 38, 41, 43, 45, 41, 40, 38, 36, 34, 36, 38, 43, 45, 33, 38, 33)
CH34 = ((53, 57, 62), (53, 57, 62), (53, 57, 62), (55, 58, 62), (53, 57, 62), (53, 57, 60), (53, 58, 62), (52, 55, 61))      # one chord for four beats
def maj34(m): return m + 1 if m % 12 in (5, 0, 10) else m      # the same tune in D major, for the morning
def pelitune(k0=0, k1=32, beat=.34, lead='wah', inv=False, major=False, low=1.0, comp=.6, brush_=1.0, seed=1, tail=1.2, up=0, when=None, wet=.10):
    """Her tune, eight bars, never in a hurry. inv: upside down (the second half blows the other way). lead: wah, bone (open), clar, None. when(k): a clock of its own."""
    clk = when or (lambda k: (k - k0) * beat); D = clk(k1) + tail; x = Mix(D + .1); f = maj34 if major else (lambda m: m); N_ = [(clk(a), clk(a + b) - clk(a), f(114 - m if inv else m) + up, 1.0) for a, b, m in TUNE34 if k0 <= a < k1]
    if lead == 'wah': x.add(wah(N_, D, seed + 2, wet=.10), 0, .62, .10)
    elif lead: x.add(wind(N_, D, lead, .10, seed + 2), 0, .50, .10)
    r = np.random.default_rng(seed)
    for k in range(int(np.ceil(k0)), int(k1)):
        if low: x.add(upright(m2(f(BASS34[k % 32]) + (12 if BASS34[k % 32] < 36 else 0)), .5, k), clk(k), .52 * low, -.10)
        if comp and k % 2: [x.add(pizz(f(m) + 12, .35, k + i), clk(k) + .012 * i, .15 * comp, .45 - .3 * i) for i, m in enumerate(CH34[(k // 4) % 8])]
        if brush_: x.add(filt(r.normal(0, 1, int(.12 * SR)), [2200, 7600], 'band') * decay(.12, .035 if k % 2 else .05, .004), clk(k), (.13 if k % 2 else .06) * brush_, .25); x.add(filt(r.normal(0, 1, int(.06 * SR)), [2600, 8600], 'band') * decay(.06, .016, .002), clk(k) + (clk(k + 1) - clk(k)) * .66, .045 * brush_, .25)
    return reverb(x.b, 1.0, .28, 5200, wet, 35)[:int(D * SR)]
def saysnothing(d=.75, seed=2):
    """She opens her bill and says it: a lot of air, and no note."""
    n = int(d * SR); r = np.random.default_rng(seed); t = np.arange(n) / SR; w = r.normal(0, 1, n); e = np.clip(t / .10, 0, 1) * np.clip((d - t) / .28, 0, 1); y = (reson(w, 420 + 0, 190) * 1.2 + .8 * reson(w, 980, 330) + .12 * filt(w, [2400, 6500], 'band')) * e * (.8 + .2 * np.sin(2 * np.pi * 7 * t)); return norm(y)
def webstep(i=0, wet_=.5):
    """One webbed foot. Slap."""
    r = np.random.default_rng(500 + i); a = filt(r.normal(0, 1, int(.10 * SR)), [500, 3800], 'band') * decay(.10, .016 + .004 * r.random(), .001); b = under(thump(96 + 14 * (i % 2)), 700)[:int(.12 * SR)] * .5; y = np.zeros(int(.16 * SR)); y[:len(a)] += a / np.abs(a).max(); y[:len(b)] += b / np.abs(b).max() * .55; s = filt(r.normal(0, 1, int(.05 * SR)), [900, 5200], 'band') * decay(.05, .012, .004); k = int(.045 * SR); y[k:k + len(s)] += s / np.abs(s).max() * .5 * wet_; return norm(y)
def billsnap(seed=1):
    """Two feet of bill, shut at once."""
    r = np.random.default_rng(seed); y = np.zeros(int(.5 * SR))
    for t0, f, g in ((0, 620, 1.0), (.012, 410, .8), (.026, 880, .5)): k = int(t0 * SR); q = woodblock(f, .14) + .5 * filt(r.normal(0, 1, int(.14 * SR)), [600, 4200], 'band')[:int(.14 * SR)] * decay(.14, .010, .0005); y[k:k + len(q)] += q / np.abs(q).max() * g
    return reverb(norm(y), .8, .22, 5200, .30, 12)
def tubsplash():
    """Nine pounds of bird land in a full bathtub (settings from a search with the tagger: Slosh, Water)."""
    a = splat(1.5863, 1, 875.8, 1402.8, .2878, .5, 90, 1341.6, .0044, .516, 1.7019, 260.0, .4844); a = a / np.abs(a).max(); b = splat(1.2, 3); b = b / np.abs(b).max() * .45; a[:len(b)] += b if a.ndim == b.ndim else 0; return a
