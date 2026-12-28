from audio_freeze import *
import gg12 as E
# GG12. A small lazy office tune on uke, upright and finger snaps for the day off. The same tune on a wheezing organ for the funeral, half as fast. Nothing under "sick once", "nobody" and the last look. A bright brass-and-vibes version for the new job.
ep = 'gg12'; EFFECT.update(narrator=tight, deep=deep); GAIN.update(narrator=1.0, deep=1.12); TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); L = E.L; w = E.w; put_voices(E, V); at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; s = lambda n: at[n][0]
MEL = (0, None, 4, 7, None, 9, 7, None, 4, None, 5, 4, 2, None, None, None, 2, None, 5, 9, None, 11, 9, None, 7, None, 4, 2, 0, None, None, None); BAS = (0, 9, 2, 7); R = 261.6; F = lambda n: R * 2 ** (n / 12)
def lazy(a, b, k=0, e=.172, g=1.0, lead=uke):
    t = a
    while t < b - .05:
        j = k % 32; m = MEL[j]
        if m is not None: M.add(lead(F(m + 12 * (lead is vibes)), .6), t, .17 * g, .2)
        if j % 4 == 0: M.add(upright(F(BAS[j // 8] - 24 + (7 if j % 8 == 4 else 0)), .35), t, .44 * g)
        if j % 4 == 2: M.add(snap(), t, .12 * g, -.3); [M.add(uke(F(BAS[j // 8] + q), .2), t, .05 * g, -.2) for q in (4, 7)]
        M.add(brush(.04), t, (.07 if j % 2 else .04) * g, .3); t += e; k += 1
    return k
def organ(a, b, k=0, e=.30, g=1.0):
    t = a
    while t < b - .1:
        j = k % 32; m = MEL[j]; m = m if m is None else m - (m in (4, 9, 11))
        if m is not None: M.add(reed(F(m), min(e * 1.7, b - t)), t, .15 * g, .1)
        if j % 8 == 0: d = min(e * 8, b - t); [M.add(pad((F(q - 12),), d, .10, .3, 900), t, .12 * g) for q in ((0, 3, 7), (-4, 0, 3), (2, 5, 8), (-5, -1, 2))[j // 8]]; M.add(bass(F(BAS[j // 8] - 24), .8), t, .20 * g)
        t += e; k += 1
    return k
k = lazy(0, s('s_yeah') - .02); k = lazy(s('s_soup'), s('s_soups'), k); k = lazy(s('s_soups') + .9, s('s_wrote') + .9, k); organ(s('s_quiet'), s('s_think') - .05, 0, .26, .8); k = lazy(s('s_think'), s('s_staple') - .15, k); k = lazy(s('s_walk'), s('s_funeral') - .12, 0, .150, 1.25, vibes)
q = organ(s('s_funeral') + .25, s('s_shit') - .05); q = organ(s('s_sneak'), s('s_notreally'), q, .27, .9); q = organ(s('s_sand'), s('s_once') - .15, q, .28, .9); organ(s('s_who'), s('s_nobody') - .05, 0, .28, .8); q = lazy(s('s_getup'), s('s_eyes') - .10, 0, .125, 1.1); organ(s('s_listen'), s('s_offer') - .1, 0, .24, .6); q = lazy(s('s_offer'), s('s_slow') - .02, 0, .140, 1.2, vibes); lazy(s('s_newbadge'), TOT, 0, .140, 1.2, vibes)
for key in E.DEEP: X.add(boom(.45, 44), L[key].t0 - .16, .15)
a = w('call', 'call') - .1; X.add(pickup(.25), a, .10) ; X.add(dtmf(770, 1336, .08), a + .05, .06); X.add(dtmf(852, 1209, .08), a + .17, .06); X.add(smallcough(1.0), s('s_cough') + .27 if 0 else L['cough'].t1 + .05, .26); X.add(neonhum(1.4, False), s('s_boss1'), .01); X.add(mumble(.5, 120), s('s_boss1') + .1, .04); X.add(whine(.4, 480), L['bad2'].t1 - .1, .06)
X.add(knocks(2), s('s_soup') - .02, .22); X.add(woodcreak(.5), s('s_soup') + .3, .08); [X.add(clink(1500 + 130 * (i % 4), i + 1), s('s_soups') + .02 + .075 * i, .13, -.5 + .1 * i) for i in range(11)]; X.add(bubbling(1.2, 12), s('s_soups') + .2, .05); X.add(crinkle(.3), s('s_card') + .02, .20); X.add(ding(1318), s('s_card') + .15, .06); [X.add(scribble(.3, 4 + i), s('s_linda') + .05 + .4 * i, .15) for i in range(3)]; X.add(crinkle(.25, 3), s('s_wrote'), .22); X.add(clunk(150, .4), w('card2', 'damn') - .02, .30)
B.add(rain_in(3.4), s('s_quiet'), .05); X.add(sniff(2), L['long'].t0 + 1.2 if 0 else s('s_howlong') + .85, .10); X.add(shimmer((784, 988, 1175)), s('s_think') + .05, .06); X.add(gull(1450, 2), s('s_think') + .35, .04); X.add(slurp(.5), L['long2'].t1 + .02, .22)
a = L['staple'].t1 - .28; X.add(slide_whistle(1100, 380, .30), a - .32, .05); X.add(clack(.2), a, .6); X.add(clunk(420, .3), a, .7); X.add(clunk(480, .2), a + .14, .34); X.add(crickets(.5), a + .25, .04); X.add(gasp(.4), s('s_staple') + .05, .08)
X.add(footsteps(1.8, 4, 2), s('s_walk'), .24); X.add(liftding(1), s('s_walk') + .02, .10); X.add(shimmer((1175, 1480, 1760)), s('s_great') + .05, .05); X.add(rewind(vibes(698.0, .5), .2), s('s_funeral') - .16, .10); X.add(orch_hit(65.4, .6), s('s_funeral'), .20); X.add(bell(130, 2.4), s('s_funeral') + .05, .14); X.add(gasp(.35), s('s_face') + .02, .10); X.add(drip(900), s('s_face') + .5, .10); X.add(drip(1050), s('s_face') + .8, .08); X.add(shutter(), s('s_shit') - .02, .30); X.add(splat(.5), s('s_shit') + .06, .10); X.add(squeaky(.2, 600), L['room2'].t1 + .08, .09)
[X.add(squeaky(.09, 900 + 150 * (i % 2)), s('s_sneak') + .1 + .22 * i, .07) for i in range(6)]; X.add(creak(.4, 200, 320), s('s_sneak') + 1.55, .12); X.add(crickets(.7), L['sit2'].t1 - .1, .04); X.add(chomp(), L['sand'].t1 + .02, .26); X.add(sniff(2, 3), s('s_eulogy') + .1, .14); X.add(sniff(3, 5), L['boss'].t1 - .1, .12); X.add(partyhorn(.4), L['boss'].t1 - .12 if 0 else L['boss2'].t1 + .08, .06)
X.add(crickets(1.3), s('s_nobody'), .07); X.add(smallcough(.8, 30), s('s_nobody') + .78, .12); X.add(heartbeat(1.0), s('s_twitch') + .1, .30); X.add(heartbeat(1.0), s('s_twitch') + .6, .34); X.add(footsteps(1.6, 5, 4, low=.7), s('s_getup'), .34); X.add(crackle_ice(.2), s('s_getup') + .02, .06); X.add(squeal(.35, f=1900), s('s_talk') + .03, .05); [X.add(tick(1900 - 300 * (i % 2)), s('s_clock') + .04 + .07 * i, .13) for i in range(9)]
b = w('speech2', 'four'); X.add(squeaky(.12, 1500), s('s_handsome') + .35, .12); [X.add(squeaky(.10, 1500 + 90 * i), b + .16 * i, .13) for i in range(1, 4)]; X.add(thump(50), L['cry'].t0 + .62, .4); X.add(bigbaby(.6, 150), s('s_floor') + .50, .10); X.add(splashing(.6), s('s_floor') + .5, .05); X.add(sniff(3), s('s_weep') + .1, .14); X.add(chomp(), s('s_weep') + 1.0, .18); X.add(whine(.5, 420), L['cry'].t1, .07)
X.add(clap(), s('s_shake') + .10, .30); X.add(creak(.8, 140, 230), s('s_eyes') + .1, .10); X.add(crinkle(.25), s('s_offer'), .22); X.add(kaching(), w('job2', 'double') + .02 if 0 else L['job2'].t0 + .55, .16); X.add(creak(1.2, 240, 420), s('s_slow') + .6, .07); X.add(shutter(), s('s_newbadge') + .02, .30); X.add(ding(1568), s('s_newbadge') + .22, .14); X.add(keyring(.5), s('s_newbadge') + .05, .10)
M.b *= .85; clear_words(E, V, M, X, B, more={q: 10 for q in L}); shot_levels(E, V, M, X, B); mixdown(E, ep, V, M, X, B)
