from audio_genius import *
from sound_band import cymbals
# GG41. A prizefight on a toy orchestra: marimba and a stomping bass while they fight, a lullaby on a music box whenever he is lying down (it is the same tune, half as fast). Real quiet for "Oh, shit" and for Saturday. The bell at the end is the bell of the beginning.
c = Sound('gg41'); s, e, x, L, w = c.s, c.e, c.x, c.L, c.w; _ = None
def ring(d): t = np.arange(int(d * SR)) / SR; y = sum(g * np.sin(2 * np.pi * f * t) for f, g in ((1870, 1), (2490, .8), (3730, .5), (5210, .3))); y = y * (.25 + .75 * np.abs(np.sin(np.pi * 23 * t)) ** .5) * np.clip(t / .004, 0, 1) * np.clip((d - t) / .03, 0, 1); return np.tanh(y * .8) / 1.2
def smack(): y = np.zeros(int(.6 * SR)); [y.__setitem__(slice(0, len(q)), y[:len(q)] + g * q) for q, g in ((clap()[:int(.3 * SR)] if clap().ndim == 1 else clap()[:int(.3 * SR), 0], 1.2), (thump(52), 1.6), (filt(white(.10), [300, 2600], 'band') * decay(.10, .025), 1.3))]; return np.tanh(y * 1.5)
FI = (0, _, 0, 7, _, 5, 3, _, 0, _, 0, 7, _, 8, 7, _, 12, _, 10, 8, _, 7, 5, _, 3, 5, 3, 2, 0, _, _, _); FB = (0, 0, 0, 0, 5, 5, 7, 0)
LU = (7, _, 3, _, 0, _, 3, _, 7, _, _, _, 8, _, 7, _); FLY = (0, 4, 7, 12, 7, 4, 9, 7, 5, 9, 12, 17, 14, 11, 7, 5) * 2
k = c.play(s('s_go') + .02, s('s_five') - .02, FI, FB, .115, 196, 'marimba', 'rock', .8); c.play(s('s_ref'), s('s_c0') - .02, FI, FB, .112, 196, 'marimba', 'rock', 1.0, v2='pluck')
lull = lambda a, b, g=.15, z=.24, f=392.0: [c.M.add(mbox(f * 2 ** (n / 12), 1.2), a + z * i, g) for i, n in enumerate(LU * 3) if n is not None and a + z * i < b - .1]
lull(s('s_warm') + .05, e('s_free') - .1); c.play(s('s_want') + .02, s('s_me') - .02, FI, FB, .106, 207.7, 'marimba', 'rock', 1.05, v2='pluck'); c.play(s('s_dirty') + .02, s('s_mom') - .05, FI, FB, .150, 174.6, 'reed', 'half', 1.0, v2='pluck'); lull(s('s_sleep') + .02, s('s_wake') - .05, .16, .22, 349.2)
c.play(s('s_wake') + .02, L['plug'].t1 + .04, FLY, (0, 0, 5, 7), .105, 261.6, 'flute', 'snap', 1.0, v2='string'); c.play(s('s_run') + .02, s('s_late') - .02, FI, FB, .088, 220, 'marimba', 'four', 1.05, v2='pluck'); lull(s('s_home') + .1, s('s_again') - .2, .13, .30, 293.7)
# the first two fists, and the clock's own bell
x(ring(.75), .0, .10); x(smack(), .0, .42, -.3); q = w('hit', 'hits') - .06; x(smack(), q, .42, -.3); x(boing(190, .5), q + .06, .10); x(slide_whistle(500, 1500, .24), e('s_face') - .32, .08); x(smack(), e('s_face') - .05, .50)
q = s('s_norm'); x(sparkle(.5), q + .05, .05); [x(tweet(.5), q + .2 + .4 * i, .04, .4) for i in range(2)]; x(tweet(.3), s('s_go') + .02, .06); x(boing(260, .3), s('s_go') + .05, .05)
q = s('s_ref'); x(doorslam(.5), q + .02, .26); x(peawhistle(.26), q + .20, .10, .3); x(brassbell(1900, .8, 2), L['ref'].t1 - .02, .13); [x(crowd(1.6, 6 + i), L['ref'].t1 - .1, .07, (-.4, .4)[i]) for i in (0, 1)]
[x(boom(.5, 60), w('count', n) - .10, .24) or x(cymbals(.4), w('count', n) - .10, .06) for n in ('one', 'two', 'three')]
x(snoring(.6), s('s_warm') + .55, .07); x(ding(1568), L['free'].t0 - .22, .10)
q = s('s_want'); c.steps(q, q + 1.5, .24, .10, 190); x(creak(.3, 300, 420), q + .8, .05, .4); x(roar(.8), L['me'].t1 + .0, .05)
q = s('s_blan'); x(whoosh(.35), q + .04, .16); x(scream(.28, 520, 860), L['dirty'].t0 + 1.52, .035); q = s('s_call'); x(ringtone(1), L['dirty'].t1 - .02, .12)
q = s('s_plug'); x(zap(.30), q + .44, .16); x(power_down(.6, 200), q + .50, .12); x(snoring(.55), s('s_sleep') + .32, .07, -.3); [x(tweet(.4), s('s_wake') + .30 + .42 * i, .05, (-.5, .5)[i % 2]) for i in range(4)]
q = L['plug'].t1 + .05; x(tape_stop(ding(1046), .5), q, .05); x(heartbeat(1.0), L['shit'].t1 + .02, .24)
c.steps(s('s_run'), s('s_kick') + .1, .115, .13, 210); q = s('s_kick'); x(doorslam(.8), q + .20, .42); x(clunk(130, .5), q + .24, .30)
q = s('s_sat'); c.bed(neonhum(e('s_sat') - q, False), q, .012); x(crickets(1.6, 3), q + .05, .05); x(rub(.3, 300, 1600), L['sat'].t1 + .08, .07, .3); x(cavedrip(1190), L['sat'].t1 + .20, .07)
c.steps(s('s_home'), s('s_bed') - .1, .42, .13, 150); x(snoring(.6), s('s_bed') + .62, .08)
q = L['again'].t1 + .10; x(string(98, .7, .6), q + .02, .16); x(whoosh(.18), q + .58, .10); x(clap(), q + .755, .30); x(ring(c.TOT - q - .82), q + .82, .11); x(smack(), q + .97, .55); x(boing(190, .5), q + 1.05, .10)
EFFECT.update(greg=tight, ref=tight, mom=lambda y: machine(y), clock=lambda y: y + .35 * filt(y, [900, 3200], 'band')); GAIN.update(greg=1.15, ref=1.1, mom=1.05, clock=1.15)
c.done(most=14, hit=15, mouth=15, sat=17, again=17, shit=16, mom=15, count=14, free=15)
