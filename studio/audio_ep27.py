from sound_bin import *
from sound_raft import rubbery
import ep27 as E
# A machine runs from the first picture on, so that one hears it when it stops: at second 19 everything stops with it. From then on there is only wind, a voice in a steel room, and four notes that come after every sentence of that voice, always the same four, always the same way. Somebody who only repeats what he has heard has music that does the same.
# He goes with wing beats, not with steps. That is the clue.
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); e8 = .19
L = E.L; hook, call, crust, fast, title, v1, who, v2, arms, ask, v3, name, v4, three, v5, gone, sun, c1, c1b, n1, c2, v6, c3, n2, c4, n3, end = [L[k] for k, _, _ in E.PLAN]
ROOM['voice'] = (2.0, .46, 4200, .30); ROOM['chief'] = (1.2, .30, 4600, .13); GAIN['voice'] = .98; GAIN['chief'] = 1.0
EFFECT['voice'] = lambda x: x + .10 * reson(x, 318, 40)
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]
D2, A2, C3, D3, Eb3, E3, F3, Fs3, G3, A3, Bb3, C4, D4, E4, F4, Fs4, A4, D5, F5, Fs5, A5 = 73.42, 110.0, 130.81, 146.83, 155.56, 164.81, 174.61, 185.0, 196.0, 220.0, 233.08, 261.63, 293.66, 329.63, 349.23, 369.99, 440.0, 587.33, 698.46, 739.99, 880.0
def pad_(a, b, notes, g=.17, cut=700, at_=.3, r=.35, det=.005): M.add(pad(notes, b - a, at_, r, cut, det), a, g)
def pz(t, f, g=.40, d=.5): M.add(upright(f, d), t, g, -.05)
def ep_(t, notes, g=.16, d=2.0, gap=.014): [M.add(epiano(f, d), t + gap * i, g, .1 * (-1) ** i) for i, f in enumerate(notes)]
def tune(a, b, g=.5, k0=0, **k):      # the tune, cut off exactly at b
    m = int(round((b - a) / e8)); y = corntune(k0, k0 + max(1, m), e8, **k); j = int((b - a + .05) * SR); y = y[:j].copy(); f = min(j, int(.05 * SR)); y[-f:] *= np.linspace(1, 0, f)[:, None]; M.add(y, a, g)
