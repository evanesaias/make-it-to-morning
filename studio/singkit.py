"""A voice of ours sings words. Kokoro speaks the line, pocketsphinx finds every sound in it, and the WORLD vocoder puts each syllable on its beat and its note.
    from singkit import sing, choir_of, KID, OLD
    x = sing([('One', 0, 64), ('for', 1/3, 64), ('the', 2/3, 64), ('cow', 1, 61)], beat=.6, voice='af_jessica', shift=1.16)      # -> samples at 48,000 Hz, seconds of lead-in before beat 0
A line is a list of syllables: (text, beat, midi note[, length in beats]). A word of several syllables is written 'no-', 'bo-', 'dy'. shift: how much smaller the mouth is (1.16 a child of eight, 1.0 grown up).
aged(x, sr) makes any recorded voice a hundred years old. Everything is kept on disk (audio/_sung), because the vocoder is slow."""
import os, sys, re, json, hashlib, numpy as np
from scipy.signal import resample_poly
from scipy.ndimage import gaussian_filter1d
SR = 48000; DIR = 'audio/_sung'; _K = [None]; FRIC = {'F', 'TH', 'S', 'SH', 'HH'}; VOW = {'AA', 'AE', 'AH', 'AO', 'AW', 'AY', 'EH', 'ER', 'EY', 'IH', 'IY', 'OW', 'OY', 'UH', 'UW'}
def _pw():
    try: import pyworld
    except ImportError: import subprocess; subprocess.run([sys.executable, '-m', 'pip', 'install', '--break-system-packages', '--root-user-action=ignore', '-q', 'pyworld'], check=True); import pyworld
    return pyworld
def speak(text, voice, speed, lang='en-us', phon=None):
    from kokoro_onnx import Kokoro
    k = _K[0] = _K[0] or Kokoro('/home/claude/models/kokoro/kokoro-v1.0.onnx', '/home/claude/models/kokoro/voices-v1.0.bin'); st = sum(k.get_voice_style(v) for v in voice.split('+')) / len(voice.split('+')) if '+' in voice else voice
    a, sr = k.create(phon or text, voice=st, speed=speed, lang=lang, is_phonemes=bool(phon)); a = np.asarray(a, np.float64); n = int(sr * .01); e = np.convolve(np.abs(a), np.ones(n) / n, 'same'); i = np.where(e > .006)[0]; return a[max(0, i[0] - int(.03 * sr)):i[-1] + int(.08 * sr)], sr
def sounds(a, sr, words, pron={}):
    """[(word index, phone, start, end)] by forced alignment."""
    from pocketsphinx import Decoder, Config, get_model_path
    mp = get_model_path() + '/en-us'; pcm = (resample_poly(a / np.abs(a).max() * .9, 2, 3) * 32767).astype(np.int16).tobytes(); d = Decoder(Config(hmm=mp + '/en-us', dict=mp + '/cmudict-en-us.dict', lm=None, loglevel='FATAL')); [d.add_word(w, p, True) for w, p in pron.items() if d.lookup_word(w) is None]
    miss = [w for w in words if d.lookup_word(w) is None]; assert not miss, miss
    d.set_align_text(' '.join(words)); d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt(); d.set_alignment(); d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt(); out = []; i = -1
    for w in d.get_alignment():
        if w.name[0] in '<[(': continue
        i += 1; out += [(i, p.name, p.start / 100, (p.start + p.duration) / 100) for p in w]
    assert i + 1 == len(words), (i + 1, words); return out
def syllables(ph, line):
    """Puts the sounds of every word into its syllables: one vowel each, consonants between two vowels go to the later one (the last one of a group)."""
    words = []; sy = []                                             # words: list of syllable indices
    for j, s in enumerate(line):
        if j == 0 or not line[j - 1][0].endswith('-'): words.append([])
        words[-1].append(j)
    out = [None] * len(line)
    for wi, idx in enumerate(words):
        P = [p for p in ph if p[0] == wi]; vs = [i for i, p in enumerate(P) if re.sub(r'\d', '', p[1]) in VOW]; assert len(vs) == len(idx), ([p[1] for p in P], [line[j][0] for j in idx]); cut = [0]
        for a, b in zip(vs, vs[1:]): cut.append(b - 1 if b - a > 1 else b)
        cut.append(len(P))
        for j, (a, b) in enumerate(zip(cut, cut[1:])): v = vs[j] - a; q = P[a:b]; out[idx[j]] = (q[:v], q[v], q[v + 1:])
    return out
