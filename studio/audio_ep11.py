from sound_more import *
import ep11 as E
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, call, title, easy, acid, q1, a1, q2, a2, rat, sleep, sun, move, find, wave, no_, end = [E.L[k] for k, _, _ in E.PLAN]
ROOM['ranger'] = (.35, .05, 5200, .04); GAIN['ranger'] = 1.05
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; vox = put_voices(E, V); tt = np.arange(n) / SR; shot = lambda k: st[k]
# ---- beds: warm wind and crickets at night, a hot buzz by day ----
nightly = ('s_wide', 's_nosig', 's_big', 's_title', 's_easy', 's_acid', 's_sick', 's_raisin', 's_q1', 's_rule', 's_bar', 's_q2', 's_belly', 's_rat1', 's_rat3', 's_pov1', 's_pov2', 's_awake'); daily = ('s_ten', 's_stripe', 's_weird', 's_lapse', 's_follow', 's_find', 's_wave', 's_alone', 's_have', 's_sir', 's_end')
wnd = by_shot(E, {**{k: .7 for k in nightly}, **{k: .5 for k in daily}, 's_drop': 1.0, 's_straw': .9, 's_wide': 1.2, 's_empty': .8, 's_raisin': 1.3, 's_alone': 1.4, 's_sunup': .5, 's_pov2': 1.0}); cr = by_shot(E, {k: 1.0 for k in nightly if k not in ('s_pov2', 's_awake')}); bz = by_shot(E, {**{k: 1.0 for k in daily}, 's_end': .6})
B.b += crickets(TOT)[:n] * cr[:, None] * .16; B.b += (heat_buzz(TOT)[:n] * bz * .075)[:, None]
for ch in (0, 1): w = white(TOT)[:n]; B.b[:, ch] += wnd * (.55 + .45 * np.sin(tt * .7 + ch) * np.sin(tt * .29 + 1)) * (filt(w, [130, 560], 'band') * .30 + filt(w, [900, 2200], 'band') * .07 * (.5 + .5 * np.sin(tt * .6 + 2 * ch)))
# ---- the tools of this story: a steel string, somebody who whistles, a shaker ----
def tune(t0, k=7, beat=.40, voice='string', g=.12, shift=1.0): M.add(desert_tune(k, beat, voice, shift), t0, g)
def s_(f, t, g=.16, d=1.4, p=0.0): M.add(twangy(f, d, int(t * 7)), t, g, p)
def pizz(t0, notes, step_=.12, g=.16): [M.add(string(f, .5, .6, .985, i), t0 + i * step_, g, .25 * (-1) ** i) for i, f in enumerate(notes) if f]
def pad_(t0, t1, notes, g=.20, cut=760, a=.3, r=.3, det=.006): M.add(pad(notes, t1 - t0, a, r, cut, det), t0, g)
def no(t, g=1.0): X.add(buzz(), t, .15 * g); X.add(buzz(), t + .19, .13 * g); X.add(boom(.9, 60), t - .01, .46 * g)
def ticks(t, k=8, step_=.040, g=.09): [X.add(tick(2600), t + i * step_, g) for i in range(k)]
def yes(t, g=1.0): X.add(ding(1174.7), t, .10 * g); X.add(ding(1568), t + .09, .07 * g)
# ---- no water ----
a, b = shot('s_drop'); s_(110, .02, .30, 2.0); s_(164.8, .34, .17, 1.6, .2); s_(146.8, .74, .15, 1.6, -.2); [X.add(rub(.10, 900, 4200), .06 + .12 * i, .12, .3) for i in range(4)]; X.add(blip(720, .07), .52, .26, .2); X.add(sweep(1500, 500, .5) * adsr(.5, .02, .2), .60, .020); pad_(0, b, (55, 82.4, 110), .22, 460, .1, .3)
a, b = shot('s_sand'); X.add(sweep(1700, 700, .20) * adsr(.20, .01, .04), a, .035); X.add(drip(700), a + .20, .55); X.add(thump(90), a + .20, .22); X.add(sizzle(.65), a + .24, .17); s_(116.5, a + .24, .20)
a, b = shot('s_straw'); q = hook.at(9) - .04; X.add(slide_whistle(400, 760, max(.12, q - a - .06)), a + .05, .035); no(q, 1.05); X.add(rub(.16, 500, 2500), q, .22, .3); [M.add(string(f, .7, .7, .990, i), q + .22 + .13 * i, .15, .3) for i, f in enumerate((220, 207.7, 196))]; X.add(blip(900, .05), q + .34, .12, .4)
# ---- the call ----
a, b = shot('s_wide'); tune(a + .04, 4, .34, 'whistle', .085); s_(110, a + .02, .24, 2.2); X.add(reverb(howl(698.5, 1.1, 5, .35), 2.6, .9, 2600, .9, 15), a + .5, .045, .6); pad_(a, b, (55, 110, 164.8, 220), .15, 700, .4, .3)
a, b = shot('s_empty'); [X.add(tone(1150 + 130 * (i % 2), .10) * decay(.10, .03), a + .05 + .10 * i, .07) for i in range(3)]; X.add(flutter(.42, 24), a + .34, .22, .3); X.add(pop(700), a + .30, .20)
a, b = shot('s_nosig'); X.add(whoosh(.22), a - .02, .14); X.add(beeper(.09, 420), a + .16, .16); X.add(beeper(.16, 330), a + .28, .18)
a, b = shot('s_big'); q = call.at(8) - .1; X.add(slide_whistle(220, 900, call.t1 - q), q, .030); [s_(f, q + .30 * i, .15, 1.4) for i, f in enumerate((110, 130.8, 164.8, 196))]; s_(220, call.t1 - .02, .22, 2.0); [X.add(reverb(mbox(f, .9), 1.2, .4, 8000, .5), call.at(10) + .10 * i, .040, .4 * (-1) ** i) for i, f in enumerate((880, 1046.5, 1318.5))]
X.add(whoosh(.3), title.t0 - .26, .14); X.add(boom(1.9, 46), title.t0 - .04, .64); pad_(title.t0 - .02, title.t0 + 1.8, (55, 110, 164.8, 220, 261.6), .27, 900, .04, .6); tune(title.t0, 7, .22, 'string', .15, .5); s_(110, title.t0, .22, 1.8); X.add(shaker(1.4, .11), title.t0, .07)
# ---- the easy part ----
a, b = shot('s_easy'); tune(a, 5, .20, 'banjo', .13, 2.0); [X.add(tick(1500 + 60 * i), a + .08 + .075 * i, .09, -.5 + .06 * i) for i in range(15)]; [M.add(string(f, .5, .5, .985), a + .20 * i, .16) for i, f in enumerate((110, 164.8, 110, 164.8, 110, 164.8)) if a + .20 * i < b - .1]
a, b = shot('s_problem'); q = E.HIT; X.add(sweep(70, 260, max(.2, q - a)) * adsr(max(.2, q - a), .2, .03), a, .14); X.add(clunk(240, .7), q, .40, .4); X.add(boom(1.8, 44), q, .62); X.add(boing(220), q + .02, .16, .5); X.add(whoof(.8), q - .06, .34); X.add(sizzle(b - q), q, .055); M.add(tuba(55, 1.0), q, .30); M.add(tuba(58.3, .9), q + .55, .26); pad_(q, b, (55, 58.3, 82.4, 116.5), .26, 620, .03, .3, .012)
# ---- do not drink it ----
a, b = shot('s_acid'); q = acid.at(9) - .06; X.add(squeak(.25, 800), a, .05, -.4); X.add(filt(white(q - a), [700, 3200], 'band') * adsr(q - a, .08, .06) * .8, a + .06, .11); X.add(bubbling(b - a, 34, 300, 1100, 31), a + .2, .30); X.add(sizzle(b - q + .1), q, .20); X.add(filt(white(b - q), [5200, 12000], 'band') * adsr(b - q, .02, .2), q, .07); X.add(pop(260), q, .26); pizz(a + .1, (110, 0, 116.5, 0, 110, 0, 103.8), .22, .18); pad_(a, b, (55, 58.3, 110), .16, 520, .3, .2, .010)
a, b = shot('s_sick'); X.add(sweep(150, 90, .6) * (.6 + .4 * np.sin(2 * np.pi * 13 * T(.6))) * adsr(.6, .05, .2), a + .05, .26); X.add(bubbling(.6, 9, 160, 420, 33), a + .1, .30); M.add(tuba(77.8, .35), a + .05, .16); M.add(tuba(73.4, .4), a + .42, .16)
a, b = shot('s_raisin'); X.add(slide_whistle(900, 260, .60), a + .05, .045); X.add(crackle(.6, 70), a + .1, .20); X.add(rub(1.3, 400, 2400), a + .4, .07, -.3); s_(110, a + .70, .18); pad_(a, b, (82.4, 110, 123.5), .12, 600, .2, .3)
# ---- the quiz: its arms creak, the signs land, the clock runs ----
def quiz(nm, pa, pb, t1, an, up=True):
    a, b = shot(nm); X.add(creak(.40, 150, 210, 41), a + .02, .13) if up else None; [(X.add(pop(q_), t_, .28, p), X.add(knock(210, .15), t_ + .05, .26, p), X.add(squeak(.18, 620), t_ + .10, .030, p)) for t_, q_, p in ((pa, 360, -.5), (pb, 440, .5))]
    for i in range(3): X.add(tick(1850), t1 + (an - t1) * i / 3, .30); X.add(tick(1450), t1 + (an - t1) * (i + .5) / 3, .16)
    i = 0; t = t1
    while t < an - .08: M.add(string((110, 164.8, 130.8, 164.8)[i % 4], .35, .5, .982, i), t, .15, .2 * (-1) ** i); i += 1; t += (an - t1) / 9
    yes(an); X.add(creak(.30, 220, 330, 43), an - .02, .13, .4); X.add(whoosh(.35, False), an + .08, .16, -.5); X.add(thump(64), an + .46, .48, -.5); X.add(knock(170, .2), an + .46, .30, -.5); [M.add(string(f, .9, .8, .992, i), an + .07 * i, .14, .3) for i, f in enumerate((220, 277.2, 329.6, 440))]
