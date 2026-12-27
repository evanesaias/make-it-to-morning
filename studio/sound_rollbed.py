"""Sounds for Night 33: a bed on four small wheels that squeak, an earthquake, a crash, bed springs, a cash register, a parking brake, a film projector, bare feet on wood.
galop(): the tune of the bed. The wheel plays along: it squeaks where the last note of every line should be. Any clock (a function from sixteenths to seconds) works, so it can slow down with the bed."""
from sound_fjord import *
from sound_raft import shipbell
hz33 = lambda m: 440.0 * 2 ** ((m - 69) / 12)

def wheelsqueak(f=1282.0, d=.10, g=.60, seed=53, f1=2011.0, f2=4634.0, bw=.303, jit=.0355, rate=32.8):
    """A dry little wheel. The settings are from a search with the sound tagger (Squeak .94): a buzz that goes up from f to f * (1 + g) through two narrow holes. It is in tune at its top."""
    r = np.random.default_rng(seed); m = int(d * SR); t = np.arange(m) / SR; p = t / d; w = filt(r.normal(0, 1, max(m, SR // 10)), 90)[:m]; v = f * (1 + g * np.sin(np.pi * p * .9)) * (1 + jit * w / (w.std() + 1e-9) * .4); ex = 2 * ((np.cumsum(v) / SR) % 1) - 1
    y = sum(a * filt(ex, [fc * (1 - bw), min(15000, fc * (1 + bw))], 'band') for a, fc in ((1, f1 * (1 + .1 * g)), (.8, f2 * (1 + .05 * g)), (.35, f2 * 1.7))) * (.6 + .4 * np.sin(2 * np.pi * rate * t)); return norm(y * adsr(d, .02, d * .35)[:m])
def eeks(ups=(.90, 1.0), gap=.05, d=.10, f=None, seed=53):
    """The wheel turns a little further: eek, eek. ups: how high each one is. One long squeak is a whistle, two short ones are a wheel."""
    f = f or hz33(98) / 1.6; return norm(np.concatenate([np.concatenate([wheelsqueak(f * u, d, .6, seed) * (.8 + .2 * (i == len(ups) - 1)), np.zeros(int(gap * SR))]) for i, u in enumerate(ups)]))
def casters(d, v0=1.0, v1=1.0, board=0.0, seed=4):
    """Four hard little wheels on a street. v0, v1: speed at both ends; board: 0 asphalt, 1 planks (clack clack)."""
    r = np.random.default_rng(seed); n = int(d * SR); v = np.linspace(v0, v1, n); no = lambda s: np.random.default_rng(seed * 7 + s).normal(0, 1, n); u = lambda x: x / (x.std() + 1e-9); lo = u(filt(no(1), [70, 420], 'band')); mid = u(filt(no(2), [500, 2300], 'band')); hi = u(filt(no(3), [2600, 7000], 'band')); gr = 1 + .55 * np.sin(2 * np.pi * np.cumsum(23 * v) / SR) * filt(no(4), 9) / (filt(no(4), 9).std() + 1e-9) * .5
    y = (lo * .9 + mid * .62 * v + hi * .20 * v ** 2) * gr * v ** .6; out_ = np.stack([y, np.roll(y, 240)], 1); ph = np.cumsum(v) / SR
    step_ = .165; last = -1
    for i in range(0, n, 48):
        k = int(ph[i] / step_)
        if k != last:
            last = k; a = (.8 + 2.6 * board) * (.7 + .5 * r.random()); q = under(knock(190 + 60 * (k % 3), .09), 1500 if board else 900); q = q / np.abs(q).max() * a; j = min(n, i + len(q)); out_[i:j, k % 2] += q[:j - i]; out_[i:j, 1 - k % 2] += .5 * q[:j - i]
    return norm(out_ * adsr(d, .03, .06)[:n, None])
def quakerumble(d, seed=44, rattle=1.0, wob=9.7):
    """The house shakes: something very low, and everything on the shelves, in time with it. An earthquake is a heavy truck in the living room (settings from a search: Rumble, Clatter, Heavy engine)."""
    r = np.random.default_rng(seed); n = int(d * SR); no = lambda q: np.random.default_rng(seed * 11 + q).normal(0, 1, n); u = lambda x: x / (x.std() + 1e-9); t = np.arange(n) / SR; w = .16 + .84 * np.abs(np.sin(np.pi * wob * t + .9 * np.sin(2 * np.pi * 1.1 * t))) ** 2; e = np.clip(1 + .35 * u(filt(no(1), 2.4)), .3, 2)
    y = (u(filt(no(2), [27, 180], 'band')) + 1.3 * u(filt(no(3), [170, 1300], 'band')) * .8) * w * e; y = y / np.abs(y).max(); out_ = np.stack([y, np.roll(y, 600)], 1); tt = 0
    def put(q, a, g, p): j = int(a * SR); m = min(len(q), n - j); (out_.__setitem__(slice(j, j + m), out_[j:j + m] + q[:m, None] * g * np.array([1 - p, p]) * 1.4) if m > 0 else None)
    while tt < d - .25:
        for _ in range(r.poisson(4.3 * rattle)): m = int(.10 * SR); f = 327 * r.uniform(.93, 1.07) * r.choice([1, 1, 1.5, .75]); q = np.sin(2 * np.pi * f * np.arange(m) / SR) * decay(.10, .013, .001)[:m] + .6 * filt(r.normal(0, 1, m), [300, 4000], 'band') * decay(.10, .008, .0005)[:m]; put(q / (np.abs(q).max() + 1e-9), tt + abs(r.normal(0, .02)), .62 * r.uniform(.3, 1), r.random())
        for _ in range(r.poisson(2.8 * rattle)): q = clink(r.uniform(1100, 2600), int(r.integers(0, 60))); q = (q if q.ndim == 1 else q[:, 0])[:int(.10 * SR)]; put(q / (np.abs(q).max() + 1e-9), tt + abs(r.normal(0, .03)), .30 * r.uniform(.3, 1), r.random())
        tt += (1 / wob) * (1 + r.normal(0, .37))
    return norm(out_)
def housecrash(d=2.2, seed=41, ni=6, sp=.03, b1=90.0, b2=3350.0, bt=.1057, wn=10, wf=648.0, wt=.0665, wq=.4955, lowg=.35, lowt=.29, deb=26, dg=.22, dt=.709, dhi=4490.0, gl=21, gg=.683, creak=.644, rv=.1275):
    """A bed goes through a wall: many blows at almost the same moment, wood, glass, then things that fall for two seconds (settings from a search: Breaking .34 in its first half second; one single blow is a snare drum)."""
    r = np.random.default_rng(seed); m0 = int(d * SR); y = np.zeros(m0); u = lambda x: x / (np.abs(x).max() + 1e-9)
    def put(x, t, g): x = u(np.asarray(x, float)) * g; i = int(max(0, t) * SR); m = min(len(x), m0 - i); (y.__setitem__(slice(i, i + m), y[i:i + m] + x[:m]) if m > 0 else None)
    for i in range(ni): a = 0 if i == 0 else abs(r.normal(0, sp)); lo = b1 * r.uniform(.5, 1.8); hi = min(14000, b2 * r.uniform(.4, 1.8)); put(filt(r.normal(0, 1, int(.35 * SR)), [lo, max(lo * 1.8, hi)], 'band') * decay(.35, bt * r.uniform(.4, 1.8), .0008), a, r.uniform(.4, 1))
    for i in range(wn): f = wf * r.uniform(.5, 2.2); t = np.arange(int(.25 * SR)) / SR; put(sum(np.sin(2 * np.pi * f * k * t + k) * np.exp(-t / (wt * r.uniform(.5, 1.6) / k ** .5)) / k for k in (1, 1.6, 2.3, 3.4)), abs(r.normal(0, sp * 1.2)), wq * r.uniform(.4, 1))
    put(filt(r.normal(0, 1, int(.6 * SR)), [45, 190], 'band') * decay(.6, lowt, .004), .01, lowg); q = int(.3 * SR); put(filt(np.sign(np.sin(2 * np.pi * np.cumsum(np.interp(np.arange(q), [0, q], [r.uniform(60, 130), r.uniform(20, 50)])) / SR)) * (r.random(q) > .2), [500, 3500], 'band') * adsr(.3, .005, .2)[:q], r.uniform(.02, .12), creak)
    for i in range(deb): a = .12 + r.exponential(dt); (put(under(knock(r.uniform(160, 700), .11), r.uniform(900, dhi)), a, dg * r.uniform(.2, 1) * np.exp(-a / 1.4)) if a < d - .2 else None)
    for i in range(gl): a = .03 + r.exponential(.35); q = clink(r.uniform(2300, 5200), i); (put(q if q.ndim == 1 else q[:, 0], a, gg * r.uniform(.3, 1)) if a < d - .2 else None)
    return reverb(y, 1.0, .25, 6000, rv, 5)[:m0 + int(.2 * SR)]
def springs(f=86.7, d=.40, fall=.48, vib=8.76, vd=.2825, vt=.583, tau=.10, bright=.95, res=1175.0, rq=1.175):
    """A mattress that throws somebody up again (settings from a search: Boing .98)."""
    t = T(d); v = f * (1 + fall * np.exp(-t / .12)) * (1 + vd * np.sin(2 * np.pi * vib * t * (1 - .35 * t / d)) * np.exp(-t / vt)); ph = 2 * np.pi * np.cumsum(v) / SR; y = sum(np.sin(ph * k + .3 * k) * bright ** (k - 1) for k in range(1, 12)); y = y + rq * filt(y, [res * .7, res * 1.4], 'band') * 2; return norm(np.tanh(y * .6) * decay(d, tau, .003))
def wheel_pad(x, n): x = np.asarray(x, float); x = x if x.ndim == 1 else x.mean(1); o = np.zeros(n); m = min(n, len(x)); o[:m] = x[:m] / (np.abs(x[:m]).max() + 1e-9); return o
def kaching(d=1.1):
    """An old cash register."""
    y = np.zeros(int(d * SR))
    def put(x, t, g): x = np.asarray(x, float); x = x if x.ndim == 1 else x.mean(1); x = x / (np.abs(x).max() + 1e-9) * g; i = int(t * SR); m = min(len(x), len(y) - i); y[i:i + m] += x[:m]
    [put(click(1200 + 300 * i), .012 * i, .5) for i in range(3)]; put(knock(330, .10), .03, .6); put(sum(a * np.sin(2 * np.pi * f * T(.9)) * decay(.9, q, .001) for f, a, q in ((2349, 1, .26), (2349 * 2.76, .5, .12), (2349 * 5.4, .2, .05), (3136, .7, .22))), .10, 1.0); put(filt(np.random.default_rng(3).normal(0, 1, int(.16 * SR)), [700, 5200], 'band') * decay(.16, .05), .13, .5); put(knock(210, .12), .26, .6); [put(clink(3600 + 420 * i, i), .29 + .035 * i, .22) for i in range(4)]; return norm(y)
def ratchet33(n_=11, gap=.0361, seed=50):
    """The parking brake, tooth by tooth."""
    r = np.random.default_rng(seed); y = np.zeros(int((n_ * gap + .25) * SR)); m = int(.05 * SR)
    for i in range(n_): q = filt(r.normal(0, 1, m), [3000, 13200], 'band') * decay(.05, .0067, .0005); q = q / np.abs(q).max() + .25 * np.sin(2 * np.pi * (620 + 24 * i) * np.arange(m) / SR) * decay(.05, .012, .0005); j = int(i * gap * SR); y[j:j + m] += q * (.8 + .2 * (i % 2))
    return norm(y)
def projector33(d, seed=2):
    """Film runs through a projector."""
    r = np.random.default_rng(seed); n = int(d * SR); y = np.zeros(n); gap = 1 / 18
    for i in range(int(d / gap)): x = filt(r.normal(0, 1, int(.030 * SR)), [900, 5200], 'band') * decay(.030, .006, .001) + .5 * wheel_pad(knock(260, .03), int(.030 * SR)); j = int((i * gap + r.normal(0, .0008)) * SR); j = max(0, j); m = min(len(x), n - j); y[j:j + m] += x[:m] * (1 if i % 2 else .7)
    return norm(y + .10 * filt(r.normal(0, 1, n), [300, 2500], 'band'))
def barefoot(seed=1, wood=1.0):
    """A bare foot on planks (settings from a search): a dull heel, then the slap of the sole."""
    r = np.random.default_rng(seed + 67); m = int(.2 * SR); q = filt(r.normal(0, 1, m), [143, 730], 'band') * decay(.2, .012 + .010 * wood, .004); q /= np.abs(q).max(); s_ = filt(r.normal(0, 1, m), [700, 6790], 'band') * decay(.2, .02, .01); s_ /= np.abs(s_).max(); k = int(.05 * SR); q[k:] += .47 * s_[:-k]; return norm(reverb(q, .5, .12, 4000, .12, 3))

# ---------------- the tune of the bed ----------------
GAL33 = [(0, 1, 76), (1, 1, 77), (2, 2, 79), (4, 2, 79), (6, 2, 79), (8, 1, 76), (9, 1, 77), (10, 2, 79), (12, 2, 84), (14, 2, 79), (16, 1, 81), (17, 1, 79), (18, 2, 77), (20, 2, 81), (22, 2, 77), (24, 1, 76), (25, 1, 74), (26, 2, 76), (28, 2, 79),
         (32, 1, 76), (33, 1, 77), (34, 2, 79), (36, 2, 79), (38, 2, 79), (40, 1, 81), (41, 1, 83), (42, 2, 84), (44, 2, 88), (46, 2, 84), (48, 1, 83), (49, 1, 81), (50, 2, 79), (52, 2, 81), (54, 2, 83), (56, 2, 84), (58, 2, 79), (60, 2, 84)]
SQ33 = (30, 62)      # here the wheel has the last word
CH33 = [((60, 64, 67), 36, 43), ((60, 64, 67), 36, 43), ((60, 65, 69), 41, 36), ((60, 64, 67), 36, 43), ((60, 64, 67), 36, 43), ((60, 64, 69), 33, 40), ((59, 62, 67), 43, 38), ((60, 64, 67), 36, 43)]
MIN33 = {76: 75, 81: 80, 83: 82, 88: 87, 64: 63, 69: 68, 33: 32, 40: 39}
def galop(k0, k1, s=.10, parts=('clar', 'tuba', 'banjo', 'xylo', 'snare'), tr=0, minor=False, squeak=1.0, seed=1, tail=1.0, when=None, wet=.10, pickup=False, soft_=0.0):
    """From sixteenth k0 to k1. s: seconds each, or when(k) -> seconds. k below 0: only the tuba and the banjo. parts: who plays (clar, picc, bsn, tuba, pizz, banjo, xylo, glock, mbox, snare, brush, strings)."""
    w = when or (lambda k: (k - k0) * s); D = w(k1) + tail; out_ = np.zeros((int(D * SR), 2)); r = np.random.default_rng(seed); q = lambda m: (MIN33.get(m, m) if minor else m) + tr
    def put(x, t, g, p=0.0):
        x = np.asarray(x, float); x = np.stack([x, x], 1) if x.ndim == 1 else x; x = x / (np.abs(x).max() + 1e-9) * g; i = max(0, int(t * SR)); m = min(len(x), len(out_) - i)
        if m > 0: out_[i:i + m] += x[:m] * np.array([min(1, 1 - p), min(1, 1 + p)])
    M_ = [(k + 64 * o, L_, m) for o in range(-1, 4) for k, L_, m in GAL33 if k0 - 1e-6 <= k + 64 * o < k1 - 1e-6 and k + 64 * o >= 0]
    for nm, kind, up, g, p in (('clar', 'clar', 0, .52, -.10), ('picc', 'picc', 12, .30, .25), ('bsn', 'bsn', -24, .60, -.10)):
        if nm in parts and M_: put(wind([(w(k), (w(k + L_) - w(k)) * (.80 if L_ > 1 else .9), q(m) + up, 1.0 if k % 8 in (0, 2) else .86) for k, L_, m in M_], D, kind, .05, seed * 10 + len(nm), .12), 0, g, p)
    for k, L_, m in M_:
        d_ = (w(k + L_) - w(k)); f = hz33(q(m))
        if 'xylo' in parts: put(marimba(f, .5, .9, k), w(k), .40 if k % 4 == 2 or L_ == 1 else .32, .30)
        if 'glock' in parts: put(glock(f * 2, 1.0), w(k), .26, .2)
        if 'mbox' in parts: put(mbox(f * (1 if m > 72 else 2), 1.5), w(k), .30, .05)
        if 'pluck' in parts: put(kal(f, 1.1, k), w(k), .34, -.1)
        if 'strings' in parts: put(strings([q(m) - 12, q(m)], d_ * .92, seed + k, 1.0, 0, .05, .16), w(k), .42)
    for b in range(int(np.floor(k0 / 4)), int(np.ceil(k1 / 4))):
        k = b * 4
        if not k0 - 1e-6 <= k < k1 - 1e-6: continue
        ch, b1, b2 = CH33[(k // 8) % 8]; lo = q(b1 if b % 2 == 0 else b2)
        if 'tuba' in parts: put(tuba(hz33(lo), min(.5, (w(k + 2) - w(k)) * 1.5)), w(k), .62, -.05)
        if 'pizz' in parts: put(pizz(lo + 12, .5, b + 9), w(k), .46, -.05)
        if 'snare' in parts: put(snare(.12, b + 9, .4), w(k + 2), .15, .15); (put(snare(.08, b + 40, .5), w(k + 3), .08, .15) if b % 2 else None)
        if 'brush' in parts: put(brush(.10, 5), w(k + 2), .10, .2); put(brush(.10, 5), w(k), .05, .2)
        if 'banjo' in parts: [put(string(hz33(q(c)), .22, .75, .988, b * 3 + i + 30), w(k + 2) + .006 * i, .17, -.35) for i, c in enumerate(ch)]
        if 'horns' in parts: [put(wind([(0, (w(k + 2) - w(k)) * .7, q(c), 1)], .5, 'althorn', .08, b * 3 + i), w(k + 2), .13, -.4 + .2 * i) for i, c in enumerate(ch)]
    if squeak: [put(wheelsqueak(hz33(96 + tr) / 1.6, .10, .6, 53), w(o), .40 * squeak, .25) for o_, o in enumerate([z + 64 * v for v in range(-1, 4) for z in SQ33]) if k0 <= o < k1]
    return norm(reverb(out_, 1.0, .22, 6500, wet, 4)) if wet else norm(out_)
LOVE33 = [(0, 3, 67), (3, 3, 76), (6, 1, 74), (7, 1, 72), (8, 1, 71), (9, 3, 72), (12, 3, 69), (15, 3, 77), (18, 1, 76), (19, 1, 74), (20, 1, 73), (21, 3, 74)]
def lovefilm(d, s=.13, seed=3):
    """The music of an old love film, through an old loudspeaker."""
    n = int(d * SR); y = np.zeros((n, 2))
    def put(x, t, g): x = np.asarray(x, float); x = np.stack([x, x], 1) if x.ndim == 1 else x; x = x / (np.abs(x).max() + 1e-9) * g; i = int(t * SR); m = min(len(x), n - i); y[i:i + m] += x[:m] if m > 0 else 0
    for k, L_, m in LOVE33:
        if k * s < d - .05: put(strings([m, m + 12], L_ * s * .96, seed + k, 1.1, .0, .06, .12), k * s, .8)
    for b in range(int(d / (3 * s)) + 1):
        if b * 3 * s < d - .05: [put(string(hz33(m), .5, .5, .99, b + i), (b * 3 + i) * s, .30) for i, m in enumerate(((48, 55, 60), (48, 55, 64), (43, 53, 59), (48, 55, 60), (41, 53, 57), (41, 53, 60), (43, 53, 59), (43, 55, 59))[b % 8]) if (b * 3 + i) * s < d]
    y = filt(filt(y.T, 380, 'high'), 3300).T; r = np.random.default_rng(5); cr = np.zeros(n); [cr.__setitem__(slice(i, i + 40), r.uniform(-1, 1) * .5) for i in r.integers(0, max(1, n - 50), int(d * 26))]; return norm(norm(y) + .10 * filt(cr, [900, 5000], 'band')[:, None] + .012 * filt(r.normal(0, 1, n), [500, 4000], 'band')[:, None])
