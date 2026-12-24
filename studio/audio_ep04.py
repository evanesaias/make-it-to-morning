from sound import *
import ep04 as E
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, wake, title, gift, alarm, q1, a1, out, cold, wait, capt, didnt, boot, since, three, turn, end = [E.L[k] for k, _, _ in E.PLAN]
ROOM['captain'] = (.5, .08, 4600, .05); ROOM['tag'] = (1.6, .40, 3600, .30); GAIN['captain'] = 1.0; GAIN['tag'] = 1.12
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; vox = put_voices(E, V); tt = np.arange(n) / SR
# ---- bed: wind outside, the fire indoors ----
OUT_ = dict(s_roof=.9, s_burst=1.1, s_911=.7, s_freeze=1.25, s_better=.8, s_blanket=.55, s_dont=.5, s_inout=.6, s_nobody=.8, s_engine=.8, s_capt=.6, s_where=.5, s_didnt=.42, s_rise=.25, s_pull=.45, s_boot=.2, s_wedged=.5, s_tracks=.9, s_turn=.22)
wnd = by_shot(E, OUT_, .12); fire = by_shot(E, dict(s_ceiling=.6, s_chimney=1.0, s_asleep=1.0, s_pound=.4, s_beep=.6, s_tag=.3, s_own=.3, s_choice=.4, s_gas=.5, s_getout=.35, s_run=.5, s_blanket=.3, s_wedged=.35)); ck = crackle(TOT, 26)[:n] + .35 * filt(white(TOT)[:n], [90, 420], 'band')
for ch in (0, 1):
    w = white(TOT)[:n]; g = .6 + .4 * np.sin(tt * .8 + ch) * np.sin(tt * .31 + 1); B.b[:, ch] += wnd * g * (filt(w, [120, 520], 'band') * .30 + filt(w, [700, 2400], 'band') * .10 * (.5 + .5 * np.sin(tt * .6 + 2 * ch))) + fire * ck * .22
# ---- the alarm: four quick beeps and a pause, muffled while it is still wrapped ----
def alarm_beeps(t0, a, b, per, p, d, g, box=False, pan=0.0):
    k = 0
    while t0 + k * per < b:
        for i in range(4):
            t = t0 + k * per + i * p
            if a <= t < b - .02: y = beeper(d); X.add(muffled(y) * 2.6 if box else y, t, g, pan)
        k += 1
alarm_beeps(wake.at(10), st['s_beep'][0], st['s_beep'][1], 1.55, .17, .102, .115, True, -.15); alarm_beeps(wake.at(10), st['s_tag'][0], st['s_rip'][0], 1.55, .17, .102, .125, True)
alarm_beeps(alarm.t0, st['s_alarm'][0], st['s_own'][1], .82, .14, .087, .060); alarm_beeps(alarm.t0, st['s_choice'][0], a1.t0 - .05, .82, .14, .087, .038); alarm_beeps(alarm.t0, st['s_run'][0], st['s_run'][1], .82, .14, .087, .030, False, .5); alarm_beeps(alarm.t0, st['s_burst'][0], st['s_911'][1], .82, .14, .087, .055, True, .5)
# ---- thumps on the roof ----
def thud(t, g=1.0, soft=1.0):
    X.add(boom(1.7, 44), t, .56 * g); X.add(thump(56), t, .42 * g); X.add(filt(white(.5), [120, 900], "band") * decay(.5, .07), t, .42 * g); X.add(creak(.8, 120, 80, 5), t + .05, .11 * g * soft); X.add(snowslide(1.1 if soft > .9 else .45), t + .08, .17 * g * soft); X.add(jingle(.30, 4), t + .04, .10 * g)
