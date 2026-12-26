from sound_more import *
import epx1 as E
# Extra 1. The music walks: a double bass plays one note for every step of the shadow (0.604 s, the same clock as its legs), with wet glass over it like ice that sings. When the shadow stops, the bass stops. In the morning the same steps are a cheerful pluck in major; when the lantern is mentioned the glass comes back, and the last thing one hears is the switch.
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, setup, title, q1, a1, mid, q2, a2, boom_, dawn, ask, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V)
STEP = np.pi / 5.2; ON = STEP / 2      # a foot comes down at ON + STEP * i
BASS = (82.4, 98.0, 123.5, 116.5, 82.4, 98.0, 92.5, 87.3); TOP = (493.9, None, 659.3, 622.3, None, 493.9, None, 466.2)
MAJ = (82.4, 103.8, 123.5, 110.0, 82.4, 103.8, 123.5, 164.8); MT = (493.9, 659.3, 830.6, 740.0, 659.3, None, 554.4, 493.9)
def beats(a, b): i = int(np.ceil((a - ON) / STEP - 1e-6)); return [(j, ON + STEP * j) for j in range(max(0, i), i + 200) if a - 1e-6 <= ON + STEP * j < b]
def _f(): x = np.zeros(int(.24 * SR)); c, h = filt(crunch(.16), 1500) * .9, thump(64) * .5; x[:len(c)] += c; x[:len(h)] += h; return x
def walk(a, b, g=1.0, top=1.0, feet=0.0, half=False):
    for j, t in beats(a, b):
        M.add(upright(BASS[j % 8], .55), t, .52 * g, -.05)
        if TOP[j % 8] and top: M.add(reverb(glass(TOP[j % 8], 1.4), 1.6, .5, 6000, .35, 4), t + STEP / 2, .15 * g * top, .25)
        if half: M.add(upright(BASS[j % 8] * 2, .3), t + STEP / 2, .20 * g, -.05)
        if feet: X.add(_f(), t, .40 * feet, .2)
def glad(a, b, g=1.0): [(M.add(pluck(MAJ[j % 8] * 2, .5, 2300), t, .34 * g, -.1), M.add(mbox(MT[j % 8] * 2, 1.0), t + STEP / 2, .10 * g, .25) if MT[j % 8] else None) for j, t in beats(a, b)]
def hold(a, b, notes, g=.15, c=600): M.add(pad(notes, b - a, .35, .35, c), a, g)
def cross(t, g=.2): X.add(buzz(), t, g); X.add(stamp_(), t, g * 1.2)
def wind(d, lo, hi, seed): r = np.random.default_rng(seed); k = int(d * SR); e = np.interp(np.arange(k), np.linspace(0, k, int(d * 1.6) + 2), r.uniform(.45, 1, int(d * 1.6) + 2)); return filt(r.normal(0, 1, k), [lo, hi], 'band') * e
# ---- the storm: outside it is all there is, inside it presses on the canvas ----
OUT = dict(s_far=1, s_mile=.8, s_title=.8, s_flap=1.1, s_lost=1.3, s_shelter=1.0); INN = {k: .9 for k in ('s_pass', 's_lamp', 's_signal', 's_choice1', 's_mid', 's_round', 's_hello', 's_stops', 's_socks', 's_choice2', 's_boom', 's_next')}; INN.update(s_heat=.2, s_ice=.25)
W_ = np.stack([wind(TOT + .1, 260, 1500, 3)[:n], wind(TOT + .1, 260, 1500, 8)[:n]], 1); U_ = np.stack([wind(TOT + .1, 90, 420, 5)[:n], wind(TOT + .1, 90, 420, 6)[:n]], 1)
B.b += W_ * by_shot(E, OUT)[:, None] * .075 + U_ * by_shot(E, INN)[:, None] * .13 + W_ * by_shot(E, dict(s_ride=.18, s_tell=.18, s_ask=.18))[:, None] * .05
hiss_ = filt(np.random.default_rng(2).normal(0, 1, n), [2200, 6500], 'band') * (.7 + .3 * np.sin(2 * np.pi * 9.3 * np.arange(n) / SR)); B.b += (hiss_ * by_shot(E, {**{k: .5 for k in INN if k not in ('s_ice', 's_heat')}, 's_lamp': 1, 's_inlamp': 1.2, 's_why': .5, 's_here': .9}))[:, None] * .010      # the lantern
def flap_(t, g=.12): X.add(under(flutter(.45, 11), 1300), t, g)
# ---- it walks past ----
a, b = at('s_pass'); X.add(boom(1.4, 46), a + .0, .30); walk(a, b, 1.15, 1.0, .9); hold(0, b, (82.4, 123.5, 164.8), .16)
a, b = at('s_lamp'); X.add(rub(.18, 300, 2200), a + .02, .14); X.add(click(1500), a + .30, .20); cross(hook.at(9) - .04, .24); hold(a, b, (82.4, 116.5, 164.8), .20); M.add(reverb(glass(622.3, 1.6), 1.6, .5, 6000, .35, 4), a + .5, .16)
a, b = at('s_far'); X.add(whoosh(.5), a - .1, .22); walk(a, at('s_flap')[0] - .1, .85, .9); X.add(ice(2.0, 2100), a + .5, .06, .4)
a, b = at('s_signal'); X.add(pop(700), a + .04, .14); cross(setup.at(6) - .05, .17)
a, b = at('s_mile'); X.add(paper(.2) if 'paper' in globals() else rub(.2), a, .12); [X.add(tick(1500), setup.at(8) + .12 * i, .08, -.1) for i in range(5)]; X.add(pop(420), setup.at(9) - .04, .18); X.add(groan_ice(1.6, 140, 70, 3), setup.at(15) - .1, .10, -.3)
a, b = at('s_title'); X.add(boom(1.6, 50), a + .04, .42); [X.add(drum(70 + 10 * i, .4), a + .04 + .16 * i, .26) for i in range(3)]; X.add(crunch(.16), a + .9, .10); X.add(crunch(.16), a + 1.4, .10)
a, b = at('s_flap'); X.add(zipper(.45), a + .02, .20); flap_(a + .5, .20); hold(a, b, (92.5, 138.6, 185.0), .16); X.add(pop(380), q1.at(5) - .05, .14)
def quiz(k, l, r, t1):
    a, b = at(k); t0 = l.at(9 if k == 's_choice1' else 5) - .06; X.add(pop(480), a + .02, .20, -.3); X.add(pop(600), a + .36, .20, .3); e = r.t0 - .04; s = l.t1 + .02; [X.add(tick(1500 + 150 * i), s + (e - s) * i / 3, .22) for i in range(3)]; [M.add(upright(f, .4), s + (e - s) * i / 6, .30) for i, f in enumerate((82.4, 87.3, 92.5, 98.0, 103.8, 110.0))]
    X.add(ding(1318.5), r.t0 - .02, .16)
