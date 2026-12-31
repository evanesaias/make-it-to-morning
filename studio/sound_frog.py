"""Sounds of Night 52 (a wood frog, and Kyle's teeth). `teeth52`: teeth that chatter, one click for every time his mouth shuts in the picture; they are the shaker of the tune, and when he stops shivering the tune has no beat any more. `guiro52`: the wooden frog that one strokes with a stick, the only instrument it approves of. `tune52`: a dry little tune for clarinet, bass and plucked strings, in minor in October and in major in April; `when` gives every beat its own time, so it can freeze while it plays. `quack52`: what a wood frog really says. `freeze52`: everything stops. `thaw52`, `tongue52`, `fly52`, `steps52`, `applause52`."""
from sound_walk import *
from sound_fjord import strings, pizz, hz32, norm, cellos
from sound_river import woodblock, marimba
from sound_tide import clar
from sound_run import LIGHT, lighttune
from sound_plumb import quack47
from sound_lake import frostgrow, thincrack
from sound_tent import rustle
TB52 = .0909; Q52 = TB52 * 4      # one bite, and one beat of the tune
def tooth52(seed=1, k=1.0):
    """Two rows of teeth meet, once."""
    r = np.random.default_rng(seed); n = int(.050 * SR); w = r.normal(0, 1, n); f = k * r.uniform(.95, 1.06); y = reson(w * np.exp(-np.arange(n) / SR / .0016), 2150 * f, 210) + .8 * reson(w * np.exp(-np.arange(n) / SR / .0012), 3650 * f, 320) + .45 * reson(w * np.exp(-np.arange(n) / SR / .0020), 1180 * f, 160); return norm(y * np.exp(-np.arange(n) / SR / .011))
def teeth52(t0, d, g=1.0, acc=(1.0, .55, .80, .55), k=1.0):
    """From the second t0 of the film on, in step with his mouth."""
    m = Mix(d + .2); i = int(np.ceil(t0 / TB52 - 1e-6))
    while i * TB52 < t0 + d - .01: m.add(tooth52(1 + i % 9, k), i * TB52 - t0, g * acc[i % 4], (-.18, .18)[i % 2]); i += 1
    return m.b
def guiro52(d=.20, up=True, seed=1, rate=74.0, k=1.0):
    """A stick along the back of a wooden frog."""
    r = np.random.default_rng(seed); n = int((d + .06) * SR); y = np.zeros(n); t = 0.0
    while t < d: i = int(t * SR); u = t / d; q = r.normal(0, 1, 260) * np.exp(-np.arange(260) / 34) * (.55 + .6 * u); m = min(260, n - i); y[i:i + m] += q[:m]; t += 1 / (rate * (1 + (.55 * u if up else -.35 * u)) * r.uniform(.94, 1.06))
    return norm(reson(y, 640 * k, 120) + .9 * reson(y, 1330 * k, 190) + .5 * reson(y, 2500 * k, 380))
def quack52(n=1, seed=3, k=1.22): return quack47(n, seed, .30, k)
def freeze52():
    """The whole world at once."""
    m = Mix(2.4); m.add(norm(filt(np.asarray(crackle_ice(.22, 5)), 5200)), 0, .45); m.add(norm(needles52(.7, 1, 90)) * np.linspace(1, 0, int(.7 * SR)), .02, .5, .2); [m.add(glass(m2(k), 2.0), .004 * i, .30, (-.5, .5)[i % 2]) for i, k in enumerate((98, 93, 89, 86))]; m.add(norm(clink(3300)), 0, .5); return m.b
def needles52(d, seed=4, dens=60):
    """Ice that grows: tiny glassy ticks, no two alike (`frostgrow` with its hard clicks was a firecracker to the tagger)."""
    r = np.random.default_rng(seed); n = int(d * SR); y = np.zeros(n + 6000)
    for _ in range(int(dens * d)): t = d * r.random() ** .7; f = r.uniform(3800, 9000); L_ = int(r.uniform(.012, .05) * SR); q = np.sin(2 * np.pi * f * np.arange(L_) / SR + r.uniform(0, 6)) * np.exp(-np.arange(L_) / (L_ * .22)) * r.uniform(.05, .5) ** 1.5; i = int(t * SR); y[i:i + L_] += q
    return norm(y[:n])
