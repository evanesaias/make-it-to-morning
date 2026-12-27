"""Sounds of Long 5: a pay phone, the notes behind its buttons, a robot's hold music and what becomes of it.
"Please Hold" is our own tune in F. Its first leap (F up to D) is as wide as the leap between the two notes of the button 1 (697 and 1209 Hz)."""
from sound import *
from sound_more import *
from sound_raft import hz, on_radio
from sound_ridge import guitar
LOW_, HIGH_ = dict(zip('123456789*0#', (697, 697, 697, 770, 770, 770, 852, 852, 852, 941, 941, 941))), dict(zip('123456789*0#', (1209, 1336, 1477) * 4))
def key_tone(ch, d=.2): return (tone(LOW_[ch], d) + tone(HIGH_[ch], d)) * adsr(d, .004, .012) * .5
def phonebell(d=1.0, seed=3):
    """The bell of an old pay phone: two brass bowls and a clapper that goes twenty times a second."""
    r = np.random.default_rng(seed); x = np.zeros(int((d + 1.0) * SR)); i = 0
    while i / 21 < d:
        f = (1165, 1480)[i % 2]; y = sum(a * tone(f * m, .8) * decay(.8, q, .0006) for m, a, q in ((1, 1, .16), (2.41, .50, .08), (3.9, .30, .045), (5.6, .16, .02))); y[:int(.004 * SR)] += filt(r.normal(0, 1, int(.004 * SR)), 2500, 'high') * .5; k = int((i / 21 + r.normal(0, .0015)) * SR) if i else 0; m = min(len(y), len(x) - k); x[k:k + m] += y[:m] * r.uniform(.85, 1); i += 1
    return x / np.abs(x).max()
def fardist(x, cut=1400, wet=.55): y = filt(filt(np.asarray(x) if np.asarray(x).ndim == 1 else np.asarray(x).mean(1), cut), 260, 'high'); return reverb(y, 2.4, .7, 2400, wet, 17)
def earpiece(x): return np.tanh((filt(x, [380, 3300], 'band') + .30 * filt(x, [1500, 3300], 'band')) * 2.6) / 2.6      # out of the receiver
def handpiece(x): y = np.stack([earpiece(x[:, 0]), earpiece(x[:, 1])], 1) if x.ndim == 2 else earpiece(x); return y
def linehum(d): t = T(d); return (.5 * np.sin(2 * np.pi * 60 * t) + .35 * np.sin(2 * np.pi * 180 * t) + .2 * np.sin(2 * np.pi * 300 * t)) * .4 + filt(white(d), [500, 3000], 'band') * .22 + crackle(d, 5) * .5
def pickup5(): return np.concatenate([click(900) * 1.3, np.zeros(int(.05 * SR)), knock(360, .10) * .8, np.zeros(int(.04 * SR)), click(1500)])
def hangup5(): return np.concatenate([knock(260, .10), click(1100) * 1.2, np.zeros(int(.05 * SR)), knock(180, .16) * .6])
def coyote(f=604.5, d=1.6, seed=1):
    """One coyote. Its howl is one octave below the note of the phone, and its first overtone (1209 Hz) is what the phone hears. Rough and full of overtones: a pure one is a siren to the tagger."""
    r = np.random.default_rng(seed); t = T(d); u = t / d; fr = f * (.55 + .45 * ease_(t / .22)) * (1 - .35 * np.clip((u - .72) / .28, 0, 1) ** 1.3) * (1 + .02 * np.sin(2 * np.pi * .7 * t + seed)) * (1 + .08 * filt(r.normal(0, 1, len(t)), 14)); ph = 2 * np.pi * np.cumsum(fr) / SR
    y = sum(a * np.sin((k + 1) * ph + k) for k, a in enumerate((1, .8, .55, .4, .3, .2, .12))); y = y + .7 * reson(y, 1209, 600) + .18 * filt(r.normal(0, 1, len(t)), [f * .8, f * 4], 'band'); y = y * np.clip(t / .08, 0, 1) * np.clip((d - t) / (d * .2), 0, 1); return y / np.abs(y).max()
def yaps(n_=8, seed=4, f=520.0):
    """The quick barks in between. Without them nobody hears coyotes."""
    r = np.random.default_rng(seed); x = np.zeros(int((n_ * .22 + .5) * SR)); t = 0
    for i in range(n_): y = bark(.12, f * r.uniform(.85, 1.2), seed + i, 1.7); y = y / np.abs(y).max(); k = int(t * SR); m = min(len(y), len(x) - k); x[k:k + m] += y[:m] * r.uniform(.6, 1); t += r.uniform(.13, .24)
    return x
