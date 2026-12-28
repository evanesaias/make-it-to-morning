"""Sounds for Night 37: a mother who sings on an old tape (`momsing`: her own recorded voice, "loo", put on the notes of a tune with a vocoder), the tape around her (`ontape`: hiss, flutter, a small speaker), an old window crank (`crank37`), a car that hits a lake (`carsplash`) and fills up."""
import os, numpy as np
from sound_seacave import *
from sound_lake import underwater
from sound_river import riverrun
import sound_more as SM
LULLJ = [(SM._maj(f), b) for f, b in SM.LULL]      # the lullaby of the moon from Night 25, in major
_KO = {}
def syllable(ph='lˈuː.', voice='af_heart', speed=.7):
    """One syllable as a vocoder sees it: (24 kHz, spectral envelope, how breathy, loudness), one row for every 5 ms. Kept in audio/ep37."""
    import pyworld as pw; f = 'audio/ep37/' + ''.join(c for c in ph if c.isalnum()) + f'_{voice}_{speed}.npz'
    if f in _KO: return _KO[f]
    if not os.path.exists(f):
        from kokoro_onnx import Kokoro
        k = Kokoro('/home/claude/models/kokoro/kokoro-v1.0.onnx', '/home/claude/models/kokoro/voices-v1.0.bin'); a, sr = k.create(ph, voice=voice, speed=speed, lang='en-us', is_phonemes=True); a = a.astype(np.float64); f0, t = pw.harvest(a, sr, f0_floor=90, f0_ceil=500); v = np.where(f0 > 0)[0]; sp, ap = pw.cheaptrick(a, f0, t, sr), pw.d4c(a, f0, t, sr); os.makedirs('audio/ep37', exist_ok=True); np.savez_compressed(f, sp=sp[v[0]:v[-1] + 1], ap=ap[v[0]:v[-1] + 1], sr=sr)
    q = np.load(f); _KO[f] = (int(q['sr']), q['sp'], q['ap']); return _KO[f]
def momsing(notes, beat=.5, ph='mː mː mː.', voice='af_heart', seed=5, onset=.0731, v0=.40, v1=.6915, vib=.0089, vr=4.92, vin=.438, glide=.040, scoop=.009, breath=1.13, legato=.83, up=.7492, drift=.010, fall=.70):
    """A mother hums a child to sleep, with closed lips, in A major (settings from a search: "Female singing" .37, "Lullaby" .34, through the tape). notes: (frequency, beats); 0 is a breath. ph: the syllable ('ˈuː.' is an ooh: onset=.07, v0=.25, v1=.50, vib=.0098, vr=5.72, vin=.1, glide=.025, scoop=0, breath=1.2, legato=.84, drift=.0046, fall=.3)."""
    import pyworld as pw; sr, sp0, ap0 = syllable(ph, voice); r = np.random.default_rng(seed); fp = .005; D = sum(b for _, b in notes) * beat; N = int((D + .5) / fp); f0 = np.zeros(N); sp = np.full((N, sp0.shape[1]), 1e-12); ap = np.ones((N, sp0.shape[1])); amp = np.zeros(N); t0 = 0.0; prev = None; no = int(onset / fp); a_, b_ = int(v0 / fp), min(len(sp0) - 2, int(v1 / fp)); L0 = np.log(sp0 + 1e-14)
    for j, (q, b) in enumerate(notes):
        i, m = int(t0 / fp), int(b * beat / fp); t0 += b * beat
        if not q: prev = None; continue
        q *= up; k = np.arange(m); T_ = k * fp; idx = np.where(k < no, k, 0).astype(float); w = a_ + (b_ - a_) * (.5 + .5 * np.sin(2 * np.pi * T_ * .55 / max(.6, b * beat) + r.uniform(0, 6))); c = np.clip((k - no) / max(1, a_ - no) * 1.0, 0, 1); idx = np.where(k < no, k, no + (w - no) * np.clip((k - no) / 14, 0, 1)); lo = np.clip(idx.astype(int), 0, len(sp0) - 2); fr = (idx - lo)[:, None]
        S_ = L0[lo] * (1 - fr) + L0[lo + 1] * fr; e = np.clip(T_ / .05, 0, 1) ** .7 * np.clip((b * beat * legato + .06 - T_) / .09, 0, 1) * (1 - (1 - fall) * T_ / max(.5, b * beat)); s_ = q if prev is None else prev; g = q * (s_ / q) ** np.exp(-T_ / glide); g = g * (1 - scoop * np.exp(-T_ / .05) * (prev is None or abs(prev / q - 1) < .02)); g = g * (1 + vib * np.sin(2 * np.pi * vr * T_ + r.uniform(0, 6)) * np.clip((T_ - .12) / vin, 0, 1)); j2 = min(N, i + m); f0[i:j2] = g[:j2 - i]; sp[i:j2] = np.exp(S_)[:j2 - i]; ap[i:j2] = np.clip(ap0[lo] + breath * (1 - ap0[lo]) * .5, 0, 1)[:j2 - i]; amp[i:j2] = e[:j2 - i] * r.uniform(.9, 1.05); prev = q
    dr = np.cumsum(r.normal(0, 1, N)); dr = dr - np.convolve(dr, np.ones(200) / 200, 'same'); f0 = np.where(f0 > 0, f0 * (1 + drift * dr / (dr.std() + 1e-9)), 0); y = pw.synthesize(f0, np.ascontiguousarray(sp), np.ascontiguousarray(ap), sr, fp * 1000); y = y * np.interp(np.arange(len(y)) / sr, np.arange(N) * fp, amp); y = resample_poly(y, 2, 1); return y / (np.abs(y).max() + 1e-9)