def fly52(d, seed=2):
    """Small, and it does not know yet."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; f = 212 * (1 + .10 * np.sin(2 * np.pi * 1.9 * t) + .05 * np.sin(2 * np.pi * 4.3 * t + 1)); ph = np.cumsum(f) / SR; y = 2 * (ph % 1) - 1; return norm(filt(y, [380, 5200], 'band') * (.75 + .25 * np.sin(2 * np.pi * 23 * t)) + .04 * r.normal(0, 1, n))
def tongue52():
    """Out, and back with something on it."""
    m = Mix(1.0); m.add(p49(slide_whistle(360, 1500, .085)), 0, .55); m.add(p49(pop(980)), .075, .8); m.add(p49(slide_whistle(1300, 330, .14)), .15, .40); m.add(p49(np.asarray(gulps(1))), .36, 1.0); return m.b
def steps52(n, gap=.36, seed=1, size=1.0):
    """Shoes on wet leaves and moss."""
    m = Mix(n * gap + .7)
    for i in range(n): m.add(norm(leaves(.26, 249 + seed + i, 120)), i * gap, .8 + .1 * (i % 2), (-.2, .2)[i % 2]); m.add(norm(filt(white(.09), [180, 900], 'band') * decay(.09, .022)), i * gap + .012, .30)
    return m.b
def bigstep52(seed=1):
    """A shoe comes down next to somebody who is three inches tall."""
    m = Mix(1.4); m.add(boom(1.1, 44), 0, .8); m.add(norm(under(white(.12), 520) * np.linspace(1, 0, int(.12 * SR)) ** 2), 0, .7); m.add(norm(leaves(.5, 249 + seed, 150)), .03, .55); return m.b
def applause52(d=.9, seed=4, n=26):
    """Very small hands."""
    r = np.random.default_rng(seed); m = Mix(d + .3)
    for i in range(n): m.add(filt(clap(), 900, 'high'), d * r.random() ** .8, r.uniform(.25, .8), r.uniform(-.7, .7))
    return m.b
# ---- the tune ----
MEL52 = {0: 62, 2: 65, 4: 69, 6: 68, 7: 69, 9: 65, 11: 62, 16: 62, 18: 65, 20: 70, 22: 69, 23: 67, 25: 64, 27: 61, 32: 69, 34: 72, 36: 74, 38: 73, 39: 74, 41: 69, 43: 65, 48: 67, 49: 69, 50: 70, 51: 67, 52: 64, 54: 61, 56: 62}      # eighths; it hangs on 54, one note before home
CHO52 = ((38, 45, (62, 65, 69)), (38, 41, (62, 65, 69)), (43, 38, (62, 67, 70)), (45, 40, (61, 64, 67)), (38, 45, (62, 65, 69)), (41, 36, (60, 65, 69)), (43, 45, (62, 67, 70)), (38, 33, (62, 65, 69)))
def maj52(m): return m + 1 if m % 12 in (5, 10, 0) else m
def lead52(kind, m, d, seed=1):
    if kind == 'clar': return norm(clar(hz32(m), max(.10, d), bright=.55, seed=seed))
    if kind == 'marimba': return norm(marimba(hz32(m), .8))
    if kind == 'glass': return norm(glass(hz32(m + 12), 2.4))
    if kind == 'mbox': return norm(mbox(hz32(m + 12), 1.6))
    if kind == 'pizz': return pizz(m, .5, seed)
    return norm(uke(hz32(m), .8, m))
def tune52(b0, b1, lead=('clar',), major=False, bass_=1.0, comp=1.0, gu=.0, up=0, when=None, wet=.12, tail=1.0, seed=1, stac=.62):
    """Beats b0 to b1 (8 bars of four are one round). when(b): the second at which beat b falls, counted from b0."""
    W_ = when or (lambda b: (b - b0) * Q52); m = Mix(W_(b1) + tail + .6); mj = maj52 if major else (lambda q: q)
    for b in range(int(np.ceil(b0 - 1e-6)), int(np.ceil(b1 - 1e-6))):
        t = W_(b); q = W_(b + 1) - t; lo, hi, P = CHO52[(b // 4) % 8]
        if bass_ and b % 2 == 0: m.add(norm(upright(hz32(mj(lo if b % 4 == 0 else hi)), min(.62, q * 1.5))), t, .80 * bass_)
        if comp and b % 2 == 1: [m.add(norm(uke(hz32(mj(n)), .34, seed + n)), t + .007 * i, .22 * comp, -.25 + .16 * i) for i, n in enumerate(P)]
        if gu and b % 8 == 7: m.add(guiro52(.15, True, 3 + b), t, .34 * gu, .3); m.add(guiro52(.07, False, 5 + b), t + q * .5, .26 * gu, .3)
    for e in range(int(np.ceil(b0 * 2 - 1e-6)), int(np.ceil(b1 * 2 - 1e-6))):
        k = MEL52.get(e % 64)
        if k is None or not lead: continue
        t = W_(e / 2); q = W_(e / 2 + .5) - t; nx = next((j for j in range(1, 9) if (e + j) % 64 in MEL52), 4); [m.add(lead52(w, mj(k) + up, q * min(nx, 3) * stac, seed + e), t, .55, .10) for w in lead]
    return reverb(m.b, 1.2, .3, 6000, wet, 31 + seed)[:int((W_(b1) + tail) * SR)]
if __name__ == '__main__':      # python3 sound_frog.py out.wav: everything once
    import sys
    m = Mix(16); m.add(teeth52(0, 1.4), 0, .5); m.add(guiro52(), 1.7, .5); m.add(guiro52(.09, False), 1.95, .5); m.add(quack52(2), 2.4, .6); m.add(freeze52(), 3.4, .5); m.add(fly52(.8), 5.4, .3); m.add(tongue52(), 6.3, .5); m.add(steps52(3), 7.5, .5); m.add(applause52(), 9.0, .4); m.add(tune52(0, 15), 10.2, .4); sf.write(sys.argv[1], m.b / np.abs(m.b).max() * .9, SR)