def sing(line, beat=.6, voice='af_jessica', shift=1.0, speed=.86, detune=0.0, vib=.006, vr=5.4, scoop=.35, late=0.0, seed=1, pron={}, text=None, lead=.30, tail=.35, breath=1.0, tremor=0.0, glide=.028, octave=0, hold=.93, phon=None, warm=0.0):
    pw = _pw(); key = hashlib.sha1(repr((line, beat, voice, shift, speed, detune, vib, vr, scoop, late, seed, pron, text, lead, tail, breath, tremor, glide, octave, hold, phon, warm, 11)).encode()).hexdigest()[:16]; os.makedirs(DIR, exist_ok=True); f = f'{DIR}/{key}.npy'
    if os.path.exists(f): return np.load(f)
    R = np.random.default_rng(seed); ws = ''.join(s[0] if s[0].endswith('-') else s[0] + ' ' for s in line).replace('-', '').split(); a, sr = speak(text or ' '.join(ws) + '.', voice, speed, phon=phon); ph = sounds(a, sr, [re.sub(r"[^a-z']", '', w.lower()) for w in ws], pron); S = syllables(ph, line)
    hop = 5.0; f0, tt = pw.harvest(a, sr, f0_floor=70, f0_ceil=600, frame_period=hop); sp, ap = pw.cheaptrick(a, f0, tt, sr), pw.d4c(a, f0, tt, sr)
    # where every sound goes: the vowel starts on the beat
    seg = []; n = len(line); on = [lead + (s[1] * beat) + late + R.normal(0, .006) for s in line]; endb = [(line[j + 1][1] if j + 1 < n else line[j][1] + (line[j][3] if len(line[j]) > 3 else 1.0)) for j in range(n)]; L_ = lambda p: p[3] - p[2]
    for j, (o, v, c) in enumerate(S):
        lim = endb[j] * beat + lead + late if len(line[j]) < 4 else (line[j][1] + line[j][3]) * beat + lead + late; pre = [min(L_(p), .085 if p[1] not in FRIC else .13) for p in o]; t = on[j] - sum(pre)
        for p, q in zip(o, pre): seg.append((p[2], p[3], t, t + q, j)); t += q
        nxt = on[j + 1] - sum(min(L_(p), .085 if p[1] not in FRIC else .13) for p in S[j + 1][0]) if j + 1 < n else lim; post = [min(L_(p), .085) for p in c]; room = nxt - on[j]; k = min(1.0, .45 * room / sum(post)) if post else 1; post = [q * k for q in post]; stop = min(nxt, on[j] + max(.10, (lim - on[j]) * hold)); ve = max(on[j] + .05, stop - sum(post)); seg.append((v[2], v[3], on[j], ve, j)); t = ve
        for p, q in zip(c, post): seg.append((p[2], p[3], t, t + q, j)); t += q
    T1 = seg[-1][3] + tail; m = int(T1 / (hop / 1000)); tq = np.arange(m) * hop / 1000; src = np.full(m, -1.0); note = np.zeros(m); vow = np.zeros(m, bool); lvl = np.zeros(m); cons = np.ones(m); pname = {(p[2], p[3]): p[1] for p in ph}
    for i, (s0, s1, t0, t1, j) in enumerate(seg):
        q = (tq >= t0) & (tq < t1); u = (tq[q] - t0) / max(1e-6, t1 - t0); L0 = s1 - s0; isv = any(abs(s0 - S[j][1][2]) < 1e-9 for _ in (0,))
        if isv and (t1 - t0) > L0: a_ = .30; u = np.where(u < a_ * L0 / (t1 - t0), u * (t1 - t0) / L0, np.where(u > 1 - a_ * L0 / (t1 - t0), 1 - (1 - u) * (t1 - t0) / L0, a_ + (1 - 2 * a_) * np.clip((u - a_ * L0 / (t1 - t0)) / max(1e-6, 1 - 2 * a_ * L0 / (t1 - t0)), 0, 1)))      # only the middle of a vowel is stretched
        src[q] = s0 + np.clip(u, 0, 1) * L0; note[q] = line[j][2]; vow[q] = isv; lvl[q] = 1; cons[q] = {'F': 3.0, 'TH': 2.6, 'V': 1.5, 'B': 1.4, 'D': 1.5, 'G': 1.4, 'T': 1.7, 'K': 1.6, 'P': 1.7, 'HH': 1.8, 'M': 1.15, 'N': 1.15}.get(pname[(s0, s1)], 1.2)
    note = np.interp(tq, tq[note > 0], note[note > 0]); no = gaussian_filter1d(note, glide * 1000 / hop); age = np.zeros(m)
    for (s0, s1, t0, t1, j) in seg:
        q = (tq >= on[j]) & (tq < t1); age[q] = tq[q] - on[j]
        if scoop: no[q] -= scoop * np.exp(-(tq[q] - on[j]) / .045)
    ph_ = R.uniform(0, 6.3); no = no + 12 * octave + detune / 100 + .10 * gaussian_filter1d(R.normal(0, 1, m), 30) * 5 + 12 * vib * np.sin(2 * np.pi * vr * tq + ph_) * np.clip((age - .16) / .2, 0, 1) * 1.45
    if tremor: no = no + tremor * np.sin(2 * np.pi * 5.6 * tq + ph_) + tremor * .5 * gaussian_filter1d(R.normal(0, 1, m), 6) * 3
    hz_ = 440 * 2 ** ((no - 69) / 12); fi = np.clip(src / (hop / 1000), 0, len(f0) - 1.001); ii = fi.astype(int); w = (fi - ii)[:, None]; SP = np.exp(np.log(sp[ii] + 1e-16) * (1 - w) + np.log(sp[np.minimum(ii + 1, len(sp) - 1)] + 1e-16) * w); AP = ap[ii] * (1 - w) + ap[np.minimum(ii + 1, len(ap) - 1)] * w; voiced = (f0[ii] > 0) | vow
    if shift != 1.0: b = np.arange(SP.shape[1]); SP = np.stack([np.interp(b / shift, b, r) for r in SP]); AP = np.stack([np.interp(b / shift, b, r) for r in AP])
    AP = np.clip(AP * breath, 1e-6, 1); g = gaussian_filter1d(lvl, 1.6); SP = SP * (g[:, None] ** 2) + 1e-16
    e = np.sqrt(SP.sum(1)); ref = np.median(e[vow]); comp = np.where(vow, (ref / np.maximum(e, ref * .2)) ** .55, cons); comp = gaussian_filter1d(comp, 3); SP = SP * comp[:, None] ** 2
    if tremor: SP = SP * (1 + .28 * np.sin(2 * np.pi * 5.6 * tq + ph_ + .6))[:, None] ** 2
    y = pw.synthesize(np.where(voiced & (lvl > 0), hz_, 0).astype(np.float64), SP.astype(np.float64).copy(order='C'), AP.astype(np.float64).copy(order='C'), sr, hop); y = resample_poly(y, SR // np.gcd(SR, sr), sr // np.gcd(SR, sr)); y = y / (np.abs(y).max() + 1e-9) * .9; np.save(f, y.astype(np.float32)); return y.astype(np.float32)
def aged(x, sr, low=.90, tremor=.030, breath=1.6, slow=1.06, mouth=.985, seed=3):
    """A recorded voice, a hundred years later: lower, a little shaky, with more air in it."""
    pw = _pw(); x = np.asarray(x, np.float64); f0, t = pw.harvest(x, sr, f0_floor=70, f0_ceil=500); sp, ap = pw.cheaptrick(x, f0, t, sr), pw.d4c(x, f0, t, sr); R = np.random.default_rng(seed); n = len(f0); w = gaussian_filter1d(R.normal(0, 1, n), 5) * 3; tr = 1 + tremor * np.sin(2 * np.pi * 5.3 * t + .8 * np.sin(2 * np.pi * .7 * t)) + tremor * .55 * w
    b = np.arange(sp.shape[1]); sp = np.stack([np.interp(b / mouth, b, r) for r in sp]); amp = 1 + .22 * np.sin(2 * np.pi * 5.3 * t + .5); sp = sp * amp[:, None] ** 2; y = pw.synthesize(f0 * low * tr, sp.copy(order='C'), np.clip(ap * breath, 0, 1).copy(order='C'), sr, 5.0 * slow); return (y / (np.abs(y).max() + 1e-9) * .9).astype(np.float32)
KID = [dict(voice='af_jessica', shift=1.17, seed=1), dict(voice='af_sky', shift=1.20, seed=2, detune=7, late=.012), dict(voice='af_bella', shift=1.14, seed=3, detune=-8, late=-.008), dict(voice='am_puck', shift=1.30, seed=4, detune=5, late=.018), dict(voice='af_sarah', shift=1.22, seed=5, detune=-4, late=.006)]
OLD = dict(voice='af_sarah', shift=.99, tremor=.22, breath=1.5, vib=0.0, scoop=.7, glide=.05)
def choir_of(line, who=KID, beat=.6, pans=None, wide=.6, **k):
    """Several voices on one line, stereo. Beat 0 is at lead (.30 s)."""
    ys = [sing(line, beat, **{**k, **q}) for q in who]; n = max(len(y) for y in ys); o = np.zeros((n, 2)); m = len(ys)
    for i, y in enumerate(ys): p = (pans[i] if pans else (-wide + 2 * wide * i / max(1, m - 1))) ; o[:len(y), 0] += y * np.sqrt((1 - p) / 2); o[:len(y), 1] += y * np.sqrt((1 + p) / 2)
    return o / (np.abs(o).max() + 1e-9)
