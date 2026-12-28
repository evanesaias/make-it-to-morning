"""Which way of saying it is understood? Speaks one line in many ways and prints what a speech recognizer hears, so a word that is heard wrong is fixed in one go.
python3 trysay.py am_michael 1.0 "It's your mitten." "That's your mitten." -s .9 1 1.1 -l en-us
The first number is the pitch (the third number of CAST). -s: the speeds to try."""
import sys, numpy as np
a = sys.argv[1:]; sys.argv = ['x', 'ep01']; S = [1.0]; L = 'en-us'
if '-l' in a: i = a.index('-l'); L = a[i + 1]; del a[i:i + 2]
if '-s' in a: i = a.index('-s'); S = [float(v) for v in a[i + 1:]]; del a[i:]
voice, pitch, texts = a[0], float(a[1]), a[2:]
from kokoro_onnx import Kokoro
from scipy.signal import resample_poly
import hear as H
k = Kokoro('/home/claude/models/kokoro/kokoro-v1.0.onnx', '/home/claude/models/kokoro/voices-v1.0.bin')
for t in texts:
    for s in S:
        x, sr = k.create(t, voice=voice, speed=s, lang=L); x = resample_poly(x, 100, int(100 * pitch)) if pitch != 1 else x; print(f'{t!r:34} speed {s:<5} {len(x) / sr:.2f} s   heard: {H.hear(np.pad(x, int(.2 * sr)), sr)}')
