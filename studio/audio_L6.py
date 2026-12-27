"""Sound for Long 6. The round (sound_lake.py) has two halves: his, that he made up in the car, and the six notes of the light. While the nights count backwards the light's half is played backwards; after "Oh." it goes forward; at half past four in the morning both halves are sung at the same time, for the first and only time.
The same thump hits the window twice: in the story, and then in earnest."""
from sound_lake import *
import L6 as E
from L6_base import Z, HW, RW, LEAD, TR, TH, TS, TD, HOP, SPIN, STEP6, T_STILL, T_POINT, BT, HA, HA2, HB, phrase, H_NIGHT, H1, H2, H3, H4, HUM, PINGS, T_LIFT, T_LOOK, T_STEP, T_OPEN, T_BACK, T_SHUT, T_OFF, T_DOWN, T_ON, T_UP, T_WAVE2, T_PT2, T_ENG, T_STOP, T_DIG, T_FREE, T_THROW, T_THUMP, T_KEYOFF, T_WIN, T_FOUR, STEPSZ, CRACKS, T_BLOW, CS87, T87, T87B
from L6_b import T_SEES, T_TWANG
A, S0, S1, CS = E.A, E.S0, E.S1, E.CS
TOT = E.TOTAL; n = int(TOT * SR)
class PeakMix(LongMix):
    """Everything that comes in is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0):
        x = np.asarray(x, np.float64); m = np.abs(x).max()
        if t < 0: x = x[int(-t * SR):]; t = 0
        super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = LongMix(TOT), PeakMix(TOT), PeakMix(TOT), LongMix(TOT)
nar = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
EFFECT['hush'] = nar; GAIN['hush'] = 1.06; ROOM['hush'] = (.8, .16, 4200, .10); GAIN['driver'] = 1.08; ROOM['driver'] = (.6, .10, 4600, .06); GAIN['dispatcher'] = .92
vox = put_voices(E, V); del vox
ST = {}
for (a, f), b in zip(E.SHOTS, E.STARTS[1:]): ST.setdefault(f.__name__, []).append((a, b))
st = lambda name, k=0: ST[name][k]
def cut_(m, t0, t1, g, a=.10, r=.20):
    """Turn one mix down between two moments."""
    i, j = int(t0 * SR), min(n, int(t1 * SR)); e = np.full(j - i, g, np.float32); q, w = min(int(a * SR), (j - i) // 2), min(int(r * SR), (j - i) // 2); e[:q] = np.linspace(1, g, q); e[-w:] = np.linspace(g, 1, w); m.b[i:j] *= e[:, None]

# ---------------- beds ----------------
storm_ = dict(s_died=.6, s_stormcard=.9, s_storm=1.0, s_three=.8, s_closed=.75, s_nolight=.55, s_acar=.4, s_overthere=.4, s_parked=.7, s_also=.5, s_lastyear=.5, s_somebody2=.7, s_wait=.42, s_oh=.22, s_rules=.42, s_already=.28, s_boat=.28, s_eightboats=.5, s_lifeline=.7, s_takes=.55, s_tensteps=.9, s_boots2=1.0, s_dontknow=1.0, s_when=.9, s_walkby=.75, s_piece=.45, s_tight=.8, s_short=.5, s_solift=.5, s_looksup=.35,
              s_onestep=.45, s_dooropens=.55, s_between=.32, s_dangerous=.32, s_goback=.45, s_fine=.32, s_headdown=.40, s_turnon=.32, s_headup=.28, s_core=.12, s_watch=.42, s_engine=.42, s_digs=.5, s_proud=.32, s_tinyguy=.42, s_abouttowave=.38, s_pointlan=.36, s_ribbon3=.62, s_next=.4, s_engineon=.42, s_smokestops=.5, s_buried=.62, s_goes=.5, s_dontwait=.6, s_leaves=.48, s_letgo=.62, s_nothing=.6, s_edge=.45, s_prints2=.40, s_walkice=.30,
              s_dig2=.5, s_notwake=.38, s_hand=.34, s_remsnow=.36, s_ball=.36, s_throw=.42, s_outside=.45, s_lookdown=.36, s_hum1=.26, s_half=.20, s_duet=.16, s_duet2=.16, s_backsteps=.28, s_bestice=.12, s_memory=.6, s_1987=.34)
inside_ = dict(s_fieldlight=.6, s_four=.5, s_alone2=.6, s_werent=.5, s_sleepy=.5, s_you=.35, s_ofyou=.35, s_song=.5, s_asleep=.5, s_freeze=.45, s_key=.45, s_co=.35, s_splat2=.42, s_wakes2=.5, s_vanilla=.55, s_911=.32, s_word=.4, s_norope=.32, s_spool=.32, s_coat=.32, s_youknow=.5)
night_ = dict(s_open=.6, s_wave=.45, s_again=.3, s_copy=.4, s_title=.45, s_947=.6, s_empty=.65, s_there=.35, s_middle=.3, s_here=.6, s_onlythere=.45, s_wakes=.35, s_sings=.35, s_stretch=.2, s_hum=.5, s_know=.35, s_raise=.35, s_hop=.3, s_spin=.3, s_dance=.12, s_better=.12, s_stopp=.35, s_behind=.35, s_turn=.35, s_hook=.6, s_eight=.3)
ball_ = dict(s_open=.35, s_wave=.55, s_again=.3, s_there=.6, s_middle=1.0, s_onlythere=.4, s_hum=.10, s_raise=.5, s_hop=.4, s_spin=.4, s_dance=.2, s_better=.35, s_stopp=.6)
day_ = dict(s_dawn=.45, s_asks=.35, s_nobody=.25, s_islake=.6, s_prints=.4, s_bare=.3, s_arrive=.55, s_stand=.4, s_beach=.55, s_stops=.4, s_looks=.4, s_size=.32, s_first=.55, s_tell=.3, s_vest=.4, s_four8=.25, s_never=.3, s_circle=.45, s_start=.4, s_straight=.4, s_none=.35, s_creek=.25, s_drill2=.25, s_somebody=.5, s_neverfound=.35, s_plow2=.45, s_gotout=.35, s_points2=.45, s_drvlooks=.35, s_same=.15, s_quiet2=.3, s_nobody2=.25, s_off=.4, s_sub=.35, s_leaveswan=.3, s_swan7=.25,
            s_home=.35, s_knowswhen=.35, s_plowthere=.35, s_boots10=.3, s_dontsay=.35, s_forty=.3, s_thank=.28, s_notyou=.32, s_notyet=.28, s_mud=.45, s_guy=.55, s_remember=.4, s_pair=.45, s_sitdown=.45)
show_ = dict(s_story=.9, s_slides=.9, s_slides2=.9)
water_ = dict(s_creek=.6, s_drill2=.5, s_edge=.7, s_walkice=.7, s_somebody=.2, s_between=.25)
def lay(levels, src, g, chunk=20.0, xf=.4):
    """A bed that follows the shots. src(seconds, seed) -> samples; only made where somebody hears it."""
    c = by_shot(E, levels).astype(np.float32); on = np.nonzero(c > 1e-4)[0]; t0, t1 = on[0] / SR, on[-1] / SR; a = t0; k = 0
    while a < t1:
        i, j = int(a * SR), min(n, int((a + chunk) * SR) + int(xf * SR))
        if c[i:j].max() > 1e-4:
            y = np.asarray(src((j - i) / SR + .02, k)); y = np.stack([y, np.roll(y, 211)], 1) if y.ndim == 1 else y; y = y[:j - i].astype(np.float32); m = len(y); e = np.ones(m, np.float32); q = int(xf * SR); e[:q] = np.linspace(0, 1, q) if k else 1; e[-q:] *= np.linspace(1, 0, q) if j < n else 1; B.b[i:i + m] += y * (c[i:i + m] * e * g)[:, None]
        a += chunk; k += 1
u1 = lambda x: np.asarray(x) / (np.abs(x).max() + 1e-9)
two = lambda f: lambda d, k: np.stack([f(d, 2 * k), f(d, 2 * k + 1)], 1)
def air(g=.0036, chunk=24.0):
    """Never quite nothing between two phrases: that sounds like a fault."""
    a = 0.0; k = 0
    while a < TOT:
        i, j = int(a * SR), min(n, int((a + chunk + 1.0) * SR)); y = np.stack([filt(np.random.default_rng(500 + k * 2 + q).normal(0, 1, j - i), [70, 620], 'band') for q in (0, 1)], 1); y = y / y.std(); e = np.clip(np.arange(j - i) / SR, 0, 1) if k else np.ones(j - i); e = e * (np.clip((j - i - np.arange(j - i)) / SR, 0, 1) if j < n else 1); B.b[i:j] += (y * (g * np.sqrt(e))[:, None]).astype(np.float32); a += chunk; k += 1
def beds():
    air()
    lay(storm_, lambda d, k: u1(blizzard(d, 30 + k)), .125)
    lay(inside_, inside, .115)
    lay(ball_, lambda d, k: u1(np.stack([filt(q, [420, 1900], 'band') for q in blizzard(d, 90 + k).T], 1)), .030)
    lay(night_, lambda d, k: u1(desertwind(d, 40 + k)), .050); lay(day_, lambda d, k: u1(desertwind(d, 70 + k)), .075); lay(show_, lambda d, k: u1(projector33(d, 2 + k)), .030)
    lay(water_, stream, .070)
def inside(d, k): y = blizzard(d, 60 + k); return u1(np.stack([filt(filt(y[:, i], 330), 330) for i in (0, 1)], 1))
def stream(d, k): r = np.random.default_rng(k + 7); y = filt(white(d), [220, 1500], 'band'); g = np.interp(T(d), np.linspace(0, d, int(d * 7) + 2), r.uniform(.4, 1, int(d * 7) + 2))[:len(y)]; return u1(filt(y * g, 900))
import hashlib, os
_key = hashlib.sha1(repr((E.STARTS, [f.__name__ for _, f in E.SHOTS], storm_, inside_, night_, ball_, day_, show_, water_)).encode()).hexdigest()[:12]; _bf = f'audio/L6/_bed_{_key}.npy'      # the beds take a minute, so they are kept
if os.path.exists(_bf): B.b[:] = np.load(_bf)
else: beds(); np.save(_bf, B.b)

# ---------------- small sounds ----------------
def thud(t, g=.5, f=60, pan=0): X.add(thump(f), t, g, pan); X.add(filt(white(.12), [150, 1200], 'band') * decay(.12, .03), t, g * .5, pan)
def cloth(t, g=.20, d=.4, pan=0): X.add(filt(white(d), [250, 2600], 'band') * adsr(d, .08, d * .6), t, g, pan)
def paper_(t, g=.20, pan=.2): X.add(filt(white(.26), [900, 6500], 'band') * adsr(.26, .06, .16) * (.6 + .4 * np.sin(2 * np.pi * 17 * T(.26))), t, g, pan)
def tag_(t, f=420, g=.11, pan=0): X.add(pop(f), t, g, pan); X.add(filt(white(.05), [300, 2200], 'band') * decay(.05, .012), t + .02, g * .7, pan)
def good(t, g=.08): X.add(ding(), t, g, .3); X.add(pop(600), t, g * 1.6, .3)
def bad(t, g=.07, pan=0): X.add(buzz(), t, g, pan)
def pen_(t, d=.16, g=.05, pan=.1): X.add(filt(white(d), [1500, 5600], 'band') * adsr(d, .015, .03) * (.75 + .25 * np.sin(2 * np.pi * 31 * T(d))), t, g, pan)
def drone(ms, t0, t1, g=.10, a=.8, r=.8, cut=900): d = t1 - t0; M.add(pad([hz(m) for m in ms], d, min(a, d * .45), min(r, d * .45), cut, .005), t0, g * 1.5)
def low(t, g=.30, m=38, d=1.6): M.add(np.tanh(filt(tone(hz(m), d, (1, .7, .5, .3, .2)), 300) * 1.4) * decay(d, d * .33, .006), t, g); X.add(boom(d, hz(m) * .95), t, g * .8)
def gl(m, t, g=.10, pan=.2, d=2.2): M.add(reverb(glass(hz(m), d), 2.4, .8, 5200, .6, 23), t, g, pan)
def bar_(ms, t, g=.10, d=.22, gap=.17): [M.add(reverb(bassoon(hz(m), d), .8, .2, 4000, .2), t + gap * i, g) for i, m in enumerate(ms)]
def har(ms, t, g=.12, gap=.05, d=2.4): [M.add(reverb(norm(harp(hz(m), d, i + 1)), 2.0, .6, 4200, .5, 19), t + i * gap, g / (1 + .2 * (len(ms) - 1)), -.15 + .3 * i / max(1, len(ms) - 1)) for i, m in enumerate(ms)]
def step_(t, g=.12, pan=0): X.add(filt(crunch(.12), 1700), t, g, pan)
def walk_(t0, t1, gap=.42, g=.10, pan=0): [step_(t, g * (1 if i % 2 else .8), pan) for i, t in enumerate(np.arange(t0, t1, gap))]
def bare_(t, g=.12, i=0, pan=0): X.add(barefoot(1 + i % 5, .0), t, g, pan); X.add(filt(crunch(.10), 900), t + .01, g * .5, pan)
def sing(t, g, f=2600, seed=1, pan=0): X.add(sing6(1, f, seed), t, g, pan)
def eng(t0, t1, g=.10, f=31, a=.1, r=.1): d = t1 - t0; y = motor(d, f, f, .5); y = y[:int(d * SR)] * adsr(d, min(a, d / 3), min(r, d / 3))[:len(y)]; X.add(np.stack([y, np.roll(y, 150)], 1), t0, g)
def splatt(t, g=.62): X.add(thump(70), t, g); X.add(filt(white(.30), [200, 3800], 'band') * decay(.30, .05), t, g * .75, .3); X.add(np.asarray(snowpop()), t + .01, g * .35, .3); [X.add(plip(420 + 60 * i), t + .30 + .17 * i, .035, .3) for i in range(4)]
def music(x, t0, length, db, auto=None, a=.02, r=.30):
    """db: how loud it is on average, in the finished mix, while it plays. auto: [(second of the film, more or less dB)]."""
    x = np.asarray(x, np.float32); x = x if x.ndim == 2 else np.stack([x, x], 1); m = max(1, int(length * SR)); q = np.sqrt((x[:m] ** 2).mean()) + 1e-9; k = np.arange(len(x)) / SR; e = np.clip(k / a, 0, 1)
    if auto: e = e * 10 ** (np.interp(t0 + k, [p for p, _ in auto], [v for _, v in auto]) / 20)
    if r and len(x) > int((length + r) * SR): e = e * np.clip((length + r - k) / r, 0, 1)
    LongMix.add(M, x * e[:, None].astype(np.float32), t0, 10 ** (db / 20) / .80 * 1.21 / q)
def rnd(t0, t1, db, style='harp', beat=.5, b0=0, exact=True, r=.5, auto=None, treat=None, **k):
    """The round from t0 to t1. exact: the beat is bent a little, so that whole bars fit."""
    bars = max(1, int(round((t1 - t0) / (3 * beat)))); beat = (t1 - t0) / (3 * bars) if exact else beat; x = round6(b0, b0 + bars, beat, style, **k); x = treat(x) if treat else x; music(x, t0, t1 - t0, db, auto, .02, r); return b0 + bars
def six(t, beat=.62, db=-27.0, voice='glass', notes=None, up=2.0, r=2.4, auto=None):
    """The six notes of the light, alone."""
    x = lighttune(beat, voice, up, notes) if notes else lighttune(beat, voice, up); L_ = sum(b for _, b in (notes or LIGHT)) * beat; music(x, t, L_, db, auto, .01, r)
from sound_run import LIGHT
BACK = tuple(reversed(LIGHT))
def cardsound(k):
    t = CS[k]; X.add(knock(300, .14), t + .20, .20, .2); X.add(clank(520, .4), t + .22, .08, .2); X.add(np.asarray(creak(.4, 300, 380, 3 + k)), t + .35, .05); six(t + .30, .30, -29.0, 'mbox', BACK[:{4: 3, 3: 4, 2: 6}.get(k, 3)])

# ================ the first seconds ================
drone((38, 45, 50, 57), 0, 9.0, .15, .04, .8, 700); X.add(boom(2.2, 42), .02, .34); six(.25, .60, -25.5); sing(3.95, .16, 2400, 4, -.5)
for a, b, e, g in ((*HW[0], 1.0),): X.add(shimmer([hz(m) for m in (81, 86)], .07, 1.2), a + .05, .070 * g, .4); cloth(b, .14, .3, -.4); X.add(pop(340), b + .12, .07, -.4)
a = st('s_again')[0]; X.add(rewind(lighttune(.3, 'glass').mean(1)[:int(1.3 * SR)], .8), a, .13); X.add(filt(white(.8), [1500, 6000], 'band') * adsr(.8, .05, .2), a, .05); low(RW[0] - .06, .20, 38, 1.4); X.add(shimmer([hz(m) for m in (81, 86)], .10, 1.6), RW[0] + .1, .085, .4); tag_(RW[0] + .10, 620, .15, .4); cloth(RW[1], .14, .4, -.4); tag_(RW[1] + .10, 360, .15, -.4)
a = st('s_copy')[0]; drone((38, 45, 51, 56), a, S0('title') - .1, .115, .3, .2, 760); [X.add(heart(), a + .3 + .72 * i, .24) for i in range(4)]; low(A('h4', 5), .22, 34, 1.8)
t = S0('title') - .06; X.add(boom(2.2, 42), t, .46); har((38, 45, 50), t, .17, .03, 3.0); drone((26, 38, 45), t, S1('title') + 1.0, .08, .05, .8, 500); X.add(whoosh(.5, False), t - .1, .08); six(S1('title') + .08, .34, -26.0, 'glass', BACK)

# ================ night four ================
[cardsound(k) for k in (4, 3, 2)]
t = A('n4a', 5); X.add(np.asarray(pass_by(1.6, 120, 900, 4)), t, .13, .3); [X.add(knock(420 + 40 * (i % 3), .06), t + .12 * i, .07, .2) for i in range(10)]
a, b = st('s_died'); die = A('n4b', 9) + .10; eng(a, die + .05, .16, 40); X.add(power_down(.8, 120), die, .28); [X.add(poof(.4), die + .15 + .3 * i, .12, .3) for i in range(2)]; a, b = st('s_fieldlight'); gl(86, A('n4b', 20) - .05, .13); drone((38, 45, 50), a, b, .06, .4, .3, 700)
a = st('s_story')[0]; X.add(shutter(), a + .02, .12); rnd(a + .05, T_FOUR - .55, -30.5, 'tip', .46, b='stac', back=True, r=.25); [X.add(clack_ := np.concatenate([knock(700, .06), np.zeros(int(.03 * SR)), click(1700)]), q, .14, .2) for q in (st('s_slides')[0], A('n4c', 12) - .06, A('n4c', 17) - .06)]; [good(A('n4c', i) + .05, .05) for i in (16, 19)]; bad(A('n4c', 9) + .05, .04)
a, b = st('s_four'); [X.add(tick(1000 if i % 2 else 1300), a + .08 + .30 * i, .05) for i in range(3)]; splatt(T_FOUR); X.add(gasp(.3), T_FOUR + .12, .05); bar_((62, 57), S1('n4c') - 2.2 if False else Z('n4c', 27) + .03, .06)
a, b = st('s_dawn'); eng(a, b + .5, .14, 44, .5, .4); X.add(filt(white(b - a), [200, 2400], 'band') * adsr(b - a, .8, .2), a, .06, .3); har((41, 53, 57, 60, 65), a, .15, .05); a, b = st('s_asks'); drone((41, 48, 53, 57), a, A('n4d', 8), .055, .4, .3, 1100); drone((38, 45, 51), A('n4d', 8), S0('d1') + .3, .07, .4, .3, 700)
low(S0('d1') - .04, .30, 38, 2.0); t = A('d1', 1); X.add(whoosh(.7), t - .15, .16); X.add(filt(white(1.0), [400, 5000], 'band') * adsr(1.0, .3, .5), t - .05, .08); sing(t + .55, .24, 2500, 2); thud(A('d1', 3), .24, 90, -.4)
a, b = st('s_prints'); rnd(a + .2, st('s_bare')[1] - .1, -31.0, 'harp', .55, b='mbox', back=True, r=.6, auto=[(a, 0), (A('n4e', 20) - .3, 0), (A('n4e', 20), -5)]); [X.add(filt(crunch(.10), 900), q, .045, .5 - .05 * i) for i, q in enumerate(np.arange(A('n4e', 6), A('n4e', 19) + .1, .27))]; low(A('n4e', 20) - .02, .16, 38, 1.6); [bare_(A('n4e', 23) + .02 + .36 * i, .12, i, -.1 + .2 * i) for i in range(2)]; step_(A('n4e', 20) + .30, .16, .3)
a = st('s_arrive')[0]; e = A('n4g', 41) - .05; rnd(a + .05, e, -29.5, 'waltz', .44, b='stac', a=None, back=True, major=True, r=.2, auto=[(a, 1), (a + .5, 0)]); walk_(a + .1, st('s_arrive')[1], .50, .09, -.4); t = A('n4g', 19); tag_(t - .05, 500, .10, .3); X.add(ding(1568), t + .1, .05, .3)
t = A('n4g', 23) + .1; X.add(whoosh(.25, False), t - .05, .08); X.add(filt(white(.35), [150, 1500], 'band') * decay(.35, .09), t + .24, .26); X.add(thump(80), t + .24, .20); X.add(gasp(.3), t + .4, .05); [X.add(rubbery(.12, 640 + 30 * i, 2 + i), A('n4g', 32) + .16 * i, .05, -.5 + .16 * i) for i in range(7)]
t = A('n4g', 39); tag_(t, 520, .10, -.1); tag_(A('n4g', 41) - .04, 390, .13, .3); X.add(rubbery(.20, 560, 4), A('n4g', 42) + .1, .07, .3); bar_((62, 61), Z('n4g', 42) + .02, .08)
a, b = st('s_stops')[0], st('s_size')[1]; eng(a, b, .070, 29, .1, .3); X.add(filt(white(.5), [600, 5000], 'band') * decay(.5, .14), a + .12, .13, -.5); tag_(A('n4h', 5), 480, .07, .3); a, b = st('s_looks'); [X.add(np.asarray(creak(.28, 200 + 20 * (i % 2), 260, 3 + i)), a + 1.1 + .60 * i, .07, .4) for i in range(2)]; [M.add(ins6('pizz', m, .4), a + .10 + .46 * i, .10) for i, m in enumerate((50, 45, 50, 45, 50))]
bar_((57, 58), Z('d2', 3) + .02, .06); bar_((57, 50), S1('d3') + .10, .09)
t = S0('n4j') - .02; X.add(boom(1.8, 46), t, .34); X.add(tick(900), t, .18); [X.add(tick(900 if i % 2 else 1150), t + .5 * i, .09, .1) for i in range(1, 6)]; drone((38, 45, 50), t, A('n4j', 17) + .1, .070, .3, .6, 700); [X.add(whoosh(.22, i % 2 == 0), A('n4j', k) - .20, .07) for i, k in enumerate((12, 14, 16))]
t = A('n4j', 19) - .05; X.add(sweep(180, 700, .4) * adsr(.4, .2, .1), t - .25, .06); drone((38, 50, 57, 62, 65), t, S1('n4k') + .7, .105, .12, 1.4, 1500); six(t + .10, .62, -25.5, auto=[(t, 2), (S0('n4k'), -1)]); six(S0('n4k') + 2.7, .62, -30.0, 'glass'); sing(Z('n4k', 16) + .15, .18, 2300, 5, -.4)

# ================ night three ================
a = st('s_first')[0]; e = A('n3b', 28) + .28; b1 = rnd(a, st('s_vest')[1] - .06, -29.5, 'tip', .42, b='stac', back=True, major=True, r=.2); rnd(st('s_vest')[1] - .06, e, -30.5, 'tip', .42, b1, b='bsn', back=True, major=True, r=.03); walk_(a + .1, st('s_first')[1], .56, .10); X.add(swanslide(2.8, 5), a, .05, -.4)
for i, t0, m in ((17, -.1, 3), (19, -.15, 4), (21, -.05, 2), (24, -.10, 2)): [pen_(A('n3a', i) + t0 + .10 * k, .09, .05, .4) for k in range(m)]
t = A('n3a', 27); X.add(click(1600), t + .05, .16); X.add(knock(800, .06), t + .09, .14); X.add(click(1300), t + .28, .14); t = A('n3a', 30) - .1; X.add(auger6(1.7), t, .16, .1); tag_(S0('n3b') + .02, 420, .12); tag_(A('n3b', 19) - .03, 360, .13, .3); walk_(A('n3b', 11) - .2, A('n3b', 11) + 1.0, .32, .07)
t = A('n3b', 24); [X.add(thincrack(.5 + .15 * i, 2 + i), t + .36 * i, .12 + .03 * i, .3) for i in range(3)]; t = A('n3b', 28) + .30; X.add(thincrack(1.0, 6), t, .22, .3); X.add(slosh(.9, 4), t + .12, .20, .3); X.add(splat(1.2, 5), t + .10, .12, .3); [X.add(plip(500 + 90 * i), t + .7 + .15 * i, .05, .3) for i in range(3)]
a = st('s_circle')[0]; drone((38, 45, 50, 57, 64), a, st('s_straight')[1], .070, 1.0, .8, 1300); walk_(a + .1, st('s_circle')[1], .5, .08, -.4); gl(86, A('n3c', 8), .07); [X.add(filt(crunch(.10), 800), A('n3c', 16) + .10 + .30 * i, .060, .05 + .06 * i) for i in range(9)]; six(A('n3c', 18) + .1, .60, -31.0, 'mbox', BACK); low(A('n3c', 27) - .04, .20, 38, 1.8); tag_(A('n3c', 27) - .03, 300, .10)
a = st('s_straight')[0]; tag_(A('n3d', 8) - .04, 340, .10, .3); a = st('s_none')[0]; [tag_(S0('n3d') + 3.75 + i * .10, 380 + 26 * i, .075, -.6 + .2 * i) for i in range(7)]; bar_((57, 53, 50), S1('n3d') + .04, .08)
a, b = st('s_creek'); rnd(a, A('n3e', 20) - .1, -32.0, 'harp', .52, b=None, a='clar', r=.6); [X.add(thincrack(.25, 3 + i), A('n3e', 16) + .8 * i, .07, .4) for i in range(2)]; t = A('n3e', 20) + .1; X.add(auger6(1.0, .33, 5), t, .16, .1); X.add(slosh(.4, 7), t + 1.05, .07, .1); t = A('n3e', 25) - .08; tag_(t, 260, .14, .2); low(t + .05, .20, 38, 1.8)
drone((38, 45, 51), A('n3e', 27) - .1, S0('n3f') - .2, .075, .6, .9, 700); gl(86, S1('n3e') + .12, .08); step_(A('n3e', 29), .10, -.3)
for (t, g, x, y), f, k in zip(PINGS, (2700, 2050, 2350, 2900, 2200, 2500), (1, 2, 3, 4, 5, 6)): sing(t, .34 * g, f, k, (x - 960) / 1100)
t = PINGS[0][0]; cloth(t + .12, .14, .4); X.add(gasp(.35), t + .2, .06); [X.add(np.asarray(creak(.9, 150 - 20 * i, 190 - 20 * i, 5 + i)), A('n3f', 14 + 3 * i) - .1, .05) for i in range(2)]; drone((38, 50, 57), S0('n3f') + 2.0, S1('n3f') + .2, .045, 1.0, .8, 900); [gl(m, A('n3f', 23) + .02 + .10 * i, .06) for i, m in enumerate((74, 81, 86))]
def humm(notes, g, far, seed, pan, db=None): t0, y = hum6(notes, seed, far); X.add(y, t0, g, pan)
q = [h for h in H_NIGHT if h[3] == 0]; humm(q, .20, 1, 77, -.15); q = [h for h in H_NIGHT if h[3] == 1]; humm(q, .20, 1, 41, .35); X.add(heart(), Z('n3g', 6) + .02, .12); drone((38, 45, 50), Z('n3g', 6) - .3, A('n3g', 7), .035, .8, .8, 600)
low(A('n3h', 0) - .02, .18, 38, 1.8); X.add(gasp(.3), A('n3h', 0) - .3, .04); humm(phrase(A('n3h', 5), HA, 0), .11, 0, 77, 0); humm(phrase(A('n3h', 5) + 3.6, HA2, 0)[:3], .10, 0, 77, 0)

# ================ night two ================
a = st('s_raise')[0]; drone((38, 45, 50, 57), a, S0('n2c') - .1, .060, .8, .5, 1100)
def pair6(t, f, g=.09): X.add(shimmer([hz(m) for m in f], .06, .9), t - LEAD, g, .5)
pair6(TR[0] + .1, (81, 86)); cloth(TR[0], .12, .3, -.5); X.add(pop(340), TR[0] + .15, .07, -.5)
for i in range(2): X.add(shimmer([hz(m) for m in (76 + 5 * i, 81 + 5 * i)], .05, .6), TH[0] + HOP * i - LEAD, .07, .5); X.add(squeaky(.12, 420 + 60 * i), TH[0] + HOP * i, .08, -.5); step_(TH[0] + HOP * (i + 1) - .03, .18, -.5); step_(TH[0] + HOP * (i + 1) - LEAD - .03, .08, .5)
[X.add(whoosh(SPIN * .8, i % 2 == 0), TS[0] + SPIN * i, .08, -.5) for i in range(int((TS[1] - TS[0]) / SPIN))]; [X.add(whoosh(SPIN * .8, i % 2 == 0), TS[0] + SPIN * i - LEAD, .05, .5) for i in range(int((TS[1] - TS[0]) / SPIN))]; [X.add(chirps(3, 2600 + 300 * i, 4 + i), TS[1] - LEAD + .1 + LEAD * i, .035, .5 - i) for i in range(2)]
b1 = rnd(TD[0], A('n2c', 11) - .05, -27.5, 'waltz', STEP6, b=None, a='stac', major=True, r=.05); rnd(A('n2c', 11) - .05, T_STILL + .02, -26.0, 'waltz', STEP6, b1, b=('glock', 'glass'), a='clar', major=True, r=.04); [thud(TD[0] + STEP6 * i, .11, 90, -.4) for i in range(int((A('n2c', 11) - TD[0]) / STEP6))]; tag_(A('n2c', 11) + .02, 300, .10, -.5); bad(A('n2c', 11) + .05, .04, -.5); [X.add(ding(1046.5 * 2 ** (q / 12)), A('n2c', 11) + .56 + .10 * i, .045, -.4) for i, q in enumerate((0, 2, 4, 7, 12))]
t = T_STILL; X.add(tape_stop(round6(0, 1, STEP6, 'waltz', True).mean(1)[:int(.7 * SR)], .5), t, .12); drone((38, 45, 51), t + .3, A('n2e', 7), .07, .4, .1, 700); low(T_POINT, .26, 38, 2.0); X.add(whoosh(.2), T_POINT - .05, .10, .4)
a = st('s_behind')[0]; drone((38, 44, 50, 57), a, S0('n2f') + 1.6, .095, 1.0, .4, 900); [X.add(heart(), a + .15 + .62 * i, .26) for i in range(5)]; X.add(np.asarray(creak(1.0, 170, 230, 4)), A('n2f', 1), .08, .3); a = st('s_hook')[0]; X.add(np.asarray(creak(.55, 480, 560, 3)), a + .45, .075); X.add(np.asarray(creak(.55, 560, 470, 5)), a + 1.55, .065); X.add(np.asarray(creak(.6, 470, 560, 3)), S1('n2f') + .25, .06); gl(74, S1('n2f') + .12, .10); drone((38, 45), S1('n2f'), CS[1] + .1, .05, .4, .1, 600)

# ================ night one ================
t = CS[1]; X.add(np.asarray(pass_by(2.2, 100, 900, 3)), t, .20); X.add(knock(300, .14), t + .20, .22, .2); [X.add(knock(360 + 50 * (i % 3), .07), t + .5 + .19 * i, .10, .2) for i in range(8)]; [X.add(np.asarray(creak(.3, 260 + 30 * i, 330 + 30 * i, 2 + i)), t + .4 + .45 * i, .09) for i in range(4)]; t = CS[1] + 2.12; X.add(logknock(2), t, .34); X.add(whoosh(.6), t, .26, -.4); X.add(flapping(.7, 4), t + .1, .10, -.6); six(CS[1] + .45, .42, -27.0, 'glass', LIGHT[:1])
a = st('s_storm')[0]; e = A('n1b', 28) - .04; rnd(a, e, -30.5, 'storm', .38, b=None, r=.05); X.add(flapping(5.0, 6), a, .045, .2); X.add(whoosh(.5), a + .45, .20, -.5); X.add(flapping(1.0, 9), a + .5, .10, -.5); [tag_(A('n1b', i) - .05, 480, .10, .5) for i in (2, 9, 20)]; X.add(boom(1.6, 46), e, .40); thud(e, .28, 70)
a = st('s_closed')[0]; [X.add(tick(700), a + .1 + .5 * i, .07, .1) for i in range(7)]; thud(a + .06, .20, 110, -.4); X.add(np.asarray(creak(.5, 210, 170, 4)), a + .15, .06, -.4); drone((38, 45, 53), a, st('s_closed')[1], .06, .4, .3, 800)
a, b = st('s_vanilla'); rnd(a, A('n1c', 20) - .08, -30.0, 'waltz', .40, b='clar', major=True, r=.10, low=.8); [tag_(A('n1c', 16) - .08 + .05 * i, 260 + 24 * i, .06, -.5 + .11 * i) for i in range(10)]; [X.add(clank(1500 + 200 * i, .10), a + .55 + 1.82 * i, .05) for i in range(2)]; X.add(np.asarray(pass_by(1.6, 120, 900, 6)), A('n1c', 20), .10)
a = st('s_nolight')[0]; drone((38, 45, 51), a, S1('n1d') + .3, .075, .5, .5, 700); [X.add(whoosh(.4, i % 2 == 0), a + .2 + 1.1 * i, .05) for i in range(3)]
def hazard_(t0, t1, g=.09, pan=.1):
    for i in range(int(t0 * 1.5), int(t1 * 1.5) + 1): [X.add(click(1500 if q == 0 else 1150), (i + q) / 1.5, g * (1 if q == 0 else .8), pan) for q in (0, .55) if t0 <= (i + q) / 1.5 < t1]
hazard_(st('s_acar')[0] + .3, st('s_overthere')[1], .085); low(A('n1d', 11), .18, 38, 1.8); a = A('n1e', 11) - .1; X.add(whoosh(.5), a, .07); [gl(m, A('n1e', 11) + .05 + .12 * i, .05) for i, m in enumerate((74, 77, 81))]
t = st('s_youknow')[0]; X.add(gasp(.35), t + .05, .07); low(t, .20, 34, 1.6); t = st('s_parked')[0]; X.add(boom(1.4, 44), t + .02, .32); X.add(np.asarray(creak(.6, 140, 180, 3)), t + .3, .07); t = st('s_also')[0]; thud(t + .05, .26, 70, -.5); thud(A('n1e', 26) - .02, .30, 58, .5); hazard_(t, st('s_also')[1], .08, .5); drone((38, 44, 50, 56), t, S0('n1f'), .085, .3, .2, 900)
t = S0('n1f') - .06; [X.add(key_tone(ch, .10), t + .16 * i, .055) for i, ch in enumerate('911')]; X.add(pickup5(), S0('p1') - .16, .12); X.add(linehum(S1('p1') - S0('p1') + .3), S0('p1') - .1, .010); [tag_(A('p1', i) - .05, f, .10, q) for i, f, q in ((3, 520, -.4), (6, 360, -.1), (7, 380, 0), (8, 400, .1), (11, 300, .5))]; X.add(shimmer([hz(m) for m in (77, 81, 84)], .06, 1.0), A('p1', 15), .05, .2)
a, b = st('s_word'); [X.add(heart(), a + .2 + .74 * i, .24) for i in range(4)]; drone((38, 45, 51, 57), a, b, .08, .3, .3, 800); t = A('n1h', 6) - .25; X.add(np.asarray(pass_by(1.8, 300, 2600, 6)), t, .10, .2); [gl(m, t + .1 + .13 * i, .06) for i, m in enumerate((74, 81, 86, 89))]
a = st('s_alone2')[0]; e = A('n1i', 10) - .06; rnd(a, e, -30.5, 'harp', .60, a='mbox', b=None, r=.10, auto=[(a, -2), (a + 1, 0), (e, 0)]); six(A('n1i', 3) + .1, .62, -27.0, 'glass', LIGHT[:4], r=.2); t = e; X.add(power_down(.5, 220), t, .08); low(t + .1, .16, 38, 1.6); tag_(t + .30, 300, .08, .3)
a, b = st('s_somebody2'); drone((38, 45, 50), a, st('s_wait')[1], .065, .8, .8, 700); a = st('s_wait')[0]; [X.add(tick(900 if i % 2 else 1150), a + .1 + .5 * i, .09, .3) for i in range(int((T_SEES - a) / .5))]; X.add(np.asarray(creak(.40, 480, 560, 3)), T_SEES - .42, .10, -.5); X.add(np.asarray(creak(.40, 560, 480, 5)), T_SEES + .12, .09, -.5)
t = A('n1j', 13); X.add(gasp(.3), t - .38, .06); low(t + .02, .22, 38, 2.2); six(t + .22, .40, -24.5); M.add(pad([hz(m) for m in (38, 50, 57, 62, 65)], 2.6, .3, 1.4, 1500, .004), t + .1, .15)
[bad(A('n1k', i) + (.0 if i else .02), .085, q) for i, q in ((0, -.4), (6, 0), (12, .4))]; t = A('n1k', 15) - .05; X.add(boom(1.8, 40), t, .38); drone((38, 44, 50), t, A('n1k', 20) - .05, .09, .2, .2, 800); [X.add(logknock(i), t + .25 * i, .06) for i in range(5)]; a = st('s_already')[0]; six(A('n1k', 23), .34, -30.0, 'mbox'); bar_((62, 57), S1('n1k') + .02, .07)
a = st('s_boat')[0]; br = A('n1l', 17) + .35; rnd(a, br - .02, -30.5, 'tip', .44, b='stac', major=True, r=.04); X.add(swanslide(br - a, 4), a + .1, .07); X.add(thincrack(1.0, 4), br - .03, .26, .1); X.add(slosh(1.0, 5), br + .12, .20, .1); X.add(splat(1.2, 6), br + .08, .10, .1); [M.add(ins6('pizz', m, .4), br + .75 + .16 * i, .11) for i, m in enumerate((53, 57, 60, 65))]; t = A('n1l', 30); [X.add(rubbery(.14, 560 + 34 * i, 2 + i), t - .02 + .10 * i, .075, -.7 + .2 * i) for i in range(8)]
a, b = st('s_lifeline'); X.add(np.asarray(creak(.8, 120, 160, 5)), a + 1.2, .06); walk_(a + .4, b, .46, .10); drone((38, 45, 50, 53), a, b, .06, .5, .4, 900); tag_(A('n1m', 16) - .05, 460, .09); a = st('s_norope')[0]; bar_((57, 55, 53), Z('n1m', 24) + .02, .08); paper_(A('n1m', 29) - .1, .14, .4)
t = A('n1m', 35) - .03; X.add(whoosh(.24, False), t - .22, .13); thud(t, .55, 58, .2); [X.add(clank(900 + 140 * i, .16), t + .04 + .05 * i, .07, -.4 + .2 * i) for i in range(4)]; X.add(kaching(1.1), A('n1m', 41) - .05, .13, .3); rnd(A('n1m', 38), S0('w1') - .4, -31.0, 'tip', .46, 0, b='stac', major=True, r=.4, auto=[(A('n1m', 38), 0), (A('n1n', 11), 0), (A('n1n', 14), -9)])
t = A('n1n', 2) - .12; cloth(t, .22, .5); X.add(rustle(.5, 3) if 'rustle' in globals() else cloth_ if False else filt(white(.4), [900, 5000], 'band') * adsr(.4, .1, .2), t + .1, .09); t = A('n1n', 11) - .08; X.add(clank(620, .3), t + .1, .12, -.3); t = A('n1n', 14) - .05; X.add(poof(.4), t, .13, -.2); X.add(click(1500), t - .03, .16, -.2); M.add(pad([hz(m) for m in (38, 50, 57, 62, 66)], 3.0, .05, 1.4, 1900, .004), t, .26); low(t, .20, 38, 2.0); six(A('n1n', 15) + .28, .30, -22.5, 'glass', LIGHT[:3], r=1.6)

# ================ the whiteout ================
a, b = st('s_tensteps'); walk_(a + .1, b, .42, .13); X.add(swanslide(b - a + .4, 6), a, .10, .2); drone((26, 38, 45), a + .6, S0('w2') + .8, .085, 2.0, 1.2, 500); a, b = st('s_boots2'); walk_(a, b, .50, .11); a, b = st('s_dontknow')[0], st('s_when')[1]; walk_(a, b, .5, .05); [X.add(tick(900 + 260 * (i % 4)), A('w1', 20) + .18 * i, .045, -.6 + .11 * (i % 12)) for i in range(int((b - A('w1', 20)) / .18))]; [X.add(whoosh(.45, i % 2 == 0), st('s_when')[0] + .55 + .62 * i, .10, .6 * (-1) ** i) for i in range(4)]
a = S0('w2'); e = S1('w3') + 1.15; [X.add(squelch(.12, 1 + i % 6), q, .10, .1) for i, q in enumerate(np.arange(A('w2', 2), st('s_mud')[1], .44))]; [X.add(gull24(3, 41 + i), q, .028, p) for i, (q, p) in enumerate(((A('w2', 9), .5), (A('w2', 22) + .2, -.5), (A('w2', 40), .6)))]; rnd(A('w2', 4), e, -30.0, 'harp', .56, b='clar', a=None, major=True, r=1.0, auto=[(A('w2', 4), -6), (A('w2', 8), 0), (S1('w2'), 0), (S1('w2') + .2, 2), (e, 2)])
a, b = st('s_guy'); [X.add(squelch(.10, 2 + i % 5), q, .05, .4) for i, q in enumerate(np.arange(a + .2, b, .45))]; a = st('s_remember')[0]; t = A('w2', 28) - .1; [X.add(suck(.30, 200 + 20 * i, 110, 3 + i), a + .1 + .45 * i, .08) for i in range(max(1, int((t - a - .2) / .45)))]; X.add(letgo(190), t, .24); thud(t + .28, .14, 90, .2); bar_((50, 45), S1('w2') - .0 if False else Z('w2', 30) + .02, .07); tag_(A('w2', 39) - .1, 420, .10, .3)
t = A('w3', 7); cloth(S0('w3') + .1, .12, .5); [X.add(knock(170, .12), t + .02 + .22 * i, .20, .2) for i in range(2)]; [X.add(squelch(.10, 3 + i), q, .10, .1 - .1 * i) for i, q in enumerate(np.arange(t + .85, st('s_sitdown')[1], .42))]
a, b = st('s_walkby'); [X.add(np.asarray(pass_by(1.3, 180, 1500, 3 + i)), a + .1 + .52 * i, .10, .5 * (-1) ** i) for i in range(7)]; drone((38, 45, 50, 57), a, st('s_phone6')[0] + .3, .080, .8, .4, 1000); [gl(m, a + .5 + .62 * i, .05, .5 * (-1) ** i) for i, m in enumerate((81, 84, 86, 89, 91))]
for k in ('s_phone6', 's_bridge6', 's_truck6', 's_bed6'): X.add(whoosh(.28), st(k)[0] - .10, .15)
a, b = st('s_phone6'); X.add(crickets(b - a, 4), a, .035); X.add(pickup5(), A('w4', 16) - .05, .26, -.1); X.add(linehum(b - a - .4), a + .4, .010); a, b = st('s_bridge6'); cloth(A('w4', 22) - .15, .22, .35, .2); X.add(np.asarray(creak(.4, 120, 160, 3)), a + .9, .06, .4); [X.add(filt(snore(.8), 700), a + .15 + .6 * i, .06, -.5 + .2 * i) for i in range(3)]
a, b = st('s_truck6'); X.add(filt(white(b - a), [500, 7000], 'band'), a, .035); X.add(thunder(3.0, 726, .6), S0('w4') + 6.3, .30); X.add(whine(.4, 720, 2), A('w4', 37), .035, .4) if 'whine' in globals() else None; a, b = st('s_bed6'); X.add(casters(b - a, .5, .5, 0, 4), a, .10); [X.add(np.asarray(eeks((1.0,), .05, .12)) if 'eeks' in globals() else squeaky(.12, 1300), a + .2 + .62 * i, .045, .1) for i in range(5)]; X.add(owl(392), A('w4', 45), .10, .3); [bare_(a + .1 + .40 * i, .08, i, -.3) for i in range(int((b - a) / .4))]
t = A('w5', 0) - .02; [(X.add(np.concatenate([filt(white(.05), [2600, 9000], 'band') * adsr(.05, .004, .03), np.zeros(int(.03 * SR)), click(3400) * .7]), t + .27 * i, .13, .3), gl(m + 12, t + .27 * i + .03, .085, -.4 + .16 * i)) for i, m in enumerate((62, 69, 67, 64, 65, 62))]
a, b = st('s_tight'); walk_(a, T_TWANG, .38, .11, .1); X.add(flutter(T_TWANG - a, 7), a, .06, -.3); X.add(sweep(140, 520, .55) * adsr(.55, .3, .05), T_TWANG - .55, .07, -.3); X.add(twang(196, 1.0), T_TWANG, .30, -.2); X.add(twang(98, 1.2), T_TWANG, .24, -.2); thud(T_TWANG + .10, .20, 80); X.add(gasp(.3), T_TWANG + .16, .05); a = st('s_short')[0]; hazard_(a + .4, S0('x1'), .06, .5); low(A('w5', 16) - .05, .22, 38, 2.2); drone((38, 45, 50), a, S0('x1') + 2.5, .06, .8, .8, 800)

# ================ he is the light ================
t = T_LIFT; X.add(clank(620, .25), t - .72, .08, .3); M.add(pad([hz(m) for m in (41, 53, 57, 60, 65)], st('s_you')[0] - t + .4, .25, .6, 1900, .004), t, .24); low(t + .05, .24, 41, 2.4); six(t + .20, .56, -23.5); har((41, 53, 57, 60, 65, 72), t + .1, .16, .05, 3.0); t = T_LOOK; X.add(whoosh(.9), st('s_looksup')[0] + .3, .07); X.add(gasp(.35), t + .05, .05)
a, b = st('s_you')[0], st('s_ofyou')[1]; [X.add(heart(), a + .15 + .80 * i, .24) for i in range(6)]; drone((38, 45, 50, 56), a, b, .07, .5, .4, 700); low(A('x2', 10) - .02, .24, 38, 2.0)
a = st('s_onestep')[0]; bare_(T_STEP + .15, .20); X.add(np.asarray(creak(.4, 260, 330, 4)), T_STEP + .1, .06, -.4); t = T_OPEN; X.add(doorslam(.5)[:int(.10 * SR)], t, .22, .2); X.add(np.asarray(creak(.35, 210, 270, 3)), t + .05, .11, .2); X.add(np.asarray(pass_by(1.4, 150, 1300, 4)), t + .05, .15, .2); low(t + .1, .30, 34, 2.0)
a, b = st('s_between'); rnd(a, st('s_dangerous')[1] - .5, -31.5, 'storm', .50, a='vla', b=None, r=.6); X.add(thincrack(.5, 5), A('x4', 14) - .06, .13); tag_(A('x4', 14) - .06, 280, .12); low(A('x4', 25) - .03, .24, 38, 2.2)
a = st('s_goback')[0]; [bare_(T_BACK + .15 + .26 * i, .12, i, -.3) for i in range(3)]; X.add(doorslam(.7), T_SHUT + .06, .34, .3); a = st('s_fine')[0]; bar_((57, 60), a + .12, .06); t = T_OFF; X.add(click(1300), t, .30, -.2); X.add(power_down(.5, 180), t + .02, .12); drone((26, 38, 41), t + .1, S0('x6') + 2.0, .090, .5, 1.2, 500)
t = T_DOWN; X.add(sweep(300, 120, .9) * adsr(.9, .2, .4), t, .05); a = st('s_sleepy')[0]; rnd(a + .2, A('x6', 18) - .15, -31.0, 'harp', .62, b=None, a='vla', r=.4); X.add(breath_out(1.0), A('x6', 12) + .2, .045); X.add(ding(880), A('x6', 16) - .04, .09, .3); X.add(ding(740), A('x6', 16) + .16, .08, .3)
t = T_ON; X.add(click(1500), t, .30, -.2); M.add(pad([hz(m) for m in (41, 53, 57, 60, 65, 69)], 2.4, .04, 1.2, 2200, .004), t, .26); X.add(poof(.35), t, .10); X.add(gasp(.35), T_UP + .02, .07, .2)
a = st('s_core')[0]; e = S0('y1') - .1; rnd(a, e, -28.5, 'harp', .57, b=('glass',), a=None, major=True, r=.8); bad(a + 1.05, .035); [good(A('x7', i) - d_, g_) for i, d_, g_ in ((10, .23, .065), (17, .13, .034))]
a = st('s_watch')[0]; b1 = rnd(a, S0('y2') - .1, -30.5, 'harp', .56, 2, b=None, a='clar', major=True, r=.7); [X.add(tick(1000), q, .035, .3) for q in np.arange(a + .3, st('s_watch')[1], .28)]; a, b = st('s_engine'); X.add(motor(.6, 24, 30, .8) * adsr(.6, .02, .1), a + .02, .12); eng(a + .35, b, .11, 31, .15, .1); tag_(A('y1', 16) - .1, 440, .08, .4); a, b = st('s_digs'); [X.add(filt(crunch(.18), [300, 2600], 'band'), a + .08 + .22 * i, .16, .3 * (-1) ** i) for i in range(int((b - a) / .22))]; good(A('y1', 28) + .25, .05); bar_((60, 65), S1('y1') + .02, .06)
a = st('s_tinyguy')[0]; rnd(a, A('y2', 21) - .1, -31.0, 'tip', .45, b='stac', major=True, r=.2); X.add(shimmer([hz(m) for m in (77, 81, 84, 89)], .05, 1.2), a + .05, .045, .3); t = T_WAVE2; cloth(t, .14, .3, -.4); X.add(shimmer([hz(m) for m in (81, 86)], .07, 1.0), t + .1, .075, -.4); X.add(squeaky(.10, 900), t + .70, .04, .5); X.add(whoosh(.18), T_PT2, .09, -.2); bar_((57, 56, 57), Z('y2', 24) + .0 if False else A('y2', 21) + .1, .045)
a = st('s_ribbon3')[0]; X.add(flutter(2.6, 8), A('y3', 5), .08, -.2); cloth(A('y3', 3), .16, .4, -.3); drone((38, 45, 53), a, st('s_next')[1], .06, .8, .3, 800); low(A('y3', 14), .16, 38, 1.6); a = st('s_slides2')[0]; t = A('y3', 26) - .05; [X.add(np.concatenate([knock(700, .06), np.zeros(int(.03 * SR)), click(1700)]), q, .15, .2) for q in (a, t, t + .95)]; rnd(a + .05, t - .02, -31.0, 'tip', .46, b='stac', major=True, r=.05); X.add(gasp(.25), t + .12, .05, .4); drone((38, 44), t, t + .95, .07, .1, .05, 700)
a = st('s_asleep')[0]; low(a + .06, .26, 34, 2.2); [X.add(snore(1.0), a + .5 + 1.55 * i, .065) for i in range(3)]; drone((26, 38, 41), a, S0('z1') + 3.0, .080, .4, 1.2, 480)

# ================ four o'clock ================
a, b = st('s_freeze'); X.add(frostgrow(b - a + .3), a, .11, .1); x = lighttune(.60, 'glass').mean(1); k = np.linspace(1, 0, int(3.6 * SR)); y = x[:len(k)] * k + filt(x[:len(k)], 700) * (1 - k) * 1.2; M.add(y * np.linspace(1, .1, len(k)), a + .1, .09)
a, b = st('s_engineon')[0], T_KEYOFF; t = T_ENG; X.add(motor(.7, 22, 30, .9) * adsr(.7, .02, .1), t - .15, .16); eng(t + .4, st('s_smokestops')[1], .11, 31, .2, .1); [(X.add(ding(q), A('z1', i) - .05, .10, .4), X.add(tick(900), A('z1', i) - .05, .12, .4)) for i, q in ((17, 784), (19, 740), (20, 622))]; low(A('z1', 20), .22, 34, 2.0); drone((38, 44, 50), A('z1', 19), S0('z2') + .2, .075, .8, .3, 800)
t = T_STOP; X.add(filt(motor(.7, 40, 20, .9), 900) * decay(.7, .25), t - .25, .16, -.4); [X.add(thump(70), t + .02 + .16 * i, .12 - .03 * i, -.4) for i in range(3)]; eng(st('s_buried')[0], st('s_co')[0], .10, 30); [X.add(filt(white(.4), [150, 1400], 'band') * decay(.4, .10), S0('z2') + .25 + .33 * i, .15, .2 * (-1) ** i) for i in range(4)]; low(A('z2', 4) + .05, .30, 34, 2.4)
a, b = st('s_co'); eng(a, b, .055, 30, .1, .4); drone((26, 38, 39, 50), a, S0('z3'), .110, .5, .3, 560); [X.add(pop(200 + 26 * i), a + .5 + .17 * i, .06, -.6 + .15 * i) for i in range(9)]; X.add(squeal(b - a + 1.0, 5, 2300.0, .02, .03, .02) * adsr(b - a + 1.0, 1.2, .8), a, .016); [X.add(heart(), q, .28) for q in np.arange(A('z2', 9), S0('z3') - .1, .86)]
a = S0('z3') - .05; e = S1('z4') - 2.2; rnd(a, e, -27.5, 'storm', .36, b='vla', r=.5, auto=[(a, 1), (S0('z4'), -1.5), (e, -1.5)]); [bare_(q, .14, i) for i, q in enumerate(np.arange(st('s_dontwait')[0] + .3, st('s_dontwait')[1], .30))]; t = A('z4', 3) + .5; X.add(clank(620, .35), t, .14, .2); gl(86, t + .05, .09); X.add(flutter(1.6, 11), A('z4', 14), .17, -.4); X.add(whoosh(.6), A('z4', 14), .18, -.5); X.add(twang(150, .5), A('z4', 14) - .02, .07); [bare_(q, .12, i) for i, q in enumerate(np.arange(st('s_nothing')[0] + .1, st('s_nothing')[1], .36))]
a = st('s_edge')[0]; low(A('z4', 22) - .04, .24, 34, 2.2); X.add(thincrack(.3, 7), A('z4', 25) + .1, .10, .3); X.add(thincrack(.5, 8), S1('z4') + .06, .13, .3); [X.add(heart(), q, .26) for q in np.arange(a + .3, STEPSZ[0], .80)]
a = A('z5', 3) - .1; [M.add(reverb(norm(harp(hz(m), 2.2, i + 1)), 2.2, .7, 4600, .6, 19), a + .24 * i, .10, -.4 + .1 * i) for i, m in enumerate((50, 57, 62, 65, 69, 74, 77, 81))]; six(A('z5', 7), .34, -28.0); drone((38, 50, 57), a, STEPSZ[0], .045, .8, .4, 1000)
for i, t in enumerate(STEPSZ):
    if i < 4: X.add(barefoot(1 + i % 5, .0), t, .22, -.3 + .2 * i); X.add(plip(300), t + .02, .05, -.3 + .2 * i); X.add(heart(), t + .24, .30)
    else: X.add(underwater(thump(90), 420), t, .34, -.5 + .3 * (i - 4)); X.add(underwater(barefoot(1 + i % 5, .5), 900), t, .20, -.5 + .3 * (i - 4))
for t, k in CRACKS: x = thincrack(k, 3 + int(k * 10)); X.add(x if t < STEPSZ[4] else underwater(x, 1500), t, .16 + .20 * k, .1); sing(t + .05, .10 + .16 * k, 2100, 2 + int(k * 5), .2)
a, b = STEPSZ[4] - .06, st('s_under')[1]; X.add(underwater(white(b - a + .3), 260) * .8, a, .11); drone((26, 33, 38), a, b, .16, .15, .2, 420); [X.add(plip(700 + 160 * i), a + .3 + .34 * i, .05, -.4 + .2 * i) for i in range(5)]; low(CRACKS[2][0], .22, 29, 1.8)
a, b = T_DIG, T_FREE; [X.add(filt(crunch(.18), [300, 2800], 'band'), q, .19, .3 * (-1) ** i) for i, q in enumerate(np.arange(a + .05, b + .1, .19))]; eng(a, T_KEYOFF, .070, 30, .1, .06); X.add(filt(motor(.8, 18, 30, .9), 1200) * adsr(.8, .02, .3), b, .26); X.add(poof(.9), b, .26); har((41, 53, 57, 60, 65), b + .1, .17, .05, 2.8); M.add(pad([hz(m) for m in (41, 53, 57, 60)], 2.0, .1, 1.2, 1700, .004), b, .15); good(b + .3, .05)
a = st('s_hand')[0]; [X.add(cloth_ := filt(white(.25), [250, 2400], 'band') * adsr(.25, .06, .14), A('z7', 7), .10)]; low(A('z7', 14), .16, 38, 1.8); a = st('s_remsnow')[0]; rnd(a, S1('z7') - .3, -31.5, 'harp', .55, b='mbox', a=None, r=.25); gl(81, A('z7', 31) - .02, .10)
a = st('s_ball')[0]; [X.add(rubbery(.10, 420 + 40 * i, 3 + i), a + .06 + .15 * i, .09) for i in range(4)]; [X.add(filt(crunch(.10), 1800), a + .04 + .14 * i, .14) for i in range(4)]; X.add(whoosh(.30), T_THROW - .06, .16); splatt(T_THUMP); X.add(gasp(.3), T_THUMP + .12, .05)
t = T_KEYOFF; X.add(click(1100), t - .03, .22, .3); X.add(power_down(.7, 60), t, .20); X.add(np.stack([ratchet33(10, .055, 5)] * 2, 1) if np.asarray(ratchet33(10, .055, 5)).ndim == 1 else ratchet33(10, .055, 5), T_WIN, .10, .1); X.add(np.asarray(pass_by(1.6, 150, 1500, 5)), T_WIN + .2, .15); X.add(breath_in(.8, .3), T_WIN + .75, .07)
a = st('s_outside')[0]; six(A('z9', 21), .62, -26.0); drone((41, 53, 57, 60), a, st('s_lookdown')[0], .050, .8, .6, 1300); a = st('s_lookdown')[0]; [M.add(ins6('pizz', m, .4), a + .75 + .20 * i, .12) for i, m in enumerate((57, 50))]
# the two halves
humm([h for h in HUM[:4]], .30, 0, 77, -.15); q = [h for h in HUM if h[3] == 1]; humm(q[:6], .30, 0, 41, .18); humm(q[6:], .28, 0, 41, .22); humm([h for h in HUM if h[3] == 0][4:], .30, 0, 77, -.22)
six(H2, BT, -31.0, 'glass'); x = round6(2, 4, BT, 'full', True, a=None, b=None, tail=3.4); music(x, H3, 6 * BT, -25.0, [(H3, -4), (H3 + 1.8, 0), (H4, 1)], r=2.6); drone((41, 48, 53, 57), H2, H3 + .6, .070, 1.8, .6, 1200); six(H3, BT, -28.0, 'glass')

# ================ the morning of last year ================
a = st('s_backsteps')[0]; e = S0('m2') - .15; rnd(a + .1, e, -31.0, 'tip', .46, b='stac', major=True, r=.4); [bare_(q, .12, i, .3 - .04 * i) for i, q in enumerate(np.arange(a + .25, st('s_backsteps')[1], .46))]; a, b = st('s_bestice'); [bare_(q, .13, i, .4 - .1 * i) for i, q in enumerate(np.arange(a + .50, b, .72))]; [tag_(S0('m1') + 6.2 + i * .10, 380 + 30 * i, .07, -.2 + .2 * i) for i in range(4)]; tag_(S0('m1') + 6.2, 300, .09, -.4)
a, b = st('s_plow2'); eng(a, a + 1.5, .17, 42, .3, .3); eng(a + 1.3, st('s_quiet2')[1], .055, 29, .2, .6); X.add(filt(white(.6), [600, 5000], 'band') * decay(.6, .16), a + 1.35, .15, .4); X.add(flutter(b - a, 9), a, .05, -.4); X.add(np.asarray(creak(.35, 900, 700, 3)), a + 1.1, .06, .4); a = st('s_gotout')[0]; rnd(a - .02, st('s_points2')[0] + .1, -26.5, 'full', .48, 4, b='glock', a='str', major=True, r=.5, tail=2.0)
a = st('s_points2')[0]; X.add(whoosh(.18), A('m2', 20) - .1, .07, .4); drone((41, 48, 53), a + .3, A('m3', 4), .05, .6, .3, 1000); [M.add(ins6('pizz', m, .4), A('m3', i) - .02, .12, p) for i, m, p in ((4, 50, -.3), (8, 57, .3))]; X.add(ding(1046), A('m3', 12) - .04, .10, -.5); X.add(ding(1046), A('m3', 13) - .01, .10, .5); a = st('s_quiet2')[0]; drone((38, 45, 53, 57), a, S1('d4') + .5, .06, .6, .6, 900); low(S0('d4') - .04, .24, 38, 2.2); gl(86, S1('d4') + .15, .08)
a = st('s_off')[0]; t = T_BLOW; rnd(a, t - .05, -30.5, 'harp', .52, b='glass', a=None, major=True, r=.8); X.add(breath_out(.5), t - .25, .10, -.2); X.add(click(1300), t, .14, -.2); X.add(poof(.4), t + .02, .08, -.2); a = st('s_sub')[0]; e = S0('m5') + 8.0; rnd(a, A('m5', 20) - .1, -29.0, 'waltz', .44, b='clar', a=None, major=True, r=.6, auto=[(a, 0), (S0('m5') - .1, 0), (S0('m5'), -2)]); X.add(pop(700), A('m4', 13), .12, -.4); X.add(click(1600), A('m4', 16) + .05, .14, -.4); X.add(ding(1568), A('m4', 16) + .12, .06, -.4)
a = st('s_leaveswan')[0]; t = A('m5', 8); X.add(chirps(6, 3400, 6), t - .2, .045, .4); X.add(slosh(1.0, 6), t, .06, .1); [tag_(A('m5', 13) - .08, 520, .10, .3)]; X.add(rubbery(.18, 600, 3), A('m5', 13) + .3, .06, .4); a = st('s_home')[0]; X.add(np.asarray(pass_by(1.6, 200, 2200, 7)), a + .3, .10); [bare_(q, .09, i) for i, q in enumerate(np.arange(a + .1, st('s_home')[1], .48))]
a = A('m5', 20); har((41, 53, 57, 60, 65, 69), a, .16, .06, 3.0); t = A('m5', 25); six(t - .02, .40, -27.0); X.add(clank(620, .25), t + .32, .08, -.4); X.add(np.asarray(creak(.4, 480, 560, 3)), t + .7, .04, -.4)

# ================ this morning ================
a = st('s_plowthere')[0]; eng(a, st('s_plowthere')[1] + .3, .055, 29, .3, .8); rnd(a + .2, S0('d5') - .15, -31.0, 'harp', .55, b='mbox', a=None, major=True, r=.8); [bare_(a + .1 + .4 * i, .08, i, -.3) for i in range(2)]; tag_(A('e1', 8) - .1, 300, .12, .2); t = S0('d5') - .10; X.add(rubbery(.25, 230, 2), t, .10, .2); paper_(t + .12, .13, .2); X.add(shimmer([hz(m) for m in (77, 81, 84, 89)], .06, 1.4), t + .30, .065, .2); [X.add(plip(420 + 50 * i), A('d5', 4) + .12 * i, .05, -.4) for i in range(4)]
a = st('s_dontsay')[0]; bar_((60,), Z('e2', 5) + .06, .05); a = S0('d6'); x = round6(0, 5, .60, 'harp', False, a='vla', b=None); music(x, a - .05, S1('d6') - a + .3, -31.5, [(a, 0), (S1('d6'), 0)], r=1.2); gl(86, A('d6', 13) - .05, .13); six(A('d6', 13) + .35, .46, -30.0); X.add(crackle(st('s_memory')[1] - st('s_memory')[0], 26), st('s_memory')[0], .030)
low(S1('d7') + .05, .10, 41, 2.6)
# forty years ago: the light first, and then his half, very low
a = CS87; X.add(crackle(TOT - a - .1, 24), a, .030); eng(a, TOT, .015, 24, .5, .8); six(T87 - .1, .60, -23.5, 'glass', r=2.0); M.add(pad([hz(m) for m in (41, 53, 57, 60, 65)], TOT - T87B, .8, 1.4, 1500, .004), T87B - .1, .22); [M.add(ins6('vla', m - 12, d_ * .60), T87B + .1 + s_ * .60, .16, -.2) for m, d_, s_ in ((69, 1, 0), (65, 1, 1), (64, 1, 2), (65, 2.4, 3))]

# ---------------- where it has to be quiet ----------------
for m in (M,): cut_(m, STEPSZ[0] - .05, STEPSZ[4] - .10, .35, .2, .1)
for k_, i0, i1, g_ in (('n1l', 30, 32, .45), ('n1n', 0, 2, .45), ('w1', 1, 7, .5), ('d4', 0, 3, .45), ('n3f', 21, 23, .5), ('x7', 16, 18, .4)):      # words that a listener got wrong: everything else steps back
    [cut_(m, A(k_, i0) - .10, E.L[k_].words[i1][2] + .10, g_, .06, .14) for m in (M, X, B)]
cut_(M, S1('d7') + .25, CS87 - .05, .25, .2, .1); cut_(B, S1('d7') + .10, CS87, .35, .3, .2)
k = int(.5 * SR); r_ = np.linspace(1, 0, k)[:, None].astype(np.float32); [m.b.__setitem__(slice(n - k, n), m.b[n - k:n] * r_) for m in (M, X, B)]
if __name__ == '__main__':
    import sys
    if 'levels' in sys.argv: shot_levels(E, V, M, X, B, .80, 1.0)
    mixdown_long(E, 'L6', V, M, X, B, music=.80)
