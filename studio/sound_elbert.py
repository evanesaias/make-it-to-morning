"""Sounds of Night 50 (an unknown number, on a mountain, at night). `vibe50`: a phone that buzzes in a hand. `ringt50`: its ringtone, the six notes of the light (sound_run.py) on a small marimba, so it has been the light that calls all the time. `far50`: any sound from the other side of a valley. `elb50`: the tune of the film, eighths that are plucked and never rest: in minor for the night, in major for the morning; `lead` plays the six notes over it. `day50`: this morning, a guitar and somebody who whistles. `type50`: thumbs on glass, `sent50`: a message flies away, `door50s`, `card50s`: a rubber stamp."""
from sound_walk import *
from sound_fjord import strings, pizz, hz32, norm
from sound_ridge import guitar
from sound_river import marimba, woodblock
from sound_cave import whispered

LT50 = ((74, .5), (81, 1.5), (79, .5), (76, .5), (77, 1.0), (74, 2.0))      # the six notes of the light: D, up to A, G, E, F, D
def vibe50(d=.40, f=158.0, seed=1, n=2, gap=.10, rattle=.30):
    """The motor in a phone: n short stretches in d seconds, and the glass that rattles against a mitten."""
    m = Mix(d + .08); L_ = (d - gap * (n - 1)) / n; r = np.random.default_rng(seed)
    for i in range(n): t = T(L_); ph = 2 * np.pi * np.cumsum(f * (1 + .05 * np.exp(-t / .03) * -1) * np.ones(len(t))) / SR; y = sum(np.sin(ph * k + k) / k ** .62 for k in range(1, 16)); y = np.tanh(y * .9); z = filt(r.normal(0, 1, len(t)), [2200, 6800], 'band') * (np.sin(ph) > .55); m.add((filt(y, 110, 'high') + rattle * z / (np.abs(z).max() + 1e-9)) * adsr(L_, .012, .030), i * (L_ + gap), 1.0)
    return unit50(m.b)
def unit50(x): return x / (np.abs(x).max() + 1e-9)
def small50(x): """Out of the speaker of a phone."""; x = np.asarray(x); f = lambda y: filt(filt(y, 480, 'high', 2), 7200); return np.stack([f(x[:, i]) for i in (0, 1)], 1) if x.ndim == 2 else f(x)
def ringt50(beat=.34, times=1, up=0, comp=1.0, tail=.5, phone=True):
    """The ringtone."""
    d = 6 * beat; m = Mix(d * times + tail)
    for j in range(times):
        t = j * d
        for k, b in LT50: m.add(marimba(hz32(k + up), .55), t, .9, .1); m.add(marimba(hz32(k + up + 12), .30), t, .22, -.1); t += b * beat
        for i in range(12): m.add(marimba(hz32((62, 69, 65, 69)[i % 4] + up), .28), j * d + i * beat / 2, .30 * comp, -.3)
    y = m.b; return unit50(small50(y) if phone else reverb(y, 1.2, .3, 6000, .2, 5))
