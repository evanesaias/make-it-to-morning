"""Sound for Long 2. Five towers, five notes: every light has its own pitch and its own instrument, and the list BL that switches the lights in the picture plays them here.
One D3 (a bow on a low string), Two A4 (a harmonica in a hurry), Three F#4 (an electric piano: you), Four D5 with a small E5 for her bow (vibraphone), Five B3 (a pure tone, steady).
The tune is the five of them saying OK together: F# D A, D' e' B in the rhythm - - -  - . -. When a tower goes dark its note is missing from the tune.
The bass taps OK on the first two nights. From night three on it taps GO. Nobody says so until night five."""
from sound import *
from sound_more import *
import L2 as E
from L2_base import BL, FLASH, T_GO, T_LAST, T_OUT, T_MIR, T_REP, T_BOOM, Z, sig, morse
A, S0, S1, CS = E.A, E.S0, E.S1, E.CS
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = LongMix(TOT), LongMix(TOT), LongMix(TOT), LongMix(TOT)
nar = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
EFFECT['hush'] = nar; GAIN['hush'] = .97; ROOM['hush'] = ROOM['narrator']; GAIN['five'] = 1.10; ROOM['five'] = (1.0, .26, 4600, .10)
EFFECT['dispatcher'] = lambda x: np.tanh((filt(x, [330, 3900], 'band') + .35 * filt(x, [1800, 3900], 'band')) * 3.2) / 3.2; GAIN['dispatcher'] = .96
def mend_h2():
    """The recorded "On night two" is heard as "A night two". Only that first half second comes from another take, joined where the t of "night" closes the mouth."""
    import os; f, k = 'audio/L2/h2.wav', 'audio/L2/h2_first.wav'
    if os.path.exists(k): return
    x, sr = sf.read(f); sf.write(k, x, sr); x = resample_poly(x, SR, sr); a = spoken('L2', 'on_night', 'On, night two, only three do.', 'am_michael', 1.15); i = np.nonzero(np.abs(a) > .012)[0][0]; a = a[max(0, i - 480):]
    j, c = int(.385 * SR), int(.012 * SR); lv = lambda y: np.sqrt((y[:j] ** 2).mean()); a = a[:j + c] * lv(x) / lv(a); w = np.linspace(0, 1, c); y = x.copy(); y[:j] = a[:j]; y[j:j + c] = a[j:j + c] * (1 - w) + x[j:j + c] * w; sf.write(f, y, SR)
mend_h2(); vox = put_voices(E, V); del vox
ST = {}
for (a, f), b in zip(E.SHOTS, E.STARTS[1:]): ST.setdefault(f.__name__, []).append((a, b))
st = lambda name, k=0: ST[name][k]
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
S16 = .13      # one sixteenth. A dash is three of them, a dot is one: the whole score is written in Morse

# ---------------- the beds, by shot ----------------
wind = dict(s_five=.30, s_people=.20, s_nineblink=.10, s_fourback=.32, s_three=.36, s_two=.42, s_onelight=.52, s_wont=.12, s_title=.35, card1=.35, s_fillin=.26, s_howhard=.08, s_climb=.45, s_room=.10, s_nocurt=.10, s_down=.6, s_nine1=.36, s_send1=.10, s_dark1=.34, s_who1=.26, s_who2=.26, s_who4=.26, s_who5=.26, s_faces=.12, s_sleep=.30,
            card2=.8, s_clouds=.5, s_switch=.16, s_plug=.12, s_windows=.30, s_leaves=.2, s_glass=.12, s_onstool=.2, s_flash1=.6, s_count1=.6, s_next=.2, s_strike=.5, s_capfloat=.05, s_cables=.7, s_dead=.2, s_thirty=.16, s_strikes=.08, s_smolder=.18, s_roll2=.36, s_glow=.30, s_again=.10, s_goodnight=.12,
            card3=.3, s_smokeval=.12, s_notsmoke=.16, s_count11=.24, s_ten=.28, s_aim=.14, s_below=.22, s_goodfire=.2, s_cross=.06, s_right=.10, s_nine3=.14, s_twodark=.4, s_fourfive=.34, s_threelong=.10, s_calm=.38, s_tomorrow=.14,
            card4=.4, s_sea=.30, s_island=.26, s_bandana=.10, s_cloth=.08, s_n95=.08, s_poster4=.06, s_items=.06, s_nine4=.36, s_fourdark=.42, s_leaves5=.34, s_hours=.12, s_ceilblink=.14,
            card5=.45, s_decide=.14, s_down5=.4, s_bend=.25, s_hill=.3, s_way1=.08, s_boots5=.18, s_wait5=.45, s_clear=.8, s_still=.36, s_pencilup=.10, s_write=.06, s_compare=.05, s_jacket=.05, s_recall4=.3, s_recall3=.3, s_yougo=.12, s_youfirst=.3,
            s_side5=.3, s_radio5=.08, s_heli5=.35, s_door5=.08, s_look5=.08, s_lightcan=.36, s_pack5=.08, s_aslong=.36, s_house=.16, s_onething=.12, s_off=.12, s_black=.5, s_come=.16, s_lastok=.46, s_steps5=.36, s_rocks5=.36, s_bare=.34, s_trees5=.4, s_sparks5=.7, s_wet=.2,
            s_shore1=.20, s_torch1=.18, s_vigil=.22, s_dies=.16, s_sunrise=.10, s_mirror6=.06, s_first=.05, s_onlysun=.05, s_make=.05, s_flashm=.07, s_reply=.08, s_joy=.08, s_gym1=.0, s_bath=.0, s_end=.10)
fireb = dict(s_onelight=.35, s_goodfire=.9, s_nine3=.05, s_fourfive=.05, s_calm=.22, s_tomorrow=.12, card4=.10, s_nine4=.16, s_fourdark=.18, s_leaves5=.18, s_hours=.07, s_ceilblink=.05, card5=.35, s_bend=.45, s_hill=.55, s_way1=.35, s_wait5=.05, s_clear=.30, s_still=.24, s_pencilup=.08, s_write=.05, s_recall4=.1, s_yougo=.10, s_youfirst=.2,
             s_heli5=.14, s_lightcan=.22, s_aslong=.34, s_house=.16, s_onething=.12, s_off=.14, s_black=.42, s_come=.14, s_lastok=.32, s_steps5=.40, s_rocks5=.42, s_bare=.32, s_trees5=.8, s_sparks5=.55, s_wet=.25, s_shore1=.12, s_torch1=.08, s_vigil=.08, s_dies=.03)
rain_o = dict(card2=.55, s_clouds=.10, s_flash1=.85, s_count1=.85, s_strike=.9, s_cables=.85)      # rain on us ...
rain_i = dict(s_clouds=.10, s_switch=.5, s_plug=.5, s_windows=.75, s_leaves=.7, s_glass=.45, s_onstool=.7, s_next=.65, s_capfloat=.10, s_dead=.6, s_thirty=.34)      # ... and on the roof
crick = dict(s_nine1=.5, s_send1=.22, s_dark1=.6, s_who1=.35, s_who2=.35, s_who4=.35, s_who5=.35, s_faces=.3, s_sleep=.55, s_roll2=.4, s_glow=.4, s_again=.16, s_goodnight=.22, s_nine3=.16, s_end=.42)
lap = dict(s_wet=.35, s_shore1=.62, s_torch1=.58, s_vigil=.55, s_dies=.4, s_sunrise=.65, s_mirror6=.25, s_onlysun=.2, s_make=.25, s_flashm=.55, s_reply=.6, s_joy=.6)
room7 = {k: .5 for k in ST if ST[k][0][0] > S0('n7a') - .6 and k != 's_end'}; room7.update(s_gym1=1.0, s_bath=.8, s_lightsoff=.9)
for _, f_ in E.SHOTS: wind.setdefault(f_.__name__, .07)
tt = np.arange(n) / SR
def lay(levels, src, g, chunk=20.0):
    """A bed that follows the shots. src(seconds, seed) -> samples; only made where somebody hears it."""
    c = by_shot(E, levels).astype(np.float32); on = np.nonzero(c > 1e-4)[0]
    if not len(on): return
    t0, t1 = on[0] / SR, on[-1] / SR; a = t0; k = 0
    while a < t1:
        i, j = int(a * SR), min(n, int((a + chunk) * SR) + int(.4 * SR))
        if c[i:j].max() > 1e-4:
            y = np.asarray(src((j - i) / SR + .02, k)); y = np.stack([y, np.roll(y, 211)], 1) if y.ndim == 1 else y; y = y[:j - i].astype(np.float32); m = len(y); e = np.ones(m, np.float32); q = int(.4 * SR); e[:q] = np.linspace(0, 1, q) if k else 1; e[-q:] *= np.linspace(1, 0, q) if j < n else 1; B.b[i:i + m] += y * (c[i:i + m] * e * g)[:, None]
        a += chunk; k += 1
for ch in (0, 1):
    wc = by_shot(E, wind).astype(np.float32); w = white(TOT)[:n]; g = .58 + .30 * np.sin(tt * .7 + ch) * np.sin(tt * .29 + 1) + .18 * np.sin(tt * 1.9 + 2 * ch); B.b[:, ch] += (wc * g * (filt(w, [110, 480], 'band') * .34 + filt(w, [650, 2100], 'band') * .085 * (.5 + .5 * np.sin(tt * .53 + 2 * ch)))).astype(np.float32); del w, g
del wc, tt
fire1 = lambda d, seed, dens: np.tanh(housefire(d, seed, 1.0, dens) / 2.6) * 2.6      # near, but no single crack louder than a word
NEAR = ('s_goodfire', 's_bend', 's_hill', 's_trees5', 's_rocks5', 's_steps5', 's_onelight', 's_way1', 's_sparks5'); lay({k: v for k, v in fireb.items() if k in NEAR}, lambda d, k: fire1(d, 93 + k, 12), .34); lay({k: v for k, v in fireb.items() if k not in NEAR}, lambda d, k: filt(housefire(d, 113 + k, .22, 7), 1500), .36); lay(rain_o, lambda d, k: rainfall(d, 21 + k), .34); lay(rain_i, lambda d, k: rain_in(d, 31 + k), .58); lay(crick, lambda d, k: crickets(d, 4 + k, 4), .16); lay(lap, lambda d, k: lakeshore(d, 5 + 7 * k), .22); lay(room7, lambda d, k: filt(tone(60, d, (1, .5, .4, .25, .2)), 380) * .05 + filt(white(d), [90, 500], 'band') * .12, .10)

