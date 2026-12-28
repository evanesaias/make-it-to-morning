from sound_more import *
import gg120 as E
# GG120. Elevator music that has given up: vibes, a double bass, a brush. The yell cuts it off. Then a detective film in a hurry: walking bass, a reed, finger snaps, one more player with every suspect. Nothing at all after the confession. At floor two the elevator music comes back as if nothing had happened.
def shout(x): y = x + .55 * filt(x, 1500, 'high'); return np.tanh(y / (np.abs(y).max() + 1e-6) * 2.5)
def speaker(x): return .8 * filt(filt(x, 260, 'high'), 5200) + .2 * x
EFFECT.update(man=shout, lady=shout, greg=shout, lift=speaker); LOUD = E.butt.t0
GAIN.update(man=1.10, lady=1.08, greg=1.14, cop=1.06, lift=1.02)
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); one, who, fall, sick, dog_, old, baby_, meet, look_at, conf, butt, you_, floor_ = [E.L[k] for k, _, _ in E.PLAN]; vox = put_voices(E, V)
at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}
LM = (698, 0, 880, 784, 0, 698, 587, 0, 659, 0, 784, 698, 0, 659, 523, 0, 587, 0, 698, 659, 0, 587, 466, 0, 523, 587, 659, 0, 698, 0, 0, 0); LB = (87.3, 130.8, 98.0, 73.4, 65.4, 98.0, 58.3, 65.4)
def muzak(a, b, k0=0, e=.150, g=1.0):
    t, k = a, k0
    while t < b - .05:
        j = k % 32
        if LM[j]: M.add(vibes(LM[j], .55), t, .15 * g, .15)
        if j % 4 == 0: M.add(upright(LB[j // 4], .4), t, .46 * g)
        if j % 4 == 2: [M.add(epiano(c, .4), t, .05 * g, -.25) for c in (349.2, 440.0, 523.3)]
        M.add(brush(.05), t, (.09 if j % 2 else .05) * g, .3); t += e; k += 1
NB = (73.4, 87.3, 98.0, 103.8, 110.0, 103.8, 98.0, 87.3, 73.4, 87.3, 98.0, 110.0, 130.8, 123.5, 110.0, 82.4); NM = {0: 587, 3: 698, 6: 831, 8: 784, 14: 698, 16: 587, 19: 698, 22: 880, 24: 831, 27: 784, 30: 554}
def noir(a, b, n=1, k0=0, e=.112, g=1.0):
    t, k = a, k0
    while t < b - .04:
        if k % 2 == 0: M.add(upright(NB[(k // 2) % 16], .24), t, .58 * g)
        if k % 4 == 2: M.add(snap(), t, .20 * g, -.3)
        M.add(brush(.04), t, (.10 if k % 2 else .06) * g, .3); f = NM.get(k % 32)
        if f and n > 1: M.add(reed(f / 2, .2), t, .20 * g, .2); n > 2 and M.add(vibes(f, .3), t, .09 * g, -.2)
        if n > 2 and k % 16 in (0, 6): [M.add(reed(c, .09), t, .08 * g, .35) for c in (293.7, 349.2, 415.3)]
        t += e; k += 1
    return k
def hit(t, f=73.4, g=.28, b=.42): M.add(orch_hit(f, .5), t, g); X.add(boom(.7, 50), t, b)
B.add(lift_hum(TOT, 46, .3), 0, .07); muzak(0, at['s_who'][0] - .03); a = one.at(5) - .05; toot_ = squeaky(.30, 300, 4) if 0 else honk(190, .30, 2); X.add(filt(toot_, 1500), a, .42); X.add(toot(392, .10), a + .26, .03); X.add(hiss(.5), a + .15, .05)
a, b = at['s_packed']; X.add(gasp(.3), a + .30, .13, -.4); X.add(gasp(.3, 3), a + .42, .12, .4); a, b = at['s_who']; X.add(rewind(vibes(698.0, .5), .2), a - .10, .08); hit(a, 73.4, .28, .5)
a, b = at['s_shake']; X.add(thunder(.8, 3, .3), a, .16); X.add(crackle_ice(.5), a + .1, .12); a, b = at['s_fall']; c = fall.at(4) - .05; X.add(crunch(.4), c, .46); X.add(slide_whistle(1000, 300, .22), c, .06); X.add(thump(44), c + .22, 1.0); X.add(boom(1.0, 46), c + .22, .6); [X.add(stone(300 + 90 * (i % 5), .12, i % 5 + 1), c + .15 + .06 * i, .16, (-.5, .5)[i % 2]) for i in range(10)]
a, b = at['s_nobody']; hit(a, 65.4, .24, .4); X.add(flutter(.3), a + .02, .05); k = noir(a + .02, at['s_dogin'][0], 1); a, b = at['s_point']; X.add(whoosh(.18), a + .02, .20); X.add(whoosh(.18), a + .7, .18)
a, b = at['s_dogin']; X.add(pop(260), a + .03, .22); X.add(panting(.5), a + .1, .12); k = noir(a, at['s_old'][0], 2, k); a, b = at['s_sniff']; [X.add(bigsniff(.20, i % 3 + 1), a + .16 + .33 * i, .30, (-.4, -.4, 0, 0, .4, .4)[i % 6]) for i in range(6)]
a, b = at['s_old']; hit(a, 87.3, .26, .42); X.add(whoosh(.2), a + .1, .16); X.add(knock(200, .2), b - .20, .35); k = noir(a + .02, at['s_copeyes'][0], 3, k); a, b = at['s_plant']; X.add(slide_whistle(700, 260, .35), baby_.at(2) - .12, .05); X.add(clunk(200, .5), baby_.at(2) + .22, .45); X.add(leaves(.5), baby_.at(2) + .10, .24)
a, b = at['s_baby']; X.add(ringtone(1), a - .05, .04); X.add(clack(.2) if 0 else click(900), a + .05, .3); a, b = at['s_meet']; hit(a, 98.0, .18, .25); X.add(sniff(2), meet.t1 + .02, .14)
# ---- he looks at you ----
a, b = at['s_copeyes']; [M.add(upright(f, .5), a + .02 + .36 * i, .5) for i, f in enumerate((73.4, 69.3, 65.4))]; X.add(lampclick(), at['s_cooked'][0] - .02, .30); a, b = at['s_crack']; [X.add(heartbeat(1.0), at['s_cooked'][0] + .1 + .42 * i, .34) for i in range(4)]; X.add(sizzle(1.6), at['s_cooked'][0], .06); X.add(reverse_swell(orch_hit(146.8, .5), 1.2), conf.t0 - 1.25, .20); [M.add(string(587.3 * 2 ** (i / 12), .16, .8), a + .05 + .085 * i, .16) for i in range(14)]
a, b = at['s_conf']; hit(a, 110.0, .28, .5); a, b = at['s_ifart']; hit(a, 82.4, .32, .55); X.add(cave(filt(white(.05), 2000), 1.0) * .2, b, .0)
# ---- nothing. Somebody blinks. ----
a, b = at['s_all']; X.add(plip(760), a + .55, .09); X.add(whine(.22, 760), a + .82, .05); a, b = at['s_panel']; [X.add(ding(880 * 2 ** ((0, 2, 4, 5, 7, 9, 11, 12)[i % 8] / 12)), a + .06 + .10 * i, .040) for i in range(14)]
a, b = at['s_you']; hit(a, 69.3, .30, .55); X.add(gasp(.4), a + .02, .18); X.add(gasp(.4, 4), a + .08, .16, .5)
a, b = at['s_doors']; muzak(a + .20, TOT, 0, .150, .80); X.add(liftding(1), a + .02, .24); X.add(liftdoor(.5), a + .12, .30); X.add(bigsniff(.25, 2), floor_.t0 + .95, .22); X.add(footsteps(.5, 8, 4), floor_.t0 + 1.2, .30, .4); a, b = at['s_corner']; X.add(whine(.3, 560), a + .1, .05)
a, b = at['s_grin']; [X.add(ding(988), a + .17 + .349 * i, .09, -.3) for i in range(5)]; [X.add(knock(320, .1), a + .17 + .349 * i, .22, -.3) for i in range(5)]
M.b *= .62
clear_words(E, V, M, X, B, more={k: 10 for k in E.L}); shot_levels(E, V, M, X, B); mixdown(E, 'gg120', V, M, X, B)
