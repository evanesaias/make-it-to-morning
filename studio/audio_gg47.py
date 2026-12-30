from audio_genius import *
from sound_band import cymbals
# GG47. Office bossa on an electric piano that goes down with the chairs: every time it comes back it is three semitones lower. Nothing at all while nobody moves. Under the table there is one bass clarinet and the candle. The hiss of the chair is the running joke, and the last hiss is everybody's.
c = Sound('gg47'); s, e, x, L, w = c.s, c.e, c.x, c.L, c.w; _ = None
OF = (0, _, 4, 7, _, 11, 9, _, 7, _, 4, _, 2, _, 4, _, 5, _, 9, 12, _, 11, 9, _, 7, _, 5, 4, _, 2, _, _); OB = (0, 0, 9, 9, 2, 2, 7, 7)
UN = (0, _, _, 3, _, _, 2, _, 0, _, _, -4, _, _, -1, _); UB = (0, 0, -4, -5)
def pss(d=.6, f=1.0): y = filt(white(d), [2200 * f, 8200 * f], 'band') * np.clip(np.arange(int(d * SR)) / (.03 * SR), 0, 1); u = np.linspace(0, 1, len(y)); y = y * (1 - u) ** .7; z = squeaky(min(.22, d), 700 * f); y[-len(z):] += .4 * z[:len(y)] if len(z) <= len(y) else 0; return y / np.abs(y).max()
c.play(.02, s('s_sink') - .02, OF, OB, .125, 261.6, 'epiano', 'snap', 1.0, v2='flute'); k = c.play(s('s_chin'), s('s_comfy') - .03, OF, OB, .130, 261.6, 'epiano', 'snap', 1.0, up=-3, v2='flute'); c.play(s('s_cant'), s('s_nose') - .02, OF, OB, .138, 261.6, 'epiano', 'snap', 1.0, up=-6, v2='flute')
c.play(s('s_under') + .05, s('s_lever') - .05, UN * 2, UB, .19, 146.8, 'reed', 'none', .85); [c.M.add(string(146.8 * 2 ** (n / 12), .5, .8), s('s_lever') + .05 + .13 * i, .12) for i, n in enumerate((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)) if s('s_lever') + .05 + .13 * i < s('s_wrong') - .05]
c.play(s('s_new') + .02, L['new'].t1 + .1, OF, OB, .155, 261.6, 'epiano', 'brush', .75, up=-9)
c.play(s('s_great') + .02, e('s_great') - .30, OF, OB, .125, 261.6, 'epiano', 'snap', .9, up=-12, v2='flute')
x(carcrash(.8, 11, .3), .0, .10); x(clunk(210, .5), .0, .22); [x(crunch(.10), .10 + .13 * i, .05, (-.4, .4)[i % 2]) for i in range(4)]; q = s('s_head'); x(under(whoosh(.2)), q - .05, .05); x(chirps(1, 1500, 3) if 0 else tweet(.3), q + .30, .05, .5)
[x(squeaky(.10, 700 + 60 * (i % 2)), s('s_ass') + .15 + .34 * i, .04) for i in range(3)]
x(pss(1.6, .8), s('s_sink') + .30, .055); x(squeaky(.2, 520), L['sink'].t1 + .0, .10); x(pss(1.2, .8), s('s_chin') + .05, .035); x(squeaky(.14, 480), s('s_could') - .10, .08); x(cymbals(.5), s('s_comfy') - .05, .07); x(pss(.30, .8), L['love'].t1 + .02, .10); x(squeaky(.12, 440), L['love'].t1 + .22, .10)
x(pss(.5, .75), s('s_cant') + .0, .03); [x(plip(700 + 60 * (i % 3)), s('s_reach') + .1 + .11 * i, .05, -.2) for i in range(9)]; x(toy_squeak(), s('s_nose') + .03, .16); x(squeaky(.12, 1300), L['nose'].t1 + .10, .12); x(slurp(.5), L['nose'].t1 + .22, .06)
q = s('s_under'); x(slide_whistle(620, 200, .55), q + .04, .05); x(flint(1.0), s('s_guy') + .12, .10); c.bed(filt(white(s('s_lever') - s('s_guy')), 200), s('s_guy'), .05); x(cavedrip(900), L['first'].t1 + .08, .06); x(tick(900), L['march'].t1 + .10, .10); x(scribble(.25), L['march'].t1 + .14, .10)
q = s('s_lever'); x(creak(.4, 200, 300), q + .15, .06); x(clunk(320, .3), L['lever'].t1 - .02, .26)
q = L['wrong'].t0 + .28; x(boom(.8, 50), q, .34); x(cork(), q, .30); x(slide_whistle(260, 1500, .26), q + .02, .09); x(scream(.30, 560, 960), q + .03, .05); x(carcrash(.9, 11, .3), L['wrong'].t0 + 1.0 if 0 else q + .30, .12); x(clunk(170, .6), q + .30, .25); [x(crunch(.10), L['wrong'].t1 + .06 + .12 * i, .06) for i in range(3)]
q = s('s_see2'); x(under(crowd(1.2)), q, .04); x(orch_hit(110, .5), L['all'].t0 - .20, .18); [x(pss(.7, .7 + .08 * i), L['all'].t1 - .30 + .16 * i, .045, (-.5, .5, -.2, .3)[i]) for i in range(4)]
x(pss(.45, .7), L['new'].t1 + .02, .06); x(tick(1500), s('s_nob') + .12, .05); x(tick(1200), s('s_nob') + .62, .05); q = s('s_look'); x(slide_whistle(1200, 300, .15), q - .02, .05); x(clunk(200, .5), q + .15, .22); x(squeaky(.12, 600), q + .24, .08); x(crickets(.5, 3), L['look'].t1 + .04, .06)
x(ding(1760), L['good'].t1 + .04, .06); x(pss(.55, .65), L['great'].t1 + .0, .12); x(squeaky(.2, 380), L['great'].t1 + .42, .14)
q = s('s_again'); c.bed(filt(white(c.TOT - q), 200), q, .05); c.M.add(reed(146.8, .5), q + .10, .10); c.M.add(reed(138.6, .7), L['again'].t1 + .12, .12); x(pss(.30, .6), L['again'].t1 + .42, .04); x(blow(.35), c.TOT - .42, .16)
EFFECT.update(greg=tight, boss=tight, carl=lambda y: y); GAIN.update(greg=1.15, boss=1.12, carl=1.25)
c.done(most=14, ceil=14, all=15, first=17, again=17, nose=15, great=15, good=15, look=15, new=14)
