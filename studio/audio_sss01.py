"""Sound for Don't Wave Back. Almost nothing: a dark room, wind outside, one electric hum that belongs to the yellow window, and a clock that stops when it should not."""
from sound_more import *
import sound, sss01 as E
from sss01 import A, S0, S1
sound.ROOM['narrator'] = (.30, .05, 6800, .05); TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); put_voices(E, V); T0 = E.STARTS
r = np.random.default_rng(7); env = lambda pts: np.interp(np.arange(n) / SR, [p[0] for p in pts], [p[1] for p in pts])
OFF = A('h10', 'goes') - .12; ON = A('h2', 'light') - .02; WAVE = T0[12] + .1; KNOCK = A('h11', 'isnt') + 1.35
# wind behind glass
q = np.interp(np.arange(n), np.linspace(0, n, 34), r.uniform(.3, 1, 34)); w = filt(filt(r.normal(0, 1, n), [110, 520], 'band'), 420) * q * env([(0, 1), (T0[5] - .1, 1), (T0[5], 1.9), (T0[6] - .1, 1.9), (T0[6], .9), (OFF, .9), (OFF + .3, .35), (KNOCK, .15), (KNOCK + .1, 0), (TOT, 0)])
B.add(w, 0, .30, -.2); B.add(np.roll(w, SR // 7), 0, .22, .4)
# the hum of the window: it is there whenever the light is
def hum(a, b, g): d = b - a; t = T(d); B.add(filt(sum(k_ * np.sin(2 * np.pi * 60 * h * t + h) for h, k_ in ((1, .5), (2, 1), (3, .5), (4, .6), (6, .3))), 1500) * adsr(d, .05, .05) * (1 + .15 * np.sin(2 * np.pi * 7.3 * t)), a, g)
hum(ON + .42, T0[4], .020); hum(T0[4], T0[5], .010); hum(T0[6], T0[7], .020); hum(T0[7], T0[9], .034); hum(T0[9], T0[10], .012); hum(T0[10], OFF, .022)
# low dread: a fifth that leans, and grows
def dread(a, b, root, g, up=0): d = b - a; t = T(d); f = root * (1 + up * (t / d) ** 2); ph = 2 * np.pi * np.cumsum(f) / SR; x = np.sin(ph) + .6 * np.sin(1.498 * ph + .3 * np.sin(2 * np.pi * .23 * t)) + .35 * np.sin(2.012 * ph) + .18 * np.sin(3.03 * ph); M.add(reverb(filt(x, 700) * adsr(d, min(2, d * .4), min(1.2, d * .3)), 1.8, .6, 1200, .4), a, g)
dread(0, T0[5] + .3, 49, .085); dread(T0[6], T0[7] + .5, 46, .10, .03); dread(T0[7], T0[9], 46, .12, .10); dread(T0[11], KNOCK - .6, 41, .15, .16)
def glassy(t, f, d, g, pan=0): x = sum(np.sin(2 * np.pi * f * m * T(d) + m) / m ** 1.4 for m in (1, 2.71, 5.2)) * adsr(d, d * .45, d * .4); M.add(reverb(x, 2.2, .8, 5000, .6), t, g, pan)      # a wet finger on a glass
glassy(T0[3] + .3, 587, 2.6, .020, .3); glassy(A('h3', 'they') - .4, 622, 2.8, .026, -.3); glassy(T0[8] + .5, 554, 3.0, .034, .3); glassy(T0[8] + .7, 587, 2.8, .030, -.3); glassy(WAVE + .5, 659, 3.4, .030, .4); glassy(WAVE + .8, 698, 3.2, .030, -.4)
# a clock in her room: every second, until it does not
t = .5
while t < T0[12] - .2:
    if not (T0[5] <= t < T0[6] or T0[7] <= t < T0[9]): X.add(reverb(tick(1150 if int(round(t - .5)) % 2 else 980), .5, .1, 3500, .2), t, .050, .5)
    t += 1.0
# the switch, the starter of an old bulb
for a, g in ((ON, .30), (ON + .16, .16), (ON + .42, .26)): X.add(under(clunk(520, .25), 2600), a, g * .7); X.add(click(1900), a, g * .5)
X.add(under(clunk(420, .3), 2200), OFF, .30); X.add(click(1500), OFF, .22); X.add(under(boom(1.6, 38), 160), OFF + .05, .34)
# small things
X.add(rub(.5, 300, 2600), T0[4] + .15, .07); [X.add(woodcreak(.7, seed=s_), a, g, p) for s_, a, g, p in ((31, T0[4] + 1.0, .10, -.6), (9, T0[9] + .85, .16, -.6), (12, T0[11] + 1.6, .12, .6), (5, WAVE + .15, .20, .5))]
a = T0[5]; X.add(woodcreak(.9, seed=40), a + .8, .07, .4); X.add(woodcreak(.8, seed=41), a + 2.4, .06, .4); [X.add(under(clank(640, .5), 1800), a + q_, .035, .5) for q_ in (1.3, 2.9)]
X.add(rub(.35, 400, 3000), T0[7] - .05, .13); [X.add(tick(1700 + 60 * i), T0[7] + .25 + .06 * i, .07) for i in range(10)]; [X.add(rub(.30, 260, 1500), A('h7', 'my', k) - .25, .06) for k in (1, 2)]; X.add(rub(.35, 260, 1500), A('h7', 'me') - .3, .06)
# her heart, from the moment she sees it
hb = lambda t, g: X.add(under(heart(), 200), t, g); t = T0[8] + 1.2; g = .16
while t < KNOCK - 1.0:
    if not S0('h9') - .05 < t < S1('h9'): hb(t, min(.30, g))
    g += .016; t += .92 if t < T0[11] else .74
# breath that is not hers, very close, once
d = 1.5; b_ = filt(white(d), [260, 1700], 'band') * np.sin(np.pi * T(d) / d) ** 2; X.add(b_, A('h11', 'it') - 1.02 if False else S1('h9') + .10, .05, -.5); d = 1.0; X.add(filt(white(d), [240, 1500], 'band') * np.sin(np.pi * T(d) / d) ** 2, A('h11', 'waving') + .60, .085, .6)
# black. three knuckles on the glass
for i, q_ in enumerate((0, .44, .88)): y = under(knock(150, .22), 1500) * 1.2 + np.pad(filt(white(.05), [500, 1900], 'band') * decay(.05, .008), (0, int(.22 * SR) - int(.05 * SR))) * .9; X.add(reverb(y, .5, .12, 2200, .18), KNOCK + .55 + q_, .62 + .06 * i)
clear_words(E, V, M, X, B, want=9, music=.52); mixdown(E, 'sss01', V, M, X, B, music=.52)