# ---------------- small sounds ----------------
def thud(t, g=.5, f=60, pan=0): X.add(thump(f), t, g, pan); X.add(filt(white(.12), [150, 1200], 'band') * decay(.12, .03), t, g * .5, pan)
def slam(t, g=.6): X.add(boom(1.4, 50), t, g); X.add(filt(white(.2), [200, 1800], 'band') * decay(.2, .04), t, g * .5)
def cloth(t, g=.22, d=.4, pan=0): X.add(filt(white(d), [250, 2600], 'band') * adsr(d, .08, d * .6), t, g, pan)
def paper_(t, g=.20): X.add(filt(white(.26), [900, 6500], 'band') * adsr(.26, .06, .16) * (.6 + .4 * np.sin(2 * np.pi * 17 * T(.26))), t, g, .2); X.add(filt(white(.05), [300, 2500], 'band') * decay(.05, .012), t + .22, g * 1.1)
def knock_(t, g=.3, f=300, pan=0): X.add(knock(f), t, g, pan)
def bell_(m, t, g=.08, pan=0, d=1.6): X.add(reverb(mbox(hz(m), d), 1.6, .5, 6000, .45), t, g, pan)
def tag_(t, f=420, g=.15, pan=0): X.add(pop(f), t, g, pan); X.add(filt(white(.05), [300, 2200], 'band') * decay(.05, .012), t + .02, g * .7, pan)
def stamp_s(t, g=.42): X.add(boom(1.0, 62), t, g * .7); X.add(filt(white(.10), [250, 2600], 'band') * decay(.10, .022), t, g * .8)
def good(t, g=.10): X.add(ding(), t, g, .3); X.add(pop(600), t, g * 1.8, .3)
def bad(t, g=.06, pan=0): X.add(buzz(), t, g, pan)
def clack(t, g=.16):
    """The shutter of his own lamp: a row of tin slats that all move at once."""
    X.add(click(1700), t, g); X.add(filt(white(.05), [500, 2700], 'band') * decay(.05, .010), t + .006, g * .9); X.add(tone(1180, .05, (1, .4)) * decay(.05, .010), t + .004, g * .28)
def feet(t0, t1, gap, g=.2, wood=True, f=110):
    t = t0; i = 0
    while t < t1: X.add(knock(f + 26 * (i % 2)) if wood else step(), t, g * (1 if i % 2 else .8), .12 * (-1) ** i); t += gap; i += 1
def scratch(t0, t1, g=.05): d = max(.06, t1 - t0); X.add(filt(white(d), [1500, 5600], 'band') * adsr(d, .015, .03) * (.75 + .25 * np.sin(2 * np.pi * 31 * T(d))), t0, g, .1)
def env(x, a=.3, r=.3): t = np.arange(len(x)) / SR; e = np.clip(t / a, 0, 1) * np.clip((len(x) / SR - t) / r, 0, 1); return x * (e[:, None] if x.ndim > 1 else e)
def sting(notes, t, d=1.2, g=.22, cut=1500, a=.02): M.add(pad([hz(m) for m in notes], d, a, d * .6, cut, .006), t, g)

# ---------------- the five voices ----------------
def held(x, d, rel=.10):
    """A note that lasts exactly as long as the light is on."""
    t = np.arange(len(x)) / SR; return x * np.where(t < d, 1, np.exp(-(t - d) / rel))
def bowed(f, d):
    L_ = d + .5; t = T(L_); v = 1 + .004 * np.sin(2 * np.pi * 5.1 * t) * np.clip(t / .3, 0, 1); ph = 2 * np.pi * np.cumsum(f * v) / SR; x = sum(np.sin(k * ph + k) / k ** 1.05 for k in range(1, 10)); return held(filt(x, 1500) * np.clip(t / .045, 0, 1), d, .09) * .55
VOICE = {1: bowed, 2: lambda f, d: np.concatenate([reed(f, d + .06), np.zeros(int(.2 * SR))]) * .75, 3: lambda f, d: held(epiano(f, d + .7, 1.4), d, .13), 4: lambda f, d: held(vibes(f, d + .8, 6.2), d, .22) * .85,
         5: lambda f, d: held((np.sin(2 * np.pi * f * T(d + .5)) + .30 * np.sin(4 * np.pi * f * T(d + .5)) + .07 * np.sin(6 * np.pi * f * T(d + .5))) * np.clip(T(d + .5) / .02, 0, 1), d, .10) * .62}
PITCH = {1: 50, 2: 69, 3: 66, 4: 74, 5: 59}; NOTE = {}
def lamp(who, d, m=None, wet=.30, tail=1.6):
    k = (who, round(d, 2), m, wet)
    if k not in NOTE: NOTE[k] = reverb(VOICE[who](hz(m or PITCH[who]), d), tail, .45, 4200, wet, who)
    return NOTE[k]
LOUD = dict(h=.10, n1=.20, n2=.13, n2b=.12, n3=.16, n4=.085, n5=.14, pen=.17, spell=.10, flip=.16, last=.30, n6=.15, mir=.0, n7=.24); EXTRA = {('n7', 5): 1.6, ('n7', 1): .85}
PAN = {1: -.6, 2: -.25, 3: 0, 4: .25, 5: .6}
for b in BL:      # every blink of the film
    g = LOUD[b['tag']] * EXTRA.get((b['tag'], b['who']), 1)
    for a, z, e, li in b['q']:
        t = b['t0'] + a; bow = b['who'] == 4 and li >= 2
        if b['tag'] == 'flip' and b['who'] == 3 or b['tag'] == 'h' and b['who'] != 3: M.add(lamp(b['who'], z - a, None, .55, 2.0), t, g * .9, PAN[b['who']])      # far away
        elif g: M.add(lamp(b['who'], z - a, 76 if bow else None), t, g, PAN[b['who']] * .7)
        if b['who'] == 3 and b['tag'] in ('n1', 'n2', 'n2b', 'n3', 'n4', 'spell') and not (b['tag'] == 'h'): clack(t, .13 if b['tag'] != 'spell' else .09); clack(b['t0'] + z, .07)
        if b['who'] == 3 and b['tag'] in ('n6', 'n7'): X.add(click(2300), t, .10); X.add(click(1500), b['t0'] + z, .06)
        if b['who'] == 5 and b['tag'] == 'flip': clack(t, .12); clack(b['t0'] + z, .06)

# ---------------- music tools ----------------
ON = {'OK': ((0, 3), (4, 3), (8, 3), (16, 3), (20, 1), (22, 3)), 'GO': ((0, 3), (4, 3), (8, 1), (14, 3), (18, 3), (22, 3))}
def bassnote(f, d): t = T(d + .05); return np.tanh(filt(tone(f, d + .05, (1, .55, .36, .22, .1)), 520) * 1.5) * np.clip(t / .006, 0, 1) * np.where(t < d - .03, np.exp(-t / .55), np.exp(-(d - .03) / .55) * np.exp(-(t - d + .03) / .02))
def tap(t0, t1, word, roots, g=.2, s=S16, hat=0.0, kick=0.0):
    """The bass taps a word, two bars long, again and again. Two roots for every word."""
    i = 0; t = t0
    while t < t1 - .06:
        for p, l in ON[word]:
            q = t + p * s; r = roots[(2 * i + (p >= 12)) % len(roots)]
            if q < t1 - .06: M.add(bassnote(hz(r), l * s * .93), q, g * (1 if l > 1 else .85)); (X.add(drum(70, .35), q, kick) if kick and p in (0, 16, 14) else None)
        if hat:
            for p in range(2, 32, 4): q = t + p * s; (M.add(filt(white(.05), 7000, 'high') * decay(.05, .012), q, hat, .3) if q < t1 - .05 else None)
        t += 32 * s; i += 1
TH = ((66, 0, 3, 3), (62, 4, 3, 1), (69, 8, 3, 2), (74, 16, 3, 4), (76, 20, 1, 4), (71, 22, 5, 5)); TA = ((71, 0, 3, 5), (69, 4, 3, 2), (66, 8, 5, 3), (64, 16, 3, 0), (66, 20, 1, 3), (62, 22, 7, 1))      # the tune: note, sixteenth, length, whose it is
ALL = (1, 2, 3, 4, 5)
ep_ = lambda f, d: reverb(epiano(f, d + .7, 1.2), 1.4, .4, 4500, .32); pl_ = lambda f, d: pluck(f, d + .4, 2700) * 1.1; vb_ = lambda f, d: vibes(f, d + .9); rd_ = lambda f, d: reed(f, d * .92) * .8; mb_ = lambda f, d: mbox(f * 2, 1.2) * .7; fl_ = lambda f, d: reverb(flute(f * 2, d + .25), 1.8, .5, 4500, .45) * .6
def tune(t0, t1, voice=ep_, g=.10, s=S16, alive=ALL, parts=(TH, TA), tr=0, pan=.12):
    t = t0; i = 0
    while t < t1 - .2:
        for m, p, l, who in parts[i % len(parts)]:
            q = t + p * s
            if q < t1 - .12 and (who == 0 or who in alive): M.add(voice(hz(m + tr), l * s), q, g, pan)
        t += 32 * s; i += 1
def join(m0, t0, t1, s=S16, **k):
    """The tune comes in on the next bar line of a bass that is already running."""
    j = int(np.ceil((t0 - m0) / (32 * s) - .02)); tune(m0 + j * 32 * s, t1, s=s, parts=(TA, TH) if j % 2 else (TH, TA), **k)
D6, BM, GG, AS = (50, 57, 62, 66), (47, 54, 62, 66), (43, 55, 59, 66), (45, 57, 62, 64); EM, F5 = (40, 52, 59, 67), (42, 54, 61, 66); B5 = (47, 54, 59, 66)
def chords(t0, t1, ch, g=.13, bar=16 * S16, cut=1050, a=.30, det=.004):
    i = 0; t = t0
    while t < t1 - .1: d = min(bar, t1 - t) + .45; M.add(pad([hz(m) for m in ch[i % len(ch)]], d, min(a, d * .4), .5, cut, det), t, g); i += 1; t += bar
