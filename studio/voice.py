"""Speak each script line in its character's voice and time every word for captions and cues."""
import sys, json, re, importlib, os
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt
from kokoro_onnx import Kokoro
from pocketsphinx import Decoder, Config, get_model_path

CAST = {'narrator': ('am_michael', 1.10, 1.0), 'dispatcher': ('af_sarah', 1.12, 1.0), 'driver': ('am_onyx', 0.98, 0.95),
        'speaker': ('af_heart', 1.0, 1.0), 'mechanic': ('am_fenrir', 1.02, 0.97),
        'captain': ('af_bella', 1.04, 0.95), 'tag': ('bm_lewis+am_onyx', 0.86, 0.90)}   # 'a+b' is the two voices blended
# Words the voice gets wrong: how to say them (IPA for the voice) and their sounds for the word timer (ARPAbet). A script can bring its own SAYS.
SAYS = {'saguaro': ('səwˈɑːɹoʊ', 'S AH W AA R OW'), 'saguaros': ('səwˈɑːɹoʊz', 'S AH W AA R OW Z')}
ep = sys.argv[1]; only = set(sys.argv[2:])
_script = importlib.import_module(f'script_{ep}'); LINES = _script.LINES; CAST.update(getattr(_script, 'CAST', {})); SAYS.update(getattr(_script, 'SAYS', {})); LANG, LILT, LANGS = getattr(_script, 'LANG', 'en-us'), getattr(_script, 'LILT', {}), getattr(_script, 'LANGS', {})   # a script can bring its own cast, and LANG = 'en-gb'
out = f'audio/{ep}'; os.makedirs(out, exist_ok=True)
old = {r['key']: r for r in json.load(open(f'{out}/lines.json'))} if only and os.path.exists(f'{out}/lines.json') else {}
k = Kokoro('/home/claude/models/kokoro/kokoro-v1.0.onnx', '/home/claude/models/kokoro/voices-v1.0.bin')
mp = get_model_path() + '/en-us'
def clean(w): return re.sub(r"[^a-z']", '', w.lower())
def parse(t):
    toks = []
    for m in re.finditer(r'\{([^|]*)\|([^}]*)\}|(\S+)', t):
        toks.append((m[1], re.sub(r'\b([aApP]) m\b\.?', lambda q: q[1].upper() + '.M.', m[2])) if m[1] is not None else (m[3], m[3]))   # "three a m" becomes "three A.M."
    return toks
def trim(x, sr, th=0.006):
    n = int(sr * .01); e = np.convolve(np.abs(x), np.ones(n) / n, 'same'); i = np.where(e > th)[0]
    return x[max(0, i[0] - int(.02 * sr)): i[-1] + int(.07 * sr)]
def lilt(x, sr, up=1.45, frm=.52, slow=1.0, low=1.0):
    """Turn a flat line into a real question: the pitch climbs over the last part of it, to `up` times where it was. slow and low change the whole line. A script asks for it with LILT = {'who': (1.45, .52)}."""
    try: import pyworld as pw
    except ImportError: import subprocess; subprocess.run([sys.executable, '-m', 'pip', 'install', '--break-system-packages', '--root-user-action=ignore', '-q', 'pyworld'], check=True); import pyworld as pw
    x = x.astype(np.float64); f0, t = pw.harvest(x, sr, f0_floor=90, f0_ceil=500); sp, ap = pw.cheaptrick(x, f0, t, sr), pw.d4c(x, f0, t, sr); v = np.where(f0 > 0)[0]; i = np.arange(len(f0)); m = int(v[0] + (v[-1] - v[0]) * frm)
    r = np.clip((i - m) / max(1, v[-1] - m), 0, 1); base = np.interp(i, v, f0[v]); w = np.minimum(1, r * 2.2); y = pw.synthesize(np.where(f0 > 0, (base * (1 - w) + base[m] * (1 + (up - 1) * r ** 1.5) * w) * low, 0), sp, ap, sr, 5.0 * slow); return (y / np.abs(y).max() * .9).astype(np.float32)
def phones(txt, lang=None):
    """The line as sounds, with the words from SAYS put in by hand. None when no such word is in it."""
    parts = re.split(r"\b(" + '|'.join(sorted(SAYS, key=len, reverse=True)) + r")\b", txt, flags=re.I)
    return None if len(parts) < 2 else ' '.join(SAYS[q.lower()][0] if i % 2 else k.tokenizer.phonemize(q, lang or LANG).strip() for i, q in enumerate(parts) if q.strip()).replace(' .', '.').replace(' ,', ',')
