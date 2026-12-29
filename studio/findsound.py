"""Find a sound by trying: the settings of a function are changed at random, the tagger (whatis.py) is the judge, the best ones are changed again. It made the pigeon of Night 43 (from .02 to .65 in four minutes) and the wings (Flap from .15 to .82) after everything done by hand had been a theremin and a machine gun.
In Python:  from findsound import find; best = find(make, start, ('Pigeon, dove', 'Coo'), bad=('Siren',), seconds=200)
  make(P) gives the samples, start is a dict with a value and a range for everything that may change: {'f': (400, 230, 620), 'n': (3, 1, 9), 'gaps': ([.1, .2], .01, .4)}; whole numbers stay whole, lists change number by number.
Run it in three or four processes with other seeds (seed=1, 2, 3): they end in different places, and two different pigeons are better than one.
A clean tone needs some air: noise at .01 to .03 under it (80 to 2,200 Hz) took the same pigeon from .05 to .56. Too much echo takes it away again. In a mix with music and a voice the numbers are far lower: then compare with and without.
python3 findsound.py      a small example: a drop of water"""
import json, sys, time, numpy as np
def find(make, start, want, bad=(), seconds=180, seed=1, keep=30, show=3, weight=.5):
    from whatis import whatis
    r = np.random.default_rng(seed); K = list(start); lo = {k: start[k][1] for k in K}; hi = {k: start[k][2] for k in K}; whole = {k: isinstance(np.ravel(start[k][0]).tolist()[0], int) for k in K}
    def one(k, v, new):
        x = r.uniform(lo[k], hi[k]) if new else v * (1 + r.normal(0, .18)) + (hi[k] - lo[k]) * r.normal(0, .02); x = float(np.clip(x, lo[k], hi[k])); return int(round(x if new else v + r.integers(-2, 3))) if whole[k] else x
    def change(P, new=False): return {k: ([one(k, v, new) for v in P[k]] if isinstance(P[k], list) else one(k, P[k], new)) if new or r.random() < .45 else P[k] for k in K}
    def score(P):
        try: s = whatis(make(P), want=tuple(want) + tuple(bad)); return sum(s[w] for w in want) - weight * sum(s[b] for b in bad)
        except Exception: return -9.0
    P0 = {k: start[k][0] for k in K}; pool = [(score(P0), P0)]; t0 = time.time(); n = 1
    while time.time() - t0 < seconds:
        P = change(P0, True) if len(pool) < keep or r.random() < .15 else change(pool[int(r.integers(0, min(6, len(pool))))][1]); pool.append((score(P), P)); pool.sort(key=lambda q: -q[0]); pool = pool[:keep]; n += 1
    print(n, 'tried; best:', *[(round(s, 3), json.dumps({k: (np.round(v, 4).tolist() if isinstance(v, (list, float)) else v) for k, v in P.items()})) for s, P in pool[:show]], sep='\n'); return pool[0][1]
if __name__ == '__main__':
    from sound import SR, filt
    def drop(P): n = int(P['d'] * SR); t = np.arange(n) / SR; f = P['f'] * (1 + P['up'] * t / P['d']); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / P['tau']) + P['air'] * filt(np.random.default_rng(1).normal(0, 1, n), [80, 2200], 'band')
    find(drop, dict(f=(700, 200, 2500), d=(.3, .05, .6), up=(.6, -.3, 2.0), tau=(.03, .005, .2), air=(.01, 0, .05)), ('Drip', 'Water drop'), seconds=float(sys.argv[1]) if len(sys.argv) > 1 else 40)
