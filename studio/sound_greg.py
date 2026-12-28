"""Sounds for Bad Idea Greg that other videos can use again (from GG09 and GG11 on)."""
from sound_more import *
import os
_VOW = {}
def _vowel(voice, ph, sec=.9):
    """The middle of a long vowel in one of the free voices, taken apart by pyworld."""
    if (voice, ph) not in _VOW:
        try: import pyworld as pw
        except ImportError: import subprocess, sys; subprocess.run([sys.executable, '-m', 'pip', 'install', '--break-system-packages', '--root-user-action=ignore', '-q', 'pyworld'], check=True); import pyworld as pw
        from kokoro_onnx import Kokoro
        k = Kokoro('/home/claude/models/kokoro/kokoro-v1.0.onnx', '/home/claude/models/kokoro/voices-v1.0.bin'); x, sr = k.create(ph, voice=voice, speed=.6, is_phonemes=True); x = x.astype(np.float64); f0, t = pw.harvest(x, sr, f0_floor=70, f0_ceil=600); sp, ap = pw.cheaptrick(x, f0, t, sr), pw.d4c(x, f0, t, sr); e = sp.sum(1) * (f0 > 0); i = int(np.argmax(np.convolve(e, np.ones(9), 'same'))); _VOW[(voice, ph)] = (sp[max(0, i - 6):i + 7], ap[max(0, i - 6):i + 7], sr)
    return _VOW[(voice, ph)]
def scream(d=1.0, f0=576.0, f1=960.0, voice='am_fenrir', ph='ˈaɪiː', vib=.008, rough=.7, seed=1, fall=.12):
    """Somebody screams for d seconds: the pitch jumps up, holds and shakes, and drops at the end."""
    sp, ap, sr = _vowel(voice, ph); import pyworld as pw; r = np.random.default_rng(seed); n = int(d / .005); u = np.arange(n) * .005; up = 1 - np.exp(-u / .06); f = f0 + (f1 - f0) * up; f = f * (1 + vib * np.sin(2 * np.pi * 7.5 * u) + .012 * r.normal(0, 1, n)); w = np.clip((d - u) / fall, 0, 1); f = f * (.72 + .28 * w)
    ix = (6 + 5.9 * np.sin(np.linspace(0, d * 9, n))).astype(int) % len(sp); y = pw.synthesize(f.astype(np.float64), sp[ix].copy(order='C'), np.clip(ap[ix] + rough * .5, 0, 1).copy(order='C'), sr, 5.0); y = y[:int(d * sr)]; m = np.arange(len(y)) / sr; y = y * np.clip(m / .015, 0, 1) * np.clip((d - m) / fall, 0, 1) ** .7
    y = resample_poly(y, SR, sr); y = y / np.abs(y).max(); y = y + .5 * filt(y, 1800, 'high'); y = np.tanh(y * 2.6 * (1 + rough * np.sin(2 * np.pi * 63 * np.arange(len(y)) / SR))); z = reverb(y, .8, .18, 5200, .05, 7); z = z.mean(1) if z.ndim > 1 else z; return z / np.abs(z).max()
def pa(x):
    """A store loudspeaker: narrow, a little torn, and the hall answers."""
    y = filt(x, [300, 4200], 'band') + .30 * filt(x, [1500, 3800], 'band'); y = np.tanh(y / (np.abs(y).max() + 1e-6) * 2.4); r = reverb(y, 1.1, .30, 3400, .06, 9); r = r.mean(1) if r.ndim > 1 else r; z = np.zeros(max(len(y), len(r))); z[:len(r)] += r; z[:len(y)] += .35 * y; return z[:len(x)]
def bingbong(a=659.3, b=523.3, gap=.26):
    x = np.zeros(int(1.5 * SR)); [x.__setitem__(slice(int(t * SR), int(t * SR) + len(q)), x[int(t * SR):int(t * SR) + len(q)] + q) for t, f in ((0, a), (gap, b)) for q in [sum(g * tone(f * m, 1.1) * decay(1.1, .34 / m) for m, g in ((1, 1), (2, .3), (3, .10)))]]; return x / np.abs(x).max()
def scanbeep(f=1980, d=.13): return np.tanh(tone(f, d, (1, .15, .2)) * 1.6) * adsr(d, .003, .02)
def machine(x): y = filt(x, [220, 6500], 'band') + .22 * np.roll(x, int(.011 * SR)); y = np.tanh(y / (np.abs(y).max() + 1e-6) * 1.8); return y
def pitter(d, rate=22, seed=1, f=2600):
    """Many very small feet."""
    r = np.random.default_rng(seed); x = np.zeros((int((d + .1) * SR), 2))
    for _ in range(int(d * rate)): q = filt(r.normal(0, 1, int(.018 * SR)), [f * r.uniform(.6, 1.3), min(15000, f * 2.4)], 'band') * decay(.018, .005); i = int(r.uniform(0, d) * SR); p = r.uniform(0, 1); g = r.uniform(.3, 1); x[i:i + len(q), 0] += q * g * p; x[i:i + len(q), 1] += q * g * (1 - p)
    return x / np.abs(x).max()
def theremin(f, d): t = np.arange(int(d * SR)) / SR; g = f * (1 + .012 * np.sin(2 * np.pi * 6.2 * t) * np.clip(t / .12, 0, 1)); ph = 2 * np.pi * np.cumsum(g) / SR; return (np.sin(ph) + .25 * np.sin(2 * ph) + .08 * np.sin(3 * ph)) * np.clip(t / .03, 0, 1) * np.clip((d - t) / .06, 0, 1) / 1.3