def say(txt, who):
    """One stretch of speech: samples, rate, and [shown word, start, end] for each word."""
    toks = parse(txt); spoken = ' '.join(s for _, s in toks); voice, speed, pitch = CAST[who]
    style = sum(k.get_voice_style(v) for v in voice.split('+')) / len(voice.split('+')) if '+' in voice else voice
    lang = LANGS.get(who, LANG); ph = phones(spoken, lang); a, sr = k.create(ph or spoken, voice=style, speed=speed, lang=lang, is_phonemes=bool(ph)); a = trim(a, sr)
    if who in LILT: a = lilt(a, sr, *LILT[who])
    if pitch != 1.0: a = resample_poly(a, 100, int(100 * pitch))
    a = a / max(1e-6, np.abs(a).max()) * 0.9
    pcm = (resample_poly(a, 2, 3) * 32767).clip(-32767, 32767).astype(np.int16)
    # "AM" and "A.M." are read letter by letter ("ay em"); written "a m" the voice says "uh em". The aligner wants the two letters apart.
    both = [(clean(p), i) for i, (_, s) in enumerate(toks) for w in s.split() for p in ({'AM': 'a m', 'PM': 'p m'}.get(re.sub(r'[^A-Za-z]', '', w), w)).split()]; words = [w for w, _ in both]; owner = [i for _, i in both]
    d = Decoder(Config(hmm=mp + '/en-us', dict=mp + '/cmudict-en-us.dict', lm=None, loglevel='FATAL'))
    [d.add_word(w, SAYS[w][1], True) for w in set(words) if w in SAYS and d.lookup_word(w) is None]; miss = [w for w in words if d.lookup_word(w) is None]; ok = False
    if not miss:
        d.set_align_text(' '.join(words)); d.start_utt(); d.process_raw(pcm.tobytes(), full_utt=True); d.end_utt()
        segs = [(s.start_frame / 100, (s.end_frame + 1) / 100) for s in (d.seg() or ()) if s.word[0] not in '<[(']
        got = [re.sub(r'[^a-z\']', '', re.sub(r'\(\d+\)', '', s.word)) for s in (d.seg() or ()) if s.word[0] not in '<[(']
        if 0 < len(words) - len(segs) <= 2 and segs and got == words[:len(got)]:  # last word swallowed by the tail: share what is left
            a0 = segs[-1][0]; rest = len(words) - len(segs) + 1; step = (len(a) / sr - a0) / rest
            segs = segs[:-1] + [(a0 + i * step, a0 + (i + 1) * step) for i in range(rest)]
        ok = len(segs) == len(words)
    if not ok:
        L = np.cumsum([len(w) + 1.5 for w in words]); L = L / L[-1] * len(a) / sr; segs = [(L[i - 1] if i else 0, L[i]) for i in range(len(words))]
    spans = []
    for i, (disp, _) in enumerate(toks):
        idx = [j for j, o in enumerate(owner) if o == i]; spans.append([disp, segs[idx[0]][0], segs[idx[-1]][1]])
    return a, sr, spans, ok, miss
rows = []
for key, who, txt in LINES:
    if only and key not in only and key in old:
        rows.append(old[key]); continue
    parts = re.split(r'\[(\d*\.?\d+)\]', txt); wav, spans, t, ok, miss = [], [], 0.0, True, []   # "[.3]" in a line is a 0.3 second pause
    for i, q in enumerate(parts):
        if i % 2: wav.append(np.zeros(int(float(q) * sr))); t += len(wav[-1]) / sr; continue
        a, sr, sp, good, m = say(q, who); wav.append(a); spans += [[w, round(t + x, 3), round(t + y, 3)] for w, x, y in sp]; t += len(a) / sr; ok &= good; miss += m
    a = np.concatenate(wav)
    if who == 'dispatcher':
        a = sosfilt(butter(4, [380, 3200], 'band', fs=sr, output='sos'), a); a = np.tanh(a * 2.6) * 0.55
        a = a + np.random.default_rng(1).normal(0, 0.004, len(a))
    if who == 'speaker':  # small old intercom: narrower than the phone, with a little mains hum
        a = sosfilt(butter(3, [420, 3600], 'band', fs=sr, output='sos'), a); a = np.tanh(a * 2.2) * 0.6
        a = a + np.random.default_rng(2).normal(0, 0.003, len(a)) + .006 * np.sin(2 * np.pi * 120 * np.arange(len(a)) / sr)
    sf.write(f'{out}/{key}.wav', a.astype(np.float32), sr)
    rows.append(dict(key=key, who=who, dur=round(len(a) / sr, 3), words=spans, aligned=bool(ok)))
    print(f"{key:7s} {who:10s} {len(a)/sr:5.2f}s {'timed' if ok else 'ESTIMATED ' + ','.join(miss)}")
json.dump(rows, open(f'{out}/lines.json', 'w'), indent=1)
print('speech', round(sum(r['dur'] for r in rows), 1), 's')
