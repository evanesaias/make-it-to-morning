from audio_genius import *
from sound_band import cymbals
# GG54. Two men who walk the same way: a tune with two feet (bass left, uke right) that nobody wants to end first. A wedding organ that he runs through, one cold flute in Norway, and the same walk again at the end, slower, with sleigh bells. "Hey!" is always the same big brass chord.
c = Sound('gg54'); s, e, x, L, w = c.s, c.e, c.x, c.L, c.w; _ = None
WALK = (0, _, 7, _, 4, _, 7, _, 2, _, 7, _, 5, 4, 2, _, 0, _, 7, _, 9, _, 7, _, 5, _, 4, 2, 0, _, _, _); WB = (0, 7, 2, 7, 0, 9, 5, 7)
VOW = (7, _, 12, _, 11, 9, 7, _, 4, _, 7, _, 5, _, 4, 2, 0, _, 4, 7, 12, _, 11, _, 9, 7, 5, 4, 7, _, _, _); VB = (0, 5, 7, 0, 5, 0, 7, 0)
COLD = (0, _, _, _, 7, _, _, 8, 7, _, _, _, 3, _, 2, _, 0, _, _, _, -5, _, _, _, 3, _, 2, _, 0, _, _, _); CB = (0, 0, 0, -5, 0, -4, -5, 0)
c.play(L['cake'].t0 + .45, s('s_bye') - .02, VOW, VB, .115, 261.6, 'steel', 'snap', .95, v2='string')
c.play(s('s_bye') + .02, s('s_same') - .04, WALK, WB, .150, 233.1, 'uke', 'brush', 1.0, v2='flute'); c.play(s('s_same') + .06, s('s_hug') - .10, WALK, WB, .170, 233.1, 'uke', 'none', .75)
c.play(s('s_hug') + .02, s('s_out') - .04, WALK, WB, .135, 233.1, 'uke', 'snap', 1.0, v2='flute'); c.play(s('s_pat') + .02, s('s_hey') - .05, WALK, WB, .092, 246.9, 'uke', 'four', 1.05, v2='marimba')
c.play(s('s_fence') + .02, s('s_dive') + .22, VOW, VB, .082, 293.7, 'steel', 'four', 1.0, v2='string')
c.play(s('s_only') + .05, s('s_norw') - .15, WALK, WB, .200, 174.6, 'reed', 'none', .8)
k = c.play(s('s_norw') + .05, s('s_knock') - .04, COLD, CB, .155, 220.0, 'flute', 'half', 1.0, v2='string')
q = s('s_run'); [c.M.add(string(f, 1.3, .6), q + .10 + .34 * i, .12, (-.2, .2)[i % 2]) for i, f in enumerate((440, 415.3, 392, 349.2, 329.6, 293.7))]
c.play(s('s_laugh') + .02, s('s_left') - .04, WALK, WB, .118, 261.6, 'uke', 'rock', 1.0, v2='string')
q = L['left'].t1 + .10; c.play(q, c.TOT - .75, WALK, WB, .170, 233.1, 'uke', 'none', .85)
hey = lambda t, g=.17: (x(orch_hit(174.6, .5), t, g), x(cymbals(.6), t, g * .3))
q = s('s_cake'); x(shutter(), .75, .22); x(splat(.4), .0, .03); x(squeaky(.08, 1200), L['cake'].t1 + .02, .05)
x(clap(), s('s_bye') + .05, .10); q = s('s_same'); c.steps(q + .05, s('s_hug') - .05, .35, .12, 170); x(crickets(.5), L['dave'].t1 + .05, .05)
[x(thump(70), s('s_hug') + .10 + .17 * i, .10) for i in range(4)]; x(ding(1318), s('s_care') + .04, .06); c.steps(s('s_twice') + .05, e('s_out') - .05, .35, .09, 170); x(blip(620), s('s_out') + .10, .06); [x(blip(520 + 40 * i), s('s_out') + .40 + .2 * i, .05) for i in range(4)]
q = s('s_pat'); [x(rub(.10, 300, 1800), q + .10 + .13 * i, .07, (-.3, .3)[i % 2]) for i in range(10)]; c.steps(s('s_block'), e('s_block') - .05, .11, .11, 220); x(whoosh(.3), s('s_block') - .05, .12)
hey(s('s_hey') - .06); x(brakes(.4), s('s_hey') - .32, .05)
q = s('s_fence'); x(slide_whistle(500, 1300, .35), q + .02, .05); x(clack(.2) if 0 else clunk(260, .2), e('s_fence') - .06, .14); x(gasp(.4), s('s_crash') + .06, .12, -.3); x(gasp(.4, 3), s('s_crash') + .14, .10, .3); q = s('s_dive') + .27; x(splat(.9), q, .26); x(thump(48), q, .30); x(boing(170, .5), q + .08, .07)
q = s('s_slice'); c.bed(filt(white(.55), 240), q, .05); x(heartbeat(1.0), q + .04, .22); x(whoosh(.2), q + .28, .14); x(rub(.2, 1200, 6000), q + .34, .08); x(squelch(.3) if 'squelch' in globals() else slosh(.4), q + .56, .09)
hey(s('s_stop') - .06); x(clink(2900, 2), L['stop'].t1 + .02, .10)
[x(plip(700 - 80 * i), s('s_only') + .30 + .5 * i, .07, (-.3, .3)[i % 2]) for i in range(3)]
q = s('s_norw'); x(alphorn(174.6, 1.3), L['norw'].t1 + .02, .11); c.bed(doorwind(s('s_knock') - q, 6), q, .05); [x(crunch(.15), q + .10 + .36 * i, .10) for i in range(4)]
x(clunk(300, .2), s('s_name') + .06, .12); q = s('s_tash'); x(pop(640), q + .06, .09); x(sparkle(.4), q + .24, .06); q = s('s_years'); [x(tick(1900 - 200 * (i % 2)), q + .03 + .055 * i, .05) for i in range(18)]; x(ding(1568), q + 1.02, .06)
q = s('s_knock'); [x(knock(210), L['new'].t0 + (w('new', 'knock') - L['new'].t0) + .30 + .15 * i, .26) for i in range(3)]; c.bed(housefire(e('s_knock') - q + 1.0, 3), q, .012)
q = s('s_fake'); x(creak(.35, 190, 300), q + .01, .08); x(doorwind(1.2, 5), q + .15, .05); x(boing(240, .4), L['new'].t1 + .04, .07)
hey(s('s_foll') - .06, .13); x(slide_whistle(900, 300, .4), L['foll'].t1 - .25, .04); x(plip(900), L['foll'].t1 + .10, .07)
x(record(.3) if 'record' in globals() else tape_stop(ding(880), .4), L['foll'].t1 + .06, .05); x(sniff(2), L['run'].t1 + .04, .14)
x(clink(2600, 5), s('s_laugh') + .06, .12); x(sniff(1), s('s_cry') + .30, .08); [x(thump(70), s('s_hug2') + .10 + .16 * i, .08) for i in range(3)]; c.bed(housefire(s('s_real') - s('s_laugh'), 7), s('s_laugh'), .012); c.bed(doorwind(c.TOT - s('s_real'), 9), s('s_real'), .03)
q = L['left'].t1 + .05; [x(crunch(.14), q + .02 + .34 * i, .11, (-.3, .3)[i % 2]) for i in range(4)]; x(sleigh(.3), q + .34, .04); [x(rub(.10, 300, 1800), L['left'].t1 + 1.07 + .12 * i, .09, (-.4, .4)[i % 2]) for i in range(6)]
EFFECT.update(greg=tight, dave=tight); GAIN.update(greg=1.15, dave=1.15)
c.done(most=14, cake=14, dave=15, norw=15, run=15, left=16, out=15)
