"""python3 liam_voice.py gg121 a.mp3 b.mp3 : vidIQ's voice "Liam" instead of Kokoro. The mp3 files hold all lines of the script in order; starts.json next to them (list of [start, duration] over all files, per file).
Cuts the lines, times every word, then: H fast and high, D slow and very deep, W a whisper."""
import sys, json, re, os, subprocess, importlib, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from pocketsphinx import Decoder, Config, get_model_path
ep = sys.argv[1]; S_ = importlib.import_module(f'script_{ep}'); SR = 24000; out = f'audio/{ep}'; os.makedirs(out, exist_ok=True); mp = get_model_path() + '/en-us'
FX = {'narrator': (1.13, 1.45), 'deep': (.79, 1.10), 'whisper': (1.0, 1.14), 'greg': (1.03, 1.18)}     # pitch, speed on top
parts = json.load(open(f'{out}/starts.json')); src = []
for f, P in zip(sys.argv[2:], parts):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32); src += [x[int(a * SR):int((a + d) * SR)] for a, d in P]
clean = lambda w: re.sub(r"[^a-z']", '', w.lower())
def parse(t): return [(m[1], m[2]) if m[1] is not None else (m[3], m[3]) for m in re.finditer(r'\{([^|]*)\|([^}]*)\}|(\S+)', re.sub(r'\[[\d.]+\]\s*', '', t))]
def trim(x, th=.010): n = 240; e = np.convolve(np.abs(x), np.ones(n) / n, 'same'); i = np.where(e > th)[0]; return x[max(0, i[0] - 300):i[-1] + 1300]
def squeeze(x, most=.13, th=.012):
    """Pauses inside a line become short."""
    n = 240; e = np.convolve(np.abs(x), np.ones(n) / n, 'same') > th; keep = np.ones(len(x), bool); i = 0
    while i < len(x):
        if not e[i]:
            j = i
            while j < len(x) and not e[j]: j += 1
            if j - i > most * SR and j < len(x): keep[i + int(most * SR * .5):j - int(most * SR * .5)] = False
            i = j
        else: i += 1
    return x[keep]
def fx(x, p, v):
    sf.write('/tmp/_a.wav', x, SR); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/_a.wav', '-af', f'asetrate={int(SR * p)},aresample={SR},atempo={max(.5, v / p):.4f}', '-ar', str(SR), '/tmp/_b.wav'], check=True); y, _ = sf.read('/tmp/_b.wav'); return y.astype(np.float32)
rows = []; MINE = [q for q in S_.LINES if q[1] in FX]; old = {r['key']: r for r in json.load(open(f'{out}/lines.json'))} if len(MINE) < len(S_.LINES) else {}   # side characters keep Kokoro: run voice.py first
assert len(src) == len(MINE), (len(src), len(MINE))
for (key, who, txt), x in zip(MINE, src):
    x = squeeze(trim(x)) if who != 'whisper' else trim(x, .004); x = x / np.abs(x).max() * .9; toks = parse(txt); both = [(clean(w), i) for i, (_, s) in enumerate(toks) for w in s.split()]; words = [w for w, _ in both]; pcm = (resample_poly(x, 2, 3) * 32767).clip(-32767, 32767).astype(np.int16)
    d = Decoder(Config(hmm=mp + '/en-us', dict=mp + '/cmudict-en-us.dict', lm=None, loglevel='FATAL')); [d.add_word(w, S_.SAYS[w][1], True) for w in set(words) if w in S_.SAYS and d.lookup_word(w) is None]; miss = [w for w in words if d.lookup_word(w) is None]; segs = []
    if not miss: d.set_align_text(' '.join(words)); d.start_utt(); d.process_raw(pcm.tobytes(), full_utt=True); d.end_utt(); segs = [(s.start_frame / 100, (s.end_frame + 1) / 100) for s in (d.seg() or []) if s.word[0] not in '<[(']
    ok = len(segs) == len(words)
    if not ok: q = np.cumsum([len(w) + 1.5 for w in words]); q = q / q[-1] * len(x) / SR; segs = [(q[i - 1] if i else 0, q[i]) for i in range(len(words))]
    y = fx(x, *FX[who]); k = len(y) / len(x); y = y / np.abs(y).max() * .9; sf.write(f'{out}/{key}.wav', y, SR); sp = []
    for i, (disp, _) in enumerate(toks): ix = [j for j, (_, o) in enumerate(both) if o == i]; sp.append([disp, round(segs[ix[0]][0] * k, 3), round(segs[ix[-1]][1] * k, 3)])
    rows.append(dict(key=key, who=who, dur=round(len(y) / SR, 3), words=sp, aligned=ok)); ok or print('ESTIMATED', key, miss)
have = {r['key']: r for r in rows}; rows = [have.get(k) or old[k] for k, _, _ in S_.LINES]
json.dump(rows, open(f'{out}/lines.json', 'w'), indent=1); print(len(rows), 'lines', round(sum(r['dur'] for r in rows), 1), 's')
