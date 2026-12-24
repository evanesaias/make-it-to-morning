"""python3 hearat.py ep16 audio/ep16/mix_raw.wav 58.3 59.5 59.4 60.4: what a speech recognizer hears in these stretches (pairs of start and end). For sounds that must not be mistaken for a word: on Dec 24 it heard our sneeze as a curse."""
import sys, subprocess, numpy as np
src, t = sys.argv[2], [float(q) for q in sys.argv[3:]]; sys.argv = ['x', sys.argv[1], src]
import sherpa_onnx
D = '/home/claude/models/whisper'; R = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f'{D}/base.en-encoder.onnx', decoder=f'{D}/base.en-decoder.onnx', tokens=f'{D}/base.en-tokens.txt', num_threads=2)
x = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', src, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
for a, b in zip(t[::2], t[1::2]): s = R.create_stream(); s.accept_waveform(16000, np.concatenate([np.zeros(3200, np.float32), x[int(a * 16000):int(b * 16000)], np.zeros(4800, np.float32)])); R.decode_stream(s); print(f'{a:.2f}-{b:.2f}', s.result.text.strip())
