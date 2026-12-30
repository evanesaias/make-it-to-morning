"""A last t with too much breath in it is heard as "ts" ("Turn off the lights"). This shortens the breath: python3 softt.py L12 g0 g4 (right after voice.py; the length of the file and the word times stay). New with L12."""
import sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
def soft(x, sr, keep=.022, tau=.012, look=.40):
    n = int(.005 * sr); hi = sosfilt(butter(4, 3500, 'high', fs=sr, output='sos'), x); a = len(x) - int(look * sr); r = [np.sqrt((hi[i:i + n] ** 2).mean()) for i in range(a, len(x) - n, n)]; m = max(r); j = next(i for i, v in enumerate(r) if v > .5 * m)
    s = a + j * n + int(keep * sr); e = np.ones(len(x)); t = np.arange(len(x) - s) / sr; e[s:] = np.exp(-t / tau); return x * e, (s - int(keep * sr)) / sr
if __name__ == '__main__':
    ep = sys.argv[1]
    for k in sys.argv[2:]: f = f'audio/{ep}/{k}.wav'; x, sr = sf.read(f); y, at = soft(x, sr); sf.write(f, y.astype(np.float32), sr); print(k, f'breath from {at:.2f} s of {len(x) / sr:.2f}')