def far50(x, cut=1500, wet=.7): x = np.asarray(x); x = x.mean(1) if x.ndim == 2 else x; return unit50(reverb(filt(x, cut), 2.6, .9, 2600, wet, 31))
CH50 = {False: ((38, (62, 69, 65, 69, 74, 69, 65, 69)), (34, (58, 65, 62, 65, 70, 65, 62, 65)), (31, (55, 62, 58, 62, 67, 62, 58, 62)), (33, (57, 64, 61, 64, 67, 64, 61, 64))), True: ((38, (62, 69, 66, 69, 74, 69, 66, 69)), (43, (59, 67, 62, 67, 71, 67, 62, 67)), (40, (59, 64, 67, 64, 71, 64, 67, 64)), (33, (61, 64, 69, 64, 73, 64, 69, 64)))}
def elb50(b0, b1, beat=.44, major=False, plk=1.0, bass_=1.0, tk=.6, lead=None, comp=0.0, kick=0.0, up=0, tail=1.2, seed=1, clap_=0.0, wet=.14):
    """Beats b0 to b1 of the tune, four to a bar. lead: 'marimba', 'glass', 'guitar' or 'whistle' plays the six notes over two bars, then rests for two."""
    m = Mix((b1 - b0) * beat + tail); C = CH50[major]
    for q in range(int(np.ceil(b0 * 2 - 1e-6)), int(b1 * 2)):
        t = (q / 2 - b0) * beat; lo, P = C[(q // 8) % 4]; i = q % 8; m.add(pizz(P[i] + up, .42, seed + q % 7), t, (.62 if i % 4 == 0 else .44) * plk, .28 * (-1) ** q)
        if i in (0, 3, 4) and bass_: m.add(norm(upright(hz32(lo), .5)), t, (.80, 0, 0, .42, .62)[i] * bass_, 0)
        if q % 2 == 0 and tk: m.add(woodblock(1480 if q % 4 else 1120, .05), t, .16 * tk, .2)
        if comp and i in (2, 6): [m.add(norm(guitar(hz32(n), .8, seed + n, .4)), t + .012 * j, .20 * comp, -.2 + .1 * j) for j, n in enumerate((P[0], P[2], P[4]))]
        if kick and i in (0, 4): m.add(drum(62, .28), t, .55 * kick)
        if clap_ and i in (2, 6): m.add(clap(), t, .26 * clap_)
    if lead:
        for bar in range(int(b0 // 16), int(b1 // 16) + 1):
            t = (bar * 16 - b0) * beat; V = {'marimba': lambda k, d: marimba(hz32(k), .7), 'glass': lambda k, d: glass(hz32(k + 12), 1.6), 'guitar': lambda k, d: norm(guitar(hz32(k), 1.6, k, .5)), 'whistle': lambda k, d: whistle(hz32(k), d * .92, k)}[lead]
            for k, b in LT50 + (((78, .5), (81, 1.5), (83, .5), (81, .5), (78, 1.0), (74, 2.0)) if major else ()):
                k_ = k + (1 if major and k == 77 else 0)
                if -1e-6 <= t < (b1 - b0) * beat: m.add(norm(V(k_, b * beat)), t, .52, .05)
                t += b * beat
    return reverb(m.b, 1.4, .4, 5600, wet, 17 + seed)[:int(((b1 - b0) * beat + tail) * SR)]
def day50(b0, b1, beat=.40, whist=1.0, tail=.8):
    """This morning: a guitar that has slept well, and he whistles."""
    m = Mix((b1 - b0) * beat + tail); C = ((50, 57, 62, 66), (55, 59, 62, 67), (52, 59, 64, 67), (57, 61, 64, 69)); TN = ((0, 78, 1), (1, 81, .5), (1.5, 78, .5), (2, 74, 1), (3, 76, 1), (4, 79, 1), (5, 83, .5), (5.5, 79, .5), (6, 74, 2), (8, 76, 1), (9, 79, .5), (9.5, 83, .5), (10, 81, 1), (11, 79, 1), (12, 76, 1), (13, 73, 1), (14, 69, 2))
    for q in range(int(np.ceil(b0 * 2 - 1e-6)), int(b1 * 2)):
        t = (q / 2 - b0) * beat; P = C[(q // 8) % 4]
        if q % 4 == 0: m.add(norm(guitar(hz32(P[0] - 12), 1.0, q, .5)), t, .62, -.1)
        elif q % 2 == 0 or q % 8 == 7: [m.add(norm(guitar(hz32(n), .6, q + n, .42)), t + .010 * j, .26, .1 * j - .1) for j, n in enumerate(P[1:])]
    if whist: [m.add(norm(whistle(hz32(k + 0), L_ * beat * .92, 3 + k)), ((a + 16 * r_) - b0) * beat, .40 * whist, .15) for r_ in range(int(b1 // 16) + 1) for a, k, L_ in TN if b0 - 1e-6 <= a + 16 * r_ < b1 - .2]
    return reverb(m.b, 1.1, .3, 6000, .12, 9)[:int(((b1 - b0) * beat + tail) * SR)]
def type50(n=6, gap=.085, seed=1):
    """Two thumbs on glass."""
    r = np.random.default_rng(seed); m = Mix(n * gap + .15); t = 0.0
    for i in range(n): m.add(filt(r.normal(0, 1, int(.012 * SR)), [900, 5200], 'band') * np.exp(-T(.012)[:int(.012 * SR)] / .003), t, r.uniform(.6, 1), r.uniform(-.2, .2)); m.add(blip(r.uniform(560, 720), .02), t, .10); t += gap * r.uniform(.7, 1.35)
    return unit50(m.b)
def sent50(d=.42):
    """Off it goes."""
    t = T(d); n = np.random.default_rng(4).normal(0, 1, len(t)); y = filt(n, [500, 3200], 'band') * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.6 * .5 + np.sin(2 * np.pi * np.cumsum(420 + 1100 * (t / d) ** 1.5) / SR) * np.exp(-((t - d * .45) / (d * .30)) ** 2) * .55; return unit50(reverb(y, .8, .2, 6000, .15, 3))
def card50s():
    """A rubber stamp on paper, on a desk."""
    m = Mix(.5); m.add(thump(78), 0, .9); m.add(filt(np.random.default_rng(2).normal(0, 1, int(.05 * SR)), [260, 2600], 'band') * np.exp(-T(.05)[:int(.05 * SR)] / .012), 0, .8); m.add(rub(.10, 500, 2400), .12, .20); return unit50(m.b)
