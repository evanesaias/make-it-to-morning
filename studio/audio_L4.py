"""Sound for Long 4. One tune holds it together: "The Slowest Parade" (sound_band.TUNE).
Night one: it comes over the roofs, three times too slow and out of tune. Night four: the band stands there and plays it like that. Night five: he keeps the beat, and the tune is as fast as his drum, stroke by stroke (L4_base.HITS). When his arm stays down there is nothing at all. Then feet, in the same step, and a hundred people who hum it for him. Morning: the right speed at last.
On every chapter card a glockenspiel knows a few notes more of it. Under nights one to four there is another tune on tiptoe (sound_band.tiptoe), so that the march is kept.
The moaning is always there until the smallest Miller takes his father's hand. Then it stops, for the people who hold hands, for good."""
from sound import *
from sound_more import *
from sound_raft import *
from sound_band import *
from sound_bin import crustcrack
import sound_run
import L4 as E
from L4_base import HUM1, HUM2, T_BLACKOUT, T_19, T_TRIKE, T_HAND, T_BOOM, T_BITE, T_DRUM, HITS, T_STOP, STEP, T_FEET, FEET, SLOW, T_BAND, T_TIM, T_GARY, T_CURE, Z, H0, H1
from L4_a import T_SONG1
A, S0, S1, CS = E.A, E.S0, E.S1, E.CS
TOT = E.TOTAL; n = int(TOT * SR)
class PeakMix(LongMix):
    """Everything that comes in is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = LongMix(TOT), PeakMix(TOT), PeakMix(TOT), LongMix(TOT)
nar = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
EFFECT['hush'] = nar; GAIN['hush'] = 1.02; ROOM['hush'] = ROOM['narrator']
E.L['r1'].who = 'set'; EFFECT['set'] = on_radio; GAIN['set'] = 1.02; ROOM['set'] = (.35, .06, 4200, .10)
EFFECT['doctor'] = nar; GAIN['doctor'] = 1.0; ROOM['doctor'] = (.5, .09, 5200, .06); EFFECT['gary'] = nar; GAIN['gary'] = 1.0; ROOM['gary'] = (.45, .08, 5000, .10); GAIN['zgary'] = 1.12; ROOM['zgary'] = (1.4, .35, 3200, .35)
vox = put_voices(E, V); del vox
ST = {}
for (a, f), b in zip(E.SHOTS, E.STARTS[1:]): ST.setdefault(f.__name__, []).append((a, b))
st = lambda name, k=0: ST[name][k]
def cut_(m, t0, t1, g, a=.10, r=.20):
    """Turn one mix down between two moments."""
    i, j = max(0, int(t0 * SR)), min(n, int(t1 * SR)); u = np.arange(j - i) / SR; e = 1 - (1 - g) * np.clip(u / a, 0, 1) * np.clip((t1 - t0 - u) / r, 0, 1); m.b[i:j] *= e[:, None].astype(np.float32)

# ---------------- the beds, by shot ----------------
night_ = dict(s_fieldn=.35, s_hundred=.5, s_rules0=.15, s_title=.4, s_onehundred=.3, s_weapons=.12, s_electric=.12, s_dinner=.22, s_hum=.20, s_second=.28, s_look=.45, s_flag3=.6, s_pond2=.7, s_lib1=.6, s_mail4=.6, s_song=.55, s_spoon=.15, s_shoe=.15, s_kind=.15, s_next=.5, s_samespot=.22, s_know=.55, s_twenty=.55, s_chew=.55, s_gary=.5, s_grains=.5, s_drawer=.10, s_eat3=.18, s_fridge2=.16, s_window2=.3, s_five2=.55, s_waiting=.6,
              s_lib3=.6, s_go=.5, s_chase=.5, s_tie=.5, s_soup3=.5, s_slip=.5, s_backw=.5, s_trike=.45, s_ten=.4, s_bends=.25, s_over=.4, s_mbx=.5, s_handh=.5, s_quiet=.75, s_hard=.6, s_five3=.5, s_every3=.55, s_read=.15, s_bowl=.5, s_twin=.5, s_pike=.55, s_walter=.55, s_skip=.55, s_carrot4=.5, s_couch=.14, s_twentym=.15, s_pat=.35, s_signs=.45, s_orders=.45, s_humm=.15, s_foll=.6, s_band=.35, s_mid4=.2, s_drumg=.35, s_notime=.3, s_sum=.3, s_stick=.3, s_heads=.55,
              s_last=.25, s_takes=.25, s_upset=.25, s_bandage=.15, s_drumup=.35, s_step=.2, s_forget=.25, s_light=.35, s_ribbon=.45, s_same5=.4, s_nobridge=.4, s_heavy=.2, s_overhill=.12)      # no crickets from the last stroke of the drum until the sun: nothing means nothing
wind_ = dict(s_hundred=.35, s_title=.5, s_onehundred=.35, s_dontstop=.2, s_look=.25, s_flag3=.35, s_pond2=.3, s_lib1=.35, s_mail4=.25, s_song=.55, s_next=.25, s_know=.25, s_twenty=.25, s_waiting=.4, s_lib3=.3, s_go=.25, s_ten=.4, s_bends=.45, s_mbx=.25, s_handh=.40, s_quiet=.45, s_five3=.3, s_every3=.4, s_pike=.3, s_foll=.35, s_heads=.35, s_stick=.3, s_note5=.25, s_last=.25, s_takes=.25, s_upset=.3, s_light=.40, s_ribbon=.55, s_same5=.45, s_nobridge=.6, s_heavy=.35, s_beat=.3, s_down=.60, s_silence=.42, s_feet=.34, s_forthem=.24, s_takehand=.2, s_overhill=.30, s_sunup=.15, s_bothfull=.15, s_next6=.25, s_river6=.35, s_week=.12, s_prac6=.12, s_five6=.35)
river = dict(s_light=.5, s_ribbon=.7, s_same5=.45, s_nobridge=1.0, s_river6=.7, s_pond2=.12)
moans = dict(s_hundred=1.0, s_rules0=.36, s_every=.14, s_bitten=.0, s_title=.30, s_onehundred=1.0, s_slow=.36, s_dontstop=.32, s_onebite=.10, s_list=.14, s_weapons=.20, s_cans=.10, s_electric=.14, s_dinner=.42, s_wash=.12, s_hum=.14, s_second=.30, s_look=.62, s_flag3=.34, s_pond2=.26, s_lib1=.18, s_mail4=.44, s_song=.26, card2=.0, s_spoon=.24, s_shoe=.24, s_kind=.24, s_next=.40, s_samespot=.16, s_know=.24, s_twenty=.42, s_chew=.10, s_gary=.10, s_pentagon=.0, s_fridge2=.06, s_window2=.20, s_five2=.16, s_waiting=.30,
             s_lib3=.20, s_ab=.04, s_go=.40, s_chase=.42, s_tie=.36, s_soup3=.36, s_slip=.36, s_six=.0, s_backw=.38, s_trike=.38, s_ten=.62, s_bends=.80, s_over=.52, s_mbx=.62, s_handh=.62, s_five3=.44, s_every3=.20, s_bowl=.24, s_twin=.18, s_pike=.12, s_eighty=.10, s_signs=.36, s_orders=.40, s_foll=.08, s_heads=.0)
near_ = dict(s_hundred=1, s_onehundred=1, s_slow=1, s_dontstop=1, s_look=1, s_flag3=1, s_pond2=1, s_lib1=1, s_mail4=1, s_song=1, s_next=1, s_know=1, s_twenty=1, s_lib3=1, s_go=1, s_chase=1, s_tie=1, s_soup3=1, s_slip=1, s_backw=1, s_trike=1, s_ten=1, s_bends=1, s_over=1, s_mbx=1, s_handh=1, s_five3=1, s_bowl=1, s_twin=1, s_pike=1, s_signs=1, s_orders=1, s_foll=1, s_waiting=1, s_five2=1)
fridge = dict(s_phones=.35, s_list=.22, s_cans=.18, s_crash=.18, s_sorry=.0, s_fridge6=.35, s_never=.30, s_end=.0)
birds = dict(s_sneeze=.6, s_leave=.25, s_sunup=.5, s_bothfull=.6, s_next6=.45, s_twice=.5, s_river6=.7, s_week=.9, s_sorry=.6, s_fridge6=.25, s_never=.3, s_prac6=.8, s_end=.3)
def lay(levels, src, g, chunk=20.0, xf=.4):
    """A bed that follows the shots. src(seconds, seed) -> samples; only made where somebody hears it."""
    c = by_shot(E, levels).astype(np.float32); on = np.nonzero(c > 1e-4)[0]
    if not len(on): return
    t0, t1 = on[0] / SR, on[-1] / SR; a = t0; k = 0
    while a < t1:
        i, j = int(a * SR), min(n, int((a + chunk) * SR) + int(xf * SR))
        if c[i:j].max() > 1e-4:
            y = np.asarray(src((j - i) / SR + .02, k)); y = np.stack([y, np.roll(y, 211)], 1) if y.ndim == 1 else y; y = y[:j - i].astype(np.float32); m = len(y); e = np.ones(m, np.float32); q = int(xf * SR); e[:q] = np.linspace(0, 1, q) if k else 1; e[-q:] *= np.linspace(1, 0, q) if j < n else 1; B.b[i:i + m] += y * (c[i:i + m] * e * g)[:, None]
        a += chunk; k += 1
u1 = lambda x: x / (np.abs(x).max() + 1e-9)
def air(g=.0040, chunk=24.0):
    """A room is never quite silent. Without this there were holes of pure nothing between two phrases, and they sounded like a fault."""
    a = 0.0; k = 0
    while a < TOT:
        i, j = int(a * SR), min(n, int((a + chunk + 1.0) * SR)); y = np.stack([filt(np.random.default_rng(300 + k * 2 + q).normal(0, 1, j - i), [70, 620], 'band') for q in (0, 1)], 1); y = y / y.std(); e = np.clip(np.arange(j - i) / SR, 0, 1) if k else np.ones(j - i); e = e * (np.clip((j - i - np.arange(j - i)) / SR, 0, 1) if j < n else 1); B.b[i:j] += (y * (g * np.sqrt(e))[:, None]).astype(np.float32); a += chunk; k += 1
air()
def rustle(d, k):
    """Wind in dry leaves, and now and then one that runs along the road."""
    r = np.random.default_rng(60 + k); m = int(d * SR); tt = np.arange(m) / SR; g = .45 + .35 * np.sin(tt * .8 + k) * np.sin(tt * .31 + 1) + .2 * np.sin(tt * 2.1 + 2 * k); y = filt(r.normal(0, 1, m), [120, 460], 'band') * .32 * g + filt(r.normal(0, 1, m), [1800, 6500], 'band') * .05 * np.clip(g, 0, 1) ** 2
    for i in range(int(d / 2.4)): x = np.asarray(leaves(.35, int(r.integers(1, 999)), 60)); x = x if x.ndim == 1 else x.mean(1); q = int(r.uniform(0, max(.1, d - .6)) * SR); e = min(len(x), m - q); y[q:q + e] += u1(x)[:e] * r.uniform(.02, .06)
    return y
lay(night_, lambda d, k: u1(np.asarray(crickets(d, 4 + k))) * .30, .21); lay(wind_, rustle, .62); lay(river, lambda d, k: .7 * u1(np.asarray(lapping(d, 5 + k))) * .5 + (filt(white(d), [180, 900], 'band') * .20)[:, None], .30)
lay({q: v for q, v in moans.items() if q in near_}, lambda d, k: horde('L4', d, 22, 11 + k), .30); lay({q: v for q, v in moans.items() if q not in near_}, lambda d, k: horde('L4', d, 14, 31 + k, .8), .26)
lay(fridge, lambda d, k: mains(d), .035)
def dawn(d, k):
    out = np.zeros((int(d * SR), 2)); r = np.random.default_rng(80 + k); t = .3
    while t < d - 1.2: y = u1(np.asarray(chirps(int(r.integers(1, 99)), r.uniform(3000, 4300), int(r.integers(3, 8))))); y = y if y.ndim == 1 else y.mean(1); p = r.uniform(-.8, .8); q = int(t * SR); m = min(len(y), len(out) - q); g = r.uniform(.15, .8); out[q:q + m, 0] += y[:m] * g * (1 - p); out[q:q + m, 1] += y[:m] * g * (1 + p); t += r.uniform(.7, 2.4)
    return reverb(out, 1.2, .35, 6000, .4, 81)[:int(d * SR)]
lay(birds, dawn, .055)
# no moaning: from the moment the small hand finds the big one
cut_(B, T_HAND + .30, st('s_handh')[1] + .02, .16, .5, .01)

# ---------------- small sounds ----------------
def thud(t, g=.5, f=60, pan=0): X.add(thump(f), t, g, pan); X.add(filt(white(.12), [150, 1200], 'band') * decay(.12, .03), t, g * .5, pan)
def cloth(t, g=.22, d=.4, pan=0): X.add(filt(white(d), [250, 2600], 'band') * adsr(d, .08, d * .6), t, g, pan)
def paper_(t, g=.20, pan=.2): X.add(filt(white(.26), [900, 6500], 'band') * adsr(.26, .06, .16) * (.6 + .4 * np.sin(2 * np.pi * 17 * T(.26))), t, g, pan); X.add(filt(white(.05), [300, 2500], 'band') * decay(.05, .012), t + .22, g * 1.1, pan)
def bell_(m, t, g=.08, pan=0, d=1.6): X.add(reverb(glock(hz(m), d), 1.6, .5, 6000, .45), t, g, pan)
def tag_(t, f=420, g=.13, pan=0): X.add(pop(f), t, g, pan); X.add(filt(white(.05), [300, 2200], 'band') * decay(.05, .012), t + .02, g * .7, pan)
def good(t, g=.08): X.add(ding(), t, g, .3); X.add(pop(600), t, g * 1.6, .3)
def bad(t, g=.06, pan=0): X.add(buzz(), t, g, pan)
def pen(t, d=.16, g=.05, pan=.1): X.add(filt(white(d), [1500, 5600], 'band') * adsr(d, .015, .03) * (.75 + .25 * np.sin(2 * np.pi * 31 * T(d))), t, g, pan)
def drone(ms, t0, t1, g=.10, a=.8, r=.8, cut=900): d = t1 - t0; M.add(pad([hz(m) for m in ms], d, min(a, d * .45), min(r, d * .45), cut, .005), t0, g * 1.5)
def low(t, g=.30, m=34, d=1.6): M.add(np.tanh(filt(tone(hz(m), d, (1, .7, .5, .3, .2)), 300) * 1.4) * decay(d, d * .33, .006), t, g); X.add(boom(d, hz(m) * .95), t, g * .8)
def keys(ms, t, g=.10, d=2.2, gap=.03): [M.add(reverb(epiano(hz(m), d), 1.8, .5, 5000, .45), t + i * gap, g / (1 + .25 * (len(ms) - 1)), -.2 + .4 * i / max(1, len(ms) - 1)) for i, m in enumerate(ms)]
def bsn_(ms, t, gap=.17, g=.10, d=.2): [M.add(reverb(bassoon(hz(m), d), .8, .2, 4000, .2), t + i * gap, g) for i, m in enumerate(ms)]
def gary_(t, g=.10, up=0): bsn_([m + up for m in (55, 58, 50)], t, .20, g, .22)      # his three notes
def music(x, t0, length, db, auto=None, a=.02, r=.30):
    """db: how loud it is on average, in the finished mix, while it plays. auto: [(second of the film, more or less dB)]."""
    x = np.asarray(x, np.float32); x = x if x.ndim == 2 else np.stack([x, x], 1); m = max(1, int(length * SR)); q = np.sqrt((x[:m] ** 2).mean()) + 1e-9; k = np.arange(len(x)) / SR; e = np.clip(k / a, 0, 1)
    if auto: e = e * 10 ** (np.interp(t0 + k, [p for p, _ in auto], [v for _, v in auto]) / 20)
    if r and len(x) > int((length + r) * SR): e = e * np.clip((length + r - k) / r, 0, 1)
    LongMix.add(M, x * e[:, None].astype(np.float32), t0, 10 ** (db / 20) / .80 * 1.21 / q)
def tip(t0, t1, db=-31.5, beat=.42, b0=0, auto=None, r=.35, **k): b1 = b0 + max(1, int((t1 - t0) / beat + .02)); music(tiptoe(beat, b0, b1, **k), t0, (b1 - b0) * beat, db, auto, r=r); return b1
def band(clock, b0, b1, db, treat=None, auto=None, a=.02, r=.30, **k): x = march(clock, b0, b1, **k); x = treat(x) if treat else x; music(x, clock(b0), clock(b1) - clock(b0), db, auto, a, r)
def low_(x, cut=900): return filt(np.asarray(x).T, cut).T

# ---------------- every new night ----------------
PH = [65, 70, 69, 70, 65, 67, 62]
for k in range(1, 6):
    t = CS[k]; paper_(t + .05, .16); X.add(knock(300, .07), t + .30, .30, .2); X.add(boom(1.6, 48), t + .30, .22)
    for i, m in enumerate(PH[:(0, 2, 3, 4, 5, 7)[k]]): bell_(m + 12, t + .50 + i * .15, .055, -.3 + .1 * i, 1.4)

# ================ the first seconds ================
X.add(boom(2.2, 43), .0, .50); drone((34, 41, 46, 49), .0, 3.3, .15, .10, .8, 700); X.add(groan('L4', 'bm_lewis', 'oh', 82, 2.0), .10, .20, -.5); X.add(groan('L4', 'bm_lewis', 'ugh', 96, 1.8), 1.5, .15, .5)
a, b = st('s_rules0'); X.add(whoosh(.35), a - .05, .16); paper_(a + .16, .22, 0); a2 = st('s_crash')[0]
k1 = tip(a + .10, A('h2', 14) + .02, -30.8, .33, 0, tick_=1.0)
t1, t2 = A('h2', 6), A('h2', 13); [X.add(tick(1500 + 26 * i), t1 + (t2 - t1) * (i / 26) ** .75, .035 + .003 * i, .1) for i in range(27)]; X.add(sweep(180, 900, t2 - t1, 2.2) * adsr(t2 - t1, .5, .02) * .5, t1, .05); t = t2 + .10; X.add(power_down(.7, 170), t, .30); X.add(zap(.35), t, .14); X.add(clank(150, .8), t, .18); X.add(hiss(.9), t + .2, .05)
a, b = st('s_every')
for i in range(4): t = a + .10 + i * .34; X.add(knock((170, 420, 230, 520)[i], .12), t, .26, (-.7, -.4, .4, .7)[i]); X.add(pop(500 + 90 * i), t + .16, .12, (-.7, -.4, .4, .7)[i]); bell_((70, 74, 77, 82)[i], t + .16, .05)
low(b - .30, .16, 34, .6)
a, b = st('s_bitten'); t = A('h3', 11); X.add(heart(), a + .10, .42); X.add(heart(), a + .80, .46); X.add(chomp(), t - .03, .62); X.add(crustcrack(.8, 4), t, .34); X.add(boom(1.8, 40), t, .62); M.add(pad([hz(m) for m in (34, 46, 49, 52, 58)], 2.0, .02, 1.2, 1500, .012), t, .36); X.add(under(np.asarray(bubbling(1.3, 16, 120, 420, 5)), 900), t + .35, .13); X.add(groan('L4', 'bm_lewis', 'aw', 74, 1.4), t + .75, .10)
a, b = st('s_title'); ta = A('title', 6) - .06; X.add(whoosh(.5, False), a, .10); X.add(boom(2.2, 42), S0('title') - .05, .62); band(lambda q: S0('title') + .02 + q * .56, 0, 4, -27.5, None, None, z=.55, parts=('bone', 'sousa', 'althorn'), wet=.35, r=.5); X.add(reverb(rub(.5, 180, 1200), .6, .2, 3000, .2), ta, .12); X.add(sweep(240, 90, .5) * adsr(.5, .02, .3), ta, .14); M.add(pad([hz(m) for m in (34, 41, 49, 53, 58)], 2.2, .1, 1.2, 1100, .010), ta, .24)

# ================ night one ================
a = st('s_sneeze')[0]; t = A('n1a', 8) + .05; sn, at = sneeze('L4', 'am_puck', 3); X.add(sn, t - at, .42, .4); X.add(gasp(.35), t - .62, .06, .4); X.add(filt(white(.5), [1500, 7000], 'band') * decay(.5, .12), t + .02, .07, .1); drone((58, 62, 65), a, t - .1, .05, .3, .05, 1500)
a, b = st('s_leave'); [X.add(flaps(3, .05, 900 + 60 * i), a + .15 + i * .21, .10, 0) for i in range(int((b - a - .9) / .21))]; [X.add(pass_by(1.0, 90, 900, 3 + i), a + .15 + i * .26, .10, -.3 + .1 * i) for i in range(6)]; X.add(horn(.35), a + .62, .05, -.5); X.add(horn(.25), a + 1.15, .04, .5); X.add(knock(220, .12), b - .62, .20); low(b - .60, .12, 34, .9)
a, b = st('s_phones'); X.add(filt(np.asarray(ninetyone(1, .22, True)).T[:, :int((b - a) * SR)], [500, 4200], 'band').T, a, .10); [X.add(brush(.22), a + .1 + i * .26, .07, -.2) for i in range(6)]
a, b = st('s_onehundred'); T1 = A('n1b', 5); X.add(np.asarray(creak(.4, 220, 330, 3)), a, .10); X.add(boom(1.6, 46), T1 - .02, .46); drone((34, 41, 46, 49, 53), T1 - .05, b + .3, .19, .05, .6, 1100); X.add(gasp(.35), T1 + .30, .06)
a, b = st('s_slow')[0], S1('n1c') + .2; t = A('n1b', 12); X.add(sweep(520, 300, .7) * adsr(.7, .05, .3), t, .05, .2); tag_(t - .02, 330, .12, .5); k1 = tip(a + .05, a + 1.55, -31.5, .39, 0)
a, b = st('s_dontstop'); [(X.add(tick(900 + 90 * i), a + i * (b - a) / 4 + .02, .16), X.add(bell(262 * 2 ** (i * 2 / 12), 1.0), a + i * (b - a) / 4 + .02, .05)) for i in range(4)]; [X.add(clank(620, .3), a + .12 + i * .33, .07, .1) for i in range(6)]
a, b = st('s_onebite'); T1, T2 = A('n1c', 5), A('n1c', 13); X.add(chomp(), A('n1c', 2), .22); bad(A('n1c', 2) + .04, .03); drone((43, 50, 55, 58), a, T2, .09, .5, .10, 900); [M.add(reverb(epiano(hz(m), 1.0), 1.2, .4, 4000, .4), T1 - .1 + i * (T2 - T1) / 7, .045, -.6 + .18 * i) for i, m in enumerate((55, 58, 62, 63, 62, 58, 55))]; drone((43, 47, 50, 53, 59), T2 - .02, b + .15, .13, .03, .5, 1500); X.add(groan('L4', 'am_onyx', 'uh', 98, .9), T2 + .15, .10); bell_(83, T2, .04)
a = st('s_list')[0]; f = lambda i: A('n1d', i); tip(a + .05, st('s_weapons')[0] + .2, -32.5, .42, 0); T_ = (f(6), f(14), f(16), f(18), f(25))
X.add(knock(120, .26), T_[0], .38, -.1); X.add(slosh(.9, 4), T_[0] + .03, .10, -.1); X.add(knock(330, .14), T_[1], .26, .1); X.add(click(1300), T_[1] + .22, .14, .1); X.add(knock(180, .2), T_[2], .30, .3); X.add(squelch(.12), T_[2] + .20, .08, .3); X.add(knock(520, .08), T_[3], .20, .5); X.add(peawhistle(.22), T_[3] + .55, .045, .5); X.add(squeaky(.18, 1500), T_[4] + .02, .06, .5); X.add(knock(420, .08), T_[4], .18, .5)
tag_(f(7), 520, .10, .3); tag_(f(9), 440, .08, .3); tag_(f(19), 480, .08, .3); [pen(q + .10, .12, .035, -.6) for q in T_]
a, b = st('s_weapons'); paper_(a + .20, .16, -.1); paper_(a + 1.15, .16, -.1); T1 = f(35) - .05; drone((43, 50, 58), a, T1, .055, .4, .04, 800); X.add(shimmer([hz(m) for m in (70, 74, 77, 82)], .05, 1.0), T1, .030, .3); M.add(march(lambda q: q * .20, 24, 26, .12, ('trumpet', 'bone', 'sousa')), T1, .085); bsn_((58, 53), T1 + .85, .24, .09)
a, b = st('s_cans'); T1 = A('n1e', 8); [X.add(clank(700 + 34 * i, .16), T1 - .07 + .9 * i / 30, .050 + .0012 * i, -.3 + .022 * i) for i in range(30)]; tag_(T1 + .95, 300, .13, .6); tip(a + .2, T1 - .1, -33.5, .42, 0)
a, b = st('s_electric'); t = T_BLACKOUT; X.add(toymotor(t - a - .15, 120, 210), a + .15, .045, .2); X.add(shimmer([hz(m) for m in (74, 77, 82)], .06, .8), a + .15, .025, .2); X.add(power_down(.75, 150), t, .34); X.add(boom(1.2, 44), t + .02, .30); [X.add(plip(1250 - 160 * (i % 2), .5), t + q, .045) for i, q in enumerate((.72, .80, 1.55, 1.63))]; bsn_((53, 46), S1('n1e') + .10, .26, .10)
a, b = st('s_dinner'); X.add(clink(2100), a + .10, .05, -.3); X.add(clink(2500, 2), a + .22, .05, .3); keys((46, 53, 58, 61), a + .05, .06, 2.0, .05); X.add(drip(980), a + 1.55, .06)
a, b = st('s_wash')[0], st('s_hum')[0]; X.add(tap(b - a + 2.2), a, .085); [X.add(rub(.16, 400, 3600), a + .15 + i * .21, .09, -.2 + .4 * (i % 2)) for i in range(int((b - a + 1.6) / .21))]; tip(a, S1('n1f') - .2, -34.5, .42, 0, low=.6)
hum_ = lambda P, o=-12: [(hz(m + o), d) for _, d, m in P]
X.add(reverb(humming(hum_(HUM1), 1.0, 1.0, 77), .6, .14, 4200, .16), HUM1[0][0], .27, .1)
z_ = choir('L4', [(q - HUM2[0][0] + .05, d, m, 1) for q, d, m in HUM2], HUM2[-1][0] + HUM2[-1][1] - HUM2[0][0] + .4, 6, 3, .07, .014, .55, 1500); X.add(z_, HUM2[0][0] - .05, .30, -.45); drone((33, 40, 45, 46), HUM2[0][0] + .7, S1('n1g') + .2, .10, 1.2, .8, 520)
a, b = st('s_second'); [X.add(heart(), a + .25 + i * .72, .34) for i in range(4)]
a, b = st('s_look')[0], st('s_song')[0]; X.add(rings(.4), a + .03, .11); cloth(a + .02, .14, .5); drone((34, 41, 46, 53), a + .3, S0('n1i'), .065, 1.6, 1.0, 620)
for w, ms in ((17, (70, 74, 77)), (21, (69, 74)), (25, (65,)), (32, (62, 65, 70, 74))):      # he counts them, and a music box counts along
    for i, m in enumerate(ms): bell_(m + 12, A('n1h', w) - .02 + i * .15, .050, -.3 + .2 * i)
a, b = st('s_song'); t0 = T_SONG1; band(lambda q: t0 + q * SLOW, -1, 6, -25.5, lambda x: faraway(x, 900), [(t0 - 1.6, -9), (S1('n1i') + .1, -8), (S1('n1i') + 1.0, 0), (b - .5, 0), (b, -14)], a=.4, r=1.0, z=1.0, parts=('trumpet', 'bone', 'sousa', 'clar'), wet=.3)

# ================ night two ================
a, b = st('s_spoon'); [X.add(clank(560 + 60 * (i % 3), .3), a + .175 + i * .349, .11, .2) for i in range(5)]; tag_(a + .5, 420, .11, .5); a, b = st('s_shoe'); [X.add(knock(190 + 20 * i, .16), a + q, g, .2) for i, (q, g) in enumerate(((.196, .30), (.589, .10), (.982, .30)))]; X.add(clank(330, .4), a + .196, .08, .2); tag_(a + .15, 380, .11, .5); a, b = st('s_kind'); X.add(shimmer([hz(m) for m in (70, 74, 77, 82, 86)], .07, 1.2), a + .1, .035, .2); tag_(a + .15, 560, .10, .5); X.add(clank(300, .6), b - .30, .045, .2)
a, b = st('s_next')[0], S1('n2b') + .1; tip(a, b, -32.0, .43, 0, tick_=.6); X.add(plip(900, .6), A('n2b', 7), .09, .3); X.add(shimmer([hz(m) for m in (77, 82)], .06, .7), A('n2b', 7) + .1, .022, .3); t = A('n2b', 18); [X.add(pop(260 + 14 * i), t - .1 + i * .075, .035, -.6 + .08 * i) for i in range(15)]; X.add(np.asarray(leaves(.6, 21, 90)), st('s_know')[0] + .02, .12); X.add(click(1200), st('s_know')[0] + .5, .10, .3)
a, b = st('s_twenty'); tag_(S0('n2c'), 620, .13); good(A('n2c', 2) + .25, .05); t = A('n2c', 3) - .1; tag_(t, 240, .14); drone((34, 40, 46), t, T_19[1], .12, .15, .10, 900); X.add(footfall(np.random.default_rng(4), .8), T_19[0] - .04, .20, .4); X.add(groan('L4', 'bm_lewis', 'ngh', 92, .8), T_19[0] + .10, .22, -.4); X.add(groan('L4', 'af_nicole', 'oh', 190, .7), T_19[0] + .18, .16, -.1); X.add(boom(.9, 50), T_19[0] + .06, .28); bad(A('n2c', 6) + .1, .05); X.add(footfall(np.random.default_rng(5), .8), T_19[1] - .02, .18, .5); X.add(breath_out(.7), T_19[1] + .35, .05, .4)
a, b = st('s_chew'); T1 = A('n2d', 5); [X.add(np.asarray(leaves(.35, 31 + i, 120)), a + .1 + i * .7, .05, .3) for i in range(int((T1 - a) / .7))]; [(X.add(chomp(), T1 + .02 + i * .30, .16 + .03 * i, .3), X.add(np.asarray(leaves(.28, 41 + i, 160)), T1 + .02 + i * .30, .13, .3)) for i in range(3)]; drone((43, 46, 50), a, b, .055, .6, .3, 600)
a, b = st('s_gary'); X.add(click(1300), a + .05, .10); gary_(A('n2d', 7) + .02, .13); tag_(A('n2d', 7), 340, .12, .4); [(X.add(chomp(), Z('n2d', 14) - .55 + i * .36, .09), X.add(np.asarray(leaves(.25, 51 + i, 150)), Z('n2d', 14) - .55 + i * .36, .07)) for i in range(3)]
a, b = st('s_officers'); f = lambda i: A('n2e', i); X.add(whoosh(.3), a, .10); X.add(rub(1.1, 200, 1200), a + .65, .045, -.3); X.add(knock(620, .07), a + 2.24, .16, -.2); X.add(knock(880, .05), a + 2.36, .08, -.2); [X.add(footfall(np.random.default_rng(210 + i), .7), a + .3 + i * .60, .12, .5) for i in range(int((b - a - .4) / .6))]; [X.add(snare(.12, i % 7, .4), a + .35 + i * .12, .055 + .012 * (i % 4 == 0), -.2) for i in range(0, 24)]; [X.add(snare(.10, i % 5, .5), f(3) + 1.2 + i * .055, .020 + .003 * i, -.2) for i in range(14)]; X.add(knock(120, .2), f(9), .40, .2); X.add(thump(70), f(9), .34, .2); X.add(whoosh(.25), b, .08); [X.add(pop(380 + 40 * i), f(12) + .20 + i * .10, .10, -.6 + .17 * i) for i in range(8)]; good(f(20) + .02, .08); tip(f(12), S1('n2e') + .2, -33.5, .40, 0, tick_=1.0); bad(f(34) + .32, .06); X.add(squeaky(.2, 1400), f(34) + .28, .05)
a, b = st('s_grains'); X.add(boom(1.2, 46), S0('z1'), .26); M.add(march(lambda q: q * .8, 28, 30, 1.0, ('bone', 'sousa', 'althorn')), S0('z1') + .02, .12); [X.add(chomp(), S1('z1') + .35 + i * .33, .10) for i in range(2)]
a, b = st('s_drawer'); t = A('n2f', 8) - .30; X.add(np.asarray(slide(.5)), t, .16); X.add(clank(900, .3), t + .40, .05); X.add(shimmer([hz(m) for m in (65, 70, 74, 77, 82, 86, 89)], .06, 1.8), t + .15, .045); M.add(pad([hz(m) for m in (46, 58, 62, 65, 70, 74)], b - t + .3, .25, .4, 2200, .004), t + .12, .22); drone((43, 50, 58), a, t, .05, .3, .05, 600)
a, b = st('s_eat3'); [(X.add(cork(), a + .15 + i * 1.08, .07, .2), X.add(slurp(.5), a + .42 + i * 1.08, .10, .1), X.add(knock(260, .1), a + .92 + i * 1.08, .16, .3)) for i in range(3)]; tip(a, b - .1, -33.0, .40, 0, lead='clar', major=True)
a, b = st('s_fridge2'); X.add(click(1300), a + .08, .12); drone((43, 50, 55, 62), a + .2, S0('n2g') + 6, .055, 1.5, 1.0, 800); f = lambda i: A('n2g', i); [keys(ms, t, .085, 2.6) for ms, t in (((46, 58, 62, 65), f(15) - .05), ((43, 55, 58, 62), f(17)), ((39, 55, 58, 63), f(25)), ((41, 57, 60, 65), f(32)))]; pen(f(22), .5, .035); pen(f(32), .5, .035)
f = lambda i: A('n2h', i); tag_(f(10) - .05, 470, .12, -.2); tag_(f(15) - .05, 560, .12, .3); [keys(ms, t, .075, 2.4) for ms, t in (((46, 53, 58, 62), S0('n2h')), ((43, 50, 58, 62), f(9)), ((41, 53, 57, 63), f(14)), ((46, 53, 58, 65), f(20)))]; [X.add(tick(1700), f(15) + .1 + i * .06, .025, .3) for i in range(9)]
a = st('s_names')[0]; [pen(a + .1 + i * .18, .15, .055, -.5 + .25 * i) for i in range(5)]; [bell_(m, a + .16 + i * .18, .040, -.5 + .25 * i) for i, m in enumerate((74, 77, 79, 82, 86))]; X.add(shutter(), A('n2i', 17), .16, .4); drone((43, 50, 55, 58), A('n2i', 6), S0('n2j') + .3, .060, 1.5, .8, 800); [bell_(m + 12, A('n2i', w) + i * .15, .045, q) for w, ms, q in ((13, (62, 65, 70, 74), -.4), (27, (65,), .4)) for i, m in enumerate(ms)]
a, b = st('s_waiting'); t = A('n2j', 5) - .1; keys((46, 53, 58, 62, 65), t, .13, 3.2); music(wind([(0, 1.0, 70, .9), (1.0, .5, 69, .8), (1.5, .5, 70, .8), (2.0, 1.0, 65, .9), (3.0, 1.6, 67, .8)], 5.2, 'clar', .15, 9, .05), t + .30, 4.4, -29.5, r=.6); drone((34, 46, 53, 58), t, b, .09, .4, .8, 900)

# ================ night three ================
a, b = st('s_lib3'); tag_(A('n3a', 6), 300, .12, .5); tip(a, S1('n3a') + .2, -32.0, .46, 0, tick_=.7); f = lambda i: A('n3a', i); a, b = st('s_ab'); [(pen(f(q), .3, .06, p), tag_(f(q) - .05, 480, .07, p)) for q, p in ((19, -.5), (22, .5))]; pen(f(22) + .2, .5, .05); t = f(24); X.add(boing(150, .4), t, .06); [X.add(knock(300 + 60 * i, .08), t + .05 + i * .09, .14) for i in range(3)]
a, b = st('s_go'); f = lambda i: A('n3b', i); T1, T2, T3 = f(0) + .35, f(3) - .05, f(4) - .12; tag_(T1 - .3, 260, .13, -.2); X.add(groan('L4', 'bm_lewis', 'oh', 84, 1.2), T1, .26, -.4); X.add(whoosh(.45), T2, .28, .4); [X.add(footfall(np.random.default_rng(i), .9), T2 + i * .075, .20, .2 + .1 * i) for i in range(6)]; X.add(squeal(.35), T3 - .02, .04, .6); [X.add(footfall(np.random.default_rng(20 + i), .9), T3 + i * .15, .18, .5 - .1 * i) for i in range(4)]; tag_(T3 + .1, 520, .11, .3)
a, b = st('s_chase')[0], T_TRIKE; tip(a, st('s_six')[0] - .05, -30.0, .66, 0, lead='sousa', tick_=1.0, low=.8); X.add(boing(110, .5), A('n3c', 2), .07); tag_(A('n3c', 2) - .05, 240, .12)
for t in np.arange(a + .2, st('s_slip')[0], .92): X.add(footfall(np.random.default_rng(int(t * 7) % 99), .62), t, .13, -.4)
a, b = st('s_tie'); [X.add(rub(.10, 700, 3000), a + .2 + i * .22, .07, .2) for i in range(6)]; a, b = st('s_soup3'); X.add(woodcreak(.4, seed=21), a + .02, .05, .2); X.add(slurp(.45), a + .45, .10, .2); a, b = st('s_slip'); f = lambda i: A('n3c', i); T1, T2 = f(24) - .1, f(29) - .05; X.add(squeaky(.18, 900), f(21), .05, -.2); [X.add(footfall(np.random.default_rng(40 + i), .95), T1 + i * .13, .17, .3 - .1 * i) for i in range(4)]; X.add(whoosh(.45), T2, .14, 0); X.add(boing(210, .35), T2 + .62, .09, -.1); X.add(clap(), T2 + .60, .10, -.1)
a, b = st('s_six'); [X.add(tick(1300 if i % 2 else 1000), a + .1 + (b - a - .4) * (i / 30) ** .9, .075) for i in range(31)]; tag_(a + .15, 420, .10, .5); tag_(A('n3d', 5), 260, .13, .5); X.add(bell(196, 1.6), b - .32, .07, .5)
a, b = st('s_backw')[0], T_TRIKE; tip(a, b - .1, -30.8, .60, 0, lead='sousa', tick_=1.0, low=.8); [X.add(footfall(np.random.default_rng(60 + i), .62), a + .1 + i * .88, .13, -.5) for i in range(7)]; [X.add(footfall(np.random.default_rng(80 + i), .95), a + .35 + i * .44, .10, .2) for i in range(int((b - a - .4) / .44))]
t = T_TRIKE; X.add(brassbell(1900, .7, 2, .10), t, .13, .3); X.add(clank(260, .8), t + .02, .24, .2); X.add(whoosh(.3), t, .16); X.add(boom(1.2, 52), t + .30, .46, .3); X.add(knock(130, .22), t + .30, .40, .3); X.add(clank(410, .9), t + .34, .20, .3); X.add(dishes(.5, 8, 4), t + .36, .06, .4); [X.add(tick(1900 - 60 * i), t + .50 + .06 * i * (1 + .06 * i), .05, .4) for i in range(10)]
a, b = st('s_ten'); X.add(drum(48), a + .05, .55); X.add(boom(1.4, 42), a + .05, .30); t = A('n3e', 2) - .1; X.add(drum(48), t, .65); X.add(boom(1.6, 40), t, .40); drone((34, 40, 46, 49), a, st('s_over')[0] + .1, .15, .8, .06, 760); tag_(a + .06, 260, .07, -.5); tag_(t + .02, 220, .08, -.5)
a, b = st('s_bends'); X.add(np.asarray(creak(1.0, 90, 130, 4)), a + .05, .08); X.add(groan('L4', 'bm_lewis', 'oh', 70, 1.9), a - .05, .30); X.add(heart(), a + .1, .36); X.add(heart(), a + .65, .38); X.add(heart(), a + 1.15, .42)
a, b = st('s_over'); [(X.add(footfall(np.random.default_rng(90 + i), .55), a + q, .34, p), X.add(thump(54), a + q, .26, p)) for i, (q, p) in enumerate(((1.05, -.1), (2.10, .4)))]; f = lambda i: A('n3e', i); tag_(f(14) - .05, 430, .10, -.5); tag_(f(17) - .1, 520, .10, .5); bsn_((58, 55, 58, 50), a + .30, .30, .09); X.add(boing(140, .4), f(18) + .02, .06, .3); X.add(breath_out(.8), b - .75, .05)
a, b = st('s_mbx'); drone((43, 50, 58, 62), a, T_HAND + .4, .070, 1.2, .3, 900); t = A('n3f', 4) - .02; bell_(77, t, .05); bell_(82, t + .17, .05)
# the small hand
t = T_HAND; X.add(clap(), t + .52, .05); X.add(thump(90), t + .52, .30); keys((46, 53, 58, 62, 65, 70), t + .50, .20, 3.6, .035); drone((34, 46, 53, 58, 62), t + .45, st('s_quiet')[1], .13, .6, 1.4, 1200); X.add(shimmer([hz(m) for m in (77, 82, 86, 89)], .09, 1.6), t + .62, .028)
a, b = st('s_hard'); X.add(whine(.35, 420, 4), a + .5, .035, -.3); bsn_((62, 58, 55), S1('n3g') - .1, .18, .07); [X.add(rubbery(.2, 240, 3 + i), a + .7 + i * .9, .03, -.3) for i in range(2)]
a = st('s_ran')[0]; f = lambda i: A('n3h', i); tag_(a + .15, 560, .10); tip(a + .05, f(23) - .1, -32.8, .43, 0, lead='clar', major=True, low=.8); [X.add(tick(1500), f(11) + i * .10, .045, .1 + .05 * i) for i in range(8)]; tag_(f(15), 520, .11, .5); [X.add(tick(1500), f(17) + i * .10, .045, -.2 - .05 * i) for i in range(6)]; tag_(f(21), 400, .11, -.5); t = f(28) - .04; X.add(knock(110, .22), t, .48); X.add(thump(66), t, .40)
a, b = st('s_five3'); tag_(A('n3i', 3) - .05, 300, .13, .3); drone((43, 50, 55), a, b, .05, .4, .3, 700); a, b = st('s_homew'); [(paper_(a + .15 + i * .10, .05, -.6 + .24 * i), bell_((74, 77, 79, 82, 84, 86)[i], a + .15 + i * .10, .040, -.6 + .24 * i)) for i in range(6)]; tip(a, b, -33.0, .40, 0, lead='uke', major=True)
a, b = st('s_every3'); [bell_(m, a + .15 + .16 * i, .050, -.7 + .23 * i, 2.2) for i, m in enumerate((74, 77, 79, 82, 84, 86, 89))]; drone((46, 53, 58, 62, 65), a, b, .11, .5, .6, 1500)

# ================ night four ================
a = st('s_read')[0]; X.add(click(1300), a + .1, .10); f = lambda i: A('n4b', i); T1 = f(7); tip(a, T1 + 1.0, -32.0, .43, 0, lead='clar', major=True, tick_=.6)
a, b = st('s_bowl'); paper_(a + .05, .14, -.5); t = max(T1 + 1.1, f(10) + .25); X.add(filt(white(.9), [70, 420], 'band') * adsr(.9, .5, .05) * (.6 + .4 * np.sin(2 * np.pi * 5 * T(.9))), t - .92, .16, -.2); X.add(pins(), t, .34, .1); M.add(march(lambda q: q * .19, 24, 27, .12, ('trumpet', 'bone', 'sousa')), t + .05, .085); X.add(boom(.9, 60), t, .22)
a, b = st('s_twin'); t = f(21) - .05; X.add(np.asarray(brush(.2)), t - .15, .10, -.3); X.add(slide_whistle(620, 1500, .55)[::-1], t, .050); X.add(whoosh(.5), t, .10); X.add(pop(700), t + .56, .16, .3); keys((58, 65, 70, 74), t + .60, .10, 2.0); bell_(86, t + .62, .05); bell_(89, t + .76, .05)
a = st('s_pike')[0]; t = A('n4c', 7) - .5; paper_(t, .14, -.4); drone((43, 50, 55, 58), a, st('s_walter')[0], .060, .8, .5, 800); X.add(meow(480, .7, 4, .25), Z('n4c', 11) + .02, .12, .2); t = Z('n4c', 11) + .28; X.add(purr(2.0), t + .25, .10, .1); keys((46, 53, 58, 62, 65), t + .05, .12, 2.8); tag_(A('n4c', 12) - .05, 480, .11, .1); bell_(82, t + .3, .04)
a, b = st('s_skip'); f = lambda i: A('n4d', i); [X.add(footfall(np.random.default_rng(130 + i), .9), a + .1 + i * .39, .10, .4 - .08 * i) for i in range(6)]; gary_(f(8) + .05, .11); tip(a, f(13), -33.5, .43, 0, lead=None, major=True); a, b = st('s_carrot4'); [X.add(crunch(.14), a + .97 + i * .30, .16 - .02 * i, .1) for i in range(4)]; X.add(groan('L4', 'bm_lewis', 'uh', 110, .5), a + .58, .10, .1); tag_(f(18) - .05, 460, .09, -.4)
f = lambda i: A('n4e', i); a = st('s_couch')[0]; drone((43, 50, 58), a, f(6), .045, .6, .3, 700); [keys(ms, t, .10, 2.6) for ms, t in (((43, 55, 58, 62), f(6) - .05), ((39, 51, 58, 63), f(9) - .05), ((38, 50, 57, 60), f(10)))]
a, b = st('s_eighty'); [X.add(tick(1300 + 14 * i), S0('n4d') + 5.0 + i * .175, .04, -.5 + .04 * i) for i in range(26)]; t = A('n4f', 3); tag_(t, 330, .15, .4); M.add(march(lambda q: q * .19, 26, 29, .12, ('trumpet', 'bone', 'sousa')), t + .02, .060); a, b = st('s_twentym'); paper_(a + .15, .16, .3); low(A('n4f', 10), .20, 31, 1.2); bsn_((55, 54, 50), S1('n4f') - .1, .22, .07)
a, b = st('s_radio4'); X.add(squelch(.14), a + .12, .18, -.4); X.add(static(.5, 160), a + .16, .06, -.4); i0 = S0('r1') - .06; X.add(radioair(S1('r1') + .3 - i0), i0, .030, -.4); X.add(squelch(.16, 2), S1('r1') + .22, .16, -.4); tag_(A('r1', 6), 520, .09, .3); tag_(A('r1', 11), 440, .10, .1); a1, b1 = st('s_fieldn'); R1 = np.asarray(rotor(b1 - a1 + .1)); X.add(under(R1 if R1.ndim == 1 else R1.mean(1), 1600) * np.linspace(.1, 1, len(R1) if R1.ndim == 1 else R1.shape[0]), a1, .035); drone((46, 53, 58), a + .4, b, .045, 1.5, .6, 700)
a, b = st('s_pat'); t = S0('n4g'); X.add(bell(233, 3.4), t - .02, .10); drone((34, 46, 53, 58, 63, 67), t, A('n4g', 1), .12, .10, .3, 1300); keys((43, 55, 58, 62), A('n4g', 1) - .1, .11, 3.2); keys((39, 55, 58, 63), A('n4g', 7), .10, 3.0); keys((41, 53, 57, 60), A('n4g', 12), .11, 3.0); X.add(rings(.3), A('n4g', 1) - .12, .06)
a, b = st('s_field4'); f = lambda i: A('n4h', i); tip(a, st('s_signs')[0] - .1, -33.0, .43, 0, tick_=.8); tag_(f(11) - .05, 300, .13); pen(st('s_with1')[0] + .1, .3, .05); [pen(f(18) - .1 + i * .13, .12, .06, .2) for i in range(4)]; [X.add(pop(300 + 20 * i), f(20) - .05 + i * .03, .05, -.4 + .05 * i) for i in range(12)]; bad(f(20) + .35, .06, .3); [pen(f(20) + .35 + i * .1, .10, .06, .3) for i in range(3)]
a, b = st('s_orders'); X.add(squeal(.5, 12, 1900, .05, .02, .05), a + .02, .035, -.5); X.add(on_radio(np.asarray(mumble(.9, 210, 4))), a + .35, .13, -.4); [X.add(plip(700, .5), b - .30, .06, .4)]
a, b = st('s_humm'); t = A('n4i', 11) - .05; z2 = choir('L4', [(.05 + (q - HUM2[0][0]) * .8, d * .8, m, 1) for q, d, m in HUM2[:6]], 3.0, 4, 3, .07, .014, .6, 1300); X.add(z2, t, .11); X.add(shimmer([hz(m) for m in (70, 77)], .07, .9), A('n4i', 13), .030); X.add(gasp(.3), A('n4i', 13) + .05, .04)
# the song again, and this time he walks towards it: the band never stops, only the way to it gets shorter
t0 = S0('n4j') - .55; B1 = int((T_BOOM - .10 - t0) / SLOW * 2) / 2; ck = lambda q: t0 + q * SLOW; x = march(ck, 0, B1, 1.0, ('trumpet', 'bone', 'sousa', 'clar', 'althorn', 'glock'), 4, .2); k = np.arange(len(x)) / SR + t0; m_ = np.interp(k, [t0, st('s_band')[0] - .3, st('s_band')[0] + .5], [0, .25, 1]); q = np.sqrt((x ** 2).mean()); f_ = faraway(x, 900)[:len(x)]; f_ = f_ * q / np.sqrt((f_ ** 2).mean()); x = f_ * (1 - m_)[:, None] + x * m_[:, None]; x[k > T_BOOM - .02] = 0
music(x, t0, B1 * SLOW, -28.5, [(t0, -7), (st('s_band')[0] - .1, -3), (st('s_band')[0] + .6, 0), (A('n4j', 22) - .1, -1), (Z('n4j', 35), 0), (S0('n4k'), -3.5), (S0('n4l'), -5), (S1('n4l'), -4.5), (S1('n4m'), -2)], a=1.2, r=.05)
a, b = st('s_foll'); [X.add(footfall(np.random.default_rng(150 + i), .9), a + .1 + i * .39, .10, -.6 + .06 * i) for i in range(9)]; t = A('n4j', 19) - .05; X.add(shimmer([hz(m) for m in (70, 74, 77, 82)], .07, 1.4), t, .030); X.add(triangle(), A('n4j', 31) + .30, .045, .3)
a = st('s_drumg')[0]; X.add(np.asarray(leaves(.4, 71, 80)), a + .25, .06); X.add(bassdrum(1.0, .9, 2, .6), Z('n4k', 7) + .12, .26); tag_(st('s_notime')[0] + .3, 300, .12)
a, b = st('s_sum'); f = lambda i: A('n4l', i); [pen(q, .28, .06, .3) for q in (a + .05, f(1), f(2) + .33)]; good(f(2) + .36, .06); tag_(f(3), 250, .11, .3); bsn_((55, 58, 54), S1('n4l') - .05, .2, .05)
a, b = st('s_stick'); t = T_BOOM; X.add(whoosh(.35, False), t - .55, .10); X.add(whoosh(.14), t - .13, .16); X.add(bassdrum(1.0, 1.4, 1, 1.2), t, 1.0); X.add(boom(2.6, 40), t, .70); X.add(reverb(bassdrum(.9, 1.0, 5), 3.0, .8, 1800, 1.4), t + .02, .34); X.add(cymbals(1.4, 3, .6), t, .05)
a, b = st('s_heads'); d = (b - a) / 6; [(X.add(whoosh(.13), a + i * d - .02, .10, -.5 + .2 * i), X.add(pop(260 + 45 * i), a + i * d + .10, .10, -.5 + .2 * i)) for i in range(6)]; low(b - .35, .26, 34, 1.2); X.add(groan('L4', 'bm_lewis', 'oh', 86, 1.0), S1('n4n') + .05, .12, .2)

# ================ night five: before it starts ================
a = st('s_ways')[0]; f = lambda i: A('n5a', i); tip(a, S1('n5a') + .3, -32.0, .43, 0, tick_=1.0); [(tag_(f(q), 420, .10, p), X.add(tick(1500), f(q) + .3, .04)) for q, p in ((17, .1), (23, .2))]; [tag_(f(q), 520, .08, .4) for q in (20, 25)]; pen(f(18), .9, .035); pen(f(24), 1.0, .035); t = st('s_note5')[0] + .1; paper_(t, .20, 0); X.add(knock(170, .2), t + .10, .30); X.add(tear(.25), t + .35, .05)
f = lambda i: A('n5b', i); a = st('s_last')[0]; tag_(f(6), 440, .09, -.4); drone((43, 50, 55, 58), a, T_BITE - .05, .055, .8, .05, 800); gary_(a + .35, .08); [X.add(crunch(.14), f(9) + .15 + i * .24, .13 + .02 * i, .1) for i in range(int((T_BITE - f(9) - .25) / .24))]
t = T_BITE; X.add(chomp(), t - .02, .62); X.add(crustcrack(.7, 6), t, .34); X.add(boom(1.6, 42), t, .55); X.add(cymbals(.9, 2, .7), t, .035); X.add(plip(1150, .7), t + .72, .06, .2); X.add(plip(900, .7), t + 1.02, .05, -.2)
a, b = st('s_upset'); X.add(whine(.45, 520, 3), a + .15, .06, .1); bsn_((58, 57, 55, 50), a + .55, .27, .08); X.add(whine(.4, 430, 5), S1('n5c') + .12, .05, .1)
f = lambda i: A('n5d', i); a, b = st('s_goner'); paper_(a + .05, .18, 0); drone((43, 50, 56), a + .3, f(12) - .1, .055, .6, .05, 800); t = f(14); X.add(squeaky(.22, 1300), f(12) + .05, .05); X.add(boom(1.6, 42), t, .42); M.add(march(lambda q: q * .34, 28, 30, .5, ('bone', 'sousa', 'althorn')), t + .02, .16); M.add(pad([hz(m) for m in (31, 43, 46, 49, 55)], 1.5, .01, 1.0, 1200, .010), t, .22)
a, b = st('s_wash5'); X.add(tap(b - a + .1, 9), a, .085); [X.add(rub(.16, 400, 3600), a + .4 + i * .23, .08, -.2 + .4 * (i % 2)) for i in range(int((b - a - .5) / .23))]; f = lambda i: A('n5e', i); tag_(f(10), 480, .09, .4); [X.add(tick(1400), f(10) + .2 + i * .22, .05, .4) for i in range(7)]; tip(a, f(27), -33.8, .43, 0, low=.8)
a, b = st('s_bandage'); [cloth(a + .1 + i * .3, .13, .26, .1) for i in range(3)]; tag_(f(19) - .1, 560, .10, .3)
a, b = st('s_close'); [X.add(tick(1000 if i % 2 else 1350), a + .1 + i * .30, .06) for i in range(int((b - a) / .30))]; X.add(under(np.asarray(rotor(f(33) - a + 1.0)).reshape(-1) if np.asarray(rotor(.1)).ndim == 1 else np.asarray(rotor(f(33) - a + 1.0)), 1400), a + .1, .055, -.2); tag_(f(28), 520, .09, -.5); tag_(f(36), 260, .10, -.4); X.add(groan('L4', 'am_onyx', 'uh', 100, .7), f(36) + .1, .07, -.4); drone((31, 38, 43, 46), a, b + .1, .10, 2.5, .10, 700)

# ================ the parade: every note stands on a stroke of his drum ================
H_ = [q for q, _ in HITS]; G_ = [g for _, g in HITS]
def pc(b):
    """The clock of the parade: beat 0 is his first stroke, and there are two beats to a stroke."""
    x = b / 2; i = int(np.clip(np.floor(x), 0, len(H_) - 2)); return H_[i] + (x - i) * (H_[i + 1] - H_[i])
beat_at = lambda t: 2 * float(np.interp(t, H_, np.arange(len(H_))))
for i, (t, g) in enumerate(HITS):
    late = t >= S0('n5j'); nar_ = g * (1.0 if t < S0('n5g') else (.62 if t < S0('n5j') else .56)); X.add(bassdrum(1.0, 1.1, 1 + i % 4, 1.0 if not late else .75), t, .74 * nar_); X.add(boom(1.0, 46), t, .24 * nar_)
cloth(st('s_drumup')[0] + .1, .14, .4, -.4); X.add(clank(480, .3), st('s_drumup')[0] + .5, .07)
t0 = st('s_drumup')[0]; band(lambda q: t0 + q * SLOW, 0, 3, -31.5, None, [(T_DRUM, 0), (pc(3), -3), (pc(4), -60)], z=1.0, parts=('trumpet', 'bone', 'sousa', 'clar'), seed=3, r=.4)      # they are still asleep
bT, bB, bF = 2 * round(beat_at(S0('n5g') + .3) / 2), 2 * round(beat_at(A('n5g', 6)) / 2), 2 * round(beat_at(A('n5g', 12)) / 2)
band(pc, bT, bB, -27.0, None, None, z=.75, parts=('sousa',), r=.15); band(pc, bB, bF, -26.0, None, None, z=.6, parts=('sousa', 'bone', 'althorn'), r=.15)
b8 = int(beat_at(S0('n5j') + .4) // 2) * 2; band(pc, bF, b8, -24.5, None, [(pc(bF), 0), (A('n5g', 18), 0), (S0('n5h'), -3.5), (A('n5h', 16), -3.5), (S1('n5h') + .1, -4), (S1('n5h') + .4, 0), (S0('n5i'), -3.5), (S1('n5i') + .1, -3.5), (S1('n5i') + .4, -1), (S0('n5j') + .3, -5)], z=.30, parts=('trumpet', 'clar', 'bone', 'althorn', 'sousa', 'glock'), snare_=.7, plates=.6, wet=.18, r=.2)
bL = int(beat_at(S0('n5k')) // 2) * 2; bM = int(beat_at(S0('n5n') - .1) // 2) * 2; bN = 2 * (len(H_) - 4)
band(pc, b8, bL, -29.5, lambda x: low_(x, 1500), None, z=.62, parts=('trumpet', 'clar', 'bone', 'althorn', 'sousa'), snare_=.4, wet=.4, r=.3); band(pc, bL, bM, -32.0, lambda x: low_(x, 700), [(S0('n5k'), 0), (S0('n5l'), -4), (S0('n5m'), -4), (S1('n5m') + .3, -1)], z=.8, parts=('trumpet', 'bone', 'sousa'), wet=.5, r=.4); band(pc, bM, bN, -28.0, lambda x: low_(x, 2200), [(S0('n5n') - .2, -4), (S1('n5n'), -1)], z=1.0, parts=('trumpet', 'clar', 'bone', 'sousa'), wet=.25, r=.5)
a = st('s_step')[0]; [X.add(footfall(np.random.default_rng(170 + i), .60), q, .22, .1) for i, q in enumerate((pc(bT), pc(bT + 1), pc(bT + 2)))]; tag_(a + .15, 300, .10, .5); tag_(A('n5g', 5) + .05, 420, .10, .5); X.add(boing(120, .3), pc(bT) + .02, .03)
for b_ in range(int(bB), b8): X.add(stomp(b_, 16, .20, .4), pc(b_), .085 if b_ < beat_at(S0('n5h')) else .060)      # their steps, all the way
f = lambda i: A('n5h', i); [tag_(q, 380 + 60 * i, .08, -.3 + .2 * i) for i, q in enumerate((f(4), f(7), f(10), f(12)))]; X.add(meow(500, .6, 7, .3), Z('n5h', 15) + .05, .07)
f = lambda i: A('n5j', i); [tag_(q - .05, 330 - 40 * i, .10, -.4) for i, q in enumerate((S0('n5j'), f(6), f(13)))]; X.add(chatter(9, .07), f(5), .05); X.add(np.asarray(dtmf(770, 1336, .12)), f(10), .05, .3); [X.add(knock(620 - 90 * i, .08), f(10) + .45 + i * .16, .08, .3) for i in range(5)]; X.add(plip(800, .7), f(15) + .1, .08, .4); X.add(tummy(.7), S1('n5j') + .10, .07); drone((34, 40, 46), S0('n5j'), S0('n5k'), .060, 3.0, .8, 520)
# the river
L6 = lambda beat, voice, g, up=2.0: np.asarray(sound_run.lighttune(beat, voice, up, g=g)); a, b = st('s_light'); M.add(L6(.95, 'glass', 1.0), A('n5k', 4) - .1, .085, .2); drone((46, 53, 60, 65), a, b, .075, 2.0, 1.0, 1300); X.add(shimmer([hz(m) for m in (77, 84, 89)], .20, 2.2), A('n5k', 5), .020)
a, b = st('s_ribbon'); M.add(L6(1.1, 'mbox', 1.0), A('n5l', 8), .035); drone((34, 41, 46, 48), a, st('s_hour')[0], .075, 1.5, .5, 600); X.add(flutter(1.6, 7), a + .6, .035, .1); X.add(woodcreak(.9, 110, 420, 14), S1('n5l') - .8, .09, .3); X.add(boom(1.6, 42), st('s_nobridge')[0] + .5, .26); X.add(splat(.8, 6), S1('n5l') + .25, .08, .3)
a, b = st('s_hour'); f = lambda i: A('n5m', i); X.add(buzz(), a + .12, .05, .3); tag_(a + .2, 420, .09, -.4); [X.add(tick(1300 if i % 2 else 1000), a + .4 + i * .42, .07, -.4) for i in range(int((b - a - .5) / .42))]; pen(f(8), 1.2, .04); tag_(f(12) - .1, 260, .13, -.4); tag_(f(15), 520, .08, -.4)
a, b = st('s_heavy'); [X.add(breath_in(.7, .1), H_[-6] - 1.0, .05), X.add(breath_out(.9), H_[-6] + .3, .05), X.add(breath_out(1.0), H_[-5] + .2, .05), X.add(breath_out(1.1), H_[-4] + .3, .06)]; drone((29, 36, 41), a, b + .3, .10, 3.0, .6, 460)
for i in range(3): X.add(boom(1.8, 40), HITS[-3 + i][0], .40 - .06 * i); X.add(heart(), HITS[-3 + i][0] + .62, .26)
# the arm stays down: nothing. For more than two seconds there is only wind
t = S0('n5p'); X.add(breath_out(1.3), t + 1.9, .035); X.add(knock(240, .12), Z('n5p', 5) - .1, .10); X.add(np.asarray(leaves(.5, 91, 40)), Z('n5p', 5) + 1.0, .05, .4)
# left. left. left, right, left
for i, (t, s, g) in enumerate(FEET): j = int(round((t - T_FEET) / STEP)); X.add(stomp(j, int(6 + 24 * g), .072 + .107 * g), t, (.20 + .48 * g) if t < S0('n5r') else .38, -.12 if s == 'L' else .12)
iG = int(round((T_GARY - T_FEET) / STEP)); fc = lambda q: T_FEET + (iG + (q - 28)) * STEP      # the last note of the tune is there when the last hand is
NT = [(fc(q) - fc(15), d * STEP, m, 1.0) for q, d, m in TUNE if 14.9 < q < 27.9] + [(fc(28) - fc(15), S0('n6a') - .5 - fc(28), 70, 1.0)]; D_ = NT[-1][0] + NT[-1][1]
music(choir('L4', NT, D_, 8, 4, .035, .007, .45, 3600), fc(15), D_, -25.0, [(fc(15), -9), (S1('n5r') + .1, -5), (S1('n5r') + .5, -2), (S0('n5s'), -3), (S1('n5s') + .1, -1), (T_GARY, 2), (S0('n6a') - .6, 2)], a=.3, r=.8)
band(fc, 20, 28, -31.5, None, [(fc(20), -8), (S1('n5s'), -3), (T_GARY, 0)], z=.45, parts=('sousa', 'althorn', 'bone'), wet=.4, r=.4); t = fc(28); M.add(pad([hz(m) for m in (34, 46, 53, 58, 62, 65, 70)], S0('n6a') + .3 - t, .30, 1.0, 2000, .005), t, .30); M.add(wind([(0, S0('n6a') - .4 - t, 46, 1.0)], S0('n6a') + .2 - t, 'sousa', .3, 3), t, .12)
t = T_TIM; X.add(thump(100), t - .02, .22, -.4); X.add(shimmer([hz(m) for m in (74, 77, 82)], .08, 1.2), t, .034, -.4); t = T_GARY; X.add(thump(84), t - .02, .26, .4); X.add(np.asarray(leaves(.3, 95, 90)), t - .1, .05, .4); X.add(shimmer([hz(m) for m in (77, 82, 86, 89, 94)], .08, 1.8), t, .045, .3); good(t + .02, .06)

# ================ morning ================
a, b = st('s_sunup')[0], S0('d1'); keys((46, 58, 62, 65), S0('n6a') - .05, .09, 3.2); keys((43, 55, 58, 65), A('n6a', 9) - .05, .085, 3.0); bsn_((58, 57, 58, 53), Z('n6a', 13) + .05, .16, .065); keys((39, 55, 58, 63), A('n6a', 14), .085, 2.6); keys((41, 57, 60, 65), A('n6a', 17), .09, 3.0); drone((46, 53, 58, 62), a, b, .055, 1.5, .8, 1000)
R_ = np.asarray(rotor(S0('n6b') + .8 - (st('s_bothfull')[0] + .6))); X.add((R_ if R_.ndim == 2 else np.stack([R_, R_], 1)) * np.clip(np.arange(len(R_)) / (1.8 * SR), 0, 1)[:, None] * np.clip((len(R_) - np.arange(len(R_))) / (.8 * SR), 0, 1)[:, None], st('s_bothfull')[0] + .6, .075, -.3); X.add(click(1500), S1('d1') + .06, .14, .3)
a = T_CURE; [bell_(m, a + .02 + i * .16, .055, -.7 + .35 * i, 1.8) for i, m in enumerate((74, 77, 82, 86, 89))]; X.add(gasp(.3), a + .35, .04); X.add(shimmer([hz(m) for m in (82, 86, 89, 94)], .06, 1.4), a + .8, .022)
# one, two, and off they go
[X.add(rim(), T_BAND - q, .34, -.3) for q in (1.0, .5)]; X.add(gasp(.3), T_BAND - .28, .05); bc = lambda q: T_BAND + q * .5; bQ = 2 * round((S0('n6c') - T_BAND) / .5 / 2)
full = ('trumpet', 'clar', 'bone', 'althorn', 'sousa', 'glock'); band(bc, -1, bQ, -17.5, None, None, z=.12, parts=full, drum_=1.15, plates=1.0, snare_=1.0, obl=.8, wet=.16, r=.2); X.add(np.asarray(shouting('L4', 1.6, 3, n=12)), T_BAND + 4.0, .07); X.add(np.asarray(roar(3.4, 2, wh=0)), T_BAND + 3.6, .055)
bE = 31 if bQ <= 28 else bQ + 4; band(bc, bQ, bE, -31.0, None, [(bc(bQ), 0), (S1('n6c'), 0)], z=.12, parts=('clar', 'althorn', 'sousa'), snare_=.5, wet=.2, r=.5); X.add(bassdrum(1.0, 1.0, 2), bc(28), .20)
f = lambda i: A('n6c', i); paper_(S0('n6c') - .1, .12, 0); X.add(whoosh(.5), f(9), .06); X.add(squeaky(.22, 1300), f(16) + .02, .05); keys((46, 58, 62, 65, 70), f(16) - .02, .15, 2.8); a = st('s_zero')[0]; [X.add(click(1500 + 120 * (i % 3)), a + .25 + i * .10, .09) for i in range(8)]; X.add(click(900), a + 1.25, .12); t = f(23) - .05; X.add(knock(130, .2), t, .30); X.add(pop(330), t, .14); drone((43, 50, 55, 58), bc(bE) + .1, S1('d2') - .5, .050, 1.0, 1.0, 800)
t = A('d2', 7) - .1; drone((46, 53, 60, 65), t, S0('n6e') - .4, .070, 2.0, 1.4, 1200); M.add(L6(.95, 'glass', 1.0), A('d2', 17) - .2, .070, .2); M.add(L6(.80, 'mbox', 1.0), S1('n6d') + .15, .040, -.1); X.add(flutter(1.0, 6), S1('n6d') + .5, .025, .1)
# a week later: the same tune, small, for two neighbours
a, b = st('s_week')[0], S0('n6f') - .1; hc = lambda q: a + .15 + q * .44; band(hc, 0, 2 * int((b - a) / .88), -30.5, None, [(a, 0), (S0('n6e'), -2), (S1('n6e'), 0), (S0('g1'), -3.5), (S1('g1') + .1, 0)], z=.12, parts=('solo', 'althorn', 'sousa'), wet=.2, r=.5); [X.add(footfall(np.random.default_rng(190 + i), .9), a + .1 + i * .35, .08, -.2 + .05 * i) for i in range(7)]; X.add(knocks(), st('s_sorry')[0] - .42, .14, .3); X.add(np.asarray(creak(.35, 200, 300, 8)), st('s_sorry')[0] - .02, .05, .3); X.add(slosh(.7, 8), S1('g1') + .05, .05, -.4)
a = st('s_fridge6')[0]; f = lambda i: A('n6f', i); [keys(ms, t, .115, 3.0) for ms, t in (((43, 55, 58, 62), a + .1), ((39, 51, 58, 63), f(6) - .05), ((41, 53, 57, 63), f(9) - .05), ((46, 53, 58, 65), Z('n6f', 13) + .10))]; paper_(f(6) - .3, .10, 0); gary_(f(7) + .05, .06, 12); X.add(shimmer([hz(m) for m in (77, 82, 86)], .10, 1.8), Z('n6f', 13) + .15, .026)
a, b = st('s_five6'); T1 = A('n6g', 9) - .15; [X.add(shutter(), a + .05 + i * (T1 - a - .15) / 5, .10, -.3 + .15 * i) for i in range(5)]; band(lambda q: a - .2 + q * 1.1, 0, 6, -30.0, lambda x: faraway(x, 1100), [(a, 0), (T1 - .3, 0), (T1 + .4, -8)], z=.8, parts=('trumpet', 'bone', 'sousa'), a=.3, r=.8); keys((46, 53, 58, 62, 65), T1 + .05, .14, 3.4); drone((46, 53, 58, 62), T1, S0('n6i') - .5, .085, .6, 1.0, 1200); keys((43, 55, 58, 62), S0('n6h') - .05, .10, 2.6); keys((41, 53, 57, 60), S1('n6h') + .15, .10, 2.2)
a, b = st('s_prac6'); f = lambda i: A('n6i', i); tip(a + .1, b - .3, -31.0, .42, 0, lead='clar', major=True, tick_=.8, r=.3); tag_(f(5), 480, .09, -.4); good(f(15), .07); tag_(f(15) - .05, 620, .10, .3); X.add(laughter([f(15) + .35 + .18 * i for i in range(4)], p0=230), f(15) + .19, .06, .2)
# the last four bars, for everybody
a = st('s_end')[0]; eb = min(.47, (TOT - 1.15 - (S1('n6j') + .05)) / 13.0); tL = TOT - 1.55; ec = lambda q: tL + (q - 28) * eb; bS = max(16, int(np.ceil(28 - (tL - S1('n6j') - .02) / eb))); keys((46, 53, 58, 62), a + .1, .10, 3.0); keys((43, 55, 58, 65), A('n6j', 5), .10, 2.6)
band(ec, bS, 29, -22.0, None, [(S1('n6j'), -3), (S1('n6j') + .6, 0)], z=.12, parts=full, drum_=.9, plates=.6, snare_=.7, obl=.5, wet=.2, r=.9); X.add(bassdrum(1.0, 1.4, 2, 1.1), tL, .60); X.add(cymbals(1.4, 2, .4), tL, .08); M.add(pad([hz(m) for m in (34, 46, 53, 58, 62, 65, 70)], 1.5, .02, 1.1, 2200, .004), tL, .22); bell_(82, tL + .02, .06, .2, 1.4)

# the word the scene is about needs a little air
for m in (X, B): cut_(m, A('n5q', 13) - .08, Z('n5q', 13) + .22, .30, .06, .12)
# more than two seconds in which nobody does anything
for m in (M, X): cut_(m, T_STOP + 1.35, T_FEET - .04, .05, .8, .02)
# fade the very end
k = int(.9 * SR); r_ = np.linspace(1, 0, k)[:, None].astype(np.float32); [m.b.__setitem__(slice(n - k, n), m.b[n - k:n] * r_) for m in (M, X, B)]
if __name__ == '__main__':
    import sys
    if 'levels' in sys.argv: shot_levels(E, V, M, X, B, .80, 1.0)
    mixdown_long(E, 'L4', V, M, X, B, music=.80)
