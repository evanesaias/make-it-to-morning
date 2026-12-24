"""Ask a sound tagger (CED, 527 AudioSet classes) what a sound effect sounds like to somebody who does not know the script.
python3 whatis.py mix ep15 32.2 34.8 65.3 67.0        what is heard in these stretches of the mix (pairs of start and end)
python3 whatis.py file "out/Night 15 - The Echo.mp4" 0 1.2
python3 whatis.py kit "snore(1.0)" "peawhistle()"     single sounds from sound_more.py
In Python: from whatis import whatis; whatis(samples) -> [(label, probability), ...]. A sound alone in silence scores far lower than in life: compare variants with each other rather than with 1."""
import sys, os, subprocess, numpy as np
D = '/home/claude/models/tagger/x'; U = 'https://github.com/k2-fsa/sherpa-onnx/releases/download/audio-tagging-models/sherpa-onnx-ced-base-audio-tagging-2024-04-19.tar.bz2'
try: import sherpa_onnx
except ImportError: subprocess.run(['pip', 'install', '--break-system-packages', '--root-user-action=ignore', '-q', 'sherpa-onnx'], check=True); import sherpa_onnx
if not os.path.exists(f'{D}/model.int8.onnx'): os.makedirs(D, exist_ok=True); subprocess.run(f'curl -sSL --fail "{U}" | tar xj --strip-components=1 -C {D}; rm -f {D}/model.onnx', shell=True, check=True)
from scipy.signal import resample_poly
_T = sherpa_onnx.AudioTagging(sherpa_onnx.AudioTaggingConfig(model=sherpa_onnx.AudioTaggingModelConfig(ced=f'{D}/model.int8.onnx', num_threads=2), labels=f'{D}/class_labels_indices.csv', top_k=527))
def whatis(x, sr=48000, top=6, want=None):
    """The best labels, or with want=('Laughter', 'Giggle') only the scores of those."""
    x = np.asarray(x, float); x = x.mean(1) if x.ndim == 2 else x; x = resample_poly(x, 16000 // np.gcd(sr, 16000), sr // np.gcd(sr, 16000)); x = x / (np.abs(x).max() + 1e-9) * .6; x = np.pad(x, (1600, max(1600, 17600 - len(x)))); s = _T.create_stream(); s.accept_waveform(16000, x.astype(np.float32)); r = _T.compute(s)
    return {w: round(max([e.prob for e in r if e.name == w] + [0]), 3) for w in want} if want else [(e.name, round(e.prob, 2)) for e in r[:top]]
if __name__ == '__main__':
    m, a = sys.argv[1], sys.argv[2:]; say = lambda n, r: print(f'{n:34s}', ', '.join(f'{l} {p:.2f}' for l, p in r))
    if m == 'kit':
        import sound_more as K
        [say(q, whatis(eval(q, vars(K)))) for q in a]
    else:
        src = f'audio/{a[0]}/mix_raw.wav' if m == 'mix' else a[0]; x = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', src, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32); t = [float(q) for q in a[1:]]
        [say(f'{p:.2f}-{q:.2f}', whatis(x[int(p * 48000):int(q * 48000)])) for p, q in zip(t[::2], t[1::2])]