def threecoys(d, seed=7, wet=.24, yap=11, at=.2):
    x = np.zeros((int((d + .9) * SR), 2))
    for i, p in enumerate((-.35, .4, .05)): y = coyote(604.5 * (1, .99, 1.01)[i], max(.4, d - .16 * i), i + seed); k = int(.12 * i * SR); m = min(len(y), len(x) - k); x[k:k + m, 0] += y[:m] * (1 - p); x[k:k + m, 1] += y[:m] * (1 + p)
    if yap: y = yaps(yap, seed + 1); k = int(at * d * SR); m = min(len(y), len(x) - k); x[k:k + m] += y[:m, None] * .9
    x = reverb(x, 1.8, .5, 4000, wet, 23); return x / np.abs(x).max()
def mouthwhistle(f, d, seed=1): y = whistle(f, d, seed, .97); return reverb(y, .9, .25, 5000, .22, 15)
def desertwind(d, k=0):
    r = np.random.default_rng(700 + k); m = int(d * SR); tt = np.arange(m) / SR; g = np.clip(.45 + .32 * np.sin(tt * .8 + k) * np.sin(tt * .34 + 1.3) + .2 * np.sin(tt * 1.9 + 2 * k), 0, 1.4); c = 480 + 160 * np.sin(tt * .5 + k); out = []
    for q in (0, 1): w = r.normal(0, 1, m); y = filt(w, [150, 600], 'band') * g + .22 * reson(w, 430 + 60 * q, 90) * np.clip(g - .2, 0, 1) + filt(w, [2400, 6000], 'band') * .05 * np.clip(g - .4, 0, 1); out.append(y)
    x = np.stack(out, 1); return x / (np.abs(x).max() + 1e-9)
def cicadas(d, k=0): t = T(d); y = sum(np.sin(2 * np.pi * 3600 * (1 + .02 * i) * t + i + k) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 30 * (1 + .03 * i) * t))) for i in range(4)) * (.65 + .35 * np.sin(2 * np.pi * .21 * t + k)) + .3 * filt(white(d), [2900, 4300], 'band'); return y / np.abs(y).max()
def heatday(d, k=0): return desertwind(d, k + 20) * .5 + (cicadas(d, k) * .30)[:, None]

# ---------------- "Please Hold", in F: (beat, length, midi), eight bars of four ----------------
HOLD5 = [(0, 1, 65), (1, 1.5, 74), (2.5, .5, 72), (3, 1, 69), (4, 1.5, 72), (5.5, .5, 69), (6, 2, 65), (8, 1, 67), (9, 1.5, 70), (10.5, .5, 69), (11, 1, 67), (12, 1.5, 69), (13.5, .5, 67), (14, 2, 64),
         (16, 1, 65), (17, 1.5, 74), (18.5, .5, 72), (19, 1, 69), (20, 1, 72), (21, 1, 74), (22, .5, 77), (22.5, 1.5, 76), (24, 1, 74), (25, .5, 70), (25.5, .5, 69), (26, 1, 67), (27, 1, 64), (28, 3, 65)]
