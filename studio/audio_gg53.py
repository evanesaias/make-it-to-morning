from audio_genius import *
from sound_band import cymbals, triangle
# GG53. A polite gavotte for a dinner table. Every time the meatball is cut in half, the tune is too: twice as fast, five steps higher, until it is only a squeak. Nothing at all after the crumb. After the bang the same tune, slowly, on one tired reed; grandma gets it with everybody.
c = Sound('gg53'); s, e, x, L, w = c.s, c.e, c.x, c.L, c.w; _ = None
GAV = (0, _, 4, _, 7, 5, 4, 2, 4, _, 0, _, 7, _, _, _, 9, _, 7, 5, 4, _, 5, 7, 2, 4, 5, 2, 0, _, _, _); GB_ = (0, 7, 0, 7, 5, 0, 7, 0)
LABT = (0, _, _, 1, _, _, 0, _, _, 6, _, _, 5, _, _, _, 0, _, _, 1, _, _, 3, _, _, 1, _, _, 0, _, _, _); LABB = (0, 0, 1, 0, 0, 0, -2, 0)
c.play(L['suits'].t0 + .55, s('s_dinner') - .10, LABT, LABB, .118, 174.6, 'pluck', 'half', .95, v2='glock')
c.play(s('s_dinner') + .02, s('s_have') - .02, GAV, GB_, .150, 261.6, 'pluck', 'brush', 1.0, v2='flute'); c.play(s('s_have') + .02, s('s_half') - .02, GAV, GB_, .130, 261.6, 'pluck', 'snap', 1.0, v2='string', k=16)
c.play(s('s_half') + .02, s('s_last') - .02, GAV, GB_, .115, 293.7, 'pluck', 'brush', .95, v2='glock'); c.play(s('s_last') + .02, s('s_c2') - .05, GAV, GB_, .150, 233.1, 'reed', 'half', .9)
c.play(s('s_c2') + .02, s('s_c3'), GAV, GB_, .090, 349.2, 'pluck', 'four', .9, v2='glock'); c.play(s('s_c3'), s('s_micro') - .02, GAV, GB_, .055, 466.2, 'glock', 'none', .8)
c.play(s('s_micro') + .02, s('s_crumb') - .02, LABT, LABB, .100, 174.6, 'synth', 'four', .95, v2='glock'); c.play(s('s_have2') + .02, s('s_aim') - .02, GAV, GB_, .080, 293.7, 'pluck', 'four', .95, v2='glock'); c.play(s('s_aim') + .02, w('cut', 'cuts') - .06, LABT, LABB, .125, 164.8, 'string', 'none', .8)
c.play(s('s_nohouse') + .15, s('s_smoke') - .10, GAV, GB_, .230, 196.0, 'reed', 'none', .85); c.play(L['smoke'].t0 + .35, s('s_more') - .02, GAV, GB_, .150, 293.7, 'string', 'brush', .95, v2='glock'); c.play(s('s_eat') + .02, s('s_oh') - .02, GAV, GB_, .085, 293.7, 'pluck', 'four', 1.05, v2='flute')
# the lab
c.bed(neonhum(max(.5, s('s_dinner') - .02), False), 0, .012); x(ding(1760), .0, .02); [x(clink(3100 + 200 * i, i + 1), .62 + .21 * i, .05, (-.3, .3)[i % 2]) for i in range(4)]; x(chatter(5, .09), .55, .05); x(sparkle(.4), s('s_ball') + .12, .06); x(bubbling(.7, 8), s('s_ball') + .1, .05)
x(gulps(1), L['hole'].t1 + .02, .14); [x(squeaky(.07, 1000 + 200 * i), s('s_sus') + .18 + .40 * i, .05, (-.4, .4)[i % 2]) for i in range(3)]
q = s('s_dinner'); x(clink(2600, 3), q + .02, .10); x(tape_stop(ding(1046), .3), s('s_left') + .02, .05); x(sparkle(.4), s('s_left') + .20, .05)
x(pop(520), s('s_have') + .02, .07); x(orch_hit(196, .3), s('s_deb') - .03, .10)
for n, key, word, g in (('s_half', 'half', 'cut', .30),): q = w(key, word) + .07; x(clunk(330, .12), q + .02, g * .5); x(whoosh(.2), L['half'].t1 + .02, .07, .4)
q = s('s_c2'); x(clunk(420, .2), q + .46, .26); x(whoosh(.2), q + .70, .08, .4); q = s('s_c3'); x(clunk(620, .12), q + .10, .22); x(squeaky(.06, 1900), q + .2, .05)
x(gasp(.35), s('s_last') + .02, .10, -.3); x(clunk(200, .3), s('s_micro') + .04, .18); x(power_up(.5), w('stan', 'laser') + .28, .08); x(doorslam(.4), s('s_stan') - .02, .16)
q = s('s_crumb'); x(pop(700), q + .02, .08); x(squeaky(.10, 1500), L['crumb'].t1 + .02, .09); x(squeaky(.08, 1300), L['crumb'].t1 + .13, .07)
q = w('cut', 'cuts'); x(zap(.45, 5), q + .30, .10); x(plip(1500), q + .82, .06)
q = L['cut'].t1; x(cavedrip(1190), q + .08, .09); x(tick(2100), q + .30, .05)
b = c.E.BOOM(); x(reverse_swell(orch_hit(98, .5), .32), b - .32, .16); x(boom(2.2, 38), b, .75); x(thunder(2.4, 7, .3), b + .02, .40); x(cymbals(1.6), b, .16); x(housefire(1.2, 5), b + .25, .05)
q = s('s_nohouse'); c.bed(doorwind(s('s_smoke') - q, 4), q, .05); x(creak(.4, 210, 300), L['gone'].t0 + .85, .09); x(squeaky(.08, 1100), s('s_brow') + .5, .05); [x(clunk(240, .15), q + 2.0 + .3 * i, .05) for i in range(2)]; x(crickets(.5), s('s_pit') + .1, .04)
x(smallcough(1.0), L['after2'].t1 + .02, .15, .3)
q = s('s_smoke'); [c.M.add(string(f, 1.4, .7), q + .02 + .07 * i, .12) for i, f in enumerate((146.8, 220, 293.7, 370, 440, 587.3))]; c.steps(q + .5, e('s_smoke') - .2, .33, .07, 260); x(shimmer((1175, 1480, 1760)), q + .1, .05)
x(orch_hit(220, .4), s('s_more') - .04, .14); x(clunk(180, .4), L['more'].t1 + .04, .20)
q = s('s_eat'); [x(chomp(), q + .06 + .15 * i, .08, (-.4, 0, .4)[i % 3]) for i in range(int((e('s_eat') - q) / .15))]; x(tape_stop(ding(880), .4), s('s_oh') - .02, .07); x(cavedrip(990), s('s_oh') + .45, .06); x(crickets(.7, 3), w('eat', 'quiet') + .30, .045)
q = L['one'].t1 + .10; x(sparkle(.3), s('s_one') + .05, .05); [x(whoosh(.18), q + .28, .14, p) or x(clunk(150, .25), q + .44, .20, p) for p in (-.5, .5)]; x(clunk(130, .3), q + .45, .24); x(power_up(.45), q + .60, .10); x(zap(.3), q + 1.0, .12)
EFFECT.update(greg=tight, deb=tight, nana=tight); GAIN.update(greg=1.15, deb=1.08, nana=1.2)
c.done(most=14, atom=17, one=16, hole=14, crumb=15, suits=14, cut=14, more=15)
