"""Let the sound tagger find the settings of a sound. Write the sound as a function with numbers in it, say what it should be heard as, and wait two minutes.
python3 search_sound.py sound_rollbed:springs 60 "Boing" f=60:330 d=.3:1.1 fall=-.4:1.2 vib=5:32 tau=.1:.5
python3 search_sound.py sound_rollbed:housecrash 120 "Breaking,Smash, crash" first=.5 seed=1:99i deb=6:70i      i: whole numbers; first=.5: the first half second counts too
It takes random numbers, keeps the best six and changes them a little. The names are the 527 of AudioSet (see whatis.py). A sound that scores .3 alone can still drown in the mix: ask again with `whatis.py mix`."""
import sys, time, json, re, importlib, numpy as np
from whatis import whatis
def search(fn, want, ranges, secs=60, first=0, keep=6, seed=None, sr=48000):
    """ranges: {name: (low, high, whole numbers?)}. Gives back [(score, settings), ...], the best first."""
    r = np.random.default_rng(seed if seed is not None else int(time.time())); pop = []; t0 = time.time(); n = 0
    while time.time() - t0 < secs:
        if len(pop) >= keep and r.random() < .65: b = pop[r.integers(0, keep)][1]; p = {k: (float(np.clip(b[k] + r.normal(0, .12) * (hi - lo), lo, hi)) if r.random() < .5 else b[k]) for k, (lo, hi, i) in ranges.items()}
        else: p = {k: float(r.uniform(lo, hi)) for k, (lo, hi, i) in ranges.items()}
        p = {k: int(round(v)) if ranges[k][2] else v for k, v in p.items()}
        try: x = np.asarray(fn(**p), float); s = sum(whatis(x, want=want).values()); s = s * .6 + sum(whatis(x[:int(first * sr)], want=want).values()) if first else s
        except Exception: continue
        n += 1; pop.append((s, p)); pop.sort(key=lambda q: -q[0]); pop = pop[:12]
    print(n, 'tries'); return pop
if __name__ == '__main__':
    m, f = sys.argv[1].split(':'); fn = getattr(importlib.import_module(m), f); names = [q.replace('\0', ', ') for q in sys.argv[3].replace(', ', '\0').split(',')]; R, first = {}, 0
    for a in sys.argv[4:]:
        k, v = a.split('=')
        if k == 'first': first = float(v); continue
        lo, hi = re.sub('i$', '', v).split(':'); R[k] = (float(lo), float(hi), v.endswith('i'))
    for s, p in search(fn, names, R, float(sys.argv[2]), first)[:3]: print(round(s, 3), json.dumps({k: round(v, 4) for k, v in p.items()}), whatis(fn(**p), top=4))
