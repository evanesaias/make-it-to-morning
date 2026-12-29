"""The rhyme of Long 9, sung, and Birdie's voice made a hundred years old. Run it after `python3 voice.py L9` (and again after every new recording of a birdie line).
Our own tune, in A: the lines hop on E and C sharp like every counting rhyme in the world. The wrong line four (toad) falls and stops on the wrong step. The right one (road) climbs D, E, F sharp, G sharp, like a road that goes up and ends in the air, one step below home. "Five" jumps up to the A, "home" is the A below. Minor (one note lower on the C and the F) when it is scary.
Writes audio/L9/<key>.wav (mono, for the timeline and the recognizer) and <key>_st.npy (stereo, for the mix). Beat 0 of a sung line is SINGLEAD seconds after its start."""
import json, os, sys, numpy as np, soundfile as sf
from singkit import *
T = 1 / 3; SINGLEAD = .30
A4, A3, B3, C, D, E, F, G = 69, 57, 59, 61, 62, 64, 66, 68      # C sharp, F sharp, G sharp
def minor(L): return [(s[0], s[1], {C: 60, F: 65, G: 67}.get(s[2], s[2]), *s[3:]) for s in L]
L1 = [('One', 0, E), ('for', T, E), ('the', 2 * T, E), ('cow', 1, C), ('on', 1 + 2 * T, C), ('top', 2, F), ('of', 2 + T, E), ('the', 2 + 2 * T, E), ('house', 3, C, .9)]
L2 = [('Two', 0, E), ('for', T, E), ('the', 2 * T, E), ('trout', 1, C), ('in', 1 + T, C), ('the', 1 + 2 * T, C), ('hall', 2, B3, 1.3)]
L3 = [('Three', 0, E), ('for', T, E), ('the', 2 * T, E), ('bell', 1, C), ('when', 1 + T, C), ("there's", 1 + 2 * T, C), ('no-', 2, F), ('bo-', 2 + T, E), ('dy', 2 + 2 * T, E), ('there', 3, C, .95)]
W4 = [('Four', 0, D), ('for', T, D), ('the', 2 * T, D), ('toad', 1, B3), ('in', 1 + T, B3), ('the', 1 + 2 * T, B3), ('o-', 2, D), ('ver-', 2 + 2 * T, C), ('alls', 3, B3, .9)]
R4 = [('Four', 0, D), ('for', T, D), ('the', 2 * T, D), ('road', 1, E), ('to', 1 + 2 * T, E), ('no-', 2, F), ('where', 2 + T, F), ('at', 2 + 2 * T, F), ('all', 3, G, .95)]
L5 = [('Five', 0, A4, .8), ('and', 1 + T, E), ("you're", 1 + 2 * T, E), ('home', 2, A3, 1.7)]
M5 = [('Five', 0, A4), ('for', T, A4), ('the', 2 * T, A4), ('moon', 1, F), ('that', 1 + T, F), ('was', 1 + 2 * T, F), ('walk-', 2, E), ('ing', 2 + T, C), ('you', 2 + 2 * T, B3), ('home', 3, A3, .95)]
S5 = [('Five', 0, A4), ('for', T, A4), ('the', 2 * T, A4), ('spoon', 1, F), ('in', 1 + T, F), ('the', 1 + 2 * T, F), ('hon-', 2, E), ('ey-', 2 + T, C), ('comb', 3, A3, .95)]
HALF4 = [*R4[:3], ('road', 1, E, 1.25)]; HALF5 = [*M5[:3], ('moon', 1, F, 1.4)]
def show(L, end='.', caps=None):
    """The words of a line for the captions: [text, syllable where it starts, syllable where it ends]."""
    W = []
    for j, s in enumerate(L):
        if j and L[j - 1][0].endswith('-'): W[-1][0] += s[0].rstrip('-'); W[-1][2] = j
        else: W.append([s[0].rstrip('-'), j, j])
    W[-1][0] += end; return W
kid = lambda i, **k: {**KID[i % len(KID)], **k}
def sloppy(who, amt=1.0):
    """Nobody on a schoolyard is exactly on the beat."""
    R = np.random.default_rng(11); return [{**q, 'late': q.get('late', 0) + R.normal(0, .012) * amt, 'detune': q.get('detune', 0) + R.normal(0, 14) * amt, 'vib': .010, 'scoop': .5 + .3 * R.random(), 'glide': .035} for q in who]
