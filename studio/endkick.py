"""The last sound of a line gets lost in the mix ("sink" is heard as "sing", "tent" as "ten")? This makes the little burst at the very end louder and the hum in front of it softer, in the recording itself.
python3 endkick.py ep41 sun          2.6 times louder; a second run starts from the untouched recording again (kept as audio/ep41/sun.raw.wav)
python3 endkick.py ep41 sun 3.5      another strength. Then run audio_epNN.py and hear.py again. After voice.py has recorded the line anew, delete the .raw.wav."""
import sys, os, shutil, numpy as np, soundfile as sf
def kick(x, sr, g=2.6):
    n = int(.01 * sr); e = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(0, len(x) - n, n)]); k = max(0, len(e) - 38); q = e[k:]; J = [j for j in range(2, len(q) - 2) if q[j] > 1.9 * min(q[max(0, j - 3):j]) and q[j] > .12 * e.max()]      # places where it jumps up again near the end
    if not J: return x, None
    j = J[-1]; a = (k + j) * n - int(.003 * sr); y = np.ones(len(x)); y[a:] = g; r = int(.004 * sr); y[a - r:a] = np.linspace(1, g, r); h = max(0, a - r - int(.07 * sr)); y[h:a - r] = np.linspace(1, .55, a - r - h); return np.clip(x * y, -.95, .95), a / sr
if __name__ == '__main__':
    ep, key = sys.argv[1:3]; g = float(sys.argv[3]) if len(sys.argv) > 3 else 2.6; f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio', ep, key); shutil.copy(f + '.wav', f + '.raw.wav') if not os.path.exists(f + '.raw.wav') else None; x, sr = sf.read(f + '.raw.wav'); y, t = kick(x, sr, g); print('no burst found, nothing changed' if t is None else f'burst at {t:.3f} s, {g} times louder'); sf.write(f + '.wav', y, sr) if t is not None else None