CH5 = ((41, (57, 60, 62, 65)), (38, (57, 60, 65)), (43, (58, 62, 65)), (36, (58, 60, 64)), (41, (57, 60, 62, 65)), (38, (54, 60, 62)), (43, (58, 62, 65)), (41, (57, 60, 65)))
DARK = {4: 3, 9: 8}      # E and A a half step lower: the same tune at night
def please_hold(b0=0, b1=32, beat=.46, style='cheap', shift=0, up=0):
    """The tune from beat b0 to b1. style: cheap (what comes out of the phone), west (a lonely guitar, in minor), slow (guitar and electric piano, major, soft), sneak (plucked, on tiptoe), full (everybody), whis (somebody whistles), box (music box)."""
    D = (b1 - b0) * beat; x = np.zeros((int((D + 3.0) * SR), 2)); dark = style in ('west', 'sneak', 'whis')
    def nt(m): return m + shift + (-1 if dark and (m % 12) in DARK else 0)
    def put(y, b, g=1.0, pan=0.0):
        i = int((b - b0) * beat * SR); m = min(len(y), len(x) - i)
        if m > 0 and i >= 0: y = np.stack([y * min(1, 1 - pan), y * min(1, 1 + pan)], 1) if y.ndim == 1 else y; x[i:i + m] += y[:m] * g
    for bar in range(int(b0 // 32) * 32, int(b1) + 32, 32):
        for q, d, m in HOLD5:
            b = bar + q
            if not b0 - .01 <= b < b1 - .01: continue
            f = hz(nt(m)); L_ = d * beat
            if style == 'cheap': y = fm(f, max(.25, L_ * 1.05), 1.6, 2.0, .30) + .35 * np.sign(np.sin(2 * np.pi * f * T(max(.25, L_ * 1.05)))) * .4; put(y / np.abs(y).max() * adsr(len(y) / SR, .008, .05), b, .80)
            elif style == 'west': put(reverb(guitar(f / 2, max(1.6, L_ + 1.0), int(b) % 9 + 1), 2.0, .6, 3800, .55, 19), b, .75, -.1)
            elif style == 'whis': put(whistle(f, L_ * .95, int(b)) * .6, b, .5)
            elif style == 'box': put(mbox(f * 2, 1.5), b, .40, .1)
            elif style == 'sneak': put(pluck(f / 2, max(.3, L_), 2200), b, .62, -.15)
            elif style == 'slow': put(guitar(f / 2, max(1.4, L_ + .8), int(b) % 9 + 1), b, .50, -.15); put(epiano(f, max(1.2, L_ + .6)), b, .16, .2)
            elif style == 'full': put(guitar(f / 2, max(1.0, L_ + .5), int(b) % 9 + 1, .55), b, .50, -.25); put(vibes(f, max(.6, L_ + .3)), b, .34, .25); put(whistle(f, L_ * .92, int(b)) * .6, b, .22)
        for k, (r_, ch) in enumerate(CH5):
            b = bar + 4 * k; rf = hz(nt(r_)); cf = [hz(nt(m)) for m in ch]
            if b >= b1 or b + 4 <= b0: continue
            ok = lambda q: b0 - .01 <= q < b1 - .01
            if style == 'cheap':
                for q in (0, 1.5, 2, 3.5): ok(b + q) and put(bass(rf * 2, .22) * .5, b + q, .55)
                for q in (.5, 1.5, 2.5, 3.5): ok(b + q) and put(sum(np.sign(np.sin(2 * np.pi * f * T(.13))) for f in cf) * decay(.13, .05) * .06, b + q, .9, .1)
                for q in range(8): ok(b + q / 2) and put(filt(white(.05), 6000, 'high') * decay(.05, .012), b + q / 2, .16 if q % 2 else .10, .2)
                for q in (1, 3): ok(b + q) and put(filt(white(.12), [900, 5200], 'band') * decay(.12, .03) + tone(190, .12) * decay(.12, .02) * .6, b + q, .26)
                for q in (0, 2): ok(b + q) and put(sweep(150, 52, .16) * decay(.16, .05), b + q, .42)
            elif style in ('west', 'whis'): ok(b) and put(pad([rf, *[f / 2 for f in cf[:3]]], 4 * beat + .5, .5, .7, 620, .004), b, .30); style == 'west' and ok(b) and put(guitar(rf, 2.4, k + 1), b, .34, .1)
            elif style == 'sneak':
                for q in (0, 2): ok(b + q) and put(upright(rf * (1 if q == 0 else 1.5), .5, k), b + q, .50)
                for q in (1, 3): ok(b + q) and put(sum(pluck(f, .22, 1500) for f in cf[:3]) / 3, b + q, .30, .25)
                for q in range(4): ok(b + q + .5) and put(shaker(.10, .10, (1,)), b + q + .5, .10, -.3)
            elif style in ('slow', 'box'): ok(b) and put(pad([rf, *[f / 2 for f in cf]], 4 * beat + .6, .5, .9, 900, .004), b, .34); [ok(b + q) and put(epiano(cf[i % len(cf)], 1.8), b + q, .16, -.3 + .2 * i) for i, q in enumerate((0, 1, 2, 3))] if style == 'slow' else None
            elif style == 'full':
                for q in (0, 1.5, 2, 3.5): ok(b + q) and put(upright(rf * (2 if q == 3.5 else 1), .5, k), b + q, .62)
                for q in (1, 3): ok(b + q) and put(strum([f for f in cf], .7, True, .014, k), b + q, .26, .3); ok(b + q) and put(clap(), b + q, .20, -.1)
                for q in range(8): ok(b + q / 2) and put(shaker(.10, .10, (1,)), b + q / 2, .14 if q % 2 else .07, -.35)
                ok(b) and put(pad([rf * 2, *cf], 4 * beat + .4, .15, .5, 1500, .004), b, .22)
                for q in (0, 2): ok(b + q) and put(thump(58), b + q, .34)
    return x
