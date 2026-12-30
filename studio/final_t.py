"""The voice often leaves the last T of a line out: over music "she gets the night" was heard as "she gets the knife". This puts a real T there, spoken by the same voice; the length of the file and every word time stay as they are.
python3 final_t.py L8 m4            the T goes to the end of the line
python3 final_t.py L8 m4 2.915 .75  ... to this second, this loud. Then mix again and listen: python3 hear.py L8 audio/L8/mix_raw.wav m4
python3 final_t.py L12 a4 5.52 1.2 K   a K in the middle of a line, in the pause after a word ("You knock." was heard as "You know."); nothing after it is cut off"""
import importlib, json, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SAY = {'T': 'ænd ʃiː ɡˈɛts ðə nˈaɪt tˈuː.', 'K': 'ænd ʃiː ɡˈɛts ðə blˈɑːk kˈiː.'}
def burst(voice='am_michael', speed=1.10, cons='T'):
    """The T out of "the night too": the quiet moment before it, the pop and the breath, without the vowel after it."""
    from kokoro_onnx import Kokoro
    k = Kokoro('/home/claude/models/kokoro/kokoro-v1.0.onnx', '/home/claude/models/kokoro/voices-v1.0.bin'); style = sum(k.get_voice_style(v) for v in voice.split('+')) / len(voice.split('+')); a, sr = k.create(SAY[cons], voice=style, speed=speed, lang='en-us', is_phonemes=True); a = a / np.abs(a).max() * .9
    hi = sosfilt(butter(4, 3000, 'high', fs=sr, output='sos'), a); m = int(.005 * sr); e = np.array([np.sqrt((hi[i:i + m] ** 2).mean()) for i in range(0, len(hi) - m, m)]); j = int(len(e) * .55) + int(np.argmax(e[int(len(e) * .55):])); i = j
    while i > 0 and e[i] > 2e-3: i -= 1
    b = a[i * m:(j + 10) * m].copy(); f = int(.018 * sr); b[-f:] *= np.linspace(1, 0, f) ** 1.5; return b, sr
if __name__ == '__main__':
    ep, key = sys.argv[1:3]; f = f'audio/{ep}/{key}.wav'; x, sr = sf.read(f); r = next(r for r in json.load(open(f'audio/{ep}/lines.json')) if r['key'] == key); cast = {'narrator': ('am_michael', 1.10, 1.0), **getattr(importlib.import_module(f'script_{ep}'), 'CAST', {})}; cons = sys.argv[5] if len(sys.argv) > 5 else 'T'; b, _ = burst(*cast[r['who']][:2], cons)
    at = float(sys.argv[3]) if len(sys.argv) > 3 else len(x) / sr - len(b) / sr - .015; g = float(sys.argv[4]) if len(sys.argv) > 4 else .75; j, c = int(at * sr), int(.03 * sr); mid = len(sys.argv) > 5
    if not mid: x[j - c:j] *= np.linspace(1, 0, c); x[j:] = 0
    b = b[:len(x) - j]; x[j:j + len(b)] += b * g; sf.write(f, x.astype(np.float32), sr); print(f'{key}: a {cons} at {at:.3f} s of {len(x) / sr:.3f}, {len(b) / sr * 1000:.0f} ms')