def again(l, g=.30, late=.04, voice='twangy'): M.add(saysagain(.155, voice), l.t1 + late, g)
OFF = fast.at(17) + .02      # the second before
# ---- the machine, the corn, the wind ----
mo = motor(OFF, 38, 38, .7); lv = by_shot(E, dict(s_solid=.62, s_dont=.55, s_iowa=.22, s_stuck=.26, s_motor=1.25, s_kick=.42, s_crack=.55, s_hole=.70, s_four=.75, s_twenty=.85, s_out=1.45)); k = int(OFF * SR); B.b[:len(mo)] += (mo * lv[:len(mo)])[:, None] * .20
sq = np.zeros(k); t = .13
while t < OFF - .1: y = squeaky(.10, 760, 4); i = int(t * SR); m = min(len(y), k - i); sq[i:i + m] += y[:m]; t += .515      # one turn of the screw
X.b[:k] += (sq * by_shot(E, dict(s_motor=1.0, s_out=1.0, s_solid=.45, s_dont=.3))[:k])[:, None] * .045
fl = cornflow(OFF + .30, 620, 5); q = by_shot(E, dict(s_solid=.20, s_dont=.34, s_stuck=.0, s_motor=.34, s_crack=.50, s_hole=.42, s_four=1.15, s_twenty=1.0, s_out=.45)); m = min(len(fl), n); X.b[:m] += (fl[:m] * q[:m] * np.clip((OFF + .30 - np.arange(m) / SR) / .32, 0, 1))[:, None] * .62
w = doorwind(TOT, 11); w = (w if w.ndim == 2 else np.stack([w, w], 1))[:n]; w = w / (np.abs(w).max() + 1e-9); q = by_shot(E, dict(s_iowa=.55, s_stuck=.4, s_farm=1.0, s_title=.75, s_stop=.45, s_who=.9, s_cross=.9, s_do=.25, s_air=.15, s_tight=.15, s_ask=.45, s_way=.95, s_name=.5, s_same=1.0, s_huh=.6, s_friend=.55, s_still=1.15, s_gone=1.2, s_sun=.3, s_rise=.2, s_shape=.3, s_lit=.25, s_that=.2, s_came=.35, s_winter=1.0, s_guy=.2)); B.b[:len(w)] += w * q[:len(w), None] * .24
[X.add(chirps(k_, f), t_, g_, p) for t_, k_, f, g_, p in ((sun.t0 + .2, 1, 3620, .08, -.5), (sun.at(1) + .1, 4, 3300, .08, .5), (c1b.t1, 2, 3800, .06, -.2), (n1.at(4), 5, 3500, .05, .6), (c3.t0 - .1, 3, 3620, .07, -.4), (c3.at(8), 6, 3400, .07, .5), (n3.t1 - .1, 1, 3700, .06, -.2))]
# ---- he walks on it ----
[X.add(under(crunch(.17), 2600), .02 + .349 * i, .30, -.1 + .05 * i) for i in range(4)]; X.add(under(crustcrack(.5, 3), 3000), .0, .30); [pz(.02 + .349 * i, f, .5) for i, f in enumerate((D2, A2, D2, F3 / 2))]; pad_(0, at('s_dont')[1], (D2, A2, D3), .20, 360, .05, .2)
a, b = at('s_dont'); q = hook.at(6); X.add(under(crunch(.17), 2600), q - .02, .40); X.add(under(crustcrack(.8, 5), 2600), q + .16, .40); pz(a + .05, D2 * 1.0595, .55); pz(q, Eb3 / 2, .55); X.add(woodcreak(.6, 95, 60, 12, .3, 7), a + .2, .10)
# ---- a farm where everything is fine ----
a, b = at('s_iowa'); K = at('s_kick')[0]; tune(a + .04, call.at(18) + .20, .56, 0, lead='whistle'); [X.add(clank(520 + 40 * (i % 2), .16), a + .15 + .31 * i, .045, -.2) for i in range(7)]
a, b = at('s_stuck'); y = cornflow(.42, 500, 8); X.add(y * np.linspace(1, .1, len(y)), a - .04, .55); q = call.at(7) - .02; X.add(clink(2600, 4), q, .16, .1); X.add(knock(900, .06), q, .16); X.add(boing(300, .3), q + .03, .05)
a, b = at('s_kick'); q = call.at(18) + .22; X.add(under(whoosh(.30), 1800), q - .30, .24); X.add(stamp_(), q - .01, .38); X.add(crustcrack(1.0, 2), q, .62); pz(q, D2, .6); pz(call.at(20) + .1, D3, .3, .3); X.add(woodcreak(.9, 90, 52, 31, .3, 8), q + .45, .12)
# ---- that is not solid ----
a, b = at('s_crack'); [X.add(under(crustcrack(.35, 9 + i), 2400), a + .10 + .27 * i, .22 + .05 * i, (-.4, .4, 0)[i]) for i in range(3)]; pad_(a, crust.at(8), (D2, D2 * 1.06, A2), .24, 330, .3, .06, .010); pz(crust.at(0), D2, .5); pz(crust.at(2), D2 * 1.06, .5)
a, b = at('s_hole'); q = crust.at(8) + .02; X.add(pop(560), crust.at(5) - .06, .13); X.add(gasp(.30, 1, .10), q - .16, .16); X.add(blow(.9, 4, 50, 1300, .16), q, .75); X.add(carcrash(.9, 14, .0, .6), q, .30); X.add(boom(1.6, 38), q, .62); X.add(cornburst(1.2, 6, 900), q + .02, .80); X.add(slide_whistle(1150, 260, .50), q + .06, .055)
# ---- four, twenty, nineteen ----
a, b = at('s_four'); s0 = (fast.at(6) + .16 - a - .06) / 4
for i in range(4): q = a + .06 + s0 * i; X.add(rim(), q, .50 + .06 * i); X.add(thump(80 + 6 * i), q, .34); pz(q, D2 * (1, 1.0595, 1.1225, 1.189)[i], .6, .4)
X.add(under(thump(52), 300), a, .4)
a, b = at('s_twenty'); s1 = (fast.at(12) + .10 - a) / 15
for i in range(15): q = a + s1 * i; X.add(rim(), q, .26 + .02 * i); (pz(q, D2 * 1.26 * 2 ** (i / 24), .44, .25) if i % 2 == 0 else None)
pad_(a, b, (D3, D3 * 1.06, A3, A3 * 1.06), .15, 1300, .9, .05, .010); X.add(rim(), a + s1 * 14.2, .6)
a, b = at('s_out'); pad_(a, OFF, (D2, A2, Eb3), .22, 480, .1, .03, .012); X.add(power_down(.85, 92, 2), OFF - .02, .85); X.add(clunk(150, .9), OFF - .01, .42); X.add(squeaky(.55, 520, 9) * np.linspace(1, .2, len(squeaky(.55, 520, 9))), OFF + .10, .040)
a, b = at('s_farm'); [(X.add(lampclick(5 + i, False), a + q - .06, .34, p), X.add(clunk(190 - 25 * i, .5), a + q, .24, p)) for i, (q, p) in enumerate(((.10, -.6), (.24, .1), (.38, .7)))]
a, b = at('s_title'); X.add(whoosh(.24), a - .18, .12); X.add(boom(1.9, 42), a + .02, .46); pad_(a, b, (D2, A2, D3, F3, A3), .27, 900, .02, .3); ep_(a + .05, (D4, F4, A4), .16, 1.8)
# ---- somebody ----
a, b = at('s_stop'); q = v1.t0 + .08; [X.add(cornburst(.22, 20 + i, 800), a + .02 + .055 * i, .22, (-.4, .4)[i % 2]) for i in range(int((q - a - .06) / .055))]; X.add(rub(max(.1, q - a), 300, 2200), a, .10); again(v1, .26); pad_(q, at('s_cross')[1] + .1, (D2, A2, D3), .15, 420, .5, .4)
a, b = at('s_who'); M.add(twangy(D3 / 2, 2.2), a + .02, .26); ep_(who.at(4), (D4, F4 * 1.0595), .09, 2.0)
again(v2, .26)
# ---- arms across ----
a, b = at('s_do'); X.add(rub(.34, 260, 2000), a + .06, .15); X.add(cornburst(.4, 31, 500), a + .10, .16); pz(arms.at(2), D2 * 2, .42); pz(arms.at(2) + .28, A2, .32)
a, b = at('s_air'); ep_(a + .12, (D3, A3, D4, F4), .15, 2.6); ep_(arms.at(9), (C4, E4, A4), .13, 2.4); X.add(breath_in(.9), arms.at(11) - .55, .12); X.add(breath_out(.8), arms.at(11) + .42, .12); [X.add(pop(480 + 60 * i), arms.at(9) - .02 + .04 * i, .06) for i in range(2)]; pz(arms.at(3), D3, .36); pz(arms.at(7), F3, .30); pz(arms.at(9), A2, .36)
a, b = at('s_tight')
for i, q in enumerate((arms.at(16) - .02, arms.at(18) + .02, arms.at(20) - .02)): X.add(cornburst(.42, 40 + i, 900), q, .42 + .05 * i, (-.2, .2, 0)[i]); X.add(under(rubbery(.26, 170 + 40 * i, 3 + i), 2600), q + .03, .12); X.add(stamp_(), q + .05, .20 + .04 * i); pz(q + .02, (D3, Eb3, E3)[i], .50); M.add(string((D4, D4 * 1.0595, E4)[i] * 2, .8, .7, .992, 7), q + .02, .13)
# ---- he asks ----
a, b = at('s_ask'); X.add(pop(430), a + .06, .12); tune(a + .04, b - .04, .42, 0, lead=None, shake_=.7); again(v3, .28)
a, b = at('s_name'); [X.add(tick(1500 + 60 * (i % 2)), a + .02 + .045 * i, .05) for i in range(8)]; X.add(pop(470), a + .06, .12); tune(a + .04, b - .04, .42, 8, lead=None, shake_=.7); again(v4, .30)
a, b = at('s_huh'); X.add(boing(210, .35), a + .08, .06); pz(a + .06, Eb3 / 1.0, .34, .3)
# ---- three in the morning ----
a, b = at('s_friend'); tune(a + .04, v5.t0 - .11, .52, 0, lead='mbox', low=.55, comp=.35, shake_=0); hb = three.at(7); [X.add(tick(1300 + 40 * i), a + .05 + (hb - a - .05) * i / 23, .035, .3 * np.sin(i)) for i in range(22)]; [X.add(pop(620 + 120 * i), hb - .05 + .16 * i, .09, (-.4, .4, .1)[i]) for i in range(3)]
again(v5, .30)
a, b = at('s_gone'); q = gone.at(4) - .02; X.add(wingbeats(7, .15, 3, 1.0), q - .02, .62, .4); X.add(clink(1500, 8), q - .04, .06); [M.add(glass(f, 1.6), q + .42 + .17 * i, .055, .3 - .15 * i) for i, f in enumerate((A5, F5, D5, A4))]; pad_(a, b + .1, (D2, A2), .13, 300, .6, .5)
# ---- 7:44: first one comes up, then the other ----
a, b = at('s_sun'); y = motor(b - a, 44, 30, .8); X.add(y * adsr(b - a, .25, .2), a, .20, .3); X.add(airbrake(.7), b - .32, .12, .2); X.add(firesiren(1.1, .4), a + .02, .10, .3); pad_(a, at('s_rise')[1], (D3, A3, D4, Fs4), .14, 900, .5, .3, .003)
a, b = at('s_rise'); [ep_(sun.at(2) - .04 + .17 * i, (f,), .20, 2.0) for i, f in enumerate((D4, Fs4, A4, D5, Fs5))]; q = sun.at(7) - .06; [(pz(q + .15 * i, f, .52, .4), X.add(clank(300 + 24 * i, .22), q + .15 * i, .09, -.1)) for i, f in enumerate((D2, Fs3 / 2, A2, D3, Fs3))]; X.add(clank(230, .5), q + .62, .16)
again(c1, .30, .02); X.add(clank(260, .3), at('s_shape')[0] + .02, .07)
again(c1b, .30, .02)
a, b = at('s_told'); d_ = (b - a - .5) / 5.2; [(X.add(whoosh(.14), a + d_ * i, .10, .5 - .25 * i), X.add(stamp_(), a + d_ * (i + .72), .20, .5 - .25 * i), X.add(clank(360 + 30 * i, .3), a + d_ * (i + .72), .12, .5 - .25 * i), X.add(cornburst(.3, 50 + i, 700), a + d_ * (i + .72), .22, .5 - .25 * i)) for i in range(5)]; tune(a + .30, b - .02, .44, 0, lead=None, major=True)
a, b = at('s_other'); pz(a + .02, D2 * 2, .36, .3); X.add(rim(), c2.t1 + .06, .16)
a, b = at('s_that'); X.add(wingbeats(3, .11, 9, .8, False), a, .55, .5); X.add(clink(1700, 3), v6.t0 - .07, .11, .4); X.add(clank(620, .2), v6.t0 - .06, .07, .4); again(v6, .34, .02)
# ---- Carl ----
a, b = at('s_carl'); tune(a + .04, at('s_where')[0] - .02, .47, 0, lead='string', major=True); X.add(stamp_(), c3.at(1) + .02, .22); X.add(pop(700), c3.at(1) - .04, .08)
a, b = at('s_came'); [X.add(beak(1, i + 1), a + q, .34, .2) for i, q in enumerate((.10, .30, .50))]
a, b = at('s_only'); [X.add(pop(520 + 90 * i), c3.at(9 + 2 * i) - .03, .12, .3) for i in range(3)]
a, b = at('s_where'); pz(a + .02, D3, .40, .35); pz(n2.t1 + .02, A2, .36, .35)
a, b = at('s_winter'); q = c4.at(2) - .08; X.add(whoosh(.26), q - .22, .12); X.add(boom(1.6, 40), q, .26); pad_(q, b + .06, (D2, A2, D3, F3 * 1.0595), .20, 520, .1, .3, .009); M.add(glass(A5, 1.8), q + .05, .08); M.add(glass(F5 * 1.0595, 1.8), q + .35, .07); again(c4, .0) if False else None
a, b = at('s_guy'); [pz(n3.at(i), f, .40, .4) for i, f in ((0, D2 * 2), (1, F3), (2, A2), (5, E3))]; pz(n3.t1 + .24, Eb3, .30, .4)
# ---- not him again ----
a, b = at('s_again'); pz(a + .03, D2 * 2, .34, .4); M.add(saysagain(.10), end.t1 + .02, .24); X.add(under(whoosh(.40), 1600), TOT - .38, .50); X.add(wingbeats(2, .14, 4, 1.0), TOT - .40, .50)
for q in (X, M): q.b[-int(.02 * SR):] *= np.linspace(1, 0, int(.02 * SR))[:, None]
clear_words(E, V, M, X, B, more={'hook': 11, 'call': 9, 'fast': 9, 'v6': 10, 'c3': 9, 'end': 11}); shot_levels(E, V, M, X, B); mixdown(E, 'ep27', V, M, X, B)
