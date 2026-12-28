from sound_more import *
import gg118 as E
# GG118. A nervous sneaking bassoon while he types, then a polka in minor that gains a player with everything in the kitchen that joins the fight. "Shut the f*ck up" cuts it off, and the silence is the joke. One small fanfare, four dollars, and a boo.
def shout(x): y = x + .55 * filt(x, 1500, 'high'); return np.tanh(y / (np.abs(y).max() + 1e-6) * 2.6)
def mega(x): y = filt(filt(x, 500, 'high'), 3600); y = np.tanh(y / (np.abs(y).max() + 1e-6) * 3.0); return y
EFFECT['kevin'] = shout; EFFECT['greg'] = shout; EFFECT['booer'] = shout; GAIN.update(kevin=1.1, greg=1.18, booer=1.05, toaster=1.02, bank=1.0)
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); bad, num, boo, toast, since, sec, type_, shrimp_, cat_, fridge, kev, war, shut, acc, in_, boo2 = [E.L[k] for k, _, _ in E.PLAN]; vox = put_voices(E, V)
at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}
MEL = (440, 0, 440, 494, 523, 0, 440, 0, 659, 0, 659, 698, 659, 587, 523, 0, 587, 0, 587, 659, 587, 523, 494, 0, 523, 494, 440, 415, 440, 0, 440, 0); BAS = (110.0, 82.4, 110.0, 82.4, 73.4, 110.0, 82.4, 110.0)
def polka(a, b, n=2, e=.108, k0=0, up=1.0, g=1.0):
    t, k = a, k0
    while t < b - .03:
        j = k % 32; f = MEL[j] * up
        if f: M.add(bassoon(f / 2, .09), t, .28 * g, .1); n > 2 and M.add(reed(f, .09), t, .13 * g, -.3); n > 3 and M.add(vibes(f * 2, .2), t, .09 * g, .3)
        if j % 4 == 0: M.add(upright(BAS[j // 4] * up, .2), t, .44 * g); n > 2 and M.add(tuba(BAS[j // 4] * up / 1, .14), t, .32 * g)
        if j % 4 == 2: M.add(snap() if n < 3 else clap(), t, .15 * g, -.2); [M.add(uke(c * up, .14), t, .09 * g, .3) for c in (261.6, 329.6, 440.0)]
        n > 2 and j % 2 and M.add(brush(.04), t, .07 * g, .35); n > 3 and j % 8 == 0 and M.add(drum(70, .16), t, .26 * g); t += e; k += 1
    return k
def hit(t, f=110.0, g=.30, b=.4): M.add(orch_hit(f, .5), t, g); X.add(boom(.7, 52), t, b)
def keys(a, b, r=11, g=.18, s=1): r_ = np.random.default_rng(s); [X.add(click(1100 + 500 * r_.random()), a + i / r + r_.uniform(0, .03), g * r_.uniform(.6, 1)) for i in range(int((b - a) * r))]
B.add(mains(shut.t0, 60.0, .5), 0, .008); [M.add(fm(f, .2, 1.6), bad.at(4) + d, .10) for f, d in ((311.1, .36), (233.1, .50))]; X.add(buzz()[:int(.35 * SR)], bad.t1 + .02, .05)
a, b = at['s_num']; k = polka(a + .02, at['s_boo'][0] - .02, 1); keys(num.at(4), b)
a, b = at['s_boo']; X.add(ding(1975), a - .02, .16); X.add(boing(210, .5), a + .02, .20); X.add(clank(420, .3), a, .10)
a, b = at['s_toast']; polka(a + .05, at['s_since'][0] - .25, 1, .108, 8); a, b = at['s_since']; X.add(smallcough(), since.t1 + .12, .06)
a, b = at['s_sec']; M.add(vibes(784.0, .8), a, .12); M.add(vibes(1046.5, .8), a + .10, .12); a, b = at['s_types']; polka(a, at['s_climb'][0], 2, .108, 0); keys(a, b, 15, .24, 3)
a, b = at['s_climb']; X.add(slide_whistle(400, 1150, .5), a + .04, .05); X.add(clunk(260, .3), a + .55, .30); X.add(squeal(.4, f=2100), type_.t1 - .20, .06)
a, b = at['s_mega']; hit(a, 146.8, .22, .35); a, b = at['s_shrimp']; X.add(gasp(.4), a + .55, .22); [M.add(vibes(f, .9), a + .04 + .09 * i, .10) for i, f in enumerate((523.3, 494, 440, 349.2))]
a, b = at['s_cat']; c = cat_.at(2); X.add(slide_whistle(1100, 420, .30), c, .04); X.add(dishes(.6, 16), c + .33, .34); a, b = at['s_catface']; hit(a, 73.4, .24, .4); X.add(gatorhiss(.8), a + .10, .10); [X.add(tick(1500), a + .15 + .25 * i, .0) for i in range(3)]
a, b = at['s_fridge']; X.add(clunk(180, .4), fridge.at(2) - .06, .34); X.add(creak(.5, 200, 330), fridge.at(2), .07); X.add(hiss(.8), fridge.at(2) + .05, .10); X.add(thump(48), fridge.at(7) + .24, .95); X.add(clank(240, .5), fridge.at(7) + .24, .14); a, b = at['s_tuesday']; X.add(chatter(14, .075), a + .05, .16); X.add(chatter(6, .08, 2), a + 1.05, .14)
a, b = at['s_kev']; hit(a, 98.0, .26, .45); k = polka(at['s_shoot'][0], at['s_shut'][0] - .02, 4, .096, 0, 1.0, 1.05)
a, b = at['s_shoot']; [(X.add(boing(260 + 30 * i, .3), a + .05 + .2 * i, .16, (-.4, .4)[i % 2]), X.add(whoosh(.18), a + .08 + .2 * i, .14)) for i in range(int((b - a) / .2))]; a, b = at['s_bag']; [X.add(whoosh(.14), a + .04 + .24 * i, .26) for i in range(2)]; X.add(meow(430, .4), a + .05, .10)
a, b = at['s_blender']; B.add(toymotor(shut.t0 - a, 160, 230), a, .10); X.add(growl(1.0, 60, 80), a + .1, .12); a, b = at['s_war']; X.add(shouting('gg118', 1.8), a, .10); [X.add(clank(300 + 60 * i, .3), a + .15 + .31 * i, .14, (-.5, .5)[i % 2]) for i in range(5)]; X.add(reverse_swell(orch_hit(110.0, .5), .7), shut.t0 - .75, .16)
a, b = at['s_shut']; X.add(boom(1.0, 46), a + .02, .34)
# ---- nothing. One slice of toast comes down. ----
a, b = at['s_freeze']; X.add(crunch(.10), a + .42, .16, .3); a, b = at['s_acc']; X.add(plip(900), a + .10, .05)
[M.add(vibes(f, 1.0), acc.t1 + .02 + .07 * i, .11) for i, f in enumerate((523.3, 659.3, 784.0, 1046.5))]; a, b = at['s_in']; [M.add(tuba(f, .16), a + .02 + .15 * i, .34) for i, f in enumerate((130.8, 98.0, 130.8, 98.0))]; X.add(partyhorn(.4, 392.0), in_.at(3) + .30, .05); a, b = at['s_four']; X.add(kaching(), in_.t1 + .02, .20); X.add(power_down(.7, 200), in_.t1 + .20, .10)
a, b = at['s_boo2']; X.add(ding(1975), a - .02, .18); X.add(boing(180, .6), a + .02, .20)
M.b *= .62
clear_words(E, V, M, X, B, more={**{k: 10 for k in E.L}, 'in': 15}); shot_levels(E, V, M, X, B); mixdown(E, 'gg118', V, M, X, B)