from scipy.signal import resample_poly
def ontape(x, d=None, hiss_=.010, wow=.0016, lo=170, hi=6200, seed=2, small=0.0):
    """A cassette that has been played four thousand times: a little hiss, a little wow, no treble. small: 1 through the speaker of a car or a recorder."""
    x = np.asarray(x, np.float64); n = len(x) if d is None else int(d * SR); x = np.pad(x, (0, max(0, n - len(x))))[:n]; t = np.arange(n) / SR; r = np.random.default_rng(seed); m = np.arange(n) + SR * wow * (np.sin(2 * np.pi * .62 * t) * .6 + np.sin(2 * np.pi * 1.9 * t + 1) * .25 + np.sin(2 * np.pi * 6.5 * t) * .03); y = np.interp(m, np.arange(n), x); y = filt(np.tanh(y * 1.25) / 1.25, [lo, hi], 'band'); y = y + hiss_ * filt(r.normal(0, 1, n), [900, 8000], 'band')
    return y if small < .02 else (1 - small) * y + small * carspeaker(y)
def crank37(d=.5, seed=1, stiff=.85, rubg=.06, lo=1008.0, hi=5000.0, teeth=2, tf=1490.0, tg=.22, sq=1330.0, end=.29, sd=.0885):
    """An old window goes down by one turn: felt on glass, a few teeth, and a squeak at the top."""
    r = np.random.default_rng(int(seed)); n = int((d + .12) * SR); y = np.zeros(n); teeth = int(teeth)
    def put(x, t, g): x = np.asarray(x); i = int(t * SR); m = min(len(x), n - i); y[i:i + m] += (x[:m] if x.ndim == 1 else x[:m].mean(1)) / (np.abs(x).max() + 1e-9) * g
    put(filt(r.normal(0, 1, int(d * SR)), [lo, max(hi, lo * 1.4)], 'band') * (.45 + .55 * np.sin(np.pi * np.arange(int(d * SR)) / (d * SR)) ** 2), 0, rubg); [put(click(tf * (1 + .16 * (i % 2))), d * (.06 + .88 * i / teeth), tg) for i in range(teeth)]; put(squeaky(sd, sq * (1 + .08 * (int(seed) % 3)), int(seed)), d * .55, stiff); put(clunk(210, .12), d * .97, end); return y / np.abs(y).max()