X.add(whoosh(.32), .0, .16, -.3); thud(E.T1, .80); thud(E.T2, .85, .30); [X.add(jingle(.25, 7 + i), E.T2 + .05 + .09 * i, .045, (-.6, .5)[i]) for i in range(2)]
# ---- shot by shot ----
MIN = (110, 130.8, 164.8)       # A minor under the night
def motif(t, g=.10, notes=(659.3, 987.8, 880, 622.3), step_=.25, pan=.3):   # our own four notes on a music box
    for i, f in enumerate(notes): M.add(reverb(mbox(f, 1.3), 1.4, .4, 6000, .35), t + i * step_, g, pan * (-1) ** i)
M.add(sleigh_run(1.7, .21, seed=3, fade=(.02, 1.2)), .02, .16); M.add(pad((55, 82.4, 110), st['s_ceiling'][1], .4, .4, 520, .006), .0, .24); M.add(pad((55, 58.3, 82.4, 116.5), st['s_chimney'][1] - st['s_chimney'][0] + .3, .3, .3, 460, .008), st['s_chimney'][0] - .1, .34)
a, b = st['s_chimney']; X.add(filt(white(b - a), [500, 2600], 'band') * adsr(b - a, .3, .3) * (.5 + .5 * np.sin(2 * np.pi * 3 * T(b - a))), a, .055); X.add(reverb(motor(1.4, 22, 19, .8), 1.4, .5, 900, .7), a + .1, .13); [X.add(heart(), a + .25 + i * .62, .36) for i in range(2)]
a, b = st['s_asleep']; [X.add(filt(white(.7), [240, 900], 'band') * adsr(.7, .3, .35), a + .15 + i * .85, .10) for i in range(2)]; motif(a + .10, .085); M.add(pad(MIN, b - a, .2, .2, 800), a, .15)
a, b = st['s_pound']; [X.add(heart(), x, .62) for x in (np.pi / 2 + 2 * np.pi * np.arange(60)) / 9.4 if a < x < b]; M.add(pad((110, 116.5, 155.6), b - a, .1, .1, 700, .012), a, .24); X.add(tone(3400, b - a, (1, .3)) * adsr(b - a, .4, .3), a, .010)
a, b = st['s_beep']; M.add(pad((82.4, 123.5, 174.6), b - a, .3, .1, 700, .008), a, .19); motif(a + .02, .065, (659.3, 987.8), .25)
X.add(whoosh(.3), title.t0 - .26, .14); X.add(boom(1.9, 46), title.t0 - .04, .70); M.add(pad((55, 82.4, 110, 164.8, 220), 1.95, .04, .7, 900), title.t0 - .02, .26); M.add(sleigh_run(1.75, .167, (1, .5, .75, .5), 5, (.0, .5)), title.t0 - .04, .21); motif(title.t0 + .02, .12, (659.3, 987.8, 880, 1318.5), .167)
a, b = st['s_tag']; X.add(filt(white(.4), [1500, 7000], 'band') * adsr(.4, .05, .2), a, .10); X.add(pop(420), gift.at(5) + .02, .16); X.add(pop(520), gift.at(5) + .13, .16); M.add(pad((82.4, 123.5, 164.8), b - a, .2, .1, 700), a, .16); [X.add(heart(), a + .2 + i * .66, .30) for i in range(3)]
a, b = st['s_rip']; X.add(tear(.75), a - .03, .42); X.add(tear(.4, 5), a + .38, .24); X.add(boom(1.0, 60), a, .36)
a, b = st['s_alarm']; X.add(boom(1.4, 50), a, .52); M.add(pad((110, 116.5, 164.8, 233.1), b - a, .03, .1, 1100, .010), a, .20); [X.add(filt(white(.12), [1500, 7000], 'band') * decay(.12, .03), a + .3 + i * .22, .05, (-.5, .5)[i % 2]) for i in range(5)]
a, b = st['s_own']; X.add(pop(330), alarm.at(6), .20, -.5); X.add(pop(390), alarm.at(6) + .12, .18, .5); motif(alarm.at(5), .10, (622.3, 659.3), .3)
def cards(t0, d, t_tm, t_an):
    for i in (0, 1): X.add(whoosh(.24), t0 + d * i - .02, .13, (-.5, .5)[i]); X.add(pop((430, 520)[i]), t0 + d * i + .14, .20, (-.4, .4)[i])
    for i in range(3): X.add(tick((1900, 1900, 2300)[i]), t_tm + (t_an - t_tm) * i / 3, .30)
    [X.add(heart(), t_tm + .1 + i * .62, .34) for i in range(2)]; X.add(buzz(), t_an + .02, .11, -.4); X.add(buzz(), t_an + .20, .11, .4); X.add(boom(.9, 58), t_an, .40); X.add(pop(300), t_an + .12, .22)