def broken(t0, t1, ch, g=.07, step=2 * S16, per=8, voice=pl_, pat=(0, 2, 1, 3, 2, 1, 3, 2), oct_=0):
    i = 0; t = t0
    while t < t1 - .08: c_ = ch[(i // per) % len(ch)]; M.add(voice(hz(c_[pat[i % len(pat)] % len(c_)] + 12 * oct_), step), t, g * (1 if i % 4 == 0 else .72), .3 * np.sin(i * 1.3)); i += 1; t += step
def dread(t0, t1, g=.30, root=35, a=.6, up=0.0):
    M.add(pad([hz(m) for m in (root - 12, root, root + 1, root + 7)], t1 - t0 + .1, a, .4, 420, .009), t0, g)
    if up: M.add(pad([hz(m) for m in (root + 36, root + 37, root + 42)], t1 - t0, max(.1, t1 - t0 - .1), .05, 2400, .008), t0, up)
def drone(m, t0, t1, g=.10, a=.5, r=.5, cut=900): M.add(pad([hz(q) for q in (m if isinstance(m, tuple) else (m,))], t1 - t0, a, r, cut, .003), t0, g)
def glide(m0, m1, t, d, g=.12): f = hz(m0) * (hz(m1) / hz(m0)) ** np.clip(T(d) / d, 0, 1); ph = 2 * np.pi * np.cumsum(f) / SR; M.add((np.sin(ph) + .3 * np.sin(2 * ph)) * adsr(d, .01, d * .6), t, g)

# ================ opening ================
a, b = st('s_five'); X.add(boom(2.0, 46), .02, .50); drone((38, 50, 57), 0, 2.4, .20, .05, .5, 700); [(M.add(lamp(i + 1, .30, None, .5), A('h1', 0) - .10 + i * .185, .20, PAN[i + 1]), X.add(pop(380 + 60 * i), A('h1', 0) - .10 + i * .185, .07, PAN[i + 1])) for i in range(5)]
a, b = st('s_people'); [X.add(whoosh(.20), a + i * .10 - .04, .06, -.6 + .3 * i) for i in range(5)]; tap(a, st('s_three')[0], 'OK', (38, 38, 35, 35), .20, S16, .05, .10)
a, b = st('s_nineblink'); [clack(sig('h', 3)['t0'] + z, .10) for q in (sig('h', 3)['q'],) for z, *_ in q]; bell_(74, A('h1', 13) - .05, .06); chords(a, st('s_three')[0], (D6, D6), .13)
a, b = st('s_three'); X.add(breaker(140, 2), a + .55, .42, -.6); glide(50, 45, a + .52, .5, .16); dread(a, st('s_onelight')[0], .22, 35, .5); [X.add(thump(66), t, g_) for t, g_ in ((a - .24, .34), (st('s_two')[0] - .02, .42))]; tap(a, st('s_two')[0], 'GO', (35, 35), .17)
a, b = st('s_two'); X.add(breaker(110, 3), a + .10, .36, -.2); glide(69, 64, a + .08, .45, .10); X.add(whoosh(.6), a, .10)
a, b = st('s_onelight'); X.add(breaker(90, 4), a + .06, .36, .2); slam(a, .55); glide(74, 68, a + .06, .4, .09); dread(a, st('s_title')[0], .30, 35, .05, .06)
a, b = st('s_wont'); [X.add(heart(), a + .3 + i * .80, .46) for i in range(3)]; X.add(sweep(60, 240, .8) * adsr(.8, .7, .05), b - .55, .10); X.add(whoosh(.5, False), b - .5, .14)
a, b = st('s_title'); q = S0('title') - .06; X.add(boom(2.2, 46), q, .74); X.add(whoosh(.3), q - .24, .15); sting((38, 50, 57, 62, 66), q, 2.7, .20, 900, .04); ts = A('title', 6) - .06; [(M.add(lamp(i + 1, .5, None, .5), ts + i * .10 + (.02 if i else -.10), .16 if i else .09, PAN[i + 1]), X.add(pop(400 + 50 * i), ts + i * .10, .07, PAN[i + 1]) if i else None) for i in range(5)]; tap(ts - .9, b - .3, 'OK', (38, 38), .10); X.add(whoosh(.35), b - .40, .12, .5)

# ================ night one ================
def card(k, notes, g=.62): a, b = st(f'card{k}'); X.add(boom(2.1, 44 if k < 4 else 38), a + .02, g); X.add(whoosh(.34), a - .26, .14); sting(notes, a, 2.0, .20, 900, .03); return a, b
a, b = card(1, (38, 50, 57, 62)); [bell_(74 + (0, 2, 4, 7, 9, 12)[i], a + .20 + i * .10, .07, -.5) for i in range(6)]
m0, m1 = CS[1] + 1.95, st('s_mirror1')[0] - .15; tap(m0, m1, 'OK', (38, 35, 31, 33), .19, S16, .045); chords(m0, m1, (D6, BM, GG, AS), .10); mn = m0; join(mn, m0 + 32 * S16, st('s_climb')[0] - .1, voice=pl_, g=.10)
a, b = st('s_fillin'); paper_(a + .9, .10); X.add(creak(.4, 230, 300, 3), a + 2.2, .05, .4)
a, b = st('s_howhard'); X.add(pop(330), a + .16, .16, .3); X.add(slurp(.5) if 'slurp' in globals() else pop(500), a + 2.7, .12, .3); broken(a + .3, b, (D6, GG), .07, 2 * S16, 8, pl_, (0, 2, 3, 2, 1, 2, 3, 2), 1)
a, b = st('s_climb'); feet(a, b - .30, .2856, .30); [X.add(tick(1700 + 14 * i), a + .1 + i * .11, .045) for i in range(int((b - a - .6) / .11))]; X.add(huff(), b - .62, .16); X.add(huff(), b - .30, .14); good(b - .52, .07)
a, b = st('s_room'); X.add(creak(.5, 210, 300, 5), a - .05, .07, -.4); feet(a + .15, a + .9, .28, .14); join(mn, a, st('s_nocurt')[0] + .8, voice=vb_, g=.07)
a, b = st('s_nocurt'); [(X.add(pop(420), A('n1b', i) - .12, .16, p), scratch(A('n1b', i) + .06, A('n1b', i) + .20, .10), bad(A('n1b', i) + .08, .05, p)) for i, p in ((20, -.4), (22, .3))]; X.add(slide_whistle(700, 380, .3), A('n1b', 22) + .35, .05)
a, b = st('s_down'); X.add(whoosh(.9), a - .1, .16); tag_(A('n1b', 24) - .1, 420, .16, .4)
a, b = st('s_sense'); X.add(click(1300), a + .3, .10); X.add(static(.5, 160), a + .4, .045); good(A('n1c', 9) - .02); good(A('n1c', 12) + .05); X.add(creak(.7, 300, 360, 4), A('n1c', 11), .045); X.add(woodcreak(.6), A('n1c', 14), .06)
a, b = st('s_mirror1'); broken(a, st('s_poster1')[0], ((47, 54, 59, 64), (47, 53, 59, 64)), .085, 2 * S16, 8, vb_, (0, 1, 2, 3, 2, 1, 2, 3)); X.add(shimmer([hz(m) for m in (81, 85, 88)], .05, 1.0), A('n1c', 24), .05); X.add(squeak(.16, 900), A('n1c', 27) + .05, .05)
a, b = st('s_stool1'); X.add(boing(180, .5), A('n1c', 33) - .05, .14); [X.add(mbox(f, .8), a + .2 + i * .09, .06, .2) for i, f in enumerate((2093, 2349, 1976))]
a, b = st('s_poster1'); m0 = a + .05; m1 = st('s_rule')[0] - .1; tap(m0, m1, 'OK', (38, 35, 31, 33), .19, S16, .05); chords(m0, m1, (D6, BM, GG, AS), .10); join(m0, m0 + 32 * S16, m1, voice=ep_, g=.085); paper_(a, .12); [(good(A('n1d', i) + .02), scratch(A('n1d', i) - .05, A('n1d', i) + .10, .09)) for i in (5, 8)]; cloth(A('n1d', 10) - .16, .34, .5, -.1); thud(A('n1d', 10) - .02, .22, 90)
a, b = st('s_ways'); paper_(a + .02, .26); scratch(A('n1e', 5), A('n1e', 6) + .5, .045); scratch(A('n1e', 9), A('n1e', 16) + .05, .035); tag_(A('n1e', 6) - .05, 420, .18, -.4); tag_(A('n1e', 10) - .05, 520, .18, .4); stamp_s(A('n1e', 19) - .05, .40)
a, b = st('s_rule'); drone((38, 45, 50, 57), a, st('s_letters')[0] + .3, .16, .8, .6, 700); q = A('n1f', 8); X.add(reverb(tone(330, 2.4, (1, .4, .2)) * decay(2.4, .7), 2.0, .6, 3000, .5), q - .06, .055); X.add(shimmer([hz(m) for m in (74, 78, 81, 86)], .16, 1.4), q + .2, .05); feet(a + .2, a + .8, .29, .12)
a, b = st('s_letters'); m0 = a; m1 = st('s_ok')[0]; [X.add(pop(f), a + t_, .18, p) for f, t_, p in ((420, .02, 0), (520, .35, .3), (620, .60, .3))]; paper_(a + .1, .12); drone((38, 50, 57), a, m1 + .3, .12, .3, .5, 800); X.add(knock(900), A('n1g', 5), .12, .3)
a, b = st('s_ok'); drone((38, 50, 57), a, A('n1g', 16) - .1, .10, .4, .2, 700); [X.add(pop(500 - 40 * i), A('n1g', w) - .06, .14, -.3) for i, w in enumerate((8, 12))]
for w, d in ((9, .27), (10, .27), (11, .27), (13, .27), (14, .10), (15, .30)): t = A('n1g', w) - .03; M.add(lamp(3, d), t, .24); clack(t, .10); clack(t + d, .05)
q = A('n1g', 16) - .08; stamp_s(q, .5); sting((38, 50, 57, 62, 66, 71), q, 1.5, .26, 1700); good(q, .09)
a, b = st('s_nine1'); [X.add(bell(293.7, 2.4), a + .25 + i * .8, .05) for i in range(3)]; drone((50, 57), a, st('s_dark1')[0] + .2, .08, 1.0, .5, 800)
# the dark answers: every tower leaves its note standing until all five sound together
a, b = st('s_dark1'); X.add(owl(370), a + .5, .045, .5)
hold = {k: sig('n1', k)['t1'] - .2 for k in (1, 2, 3, 4, 5)}; end_ = st('s_sleep')[1] - .3
for k in (1, 2, 3, 4, 5): drone((PITCH[k], PITCH[k] - 12) if k in (2, 4) else (PITCH[k] - 12,) if k == 3 else (PITCH[k],), hold[k], end_, .040 if k != 1 else .070, 1.2, 1.4, 1100)
[X.add(pop(f), q, .13, .4) for f, q in ((430, A('n1j', 5) - .10), (520, A('n1k', 7) - .10), (480, A('n1l', 9) - .10), (330, A('n1m', 10) - .10))]; X.add(crunch(.10), A('n1k', 7) + .5, .10, .4); X.add(whoosh(.35), A('n1l', 9) + .15, .10, .4); thud(A('n1m', 10) - .08, .34, 52, .3)
a, b = st('s_faces'); [X.add(pop(400 + 60 * i), A('n1n', 0) + .12 + i * .10, .12, -.5 + .3 * i) for i in range(4)]
a, b = st('s_sleep'); [M.add(lamp(k, .35, None, .5), A('n1n', 12) - .10 + .05 * k + .02, .11, PAN[k]) for k in (1, 2, 4, 5)]; [(X.add(click(1500), A('n1n', 13) + .10 + q + .05, .09, PAN[k]), M.add(lamp(k, .5, None, .5), A('n1n', 13) + .10 + q + .05, .09, PAN[k])) for k, q in ((1, 0), (2, .28), (4, .56), (5, .84), (3, 1.12))]; X.add(whoosh(.6, False), b - .7, .08)

# ================ night two ================
a, b = card(2, (35, 47, 54, 59)); X.add(thunder(2.6, 726, .8, 0), a + .30, .55); X.add(zap(.6, 5), a + .32, .30); X.add(zap(.35, 6), a + .47, .22)
seed = {0: 741, 1: 742, 2: 743, 3: 744, 4: 745, 5: 746, 6: 747, 7: 748, 8: 749, 9: 750}
for i, (t, k, w) in enumerate(FLASH):      # thunder comes as late as it is far away
    if w > 0: far = min(1, w / 6); X.add(thunder(3.4, seed.get(i, 751), .8 * (1 - far), far * .8), t + w, (.62 - .30 * far) * (1.35 if i in (8, 9) else 1), .25 * (-1) ** i)
a, b = st('s_clouds'); dread(a, st('s_switch')[0], .24, 35, 1.5); X.add(whoosh(3.2), a + .5, .10); stamp_s(A('n2a', 14) - .1, .30); drone((47, 54, 62), a, b, .10, 1.2, .4, 700)
a, b = st('s_switch'); q = A('n2b', 2) + .12; X.add(static(q - a, 150) * .7, a, .05); X.add(clunk(620, .4), q, .20); X.add(click(1400), q, .30); X.add(power_down(.6), q, .10); X.add(woodcreak(.5), A('n2b', 5), .04)
a, b = st('s_plug'); X.add(mains(b - a, 100, .6), a, .045); [X.add(zap(.28, 8 + i), a + .2 + i * 1.35, .10, .3 * (-1) ** i) for i in range(3)]; q = A('n2b', 18) - .05; X.add(buzz(), q, .10); [X.add(whoosh(.12), q + j * .10, .14) for j in (0, 1)]; dread(a, b, .18, 35, .3)
nerv = ((47, 50, 54, 59), (46, 52, 54, 58))      # pizzicato for somebody who runs around in a glass box
a, b = st('s_windows'); broken(a, A('n2c', 24) - .12, nerv, .13, S16 * 1.5, 8, pl_, (0, 2, 1, 2, 3, 2, 1, 2)); [feet(a + x, a + y, .10, .24) for x, y in ((.9, 1.35), (2.0, 2.45), (3.1, 3.5))]; [X.add(whoosh(.2), a + x, .10, p) for x, p in ((.9, .5), (2.0, -.5), (3.1, .3))]; [X.add(pop(520 + 40 * i), A('n2c', 7) - .08 + i * .02, .05, -.6 + .24 * i) for i in range(6)]; mt = A('n2c', 9) - .12; [X.add(clank(300 + 70 * i, .7), mt + .12 + i * .16, .10, -.4 + .4 * i) for i in range(3)]; tap(a, A('n2c', 24) - .2, 'OK', (35, 30), .17)
a, b = st('s_leaves'); [bell_(m, A('n2c', 19) + i * .12, .06, .2) for i, m in enumerate((83, 86, 90, 95))]; q = A('n2c', 24) - .12; X.add(whoosh(.2), q - .1, .12); X.add(gasp(.42), q, .10)
a, b = st('s_glass'); [X.add(zap(.4, 20 + i), a + .05 + i * .5, .15, .5 * (-1) ** i) for i in range(4)]; [X.add(glass(1568 + 180 * i, 1.4) if 'glass' in globals() else ding(), a + .1 + i * .4, .06, -.3 + .2 * i) for i in range(4)]; stamp_s(A('n2d', 1) - .05, .28); bell_(90, A('n2d', 1), .08)
a, b = st('s_onstool'); q = A('n2d', 17) - .12; broken(a, q, nerv, .09, S16 * 2, 8, pl_, (0, 3, 1, 2, 3, 1, 2, 3)); X.add(woodcreak(.8), a + .3, .10); tap(a, q, 'OK', (35, 30), .13); X.add(whoosh(.2), q - .1, .13); X.add(owl(392), q + .15, .16, .4); X.add(owl(330), q + 1.0, .07, -.3); X.add(flutter(.3, 24), q + .7, .10, .5)
a, b = st('s_flash1'); X.add(zap(.25, 40), FLASH[7][0], .10, .4); X.add(zap(.25, 41), FLASH[8][0], .10, .3); dread(a, st('s_next')[0], .20, 35, .6); X.add(whoosh(.3), A('n2e', 7) - .12, .10); X.add(pop(400), A('n2e', 7), .12)
a, b = st('s_count1')
for i in range(5): t = A('n2e', 12 + i) - .03; X.add(drum(64 + 7 * i, .5), t, .42); X.add(tick(1500 + 160 * i), t, .16); M.add(pluck(hz(47 + (0, 3, 7, 10, 12)[i]), .5, 2200), t, .18)
q = S1('n2e') + .06; X.add(boom(1.8, 44), q, .8); stamp_s(S0('n2e2') - .1, .30)
a, b = st('s_next'); dread(a, T_BOOM, .34, 34, .2, .16); [X.add(heart(), a + .25 + i * .46, .5) for i in range(4)]; X.add(drum(64, .5), A('n2f', 2) - .04, .5); X.add(chatter(5, .06) if 'chatter' in globals() else tick(), a + 1.0, .05)
# the strike: everything at once, then nothing but a ringing in the ears
q = T_BOOM; X.add(blow(1.6, 3, 40, 2600, .30), q - .01, .42); X.add(thunder(3.6, 726, 1.0, 0) * np.interp(np.arange(int(3.6 * SR)) / SR, [0, 1.0, 1.25, 3.6], [1, 1, .10, .22]), q, .62); X.add(zap(1.1, 7), q, .26); X.add(boom(2.6, 38), q, .48); X.add(crackle_ice(.6, 4), q + .02, .24); [X.add(tick(1200 + 300 * i), q + .5 + i * .06, .05) for i in range(8)]
a, b = st('s_capfloat'); X.add(tone(3180, b - a + .5) * adsr(b - a + .5, .02, .7), a - .05, .030); X.add(zap(.9, 12) * .6, a, .12); X.add(slide_whistle(420, 900, .35), a + .02, .07); X.add(slide_whistle(900, 420, .16), a + .80, .06); X.add(pop(260), a + .94, .30); X.add(cloth and filt(white(.12), [300, 2400], 'band') * decay(.12, .03), a + .94, .12)
a, b = st('s_cables'); X.add(mains(b - a, 110, .8) * np.linspace(1, .25, int((b - a) * SR))[:len(mains(b - a, 110, .8))], a, .075); [X.add(zap(.22, 30 + i), a + .2 + i * .62, .075, .5 * (-1) ** i) for i in range(9)]; tag_(A('n2g', 7) - .06, 380, .16, -.4); X.add(sweep(900, 60, 1.6) * adsr(1.6, .1, .3), A('n2g', 11), .05); X.add(boom(1.4, 46), A('n2g', 17), .34); m0 = S0('n2g'); tap(m0, st('s_dead')[0], 'OK', (35, 31), .17); chords(m0, st('s_dead')[0], (BM, GG), .13)
a, b = st('s_dead'); X.add(static(.7, 260), a, .10); X.add(pop(200), a + .2, .2); [X.add(static(.06), a + q_, .09) for q_ in (.9, 1.5, 2.2)]; stamp_s(A('n2g', 21) - .05, .36); [X.add(tuba(hz(m), .5), S1('n2g') + .05 + i * .30, .16) for i, m in enumerate((47, 46))]
a, b = st('s_thirty'); [X.add(tick(1900 if i % 2 else 1500), a + .3 + i * .115, .085 * (1 - i / 60)) for i in range(int((b - a - .4) / .115))]; good(b - .45, .08); drone((47, 54, 57), a, st('s_smolder')[0], .10, .8, .5, 800); X.add(small_yawn(.9), a + 2.2, .05)
a, b = st('s_strikes'); paper_(a + .02, .22); f0, f1 = A('n2h', 11) + .1, A('n2h', 19) + .05
for i in range(19): k_ = (i + 1) / 19; u_ = np.interp(k_, [x * x * (3 - 2 * x) for x in np.linspace(0, 1, 60)], np.linspace(0, 1, 60)); t = f0 + (f1 - f0) * u_; q_ = .25 if A('n2h', 17) - .05 < t < Z('n2h', 18) + .05 else 1; scratch(t, t + .06, .10 * q_); X.add(knock(420 + 12 * i), t, .10 * q_, .5 * np.sin(i * 2.2))
stamp_s(A('n2h', 19) - .05, .40)
a, b = st('s_smolder'); q0, q1 = A('n2h', 28), S1('n2h') + .3; dread(a, b, .16, 35, 1.0); fire_ = housefire(b - A('n2h', 25), 95, .7, 7); X.add(env(fire_, .8, .3), A('n2h', 25), .12); [X.add(whoosh(.42), q0 + (q1 - q0) * i / 6 + .02, .06, .5 * (-1) ** i) for i in range(6)]; [stamp_s(A('n2h', i) - .05, .34) for i in (30, 32)]
a, b = st('s_roll2'); drone((50, 57, 62), a, st('s_glow')[0] + .2, .07, .8, .6, 900); [good(A('n2i', w) - .06, .05) for w in (6, 9, 12)]
# One's light on night two: his own low note, a little flat, and it does not stop. A light that glows is not a light that blinks
a, b = st('s_glow'); g1 = st('s_goodnight')[1]; y = filt(sum(np.sin(2 * np.pi * hz(50) * .985 * k * T(g1 - a) + k) / k ** 1.1 for k in range(1, 8)), 900) * (.8 + .2 * np.sin(2 * np.pi * .6 * T(g1 - a)) * np.sin(2 * np.pi * .23 * T(g1 - a))) * adsr(g1 - a, .5, 1.2); M.add(y, a + .15, .050, -.4); tag_(A('n2i', 14) - .05, 300, .10, .4); bad(A('n2i', 21) - .05, .035, .4)
a, b = st('s_goodnight'); tune(a + .2, b - .6, ep_, .085, S16 * 1.1, (2, 3, 4, 5)); chords(a, b - .3, (BM, GG), .09, 16 * S16 * 1.1); X.add(pop(420), A('n2j', 15) - .1, .15, -.3); feet(S1('n2j') + .15, S1('n2j') + .9, .30, .13)

# ================ night three ================
a, b = card(3, (47, 54, 62, 66), .45); [X.add(poof(.3), a + .15 + i * .11, .12, -.5) for i in range(5)]; [X.add(chirps(3 + i, 3300 + 400 * i, 4), a + .5 + i * .7, .05, .4 * (-1) ** i) for i in range(2)]
a, b = st('s_smokeval'); sting((46, 52, 58, 61), A('n3a', 7) - .05, 1.2, .16, 1200); [X.add(tuba(hz(m), .28), A('n3a', 13) + .1 + i * .22, .18) for i, m in enumerate((46, 46, 45))]; broken(a, A('n3a', 13), (BM,), .06, 2 * S16, 8, vb_)
a, b = st('s_notsmoke'); X.add(poof(.3), A('n3a', 14) + .1, .16); [X.add(bark(d=.24, f0=430), a + q, .10, p) for q, p in ((1.45, -.3), (1.75, .3), (4.2, -.4))]; m0 = A('n3a', 17); m1 = st('s_aim')[0] - .1; tune(m0, m1, fl_, .085, S16, (2, 3, 4, 5)); broken(m0, A('n3b', 9), (BM, GG, D6, AS), .075, 2 * S16, 8, pl_, (0, 2, 3, 2, 1, 2, 3, 2)); tap(m0, A('n3b', 9), 'OK', (35, 31, 38, 33), .16, S16, .035); [X.add(chirps(5 + i, 3000 + 500 * i, 5), a + .8 + i * 1.6, .035, .6 * (-1) ** i) for i in range(5)]
a, b = st('s_count11'); X.add(pop(330), A('n3a', 33) - .06, .20); a0 = A('n3a', 36) - .75; [X.add(pop(380 + 45 * i), a0 + i * .085, .12, .6 * np.sin(i * 2)) for i in range(11)]
a, b = st('s_ten'); [X.add(poof(.35), A('n3b', 7) + i * .17 + .3, .10, .6 * np.sin(i * 2)) for i in range(10)]; X.add(whoosh(2.0), A('n3b', 6), .09); dread(A('n3b', 9), st('s_aim')[0], .26, 34, 1.6, .06)
a, b = st('s_aim'); [X.add(tick(900 + 30 * (i % 3)), A('n3c', 10) + i * .055, .06) for i in range(int((A('n3c', 14) - A('n3c', 10)) / .055))]; X.add(creak(.5, 260, 300, 7), a + .4, .05); [stamp_s(A('n3c', i) - .05, .34) for i in (8, 15)]; dread(a, b, .16, 35, .4); [X.add(tick(1300), a + .1 + i * .52, .05) for i in range(12)]
a, b = st('s_below'); k_ = A('n3d', 5) - .1; y = filt(sum(np.sin(2 * np.pi * hz(50) * .985 * k * T(3.0) + k) / k ** 1.1 for k in range(1, 8)), 900) * adsr(3.0, .3, 1.0); M.add(y, a, .085, -.3); X.add(whoosh(.8), k_, .11); [stamp_s(A('n3d', i) - .1, .36) for i in (8, 13)]; dread(a, b, .20, 34, 1.5, .05)
a, b = st('s_goodfire'); slam(a, .62); X.add(whoosh(.8, False), a - .05, .22); X.add(env(fire1(b - a + .2, 96, 20), .04, .2), a, .26); sting((34, 46, 53, 58), a, 2.0, .26, 700); X.add(pop(420), A('n3d', 22) - .1, .16, -.4); X.add(whoosh(.7), A('n3d', 28) - .1, .16, -.3); X.add(boom(1.8, 42), A('n3d', 28), .5); X.add(gasp(.4), A('n3d', 28) + .40, .10, .4)
a, b = st('s_cross'); paper_(a + .02, .22); tap(a, st('s_right')[0], 'OK', (35, 35, 31, 30), .17); broken(a, st('s_right')[0], (BM, BM, GG, F5), .06, 2 * S16, 8, pl_); scratch(A('n3e', 1), A('n3e', 6), .035); scratch(A('n3e', 10), A('n3e', 13), .04); [X.add(pop(300 + 40 * i), A('n3e', 7) + i * .12, .14, -.3) for i in range(3)]; X.add(whoosh(.3), A('n3e', 14) - .25, .10); stamp_s(A('n3e', 14) - .05, .44); X.add(whoosh(.5), A('n3e', 14), .10)
a, b = st('s_right'); r1 = A('n3e', 21) - .1; tune(a, r1 - .1, pl_, .10, S16, (2, 3, 4, 5), (TA,)); X.add(clunk(500, .5), A('n3e', 20) - .1, .10); X.add(tape_stop(static(.6, 60), .5), r1 - .1, .10); [X.add(tuba(hz(m), .45), r1 + .55 + i * .5, .15) for i, m in enumerate((47, 42))]; [X.add(static(.05), A('n3e', 23) + q, .09) for q in (.3, .5, .55)]
# from here on the bass says something else
a, b = st('s_nine3'); drone((47, 54), a, st('s_threelong')[0], .10, .8, .5, 700); tap(a + .4, st('s_threelong')[0], 'GO', (35, 35), .15)
a, b = st('s_twodark'); X.add(breaker(100, 5), a + .1, .34, -.2); X.add(flutter(.8, 9), a + .4, .07, .3); glide(69, 65, a + .1, .7, .07)
a, b = st('s_fourfive'); X.add(whoosh(.25), A('n3g', 3) - .15, .11, .4)
a, b = st('s_threelong'); m0 = a; tap(m0, st('s_calm')[0] + .3, 'GO', (35, 31), .17); [X.add(pop(400 + 70 * i), A('n3g', 8) + i * .24, .14, .2) for i in range(3)]; scratch(A('n3g', 8) - .1, A('n3g', 10) + .1, .08); q = A('n3g', 17) - .08; good(q, .09); sting((43, 50, 57, 61), q, 1.1, .13, 1300)      # almost the right chord
a, b = st('s_calm'); chords(a, b, (GG, BM), .10, 24 * S16); tap(a, b, 'GO', (31, 35), .11, S16 * 1.15); [X.add(whoosh(1.1), A('n3h', i) - .4, .08, .3) for i in (12, 14)]; [stamp_s(A('n3h', i) - .06, .20) for i in (14, 16)]
a, b = st('s_tomorrow'); q = A('n3h', 20) + .55; drone((47, 54, 59), a, b, .08, .5, .5, 700); X.add(cloth and filt(white(.3), [250, 2000], 'band') * adsr(.3, .1, .15), a + .4, .06); X.add(tick(700), q, .10); M.add(lamp(5, .4, None, .5), q, .08, .5)

# ================ night four ================
a, b = card(4, (35, 47, 53, 59)); X.add(filt(white(1.6), [2200, 8000], 'band') * adsr(1.6, .4, .8), a + .1, .035)
a, b = st('s_sea'); drone((35, 47, 54), a, st('s_bandana')[0], .15, 1.0, .5, 620); tap(a + .5, st('s_bandana')[0], 'GO', (35, 31), .11, S16 * 1.3); X.add(filt(white(3.4), [120, 900], 'band') * adsr(3.4, 1.6, 1.2), A('n4a', 9), .10); [X.add(blip(300 + 90 * i), A('n4a', 13) + .1 + i * .13, .10, .2) for i in range(4)]; X.add(toy_squeak(), A('n4a', 15) + .1, .14, .1); broken(a, b, ((59, 62, 66, 69),), .035, 4 * S16, 8, vb_)
a, b = st('s_island'); [M.add(steelpan(hz(m), .9), a + .52 + p * S16, .15, .2) for m, p in ((74, 0), (78, 2), (81, 3), (78, 5), (74, 6), (71, 8), (74, 10))]; X.add(pop(300), a + .55, .18, .3); X.add(shaker(1.4, S16 * 2, (1, .4, .6, .4)) if 'shaker' in globals() else tick(), a + .5, .06)
a, b = st('s_bandana'); [M.add(twangy(hz(m), 1.1, i + 1), a + .15 + i * .26, .085) for i, m in enumerate((47, 50, 52, 54))]; cloth(A('n4b', 4), .20, .4); q = A('n4b', 8) - .15; sting((50, 57, 62, 66), q, 1.2, .15, 1800); X.add(sparkle(.7), q, .07); [bell_(m, q + i * .07, .05, .3) for i, m in enumerate((86, 90, 93, 98))]; [M.add(twangy(hz(m), 1.2, i + 5), q + .1 + i * .13, .09) for i, m in enumerate((62, 66, 69))]
a, b = st('s_cloth'); q = A('n4b', 9) - .12; X.add(tape_stop(filt(tone(440, .5, (1, .4)), 1600), .45), q - .1, .05); [X.add(tuba(hz(m), .4), A('n4b', 11) + .1 + i * .32, .13) for i, m in enumerate((47, 46))]; [stamp_s(A('n4b', i) - .05, .26) for i in (12, 14)]; bad(A('n4b', 20) + .05, .055); X.add(filt(white(2.6), [900, 4200], 'band') * adsr(2.6, .8, .6), A('n4b', 15), .025); tap(a + .6, st('s_poster4')[0], 'GO', (35, 31, 28, 30), .14); chords(a + .6, st('s_poster4')[0], (BM, GG, EM, F5), .08)
a, b = st('s_n95'); X.add(whoosh(.25), a - .1, .10); good(A('n4b', 28), .10); X.add(rub(.25), A('n4b', 29), .06) if 'rub' in globals() else None
a, b = st('s_poster4'); [(good(A('n4c', i) - .03, .09), scratch(A('n4c', i) - .06, A('n4c', i) + .08, .09)) for i in (7, 8)]; m0 = a; m1 = st('s_nine4')[0]; tap(m0, m1, 'GO', (35, 31, 38, 33), .17, S16, .04); broken(m0, m1, (BM, GG, D6, AS), .065, 2 * S16, 8, pl_)
a, b = st('s_items'); [(X.add(whoosh(.22), A('n4c', w) - .08, .10, p), thud(A('n4c', w) + .30, .30, 80 + 8 * i)) for i, (w, p) in enumerate(((9, -.5), (10, .5), (11, -.4), (13, .4), (15, -.5)))]; q = A('n4c', 15) + .36; X.add(whoosh(.3), q, .07, .4); X.add(shimmer([hz(m) for m in (93, 98, 102)], .06, .9), q + .05, .07, .3); bell_(90, q + .46, .09); thud(A('n4c', 19) + .15, .42, 66, -.4); feet(A('n4c', 17), A('n4c', 19) + .1, .24, .14)
a, b = st('s_nine4'); drone((47, 54), a, st('s_hours')[0], .12, .8, .5, 620); tap(a + .3, st('s_hours')[0] + .2, 'GO', (35, 35), .13)
a, b = st('s_fourdark'); X.add(breaker(96, 6), a + .1, .36, .2); X.add(flutter(.7, 12), a + .3, .06, .3); glide(74, 69, a + .1, .7, .07); glide(76, 70, a + .25, .7, .04)
a, b = st('s_hours'); [(X.add(bell(233.1, 2.2), A('n4e', w) - .05, .08), X.add(whoosh(.25), A('n4e', w) - .2, .07)) for w in (8, 10, 11)]; a0 = A('n4e', 12); tot_ = S1('n4e') + .15 - a0; [(clack(a0 + i / 9, .12), M.add(lamp(3, .06, None, .15, .6), a0 + i / 9, .09)) for i in range(0, int(tot_ * 9), 2)]; [X.add(pop(420 + 25 * i), a0 + (i + 1) / 9 * tot_ - .2, .09, .3 * (-1) ** i) for i in range(9)]; X.add(small_yawn(1.0), A('n4e', 11) + .4, .06); tap(a, b, 'GO', (35, 31), .10)
a, b = st('s_ceilblink'); drone((47, 54, 59), a, b, .08, 1.0, .8, 620); X.add(woodcreak(.8), a + 1.4, .05); [X.add(tick(900), a + .4 + i * 1.0, .025) for i in range(6)]

# ================ night five ================
a, b = card(5, (30, 42, 49, 54)); X.add(whoosh(.9), a + .05, .16); X.add(crackle(1.6, 60), a + .1, .22)
a, b = st('s_decide'); m0 = a; m1 = st('s_bend')[0] + 2.0; tap(m0, m1, 'GO', (35, 35, 31, 30), .20, S16, .04, .12); chords(m0, m1, (BM, BM, GG, F5), .11); q = A('n5a', 17) - .1; X.add(zipper(.45), q - .1, .12); feet(q, q + .5, .14, .16); stamp_s(A('n5a', 19) - .06, .50); cloth(q + .15, .16)
a, b = st('s_down5'); feet(a, b, .1848, .30); [X.add(tick(2300 - 40 * i), a + .05 + i * .10, .04) for i in range(int((b - a) / .10))]
a, b = st('s_bend'); q = A('n5b', 8) - .12; feet(a, q, .349, .20, False); dread(a + .6, q, .20, 34, 1.4, .06); X.add(env(fire1(2.4, 97, 26), .03, .5), q, .34); slam(q, .78); X.add(blow(1.2, 6, 60, 1800, .3), q, .5); X.add(whoosh(.7, False), q - .1, .26); sting((34, 41, 46, 52), q, 2.0, .28, 900); X.add(gasp(.4), q + .12, .10)
a, b = st('s_hill'); d_ = A('n5b', 19) + .3 - A('n5b', 14); X.add(filt(white(d_), [200, 2200], 'band') * adsr(d_, d_ * .8, .1), A('n5b', 14) - .1, .16); X.add(sweep(180, 720, d_) * adsr(d_, .2, .1), A('n5b', 14) - .1, .035); stamp_s(A('n5b', 18) + .02, .42); X.add(pop(260), A('n5b', 21) + .05, .16, -.5); X.add(sweep(420, 240, .5) * adsr(.5, .05, .3), A('n5b', 21) + .05, .04, -.5); tap(a, st('s_boots5')[0], 'GO', (35, 31), .18, S16, 0, .10)
a, b = st('s_way1'); paper_(a, .20); q = A('n5b', 28) - .08; [X.add(whoosh(.12), q + j * .09, .16) for j in (0, 1)]; X.add(buzz(), q, .09); thud(q, .4)
a, b = st('s_boots5'); drone((47, 54, 57), a, st('s_clear')[0] + .3, .10, .8, .5, 560); [X.add(filt(crunch(.14), 1300), a + .6 + i * .6, .10) for i in range(4)]; X.add(squeak(.14, 700), A('n5c', 12), .05)
a, b = st('s_wait5'); [X.add(tick(1300), a + .1 + i * .20, .05) for i in range(9)]; X.add(filt(white(2.8), [150, 1100], 'band') * adsr(2.8, 2.0, .5), a + .3, .16); X.add(flutter(.9, 11), A('n5c', 21), .10, -.5)
a, b = st('s_clear'); X.add(whoosh(1.8, False), a, .22); sting((35, 47, 54, 59), A('n5c', 28) - .1, 2.2, .16, 700, .2); X.add(boom(1.8, 40), A('n5c', 28) - .05, .42)
a, b = st('s_still'); drone((47, 54), a, st('s_write')[0] + .2, .09, .6, .5, 600); tap(a, st('s_pencilup')[0] + .4, 'GO', (35, 35), .11)
a, b = st('s_pencilup'); X.add(knock(700), A('n5d', 12), .16); X.add(whoosh(.2), A('n5d', 11), .06)
a, b = st('s_write')      # only the pencil and the light
for i, q in enumerate(T_GO): d_ = .15 if i == 2 else .46; scratch(q + .01, q + d_ * .96, .16); X.add(knock(900), q, .06); X.add(tick(2600), q + d_, .05)
drone((35, 47), a, st('s_jacket')[0], .09, 2.0, .4, 420)
a, b = st('s_compare'); [X.add(pop(420 + 60 * i), t, .14) for i, t in enumerate((S0('n5f') - .05, A('n5f', 12) - .12))]; [(M.add(lamp(3, d_, None, .2), S0('n5f') + .02 + p * .045, .04)) for p, d_ in ((0, .1), (2, .1), (4, .1))]; [scratch(t, t + .34, .13) for t in (A('n5f', 8) - .05, A('n5f', 15) - .1, A('n5f', 16) - .1)]; [stamp_s(t, .30) for t in (A('n5f', 11) - .05, A('n5f', 15) - .05)]; X.add(pop(700), A('n5f', 16) + .1, .16); q = st('s_jacket')[0]; [X.add(heart(), a + .3 + i * (1.0 - .055 * i), .30 + .025 * i) for i in range(8)]; dread(A('n5f', 12), q + 1.0, .22, 35, 2.4, .10)
a, b = st('s_jacket'); q = A('n5g', 1) - .05; cloth(q, .34, .7, .2); X.add(whoosh(.5), q + .1, .12, .4); hit = Z('n5g', 6) + .12
X.add(boom(3.0, 36), hit, 1.05); X.add(blow(1.4, 9, 50, 1500, .35), hit, .55); M.add(pad([hz(m) for m in (23, 35, 42, 47, 54)], 1.9, .01, 1.3, 1100, .006), hit, .46); X.add(reverb(tone(1480, .9, (1, .2)) * decay(.9, .3), 2.2, .7, 5000, .6), hit, .05)
a, b = st('s_recall4'); q = a + .10; stamp_s(q, .62); [M.add(lamp(5, d_ * .11, None, .4), q + p * .11, .13, .3) for p, d_ in ON['GO']]; tap(q, st('s_yougo')[0], 'GO', (35, 35), .27, S16, 0, .22)
a, b = st('s_recall3'); q = a + .10; stamp_s(q, .62); [(M.add(lamp(4, d_ * .11, None, .4), q + p * .11, .10, -.4), M.add(lamp(5, d_ * .11, None, .4), q + .3 + p * .11, .12, .4)) for p, d_ in ON['GO']]; sting((35, 47, 54, 59, 62), q, 3.0, .18, 1300)
a, b = st('s_yougo'); tap(a, st('s_side5')[0] - .3, 'GO', (31, 35), .18, S16, .035); chords(a, st('s_side5')[0] - .3, (GG, BM), .10)
a, b = st('s_youfirst'); q = Z('n5i', 17) + .35; X.add(whoosh(.2), q - .1, .10); [M.add(pluck(hz(m), .4), q + .36 + i * .12, .15) for i, m in enumerate((59, 54, 47))]

# ================ the other side ================
a, b = st('s_side5'); X.add(whoosh(1.7), a, .20); X.add(sweep(200, 520, 1.6) * adsr(1.6, .8, .3), a, .03); q = a + 1.75; tag_(q + .05, 330, .14, -.5); FV = ((43, 50, 59, 62), (42, 50, 57, 62), (40, 47, 55, 62), (45, 52, 57, 61)); m1 = st('s_look5')[0]; chords(q, m1, FV, .10, 2.6, 900); [M.add(rd_(hz(m), 1.1), q + i * 1.3, .045, .3) for i, m in enumerate((71, 69, 67, 64, 66, 62)) if q + i * 1.3 < S0('r1') - .2]
a, b = st('s_radio5'); X.add(static(.42), S0('r1') - .47, .08); X.add(static(.35), S1('r1') + .02, .08); X.add(static(S1('r1') - S0('r1'), 40) * .4, S0('r1') + .1, .018); X.add(beeper(.09, 1900), S0('r1') - .42, .05); X.add(filt(rotor(b - a, 11), 420) * adsr(b - a, 2.0, .1), a, .05, .4)
a, b = st('s_heli5'); X.add(rotor(b - a + .1, 11.5) * adsr(b - a + .1, .06, .1), a, .17, .2); X.add(whoosh(.5), a - .2, .12)
a, b = st('s_door5'); X.add(filt(rotor(b - a + .1, 11), 420) * adsr(b - a + .1, .05, .1), a, .085); feet(a + .05, a + 1.1, .175, .16, True, 190); X.add(clunk(420, .5), A('n5k', 9) - .02, .14, -.4); X.add(creak(.35, 260, 320, 9), A('n5k', 9) + .1, .06, -.4)
a, b = st('s_look5'); X.add(filt(rotor(b - a + .1, 11), 380) * np.linspace(.9, .25, len(rotor(b - a + .1, 11))), a, .05); drone((43, 50, 59), a, b + .2, .09, .5, .6, 800); X.add(woodcreak(.5), a + .1, .05); q = sig('flip', 3)['t1']; drone((43, 50, 59, 66), q - .3, b + .4, .08, .3, .5, 1000)
a, b = st('s_lightcan'); y = rotor(3.0, 11.5); X.add(y * np.linspace(1, 0, len(y)) ** 1.8, a - .1, .19, .4); q = A('n5l', 7) - .10; X.add(shimmer([hz(m) for m in (71, 78, 83, 90)], .07, 1.3), q, .08); M.add(lamp(5, .9, None, .6, 2.4), q, .20, 0); X.add(whoosh(.5), q - .1, .14)
a, b = st('s_pack5'); q = A('n5l', 14) - .02 + .22; thud(q, .95, 52, -.4); X.add(filt(white(.3), [150, 1500], 'band') * decay(.3, .07), q, .30, -.4); X.add(jingle(.35), q + .02, .08, -.4); feet(q + .12, Z('n5l', 15) + .1, .12, .16, True, 190); X.add(clunk(520, .4), Z('n5l', 15) + .20, .14)
a, b = st('s_aslong'); m0 = a; m1 = st('s_house')[0]; tap(m0, m1, 'GO', (35, 31, 38, 33), .20, S16, .035, .10); chords(m0, m1, (BM, GG, D6, AS), .13); [M.add(lamp(5 if i % 2 else 3, .34, None, .4), m0 + .1 + i * 4 * S16, .10, .5 if i % 2 else -.1) for i in range(int((m1 - m0) / (4 * S16)))]; [tag_(A('n5m', i) - .05, f, .20, p) for i, f, p in ((8, 420, .5), (19, 520, -.2))]
a, b = st('s_house'); [(X.add(click(1500), A('n5n', 4) + i * .16, .16), X.add(tone(180, .2, (1, .4)) * decay(.2, .05), A('n5n', 4) + i * .16, .06)) for i in range(5)]; X.add(firesiren(3.0, .85), A('n5n', 9) - .5, .055, .5); X.add(motor(2.0, 36, 44, .5) * adsr(2.0, .8, .3), A('n5n', 9), .09, .4); good(A('n5n', 11) - .05, .09); chords(a, b, (D6, GG), .10, 2.6)
a, b = st('s_onething'); dread(a, b, .16, 35, 1.0); [stamp_s(A('n5n', 23 + i) - .06, .34 + .05 * i) for i in range(4)]; tap(a, b, 'GO', (35, 35), .12)
a, b = st('s_off'); chords(a, E.T3, (GG, F5), .11, 2.0, 900); [M.add(lamp(3, .5, None, .4), a + .15 + i * 8 * S16, .10) for i in range(int((E.T3 - a) / (8 * S16)))]
q = E.T3; X.add(clunk(230, 1.0), q - .01, .30); X.add(breaker(120, 7), q, .42); X.add(power_down(1.1), q, .16); X.add(boom(1.6, 40), q, .4)
a, b = st('s_come'); [X.add(heart(), a + .25 + i * .95, .42) for i in range(3)]; drone((59,), E.T3 + .8, T_LAST - .1, .028, 1.0, .3, 700)
# Five says OK. This once it is one: the chord under it is whole for as long as the last flash lasts, and then a switch
q = sig('last', 5)['t1']; drone((50, 57, 62, 66), q - .42, T_OUT, .11, .35, .05, 1200); X.add(clunk(230, .8), T_OUT, .16, .5); X.add(breaker(110, 8), T_OUT, .22, .5)
drone((35,), T_OUT + .8, st('s_steps5')[0] + .5, .10, .8, .5, 300)

# ================ down ================
a, b = st('s_steps5'); t_ = .2094; feet(a + .05, b - .1, t_, .30); tap(a, st('s_trees5')[0], 'GO', (35, 35, 31, 30), .15, S16 * 1.1); drone((47, 54), a, st('s_bare')[0], .08, .8, .5, 520)
a, b = st('s_rocks5'); [X.add(stone(700 + 260 * (i % 3), .16, i), a + .1 + i * .449, .22, .3 * (-1) ** i) for i in range(int((b - a) / .449) + 1)]; X.add(stone(420, .3, 9), a + 1.6, .16, .4); X.add(stone(510, .3, 8), a + 1.85, .10, .5)
a, b = st('s_bare'); [X.add(stone(640 + 300 * (i % 3), .16, i + 4), a + .2 + i * .449, .16, .2) for i in range(int((b - a) / .449))]; tag_(A('n5s', 16) - .08, 380, .18, -.4); tag_(A('n5s', 20) - .08, 520, .18, .5); X.add(splat(1.0, 9), A('n5s', 20) + .05, .07, .5)
a, b = st('s_trees5'); T_ = [A('n5s2', i) - .05 for i in (6, 7, 8)]; T_ += [T_[-1] + .42 + i * .11 for i in range(14)]; dread(a, b, .26, 34, 1.5, .12)
for i, t in enumerate(T_): X.add(filt(white(.7), [120, 1500], 'band') * decay(.7, .16, .03), t, .42 if i < 3 else .24, -.5 + .06 * i); (X.add(boom(1.0, 52 + 4 * i), t, .55), X.add(whoosh(.35), t - .05, .16)) if i < 3 else None
y = fire1(b - T_[0] + .3, 98, 24); X.add(env(y * np.linspace(.15, 1, len(y)), .05, .3), T_[0], .40); feet(A('n5s2', 9), b, .16, .22, False)
a, b = st('s_sparks5'); X.add(whoosh(1.6), a - .5, .12); X.add(crackle(b - a, 40), a, .12); [X.add(sweep(r_, r_ * .5, .4) * adsr(.4, .05, .3), a + .1 + i * .21, .012, .7 * np.sin(i * 2)) for i, r_ in enumerate(rng.uniform(1800, 4200, 16))]; stamp_s(A('n5t', 10) - .05, .42); tap(a, st('s_wet')[0] + 1.6, 'GO', (35, 31), .20, S16 * .95, .03, .12)
a, b = st('s_wet'); feet(a, A('n5t', 18) - .1, .20, .26, False); X.add(splat(1.3, 3), A('n5t', 18) + .05, .62); X.add(boom(1.2, 48), A('n5t', 18) + .06, .10)

# ================ the lake ================
a, b = st('s_shore1'); drone((47, 54), a, st('s_dies')[1], .060, 1.6, 1.4, 480); [tag_(t, 240, .10, .4) for t in (A('n6a', 12) - .08, A('n6a', 14) - .08)]; X.add(huff(), a + .5, .10)
a, b = st('s_vigil'); d_ = b - a; [(X.add(click(2300), a + i * .4, .07), M.add(lamp(3, .16, None, .55, 2.0), a + i * .4, .055)) for i in range(int(d_ / .4))]; [X.add(tick(1200), a + d_ * i / 5, .13, .5) for i in range(1, 6)]; X.add(owl(330), a + 2.2, .03, .6)
a, b = st('s_dies'); q0, q1 = A('n6b', 13), Z('n6b', 14) + .15; y = tone(118, q1 - q0, (1, .5, .4, .2)) * adsr(q1 - q0, .02, .05) * (.4 + .6 * (np.sin(np.arange(int((q1 - q0) * SR)) / SR * 62) > 0))[:int((q1 - q0) * SR)]; X.add(filt(y, 1500), q0, .035); glide(66, 57, q1 - .1, 1.1, .09); X.add(click(900), q1, .16)
# the sun: the first D in the bass since the second night
a, b = st('s_sunrise'); q = A('n6c', 3) - .1; drone((38, 50, 57, 62), a, st('s_mirror6')[0] + 1.4, .16, 1.8, 1.0, 1000); X.add(shimmer([hz(m) for m in (74, 78, 81, 86, 90)], .13, 1.8), q, .045); [X.add(chirps(11 + i, 3000 + 380 * i, 5 + i % 3), a + .2 + i * .9, .055, .7 * np.sin(i * 2)) for i in range(3)]
[X.add(chirps(21 + i, 2900 + 330 * (i % 4), 5 + i % 3), t, .035, .7 * np.sin(i * 2)) for i, t in enumerate(np.arange(st('s_make')[0], st('s_gym1')[0] - 1, 1.45)) if not (T_MIR + 2.6 < t < T_REP + 1.0)]
a, b = st('s_mirror6'); tune(a + .1, st('s_first')[0] + .3, ep_, .13, S16 * .80, ALL, (TH,)); chords(a + .1, st('s_first')[0], (D6, BM), .10, 16 * S16 * .80); X.add(shimmer([hz(m) for m in (86, 90, 93)], .06, 1.2), A('n6c', 10) + .1, .06); X.add(squeak(.12, 1200), A('n6c', 12), .035)
# 1915: the same tune, on something with a crank
a, b = st('s_first'); X.add(projector(b - a, 16, 3) if 'projector' in globals() else crackle(b - a, 30), a, .05); X.add(crackle(b - a, 26), a, .06); old = lambda f, d: filt(np.tanh((reed(f, d) + .5 * mbox(f, d + .2)[:len(reed(f, d))]) * 1.4), [500, 3200], 'band') * .8; so = S16 * .64; tune(a + .02, b + .1, old, .075, so); [M.add(filt(pluck(hz(m), .3), [250, 2400], 'band') * 1.3, a + .02 + i * 4 * so, .11) for i, m in enumerate((38, 57, 45, 57, 35, 54, 42, 54, 31, 55, 38, 55, 33, 57, 38, 57)) if a + i * 4 * so < b - .1]; X.add(knock(300), A('n6c', 19) - .1, .3); stamp_s(A('n6c', 28) - .05, .24)
[X.add(ping(2600 + 300 * (i % 2), .3), a + i * .9 + .1, .03, .7 * (-1) ** i) for i in range(6)]
a, b = st('s_onlysun'); q = A('n6c', 31) - .1; X.add(shimmer([hz(m) for m in (78, 81, 86, 90, 93, 98)], .09, 1.8), q, .075); drone((38, 50, 57, 62, 66), a, b + .4, .15, .6, .5, 1300); X.add(ding(1864), A('n6c', 33), .05)
a, b = st('s_make'); tune(S0('n6d') - .05, T_MIR - .3, ep_, .11, S16 * .98, ALL, (TA,)); chords(a, T_MIR - .35, (GG, AS, D6), .13, 1.36)
# the mirror. Then nobody breathes. Then the other shore
for z0, z1, e, li in sig('mir', 3)['q']: t = T_MIR + z0; M.add(lamp(3, z1 - z0, 78, .4), t, .17); M.add(lamp(3, z1 - z0), t, .10); X.add(shimmer([hz(m) for m in (90, 97)], .03, .5), t, .05); X.add(rub(.10) if 'rub' in globals() else click(900), t, .04)
drone((45, 57, 62, 64), sig('mir', 3)['t1'] - .2, T_REP - .5, .070, .8, .6, 900)
Q = sig('mir', 5)['q']
for z0, z1, e, li in Q: t = T_REP + z0; M.add(lamp(5, z1 - z0, 71, .45, 2.0), t, .16, .2); M.add(lamp(5, z1 - z0, None, .4), t, .16, .1); X.add(shimmer([hz(m) for m in (95, 102)], .03, .6), t, .055, .2)
[M.add(pad([hz(m) for m in c_], d_, .10, .9, 1300, .004), T_REP + p, g_) for c_, d_, p, g_ in (((50, 57), 2.4, Q[3][0], .13), ((38, 50, 57, 62, 66), 2.6, Q[5][0], .26))]; yes = T_REP + Q[5][0]; X.add(boom(1.6, 48), yes, .40)
a, b = st('s_joy'); tune(a - .02, b + .1, vb_, .14, S16 * .5, ALL, (TH,)); [thud(a + i * .419, .26, 72) for i in range(4)]; [X.add(splat(.7, i + 5), a + .02 + i * .419, .13) for i in range(4)]; tap(yes + .2, b + .2, 'OK', (38, 38), .22, S16 * .75, 0, .14); [bell_(m, a + i * .10, .06) for i, m in enumerate((86, 90, 93, 98))]

# ================ nine o'clock ================
a, b = st('s_gym1'); X.add(env(babble('L2', 8.2), .5, 1.6), a - .1, .24); [X.add(woodcreak(.4, seed=30 + i), a + .8 + i * 1.7, .035, .6 * (-1) ** i) for i in range(3)]; m0 = a + .1; m1 = st('s_lightsoff')[0]; tune(m0, m1, ep_, .10, S16); chords(m0, m1, (D6, BM, GG, AS), .11); tap(m0, m1, 'OK', (38, 35, 31, 33), .15, S16, .03)
a, b = st('s_bath'); [X.add(shimmer([hz(m) for m in (74, 78, 81, 86, 90, 93)], .05, 1.6), A('n7a', 15) - .05, .085) for _ in (0,)]; M.add(pad([hz(m) for m in (62, 66, 69, 74)], 2.0, .15, .9, 2600, .006), A('n7a', 15) - .05, .12)
a, b = st('s_lightsoff'); T_ = [A('n7b', 3) + .1, A('n7b', 5) - .02, A('n7b', 7) - .05]; [(X.add(breaker(120 - 12 * i, 10 + i), t, .30, -.4 + .4 * i), X.add(clunk(200 - 20 * i, .8), t, .10, -.4 + .4 * i)) for i, t in enumerate(T_)]; X.add(power_down(1.0), T_[2], .12); drone((50, 57), a, T_[0], .07, .3, .4)
nh = neonhum(st('s_more7')[0] - T_[2]); X.add(nh, T_[2] + .1, .010, .5)
a, b = st('s_awake'); X.add(snoring(1.9, 4) if 'snoring' in globals() else snore(1.6), a + .3, .030, -.6); X.add(pop(380), A('n7b', 12) - .1, .14, .3); X.add(smallcough(1.0, 3), a + .05, .030, .7); M.add(lamp(3, .5, None, .5), A('n7b', 13), .06)
a, b = st('s_sit7'); [X.add(pop(400 + 60 * i), A('n7c', 1) + i * .28, .13, -.5 + .3 * i) for i in range(4)]; cloth(a + .02, .10); drone((47, 54, 57), a, st('s_spot')[0], .060, 1.0, .8, 620)
a, b = st('s_point'); X.add(whoosh(.2), A('n7c', 12), .06); X.add(click(1500), A('n7c', 17) + .1, .10)
# one after the other they come back, and the chord grows
rev = {1: A('n7d', 3) - .05, 2: A('n7e', 5) - .05, 4: A('n7f', 6) - .05}; q9 = S0('n7h') + .9; own = sig('n7', 3)['t1']; drone((54,), own, q9, .045, .6, .8, 900)
for k, r_ in rev.items(): good(r_, .06); X.add(pop(500 + 40 * k), r_, .15, .5); drone((PITCH[k],) + ((PITCH[k] - 12,) if k == 4 else ()), sig('n7', k)['t1'] - .3, q9, .060 if k != 1 else .085, .8, .9, 1100)
a, b = st('s_wrong7'); [X.add(pop(420 + 50 * i), a + .05 + i * .1, .13, -.5 + .5 * i) for i in range(3)]; [([X.add(whoosh(.10), A('n7g', 4) - .05 + i * .22 + j * .07, .11, -.5 + .5 * i) for j in (0, 1)], X.add(buzz(), A('n7g', 4) - .05 + i * .22, .05, -.5 + .5 * i)) for i in range(3)]; [M.add(pluck(hz(m), .4), A('n7g', 10) + .3 + i * .13, .11) for i, m in enumerate((66, 69, 74))]
a, b = st('s_next7'); [X.add(heart(), a + .3 + i * .95, .22) for i in range(4)]; X.add(woodcreak(.5, seed=41), A('n7h', 7), .05, .4)
q = sig('n7', 5); X.add(click(2000), q['t0'], .08, .5); t5 = q['t0'] + q['q'][3][0] - .1; X.add(gasp(.4), t5 + .05, .07, -.4)
drone((38, 50, 57, 62), q['t1'] - .6, st('s_talk5')[1] + .3, .13, 1.0, 1.0, 1000); drone((59, 66), q['t1'] - .6, st('s_talk5')[1] + .3, .055, 1.0, 1.0, 1100)
q = S1('f1') + .05; [M.add(lamp(k, .5, None, .5), q + i * .12, .08, PAN[k]) for i, k in enumerate((5, 3))]
# and then all the others
a, b = st('s_more7'); PENT = (62, 64, 66, 69, 71, 74, 76, 78, 81, 83, 86); L3 = [A('n7i', 3) - .05, A('n7i', 8) - .05, A('n7i', 11) - .05]; [(X.add(click(2100), t, .09, p), M.add(reverb(epiano(hz(m), .9), 1.6, .5, 5000, .45), t, .11, p)) for t, m, p in zip(L3, (74, 69, 76), (.3, -.5, -.2))]
g0 = A('n7i', 12) + .35; r = np.random.default_rng(5); NR = 27
for j in range(NR): t = g0 + 3.4 * (j / NR) ** .75; m = PENT[int(r.integers(2, len(PENT)))]; M.add(reverb(mbox(hz(m), 1.1), 1.2, .4, 6000, .35), t, .055, r.uniform(-.8, .8)); X.add(click(r.uniform(1500, 2600)), t, .05, r.uniform(-.8, .8))
m1 = st('s_end')[0]; tap(g0, m1, 'OK', (38, 35, 31, 33), .22, S16, .05, .14); chords(g0, m1, (D6, BM, GG, AS), .16); tune(g0, m1, ep_, .12); tune(g0, m1, lambda f, d: flute(f * 2, d + .2) * .5, .06, S16, ALL, (TH, TA), 0, -.2)
# outside: the windows play it
a, b = st('s_end'); X.add(whoosh(.7, False), a - .3, .12); drone((38, 50, 57), a, A('n7j', 16) + .3, .11, .4, .4, 900); stamp_s(A('n7j', 8) - .06, .40); X.add(pop(460), A('n7j', 11) - .1, .16); X.add(owl(370), a + .5, .06, -.6)
b0 = A('n7j', 16) + .35; per = 4.4; W_ = morse('OK', .135)
for i in range(3):
    for (z0, z1, e, li), (m, p, l, who), root, ch_ in zip(W_, TH if i != 1 else TA, (38, 38, 35, 31, 33, 38) if i != 1 else (31, 31, 35, 33, 33, 38), (D6, D6, BM, GG, AS, D6) if i != 1 else (GG, GG, BM, AS, AS, D6)):
        t = b0 + i * per + z0; d_ = z1 - z0
        if t > TOT - .5: continue
        M.add(bassnote(hz(root), d_), t, .30); M.add(held(pad([hz(q_) for q_ in ch_], d_ + .5, .01, .3, 1700, .005)[:, 0], d_, .10), t, .30); M.add(ep_(hz(m), d_), t, .17); M.add(held(vibes(hz(m + 12), d_ + .8), d_, .2), t, .06, .2); X.add(drum(70, .4), t, .26); M.add(filt(white(.12), [900, 5200], 'band') * decay(.12, .03), t, .06)
    e_ = b0 + i * per + W_[-1][1]
    if e_ < TOT - .4: drone((38, 50, 57, 62, 66), e_ - .3, min(TOT, e_ + 1.0), .10, .2, .5, 1200)
tl = b0 + per * 2 - .10; M.add(pad([hz(m) for m in (38, 50, 57, 62, 66, 71)], max(.6, TOT - tl), .05, .8, 1500), tl, .0)
[(X.add(pop(400 + 50 * i), S1('n7j') + .30 + i * .13, .11, -.5 + .2 * i), M.add(lamp(i + 1, .35, None, .4), S1('n7j') + .30 + i * .13, .08, -.5 + .2 * i)) for i in range(5)]; q = S1('n7j') + .30 + 5 * .13 + .45; X.add(pop(760), q, .24, .4); bell_(81, q + .02, .11, .4)
# words that need more air than their neighbours
for t0, t1, g in ((E.S0('title') + 1.56, E.S0('title') + 2.10, .07),):
    i, j = int((t0 - .08) * SR), int((t1 + .25) * SR); u = np.arange(j - i) / SR; e = 1 - (1 - g) * np.clip(u / .08, 0, 1) * np.clip((t1 + .25 - t0 + .08 - u) / .25, 0, 1); [m.b.__setitem__(slice(i, j), m.b[i:j] * e[:, None].astype(np.float32)) for m in (M, X)]
# fade the very end
k = int(.8 * SR); r_ = np.linspace(1, 0, k)[:, None].astype(np.float32); [m.b.__setitem__(slice(n - k, n), m.b[n - k:n] * r_) for m in (M, X, B)]
if __name__ == '__main__': mixdown_long(E, 'L2', V, M, X, B, music=.66)
