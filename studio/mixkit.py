"""What every sound script of a Short needs, in one place (until Night 39 each audio_epNN.py had its own copy of it).
    from mixkit import Kit
    import ep40 as E
    K = Kit(E); X, M, B, at = K.X, K.M, K.B, K.at      # effects, music, beds, and where each shot starts and ends
    X.add(sound, second, loudness, pan)                 # everything is brought to peak 1 first, so the number is the loudness: .05 to .15 small things, .3 to .5 hits
    K.song(tune, from, to, db)                          # music by decibels in the finished mix: -33 under talk, -29 when it may be heard, -26 for the big moments
    K.bed(noise, {'s_look': .08})                       # one long sound, with a loudness for each shot
    K.finish('ep40')                                    # clears the words, prints the levels, writes audio/ep40/mix_raw.wav
Before Kit(E): EFFECT['who'] = a filter for one voice, ROOM['who'], GAIN['who'] (all in sound.py)."""
from sound_more import *
from sound_fjord import strings
class PeakMix(Mix):
    """Everything is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, t, g, pan)
def two(x): x = np.asarray(x); return np.stack([x, x], 1) if x.ndim == 1 else x
def unit(x): return x / (np.abs(x).max() + 1e-9)
def cut(x, d, f=.03):
    """The first d seconds of it, with a short way out."""
    y = np.asarray(x, np.float64)[:int(d * SR)].copy(); m = max(1, min(len(y), int(f * SR))); w = np.linspace(1, 0, m); y[-m:] *= w[:, None] if y.ndim == 2 else w; return y
def at_pitch(x, k):
    """The same sound k times as high (and as short)."""
    x = np.asarray(x, np.float64); n = int(len(x) / k); q = np.linspace(0, len(x) - 1, n); return np.interp(q, np.arange(len(x)), x) if x.ndim == 1 else np.stack([np.interp(q, np.arange(len(x)), x[:, i]) for i in (0, 1)], 1)
class Kit:
    def __init__(s, E):
        s.E, s.TOT = E, E.TOTAL; s.n = int(s.TOT * SR); s.V, s.M, s.X, s.B = Mix(s.TOT), PeakMix(s.TOT), PeakMix(s.TOT), Mix(s.TOT); s.at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; s.vox = put_voices(E, s.V)
    def level(s, x, db, d): r = np.sqrt((x[:max(1, int(d * SR))] ** 2).mean()) + 1e-9; return 10 ** (db / 20) / .62 / r
    def song(s, x, t0, t1, db=-30.0, fade=.25, cut=False, to=None):
        """Music from t0 to t1, db loud on average in the finished mix. cut: it stops dead."""
        m = int((t1 - t0 + (0 if cut else fade)) * SR); y = np.asarray(x, np.float64)[:m].copy(); f = max(1, min(len(y), int((.015 if cut else fade) * SR))); w = np.linspace(1, 0, f); y[-f:] *= w[:, None] if y.ndim == 2 else w; Mix.add(to or s.M, y, t0, s.level(y, db + 2.0, t1 - t0))
    def chord(s, ch, t0, d, db=-30.0, seed=1, bright=.9, **k): y = strings(ch, d, seed, bright, **k); Mix.add(s.M, y, t0, s.level(y, db + 2.0, d))
    def bed(s, x, levels, default=0.0, ramp=None):
        """A long sound under the shots. ramp: (start, end), it is only there between these two seconds."""
        y = unit(two(x))[:s.n]; y = np.pad(y, ((0, s.n - len(y)), (0, 0))); e = by_shot(s.E, levels, default)
        if ramp: t = np.arange(s.n) / SR; e = e * np.clip((t - ramp[0]) / .08, 0, 1) * np.clip((ramp[1] - t) / .08, 0, 1)
        s.B.b += y * e[:, None]
    def dip(s, a, b, g=.22):
        """Everything but the voices steps back between two seconds."""
        t = np.arange(s.n) / SR; k = 1 - (1 - g) * np.clip(np.minimum((t - a) / .05, (b - t) / .06), 0, 1); [q.b.__imul__(k[:, None]) for q in (s.X, s.M, s.B)]
    def dipword(s, l, i, g=.22): s.dip(l.words[i][1] - .06, l.words[i][2] + .05, g)
    def finish(s, ep, more=None, dips=()):
        """more: {line: dB} how far a line has to stand above everything else (10.5 if nothing is said). dips: (line, word, how far down), for words that are heard wrong."""
        for q in (s.X, s.M, s.B): q.b[-int(.008 * SR):] *= np.linspace(1, 0, int(.008 * SR))[:, None]
        clear_words(s.E, s.V, s.M, s.X, s.B, more={k: 10.5 for k, _, _ in s.E.PLAN} | (more or {})); [s.dipword(l, i, g) for l, i, g in dips]; shot_levels(s.E, s.V, s.M, s.X, s.B); mixdown(s.E, ep, s.V, s.M, s.X, s.B)
