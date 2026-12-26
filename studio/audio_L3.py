"""Sound for Long 3. The bell, the boat song and the bass all say one name in the same rhythm, short-LONG-short-short: pe-NEL-o-pe. Nobody mentions it.
Her song is heard first on night one, when he is still on board: a small accordion, in A major. From then on it stands in A minor and a singing saw has it: that is the ship.
On night six he counts the seven steps, and every step he has done is one note of the scale of A. Step three is missing. It is the note that makes the difference between minor and major, and it comes when the light goes on: "And she floats."
The strange voice in the fog and the Coast Guard on the radio are the same recording, once through fog and once through the little speaker."""
from sound import *
from sound_more import *
from sound_raft import *
import L3 as E
from L3_base import BELL, EYE, FLARE, T_BANG, T_SPLAT, T_FLIP, T_RIGHT, T_LIGHTNING, T_UP, BUMPS, Z
from L3_c import HIT, T_WINK
A, S0, S1, CS = E.A, E.S0, E.S1, E.CS
TOT = E.TOTAL; n = int(TOT * SR)
class PeakMix(LongMix):
    """Everything that comes in is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = LongMix(TOT), PeakMix(TOT), PeakMix(TOT), LongMix(TOT)
nar = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
EFFECT['hush'] = nar; GAIN['hush'] = 1.02; ROOM['hush'] = ROOM['narrator']
E.L['g1'].who = 'fog'; EFFECT['fog'] = in_fog; GAIN['fog'] = .66; ROOM['fog'] = (3.0, .95, 2300, .85)
for k in ('g2', 'r1'): E.L[k].who = 'set'
EFFECT['set'] = on_radio; GAIN['set'] = .98; ROOM['set'] = (.35, .06, 4200, .10); GAIN['radio'] = 1.05; ROOM['radio'] = (.4, .07, 5000, .05); EFFECT['radio'] = nar
vox = put_voices(E, V); del vox
ST = {}
for (a, f), b in zip(E.SHOTS, E.STARTS[1:]): ST.setdefault(f.__name__, []).append((a, b))
st = lambda name, k=0: ST[name][k]

# ---------------- the beds, by shot ----------------
sea = dict(s_raft0=.45, s_same=.42, s_nolights=.30, s_noengine=.26, s_nobody=.26, s_closer=.40, s_talk=.26, s_title=.34, card1=.42, s_boat=.36, s_fridge=.10, s_name=.34, s_days=.26, s_shelf=.10, s_windy=.45, s_home=.34, s_window=.30, s_card=.24, s_admit=.22, s_steptwo=.18, s_items=.20, s_pill=.24, s_three=.22, s_skipface=.22, s_chute=.12, s_rail=.32, s_wait=.32, s_sorry=.44, s_bell=.46,
           card2=.42, s_nobodycame=.32, s_onejob=.24, s_company=.12, s_dinner=.30, s_sundown=.36, s_ship=.40, s_step4=.14, s_thats=.30, s_light=.22, s_minute=.18, s_sail=.18, s_lamps=.18, s_deck=.18, s_wheel=.18, s_coming=.24, s_out=.36, s_two=.34, s_gone=.42,
           card3=.42, s_day3=.18, s_hot=.14, s_nightpump=.34, s_safe=.18, s_splat=.14, s_puddle=.30, s_salt=.04, s_food=.16, s_menu=.20, s_play=.15, s_spy=.26, s_glow=.30, s_lookup=.28, s_window3=.34, s_whisper=.32, s_eyeopen=.34,
           card4=.34, s_fog=.22, s_noise=.20, s_whistle=.20, s_scared=.24, s_voice=.22, s_roof=.22, s_nostep=.16, s_coming4=.30, s_outswim=.05, s_pullin=.20, s_pump4=.24, s_hat=.36, s_away=.38, s_floor=.24,
           card5=.40, s_sock=.28, s_salt5=.22, s_drink=.16, s_fill=.16, s_best=.22, s_shelter=.30, s_lee=.26, s_safe5=.32,
           card6=.42, s_feet=.26, s_soft=.36, s_pumping=.22, s_bump=.36, s_hisrope=.30, s_yourrope=.24, s_checks=.18, s_best6=.15, s_floats=.36, s_rule=.04, s_half=.04, s_stepup=.38, s_fridge6=.10, s_finger=.06, s_salty=.06, s_dry=.36, s_sorry6=.36, s_radio6=.10, s_threetimes=.05, s_this=.10,
           s_sun=.42, s_breakfast=.36, s_captain=.34, s_nothanks=.34, s_tow=.42, s_bell7=.46, s_light7=.40, s_month=.05, s_sixnights=.05, s_unless=.42, s_left7=.36, s_end=.46)
gale = dict(s_dark=.26, s_bang=.40, s_look=.16, s_think=.36, s_throw=.55, s_jump=.55, s_cut=.45, s_nothing=.60, s_lost=.30, s_best=.0, s_waves=.80, s_steady=.45, s_floor5=.35, s_flip=1.0, s_pullstrap=.60, s_clear=.62, s_boots=.24, s_hole=.42, s_behind=.55, s_over=.80, s_shut=.38, s_shelter=.16, s_lee=.18, s_safe5=.08, s_jumped=.26, s_replay=.12)
wind = dict(s_raft0=.10, s_same=.12, s_closer=.18, s_title=.16, card1=.16, s_boat=.18, s_days=.10, s_windy=.70, s_dark=.80, s_bang=.75, s_look=.40, s_think=.60, s_throw=.75, s_jump=.80, s_cut=.70, s_nothing=.95, s_home=.12, s_window=.06, s_rail=.14, s_wait=.10, s_sorry=.16, s_bell=.14, card2=.16, s_sundown=.12, s_ship=.18, s_out=.20, s_gone=.12,
            s_lost=.45, s_coming4=.20, s_hat=.80, s_away=.10, card5=.40, s_best=.20, s_waves=.95, s_steady=.45, s_floor5=.40, s_flip=1.0, s_pullstrap=.75, s_clear=.70, s_boots=.26, s_hole=.5, s_behind=.70, s_over=1.0, s_shut=.45, s_shelter=.24, s_lee=.20, s_safe5=.08, card6=.10, s_jumped=.35, s_stepup=.10, s_sun=.06, s_tow=.08, s_end=.08, s_replay=.20)
rain_o = dict(s_bang=.35, s_think=.35, s_throw=.45, s_jump=.45, s_cut=.42, s_nothing=.48, s_look=.18, s_lost=.22, s_waves=.40, s_steady=.28, s_flip=.45, s_pullstrap=.45, s_clear=.45, s_hole=.34, s_behind=.40, s_over=.42, s_shut=.20, s_shelter=.12, s_lee=.12, s_salt5=.46, s_drink=.52, s_fill=.52, s_best=.52, s_jumped=.18)
rain_i = dict(s_floor5=.5, s_boots=.45)
deep_ = dict(s_chute=1.0, s_company=.9, s_pullin=.7, s_ceiling=1.0, s_swim=.95, s_glow=.12, s_steady=.12)
cab = dict(s_fridge=.35, s_shelf=.35, s_look=.30, s_fridge6=.40, s_replay=.30, s_finger=.42, s_salty=.38, s_radio6=.34, s_this=.30)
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
lay(sea, lambda d, k: swell(d, 5 + 7 * k), .30); lay(gale, lambda d, k: swell(d, 105 + 7 * k, 1.0), .42); lay(rain_o, lambda d, k: np.tanh(rainfall(d, 21 + k) / .55) * .55, .36); lay(rain_i, lambda d, k: rain_in(d, 31 + k), .55)
lay(deep_, lambda d, k: under(white(d), 300)[:, None] * .16 + .10 * np.asarray(bubbling(d, int(7 * d), 180, 520, 3 + k))[:int(d * SR)], .55); lay(cab, lambda d, k: filt(white(d), [60, 420], 'band') * .22 * (.7 + .3 * np.sin(2 * np.pi * T(d) / 5.1)) + .22 * filt(np.asarray(slosh(d, 3 + k, 2.4))[:int(d * SR), 0], 900), .40)

# ---------------- small sounds ----------------
def thud(t, g=.5, f=60, pan=0): X.add(thump(f), t, g, pan); X.add(filt(white(.12), [150, 1200], 'band') * decay(.12, .03), t, g * .5, pan)
def cloth(t, g=.22, d=.4, pan=0): X.add(filt(white(d), [250, 2600], 'band') * adsr(d, .08, d * .6), t, g, pan)
def paper_(t, g=.20): X.add(filt(white(.26), [900, 6500], 'band') * adsr(.26, .06, .16) * (.6 + .4 * np.sin(2 * np.pi * 17 * T(.26))), t, g, .2); X.add(filt(white(.05), [300, 2500], 'band') * decay(.05, .012), t + .22, g * 1.1)
def bell_(m, t, g=.08, pan=0, d=1.6): X.add(reverb(mbox(hz(m), d), 1.6, .5, 6000, .45), t, g, pan)
def tag_(t, f=420, g=.15, pan=0): X.add(pop(f), t, g, pan); X.add(filt(white(.05), [300, 2200], 'band') * decay(.05, .012), t + .02, g * .7, pan)
def good(t, g=.09): X.add(ding(), t, g, .3); X.add(pop(600), t, g * 1.8, .3)
def bad(t, g=.06, pan=0): X.add(buzz(), t, g, pan)
def pen(t, d=.16, g=.05): X.add(filt(white(d), [1500, 5600], 'band') * adsr(d, .015, .03) * (.75 + .25 * np.sin(2 * np.pi * 31 * T(d))), t, g, .1)
def env(x, a=.3, r=.3): t = np.arange(len(x)) / SR; e = np.clip(t / a, 0, 1) * np.clip((len(x) / SR - t) / r, 0, 1); return x * (e[:, None] if x.ndim > 1 else e)
def splash_(t, g=.4, size=1.0, seed=3, pan=0): X.add(splat(1.3, seed), t, g, pan); X.add(boom(1.2, 48), t, g * .7 * size)
def drone(ms, t0, t1, g=.10, a=.8, r=.8, cut=900): d = t1 - t0; M.add(pad([hz(m) for m in ms], d, min(a, d * .45), min(r, d * .45), cut, .005), t0, g * 1.5)
def sting(notes, t, d=1.2, g=.22, cut=1500, a=.02): M.add(pad([hz(m) for m in notes], d, a, d * .6, cut, .006), t, g)
def low(t, g=.30, m=33, d=1.6): M.add(np.tanh(filt(tone(hz(m), d, (1, .7, .5, .3, .2)), 300) * 1.4) * decay(d, d * .33, .006), t, g); X.add(boom(d, hz(m) * .95), t, g * .8)
def song(t0, t1, db=-31.0, k0=0, e=.31, **k):
    """The boat song from t0 for as long as whole eighths fit before t1. k0 -1 starts with the little note before the bar. db: how loud it is on average, in the finished mix."""
    k1 = k0 + max(1, int((t1 - t0) / e + .02)); x = barca(k0, k1, e, **k); m = int((t1 - t0) * SR); r = np.sqrt((x[:m] ** 2).mean()) + 1e-9; LongMix.add(M, x, t0, 10 ** (db / 20) / .80 * 1.21 / r); return k1
def bang(t, g=1.0):
    """A very big watermelon meets a water pipe (a door that slams is heard as a bang; a boom alone is a drum)."""
    X.add(doorslam(.9), t, .95 * g); X.add(clank(168, 1.0), t + .01, .36 * g); X.add(splat(.8, 9), t + .04, .42 * g); X.add(dishes(.8, 14, 6), t + .10, .22 * g); X.add(boom(1.4, 44), t, .32 * g)
def fishy(t, g=.10, k=3):
    [X.add(blip(300 + 130 * ((i * 2) % 3), .08), t + i * .09, g, .3) for i in range(k)]
RUN = [69, 71, 73, 74, 76, 78, 80, 81]      # the scale of A: step one is A, step two is B ...

# ================ the bell on the mast: every ring that is seen is heard ================
FAR = dict(n1=.95, n2=.80, n4=.45, up=.0, tow=.05, end=.10); G_B = dict(n1=.50, n2=.40, n4=.42, up=.34, tow=.30, end=.30); BELLS = {}
for t, a, tag in BELL:
    if tag not in BELLS: BELLS[tag] = shipbell(880.0, 3.4 if tag not in ('up', 'end') else 4.2, FAR[tag])
    X.add(BELLS[tag], t, G_B[tag] * a / max(q[1] for q in BELL if q[2] == tag), {'n1': -.5, 'n2': -.35, 'n4': -.55}.get(tag, -.1))
# every new night: one stroke, a little nearer each time, over a low note that goes down
for k in range(1, 7):
    t = CS[k]; X.add(boom(1.8, 46), t + .02, .34); X.add(shipbell(880.0, 3.0, max(0, .95 - .16 * (k - 1)) if k > 1 else .0, 5), t + .06, .10 + .018 * k, -.3); X.add(shimmer([hz(m) for m in (81, 88, 93)], .05, .9), t + .5, .030, .2)
    if k > 1: M.add(bowed(hz(45 - (0, 0, 0, 2, 4, 5, 8)[k]), 1.7), t + .05, .15); drone((57, 64) if k < 6 else (57, 60), t + .1, t + 2.2, .06, .3, .8)

# ================ the first seconds ================
X.add(shipbell(880.0, 3.0, .75), .0, .10, -.4); X.add(boom(1.7, 44), .0, .34); drone((33, 45, 52, 57), .0, 3.2, .11, .15, 1.0, 700)
t = st('s_same')[0]; X.add(deep_groan(2.4, 58, 40, 3), t + .05, .15, -.4); M.add(callname(lead='bowed', e=.40, shift=-5), t + .05, .15)
for t, m in ((st('s_nolights')[0], 45), (st('s_noengine')[0], 43), (st('s_nobody')[0], 40)): low(t - .02, .20, m - 12, 1.1); X.add(drum(62), t, .30)
X.add(power_down(.5), st('s_nolights')[0] + .04, .06); X.add(woodcreak(.9, seed=31), st('s_nobody')[0] + .35, .10, .4)
for i, t in enumerate((8.70, 8.91, A('h2', 11) + .16, A('h2', 14))): X.add(whoosh(.24), t - .13, .10 + .03 * i); low(t, .15 + .045 * i, 33 + (0, 3, 6, 7)[i], .8)
drone((45, 51, 57, 60), 8.7, 13.5, .10, 2.5, 1.0, 800); [X.add(heart(), 8.8 + i * .80, .16 + .02 * i) for i in range(6)]
w_ = in_fog(np.asarray(mumble(1.0, 190, 8)))[::-1]; X.add(reverb(env(w_, .1, .3), 1.6, .5, 2400, .8, 77), A('h3', 6) + .30, .10, -.4)
t = st('s_title')[0]; X.add(boom(2.0, 42), t - .02, .62); X.add(whoosh(.5, False), t, .12); low(t, .22, 33, 2.4); song(t + .02, st('s_title')[1] - .1, -31.6, 0, lead='saw', comp='harp', shift=0, gl=.42, kick=.22, low=1.2, tail=.9)

# ================ night one: on board ================
a, b = st('s_boat')[0], st('s_windy')[0]; song(a, b, -29.6, 0, lead='reed', comp='uke', major=True, tail=.5); M.add(callname(lead='mbox', major=True), A('n1a', 20) - .02, .030)
t0, t1, t2 = st('s_fridge')[0] + .15, A('n1a', 15) - .05, A('n1a', 17) + .02
for t in (t0, t2): X.add(squeak(.24, 520), t, .035, -.2); X.add(click(700), t, .22); X.add(mains(1.0), t + .1, .016)
X.add(whoosh(.14), t1 - .02, .08); X.add(knock(150, .22), t1 + .22, .40); X.add(dishes(.35, 5, 4), t1 + .23, .05)
tag_(A('n1a', 20) + .10, 380, .10); T1, T2 = A('n1b', 9) - .15, A('n1b', 14) - .25; X.add(whoosh(.3), T1, .05); [X.add(click(1500 + 40 * i), T1 + .25 + i * .8 / 11, .10, -.3 + .05 * i) for i in range(11)]; tag_(A('n1b', 16), 230, .20); X.add(knock(120, .3), A('n1b', 16) + .02, .26); X.add(woodcreak(.5, seed=12), 32.0, .05, .4)
song(b, T_BANG - 1.5, -33.9, 42, lead=None, comp='harp', low=1.1, kick=.0, tail=.6); X.add(flutter(1.6, 9), b + .1, .07, .3); X.add(woodcreak(1.0, seed=21), st('s_dark')[0] + .2, .10, -.3); X.add(shipbell(880, 1.6, .1), 35.2, .05, .3); X.add(shipbell(880, 1.6, .1), 36.55, .06, .3); X.add(thunder(2.6, 726, .2, 1.0), 36.3, .16)
bang(T_BANG); X.add(filling(1.6, 420, 700, 8), T_BANG + .35, .10, .3)
a, b = st('s_look'); drone((33, 39, 45), a, b + 2.2, .13, .3, .6, 600); X.add(filling(3.4, 400, 760, 5), a + .1, .055); X.add(slosh(1.4, 6), A('n1d', 7) - .1, .10); X.add(gasp(.4), A('n1d', 10) + .55, .06, .1)
a, b = st('s_think'); [X.add(heart(), a + .15 + i * .42, .34) for i in range(6)]; M.add(np.concatenate([bowed(hz(m), .10)[:int(.155 * SR)] for m in (45, 45, 48, 45, 51, 45, 48, 45, 52, 45, 51, 45, 48, 45, 52, 45, 53, 45, 52, 45, 54, 45, 53, 45, 56)]), a + .1, .16)
a, b = st('s_throw'); X.add(whoosh(.5), a + .02, .20); t = a + .55; X.add(poof(.8), t, .55); X.add(boom(1.2, 60), t, .45); X.add(hiss(1.0), t + .05, .10); X.add(rubbery(.4, 180), t + .1, .10); splash_(t + .02, .16, .5, 4)
a, b = st('s_jump'); t = a + 1.22; X.add(reverb(slide_whistle(980, 330, 1.02), .8, .25, 4000, .25), a + .14, .055); X.add(whoosh(.9), a + .3, .16); splash_(t, .42, 1.1, 5); X.add(boing(120, .5), t + .02, .09); X.add(rubbery(.35, 150, 5), t + .10, .12)
a, b = st('s_cut'); t = A('n1f', 3) + .02; [X.add(rub(.10, 500, 3600), a + .08 + i * .12, .22, .1) for i in range(int((t - a - .1) / .12))]; X.add(twang(118, .9), t, .30); X.add(click(1500), t, .35); X.add(whoosh(.3, False), t + .02, .16)
t = S1('n1f') + .12; M.add(callname(e=.40, shift=-12), t, .030, -.4); drone((33, 40, 45), st('s_nothing')[0] + .4, 55.9, .10, 1.0, 1.0, 500)

# ================ night one: a tent on a doughnut ================
a = 55.85; T1, T2 = A('n1g', 7) - .15, A('n1g', 12) - .10; song(a, A('n1h', 19) - .1, -30.4, 0, lead='bsn', comp='uke', low=.7, gc=.8, tail=.5)
tag_(T1, 420, .13, -.2); tag_(T2, 520, .13, .2); X.add(rubbery(.4, 250), T2 + .05, .06); t = A('n1g', 16) - .1; [X.add(pop(380 + 45 * i), t + i * .07, .10, -.5 + .2 * i) for i in range(6)]; X.add(whoosh(.3), A('n1g', 20) - .15, .06); X.add(rubbery(.35, 210, 4), A('n1g', 20) + .05, .07)
a, b = st('s_card'); paper_(a + .1, .16); X.add(whoosh(.25), a + .05, .06)
t = A('n1h', 20); pen(t - .02, .14, .08); good(t + .04, .06); bell_(RUN[0], t + .06, .05)
paper_(st('s_steptwo')[0] + .1, .12); X.add(zipper(.45), st('s_steptwo')[0] + 1.40, .16)
f = lambda i: A('n1i', i) - .06
[X.add(knock(420 + 60 * i, .1), f(0) + i * .13, .16, -.6 + .2 * i) for i in range(3)]; X.add(peawhistle(.20), Z('n1i', 3) + .10, .030, .1); X.add(footpump(.55), f(5) + .30, .09, .4); [X.add(slosh(.35, 20 + i), f(6) + i * .09, .09, -.6 + .24 * i) for i in range(6)]; X.add(keyring(.4, 9, 20), f(11) + .05, .05, .5)
t = A('n1i', 17); X.add(gulps(1), Z('n1i', 21) + .08, .14); X.add(drain(.7), Z('n1i', 25) + .06, .05); song(72.5, 81.3, -35.3, 48, lead=None, comp='uke', low=.8, tail=.4)
# step three: for once nothing plays, only the sea. Then he skips it
t = A('n1j', 17); drone((45, 52), 81.7, 86.4, .045, .6, .6, 700); X.add(whoosh(.22), t + .02, .12); bad(Z('n1j', 19) + .06, .06); [M.add(bassoon(hz(m), .22), Z('n1j', 19) + .16 + i * .26, .13) for i, m in enumerate((49, 45))]
a, b = st('s_chute'); song(a + .1, st('s_rail')[0] - .05, -32.7, 0, lead='uke', comp='harp', low=.8, tail=.5); X.add(whoosh(.4), a + .10, .10); X.add(under(np.asarray(splat(.9, 6)), 900), a + .62, .22); X.add(under(flutter(.7, 11), 700), a + 1.6, .10); X.add(poof(.5), a + 1.75, .06)
a, b = st('s_drift'); [X.add(click(1300), A('n1k', 15) + i * .14, .05, -.6 + .1 * i) for i in range(12)]; tag_(A('n1k', 19) - .05, 460, .12); tag_(A('n1k', 28) - .05, 520, .10)
a, b = st('s_rail'); drone((57, 61, 64), a, st('s_sinks')[0] + .2, .085, .5, .6, 1300); good(A('n1l', 6) - .02, .05); f = lambda i: A('n1l', i)
X.add(np.asarray(bubbling(1.0, 16, 160, 520, 4)), f(13) + .1, .09); M.add(sweep(hz(57), hz(38), 1.0) * adsr(1.0, .05, .3), f(13), .05); X.add(cork(), f(15) + .32, .16, .2); X.add(shimmer([hz(m) for m in (57, 64, 69, 73, 76, 81)], .10, .8), f(19), .045, .2); [X.add(beeper(.10, 2300), f(22) + .02 + i * .36, .030, .4) for i in range(4)]
a, b = st('s_wait'); song(a + .05, S0('n1m') - .1, -33.9, 42, lead='mbox', comp=None, low=0, tail=1.0); [X.add(tick(1500), a + .1 + i * .62, .07, .3 * (-1) ** i) for i in range(4)]
a, b = st('s_sorry'); X.add(zipper(1.0), A('n1m', 1) - .02, .11); X.add(zipper(.25, False), Z('n1m', 4) + .14, .05); M.add(bowed(hz(45), 2.2), Z('n1m', 6) - .1, .07); X.add(gasp(.35), 116.9 + .75, .05, .1); X.add(heart(), 117.3, .15); drone((33, 45), 115.2, 122.3, .055, 1.5, 1.0, 500)
M.add(callname(e=.34, shift=-12, tail=.4), S1('n1n') + .02, .035, -.5)

# ================ night two: company ================
a, b = st('s_nobodycame'); song(a + .1, st('s_company')[0] - .1, -31.6, 0, lead='uke', comp=None, low=.6, gl=.9, tail=.7); [(X.add(tick(1700), A('n2a', i) - .05, .07), X.add(whoosh(.18), A('n2a', i) - .16, .03)) for i in (6, 9)]; X.add(stamp_(), A('n2a', 13) - .08, .20)
a = st('s_company')[0]; b = st('s_sundown')[0]; song(a, b - .1, -31.3, 48, lead='flute', comp='uke', major=True, low=.7, gl=.85, tail=.6); fishy(A('n2b', 4) - .25, .07, 2); [fishy(A('n2b', 4) + .2 + i * .5, .035, 2) for i in range(3)]; tag_(A('n2b', 17) - .05, 480, .13, .2); X.add(squeaky(.16, 1300), Z('n2b', 17) + .03, .04, .3); t = A('n2b', 23) - .05; sting((57, 61, 64, 69), t, 1.5, .10, 1800, .1); fishy(S1('n2b') + .25, .10, 3)
a, b = st('s_sundown'); drone((45, 52, 57, 61), a, 141.0, .085, .6, 1.0, 900); drone((45, 52, 57, 60), 140.7, 143.3, .085, .8, .6, 800)
t = A('n2c', 12); X.add(deep_groan(2.8, 60, 38, 5), t + .10, .24, .3); low(t, .22, 33, 2.4); drone((33, 39, 45, 51), t, 146.6, .12, .6, 1.2, 620)
a, b = st('s_step4'); [X.add(tick(1500), a + .3 + i * .62, .05, .2 * (-1) ** i) for i in range(8)]; bad(Z('n2d', 6) + .08, .045, -.3); good(Z('n2d', 13) + .06, .05); tag_(st('s_thats')[0] + .85, 360, .11); drone((45, 52), a + 1.2, FLARE[0], .05, .8, .3, 600)
# the flare: one minute of light
t0, t1 = FLARE; X.add(flint(0), t0 - .16, .12); X.add(whoof(.8), t0, .50); X.add(np.asarray(flare_burn(t1 - t0 + .1)), t0, .070, .1); X.add(whoosh(.7), A('n2d', 24) - .1, .10, -.3); X.add(sizzle(.5), Z('n2d', 33) + .06, .07, .3)
a, b = st('s_minute'); [X.add(tick(1900), a + .1 + i * .29, .09, .25 * (-1) ** i) for i in range(int((b - a) / .29))]; [X.add(heart(), a + .2 + i * .78, .20) for i in range(3)]
for i, (nm, m) in enumerate((('s_sail', 33), ('s_lamps', 34), ('s_deck', 36), ('s_wheel', 39))): t = st(nm)[0]; low(t, .20 + .02 * i, m, 1.5); X.add(drum(58), t, .34); drone((m + 12, m + 18, m + 24), t, t + 1.9, .07 + .012 * i, .2, .5, 800)
X.add(flutter(1.2, 8), st('s_sail')[0] + .2, .035, .4); X.add(click(900), st('s_lamps')[0] + .55, .14); [X.add(woodcreak(.62, 120 + 14 * i, 420, 31 + i), A('n2f', 15) + .15 + i * .72, .10, .2) for i in range(4)]
a, b = st('s_coming')[0], t1; [(X.add(drum(54 + 2 * i), a + .02 + i * .62, .24 + .025 * i), X.add(drum(54), a + .31 + i * .62, .10)) for i in range(int((b - a) / .62))]; drone((33, 40, 45, 51), a, b + .1, .13, 2.5, .12, 900); M.add(callname(e=.37, shift=-12), S1('n2g') - 3.55, .040, -.2)
X.add(crackle(.5, 60), t1 - .3, .10); X.add(poof(.5), t1, .16); X.add(deep_groan(1.8, 50, 34, 9), t1 + .45, .13, -.2); [X.add(heart(), t1 + .55 + i * 1.0, .16) for i in range(2)]
drone((33, 45, 52), 173.9, 177.2, .055, .8, .8, 500); a, b = st('s_gone'); drone((57, 61, 64, 69), a, b + .1, .075, .4, .8, 1500); M.add(strum([hz(m) for m in (57, 61, 64, 69)], 1.4), S1('n2i') + .10, .07)

# ================ night three: the longest day ================
a, b = st('s_day3')[0], st('s_nightpump')[0]; song(a + .05, b - .05, -31.6, 0, .40, lead='whistle', comp='harp', low=.8, gl=.8, tail=.4); [X.add(rubbery(.35, 170 + 22 * i, 6 + i), 188.35 + i * .55, .055, .2) for i in range(4)]; t = A('n3a', 27); X.add(hiss(.55), t + .12, .12, .3); X.add(cork(), A('n3a', 30) + .32, .13, .3)
a, b = st('s_nightpump'); X.add(footpump(b - a), a + .02, .11, -.2)
a, b = st('s_safe'); song(a + .1, A('n3b', 13) - .1, -32.3, 0, lead='bsn', comp='uke', low=.7, gc=.8, tail=.4); [X.add(slosh(.3, 30 + i), A('n3b', 5) - .05 + i * .16, .08, -.3 + .3 * i) for i in range(3)]; X.add(rubbery(.3, 260), Z('n3b', 12) + .06, .06)
t = T_SPLAT; X.add(squeaky(.26, 900), t - .02, .10); X.add(splat(1.4, 7), t + .02, .55); X.add(filling(.9, 700, 420, 3), t + .22, .10); [M.add(bassoon(hz(m), .24), Z('n3b', 19) + .14 + i * .28, .12) for i, m in enumerate((52, 49, 45))]
a, b = st('s_puddle')[0], st('s_food')[0]; song(a + .05, b - .05, -32.0, 0, lead='bowed', comp='harp', low=.6, tail=.5); f = lambda i: A('n3c', i); X.add(shimmer([hz(m) for m in (69, 72, 76)], .06, .9), f(6) - .02, .030); X.add(drip(1100), Z('n3c', 15) + .10, .06, .2); tag_(f(21) - .3, 420, .10); [X.add(squeaky(.12, 700 + 80 * (i % 2)), Z('n3c', 23) + .08 + i * .19, .035, -.3 + .6 * (i % 2)) for i in range(3)]; X.add(drain(1.1), Z('n3c', 36) + .02, .07)
a, b = st('s_food')[0], st('s_play')[0]; song(a + .05, S1('n3d') + .3, -33.1, 48, lead='bsn', comp='uke', low=.7, gc=.8, tail=.4); f = lambda i: A('n3d', i); bad(Z('n3d', 9) + .10, .05); pen(Z('n3d', 15) + .06, .22, .09); fishy(Z('n3d', 15) + .28, .07, 2); X.add(squeaky(.2, 1100), S1('n3d') + .10, .04, .3); fishy(S1('n3d') + .22, .09, 3)
a, b = st('s_play')[0], st('s_glow')[0]; good(A('n3e', 2) - .02, .06); tag_(A('n3e', 3) - .05, 300, .08); song(st('s_spy')[0] + .1, S1('n3e') + .3, -31.6, 48, .26, lead='uke', comp='uke', major=True, low=.8, tail=.6); [X.add(pop(500 + 70 * i), A('n3e', 22) + .10 + i * .10, .11, -.5 + .5 * i) for i in range(3)]; t = A('n3e', 23) - .22; fishy(t, .12, 3); bad(t + .34, .05, .3); fishy(S1('n3e') + .3, .08, 2)
# the sea lights up
a, b = st('s_glow')[0], st('s_lookup')[0] + .55; song(a + .05, b, -29.8, 48, lead='mbox', comp='harp', low=.35, gc=1.1, tail=2.0); drone((57, 64, 69, 76), a, b + .4, .055, 1.0, 1.0, 2200); X.add(shimmer([hz(m) for m in (69, 72, 76, 81, 84, 88)], .07, 1.4), A('n3f', 4) - .02, .040, -.2); [X.add(shimmer([hz(m) for m in (81, 84, 88, 93)][::(-1) ** i], .05, .8), a + 1.9 + i * .9, .016, -.5 + .3 * i) for i in range(4)]; t = A('n3f', 12) - .3; X.add(whoosh(.9), t, .09, .3); X.add(shimmer([hz(m) for m in (93, 91, 88, 84, 81, 79, 76)], .055, 1.0), t + .15, .032, .3); fishy(t + .5, .05, 2)
# one window
t = A('n3g', 2); drone((33, 40, 45), t - .1, EYE[1][1], .070, .8, .10, 500)
for k, (p, q) in enumerate(EYE): X.add(click(1100), p, .13, .3); drone((45, 57, 63, 69) if k == 0 else (45, 57, 60, 63, 69), p, q, .105, .25, .10, 900); M.add(singsaw([(hz(81), 0, q - p - .1)], tail=.15, wet=.35), p, .030, .3); X.add(click(700), q, .12, .3)
X.add(heart(), EYE[0][1] + .2, .22); X.add(heart(), EYE[0][1] + .95, .22); M.add(callname(e=.31, shift=0, tail=.3), S1('n3h') - .35, .040, -.3); [X.add(heart(), 246.9 + i * .92, .16 + .02 * i) for i in range(8)]; X.add(np.asarray(reverse_swell(tone(hz(57), .8, (1, .6, .4)) * adsr(.8, .02, .4), 1.6, .5)), EYE[1][1] - 1.75, .22)

# ================ night four: fog ================
a = CS[4]; X.add(foghorn(1.9, 69.3), a + .9, .11, -.7); drone((45, 57, 64), 257.3, 260.6, .045, .8, .8, 600); tag_(Z('n4a', 12) + .05, 360, .10, .5); fishy(Z('n4a', 12) + .20, .04, 2)
T1 = A('n4b', 6) - .1
for j in range(3):      # three boats that cannot see each other
    for ph, y, g, pan in ((0, foghorn(.8, 98.0), .055, -.6), (.45, toot(392.0, .5), .022, .6), (.85, shipbell(660, 1.4, .5, 8), .040, 0)): X.add(y, T1 + ph + j * 1.9, g * (1 if j else 1.2), pan)
tag_(A('n4b', 9) - .05, 460, .10); [X.add(tick(1700), A('n4b', 9) + .1 + i * .31, .05, .2) for i in range(5)]; X.add(breath_in(.55), Z('n4b', 26) + .02, .09); drone((33, 40, 45), 266.8, 277.0, .055, 2.0, 1.2, 420)
a, b = st('s_scared'); X.add(deep_groan(3.2, 46, 34, 11, 1.0), a + 1.2, .20, -.5); X.add(woodcreak(1.1, 90, 420, 44), a + 2.2, .09, -.5); [X.add(hullhit(.5, 3 + i), a + 1.7 + i * 1.7, .07, -.4) for i in range(2)]
drone((45, 51, 57, 60), 274.9, 282.1, .085, 1.0, .8, 620); X.add(np.asarray(reverse_swell(tone(hz(64), .6, (1, .4)) * adsr(.6, .02, .3), .9, .4)), S0('g1') - .95, .16); [X.add(heart(), 276.5 + i * 1.49, .22) for i in range(4)]
t = S1('n4d') + .06; M.add(callname(lead='mbox', tail=1.0), t, .055); a, b = st('s_roof'); X.add(rubbery(.4, 190), a + 1.1, .04)
a, b = st('s_nostep'); [X.add(tick(1500 + 60 * i), a + .25 + i * .15, .07) for i in range(7)]; t = A('n4e', 5) + .1; paper_(t - .02, .18); [M.add(bassoon(hz(m), .24), Z('n4e', 9) + .10 + i * .24, .12) for i, m in enumerate((52, 57))]
a, b = st('s_lost')[0], st('s_outswim')[0]; song(a, st('s_coming4')[0] + .05, -33.5, 0, lead='saw', comp='harp', gl=.7, low=.9, tail=1.2); a = st('s_coming4')[0]; low(a, .30, 33, 2.0); [X.add(drum(56 + 3 * i), a + i * .465, .26 + .03 * i) for i in range(7)]; drone((33, 39, 45, 51, 57), a, b, .16, 2.4, .08, 1100); X.add(whoosh(1.2), b - 1.2, .20)
# run: the same song, twice as fast
a, b = st('s_outswim')[0], S1('n4g') + .16; song(a + .02, b, -29.6, 0, .155, lead='bowed', comp='uke', low=1.15, gc=1.2, kick=.30, tail=.5); [X.add(shaker(1.0, .155, (1, .3, .5))[:int(.93 * SR)], a + .02 + i * .93, .05, .3) for i in range(int((b - a) / .93))]
bad(Z('n4g', 4) + .05, .07, -.2); good(Z('n4g', 9) + .10, .07); X.add(splat(.6, 12), a + .5, .06, .3); a, b = st('s_pullin'); X.add(reeltick(16, .085), a + .1, .10); X.add(under(np.asarray(splat(.7, 13)), 1100), a + .9, .10); a, b = st('s_pump4'); X.add(footpump(b - a + .1, .36), a + .02, .12); a, b = st('s_hat'); X.add(whoosh(1.0), a + .1, .14); X.add(flutter(2.4, 13), a + 1.0, .05, .2); tag_(A('n4g', 34) + .05, 330, .14, .3); tag_(A('n4g', 37) + .05, 560, .14, .3); [X.add(knock(q, .1), S1('n4g') + .14 + i * .11, .13) for i, q in enumerate((330, 420))]; M.add(strum([hz(m) for m in (57, 61, 64, 69)], 1.0), S1('n4g') + .40, .09)
a, b = st('s_away')[0], st('s_floor')[0] + 1.1; song(a + .05, b, -30.7, 0, lead='reed', comp='uke', major=True, gl=.8, tail=.25); [pen(A('n4h', i) + .30, .15, .07) for i in (5, 7, 9)]; good(Z('n4h', 12) + .06, .05); M.add(tape_stop(barca(20, 24, lead='reed', comp='uke', major=True, tail=.1)[:, 0], .7), b + .05, .10); t = S1('n4h') + .12; low(t, .26, 32, 1.4); M.add(bassoon(hz(44), .4), t, .10)

# ================ night five: eleven minutes ================
a, b = st('s_sock'); drone((45, 52), a, 324.2, .040, .6, .6, 420); X.add(crinkle(.3, 4), a + .45, .05); t = A('n5a', 12) - .1; X.add(squeaky(.22, 620), Z('n5a', 12) + .05, .07); X.add(cork(), Z('n5a', 12) + .02, .05); t = A('n5a', 15) - .20; X.add(drip(1350), t - .02, .16); X.add(thunder(2.6, 41, .1, 1.0), S1('n5a') + .05, .20)
a, b = st('s_salt5')[0], A('n5c', 7) + .35; song(a, b, -29.6, 0, .215, lead='whistle', comp='uke', major=True, low=1.0, gc=1.2, kick=.16, tail=.5); [X.add(shaker(1.4, .215, (1, .35, .6))[:int(1.29 * SR)], a + i * 1.29, .05, .3) for i in range(int((b - a) / 1.29))]
t = A('n5b', 9) - .3; X.add(slosh(1.4, 8), t + .15, .16, -.2); X.add(gulps(3, .19), Z('n5b', 16) + .02, .11); X.add(gulps(3, .19), Z('n5b', 19) + .02, .10)
for i, q in enumerate((28, 30, 33)): X.add(filling(.78, 520 * 1.18 ** i, 1050 * 1.18 ** i, 4 + i), A('n5b', q) - .1, .13, -.4 + .4 * i); bell_(RUN[i * 2], S1('n5b') - .02 if i == 2 else Z('n5b', (28, 31, 34)[i]) + .04, .035)
a, b = st('s_best'); fishy(a + .35, .06, 2); X.add(splat(.5, 14), a + 1.45, .10, .5); t = A('n5c', 7) - .05; tag_(t, 520, .13, .4); [X.add(tick(1800), t + .15 + i * .19, .08, .4) for i in range(9)]; X.add(thunder(3.0, 11, .12, 1.0), t + 1.05, .30); M.add(tape_stop(barca(60, 66, .215, lead='whistle', comp='uke', major=True, tail=.1)[:, 0], .8), b - .75 - .3, .07)
a, b = st('s_waves')[0], st('s_flip')[0]; X.add(thunder(2.8, 726, .44), a - .05, .42); X.add(deep_groan(3.0, 54, 36, 21, .8), a + .1, .22); drone((33, 40, 45, 46), a, b + 1.2, .15, 1.0, .1, 800); [(X.add(drum(50), a + i * .62, .26), X.add(drum(56), a + .31 + i * .62, .12)) for i in range(int((T_FLIP - a) / .62))]; tag_(A('n5d', 7) - .10, 300, .11, .3)
a, b = st('s_steady'); tag_(a + .15, 480, .12, -.5); bad(a + .42, .05, .5); a, b = st('s_floor5'); X.add(slosh(1.4, 9), a + .1, .16)
a, b = st('s_flip'); X.add(whoosh(1.25), a + .05, .42); M.add(np.concatenate([bowed(hz(45 + i), .11)[:int(.105 * SR)] for i in range(12)]), a + .05, .17); X.add(splat(1.3, 17), T_FLIP - .10, .28); X.add(boom(2.0, 38), T_FLIP + .45, .55); X.add(splat(1.5, 18), T_FLIP + .45, .75); X.add(splat(1.5, 28), T_FLIP + .55, .70, -.3); X.add(plunge(1.4, 6), T_FLIP + .48, .40); X.add(thunder(1.8, 5, .3), T_FLIP + .1, .30)
# upside down: the world is one wall away
a, b = st('s_ceiling')[0], st('s_pullstrap')[0]; M.add(under(np.asarray(barca(24, 38, lead='mbox', comp=None, low=0, tail=1.0)), 800), a + .15, .115); [X.add(under(heart(), 500), a + .35 + i * .95, .42) for i in range(5)]; X.add(np.asarray(bubbling(2.6, 34, 200, 700, 8)), a + .1, .08); X.add(np.asarray(bubbling(1.2, 26, 260, 900, 9)), st('s_swim')[0], .10)
a, b = st('s_pullstrap'); X.add(splat(.7, 21), a - .02, .22); X.add(gasp(.5), a + .02, .10); t = A('n5f', 9); X.add(rub(.22, 300, 1800), t, .13); t = A('n5f', 12); [X.add(rubbery(.5, 150 + 12 * i, 8 + i), t + i * .42, .10) for i in range(3)]; [(X.add(drum(56), t + i * .31, .20 + .03 * i)) for i in range(6)]
t = T_RIGHT; X.add(whoosh(.6), t - .55, .26); X.add(boom(1.4, 50), t + .10, .50); splash_(t + .14, .30, .9, 22); X.add(splat(.8, 23), t + .30, .24, .6); X.add(boing(90, .4), t + .16, .07); drone((57, 61, 64), Z('n5f', 30) - .3, st('s_boots')[0] + 1.2, .06, .3, .6, 1200)
f = lambda i: A('n5g', i); a, b = st('s_boots'); song(a + .05, S1('n5g') - 2.0, -33.9, 0, lead='bsn', comp='uke', low=.6, gc=.7, tail=.3); X.add(rubbery(.25, 300), f(3) - .05, .05); X.add(drip(900), Z('n5g', 6) + .16, .16, -.3); t = f(9) + .25; X.add(cork(), t - .03, .12, .3); X.add(splat(.5, 25), t, .14, .3); fishy(S1('n5g') - 2.28, .10, 3); X.add(flaps(6), Z('n5g', 13) + .05, .05, .3)
a, b = st('s_hole'); X.add(env(hiss(b - a + .3), .1, .5), a, .10, .1); tag_(Z('n5g', 23) + .06, 300, .10, .5); X.add(rubbery(.5, 140, 12), a + .4, .05)
# lightning
t = T_LIGHTNING; drone((33, 34, 45), st('s_behind')[0], t - .1, .10, 1.5, .06, 420); X.add(thunder(3.0, 726, .60), t - .02, .80); X.add(boom(2.0, 40), t, .70); sting((33, 39, 45, 51, 57, 63), t, 2.4, .34, 1900, .01); M.add(singsaw([(hz(81), 0, .9), (hz(80), .9, .6)], tail=.5), t + .02, .055); X.add(deep_groan(2.2, 48, 34, 31), t + .5, .24, -.3)
a, b = st('s_over')[0], S1('n5i') + .55; drone((33, 40, 45, 46, 51), a, b, .17, 2.0, .06, 1200); [X.add(drum(50 + 2 * i), a + i * .465, .28 + .025 * i) for i in range(int((b - a) / .465))]; X.add(woodcreak(1.1, 80, 420, 51), a + 1.0, .13, .3); X.add(whoosh(2.2), b - 2.2, .34); X.add(deep_groan(3.0, 40, 58, 33), b - 3.0, .24)
X.add(plip(1150, .8), S1('n5j') + .12, .10); X.add(plip(900, .8), S1('n5j') + .62, .07)
# in her lee: the first time the ship's song is kind
a, b = st('s_shelter')[0], CS[6]; song(a + .30, b - .2, -30.4, 0, lead='bowed', comp='pad', major=True, low=.6, gl=1.0, gc=.55, tail=.8)
for i, h in enumerate(HIT):
    if h < b - .4: X.add(filt(np.asarray(hullhit(1.0, 11 + i))[:, 0], 1500), h, .20 if i else .16, -.5)

# ================ night six: step three ================
a, b = st('s_feet'); X.add(shimmer([hz(m) for m in (69, 72, 76, 81, 84)], .22, .9), a + .1, .020); X.add(snoring(.8, 4), a + .25, .030); t = A('n6a', 13); X.add(slosh(1.0, 14), Z('n6a', 14) + .05, .15); X.add(gasp(.35), Z('n6a', 14) + .10, .05); song(a, S1('n6a') + .2, -34.4, 0, lead=None, comp='harp', low=.9, tail=.6)
a, b = st('s_soft'); X.add(rubbery(.7, 120, 3), Z('n6a', 18) + .02, .07, -.3); X.add(hiss(.6), Z('n6a', 24) + .05, .06, .3)
f = lambda i: A('n6a', i); X.add(footpump(f(30) - f(26) - .1, .476), f(26) - .1, .11, -.2); X.add(breath_out(.7), f(32) + .25, .05, -.2); X.add(footpump(f(37) - f(35) - .15, .40, 0, 5), f(35) - .05, .11, -.2); X.add(footpump(S1('n6a') - f(37) + .4, .32, .5, 6), f(37), .11, -.2)
a = st('s_bump')[0]; drone((33, 45, 52), a, 417.4, .060, 1.0, .8, 480)
for i, t in enumerate(BUMPS): X.add(knock(96, .3), t, .50, -.2); X.add(thump(64), t, .55, -.2); X.add(rubbery(.4, 130 + 20 * i, 14 + i), t + .05, .10, .2); X.add(woodcreak(.8, 100, 380, 61 + i), t + .18, .08, -.4)
a, b = st('s_hisrope'); X.add(woodcreak(.9, 130, 460, 71), a + .3, .06, .1); M.add(bowed(hz(45), 3.2), a + .1, .10); tag_(Z('n6c', 10) + .04, 300, .10, .3)
a = st('s_yourrope')[0]; T1, T2 = A('n6c', 18) - .1, A('n6c', 23) - .12; drone((45, 52, 57), a, T2, .085, 1.2, .06, 800); M.add(callname(lead='bowed', e=.40), T1 - 1.55, .075); X.add(cork(), T1 + 1.32, .06)
X.add(whoosh(.18), T2 - .10, .14); X.add(twang(118, .9), T2 + .02, .20); X.add(filt(np.asarray(rainfall(1.1, 77)), 2600), T2, .10); X.add(boom(1.4, 46), S1('n6c') + .50, .32)
a, b = st('s_checks'); f = lambda i: A('n6d', i)
for stp, q in ((1, 6), (2, 8), (4, 9), (5, 10), (6, 11), (7, 12)): t = Z('n6d', q) + .03 if stp in (1, 2) else A('n6d', q) + .02; X.add(tick(1500), t, .08); M.add(reverb(uke(hz(RUN[stp - 1]), .9, stp), 1.0, .3, 5000, .3), t, .13); M.add(mbox(hz(RUN[stp - 1] + 12), 1.0), t, .035)
drone((45, 52, 57, 64), S1('n6d') - .75, S0('n6f') - .20, .070, 1.0, .5, 900)
a, b = S0('n6e') - .02, S1('n6e') + .5; M.add(reverb(mbox(hz(69), 1.2), 1.4, .4, 6000, .4), a + .02, .03); [M.add(reverb(mbox(hz(m), 1.4), 1.4, .4, 6000, .4), t_, .045) for m, t_ in ((76, Z('n6e', 5) + .15), (69, Z('n6e', 5) + .46), (76, S1('n6e') + .20), (69, S1('n6e') + .51))]
# the light goes on, and with it the missing note
t = S0('n6f') - .05; X.add(click(1100), t - .02, .14, -.3); M.add(reverb(epiano(hz(73), 2.6), 1.8, .5, 5000, .5), t - .02, .10); drone((45, 57, 61, 64, 69), t - .05, S0('n6g') + .3, .150, .5, 1.0, 1700); X.add(shimmer([hz(m) for m in (73, 76, 81, 85, 88)], .07, 1.6), S1('n6f') + .10, .040); song(S1('n6f') + .15, S0('n6g') + .4, -31.0, 23, lead='saw', comp='harp', major=True, low=.8, gl=.75, tail=1.2)
a, b = st('s_rule')[0], st('s_jumped')[0]; song(a + .5, b - .15, -32.0, 0, lead='uke', comp='uke', major=True, low=.8, gc=.7, tail=.4); f = lambda i: A('n6g', i); [X.add(mbox(hz(m), .7), Z('n6g', 11) + .06 + i * .13, .055, -.3) for i, m in enumerate((81, 78, 74))]; bad(Z('n6g', 11) + .44, .05, -.3); X.add(whoosh(.25), f(12) - .12, .06, .4); X.add(np.asarray(bubbling(.9, 14, 170, 520, 4)), f(13), .06, .4); [X.add(mbox(hz(m), .7), Z('n6g', 19) + .04 + i * .11, .055, .3) for i, m in enumerate((74, 78, 81))]
a, b = st('s_half'); X.add(slosh(1.6, 17, 1.4), f(26) - .1, .13); good(S1('n6g') + .05, .06)
a, b = st('s_jumped'); X.add(under(np.asarray(slide_whistle(980, 330, 1.2)), 1600), a + .22, .06); X.add(filt(np.asarray(splat(1.2, 5)), 1500), a + 1.55, .34); X.add(whoosh(.2), a - .06, .10); drone((45, 57, 60, 64), a, b, .055, .4, .5, 700)
a, b = st('s_stepup'); [M.add(string(hz(m), 1.2, .5, .993, 3 + i), T_UP - 1.02 + i * .145, .10, -.2) for i, m in enumerate((57, 61, 64, 69, 73, 76, 81))]; X.add(rubbery(.4, 170, 9), T_UP - .62, .08); X.add(knock(190, .2), T_UP + .24, .42); X.add(thump(80), T_UP + .24, .34); drone((45, 57, 61, 64, 69), T_UP + .1, b + .8, .140, .4, .8, 1900); song(BELL[[q[2] for q in BELL].index('up')][0] + 6 * .31, b + .5, -29.0, 29, lead='saw', comp='harp', major=True, low=.8, gl=.5, tail=1.0)
# everything has a reason
a, b = st('s_fridge6'); f = lambda i: A('n6i', i); X.add(mains(b - a), a, .020); X.add(np.asarray(slosh(1.3, 18, 1.5)), a + .15, .12); T1, T2 = f(8) - .35, f(12) + .05; tag_(Z('n6i', 7) + .04, 460, .12); X.add(whoosh(.14), T1 - .02, .08); X.add(knock(150, .22), T1 + .14, .34); X.add(dishes(.35, 5, 4), T1 + .15, .05); X.add(squeak(.24, 520), S1('n6i') + .13, .05); X.add(click(700), S1('n6i') + .12, .18); X.add(mains(.7), S1('n6i') + .2, .03); [M.add(bassoon(hz(m), .2), S1('n6i') + .22 + i * .18, .09) for i, m in enumerate((52, 57))]
a, b = st('s_replay'); f = lambda i: A('n6j', i); T1, T2 = f(6) - .1, f(14) - .15; d_ = T1 - a - .8; X.add(filt(white(d_), [60, 330], 'band') * adsr(d_, d_ * .7, .06) * (.6 + .4 * np.sin(2 * np.pi * 3.2 * T(d_) ** 1.4)), a + .85, .28, .2); X.add(woodcreak(.8, seed=81), a + .3, .06); X.add(slide_whistle(1150, 380, T2 - T1 - .05), T1 + .02, .035); bang(T2, .75); X.add(filling(1.3, 420, 700, 8), T2 + .30, .11, .2); tag_(a + .15, 420, .10, -.6)
a, b = st('s_finger'); [X.add(drip(q), t_, .10, p) for q, t_, p in ((1150, a + 1.22, -.4), (980, Z('n6k', 10) + .10, .1), (1300, 474.95, .4))]; X.add(np.asarray(slosh(1.0, 19)), a + .1, .06)
a, b = st('s_salty'); f = lambda i: A('n6k', i); good(Z('n6k', 13) + .04, .07); X.add(whoosh(.25), f(14) - .12, .06); [X.add(drip(1000 + 90 * (i % 3)), f(15) + .1 + i * .42, .040, .4) for i in range(4)]; tag_(S1('n6k') + .02, 520, .12, .3); song(a + .4, b - .1, -34.8, 0, lead=None, comp='uke', major=True, low=.8, tail=.5)
a, b = st('s_dry')[0], st('s_radio6')[0]; drone((45, 52, 57, 61, 64), a + .1, b - .15, .100, 1.0, .5, 1300); M.add(reverb(bowed(hz(57), 1.8), 1.8, .5, 2600, .4), S1('n6l') + .10, .055); tag_(A('n6l', 4) + .02, 440, .09, -.5); M.add(callname(lead='mbox', major=True, tail=.6), S1('n6m') - .28, .045)
# channel sixteen
a = st('s_radio6')[0]; X.add(squelch(.12), S0('g2') - .20, .15, .4); X.add(env(radioair(S1('r1') + .35 - S0('g2') + .08), .02, .02), S0('g2') - .08, .026, .4); X.add(squelch(.16, 2), S1('r1') + .27, .16, .4); X.add(beeper(.09, 1180), S1('r1') + .10, .020, .4); drone((45, 52, 57), a + .1, S0('n6n') + .3, .040, 1.0, .6, 500)
a, b = st('s_threetimes'); f = lambda i: A('n6n', i); tag_(a + .12, 420, .09, -.5); tag_(a + .37, 500, .09, .5); good(Z('n6n', 2) + .08, .05); [(X.add(pop(420 + 60 * i), S1('n6n') - 5.62 + i * .16, .10), bell_((64, 69, 73)[i], S1('n6n') - 5.62 + i * .16, .035)) for i in range(3)]; song(Z('n6n', 2) + .35, st('s_harbor')[1] - .1, -32.7, 0, lead='reed', comp='uke', major=True, low=.8, gl=.55, gc=.8, tail=.5)
a, b = st('s_harbor'); pen(a + .2, .3, .05); tag_(f(22) - .06, 340, .08, .3); X.add(squelch(.10, 4), S1('n6n') + .04, .11)
a, b = st('s_this'); X.add(click(1300), a + .32, .20); X.add(squelch(.09, 6), S0('n6o') + 3.72, .09); drone((45, 57, 61, 64), a + .3, b + .1, .085, 1.5, .8, 1300); t = S1('n6o') + .06; M.add(callname(lead='reed', major=True, tail=.5), t, .13); M.add(callname(shift=0, major=True, tail=.5), t, .035)

# ================ the morning ================
a, b = st('s_sun')[0], S1('r2') + .55; k1 = song(a + .08, b, -28.6, 0, lead='reed', comp='uke', major=True, low=1.0, kick=.10, tail=.5); [X.add(reverb(mbox(hz(RUN[i] + 12), 1.1), 1.2, .4, 6000, .35), A('n7a', 6) - .35 + i * .09, .040, -.6 + .12 * i) for i in range(6)]
f = lambda i: A('n7a', i); X.add(knock(170, .25), Z('n7a', 23) + .06, .26); X.add(knock(170, .25), Z('n7a', 23) + .20, .20); X.add(chomp(), S1('n7a') + .10, .22); X.add(chomp(), S1('n7a') + .62, .14); tag_(S1('n7a') + .02, 560, .10, .4)
a, b = st('s_captain')[0], st('s_nothanks')[1]; X.add(env(motor(b - a, 34, 34, .4), .4, .6), a, .045, .4); X.add(chomp(), S0('n7b') + .72, .10); M.add(strum([hz(m) for m in (57, 61, 64, 69)], 1.2), S1('n7b') + .10, .11); [X.add(knock(q, .1), S1('n7b') + .42 + i * .12, .13) for i, q in enumerate((420, 330))]
a, b = st('s_tow')[0], BELL[[q[2] for q in BELL].index('tow')][0] - .10; song(a + .10, b - 2.2, -26.4, 48, lead='duet', comp='uke', major=True, low=1.1, gc=1.1, kick=.14, tail=1.0); song(b - 2.17, b + 4.6, -33.9, 60, lead=None, comp='harp', major=True, low=.6, tail=1.2); [X.add(pop(420 + 70 * i), A('n7c', 8) + (.02, .24, .48)[i], .10, (-.4, .1, -.7)[i]) for i in range(3)]; fishy(S1('n7c') - 6.55, .07, 2)
f = lambda i: A('n7c', i); on1, off1 = f(26) - .05, f(28) - .05; [(X.add(click(1100), t, .12, -.2), drone((57, 61, 64, 69, 73), t, u_, .085, .12, .10, 1500)) for t, u_ in ((on1, off1), (off1 + .85, st('s_month')[0] + .3))]; X.add(click(700), off1, .10, -.2)
a, b = st('s_month')[0], st('s_unless')[0]; song(a + .1, S0('n7d') + 6.2, -33.1, 0, lead='bsn', comp='uke', low=.6, gc=.7, tail=.4); [X.add(click(1300), A('n7d', 11) + i * .23, .05, -.6 + .09 * i) for i in range(13)]; tag_(Z('n7d', 2) + .02, 460, .10, .1); t = A('n7d', 26) - .30; [M.add(reverb(uke(hz(RUN[i]), .9, i + 2), 1.0, .3, 5000, .3), t + i * .20 + .30, .24, -.5 + .2 * i) for i in range(6)]; drone((45, 52, 57), t, b + .2, .050, 1.0, .5, 700)
# unless
a, b = st('s_unless')[0], st('s_left7')[0]; drone((33, 45, 52, 57), a, b - .1, .090, 1.0, .5, 600); M.add(callname(e=.31, major=True, tail=1.4), S1('n7d2') + .10, .060); X.add(shimmer([hz(m) for m in (69, 73, 76, 81)], .06, 1.2), a + .3, .022)
a, b = st('s_left7'); X.add(rub(.35, 300, 1900), a + .25, .07); X.add(rubbery(.3, 200, 5), a + .55, .05); M.add(bowed(hz(45), 1.9), a + .1, .07)
# the bell says her name once more, and the song goes on from there: he and she together
t = BELL[[q[2] for q in BELL].index('end')][0]; drone((45, 52, 57, 61), S1('n7f') - .05, t + 2.4, .075, .6, 1.0, 1300); M.add(barca(29, 48, lead='duet', comp='uke', major=True, low=1.0, gc=1.0, kick=.08, tail=1.6), t + 6 * .31, .46); X.add(plip(1150, .9), T_WINK, .09, -.1); tl = t + 19 * .31; M.add(pad([hz(m) for m in (45, 57, 61, 64, 69)], TOT - tl, .10, 1.2, 1700, .004), tl, .24); X.add(shimmer([hz(m) for m in (73, 76, 81, 85, 88)], .08, 1.6), tl + .10, .035); X.add(shipbell(880.0, 3.0, .2), tl + .62, .07, -.1)

# words that need more air than their neighbours
for t0, t1, g in ((A('n5i', 11), Z('n5i', 11), .22), (A('n6i', 12), Z('n6i', 12), .4), (A('n2f', 4), Z('n2f', 4), .30)):
    i, j = int((t0 - .08) * SR), int((t1 + .20) * SR); u = np.arange(j - i) / SR; e = 1 - (1 - g) * np.clip(u / .08, 0, 1) * np.clip((t1 + .20 - t0 + .08 - u) / .20, 0, 1); [m.b.__setitem__(slice(i, j), m.b[i:j] * e[:, None].astype(np.float32)) for m in (M, X, B)]
# nothing: for two seconds there is only a very quiet sea, then "And nothing happens."
i, j = int((S1('n5i') + .56) * SR), int((S0('n5k') - .30) * SR); u = np.arange(j - i) / SR; e = (1 - .93 * np.clip(u / .12, 0, 1) * np.clip((len(u) / SR - u) / .5, 0, 1))[:, None].astype(np.float32); [m.b.__setitem__(slice(i, j), m.b[i:j] * e) for m in (M, B)]
# fade the very end
k = int(1.2 * SR); r_ = np.linspace(1, 0, k)[:, None].astype(np.float32); [m.b.__setitem__(slice(n - k, n), m.b[n - k:n] * r_) for m in (M, X, B)]
if __name__ == '__main__':
    import sys
    if 'levels' in sys.argv: shot_levels(E, V, M, X, B, .80, 1.0)
    mixdown_long(E, 'L3', V, M, X, B, music=.80)
