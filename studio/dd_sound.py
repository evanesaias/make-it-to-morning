"""Shared by the soundtracks of Dusty Disasters: the room of the narrator and a few paper and theater sounds. Every story brings its own tune."""
import sound, sound_more
from sound_more import *
sound.ROOM['narrator'] = (.30, .05, 5200, .035)
def paper(d=.22, g=1.0): return filt(white(d), [1400, 7200], 'band') * (.35 + .65 * np.abs(np.sin(np.pi * 11 * T(d)))) * adsr(d, .02, d * .6, 1.5) * g          # a sheet is pushed in
def snip(): return np.concatenate([filt(white(.05), [2600, 9000], 'band') * adsr(.05, .004, .03), np.zeros(int(.03 * SR)), click(3400) * .7])
def tap(f=300): return knock(f, .10)                                    # cardboard set down on wood
def pizz(f, d=.45): y = string(f, max(.5, d), .40, .985); return filt(y, 3200) * 1.2
def bassoon(f, d): t = T(d); ph = 2 * np.pi * np.cumsum(f * (1 + .004 * np.sin(2 * np.pi * 5 * t))) / SR; x = sum(np.sin(ph * k) * a for k, a in ((1, .5), (2, 1), (3, .8), (4, .35), (5, .22), (6, .10))); return filt(np.tanh(x * .8), 1500) * adsr(d, .025, .07) * .6
def harps(f, d=.8): return (filt(string(f, d, .9, .994), 5200) + .5 * filt(string(f * 2, d, .9, .992), 6000)) * .8      # a small harpsichord
def seq(M, t0, t1, notes, beat, voice, g, pan=0, ring=1.0, off=0):
    """notes: (frequency or None, beats), round and round from t0 to t1."""
    t, i = t0, off
    while t < t1 - .04:
        f, b = notes[i % len(notes)]
        if f: M.add(voice(f, max(.08, b * beat * ring)), t, g, pan)
        t += b * beat; i += 1
    return i
N = {n + str(o): 440 * 2 ** ((i - 9) / 12 + o - 4) for o in range(1, 8) for i, n in enumerate(('C', 'Cs', 'D', 'Ds', 'E', 'F', 'Fs', 'G', 'Gs', 'A', 'As', 'B'))}
def notes(s): return [(None if w.split(':')[0] == '-' else N[w.split(':')[0]], float(w.split(':')[1]) if ':' in w else 1) for w in s.split()]
# A cat and a hen, found by a search over their settings with whatis.py as the judge (Dec 25, 2026: Meow .91, Chicken .79). The older meow() is a theremin to it.
def glot(f, seed, jit, rough, tilt, noise):
    r=np.random.default_rng(seed); n=len(f); j=np.interp(np.arange(n),np.linspace(0,n,max(4,n//400)),r.normal(0,1,max(4,n//400))); f=f*(1+jit*j); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*ph)*k**-tilt*(k*f<15000) for k in range(1,28)); x=x*(1+rough*np.sin(ph/2)+rough*.5*j); return x+noise*r.normal(0,1,n)
def catmeow(d=.402,f0=450,pk=1.139,end=.945,at=.464,jit=.02,rough=.346,tilt=.526,noise=.527,A=(666,2749),Bf=(1476,1941),C=(492,916),hi=4963,bw=117,seed=713):
    t=T(d)/d; f=np.interp(t,[0,at,1],[f0,f0*pk,f0*end]); x=glot(f,seed,jit,rough,tilt,noise); n=len(x)
    F=lambda p: reson(x,p[0],bw)+.8*reson(x,p[1],bw*1.4)+.4*reson(x,hi,bw*3)
    w=[np.interp(t,[0,at*.6,at],[1,.6,0]),0,np.interp(t,[at+.1,.9],[0,1])]; w[1]=1-w[0]-w[2]
    y=F(A)*w[0]+F(Bf)*w[1]+F(C)*w[2]; y*=np.interp(t,[0,.12,at,.75,1],[0,.55,1,.55,0]); return y/np.abs(y).max()
def clucks(f0=496,d=.058,gap=.291,k=2,last=.227,up=1.937,F1=1108,F2=1692,F3=4411,bw=105,noise=.768,rough=.178,tilt=.24,seed=377,fall=.897):
    r=np.random.default_rng(seed); x=np.zeros(int((k*gap+last+.1)*SR)); p=0
    for i in range(k+1):
        L=last if i==k else d*r.uniform(.8,1.3); t=T(L)/L; f=f0*r.uniform(.9,1.1)*(np.interp(t,[0,.25,1],[1,up,up*fall]) if i==k else np.interp(t,[0,.2,1],[1,1.25,fall])); y=glot(f,seed+i,.02,rough,tilt,noise); y=reson(y,F1,bw)+.8*reson(y,F2,bw*1.3)+.5*reson(y,F3,bw*2); y*=np.interp(t,[0,.08,.5,1],[0,1,.7,0]); q=int(p*SR); y=y/np.abs(y).max()*(1 if i==k else .7); m=min(len(y),len(x)-q); x[q:q+m]+=y[:m]; p+=gap*r.uniform(.75,1.25)
    return x
def sonic(d=2.6, seed=314):
    """A big bang and its rumble, all of noise (from audio_ddl02.py; boom() is a drum machine to the tagger)."""
    q = np.random.default_rng(seed); x = filt(q.normal(0, 1, int(d * SR)), [42.7, 375], 'band') * decay(d, .274, .002); e = int(.105 * SR); x[e:] += .8 * x[:-e].copy(); x += .5 * filt(q.normal(0, 1, int(d * SR)), [40, 160], 'band') * decay(d, .60); return np.tanh(x / np.abs(x).max() * 3)
