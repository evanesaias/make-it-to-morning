from sound_more import *
import ep15 as E
# Every ring in the picture has its sound, and every sound its ring. His come from the middle, hers from the right, and the third one from the left.
ROOM['echo'] = (3.0, .80, 3600, .60); GAIN['echo'] = .76; EFFECT['echo'] = lambda x: filt(filt(x, 4600), 230, 'high')
ROOM['caver'] = (1.4, .32, 4400, .15); GAIN['caver'] = 1.08
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, call, title, stay, yell, e1, just, wh, four, bag, three, e2, didnt, quiet, sun, she, laugh, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; vox = put_voices(E, V); tt = np.arange(n) / SR; shot = lambda k: st[k]; DEAD, B3, B4, HA1, HA2, HA3 = E.DEAD, E.B3, E.B4, E.HA1, E.HA2, E.HA3
for o, z in ((e1, just.t0 - .06), (e2, didnt.t0 - .06)): i, j = int((o.t0 - .02) * SR), int(z * SR); V.b[i:j] *= np.array([.74, 1.12])      # the answer comes from the right
# ---- bed: a very large room with nobody in it ----
air = by_shot(E, dict(s_beam=.9, s_deep=1.0, s_echo=.8, s_phone=.6, s_hand=.55, s_idea=.4, s_brain=.25, s_title=.5, s_feel=.8, s_sit=.7, s_pit=.5, s_yell=.6, s_e1=.7, s_nice=.5, s_wh=.6, s_blow=.6, s_count=.6, s_only=.8, s_cold=1.1, s_bag=.8, s_true=.3, s_three=.9, s_hello=.7, s_didnt=.6, s_move=.30, s_breathe=.16, s_sound=.12, s_neither=.10, s_crack=.5, s_fall=.4, s_boots=.35, s_boots2=.35, s_she=.4, s_laugh=.3, s_youstop=.5, s_shestops=.6, s_end=.7))
for ch in (0, 1): w = white(TOT)[:n]; B.b[:, ch] += air * (.75 + .25 * np.sin(tt * .45 + 1.3 * ch)) * (filt(filt(w, 140), 140) * .36 + filt(w, [170, 520], 'band') * .085 + filt(w, [1500, 4200], 'band') * .007)
def pad_(t0, t1, notes, g=.17, cut=760, a=.3, r=.3, det=.006): M.add(pad(notes, t1 - t0, a, r, cut, det), t0, g)
def song(t0, beat=.2, bars=1, bar0=0, voice='pluck', back='mbox', g=.12, until=None, stop=0.0, **k):
    x = callback(beat, bars, bar0, voice, back, **k)
    if until: L_ = int((until - t0) * SR); x = x[:L_]; x = np.stack([tape_stop(x[:, i], stop) for i in (0, 1)], 1) if stop else x * np.clip((L_ - np.arange(len(x))) / (.03 * SR), 0, 1)[:, None]
    M.add(x, t0, g)
def pizz(t0, notes, step_=.12, g=.15, cut=1900): [M.add(pluck(f, .4, cut), t0 + i * step_, g, .25 * (-1) ** i) for i, f in enumerate(notes) if f]
def ticks(t, k=8, step_=.040, g=.09): [X.add(tick(2600), t + i * step_, g) for i in range(k)]
def lid_(t, g=.12, f=1150): X.add(reverb(plip(f), .5, .12, 5200, .3, 7), t - .01, g)
BM, B2 = (61.7, 92.5, 123.5, 185.0), (61.7, 92.5, 98.0, 123.5); NOTE = (1190, 1010, 1330, 1090, 920)
for i, q in enumerate(E.DRIPS):
    if not (shot('s_true')[0] < q < shot('s_true')[1] or abs(q - E.DRIPS[0]) < .01): X.add(cavedrip(NOTE[i % 5], seed=i + 1), q - .03, .30, (-.45, .35, -.15, .5, -.3)[i % 5])      # drops on five notes: the cave has a tune of its own