KIDS = sloppy([kid(0), kid(1), kid(2), kid(3), kid(4), dict(voice='af_nova', shift=1.19, seed=6)])
NEWKIDS = sloppy([dict(voice='af_bella', shift=1.21, seed=21), dict(voice='af_nova', shift=1.16, seed=22), dict(voice='am_puck', shift=1.27, seed=23), dict(voice='af_river', shift=1.22, seed=24)], .5)
TOWN = sloppy([kid(0), kid(1), kid(3), dict(voice='af_heart', shift=1.0, seed=31), dict(voice='am_onyx', shift=1.0, seed=33, octave=-1), dict(voice='bm_george', shift=.98, seed=35, octave=-1), dict(voice='af_nova', shift=1.02, seed=36), dict(voice='am_puck', shift=1.02, seed=37, octave=-1)], .8)
ONE = [kid(0, vib=.004, detune=0, breath=1.35)]; HUSHED = [kid(0, breath=2.6), kid(1, breath=2.8), kid(3, breath=2.6)]; BIRD = [OLD]; OLDM = [dict(voice='af_jessica', shift=1.0, tremor=.20, breath=1.5, vib=0.0, scoop=.6, glide=.05, seed=8)]
SONGS = {      # key: (who sings on the caption, line, beat in seconds, the voices, how the last word is written)
 'k1': ('kids', minor(L1), .70, ONE, '.'), 'k2a': ('kids', L1, .58, KIDS, ','), 'k2b': ('kids', L2, .58, KIDS, ','), 'k2c': ('kids', L3, .58, KIDS, ','), 'k2d': ('kids', W4, .58, KIDS, ','), 'k2e': ('kids', L5, .58, KIDS, '!'),
 'b1': ('birdie', HALF4, .72, BIRD, '...'), 'b2': ('birdie', L1, .84, BIRD, '.'), 'k3': ('kids', minor(L3), .80, HUSHED, '.'), 'k4': ('town', W4, .56, TOWN, '!'), 'b4': ('birdie', HALF4, .84, BIRD, '...'), 'b6': ('birdie', [*R4[:-1], ('all', 3, G, 2.2)], .92, BIRD, '.'),
 'k5a': ('town', L1, .56, TOWN, ','), 'k5b': ('town', L2, .56, TOWN, ','), 'k5c': ('town', L3, .56, TOWN, ','), 'k5d': ('town', R4, .56, TOWN, '...'), 'k6a': ('town', [('Five', 0, A4, 1.6)], .56, TOWN, '...'), 'k6b': ('town', [('and', 0, E), ("you're", T, E), ('home', 1, A3, 3.2)], .56, TOWN, '!'),
 'k7': ('kids', M5, .64, KIDS, '.'), 'k8': ('newkids', S5, .62, NEWKIDS, '!'), 'o1': ('oldmabel', HALF5, .76, OLDM, '...')}
if __name__ == '__main__':
    only = set(sys.argv[1:]); P = 'audio/L9/lines.json'; rows = {r['key']: r for r in json.load(open(P))}
    for k, r in rows.items():      # Birdie speaks: a hundred and one years old
        if r['who'] != 'birdie' or k in SONGS or r.get('aged'): continue
        x, sr = sf.read(f'audio/L9/{k}.wav'); slow = 1.05; y = aged(x, sr, slow=slow); sf.write(f'audio/L9/{k}.wav', y, sr); r['words'] = [[w, round(a * slow, 3), round(b * slow, 3)] for w, a, b in r['words']]; r['dur'] = round(len(y) / sr, 3); r['aged'] = True; print('aged', k, r['dur'])
    for k, (who, L, beat, voices, end) in SONGS.items():
        if only and k not in only: continue
        y = choir_of(L, voices, beat, lead=SINGLEAD) if len(voices) > 1 else np.repeat(sing(L, beat, **{**voices[0], 'lead': SINGLEAD})[:, None], 2, 1); y = y / np.abs(y).max() * .9; np.save(f'audio/L9/{k}_st.npy', y.astype(np.float32)); sf.write(f'audio/L9/{k}.wav', y.mean(1).astype(np.float32), SR)
        on = [SINGLEAD + s[1] * beat for s in L]; off = [on[j + 1] if j + 1 < len(L) else on[j] + (L[j][3] if len(L[j]) > 3 else .9) * beat for j in range(len(L))]
        rows[k] = dict(key=k, who=who, dur=round(len(y) / SR, 3), words=[[w, round(on[a] - .04, 3), round(off[b] - .02, 3)] for w, a, b in show(L, end)], aligned=True, sung=True, beat=beat); print(k, who, rows[k]['dur'], flush=True)
    json.dump(list(rows.values()), open(P, 'w'), indent=1)
