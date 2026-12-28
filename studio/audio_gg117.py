from sound_more import *
import gg117 as E
# GG117. A galop that is far too fast: tuba, snare, xylophone-like bells and a reed, a hit on every zoom. It stops dead twice: for the lamp, and for "you too". At the party everybody has a party horn.
def shout(x):
    """Somebody yells: more bite, more push, a small room behind."""
    y = x + .55 * filt(x, 1500, 'high'); y = np.tanh(y / (np.abs(y).max() + 1e-6) * 2.6); return y
EFFECT['horse'] = shout; EFFECT['waiter'] = shout; GAIN['horse'] = 1.12; GAIN['waiter'] = 1.08; GAIN['lamp'] = 1.0
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); meal, what, cry, flip, door, who, point, blame, lamp, wall, taxi_, back_, cake_, happy, party, say, get = [E.L[k] for k, _, _ in E.PLAN]; vox = put_voices(E, V)
at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}
MEL = (784, 740, 784, 988, 880, 784, 740, 659, 740, 659, 740, 880, 784, 740, 659, 587, 659, 622, 659, 784, 740, 659, 587, 523, 587, 659, 740, 880, 784, 0, 784, 0); BAS = (98.0, 73.4, 98.0, 73.4, 110.0, 73.4, 98.0, 73.4)
def galop(a, b, n=3, e=.098, k0=0, up=1.0, g=1.0):
    t, k = a, k0
    while t < b - .03:
        j = k % 32; f = MEL[j] * up
        if f: M.add(vibes(f, .22), t, .13 * g, .2); n > 1 and M.add(reed(f / 2, .085), t, .12 * g, -.25)
        if j % 4 == 0: M.add(tuba(BAS[j // 4] * up / 1, .14), t, .42 * g); M.add(drum(72, .14), t, .22 * g)
        if j % 4 == 2: M.add(gated(.07), t, .16 * g, .1); n > 2 and M.add(clap(), t, .13 * g, -.3); [M.add(reed(c * up, .07), t, .06 * g, .3) for c in (246.9, 293.7, 392.0)]
        n > 2 and j % 2 and M.add(brush(.04), t, .07 * g, .35); t += e; k += 1
    return k
def hit(t, f=98.0, g=.34, b=.45): M.add(orch_hit(f, .5), t, g); X.add(boom(.7, 52), t, b)
def bricks(t, n=18, g=.30, s=1): r = np.random.default_rng(s); [X.add(stone(260 + 500 * r.random(), .12, i % 5 + 1), t + r.uniform(0, .55), g * r.uniform(.3, 1), r.uniform(-.6, .6)) for i in range(n)]
B.add(crowd(meal.t1, 8), 0, .02); [M.add(uke(f, .4), .05 + .24 * i, .16) for i, f in enumerate((392.0, 493.9, 587.3, 493.9, 392.0, 493.9))]
a, b = at['s_what']; hit(a, 98.0, .30, .50); X.add(whoosh(.2), a - .16, .22); a, b = at['s_cry']; k = galop(a, at['s_lamp'][0] - .02, 3); X.add(splashing(b - a, 1.4), a, .20); X.add(bigbaby(.8), a + .10, .10, .3)
a, b = at['s_clap']; [X.add(clap(), a + .04 + i * .185, .44, (-.1, .1)[i % 2]) for i in range(int((b - a) / .185))]; X.add(ding(1568), a, .06)
a, b = at['s_flip']; c = flip.at(2); X.add(whoosh(.45), c - .05, .34); X.add(dishes(.7, 22), c + .25, .24); X.add(dishes(.7, 22, 5), c + .85, .30, -.3); X.add(clunk(120, .6), c + 1.10, .36, .3); a, b = at['s_loves']; hit(a, 130.8, .16, .20); X.add(shimmer((784, 988, 1175, 1568)), a + .05, .06)
a, b = at['s_door']; X.add(fist_on_door(1.0), a - .02, .5); X.add(doorslam(.8), a + .06, .60); X.add(crunch(.3), a + .10, .30); hit(a + .06, 73.4, .28, .5); a, b = at['s_manager']; X.add(hooves(.5, 260), a, .18); X.add(snort(.3), door.t1 + .02, .16)
a, b = at['s_who']; hit(a, 65.4, .20, .35); a, b = at['s_point']; [X.add(whoosh(.14), a + .03 * i, .13, (-.7, .7)[i % 2]) for i in range(6)]; hit(a + .18, 110.0, .20, .2); a, b = at['s_soup']; X.add(squeaky(.18, 1500), a + .05, .10); hit(a, 123.5, .16, .1)
a, b = at['s_panic']; X.add(gulps(1), a + .30, .20); X.add(whoosh(.16), blame.at(5) - .08, .22)
# ---- nothing, for the lamp ----
a, b = at['s_lamp']; B.add(mains(b - a, 60.0, .6), a, .035); X.add(lampclick(), a + .04, .20); X.add(smallcough(), lamp.t1 + .28, .12, -.5)
a, b = at['s_aura']; X.add(power_down(.7, 240), a + .05, .16); X.add(buzz()[:int(.4 * SR)], a + .55, .07); k = galop(at['s_wall'][0] + .10, at['s_corner'][0] - .02, 3, .088, 0, 1.122); a, b = at['s_wall']; X.add(boom(1.2, 48), a + .10, .75); X.add(crunch(.4), a + .10, .45); bricks(a + .14)
a, b = at['s_run']; X.add(footsteps(b - a, 9, 4), a, .24); B.add(motor(at['s_corner'][0] - a, 44, 70), a, .16); X.add(horn(.5), a + .45, .17, .3); X.add(horn(.7), back_.t1 + .02, .12); a, b = at['s_cab']; [X.add(clap(), a + .05 + .185 * i, .24, -.4) for i in range(3)]; a, b = at['s_ninety']; X.add(squeal(.6), a + .05, .10); hit(a, 98.0, .14, .25)
# ---- the corner ----
a, b = at['s_corner']; X.add(brakes(.6), a - .02, .16); [M.add(tuba(f, .30), a + .15 + .42 * i, .44) for i, f in enumerate((49.0, 51.9, 49.0, 46.2, 43.7))]; X.add(heartbeat(1.0), a + .7, .26); X.add(rub(.4, 200, 1200), at['s_reach'][0] + .35, .12)
a, b = at['s_cake']; X.add(pop(300), a + .02, .40); X.add(cork(), a + .02, .30); [M.add(vibes(f, .9), a + .02 + .05 * i, .15) for i, f in enumerate((523.3, 659.3, 784.0, 1046.5, 1318.5))]; k = galop(at['s_happy'][0], at['s_eyes'][0] - .04, 3, .098, 0, 1.335)
for q, p in ((happy.t0 - .02, -.5), (happy.t1 + .02, .5), (party.t0 + .55, 0)): X.add(partyhorn(.45, 392.0), q, .10, p)
a, b = at['s_party']; X.add(shouting('gg117', 1.6), a, .12); X.add(firework(3, far=.5), a + .1, .12); a, b = at['s_love']; [X.add(clap(), a + .05 + .20 * i, .26) for i in range(5)]
a, b = at['s_eyes']; [M.add(pad(c, 1.2, .2, .4, 1800), a + i * .95, .30) for i, c in enumerate(((196.0, 246.9, 293.7, 392.0), (164.8, 246.9, 329.6, 392.0)))]; [M.add(string(f, 1.0, .5), a + .05 + .24 * i, .18) for i, f in enumerate((587.3, 659.3, 784.0, 740.0, 784.0, 988.0, 880.0)) if a + .05 + .24 * i < say.at(11) - .35]; X.add(sniff(2), a + .1, .06)
a, b = at['s_freeze']; X.add(plip(700), a + .42, .10); X.add(rewind(vibes(784.0, .5), .1)[:10] if 0 else tick(1300), a + .15, .12)
a, b = at['s_get']; hit(a + .06, 65.4, .34, .6); galop(a + .10, TOT, 3, .080, 0, 1.122, 1.1); X.add(footsteps(b - a - .1, 13, 5, many=5), a + .1, .30); X.add(horn(.6), a + .9, .10, .5); X.add(shouting('gg117', 1.4, seed=8), a + .75, .12)
M.b *= .62
clear_words(E, V, M, X, B, more={k: 10 for k in E.L}); shot_levels(E, V, M, X, B); mixdown(E, 'gg117', V, M, X, B)
