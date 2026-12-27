"""Sound for Long 5. "Please Hold" (sound_booth.py) is what the phone plays when he is finally on hold. Until then only pieces of it are heard, dark and on one guitar, and every button between the nights plays a little more of it. In the morning everybody plays it.
Its first leap is the two notes of the button 1. He has whistled the low one since night one; the coyotes have answered with the high one.
Voices: the robot and Linda's tape come out of the receiver, Linda nine years later is in the room with us."""
from sound_booth import *
import L5 as E
from L5_base import RINGS, T_CUT, T_LAMP, T_BEEP1, T_BEEP2, T_TWO, T_NINE, T_WL, T_WH, WL, W3, T_LONG, T_JOIN, T_ONE, T_WEND, HOWLS, T_THUM, T_TDUCK, T_TA, T_TB, T_T1, BEEPS, HOLD, HOLD2, Z, fingt
A, S0, S1, CS = E.A, E.S0, E.S1, E.CS
TOT = E.TOTAL; n = int(TOT * SR)
class PeakMix(LongMix):
    """Everything that comes in is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = LongMix(TOT), PeakMix(TOT), PeakMix(TOT), LongMix(TOT)
nar = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
EFFECT['hush'] = nar; GAIN['hush'] = 1.02; ROOM['hush'] = ROOM['narrator']
EFFECT['robot'] = earpiece; GAIN['robot'] = 1.0; ROOM['robot'] = (.4, .07, 4000, .07); EFFECT['tape'] = earpiece; GAIN['tape'] = .86; ROOM['tape'] = (.9, .22, 3200, .20)
EFFECT['linda'] = nar; GAIN['linda'] = 1.04; ROOM['linda'] = (.7, .13, 4600, .09); EFFECT['pilot'] = nar; GAIN['pilot'] = 1.04; ROOM['pilot'] = (.5, .08, 5200, .04)
vox = put_voices(E, V); del vox
ST = {}
for (a, f), b in zip(E.SHOTS, E.STARTS[1:]): ST.setdefault(f.__name__, []).append((a, b))
st = lambda name, k=0: ST[name][k]
def cut_(m, t0, t1, g, a=.10, r=.20):
    """Turn one mix down between two moments."""
    i, j = max(0, int(t0 * SR)), min(n, int(t1 * SR)); u = np.arange(j - i) / SR; e = 1 - (1 - g) * np.clip(u / a, 0, 1) * np.clip((t1 - t0 - u) / r, 0, 1); m.b[i:j] *= e[:, None].astype(np.float32)

# ---------------- the beds, by shot ----------------
night_ = dict(s_lost=.6, s_booth=.6, s_ring=.35, s_pick=.3, s_warranty=.2, s_title=.5, s_sixhours=.6, s_this=.6, s_859=.5, s_yes=.25, s_talks=.3, s_noone=.6, s_nine=.4, s_after=.22, s_feels=.4, s_whistle=.5, s_answer=.15, s_three=.5, s_still=.4,
              s_empty=.35, s_prints=.35, s_bulb=.15, s_lefton=.55, s_859b=.5, s_one=.25, s_goesout=.6, s_byheart=.3, s_home2=.22, s_lowhigh=.3, s_both=.3, s_again=.15, s_ears=.25,
              s_ring4=.5, s_final=.3, s_mouth=.3, s_everynight=.5, s_answer4=.15, s_hills=.45, s_dontstop=.40, s_hush=.12, s_joy=.35, s_911line=.3, s_music=.4, s_tagring=.6, s_tagtalk=.35, s_taghowl=.35, s_end=.4)
wind_ = dict(s_lost=.55, s_booth=.5, s_ring=.25, s_title=.4, s_sixhours=.5, s_this=.5, s_noone=.8, s_feels=.4, s_still=.7, s_leave=.6, s_sunset=.4, s_circles=.6, s_moon=.55, s_far859=.6, s_run=.5, s_lefton=.35, s_hang=.35, s_empty=.4,
             s_final2=.9, s_cold=.9, s_dontline=.5, s_theone=.25, s_voice=.25, s_never2=.6, s_hills=.35, s_dontstop=.3, s_them=.2, s_hoodup=.3, s_waited=.35, s_plane=.3, s_help=.35, s_around=.4, s_wrongplace=.4)
day_ = dict(s_drive=.25, s_dirt=.3, s_carstop=.4, s_rule=.45, s_known=.45, s_trunk=.4, s_shortcut2=.5, s_noon=.7, s_shadow1=.8, s_oven=.7, s_behind=.7, s_clock=.7, s_heat=.8, s_read=.5, s_left=.5, s_forwho=.45, s_drink=.45, s_dont=.5, s_plane=.45, s_looking=.4, s_help=.5, s_flash=.5, s_around=.5, s_wrongplace=.5,
            s_day4=.9, s_dizzy=1.0, s_shade=.8, s_toduck=.6, s_never2=.3, s_sawcar=.4, s_hoodup=.45, s_stillwater=.4, s_waited=.5, s_sir=.3, s_gas=.3, s_call=.35)
room_ = dict(s_linda=.8, s_stunned=1.0, s_finger=.9, s_where=.7, s_tell=.4, s_years=.7, s_favorite=.7, s_stay=.6, s_reads=.3, s_good=.6, s_hangsup=.5, s_center=.5)
line_ = dict(s_pick=.5, s_warranty=.35, s_talks=.3, s_menu=.5, s_nine=.35, s_after=.9, s_feels=.6, s_hang=.4, s_home2=.9, s_one=.35, s_sorry=.4, s_final=.4, s_press4=.5, s_hum=.4, s_sorry4=.4, s_duck=.4, s_sorry5=.4, s_hush=.5, s_voice=.3, s_hundred=.3, s_stunned=.3, s_tagtalk=.4)
def lay(levels, src, g, chunk=20.0, xf=.4):
    """A bed that follows the shots. src(seconds, seed) -> samples; only made where somebody hears it."""
    c = by_shot(E, levels).astype(np.float32); on = np.nonzero(c > 1e-4)[0]; t0, t1 = on[0] / SR, on[-1] / SR; a = t0; k = 0
    while a < t1:
        i, j = int(a * SR), min(n, int((a + chunk) * SR) + int(xf * SR))
        if c[i:j].max() > 1e-4:
            y = np.asarray(src((j - i) / SR + .02, k)); y = np.stack([y, np.roll(y, 211)], 1) if y.ndim == 1 else y; y = y[:j - i].astype(np.float32); m = len(y); e = np.ones(m, np.float32); q = int(xf * SR); e[:q] = np.linspace(0, 1, q) if k else 1; e[-q:] *= np.linspace(1, 0, q) if j < n else 1; B.b[i:i + m] += y * (c[i:i + m] * e * g)[:, None]
        a += chunk; k += 1
u1 = lambda x: np.asarray(x) / (np.abs(x).max() + 1e-9)
def air(g=.0036, chunk=24.0):
    """Never quite nothing between two phrases: that sounds like a fault."""
    a = 0.0; k = 0
    while a < TOT:
        i, j = int(a * SR), min(n, int((a + chunk + 1.0) * SR)); y = np.stack([filt(np.random.default_rng(500 + k * 2 + q).normal(0, 1, j - i), [70, 620], 'band') for q in (0, 1)], 1); y = y / y.std(); e = np.clip(np.arange(j - i) / SR, 0, 1) if k else np.ones(j - i); e = e * (np.clip((j - i - np.arange(j - i)) / SR, 0, 1) if j < n else 1); B.b[i:j] += (y * (g * np.sqrt(e))[:, None]).astype(np.float32); a += chunk; k += 1
air()
lay(night_, lambda d, k: u1(crickets(d, 4 + k)) * .30, .32); lay(wind_, desertwind, .16); lay(day_, heatday, .13); lay(room_, lambda d, k: u1(mains(d)) * .30 + u1(filt(white(d), [90, 700], 'band')) * .25, .045); lay(line_, lambda d, k: u1(linehum(d)), .040)

# ---------------- small sounds ----------------
def thud(t, g=.5, f=60, pan=0): X.add(thump(f), t, g, pan); X.add(filt(white(.12), [150, 1200], 'band') * decay(.12, .03), t, g * .5, pan)
def cloth(t, g=.20, d=.4, pan=0): X.add(filt(white(d), [250, 2600], 'band') * adsr(d, .08, d * .6), t, g, pan)
def paper_(t, g=.20, pan=.2): X.add(filt(white(.26), [900, 6500], 'band') * adsr(.26, .06, .16) * (.6 + .4 * np.sin(2 * np.pi * 17 * T(.26))), t, g, pan); X.add(filt(white(.05), [300, 2500], 'band') * decay(.05, .012), t + .22, g * 1.1, pan)
def tag_(t, f=420, g=.12, pan=0): X.add(pop(f), t, g, pan); X.add(filt(white(.05), [300, 2200], 'band') * decay(.05, .012), t + .02, g * .7, pan)
def good(t, g=.08): X.add(ding(), t, g, .3); X.add(pop(600), t, g * 1.6, .3)
def bad(t, g=.07, pan=0): X.add(buzz(), t, g, pan)
def pen_(t, d=.16, g=.05, pan=.1): X.add(filt(white(d), [1500, 5600], 'band') * adsr(d, .015, .03) * (.75 + .25 * np.sin(2 * np.pi * 31 * T(d))), t, g, pan)
def drone(ms, t0, t1, g=.10, a=.8, r=.8, cut=900): d = t1 - t0; M.add(pad([hz(m) for m in ms], d, min(a, d * .45), min(r, d * .45), cut, .005), t0, g * 1.5)
def low(t, g=.30, m=34, d=1.6): M.add(np.tanh(filt(tone(hz(m), d, (1, .7, .5, .3, .2)), 300) * 1.4) * decay(d, d * .33, .006), t, g); X.add(boom(d, hz(m) * .95), t, g * .8)
def keys(ms, t, g=.10, d=2.2, gap=.03): [M.add(reverb(epiano(hz(m), d), 1.8, .5, 5000, .45), t + i * gap, g / (1 + .25 * (len(ms) - 1)), -.2 + .4 * i / max(1, len(ms) - 1)) for i, m in enumerate(ms)]
def git(ms, t, g=.14, gap=.05, d=2.4): [M.add(reverb(guitar(hz(m), d, i % 7 + 1), 2.0, .6, 3800, .5, 19), t + i * gap, g / (1 + .2 * (len(ms) - 1)), -.15 + .3 * i / max(1, len(ms) - 1)) for i, m in enumerate(ms)]
def bell_(m, t, g=.06, pan=0, d=1.6): X.add(mbox(hz(m), d), t, g, pan)
def step_(t, g=.12, pan=0): X.add(filt(crunch(.12), 1700), t, g, pan)
def walk_(t0, t1, gap=.42, g=.10, pan=0): [step_(t, g * (1 if i % 2 else .8), pan) for i, t in enumerate(np.arange(t0, t1, gap))]
def cloudpuff(t, g=.1): X.add(poof(.5), t, g)
def music(x, t0, length, db, auto=None, a=.02, r=.30):
    """db: how loud it is on average, in the finished mix, while it plays. auto: [(second of the film, more or less dB)]."""
    x = np.asarray(x, np.float32); x = x if x.ndim == 2 else np.stack([x, x], 1); m = max(1, int(length * SR)); q = np.sqrt((x[:m] ** 2).mean()) + 1e-9; k = np.arange(len(x)) / SR; e = np.clip(k / a, 0, 1)
    if auto: e = e * 10 ** (np.interp(t0 + k, [p for p, _ in auto], [v for _, v in auto]) / 20)
    if r and len(x) > int((length + r) * SR): e = e * np.clip((length + r - k) / r, 0, 1)
    LongMix.add(M, x * e[:, None].astype(np.float32), t0, 10 ** (db / 20) / .80 * 1.21 / q)
def tune(style, t0, t1, db, beat=.46, b0=0, auto=None, a=.02, r=.35, treat=None, exact=False, **k):
    """The tune in one of its clothes from t0 to t1; returns the beat where it stopped. exact: the beat is bent a little so that a whole number of beats fits."""
    q = max(1, int(round((t1 - t0) / beat))); beat = (t1 - t0) / q if exact else beat; b1 = b0 + (q if exact else max(1, int((t1 - t0) / beat + .02))); x = please_hold(b0, b1, beat, style, **k); x = treat(x) if treat else x; music(x, t0, (b1 - b0) * beat, db, auto, a, r); return b1
def ring_(t, d, where):
    x = phonebell(d); x[int(d * SR):] *= np.exp(-np.arange(len(x) - int(d * SR)) / (.10 * SR))
    if where == 'near': X.add(reverb(x, 1.2, .3, 5000, .22), t, .34, -.1)
    elif where == 'far': X.add(fardist(x, 1900, .75), t, .26 if t < A('n2j', 0) else .32, .45)
    else: X.add(reverb(filt(x, 2600), 2.8, .9, 2600, 1.0, 31), t, .26)
for t, d, w in RINGS: ring_(t, d, w)
# the ring that is cut off: a click, and then nothing at all
X.add(fardist(pickup5(), 1700, .4), T_CUT, .16, .45)
for t, d, ch, g in BEEPS: X.add(reverb(earpiece(key_tone(ch, d)), .5, .1, 4000, .10), t, .26 * g)

# ---------------- between the nights: each button knows a little more of the tune ----------------
PH = [(q, d, m) for q, d, m in HOLD5]
for k in range(1, 5):
    t = CS[k]; X.add(clank(240, .5), t + .06, .12); X.add(whoosh(.35), t, .10); F_ = t + fingt(k); thud(F_, .30, 90); X.add(click(1100), F_ + .01, .18)
    if k == 1: X.add(pop(260), F_ + .02, .16); bad(F_ + .10, .04)
    e = max(F_ + .28, S1(f'c{k}') + .3); [bell_(m + 12, t + .10 + i * .17, .050, -.3 + .1 * i) for i, (q, d, m) in enumerate(PH[:(0, 0, 2, 3, 4)[k]])]; drone((41, 48, 53), t, S0(f'n{k}a') + .1, .055, .1, .5, 700)

# ================ the first seconds ================
drone((29, 41, 48, 56), 0, 6.5, .17, .05, .5, 620); X.add(boom(2.4, 40), .02, .46); git((53,), .35, .15); git((62,), 1.45, .13); git((60, 56), 3.1, .11, .55); walk_(.3, 5.0, .52, .09, -.3)
t = A('h1', 13) - .1; low(t, .26, 29, 2.0); step_(t + .1, .12, -.3); step_(t + .55, .08, -.3)
a, b = st('s_ring'); drone((41, 47, 53, 56), a, S0('h3'), .10, .3, .4, 900); a, b = st('s_pick'); X.add(pickup5(), a + .42, .30, -.2); cloth(a + .1, .10); [X.add(heart(), a + 1.0 + .8 * i, .26) for i in range(4)]; drone((41, 48, 53, 57, 60), S0('h3') + .4, S0('m0a') + .1, .08, 3.0, .05, 1300)
a = st('s_beautiful')[0]; b = st('s_warranty')[0]; g_ = pad([hz(m) for m in (53, 60, 65, 69, 72, 77)], b - a + .1, .06, .02, 3200, .004); M.add(g_, a, .34); X.add(shimmer([hz(m) for m in (77, 81, 84, 89, 93)], .09, 1.8), a + .05, .075); keys((65, 69, 72, 77), a, .12, 2.4, .08)
X.add(tape_stop(np.asarray(g_, float) if np.asarray(g_).ndim == 1 else np.asarray(g_, float).mean(1)[:int(.9 * SR)], .7)[:int(.9 * SR)], b, .16); X.add(power_down(.6, 170), b, .22); [M.add(reverb(bassoon(hz(m), .22), .8, .2, 4000, .2), S1('m0b') + .06 + .20 * i, .085) for i, m in enumerate((56, 53))]
t = S0('title') - .06; X.add(boom(2.2, 42), t, .55); git((41, 48, 53, 56, 62), t, .24, .035, 3.0); drone((29, 41, 48, 53), t, S1('title') + 1.3, .12, .05, .9, 800); X.add(whoosh(.5, False), t - .1, .10)

# ================ night one ================
a = S0('n1a') - .05; e = A('n1a', 23) - .1; b1 = tune('sneak', a, e, -29.5, .40, 0, r=.2); X.add(motor(e - a + 2.2, 42, 40, .4) * np.clip(np.arange(int((e - a + 2.2) * SR)) / SR / .5, 0, 1), a, .10); a2 = st('s_eleven')[0]; good(A('n1a', 9) - .02, .06); a3 = st('s_dirt')[0]
[tag_(q, 380 - 50 * i, .12, -.4 + .4 * i) for i, q in enumerate((A('n1a', 14), Z('n1a', 17) - .25, Z('n1a', 22) - .25))]; X.add(filt(crackle(e - a3 + 1.5, 90) + white(e - a3 + 1.5) * .3, [200, 3000], 'band') * np.linspace(.1, 1, int((e - a3 + 1.5) * SR)), a3 + .8, .12); a4 = st('s_phoneoff')[0]; X.add(pip_pip(1900, 2), a4 + .18, .06); X.add(power_down(.5, 300), a4 + 1.12, .16)
a, b = st('s_carstop'); [X.add(motor(.30, 34 - 6 * i, 20, .8) * adsr(.30, .01, .15), a + .10 + .38 * i, .26 - .04 * i) for i in range(3)]; [X.add(poof(.35), a + .25 + .38 * i, .16, .2) for i in range(3)]; X.add(power_down(.7, 110), a + .9, .20)
a, b = st('s_engine'); X.add(creak(.5, 190, 270, 4), a - .15, .14); thud(a + .3, .16, 120); [X.add(tick(1500 - 60 * i), a + .9 + .55 * i, .05, .2) for i in range(4)]; t = A('n1b', 17); [M.add(reverb(bassoon(hz(m), .2), .8, .2, 4000, .2), t + .35 + .18 * i, .08) for i, m in enumerate((53, 60))]
a, b = st('s_rule'); drone((41, 48, 56, 60), a, b, .055, .6, .5, 900); X.add(pass_by(2.2, 90, 700, 3), a + .1, .10); tag_(A('n1c', 10), 480, .11, -.3); tag_(A('n1c', 16) - .1, 640, .06, .3); a, b = st('s_known'); bad(S1('n1c') + .05, .05); b1 = tune('west', a + .05, S1('n1d') + .2, -30.0, .52, 0, r=.8)
tag_(A('n1d', 2), 440, .10, .3); a, b = st('s_trunk'); X.add(slosh(.7, 4), a + .5, .06) if 'slosh' in globals() else None; X.add(whoosh(.25), a + 1.12, .10); X.add(doorslam(.7), a + 1.38, .34); a, b = st('s_note'); paper_(a + .02, .18); pen_(a + .35, .5, .03); a, b = st('s_shortcut2'); walk_(a + .15, b, .36, .09, .1); tag_(Z('n1d', 29) - .45, 300, .13, .3); low(Z('n1d', 29) + .05, .14, 29, 1.4)
a, b = st('s_sixhours'); drone((29, 41, 48, 56), a, b + 4.0, .10, .8, 1.5, 560); walk_(a + .2, b, .60, .08); X.add(breath_out(1.0), a + .9, .035)
a, b = st('s_this'); t = A('n1f', 4); git((53,), a + .3, .13); git((62,), a + .9, .11); X.add(sweep(300, 90, 1.5) * adsr(1.5, .3, .5), t, .05); low(t + 1.5, .16, 29, 1.6); a, b = st('s_859'); [X.add(tick(900), q, .10) for q in np.arange(a + .1, A('n1f', 17) - .1, .5)]; X.add(clack_ := knock(700, .10), A('n1f', 17) - .05, .22); drone((41, 47, 53, 56), a, RINGS[2][0], .07, .8, .05, 900)
a, b = st('s_yes'); X.add(pickup5(), RINGS[2][0] + 1.03, .26, -.2); t = S0('n1g'); tune('full', t, A('n1g', 11) - .15, -25.0, .30, 0, r=.12); [thud(q, .2, 80) for q in np.arange(t + .2, A('n1g', 10), .45)]; X.add(tape_stop(please_hold(12, 16, .30, 'full').mean(1)[:int(.8 * SR)], .6), A('n1g', 11) - .17, .10)
a, b = st('s_talks'); [X.add(earpiece(tone(700 + 130 * (i % 3), .05) * adsr(.05, .004, .02)), a + .15 + .17 * i, .028, -.4) for i in range(int((b - a - .3) / .17))]
a = S0('m1b'); b1 = tune('sneak', a + .1, S0('n1h') - .1, -33.0, .44, 16); [tag_(A('m1b', i), f, .10, -.2) for i, f in ((0, 420), (8, 420), (17, 420))]
a = st('s_recording')[0]; b1 = tune('sneak', a + .1, A('n1h', 24), -31.5, .42, 0); X.add(motor(st('s_recording')[1] - a, 11, 11, .2), a, .035); X.add(hangup5(), A('n1h', 10) - .05, .30); tag_(A('n1h', 12), 500, .10, .2); a = st('s_history')[0]; [X.add(hangup5(), a + .57 + .20 * i, .22, -.6 + .4 * i) for i in range(4)]; good(a + .95, .09)
a, b = st('s_look'); drone((41, 47, 53), a, A('n1i', 6) - .15, .075, .6, .05, 800); X.add(squeaky(.18, 700), a + .85, .06); X.add(np.asarray(crunch(.12)), a + 1.05, .10); a, b = st('s_noone'); t = A('n1i', 6); low(t - .05, .30, 29, 2.4); X.add(filt(noiseg := white(1.6), [200, 700], 'band') * adsr(1.6, .5, .8), t, .06)
a = st('s_two')[0]; [(bell_(m, A('n1j', i) - .02, .06), X.add(earpiece(key_tone(c, .14)), A('n1j', i) + .02, .05)) for i, m, c in ((8, 77, '2'), (10, 84, '9'))]; a = st('s_911')[0]; drone((41, 47, 53, 56), a, A('n1j', 30) - .1, .065, .8, .1, 900); [X.add(knock(300 + 90 * i, .1), A('n1j', 13) + .12 * i, .16, -.3 + .3 * i) for i in range(3)]; good(A('n1j', 21), .09); [bad(A('n1j', i) - (.05 if i == 30 else 0), .10, .1 + .3 * (i == 30)) for i in (26, 30)]
a = st('s_nine')[0]; tune('slow', a + .1, A('n1k', 15) - .3, -32.5, .62, 0, auto=[(a, -4), (a + 1.5, 0), (A('n1k', 15) - 1.2, 0), (A('n1k', 15) - .2, -14)], r=.8); t = S0('m1c'); X.add(earpiece(hiss(.5)), T_BEEP1 + .3, .02); X.add(hangup5()[:int(.2 * SR)], T_BEEP1 + .30, .05)
a, b = st('s_feels'); tune('west', S0('n1l') + .02, S0('n1m') + 1.9, -29.5, .62, 0, r=1.0)
for g_, W_ in ((.26, W3[0]), (.26, W3[1])): [X.add(mouthwhistle(697, .5, i + 2), t, g_, -.2) for i, t in enumerate(W_)]
t, d = HOWLS[0]; X.add(threecoys(d, 7), t, .36, .2); a, b = st('s_three'); t = A('n1o', 7); drone((41, 48, 53, 56), a, t, .05, .5, .05, 700); X.add(poof(.5), t, .16); [bell_(m, t + .05 + .1 * i, .05, -.4 + .4 * i) for i, m in enumerate((77, 84, 89))]; tag_(A('n1o', 4), 300, .10); [M.add(reverb(bassoon(hz(m), .22), .8, .2, 4000, .2), Z('n1o', 14) + .08 + .20 * i, .085) for i, m in enumerate((60, 57, 53))]

# ================ day two ================
a = S0('n2a') - .05; tune('west', a, A('n2a', 17) - .1, -30.5, .50, 0, r=.5); a, b = st('s_shadow1'); [step_(t, .12, -.5 + .08 * i) for i, t in enumerate(np.arange(a + .1, A('n2a', 17), .35))]; X.add(sizzle(1.6), a + .2, .05); X.add(breath_out(.9), A('n2a', 17) + .3, .05, .2); tag_(A('n2a', 18), 420, .11, .3)
a, b = st('s_oven'); t = A('n2b', 5); X.add(whoosh(.22), t - .1, .12); X.add(clank(500, .5), t + .02, .16); [X.add(click(1200 + 100 * i), t + .10 * i + .1, .14) for i in range(3)]; X.add(sizzle(2.2), t + .1, .06); X.add(ding(1568), Z('n2b', 11) + .05, .12)
a = st('s_behind')[0]; e = S1('n2b'); b1 = tune('sneak', a, e, -30.5, .42, 0); a = st('s_clock')[0]; [X.add(tick(1300 if i % 2 else 1000), a + .1 + .42 * i, .13) for i in range(int((e - a) / .42))]; t = A('n2b', 29); [X.add(pop(500 + 30 * i), t - .05 + .04 * i, .05) for i in range(12)]; X.add(bell(392, 1.6), t + .10, .07)
a = S0('n2c'); b1 = tune('sneak', a, S1('n2c') + .1, -31.5, .42, 16, auto=[(a, 0), (Z('n2c', 28), 0)]); [X.add(sizzle(.25), a + .55 + .29 * i, .06) for i in range(int((A('n2c', 9) - a - .6) / .29))]; tag_(A('n2c', 3), 300, .13, -.3); t = A('n2c', 9) + .3; thud(t, .22, 100); paper_(t + .1, .12); a = st('s_read')[0]; [paper_(a + .15 + .62 * i, .15, -.2 + .2 * i) for i in range(2)]; t = A('n2c', 24); [X.add(pop(420 + 90 * i), t + .10 * i, .10, -.5 + .2 * i) for i in range(6)]
a = S0('n2d'); tune('west', a, A('n2d', 24) - .1, -31.0, .54, 0, r=.8); t = A('n2d', 9); X.add(toy_squeak(), t, .16, -.4); thud(t - .02, .14, 150, -.4); X.add(knock(520, .12), A('n2d', 12) + .02, .22); X.add(knock(300, .12), A('n2d', 16) + .02, .18, .4); X.add(slosh(.6, 3), A('n2d', 16) + .1, .09, .4); paper_(st('s_forwho')[0] + .1, .13)
a = st('s_drink')[0]; t = A('n2d', 28) - .1; e = A('n2d', 34); X.add(squeaky(.14, 1500), t - .15, .04); [X.add(gulps(4, .26), q, .12) for q in np.arange(t + .1, e - .9, 1.12)]; X.add(breath_out(.8), e + .35, .07); tune('slow', A('n2d', 24) - .05, S1('n2d') + .2, -31.0, .50, 0, r=.9)
# the true story: a music box
a = S0('n2e'); t39 = A('n2e', 39); tune('box', a - .05, t39 - .5, -30.0, .50, 0, r=.7, auto=[(a, 0), (A('n2e', 30), 0), (t39 - .5, -8)]); X.add(shutter(), a - .02, .15, -.2); X.add(shutter(), A('n2e', 11) - .1, .13, .3); t = st('s_real')[0] + .7; thud(t, .2, 90); s_ = st('s_world')[0]; [X.add(shutter(), s_ + .05 + .20 * i, .09, -.6 + .24 * i) for i in range(6)]; [X.add(filt(phonebell(.3), 3000), s_ + 1.2 + .5 * i, .035, .1) for i in range(3)]; tag_(A('n2e', 24), 600, .08)
a = A('n2e', 31) - .15; [X.add(np.concatenate([filt(white(.07), [2500, 8000], 'band') * decay(.07, .02), np.zeros(int(.02 * SR)), click(3200)]), a + .16 * i, .11, -.1) for i in range(7)]; paper_(a + 1.25, .16, .3); thud(A('n2e', 37) - .03, .26, 70); low(A('n2e', 37), .14, 29, 1.6); X.add(tape_stop(mbox(hz(77), 1.3), .6), t39 - .75, .05); drone((29, 41, 47), t39 - .2, S1('n2e') + .1, .08, 1.0, .1, 500)
a = st('s_dont')[0]; X.add(gasp(.3), a + .10, .05); [M.add(reverb(bassoon(hz(m), .2), .8, .2, 4000, .2), S1('n2f') + .06 + .17 * i, .07) for i, m in enumerate((53, 56, 53))]
a = S0('n2g'); tune('west', a - .05, S1('n2g') + .3, -28.5, .60, 0, r=1.0); X.add(pop(380), A('n2g', 9) - .1, .12, .4); bad(A('n2g', 19) + .1, .03); a, b = st('s_leave'); walk_(a, b, .40, .10, .2); low(A('n2g', 27), .16, 29, 2.0)

# ================ night two ================
a = S0('n2h'); tune('sneak', a, A('n2h', 22) - .1, -31.0, .42, 0); walk_(a + .1, A('n2h', 22), .42, .05); tag_(A('n2h', 21) - .1, 460, .09, -.3); a, b = st('s_circles'); x = please_hold(0, 12, .40, 'whis'); music(x, a + .1, 4.4, -33.0, [(a, 0), (b - .3, -2), (b + .6, -20)], r=1.0); walk_(a, b, .40, .06, -.1); X.add(sweep(200, 90, 2.0) * adsr(2.0, .6, .8), a, .05)
a, b = st('s_moon'); drone((29, 41, 48, 56), a, b + .5, .085, 1.0, 1.2, 560); git((53,), A('n2h', 39) + .25, .11); git((62,), S1('n2h') + .02, .10)
a = st('s_far859')[0]; X.add(knock(700, .10), a + .05, .16); drone((41, 47), a + .5, RINGS[4][0], .045, 1.0, .1, 500); a = st('s_run')[0]; t = A('n2j', 9) - .12; [thud(q, .16, 70, .1) for q in np.arange(t, T_CUT, .24)]; [step_(q, .16) for q in np.arange(t, T_CUT + .10, .24)]; drone((41, 47, 53, 56, 60), S0('n2j'), T_CUT, .11, 1.2, .01, 1100); [X.add(heart(), q, .26) for q in np.arange(S0('n2j'), t, .62)]; X.add(breath_in(.5), t + .3, .06); X.add(breath_out(.5), t + .9, .06)
[X.add(heart(), q, .22) for q in (T_CUT + .70, T_CUT + 1.55, A('n2k', 10) - .55, A('n2k', 10) + 1.25)]; low(A('n2k', 10) + .02, .26, 29, 2.6); X.add(breath_out(.7), T_CUT + .55, .035)
a = S0('n2l'); X.add(shimmer([hz(m) for m in (77, 84)], .4, 2.4), a + .2, .030, .4); drone((53, 60, 65, 67), a + .4, A('n2l', 12), .050, 1.6, .8, 1500); [X.add(filt(crunch(.10), 900), q, .030, .5) for q in np.arange(a + .3, Z('n2l', 11) - .2, .72)]
t = T_LAMP; X.add(lampclick(5, False), t - .05, .20, .4); [X.add(zap(.09), t + .04 * i, .06, .4) for i in range(3)]; X.add(power_up(.7), t, .10, .4); low(t, .22, 41, 2.2); M.add(pad([hz(m) for m in (41, 53, 60, 65, 69)], 3.4, .04, 1.6, 1700, .004), t, .24); X.add(mains(6.0), t + .1, .016)
a, b = st('s_hang'); X.add(np.asarray(creak(.6, 300, 360, 3)), a + .3, .035); X.add(np.asarray(creak(.6, 340, 300, 5)), a + 1.1, .03); X.add(mains(st('s_lefton')[1] - a), a, .014)
a, b = st('s_empty'); [step_(q, .15, -.4) for q in np.arange(a, a + .6, .22)]; X.add(breath_out(.7), a + .8, .05); a, b = st('s_prints'); [X.add(plip(500 - 20 * i), a + .10 * i, .05, -.5 + .15 * i) for i in range(7)]; drone((53, 57, 60, 65), a, A('n2m', 13), .055, .4, .5, 1300); [bell_(m, A('n2m', 11) + .15 * i, .045) for i, m in enumerate((77, 86))]
a, b = st('s_bulb'); [X.add(zap(.05), A('n2m', 18) - .08 + q, .05) for q in (0, .30, .72)]; t = A('n2m', 23); [X.add(np.asarray(creak(.22, 520 + 60 * i, 620 + 60 * i, 3 + i)), t + .30 * i, .07) for i in range(3)]; X.add(click(1500), t + .55, .14); X.add(power_up(.5), t + .55, .07)
tune('slow', S0('n2n') - .1, CS[3] - .05, -29.5, .66, 0, auto=[(S0('n2n'), -2), (S1('n2n'), 0), (CS[3] - 1.0, 0), (CS[3], -10)], r=.4)

# ================ day three ================
a, b = st('s_plane')[0], st('s_looking')[1]; pl = motor(b - a, 58, 62, .25); q = T(b - a)[:len(pl)]; X.add(np.stack([pl * (.55 - .45 * np.sin(q * 1.9)), pl * (.55 + .45 * np.sin(q * 1.9))], 1) * (.6 + .4 * np.sin(q * .95) ** 2)[:, None], a, .10); tune('full', a + .1, A('n3a', 18) - .1, -30.5, .42, 0, r=.4); tune('west', A('n3a', 18), S0('n3b') - .1, -31.0, .5, 0, r=.6)
a, b = st('s_help'); [X.add(brush(.22), a + .1 + .19 * i, .12, -.6 + .15 * i) for i in range(8)]; a, b = st('s_flash'); tune('sneak', S0('n3b'), A('n3b', 24) - .2, -31.0, .40, 0); t = A('n3b', 7); [X.add(shimmer([hz(m) for m in (89, 96)], .03, .7), t + .52 + 1.05 * i, .05, .2) for i in range(4)]; pl = motor(b - a, 58, 62, .25); X.add(pl, a, .06, .5)
a, b = st('s_around'); X.add(motor(st('s_wrongplace')[1] - a, 60, 58, .25), a, .055, .4); drone((41, 48, 56), a, A('n3b', 35) - .3, .055, .6, .2, 800); tag_(A('n3b', 33) - .1, 500, .10, -.2); t = A('n3b', 35) - .32; X.add(whoosh(.7, False), t, .15); low(t + .5, .30, 29, 2.0); tag_(t + .35, 260, .12, .4)

# ================ night three ================
a = st('s_859b')[0]; X.add(knock(700, .10), a + .05, .16); [X.add(tick(1000 if i % 2 else 1300), A('n3c', 1) + .1 + .5 * i, .08, -.3) for i in range(5)]; tag_(A('n3c', 5), 340, .11, -.3); X.add(pickup5(), RINGS[7][0] + .48, .26, .1)
a, b, e = A('n3d', 2), A('n3d', 5), A('n3d', 6); X.add(boom(.8, 60), b, .28); [bell_(m, e + .12 * i, .06, -.2 + .15 * i) for i, m in enumerate((65, 69, 72, 77))]
for k, l in (('s_sorry', 'm3b'), ('s_sorry4', 'm4c'), ('s_sorry5', 'm4d')): a = st(k)[0]; t = A(l, 2) - .1; bad(S1(l) + .04 if l != 'm4d' else A(l, 6) - .28, .13); thud(t, .16, 80)
a = S0('n3e'); drone((41, 47, 53), a, A('n3e', 23) - .1, .070, 1.0, .05, 800); [X.add(tick(700), q, .06) for q in np.arange(a + .3, A('n3e', 23), .61)]; t = A('n3e', 23); X.add(pop(300), t - .04, .20); X.add(gasp(.35), t + .15, .10); X.add(whoosh(.2), t + .18, .12); X.add(bones(5, 4), t + 1.1, .05); a = st('s_pen')[0]; X.add(rub(.5, 900, 4000), a + .1, .05); t = A('n3e', 31) - .35; X.add(twang(260, .5), t, .18); X.add(pop(760), t + .05, .16); [M.add(reverb(bassoon(hz(m), .2), .8, .2, 4000, .2), S1('n3e') + .05 + .16 * i, .08) for i, m in enumerate((53, 57, 60))]
a = S0('n3f'); b1 = tune('sneak', a, S1('n3f') + .1, -30.5, .44, 0); [X.add(tick(2400 + 200 * (i % 3)), a + .05 + .13 * i, .028, -.4 + .02 * i) for i in range(33)]; X.add(shimmer([hz(m) for m in (77, 81, 86, 89)], .08, 1.6), A('n3f', 6), .040); tag_(A('n3f', 10), 520, .09, .3); t = st('s_inside')[0] + .9; X.add(whoosh(.5), t - .3, .10); tag_(A('n3f', 20), 280, .12)
a = S0('n3g'); [thud(Z('n3g', i) + .02, .16, 120) for i in (3, 5, 7)]; a = st('s_byheart')[0]; [X.add(earpiece(tone(640 + 120 * (i % 4), .06) * adsr(.06, .004, .02)), a + .15 + .19 * i, .024, -.3) for i in range(10)]
t = S0('n3h'); X.add(boom(1.6, 46), t - .04, .40); M.add(pad([hz(m) for m in (53, 59, 62, 68)], 1.8, .01, 1.0, 1800, .004), t - .04, .22); X.add(gasp(.4), t + .4, .06); X.add(reverb(earpiece(key_tone('1', .22)), 1.4, .5, 4000, .8), Z('n3h', 2) + .06, .11)
a = st('s_listen')[0]; drone((41, 48, 53, 57), a, S1('n3h') + .4, .060, 2.0, .3, 1100); X.add(motor(A('n3h', 5) - a, 11, 11, .2), a, .05); X.add(hangup5()[:int(.2 * SR)], A('n3h', 5) - .08, .24); X.add(pop(500), A('n3h', 13), .12); thud(A('n3h', 14) + .08, .16, 110); X.add(reverb(earpiece(key_tone('1', .5)), .6, .15, 4000, .15), S1('n3h') + .06, .20); M.add(pad([hz(m) for m in (53, 60, 65, 69, 74)], 1.6, .05, .9, 1900, .004), S1('n3h') + .02, .16)
a = S0('n3i'); step = .40; [M.add(pluck(hz(m), .3, 2000), a + .1 + i * step / 2, .055, -.3 + .2 * (i % 4)) for i, m in enumerate((41, 53, 56, 60) * 16) if a + .1 + i * step / 2 < A('n3i', 19) - .25]; thud(a + .4, .2, 110); X.add(earpiece(key_tone('9', .3)), a + .5, .06); X.add(pop(600), A('n3i', 6) - .15, .10, .3); t = A('n3i', 13) - .1; X.add(tone(697, .5) * adsr(.5, .02, .2), t, .045, -.4); X.add(tone(1209, .5) * adsr(.5, .02, .2), t + .25, .035, .4)
a, b = A('n3i', 35), A('n3i', 36) + .1; X.add(tone(697, S1('n3i') + .5 - a) * adsr(S1('n3i') + .5 - a, .05, .3), a, .030, -.3); X.add(tone(1209, S1('n3i') + .5 - b) * adsr(S1('n3i') + .5 - b, .05, .3), b, .026, .3); drone((41, 53, 60, 65), A('n3i', 27), S0('n3j') - .1, .075, 1.6, .3, 1300)
X.add(mouthwhistle(697, WL, 4), T_WL, .30, -.1); X.add(mouthwhistle(1209, WL, 5), T_WH, .24, -.1); a = st('s_both')[0]; [X.add(filt(white(.18), [700, 5000], 'band') * decay(.18, .05), a + .36 + .20 * i, .13, -.3 + .6 * i) for i in range(2)]
t, d = HOWLS[1]; X.add(threecoys(1.9, 8, yap=14, at=.0), t, .32, .2); t, d = HOWLS[2]; X.add(threecoys(1.0, 6, yap=5, at=.0), t, .20, .2); a = st('s_ears')[0]; X.add(threecoys(3.6, 5, yap=18, at=.05), a + .2, .10, .3); cloth(A('n3k', 14) + .1, .10)

# ================ day four ================
a, b = S0('n4a'), S1('n4a'); drone((29, 41, 47, 54), a, b + .2, .105, 1.0, .6, 620); git((53,), a + .1, .12); git((56, 53), A('n4a', 4), .11, .5); X.add(plip(900), A('n4a', 4) + .3, .10); tag_(A('n4a', 2), 360, .09, .3); tag_(A('n4a', 4), 330, .09, .3); a, b = st('s_dizzy'); [X.add(heart(), q, .30) for q in np.arange(a + .1, b, .56)]; X.add(squeal(b - a, 5, 2400.0, .02, .03, .02) * adsr(b - a, .8, .8), a, .020)
a, b = st('s_shade'); X.add(breath_out(1.4), a + .8, .05); X.add(breath_in(1.0), a + 2.0, .035); X.add(squeaky(.12, 1100), S1('n4a') + .10, .06, .2)

# ================ night four ================
a = st('s_ring4')[0]; drone((41, 47, 53), a, RINGS[8][0], .055, .6, .05, 700); [step_(q, .15, .3) for q in np.arange(RINGS[8][0] + .25, RINGS[8][0] + .7, .16)]; X.add(pickup5(), S0('m4a') - .22, .28, .1); t = A('m4a', 10); low(t, .20, 29, 2.2)
a = S0('n4c'); low(a, .24, 29, 2.0); t = A('n4c', 1); X.add(power_down(.6, 120), t + .4, .14); drone((29, 41, 44, 51), t - .1, S1('n4c') + .4, .09, .6, .4, 520); a = S0('m4b'); drone((41, 53, 56), a, S0('n4d'), .06, .8, .2, 900); [X.add(tick(900), q, .09) for q in np.arange(a, T_THUM, .46)]; tag_(a + .30, 420, .09)
X.add(mouthwhistle(697, 1.05, 6), T_THUM, .24, -.2); X.add(humming([(196, 1.0)], 1.0, 1.0, 77), T_THUM, .20, -.2); X.add(mouthwhistle(697, .95, 7), T_TDUCK, .22, -.2); X.add(toy_squeak(), T_TDUCK + .06, .22); X.add(toy_squeak(), T_TDUCK + .50, .20)
t = A('m4d', 6) - .1; low(t, .30, 29, 1.6); [X.add(heart(), t + .5 + .7 * i, .30) for i in range(6)]; a = S0('n4f'); drone((41, 47, 53, 56), a, S1('n4f') + .3, .06, .8, .4, 800); X.add(gasp(.3), S1('n4f') + .1, .04)
a = S0('n4g'); tune('west', a, S1('n4g') + .05, -30.0, .66, 0, r=.5); cloth(A('n4g', 9) - .05, .12); t, d = HOWLS[3]; X.add(threecoys(d, 8, yap=14, at=.0), t, .38, .3)
# what he understands: a pulse that gets closer
a, b = S0('n4h'), S0('n4i'); P_ = [];  q = a + .1
while q < T_LONG - .35: P_.append(q); q += .60 - .26 * (q - a) / (T_LONG - a)
[thud(q, .10 + .16 * i / len(P_), 58) for i, q in enumerate(P_)]; drone((41, 48, 53), a, A('n4h', 10), .055, 1.0, .5, 700); t = A('n4h', 12); X.add(tone(697, .9) * adsr(.9, .03, .2), t - .02, .040, -.4); t = A('n4h', 15); X.add(tone(1209, .9) * adsr(.9, .03, .2), t + .1, .034, .4); drone((41, 48, 53, 60, 62), A('n4h', 13), T_LONG - .1, .095, 2.5, .05, 1500); X.add(breath_in(.85, .4), T_LONG - .90, .13)
# the longest whistle of his life
w = whistle(697, T_WEND - T_LONG, 9, .97); X.add(reverb(w * (1 + .10 * np.sin(2 * np.pi * 6.5 * T(len(w) / SR)[:len(w)]) * np.linspace(0, 1, len(w))), 1.2, .3, 5000, .25, 15), T_LONG, .30, -.2); M.add(pad([hz(m) for m in (29, 41, 48, 53)], T_JOIN - T_LONG + .3, 2.2, .1, 900, .004), T_LONG, .26); [thud(q, .20, 60) for q in np.arange(T_LONG + .2, T_JOIN - .1, .32)]
cy = threecoys(T_WEND - T_JOIN + .1, 7, yap=6, at=.45); X.add(cy, T_JOIN, .34, .3); M.add(pad([hz(m) for m in (41, 48, 53, 57, 62)], T_ONE - T_JOIN + .1, .3, .05, 2000, .004), T_JOIN, .28)
X.add(reverb(key_tone('1', T_WEND - T_ONE), .8, .2, 5000, .25), T_ONE, .28); low(T_ONE, .42, 41, 2.6); M.add(pad([hz(m) for m in (41, 53, 60, 65, 69, 74, 77)], 2.2, .01, 1.2, 3000, .004), T_ONE, .40); X.add(shimmer([hz(m) for m in (77, 81, 86, 89, 93)], .05, 1.8), T_ONE + .02, .08); git((41, 53, 60, 65, 69, 74), T_ONE, .24, .02, 3.0)
X.add(earpiece(click(1200)), S0('m4e') - .32, .16); X.add(gasp(.3), T_WEND + .85, .03)
# on hold: at first it is the best music in the world
h0, h1 = HOLD; e = S0('m4f') - .10; hb = .46; tune('full', h0, e, -20.0, hb, 0, r=.10, exact=True); q0 = max(1, int(round((e - h0) / hb)))
nb = int((h1 - e) / hb); x = handpiece(please_hold(q0, q0 + nb, hb, 'cheap')); K = lambda key: [(S0(key) - .12, -4.0), (S1(key) + .10, -4.0)]
au = [(e, -3), (S0('m4f') - .05, -9), (S1('m4f') + .1, -9), (S0('n4j') - .1, -3), (S1('n4j') + .1, -2), (S0('n4k'), -2), (S1('n4k') + .15, 5), (S0('n4l') - .25, 5), (S0('n4l'), -4), (S1('n4l'), -4), (S0('n4m'), -3), (A('n4m', 13), -5), (S1('n4m'), -5), (S1('n4m') + .3, 1), (S0('m4g') - .3, 1), (S0('m4g') - .1, -9), (S1('m4g') + .1, -9), (S1('n4n'), -6), (S1('n4n') + .3, -2), (h1, -2)]
music(x, e, h1 - e, -29.0, au, r=.02); X.add(hangup5(), h1, .16)
a = S0('m4f'); [tag_(A('m4f', i) - .05, f, .12) for i, f in ((3, 420), (6, 520))]; tag_(A('m4f', 6) + .18, 560, .10); a = S1('n4j'); [M.add(reverb(bassoon(hz(m), .2), .8, .2, 4000, .2), a + .06 + .17 * i, .08) for i, m in enumerate((57, 53))]
a = S0('n4l'); X.add(chatter(9, .085, 3), a + .3, .04, -.3); X.add(sweep(900, 260, 1.5) * adsr(1.5, .1, .4), A('n4l', 3) - .05, .035, .3); a, b = st('s_stuff'); [paper_(q, .13, -.3 + .06 * i) for i, q in enumerate(np.arange(A('n4l', 11), S1('n4l'), .38))]
a, b = st('s_queue'); [X.add(hangup5(), a + .25 + (b - a - 1.6) * i / 8 * .95, .15, .8 - .22 * i) for i in range(7)]; [X.add(tick(1200 + 30 * i), a + .2 + .11 * i, .030) for i in range(int((b - a - .4) / .11))]; low(A('n4m', 20), .14, 41, 1.8)
t = A('m4g', 3); M.add(pad([hz(m) for m in (41, 53, 60, 65, 69)], 3.6, .03, 2.0, 2200, .004), t - .03, .26); X.add(shimmer([hz(m) for m in (77, 81, 84, 89)], .07, 1.8), t, .06); git((53, 62), S1('n4n') + .02, .12, .4)

# ================ Linda ================
X.add(pickup5(), h1 + .16, .12); a = S0('n5a'); t = A('n5a', 7); X.add(shutter(), t - .1, .09, .3); a, b = st('s_hundred'); [X.add(pop(380 + 60 * i), a + .08 + .17 * i, .10, (-.5, .5, .5, -.5, .4, -.4)[i]) for i in range(6)]; X.add(whoosh(.3, False), A('n5a', 19) - .05, .10); drone((41, 47, 53, 56), a, A('n5a', 19) - .05, .075, 1.0, .03, 900)
[X.add(heart(), q, .16) for q in (S1('n5a') + .28, S1('n5b') - 4.0, Z('n5b', 7) + .22)]; a = A('n5b', 8); keys((41, 53, 60, 65), a - .05, .060, 3.4, .05); keys((38, 53, 57, 62), S1('n5b') + .05, .060, 3.0, .05); cloth(a + 1.0, .06)
a = S0('l2'); e = S1('l3') + .2; tune('slow', S1('l2') + .1, e, -32.0, .62, 0, auto=[(S1('l2'), -3), (S0('n5c'), 0), (S0('l3'), -2), (e, 0)], r=.9); [pen_(q, .22, .045) for q in np.arange(S0('n5c') + .3, S1('n5c'), .30)]; [tag_(A('n5c', i), 420 + 60 * k, .09, -.3 + .3 * k) for k, i in enumerate((5, 7, 9))]; X.add(heart(), A('l3', 7) + .1, .14)
a, b = st('s_never2'); [X.add(reverb(filt(phonebell(.28), 3500), 1.0, .3, 4000, .3), q, .13) for q in np.arange(a + .02, b - .15, .42)]; [X.add(whoosh(.18), a + i * (b - a) / 4, .07) for i in range(4)]
a, b = st('s_sheriff'); [M.add(pluck(hz(m), .3, 2000), a + .1 + i * .2, .055, -.3 + .2 * (i % 4)) for i, m in enumerate((41, 53, 57, 60, 65, 60, 57, 53) * 4) if a + .1 + i * .2 < b - .2]; thud(A('n5e', 5) - .05, .24, 80); good(A('n5e', 5) + .05, .07); X.add(sweep(300, 900, .35) * adsr(.35, .05, .1), A('n5e', 10), .045); X.add(earpiece(phonebell(.35)), A('n5e', 13), .05, -.3); [X.add(ping(880, .8), a + .3 + 1.25 * i, .035, .3) for i in range(4)]
a = S0('l4'); keys((41, 53, 57, 60), a - .05, .055, 3.0); keys((43, 53, 58, 62), A('l4', 5), .055, 3.0); keys((48, 55, 58, 64), A('l4', 9) - .1, .055, 2.6); tag_(A('l4', 7) - .05, 440, .08, .3)
a = S0('n5f'); b1 = tune('slow', a - .02, S1('n5f') + .15, -30.5, .54, 0, r=.8); [paper_(a + .4 + 2.0 * i, .07, -.4) for i in range(3)]; t = A('n5f', 17); thud(t - .05, .14, 90, -.3); X.add(whine(.4, 690, 2), S1('n5f') + .15, .035, .4)
hd = S0('n5g') + .5 - st('s_them')[0]; R_ = np.asarray(rotor(hd + 1.0)); R_ = R_ if R_.ndim == 2 else np.stack([R_, R_], 1); k = np.arange(len(R_)) / SR; ev = np.interp(k, [0, 2.0, 2.2, hd, hd + 1.0], [.06, .75, .16, .10, 0]); X.add(R_ * ev[:, None], st('s_them')[0] - .2, .22, .3); a, b = st('s_them'); M.add(pad([hz(m) for m in (41, 53, 60, 65)], b - a + .4, 1.4, .4, 1600, .004), a, .15); X.add(whoof(.4), a + .9, .05)
a = S0('l5'); keys((41, 53, 57, 65), A('l5', 3) - .05, .060, 3.4, .06); keys((38, 53, 60, 65), A('l5', 4) - .5, .050, 3.0, .06); keys((43, 53, 58, 62), S1('l5') + .10, .070, 3.0, .06); keys((48, 55, 58, 64), A('n5g', 8) - .1, .060, 2.6, .06); t = A('n5g', 12); X.add(hangup5(), t + .02, .26); X.add(lampclick(5, False), t + .40, .14); keys((41, 48, 53, 57, 65), t + .55, .13, 4.0, .07); git((53, 62), S1('n5g') + .5, .12, .45); X.add(chirps(4, 3400, 6), S1('n5g') + .9, .03, .5); X.add(chirps(9, 3800, 5), S1('n5g') + 1.6, .025, -.5)

# ================ morning ================
a = S0('p1'); R_ = np.asarray(rotor(S1('p1') + .4 - a + .3, 9.0)); X.add(R_, a - .3, .06, .4); t = S1('p1') + .20; X.add(gasp(.4), t + .1, .06); bt = .42; e = S1('p2') - .95 if False else A('p2', 9) - .25
q = tune('full', t, e, -28.0, bt, 0, auto=[(t, 7), (S0('n6a') - .35, 7), (S0('n6a') - .05, -2), (S1('n6b'), -2), (S1('n6b') + .1, -1), (S1('n6c') + .1, 1), (S0('p2') - .1, -4), (e, -4)], r=.10)
tag_(A('n6a', 1), 420, .10, -.4); X.add(pass_by(2.4, 90, 700, 5), A('n6a', 3), .12); good(A('n6a', 18), .08); bad(A('n6a', 26), .06, .3); X.add(np.asarray(creak(.35, 190, 260, 4)), st('s_stillwater')[0] + .05, .07); X.add(slosh(.6, 3), st('s_stillwater')[0] + .35, .07); paper_(A('n6b', 6), .12); a, b = st('s_waited'); [X.add(tick(1200 if i % 2 else 950), a + .05 + .21 * i, .08, .4) for i in range(9)]; t = A('n6c', 11); X.add(rewind(please_hold(0, 4, .42, 'full').mean(1)[:int(1.2 * SR)], .5), t, .07); X.add(ding(1568), t + .6, .08)
X.add(tape_stop(please_hold(4, 8, .42, 'full').mean(1)[:int(.9 * SR)], .7), A('p2', 9) - .27, .10); t = S1('p2') + .06; X.add(buzz() * .6, t - .05, .06); [M.add(reverb(bassoon(hz(m), .26), .8, .2, 4000, .2), t + .02 + .22 * i, .10) for i, m in enumerate((60, 59, 58, 53))]
a = S0('n6d'); tune('slow', a - .02, S0('l6') - .1, -30.0, .50, 0, r=.5); walk_(a + .1, st('s_quit')[1], .40, .07); X.add(earpiece(phonebell(.4)), S0('l6') - .55 if S0('l6') - .55 > S1('n6d') - .1 else S1('n6d') + .02, .05); X.add(pickup5(), S0('l6') - .16, .07)
a = S0('n6e'); b1 = tune('slow', a - .02, S0('n6g') + .0, -30.0, .50, 16, r=.6); [X.add(knock(600, .06), st('s_cards')[0] + .07 + .12 * i, .12, -.5 + .2 * i) for i in range(6)]; t = st('s_package')[0]; [paper_(t + 1.0 + .2 * i, .13, -.2 + .4 * i) for i in range(2)]; X.add(shimmer([hz(m) for m in (77, 81, 86, 89, 93)], .08, 2.0), t + 1.35, .065); X.add(reverb(key_tone('1', .16), 1.0, .3, 5000, .4), S1('n6f') + .10, .10)
a = S0('n6g'); e = A('n6g', 25) - .2; tune('slow', a, e, -29.5, .52, 0, auto=[(a, 0), (A('n6g', 18), 0), (A('n6g', 25) - .5, -4)], r=.7); [pen_(q, .3, .05) for q in (A('n6g', 10), A('n6g', 10) + .32, A('n6g', 14), A('n6g', 14) + .34)]; [X.add(tick(1000), q, .07, -.4) for q in np.arange(A('n6g', 18), e, .5)]; X.add(knock(700, .10), A('n6g', 25) - .45, .14, -.4); X.add(pickup5(), A('n6g', 25) + .05, .10, .2); t = S1('n6g') + .06; git((41, 53, 57, 60, 65), t, .20, .05, 3.0); keys((53, 57, 60, 65), t, .09, 2.4)

# ================ after the end ================
X.add(pickup5(), S0('t1') - .28, .26); X.add(whine(.35, 760, 3), S1('t1') - 2.0, .025, .3)
y = coyote(697 / 2 * 1.0, T_T1 - T_TA + .6, 4); X.add(reverb(y, 1.2, .3, 4000, .3), T_TA, .24, -.4); X.add(threecoys(T_T1 - T_TB + .5, 5, yap=3, at=.5), T_TB, .24, .4); X.add(reverb(key_tone('1', .5), .8, .2, 5000, .2), T_T1, .20); X.add(shimmer([hz(m) for m in (77, 81, 86, 89)], .05, 1.4), T_T1, .055); X.add(earpiece(click(1200)), S0('t2') - .2, .14)
h = HOLD2; e = TOT - .25; nb = int(round((e - h) / .46)); bt = (e - h) / nb; b0 = 32 - nb; x = please_hold(b0, 32, bt, 'cheap'); music(handpiece(x), h, e - h, -24.0, [(h, 0), (S0('t3') - .2, 0), (S0('t3') - .05, -7), (S1('t3') + .1, -7), (S1('t3') + .35, 0)], r=.2); x = please_hold(b0, 32, bt, 'full'); music(x, h, e - h, -30.0, [(h, -14), (h + 2.0, 0), (S0('t3') - .2, 0), (S0('t3'), -5), (S1('t3') + .3, 2)], r=.2)

# ---------------- where it has to be quiet ----------------
for m in (M, X): cut_(m, T_CUT + .30, S0('n2k') - .02, .25, .1, .1)
for m in (M,): cut_(m, T_WEND + 1.0, S0('m4e'), .10, .5, .1)
B.b[int(T_CUT * SR):int((S0('n2l') + .1) * SR)] *= .30
k = int(.5 * SR); r_ = np.linspace(1, 0, k)[:, None].astype(np.float32); [m.b.__setitem__(slice(n - k, n), m.b[n - k:n] * r_) for m in (M, X, B)]
if __name__ == '__main__':
    import sys
    if 'levels' in sys.argv: shot_levels(E, V, M, X, B, .80, 1.0)
    mixdown_long(E, 'L5', V, M, X, B, music=.80)