def cranks37(**k): return np.concatenate([crank37(.5, i, **k)[:int(.5 * SR)] for i in range(5)])
def bigsplash(d=2.4, seed=12, at=.0249, lo=391.7, mid=1800.0, hi=3758.0, g1=.386, t1=.2511, g2=1.3535, t2=.4929, g3=.3404, t3=.5333, dens=90.5, bg=.6623, f0=214.3, f1=4200.0, late=.2905, mod=50.0, dp=.1246):
    """Something big goes into the water, a little softer at the start than a blow, so that nobody takes it for a gun (settings from a search: "Water" .32, "Slosh" .22, "Gurgling" .21)."""
    r=np.random.default_rng(int(seed)); n=int(d*SR); t=np.arange(n)/SR; w=lambda a,b: filt(r.normal(0,1,n),[a,max(b,a*1.3)],'band'); e=lambda a,tau: np.clip(t/a,0,1)**1.5*np.exp(-np.maximum(0,t-a)/tau)
    k=max(4,int(mod*d)); am=np.interp(t,np.linspace(0,d,k),r.uniform(1-dp,1+dp,k)); u=lambda z: z/z.std()
    x=u(w(70,lo))*e(at*.6,t1)*g1*.6+u(w(lo,mid))*e(at,t1*1.4)*g1+u(w(mid,hi))*e(at*1.5,t2)*g2*am+u(w(hi,12000))*e(at*2.5,t3)*g3*am*.6
    for _ in range(int(dens*d)):
        q=late*.3+r.exponential(late*1.6); 
        if q>d-.08: continue
        i=int(q*SR); f=np.exp(r.uniform(np.log(f0),np.log(f1))); L_=int(r.uniform(.008,.035)*SR); z=np.arange(L_)/SR; y=np.sin(2*np.pi*(f*z+f*r.uniform(4,14)*z*z))*np.exp(-z/.009)*r.uniform(.3,1)*bg*3*np.exp(-q/1.0); m=min(L_,n-i); x[i:i+m]+=y[:m]
    return x/np.abs(x).max()
def carsplash(d=2.6, deep=.12):
    """A ton and a half drives into a lake."""
    a = bigsplash(d); y = np.stack([a, np.roll(a, 330)], 1); t = np.arange(len(y)) / SR; k = np.sin(2 * np.pi * np.cumsum(38 + 40 * np.exp(-t / .12)) / SR) * np.clip(t / .03, 0, 1) * np.exp(-t / .35); return y / np.abs(y).max() + (k * deep)[:, None]
def lakeair(d, seed=3):
    """A lake at night without wind: very little water, very far reeds."""
    x = np.concatenate([np.asarray(lakeshore(12.0, seed + i)) for i in range(int(d / 12) + 1)])[:int(d * SR)]; x = x if x.ndim == 2 else np.stack([x, x], 1); return x / np.abs(x).max()
def fromdeep(x, cut=1250, wet=.42):
    """The same voice out of a car that is on its way to the bottom."""
    x = np.asarray(x, np.float64); x = x if x.ndim == 1 else x.mean(1); return reverb(filt(filt(x, cut), cut * 1.3), 2.4, .8, 1100, wet, 27)
if __name__ == '__main__':
    from whatis import whatis
    import soundfile as sf
    for up in (1.0, .5946, .5):
        for ph in ('lˈuː.', 'ˈuː.', 'mː mː mː.'):
            y = momsing(LULLJ, .5, ph, up=up, onset=.13 if ph[0] == 'l' else .02); sf.write(f'out/mom_{up}_{ph[0]}.wav', y * .7, 48000); print(up, ph, [(a, round(float(b), 2)) for a, b in whatis(y * .7)[:7]])
