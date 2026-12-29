"""Which sound hides a word? Plays a line to the speech recognizer with every layer of the mix alone under it, and then with the music turned down under one word.
python3 whocovers.py L9 h2        the line with the music only, the effects only, the room only, and with all of them
python3 whocovers.py L9 h2 4      the same, and then the music 6, 9 and 12 dB lower under word 4 (count from 0)
If the word stays wrong although the music is 12 dB lower, it is the word: record another take (`takes` below), not another mix.
python3 whocovers.py L9 takes narrator "Every kid in this town knows that" ɹˈaɪm. ɹˈaɪːm.      the same beginning with several ways to say the last word (IPA), at four speeds, each one heard back"""
import sys, importlib, numpy as np
from scipy.signal import resample_poly
def heard(y, sr): import hear; return hear.hear(np.pad(resample_poly(np.asarray(y, np.float64), 16000, sr), 2400).astype(np.float32) * .5, 16000)
def layers(ep, keys):
    A = importlib.import_module(f'audio_{ep}'); E = importlib.import_module(ep); SR = A.SR; mu = getattr(A, 'MUSIC', .80); S = {n: np.asarray(getattr(getattr(A, n), 'b', getattr(A, n)), np.float64) for n in 'VMXB'}; S = {n: q.mean(1) if q.ndim == 2 else q for n, q in S.items()}; key, word = keys[0], (int(keys[1]) if len(keys) > 1 else None); o = E.L[key]; a, b = max(0, int((o.t0 - .15) * SR)), int((o.t1 + .2) * SR); s = {n: q[a:b] for n, q in S.items()}; s['M'] = s['M'] * mu
    print('script       ', ' '.join(w[0] for w in o.words))
    for n, L_ in (('voice alone', ''), ('with music', 'M'), ('with effects', 'X'), ('with the room', 'B'), ('everything', 'MXB')): print(f'{n:14s}', heard(s['V'] + sum((s[q] for q in L_), 0 * s['V']), SR), flush=True)
    if word is not None:
        t = a / SR + np.arange(b - a) / SR; _, w0, w1 = o.words[word]; print('word', word, o.words[word][0])
        for d in (-6, -9, -12): g = 10 ** (np.interp(t, (w0 - .14, w0 - .06, w1 + .04, w1 + .20), (0, d, d, 0)) / 20); print(f'music {d:4d} dB  ', heard(s['V'] + s['M'] * g + s['X'] + s['B'], SR), flush=True)
def takes(ep, who, head, ways):
    from kokoro_onnx import Kokoro
    k = Kokoro('/home/claude/models/kokoro/kokoro-v1.0.onnx', '/home/claude/models/kokoro/voices-v1.0.bin'); v, sp, _ = importlib.import_module(f'script_{ep}').CAST[who]; st = sum(k.get_voice_style(q) for q in v.split('+')) / len(v.split('+')); h = k.tokenizer.phonemize(head, 'en-us').strip()
    for d in (-.08, -.04, 0, .04):
        for w in ways: x, sr = k.create(h + ' ' + w, voice=st, speed=sp + d, lang='en-us', is_phonemes=True); i = np.where(np.abs(x) > .006)[0]; x = x[max(0, i[0] - 400):i[-1] + 1600]; print(f'speed {sp + d:.2f}  {w:10s} {len(x) / sr:.2f} s  {heard(x, sr)}', flush=True)
if __name__ == '__main__':
    ep, rest = sys.argv[1], sys.argv[2:]; sys.argv = ['x']; takes(ep, rest[1], rest[2], rest[3:]) if rest[0] == 'takes' else layers(ep, rest)