# ---- the light goes ----
q = hook.at(1); flick = np.array([E.beam_lit(t) for t in np.arange(0, DEAD, .004)]); flick = np.interp(T(DEAD), np.arange(len(flick)) * .004, flick)
X.add(boom(1.5, 44), 0, .52); pad_(0, DEAD + .04, (61.7, 92.5, 123.5), .24, 520, .02, .04, .008); X.add(mains(DEAD, 120, .6)[:len(flick)] * flick, 0, .085); X.add(static(DEAD - q, 520), q, .15)
[X.add(click(2300), t, .30) for t in np.arange(q, DEAD, 3 / 21)]; X.add(power_down(.6, 150), DEAD - .01, .62); X.add(click(1500), DEAD, .40)
a, b = shot('s_deep'); X.add(cavedrip(840, .55, 3.0, .9), a + .03, .62); X.add(cavedrip(1190, .55, 3.0, .9), E.DRIPS[0] - .03, .46, .3); X.add(pop(430), a + .23, .26); pad_(a + .2, b + .2, (61.7, 92.5, 98.0, 185.0), .27, 560, .3, .3); [M.add(reverb(mbox(f, .7), 1.6, .5, 7000, .7), a + .80 + .10 * i, .030, -.6) for i, f in enumerate((1864.7, 1975.5))]; X.add(filt(growl(.6, 26, 32, .15, 5), 520), a + .74, .16, -.5)      # two small eyes, a long way down
# her voice is in the hook already: she says what he says
word = spoken('ep15', 'echo_her', 'Echo.', 'af_kore'); word = word / np.abs(word).max(); q = hook.at(11) - .04; [X.add(in_cave(filt(word, 4200), .8, d=2.4, tau=.6), q + .42 + .34 * i, .20 * .55 ** i, .5) for i in range(2)]
a, b = shot('s_echo'); pad_(a, b + .1, B2, .24, 620, .3, .2, .010); M.add(tuba(61.7, .5), hook.at(8) - .02, .22)
# ---- nobody can see anything ----
a, b = shot('s_phone'); off = call.t0 + 1.62; X.add(click(1900), a + .03, .26); [X.add(beeper(.07, 1480), a + .16 + .13 * i, .035) for i in range(2)]; pad_(a, off, (123.5, 185.0, 220.0), .17, 900, .1, .05); [X.add(tone(f, .10, (1, .25)) * adsr(.10, .004, .03), off - .24 + .10 * i, .085) for i, f in enumerate((987.8, 740.0, 493.9))]; X.add(power_down(.4, 210), off, .26)
a, b = shot('s_hand'); s0 = call.at(5) - .25; [X.add(whoosh(.36), s0 + 1.55 * k - .20, .20, p) for k, p in ((.25, -.3), (.75, .3))]; song(a + .10, .24, 1, 0, 'pluck', 'mbox', .135, b + .2, low=False)
a, b = shot('s_idea'); M.add(reverb(shimmer((587.3, 740.0, 880.0, 1174.7, 1480.0, 1760.0, 2349.3), .070, 1.2), 1.6, .5, 9000, .6), a + .06, .062); pad_(a, b + .1, (146.8, 220.0, 293.7, 370.0), .16, 1300, .2, .15); X.add(pop(560), a + .52, .16)
a, b = shot('s_brain'); X.add(brush(b - a - .45, 4.6), a + .02, .10, .3); song(a + .06, .145, 2, 0, 'pluck', 'reed', .135, b - .04, major=True, far=.3); q = call.at(20); X.add(pop(820), q + .02, .24, -.3); X.add(boing(330, .4), q + .06, .10, -.3); X.add(pop(980), q + .20, .14, -.3)
X.add(whoosh(.3), title.t0 - .26, .14); X.add(boom(1.9, 46), title.t0 - .04, .64); pad_(title.t0 - .02, title.t0 + 1.8, (61.7, 92.5, 123.5, 185.0, 293.7), .26, 900, .04, .5); song(title.t0 + .02, .21, 1, 0, 'flute', 'mbox', .105, None); X.add(owl(370), title.t0 + .9, .035, .6)
# ---- rule one ----
stp = [shot('s_feel')[0] + .18 + .46 * i for i in range(5)]; [X.add(in_cave(np.concatenate([step(), np.zeros(200)]) + 0, .5, d=1.8, tau=.4), t, .34, -.5 + .16 * i) for i, t in enumerate(stp)]; [X.add(rub(.16, 500, 2200), t - .24, .10, -.5 + .16 * i) for i, t in enumerate(stp)]; X.add(buzz(), stay.at(4) + .10, .11, .3); X.add(in_cave(filt(crackle(.55, 70), 3800), .8), stp[3] + .10, .16, .3); M.add(tuba(61.7, .5), stay.at(4) - .02, .14); pizz(shot('s_feel')[0] + .02, (123.5, 0, 146.8, 0, 185.0, 0, 146.8, 0, 123.5, 0, 146.8, 0, 185.0, 0, 196.0), .135, .16)
a, b = shot('s_sit'); X.add(thump(74), a + .24, .46); X.add(rub(.30, 260, 1500), a + .04, .16); q = stay.at(11); X.add(stone(520, .12, 9), q, .42); [X.add(stone(700 + 90 * (i % 3), .06, i + 10), q + .05 + .055 * i, .20 - .025 * i, -.1 - .08 * i) for i in range(5)]
a, b = shot('s_pit'); [X.add(in_cave(stone(680 - 110 * i, .12, i + 1), .30 + .14 * i, d=3.2, tau=(.16, .22, .40, .95)[i], lo=6000 - 800 * i), a + h, .52 * .76 ** i, (-1) ** i * .35) for i, h in enumerate(E.HITS)]      # and then nothing. It never lands
# ---- hello ----
a, b = shot('s_yell'); X.add(gasp(.32, 2), yell.at(3) - .36, .16); i = int((yell.at(3) - yell.t0 - .02) * SR); X.add(cave(vox['yell'][i:], d=2.8, tau=.75), yell.at(3) - .02, .62)
a, b = shot('s_e1'); pad_(e1.t0, b, (123.5, 185.0, 246.9), .06, 900, .5, .5)
a, b = shot('s_nice'); X.add(ding(1174.7), a + .06, .055); q = just.at(4); M.add(reverb(shimmer((587.3, 740.0, 880.0, 1174.7, 1480.0), .045, .9), 1.4, .4, 8000, .5), q - .06, .050); X.add(pop(520), q + .02, .24, .3); song(q + .02, .19, 1, 0, 'reed', 'mbox', .135, b + .1, major=True, far=.5); X.add(heartbeat(1.25), q + .55, .16, .3); X.add(heartbeat(1.25), q + 1.15, .16, .3)
# ---- three. And one more ----
a, b = shot('s_wh'); pizz(a + .06, (123.5, 0, 146.8, 0, 185.0, 0, 146.8, 0), .16, .17); q = wh.at(4) - .10; X.add(whoosh(.30), q, .17); X.add(jingle(.4, 3), q + .24, .22); M.add(reverb(shimmer((1174.7, 1480.0, 1760.0, 2349.3), .05), 1.4, .5, 9000, .6), q + .24, .055)
a, b = shot('s_blow'); [M.add(drum(70, .5), a + .10 + .40 * i, .20) for i in range(4)]; pad_(a, B3[0] - .06, (61.7, 92.5, 123.5), .15, 560, .2, .06); X.add(gasp(.20), max(wh.t1, B3[0] - .19), .20); [X.add(in_cave(peawhistle(.22, seed=i + 1), .20 if i < 2 else .36, d=1.6 if i < 2 else 2.4, tau=.16 if i < 2 else .50, lo=6500, seed=44), t, .30) for i, t in enumerate(B3)]
[X.add(in_cave(peawhistle(.22, 3150, seed=i + 1), .40 if i < 2 else .62, d=1.8 if i < 2 else 2.6, tau=.18 if i < 2 else .55, lo=4600, seed=45), t, .20, .55) for i, t in enumerate(B4[:3])]
o = B4[3]; X.add(in_cave(peawhistle(.70, 2000, 32, 7, .09, .40), .38, d=3.0, tau=.80, lo=4200, seed=46), o, .46, -.6); X.add(boom(1.3, 41), o + .02, .30); X.add(filt(growl(.8, 24, 30, .1, 8), 420), o + .10, .22, -.5); lid_(o + .30, .12)
a, b = shot('s_only'); pad_(a - .1, b + .1, B2, .21, 480, .4, .15, .012); lid_(a + .56, .13); M.add(tuba(61.7, .34), four.at(3) + .02, .26); M.add(tuba(58.3, .60), four.at(3) + .36, .26); X.add(heartbeat(), a + 1.2, .22)
# ---- midnight ----
ticks(bag.t0 - .13, 7, .038); a, b = shot('s_cold'); X.add(chatter(int((b - a) / .085), .085, 4), a + .10, .20); t_ = T(b - a); M.add((reed(246.9, b - a) + reed(261.6, b - a) * .7)[:len(t_)] * (.55 + .45 * np.sin(2 * np.pi * 11.8 * t_)) * adsr(b - a, .1, .1), a, .055); X.add(filt(white(b - a), [500, 1800], 'band') * adsr(b - a, .3, .3), a, .030)
a, b = shot('s_bag'); pk = bag.at(8) - .12; X.add(crinkle(pk + .35 - a, 3, .05), a + .08, .24, -.15); X.add(crinkle(pk + .25 - a, 7, .10), a + .16, .15, .3); X.add(crinkle(.5, 9), pk + .5, .10); X.add(slide_whistle(360, 900, .55), a + .28, .045); X.add(pop(600), pk + .20, .24); song(pk + .22, .13, 1, 3, 'reed', 'pluck', .15, b + .05, major=True, far=.2)
a, b = shot('s_true'); X.add(flutter(.22, 24), a, .20); X.add(click(1600), a + .02, .20); [(X.add(ding(f), a + .10 + .24 * i, .085) if f else X.add(buzz(), a + .10 + .24 * i, .085)) for i, f in enumerate((1174.7, 0, 1480.0))]; pizz(a + .84, (293.7, 370.0, 440.0, 587.3), .12, .12)
# ---- 3 AM ----
ticks(three.t0 - .16, 7, .034); a, b = shot('s_three'); [X.add(in_cave(snoring(.61, i + 1), .22, d=1.8, tau=.4), a + .15 + .78 * i - .20, .24, -.15) for i in range(3)]; song(a + .10, .26, 1, 0, 'mbox', None, .085, e2.t0 - .10, .5, low=False)
a, b = shot('s_hello'); q = e2.t0 + .16; X.add(boom(1.2, 50), q, .34); M.add(sum(glass(f, 1.6) for f in (1864.7, 1975.5, 2093.0)) * adsr(1.6, .01, 1.2), q, .022); M.add(tuba(61.7, .4), q, .20); M.add(tuba(65.4, .4), q, .14); X.add(crinkle(.34, 8), q + .02, .22); lid_(q + .01, .22, 900); lid_(e2.t0 + .75, .10)
a, b = shot('s_didnt'); pad_(a - .1, b, B2, .22, 460, .3, .10, .012); X.add(clap(), a + .20, .22); X.add(thump(130), a + .20, .30); lid_(a + .95, .13); M.add(glass(1975.5, 2.0) * np.clip(T(2.0) / 1.6, 0, 1), a, .016); X.add(crinkle(.24, 9), a + .06, .12)
# ---- not a sound: everything stops, also the music ----
a, b = shot('s_move'); X.add(crinkle(.36, 11), a + .03, .24); X.add(crinkle(.10, 12), a + .60, .08)
a, b = shot('s_breathe'); X.add(gasp(.30, 4), a - .10, .40); X.add(pop(260), a + .15, .20)
a, b = shot('s_sound'); f = quiet.at(11) - .16; X.add(sweep(1500, 620, .46, 1.3) * adsr(.46, .05, .02), f - .46, .030); X.add(filt(plip(620), 1400), f - .005, .34); X.add(filt(clap(), 900), f, .16)
[X.add(heartbeat(1, i + 1, .22, 380), t, .74 + .05 * i, -.12) for i, t in enumerate(E.BEAT1) if t < sun.t0 - .3]; [X.add(heartbeat(1.22, i + 5, .22, 340), t, .58 + .05 * i, .62) for i, t in enumerate(E.BEAT2) if t < sun.t0 - .3]      # she has one too
# ---- a little light ----
a, b = shot('s_crack'); g0 = sun.t0 + .30; pad_(g0, sun.at(19) - .10, (73.4, 146.8, 220.0, 293.7, 370.0), .25, 1700, 1.6, .25); M.add(reverb(shimmer((880.0, 1174.7, 1480.0, 1760.0, 2349.3), .16, 1.4), 2.0, .6, 9000, .7), g0 + .1, .040, .2); [X.add(in_cave(filt(chirps(i + 1, 3500 + 140 * i), 5200), .30, d=1.6, tau=.30, lo=5200), sun.at(2) + .1 + .72 * i, .050, (.3, .5, .1)[i % 3]) for i in range(4)]
song(sun.at(2) - .04, .235, 2, 0, 'flute', 'mbox', .16, sun.at(19) - .14, major=True, low=False)
a, b = shot('s_fall'); M.add(reverb(shimmer((2349.3, 1760.0, 1480.0, 1174.7, 880.0, 740.0, 587.3), .17, 1.2), 1.8, .5, 9000, .6), a + .10, .036); X.add(whoosh(1.4), a + .1, .030)
q = sun.at(19) - .02; [M.add(pluck(f, .6, 2800), q + .09 * i, .20, -.2) for i, f in enumerate((293.7, 370.0, 440.0))]; M.add(bass(73.4, .5), q, .22); X.add(ding(1174.7), q + .27, .045)      # boots: do, re, mi
q0, q1 = sun.at(20) - .02, sun.at(26) - .06; k = 9; [M.add(pluck(f, .3, 1700), q0 + (q1 - q0) * i / k, .13, -.4 + .1 * i) for i, f in enumerate((146.8, 164.8, 174.6, 196.0, 207.7, 220.0, 233.1, 246.9, 261.6))]
q = q1 + .02; [M.add(in_cave(mbox(f, 1.3), .4, d=1.8, tau=.5, lo=7000), q + .11 * i, .115, .45) for i, f in enumerate((587.3, 740.0, 932.3))]; X.add(boom(.9, 56), q, .24); lid_(q + .62, .15); lid_(q + .78, .12)      # another pair: the same three notes, an octave up, and not quite
# ---- so you are ----
a, b = shot('s_she'); lid_(she.t1 + .04, .15); lid_(she.t1 + .16, .13, 1420); X.add(filt(white(.12), [900, 5000], 'band') * decay(.12, .03, .01), HA1[0] - .17, .12, -.2); X.add(filt(white(.10), [1400, 6500], 'band') * decay(.10, .03, .01), HA2[0] - .15, .08, .3)
HA0 = HA1[0]; X.add(reverb(laughter(HA1, 'him', 3), 1.2, .30, 4600, .14, 47), HA1[0] - .16, .50, -.28); X.add(reverb(laughter(HA2, 'her', 4), 1.2, .30, 4600, .14, 48), HA2[0] - .16, .60, .34)
lead = HA1[0] - .10; bt = .168; y = together(bt, 6); L_ = int((laugh.at(12) + .04 - lead) * SR); y = np.stack([tape_stop(y[:L_, i], .30) for i in (0, 1)], 1); M.add(y, lead, .29)
[X.add(crinkle(laugh.at((12, 15)[k]) - HA0 - .1, 20 + k), HA0 + .05, .075, (-.35, .35)[k]) for k in (0, 1)]
# the third one laughs with both their voices, a good deal lower. It has been laughing since "the whole cave"
cuts = [laugh.at(12) - .1, laugh.at(15), end.t0 - .1, TOT + 1]; lev = (.24, .42, .74, .80); done = 0
low = laughter(HA3, 'deep', 5); lt = HA3[0] - .16 + np.arange(len(low)) / SR; e_ = smooth(np.select([lt < c for c in cuts], lev), .05) * (1 + .35 * np.clip((lt - end.t1) / 1.4, 0, 1)); wet = np.where(lt < end.t0 - .1, .34, .20); w = cave(low * wet, d=2.6, tau=.50, lo=2800, seed=49); w[:len(low)] += low[:, None]; pan = -.42 * (1 - np.clip((lt - laugh.at(15)) / 1.6, 0, 1)); ee = np.concatenate([e_, np.full(len(w) - len(e_), e_[-1])]); pp = np.concatenate([pan, np.zeros(len(w) - len(pan))]); w *= ee[:, None]; w[:, 1] *= 1 + pp; X.add(w, HA3[0] - .16)
a, b = shot('s_youstop'); lid_(laugh.at(12) + .24, .13); pad_(laugh.at(12) + .30, end.t0 + .1, B2, .15, 520, 1.6, .4, .012); a, b = shot('s_shestops'); lid_(laugh.at(15) + .24, .12); lid_(laugh.at(15) + .34, .10, 1420); X.add(heartbeat(), laugh.at(15) + .62, .26, -.2); X.add(heartbeat(1.16), laugh.at(15) + 1.0, .22, .3)
a, b = shot('s_end'); pad_(a, TOT, (61.7, 65.4, 92.5, 123.5), .10, 520, .3, .02, .014); q = end.at(2) - .05; X.add(deep_groan(1.7, 58, 40, 3, .4), q, .07); X.add(filt(rub(1.3, 120, 900), 700), q, .06); X.add(filt(crackle(1.0, 40), 1800), q + .05, .07); X.add(boom(1.0, 46), q + .02, .14)
for Q in (V, M, X, B): f0 = np.ones(n); f0[int((TOT - .115) * SR):] = 0; Q.b *= np.clip(smooth(f0, .004), 0, 1)[:, None]      # in the middle of a laugh
clear_words(E, V, M, X, B, more={'hook': 11, 'end': 11, 'title': 9, 'laugh': 8.5, 'she': 11, 'call': 9, 'e1': 10, 'yell': 9, 'four': 10, 'didnt': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'ep15', V, M, X, B)
