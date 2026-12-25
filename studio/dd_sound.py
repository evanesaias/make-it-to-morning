"""Shared by the soundtracks of Dusty Disasters: the room of the narrator and a few paper and theater sounds. Every story brings its own tune."""
import sound, sound_more
from sound_more import *
sound.ROOM['narrator'] = (.30, .05, 5200, .035)
def paper(d=.22, g=1.0): return filt(white(d), [1400, 7200], 'band') * (.35 + .65 * np.abs(np.sin(np.pi * 11 * T(d)))) * adsr(d, .02, d * .6, 1.5) * g          # a sheet is pushed in
def snip(): return np.concatenate([filt(white(.05), [2600, 9000], 'band') * adsr(.05, .004, .03), np.zeros(int(.03 * SR)), click(3400) * .7])
def tap(f=300): return knock(f, .10)                                    # cardboard set down on wood
def pizz(f, d=.45): y = string(f, max(.5, d), .40, .985); return filt(y, 3200) * 1.2
def bassoon(f, d): t = T(d); ph = 2 * np.pi * np.cumsum(f * (1 + .004 * np.sin(2 * np.pi * 5 * t))) / SR; x = sum(np.sin(ph * k) * a for k, a in ((1, .5), (2, 1), (3, .8), (4, .35), (5, .22), (6, .10))); return filt(np.tanh(x * .8), 1500) * adsr(d, .025, .07) * .6
def harps(f, d=.8): return (filt(string(f, d, .9, .994), 5200) + .5 * filt(string(f * 2, d, .9, .992), 6000)) * .8      # a small harpsichord
def seq(M, t0, t1, notes, beat, voice, g, pan=0, ring=1.0, off=0):
    """notes: (frequency or None, beats), round and round from t0 to t1."""
    t, i = t0, off
    while t < t1 - .04:
        f, b = notes[i % len(notes)]
        if f: M.add(voice(f, max(.08, b * beat * ring)), t, g, pan)
        t += b * beat; i += 1
    return i
N = {n + str(o): 440 * 2 ** ((i - 9) / 12 + o - 4) for o in range(1, 8) for i, n in enumerate(('C', 'Cs', 'D', 'Ds', 'E', 'F', 'Fs', 'G', 'Gs', 'A', 'As', 'B'))}
def notes(s): return [(None if w.split(':')[0] == '-' else N[w.split(':')[0]], float(w.split(':')[1]) if ':' in w else 1) for w in s.split()]
