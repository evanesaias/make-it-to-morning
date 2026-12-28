"""Listen with a speech recognizer and print what a viewer would hear, next to the script.
python3 hear.py ep02                              the recorded voice lines alone
python3 hear.py ep02 "out/Night 2 - X.mp4"        the finished file, line by line, with music and effects on top
python3 hear.py ep02 audio/ep02/mix_raw.wav a1 b2  only these lines"""
import sys, os, json, importlib, subprocess, numpy as np, soundfile as sf
D = '/home/claude/models/whisper'; U = 'https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2'
try: import sherpa_onnx
except ImportError: subprocess.run(['pip', 'install', '--break-system-packages', '--root-user-action=ignore', '-q', 'sherpa-onnx'], check=True); import sherpa_onnx
if not os.path.exists(f'{D}/base.en-tokens.txt'): os.makedirs(D, exist_ok=True); subprocess.run(f'curl -sSL --fail "{U}" | tar xj --strip-components=1 -C {D}', shell=True, check=True)
from scipy.signal import resample_poly
R = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f'{D}/base.en-encoder.onnx', decoder=f'{D}/base.en-decoder.onnx', tokens=f'{D}/base.en-tokens.txt', num_threads=2)
def hear(x, sr):
    g = np.gcd(sr, 16000); x = resample_poly(x, 16000 // g, sr // g) if sr != 16000 else x; s = R.create_stream(); s.accept_waveform(16000, x.astype(np.float32)); R.decode_stream(s); return s.result.text.strip()
def show(key, words, x, sr): print(f"{key:7s} script: {' '.join(w[0] for w in words)}\n{'':8s}heard:  {hear(x, sr)}")
if __name__ == '__main__':
    ep, src, only = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None), set(sys.argv[3:]); sys.argv = ['x']
    if src:
        x = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', src, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
        for o in [o for o in importlib.import_module(ep).L.values() if not only or o.key in only]: show(o.key, o.words, x[max(0, int((o.t0 - .15) * 16000)):int((o.t1 + .2) * 16000)], 16000)
    else:
        for r in json.load(open(f'audio/{ep}/lines.json')): x, sr = sf.read(f"audio/{ep}/{r['key']}.wav"); show(r['key'], r['words'], np.pad(x, int(.2 * sr)), sr)