walk(q1.at(9) - .06, q1.t1, .6, .6); quiz('s_choice1', q1, a1, None)
a, b = at('s_lost'); X.add(whoosh(.45), a - .06, .20); [X.add(step(), a + .12 + .29 * i, .24 * (1 - .06 * i), .5 * np.sin(i * 1.3)) for i in range(8)]; [M.add(reverb(glass(f, 1.0), 1.4, .5, 5000, .4, 4), a + .1 + .30 * i, .11, .6 * (-1) ** i) for i, f in enumerate((659.3, 622.3, 587.3, 554.4, 523.3, 493.9, 466.2, 440.0))]; cross(a1.at(7) - .05, .14)
a, b = at('s_shelter'); hold(a, b + .1, (82.4, 123.5, 196.0), .20, 700); flap_(a + .2, .14); flap_(a + 1.3, .12); [M.add(reverb(glass(f, 1.6), 1.6, .5, 6000, .35, 4), a + .15 + STEP * i, .13) for i, f in enumerate((493.9, 587.3, 784.0))]
# ---- midnight ----
a, b = at('s_mid'); X.add(bell(164.8, 2.4), a + .04, .16); s2 = mid.at(16) - .02; walk(a + .1, at('s_hello')[0], 1.0, .7, .8, False); walk(at('s_round')[0], at('s_hello')[0], .0, 0, .9)
a, b = at('s_hello'); X.add(whoosh(.2), a - .04, .16); X.add(boom(.8, 60), mid.at(14) - .04, .22)
a, b = at('s_stops'); walk(a, s2, 1.0, 0, 1.0); X.add(heartbeat(1.1), s2 + .28, .55); X.add(heartbeat(1.1), s2 + .86, .45)
B.b[int((s2 - .02) * SR):int((b - .02) * SR)] *= .25
# ---- the socks ----
a, b = at('s_socks'); [X.add(drip(700 + 120 * i), a + .1 + .21 * i, .10, .4 * (-1) ** i) for i in range(10)]; [X.add(reverb(squeak(.16, 420 + 50 * i), .4, .2, 3000, .2, 3), q2.at(4) - .06 + .24 * i, .06) for i in range(2)]; X.add(splashing(.35, .4), q2.at(4) - .05, .16); walk(a, q2.t1, .75, .8); quiz('s_choice2', q2, a2, None)
a, b = at('s_heat'); X.add(whoosh(.4), a - .04, .18); X.add(hiss(b - a - .4), a + .1, .05); [M.add(pluck(f, .5, 1500), a + .1 + .28 * i, .26) for i, f in enumerate((329.6, 293.7, 261.6, 246.9, 220.0, 196.0))]; X.add(pop(500), a2.t1 + .02, .16); X.add(ding(1568), a2.t1 + .04, .13)
# ---- boom ----
a, b = at('s_boom'); q = boom_.words[0][2] + .10; hold(a, q, (82.4, 87.3), .14); X.add(boom(2.6, 40), q, 1.0); X.add(crackle_ice(.6, 4, 1.3), q, .55); X.add(ice(2.2, 2600), q + .05, .30, .5); X.add(ice(2.0, 1900), q + .22, .22, -.6); X.add(groan_ice(1.6, 120, 48, 2), q + .1, .30)
a, b = at('s_ice'); X.add(pop(420), a + .02, .14); X.add(groan_ice(1.0, 70, 150, 4), boom_.at(5) - .1, .20, -.2); X.add(groan_ice(1.0, 160, 72, 5), boom_.at(7) - .05, .20, .2); walk(a + .2, b, .55, .8); X.add(pop(460), boom_.at(5) - .06, .14); X.add(pop(380), boom_.at(7) - .04, .14); X.add(bubbling(.7, 8), b - .9, .07, .5)
a, b = at('s_next'); hold(a, b, (77.8, 82.4, 116.5), .22, 520); [X.add(heartbeat(1.0 + .04 * i), a + .1 + .56 * i, .42) for i in range(5) if a + .1 + .56 * i < b - .3]; X.add(creak(.9, 120, 190), boom_.at(14) - .05, .10, .3); [X.add(rub(.10, 900, 4200), boom_.at(17) + .11 * i, .09, -.2) for i in range(3)]; M.add(reverb(glass(622.3, 1.6), 1.6, .5, 6000, .4, 4), boom_.at(17) - .05, .22); M.add(glass(659.3, 1.6), boom_.at(17) - .05, .16)
# ---- morning ----
a, b = at('s_ride'); hold(a - .05, at('s_ask')[0], (164.8, 207.7, 246.9, 329.6), .13, 1100); X.add(ding(1318.5), a, .08); wd = b - a; r_ = motor(wd, 74, 46, .5) * np.linspace(.4, 1, int(wd * SR))[:int(wd * SR)] * adsr(wd, .1, .5); X.add(r_, a, .16, -.3); X.add(scrape_snow(.5), a + 1.9, .14, -.2); glad(a, at('s_ask')[0], .9); X.add(bird(3300, 2), a + 1.1, .05, .6)
a, b = at('s_tell'); X.add(bird(3000, 4), a + .4, .05, -.6); [X.add(tick(1300), dawn.at(9) - .1 + .1 * i, .06) for i in range(9)]
a, b = at('s_ask'); X.add(rub(.12), a, .10); hold(a, at('s_why')[0], (82.4, 123.5, 185.0), .13, 700); M.add(reverb(glass(493.9, 1.6), 1.6, .5, 6000, .35, 4), ask.at(2) - .1, .16); M.add(reverb(glass(622.3, 1.6), 1.6, .5, 6000, .35, 4), ask.t1 + .02, .22)
# ---- in here ----
a, b = at('s_inlamp'); X.add(boom(1.4, 48), a + .02, .34); X.add(squeaky(.22, 900, 3), a + .5, .03); X.add(squeaky(.20, 820, 4), a + 1.1, .03)
walk(a, at('s_here')[0], .9, 1.0)
a, b = at('s_why'); X.add(rub(.2), a, .10); X.add(pop(520), a + .05, .16, -.3); cross(end.at(12) - .06, .16)
a, b = at('s_here'); off = TOT - .36; hold(a, off, (77.8, 82.4, 116.5, 164.8), .24, 560); walk(a, end.at(21), 1.0, 1.0, .0); [X.add(heartbeat(1.0 + .05 * i), end.t1 + .05 + .45 * i, .42) for i in range(2)]; X.add(rub(.35, 260, 1900), end.t1 + .02, .16, .4); X.add(rub(.25, 260, 1900), end.t1 + .48, .14, .3); X.add(lampclick(5, False), off - .07, .85)
for q in (M, B): q.b[int(off * SR):] *= .0
clear_words(E, V, M, X, B, more={'hook': 10, 'end': 10, 'boom': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'epx1', V, M, X, B)