cards(E.T0, max(.2, q1.at(6) - E.T0 - .10), q1.t1 + .02, a1.t0)
a, b = st['s_gas']; X.add(filt(white(b - a), [300, 1700], 'band') * adsr(b - a, .4, .3) * (.6 + .4 * np.sin(2 * np.pi * .9 * T(b - a))), a, .085); M.add(pad((55, 58.3, 87.3, 116.5), b - a + 1.2, .3, .5, 620, .010), a, .30); [X.add(pop(f), q, .20, p) for f, q, p in ((340, a1.at(4) - .02, -.5), (380, a1.at(6) - .02, .5))]
a, b = st['s_ko']; X.add(sweep(420, 90, b - a) * adsr(b - a, .2, .2), a, .075); [M.add(reverb(mbox(f, 1.0), 1.4, .5, 5000, .5), a + .12 * i, .035, .6 * np.sin(i)) for i, f in enumerate((1318.5, 1244.5, 1174.7, 1108.7, 1046.5, 987.8, 932.3, 880))]; X.add(boom(1.2, 40), a1.at(14) + .22, .50)
a, b = st['s_getout']; X.add(whoosh(.34), a1.at(18) - .16, .18); X.add(pop(300), a1.at(18) + .14, .28); X.add(ding(), a1.at(22), .11, .3); X.add(pop(600), a1.at(22), .2, .3)
a, b = st['s_run']; t = a
while t < b - .04: X.add(steps(1, .2, 1000), t, .30, .2); t += np.pi / 16
[X.add(buzz(), q, .075, p) for q, p in ((out.at(2), .4), (out.at(5), -.4))]; X.add(whoosh(.5), a + .45, .16); a, b = st['s_burst']; X.add(clunk(110, .7), a - .02, .34); X.add(thump(70), a, .40); X.add(whoosh(.6, False), a, .26); [X.add(crunch(.13), a + .30 + .2 * i, .30) for i in range(3)]
[X.add(dtmf(*q), out.at(10) + .27 * i - .03, .105) for i, q in enumerate(((852, 1477), (697, 1209), (697, 1209)))]; X.add(whoosh(.2), out.at(8) - .1, .10)
a, b = st['s_freeze']; X.add(np.tanh(filt(white(1.0), [1800, 5200], 'band') * (np.sin(2 * np.pi * 11 * T(1.0)) > .2)) * adsr(1.0, .1, .3), cold.at(1), .055); M.add(pad((110, 164.8, 220, 261.6), b - a, .3, .3, 900), a, .14); motif(a + .05, .08, (880, 1318.5, 1046.5, 987.8), .30); X.add(crunch(.2), a + .1, .22)
a, b = st['s_better']; M.add(pad((130.8, 196, 261.6, 329.6), b - a, .1, .2, 1500), a, .17); [M.add(pluck(f, .9, 4200), a + .15 + .10 * i, .085, .5 * np.sin(i)) for i, f in enumerate((523.3, 659.3, 784, 1046.5))]
a, b = st['s_blanket']; M.add(pad((130.8, 261.6, 329.6, 392, 523.3), b - a + .02, .25, .015, 2600), a, .20); [M.add(reverb(mbox(f, 1.1), 1.0, .3, 7000, .4), a + .10 * i, .045, .7 * np.sin(i * 1.3)) for i, f in enumerate((523.3, 659.3, 784, 1046.5, 1318.5, 1568, 2093, 2637, 2093, 2637, 3136))]; M.add(sleigh_run(b - a, .125, (1, .6), 9, (.2, .02)), a, .055)
a, b = st['s_dont']; X.add(buzz(), wait.t0 + .02, .16); X.add(buzz(), wait.t0 + .22, .14); X.add(boom(.9, 60), wait.t0 - .02, .55); X.add(thump(60), a + .02, .3)
a, b = st['s_inout']; X.add(pop(330), wait.t0 + .84, .22, -.5); X.add(pop(470), wait.at(6), .22, .5); M.add(pad((110, 164.8, 220), b - a, .2, .2, 900), a, .14)
a, b = st['s_nobody']; X.add(whoosh(.25), a - .02, .20); X.add(filt(white(.25), [1200, 6500], 'band') * adsr(.25, .02, .1), a + .02, .16); X.add(pop(360), a + .26, .24); X.add(pop(520), wait.at(9) + .02, .22, .3); motif(a + .1, .07, (659.3, 987.8, 880), .2)
a, b = st['s_engine']; X.add(siren(b - a + .9, 520, 1180, 1.25), a - .25, .075); X.add(motor(b - a + .4, 24, 46, .6) * np.linspace(.2, 1, int((b - a + .4) * SR)), a - .1, .24); X.add(horn(.42), wait.at(15) + .05, .10); X.add(horn(.6), wait.t1 + .04, .11)
a, b = st['s_capt'][0], st['s_where'][1]; X.add(motor(b - a, 26, 26, .5) * adsr(b - a, .1, .4), a, .06, .6); M.add(pad((130.8, 196, 246.9, 329.6), b - a, .2, .3, 1200), a, .15); X.add(static(.22, 160), a + .06, .10, .5)
a, b = st['s_didnt']; motif(didnt.at(1) + .28, .11, (622.3, 659.3), .34); X.add(tone(1200, .05) * adsr(.05, .003, .02), didnt.t1 + .5, .02)
a, b = st['s_rise']; M.add(pad((55, 110, 164.8, 220, 277.2, 329.6), b - a + .3, .06, .5, 2300), a, .40); X.add(boom(1.3, 58), a, .30); [M.add(pluck(f, 1.2, 4200), a + .1 + i * .11, .10, .5 * np.sin(i)) for i, f in enumerate((220, 277.2, 329.6, 440, 554.4, 659.3, 880))]; M.add(sleigh_run(b - a, .25, seed=11, fade=(.3, .4)), a, .10)
[X.add(reverb(bird(f, i), .8, .2, 8000, .3), a + s_, .040, p) for i, (f, s_, p) in enumerate(((3300, .4, -.6), (2700, 1.1, .5), (3900, 1.7, .7)))]
a, b = st['s_pull']; P0 = E.POP; t = boot.at(6) + np.pi / 2 / 7.5
while t < P0 - .1: X.add(creak(.55, 150, 210, int(t * 10) % 7), t - .28, .15 if t < boot.at(13) - .3 else .05, .3); X.add(drum(70, .4), t - .10, .30); M.add(tuba(55, .22), t - .10, .16); t += 2 * np.pi / 7.5
X.add(creak(.30, 220, 460, 9), P0 - .20, .20, .3); X.add(cork(), P0, .52, .3); X.add(boom(1.1, 66), P0 + .02, .36); X.add(whoosh(.5, False), P0 + .05, .26); X.add(filt(white(.8), [200, 1500], 'band') * adsr(.8, .01, .6, 1.6), P0 + .03, .20)
a, b = st['s_boot']; X.add(thump(48), a + .28, .85); X.add(boom(1.4, 44), a + .28, .55); X.add(crunch(.3), a + .30, .3); M.add(tuba(55, .8), a + .30, .26); M.add(tuba(82.4, .7), a + .30, .14); X.add(jingle(.35, 3), a + .32, .12); M.add(sleigh(.5, 2), a + .30, .30)
X.add(np.interp(np.arange(int(.42 * SR)), np.arange(int(.42 * SR)), sweep(300, 2600, .42)) * adsr(.42, .02, .06) * (.6 + .4 * np.sign(np.sin(2 * np.pi * 34 * T(.42)))), since.t0 - .34, .055); X.add(static(.40, 260), since.t0 - .34, .13)
a, b = st['s_wedged']; X.add(reverb(bell(196, 2.6), 1.6, .5, 4200, .4), a + .02, .13); X.add(slide(.30), a + .02, .20); X.add(thump(64), a + .34, .46); X.add(clunk(150, .5), a + .34, .13); X.add(filt(white(1.5), [260, 1300], 'band') * adsr(1.5, .5, .5), a + .5, .085); M.add(pad((55, 58.3, 82.4, 110), b - a, .2, .2, 520, .008), a, .28)
a, b = st['s_tracks']; T3 = three.at(2) + .04; X.add(static(.22, 240), three.t0 - .10, .10); thud(T3, .82); M.add(sleigh_run(b - a + .5, .22, (1, .5, .72, .5), 13, (.15, 1.3)), a - .05, .20); M.add(pad((82.4, 123.5, 164.8, 207.7), b - a, .3, .5, 900), a, .18); motif(three.at(6), .10, (659.3, 987.8, 880, 1318.5), .22)
a, b = st['s_turn']; X.add(filt(white(.35), [1300, 6000], 'band') * adsr(.35, .06, .2), turn.at(1), .13); M.add(pad((110, 164.8, 220, 277.2), b - a, .5, .5, 1400), a, .17); X.add(filt(white(.9), [2500, 7000], 'band') * (np.sin(2 * np.pi * 6 * T(.9)) > -.2) * adsr(.9, .05, .2), end.t0 + .1, .020)
M.add(reverse_swell(vox['end'], .7, .3), end.t0 - .7, .22); e1 = end.t1; [M.add(reverb(mbox(f, 1.6), 1.6, .5, 7000, .45), e1 + .02 + .13 * i, .13, .5 * (-1) ** i) for i, f in enumerate((880, 1108.7, 1318.5, 1760))]; M.add(sleigh_run(TOT - e1 - .05, .195, (1, .5, .75, .5), 17, (.05, .55)), e1 - .10, .24); X.add(whoosh(.45), TOT - .46, .13)
# ---- drums and bells under the question, A minor ----
def pulse(t0, t1, notes, g=.30, step_=.25, jing=.10):
    i = 0; t = t0
    while t < t1 - .05:
        if i % 8 in (0, 3, 6): X.add(drum((70, 0, 0, 82, 0, 0, 76)[i % 8] or 70, .4), t, .17)
        M.add(bass(notes[(i // 8) % len(notes)] * (2 if i % 8 in (3, 6) else 1)), t, g * (1 if i % 2 == 0 else .55)); M.add(sleigh(.30, i % 7), t, jing * (1, .4, .65, .4)[i % 4]); i += 1; t += step_
pulse(q1.t0 - .05, a1.t0 - .05, (55, 55, 58.3, 49), .30, .22); pulse(out.t0 - .05, st['s_911'][0], (55, 65.4), .30, .167, .12); pulse(boot.at(2), E.POP - .5, (55, 73.4, 82.4), .20, .21, .11)
for q in (gift.t0 - .35, cold.t0 - .35, boot.t0 - .36):
    for i in range(9): X.add(tick(2600), q + i * .038, .10)
mixdown(E, 'ep04', V, M, X, B)
