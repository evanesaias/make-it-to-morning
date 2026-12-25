"""Shared by the soundtracks of Crooked Getaway: the narrator's room, ink and paper sounds, and a small night band
(low clarinet, plucked bass, accordion, finger snaps, brushes). Every story brings its own tune."""
import sound, sound_more
from sound_more import *
sound.ROOM['narrator'] = (.35, .06, 5200, .035)
def clar(f, d, breath=.10):
    """A low clarinet: hollow, a little breath."""
    t = T(d); v = 1 + .005 * np.sin(2 * np.pi * 5.1 * t) * np.clip(t / .3, 0, 1); ph = 2 * np.pi * np.cumsum(f * v) / SR; x = np.sin(ph) + .42 * np.sin(3 * ph) + .20 * np.sin(5 * ph) + .09 * np.sin(7 * ph) + .10 * np.sin(2 * ph); return (filt(x, 2300) + filt(white(d), [f * 1.5, f * 5], 'band', 1) * breath) * adsr(d, .035, min(.10, d * .4)) * .55
def pluckb(f, d=.5): t = T(d); ph = 2 * np.pi * f * t; return filt(np.sin(ph + .5 * np.sin(ph) * np.exp(-t / .05)) + .35 * np.sin(2 * ph) * np.exp(-t / .12), 900) * decay(d, .20, .004) + filt(white(d), [300, 1600], 'band') * decay(d, .008) * .25
def accord(fs, d):
    """An accordion chord: each note on three reeds that do not quite agree."""
    t = T(d); x = 0
    for f in fs:
        for k, a in ((.9935, .8), (1, 1), (1.0068, .8)): p = f * k * t; x = x + a * (2 * (p % 1) - 1)
    return filt(filt(x, 2600), 180, 'high') * adsr(d, .02, min(.06, d * .4)) / (3 * len(fs)) * 1.3
def fsnap(): d = .16; return (filt(white(d), [1500, 3400], 'band') * decay(d, .010) * 2 + filt(white(d), [900, 2200], 'band') * decay(d, .03) * .5)
def brushk(d=.18): return filt(white(d), [2400, 8000], 'band') * adsr(d, .03, .12, 1.5) * .5
def cluster(root=55.0, d=1.6):
    """Low piano strings all at once: something is wrong."""
    return reverb(sum(string(root * m, d, .7, .996, i) for i, m in enumerate((1, 1.06, 1.5, 2.0, 2.12))) * .5, 1.6, .5, 3500, .35)
def splat(d=.30): return filt(white(d), [250, 1900], 'band') * decay(d, .05, .006) * 1.2 + sweep(260, 90, d) * decay(d, .05) * .6     # ink on paper
def swish(d=.22): return filt(white(d), [900, 4200], 'band') * np.sin(np.pi * T(d) / d) ** 2                                         # a panel slides
def seq(M, t0, t1, notes_, beat, voice, g, pan=0, ring=.92, off=0):
    """notes_: (frequency or None, beats), round and round from t0 to t1."""
    t, i = t0, off
    while t < t1 - .04:
        f, b = notes_[i % len(notes_)]
        if f: M.add(voice(f, max(.08, min(b * beat * ring, t1 - t + .1))), t, g, pan)
        t += b * beat; i += 1
    return i
N = {n + str(o): 440 * 2 ** ((i - 9) / 12 + o - 4) for o in range(1, 8) for i, n in enumerate(('C', 'Cs', 'D', 'Ds', 'E', 'F', 'Fs', 'G', 'Gs', 'A', 'As', 'B'))}
def notes(s): return [(None if w.split(':')[0] == '-' else tuple(N[q] for q in w.split(':')[0].split('+')) if '+' in w else N[w.split(':')[0]], float(w.split(':')[1]) if ':' in w else 1) for w in s.split()]