quiz('s_q1', q1.at(1) - .06, q1.at(5) - .06, q1.t1, a1.at(0) - .02)
a, b = shot('s_rule'); q = a1.at(4) - .10; X.add(rub(.42, 700, 3400), a + .02, .20, -.2); X.add(slide_whistle(1300, 260, .26), q - .24, .050); X.add(boom(1.4, 52), q, .60); X.add(clunk(180, .5), q, .26); X.add(crunch(.2), q + .02, .30); pizz(q + .22, (220, 164.8, 220), .11, .16)
a, b = shot('s_bar'); [X.add(reverb(mbox(f, 1.2), 1.6, .5, 8000, .6), a + .05 + .07 * i, .060, .5 * np.sin(i)) for i, f in enumerate((440, 554.4, 659.3, 880, 1108.7, 1318.5))]; pad_(a, b + .1, (110, 220, 277.2, 329.6, 440), .25, 1900, .12, .3); X.add(rub(.22, 2200, 8000), a + .7, .07)
quiz('s_q2', q2.at(5) - .06, q2.at(8) - .06, q2.t1, a2.at(0) - .02, False); X.add(breath_out(.5), a2.at(0) + .45, .16)
a, b = shot('s_belly'); X.add(pop(300), a + .06, .24); q = a2.at(5) - .1; X.add(growl(.9, 44, 60, .2, 9), a + .25, .24); [X.add(ding(1760), q + .10 + .20 * i, .075, .3) for i in range(3)]; X.add(pop(520), q, .20, .3); pizz(a + .1, (130.8, 0, 123.5, 0, 116.5, 0, 110), .19, .16)
# ---- the kangaroo rat ----
ticks(rat.t0 - .36)
a, b = shot('s_rat1'); [(X.add(boing(260 + 60 * i, .45), a + .02 + .31 * i, .17, -.5 + .4 * i), X.add(crunch(.10), a + .30 + .31 * i, .22, -.4 + .4 * i)) for i in range(2)]; X.add(pop(480), a + .64, .24); X.add(ding(1318.5), a + .68, .06); tune(a + .62, 3, .16, 'banjo', .12, 2.0)
a, b = shot('s_rat2'); [X.add(ding(1046.5 * 2 ** (i / 6)), a + .10 + .09 * i, .035) for i in range(5)]; [X.add(stamp_(), rat.at(7) - .1 + .10 * i, .20, -.4 + .2 * i) for i in range(5)]; [M.add(string((110, 164.8)[i % 2], .4, .6, .985, i), a + .185 * i, .17) for i in range(int((b - a) / .185))]; X.add(shaker(b - a, .0925), a, .07); X.add(squeak(.12, 1500), rat.at(7), .040, .2)
a, b = shot('s_rat3'); q = rat.at(12) - .06; [(X.add(boing(170, .38), a + .04 + .383 * i, .17, -.2), X.add(thump(70), a + .36 + .383 * i, .34, -.2)) for i in range(2) if a + .36 + .383 * i < q]; no(q, .9); M.add(tuba(82.4, .3), q + .36, .18); M.add(tuba(77.8, .3), q + .60, .18); M.add(tuba(73.4, .6), q + .84, .20)
# ---- asleep ----
ticks(sleep.t0 - .36)
a, b = shot('s_pov1'); tune(a + .1, 7, .40, 'whistle', .075); pad_(a, b, (110, 164.8, 220, 261.6), .14, 800, .6, .5); [X.add(snore(.9), sleep.at(8) - .05, .10)]; M.add(sweep(330, 150, .5) * adsr(.5, .15, .2), sleep.at(8) + .1, .030)
a, b = shot('s_pov2'); X.add(boom(1.8, 40), a + .30, .56); X.add(reverse_swell(boom(1.0, 60), .7, .3)[:, 0], a - .42, .14); s_(110, a + .34, .24, 2.2); s_(116.5, a + .90, .22, 2.0, .3); pad_(a + .2, b + .3, (55, 58.3, 110, 155.6), .28, 560, .1, .4, .012); X.add(creak(.8, 120, 90, 47), a + .6, .12, -.5); [X.add(heart(), a + .45 + .62 * i, .42) for i in range(3)]
a, b = shot('s_awake'); X.add(breath_in(.30, 1.0), a, .48); [X.add(heart(), a + .20 + .34 * i, .46) for i in range(2)]; M.add(whistle(220, .6), a + .2, .030)
# ---- sunrise, and then the other thing ----
ticks(sun.t0 - .37)
a, b = shot('s_sunup'); pad_(a, b + .2, (110, 164.8, 220, 277.2, 329.6, 440), .33, 2200, .06, .3); X.add(boom(1.3, 58), a, .28); [X.add(reverb(bird(f, i), .8, .2, 8000, .3), a + q_, .040, p) for i, (f, q_, p) in enumerate(((3100, .4, -.6), (2700, 1.0, .5)))]; tune(sun.at(1), 4, .21, 'string', .14); M.add(tuba(58.3, .5), sun.at(4) + .30, .26); X.add(whoof(.6), sun.at(4) + .28, .24)
a, b = shot('s_ten'); q = sun.at(9) - .02; X.add(sizzle(b - a), a, .12, .4); X.add(sweep(260, 980, max(.1, q - a)) * adsr(max(.1, q - a), .1, .02), a, .040, -.4); X.add(cork(), q, .55, -.4); X.add(splashing(.7, .5, 71), q + .02, .22, -.4); X.add(ding(1568), q + .02, .05, -.4); [M.add(string((110, 130.8, 116.5, 110)[i % 4], .5, .6, .986, i), a + .24 * i, .17) for i in range(int((b - a) / .24))]; [X.add(snore(.45), a + .3 + .8 * i, .10) for i in range(2)]
a, b = shot('s_stripe'); X.add(breath_in(.5, .5), sun.at(14) - .15, .26); X.add(sizzle(sun.at(15) - a), a, .14); X.add(slide_whistle(320, 620, .30), sun.at(14), .035); X.add(pop(620), sun.at(15) + .10, .20); pizz(a + .05, (110, 0, 164.8, 0, 146.8, 0, 130.8, 0, 123.5, 0, 110), .20, .16)
a, b = shot('s_weird'); s_(110, a + .02, .20, 1.8); s_(155.6, move.at(3), .18, 1.8, .3); pad_(a, b, (55, 82.4, 116.5), .20, 520, .2, .2, .010); X.add(creak(.5, 140, 110, 49), move.at(3), .11, .5)
a, b = shot('s_lapse')
for i in range(3): t = a + i * (b - a) / 3; X.add(click(1500), t, .40); X.add(whoosh(.16), t - .08, .16); X.add(rub(.16, 300, 1500), t + .02, .20, (-.5, 0, .5)[i]); s_((110, 123.5, 130.8)[i], t, .20, 1.0, (-.3, 0, .3)[i])
a, b = shot('s_follow'); q = move.at(11) + .16
for i in range(4): t = a + .10 + .28 * i; (X.add(rub(.20, 260, 1300), t, .24, .4 * (-1) ** i), X.add(crunch(.09), t + .06, .20, .4 * (-1) ** i), X.add(crunch(.09), t + .17, .18, .4 * (-1) ** i)) if t < q - .08 else None
X.add(pop(420), q, .26); s_(155.6, q + .02, .24, 1.8); pad_(a, b, (55, 58.3, 110, 155.6), .22, 560, .2, .3, .012); M.add(reverb(whistle(440, .5), 1.4, .5, 5000, .6), q + .10, .050)
# ---- found ----
a, b = shot('s_find'); X.add(pickup(1.25, 34, 20), a, .42, .4); X.add(rub(.5, 300, 2600), a + .72, .26, .4); X.add(squeak(.24, 1300), a + .86, .04, .4); X.add(clunk(150, .4), a + 1.25, .20, .4); X.add(horn(.16), a + .12, .07, .6); q = find.at(4) - .05; X.add(cork(), q + .10, .30); X.add(gulps(5, .22), q + .24, .26); tune(a + .1, 7, .22, 'banjo', .13, 2.0); [M.add(string(f, .5, .5, .985), a + .22 * i, .15) for i, f in enumerate((110, 164.8, 110, 164.8, 98, 146.8, 110, 164.8, 110, 164.8, 98, 146.8)) if a + .22 * i < b - .1]
a, b = shot('s_wave'); s_(110, a, .16); [X.add(whoosh(.18, i % 2 == 0), wave.at(4) + .16 * i, .09, .4) for i in range(4)]; pizz(wave.at(4) + .05, (164.8, 155.6), .30, .16)
a, b = shot('s_alone'); X.add(rub(1.1, 300, 1900), a, .10, .3); M.add(reverb(whistle(329.6, .7), 1.8, .6, 4200, .7), a + .25, .055); [X.add(crunch(.06), a + .15 + .2 * i, .10, .6 - .25 * i) for i in range(5)]
a, b = shot('s_have'); X.add(thump(60), a + .10, .44, .3); X.add(boing(150, .5), a + .12, .13, .3); q = no_.at(8) - .05; X.add(sweep(900, 1700, .10) * adsr(.10, .01, .03), q, .10, -.3); X.add(pop(900), q + .02, .16, -.3); tune(a + .1, 3, .20, 'banjo', .13, 2.0)
a, b = shot('s_sir'); X.add(rub(.18, 1500, 6000), end.at(0) + .40, .07); s_(82.4, end.at(0) + .42, .26, 2.0); pad_(a, b, (55, 82.4, 110), .18, 460, .3, .1)
# ---- the cactus ----
a, b = shot('s_end'); s_(110, a, .26, 2.4); s_(116.5, end.at(3), .20, 2.0, .3); s_(110, end.at(5), .20, 2.0, -.3); pad_(a, end.t1 + .3, (55, 58.3, 110, 155.6), .26, 520, .4, .5, .012); bl = end.t1 + .38; X.add(tick(900), bl, .28); X.add(tick(1200), bl + .14, .22); w0 = end.t1 + .86; X.add(creak(.45, 170, 260, 53), w0 - .04, .20, -.3)
for i in range(6): X.add(creak(.18, 230 + 30 * (i % 2), 270 - 30 * (i % 2), 55 + i), w0 + .28 + .233 * i, .10, -.3)
tune(w0 + .02, 4, .30, 'whistle', .13); s_(110, w0, .26, 2.4); X.add(boom(1.6, 44), w0, .40); X.add(pop(380), w0 + .42, .26, -.4); X.add(pop(470), w0 + .44, .24, .4); X.add(thump(80), w0 + .66, .34); pad_(w0, TOT, (55, 110, 164.8, 220, 261.6), .24, 1000, .1, .1); X.add(jingle(.3, 7), w0 + .05, .03, -.4)
up = by_shot(E, dict(s_title=1.0, s_problem=1.0, s_end=1.15, s_pov1=1.6, s_wide=1.5, s_wave=1.6, s_alone=1.6), 1.3)[:, None]; M.b *= up
hush = smooth(1 - .98 * ((tt > end.t0 - .30) & (tt < end.at(0) + .40)), .03)[:, None]; X.b *= hush; M.b *= hush; B.b *= hush; V.b *= smooth(1 + .22 * ((tt > end.t0 - .02) & (tt < end.at(0) + .45)), .02)[:, None]      # everything goes quiet for "Sir."
clear_words(E, V, M, X, B, more={'hook': 11, 'title': 11.5, 'end': 10.5, 'wave': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'ep11', V, M, X, B)
