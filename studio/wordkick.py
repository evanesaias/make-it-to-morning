"""A last consonant in the MIDDLE of a line gets lost ("with a light" is heard as "with a lie"). endkick.py helps at the end of a line; this helps at any word.
1. Give the word a doubled last sound in the script, for example SAYS = {'light': ('lˈaɪtt', 'L AY T')}, and record the line again: python3 voice.py ep49 light. Now there is a small burst of its own after the word.
2. python3 wordkick.py ep49 light 14          line, and which word (counted from 0): the burst gets 7 times louder, the gap in front of it gets shorter, and all word times behind it move along
   python3 wordkick.py ep49 light 14 5        another strength
It keeps the recording as audio/ep49/light.raw.wav and lines.raw.json and starts from them again the next time. After voice.py has recorded the line anew, delete the two. The line gets shorter by the piece that is cut out, so draw the pictures again. Then hear.py."""
import sys, os, json, shutil, numpy as np, soundfile as sf
if __name__ == '__main__':
    ep, key, i = sys.argv[1], sys.argv[2], int(sys.argv[3]); g = float(sys.argv[4]) if len(sys.argv) > 4 else 7.0; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio', ep); f = os.path.join(D, key); J = os.path.join(D, 'lines')
    if not os.path.exists(f + '.raw.wav'): shutil.copy(f + '.wav', f + '.raw.wav'); shutil.copy(J + '.json', J + '.raw.json')
    x, sr = sf.read(f + '.raw.wav'); old = next(r for r in json.load(open(J + '.raw.json')) if r['key'] == key); W = old['words']; a, b = W[i][1], W[i][2] + .10; b = min(b, W[i + 1][1]) if i + 1 < len(W) else b; n = int(.005 * sr); o = int(a * sr); e = np.array([np.sqrt((x[k:k + n] ** 2).mean()) for k in range(o, int(b * sr) - n, n)]); top = e.max()
    quiet = e < .02 * top; j = len(e) - 1; J_ = [k for k in range(2, len(e)) if e[k] > .025 * top and quiet[max(0, k - 6):k].all()]      # it was silent for .03 s, and now there is something
    if not J_: sys.exit('no burst of its own found after the vowel: double the last sound in SAYS first')
    k = J_[-1]; k0 = k - 1
    while k0 > 0 and quiet[k0 - 1]: k0 -= 1
    k1 = k
    while k1 < len(e) and e[k1] > .004 * top: k1 += 1
    p, q, m = o + k * n - int(.002 * sr), o + k1 * n, int(.004 * sr); y = np.ones(len(x)); y[p:q] = g; y[p - m:p] = np.linspace(1, g, m); y[q:q + m] = np.linspace(g, 1, len(y[q:q + m])); z = np.clip(x * y, -.9, .9); c1 = p - m - int(.012 * sr); c0 = min(c1, o + k0 * n + int(.010 * sr)); d = (c1 - c0) / sr; z = np.concatenate([z[:c0], z[c1:]]); sf.write(f + '.wav', z, sr); R = json.load(open(J + '.json')); r = next(r for r in R if r['key'] == key); cut = c0 / sr
    r['words'] = [[w, round(s - d * (s > cut), 3), round(t - d * (t > cut), 3)] for w, s, t in W]; r['dur'] = round(old['dur'] - d, 4); json.dump(R, open(J + '.json', 'w')); print(f'{W[i][0]!r}: burst at {p / sr:.3f} s, {g} times louder, {d * 1000:.0f} ms of the gap taken out, the line is {r["dur"]} s long now')
