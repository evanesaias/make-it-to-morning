from audio_genius import *
from sound_band import cymbals
# GG35. A sneaking mandolin in E minor (pluck and accordion reed) that wants the money back. For the family it turns to major with a real little band; for the baby a choir; under the arm wrestling it runs; nothing at all behind "Oh, shit" and "Keep the change", then a tired accordion.
c = Sound('gg35'); s, e, x, L, w = c.s, c.e, c.x, c.L, c.w; _ = None
MIN = (0, _, 7, 0, 8, _, 7, _, 3, _, 7, 3, 5, 3, 2, _, 0, _, 7, 0, 12, _, 10, 8, 7, 5, 3, 2, 0, _, -1, _); BMI = (0, 7, 3, 7, 5, 8, 7, -1)
MAJ = (0, 4, 7, 4, 12, _, 7, _, 9, 5, 9, 12, 7, _, 4, _, 0, 4, 7, 4, 12, _, 14, 12, 11, 7, 9, 11, 12, _, 12, _); BMA = (0, 7, 5, 7, 0, 7, 7, 0)
k = c.play(.02, s('s_told') - .02, MIN, BMI, .105, 164.8, 'pluck', 'rock', 1.05, v2='reed')
c.play(s('s_told'), s('s_hund') - .05, MAJ, BMA, .15, 196, 'uke', 'brush', .8)
c.play(s('s_ask') + .05, s('s_damn') - .05, (0, _, _, 7, _, _, 8, _, 7, _, _, 3, _, _, 2, _), (0, _, 5, _, 7, _, 0, _), .15, 329.6, 'string', 'none', .85, v2='mbox')
c.play(s('s_rod'), s('s_wife') - .05, MIN, BMI, .135, 164.8, 'pluck', 'snap', .95, k=0)
c.play(L['wife'].t1 - .1, s('s_has') - .05, MAJ, BMA, .110, 196, 'surf', 'four', .75, k=0, v2='glock')
q = s('s_has'); [c.M.add(string(f, 1.3, .7), q + .02 * i, .15) for i, f in enumerate((196, 246.9, 293.7, 392))]; [c.M.add(sing(f, 1.1, i + 1), q + .04, .09, (-.4, .4)[i % 2]) for i, f in enumerate((392, 493.9, 587.3))]
c.play(s('s_arm'), L['lose'].t0 - .02, MIN, BMI, .088, 164.8, 'reed', 'rock', 1.05, k=0, v2='pluck'); c.play(L['lose'].t0 + .62, w('lose', 'twice') - .10, MIN, BMI, .080, 164.8, 'reed', 'rock', .7, k=16)
[c.M.add(string(82.4 * m, 2.6, .5), s('s_diap'), .13) for m in (1, 1.5)]; [c.M.add(twangy(f, 1.2), s('s_diap') + .25 + .75 * i, .10) for i, f in enumerate((329.6, 311.1, 329.6, 246.9))]
c.play(s('s_dad0'), L['dad'].t1 - .25, (0, _, _, 4, _, _, 7, _, 12, _, _, 11, _, _, 7, _, 9, _, _, 7, _, _, 5, _, 4, _, _, 2, _, _, 0, _), (0, _, 7, _, 5, _, 7, _), .13, 329.6, 'string', 'none', .8, v2='mbox')
B = lambda a, b, g=.05: c.bed(crowd(b - a, 6), a, g)
q = s('s_roof'); c.bed(motor(e('s_roof') - q, 40, 52, .4), 0, .15); c.bed(filt(white(e('s_roof') - q), 900), 0, .05); x(scream(.42, 540, 860), .0, .05); x(squeal(.4, f=1300), 1.35, .04)
q = s('s_told'); x(ding(988), q + .02, .06); x(crinkle(.2), q + .7, .10); q = s('s_hund'); x(orch_hit(82.4, .5), q - .16, .24); x(flutter(.5), L['hund'].t1 + .02, .12)
q = s('s_ask'); x(poof(.2), q - .16, .08); x(sniff(3), L['ask'].t1 - .02, .12); x(sniff(1, 4), L['baby'].t1 - .02, .10); x(crickets(.5), L['damn'].t1, .04)
q = s('s_rod'); x(creak(.4, 200, 320), q, .09); c.bed(crickets(e('s_rod') - q), q, .03); x(whoosh(.3), q + .35, .09); x(reeltick(8, .06), w('rod', 'rod') + .30, .12); x(clunk(260, .3), w('rod', 'catch') + .28, .12)
q = s('s_rod2'); x(reelscream(.7), q + .35, .07); x(boing(120, .6), L['rod2'].t1 + .02, .20); x(creak(.4, 120, 220), q + .6, .08); q = s('s_wife'); x(gasp(.24, voice=.3), q - .10, .14); x(partyhorn(.6, 392), L['wife'].t1 + .0, .12)
q = s('s_cake'); B(q, s('s_has'), .06); x(shimmer((1568, 1976, 2349)), q + .02, .07); q = s('s_band'); [x(drum(70, .3), q + .02 + .22 * i, .30) for i in range(3)]; x(tuba(98, .5), q + .05, .22); x(tuba(146.8, .4), q + .45, .20); x(cymbals(.7), w('cake', 'band') + .28, .10); q = s('s_tat'); x(buzz(), q - .02, .05); x(ding(1568), L['cake'].t1 + .02, .08)
q = s('s_arm'); B(q, s('s_diap'), .08); x(creak(.6, 150, 230), q + .3, .09); q = L['lose'].t0; x(boom(.5, 60), q - .26, .34); x(clunk(180, .4), q - .24, .22); x(scream(.34, 500, 760), L['lose'].t0 + .46, .05); q = w('lose', 'twice'); x(boom(.8, 48), q - .30, .50); x(carcrash(.9, glass_=.2), q - .28, .22); x(clank(200, .5), L['lose'].t1 + .10, .08)
q = s('s_diap'); x(crinkle(.3), w('diap', 'diaper') + .30, .12); q = s('s_face'); x(tummy(.7, 70), q + .30, .24); x(bubbling(.7, 14, 120, 380), L['diap'].t1 + .0, .16); x(chatter(6, .06), q + .2, .08)
x(crickets(.7, 3), L['shit'].t1 + .05, .06); x(splat(.3), L['shit'].t1 + .10, .10)
q = s('s_dad0'); x(wiping(.8), q + .02, .10); x(poof(.4), q + .1, .12); x(squeaky(.12, 700), w('dad', 'hands') + .30, .08); x(splat(.35), w('dad', 'hands') + .02, .10); x(sniff(2), w('dad', 'tear') + .26, .12)
q = L['keep'].t1; x(crickets(1.5, 3), q + .1, .08); x(plip(700), q + .75, .10); x(squeaky(.10, 1500), q + .80, .06); [c.M.add(reed(f, .5), q + .95 + .22 * i, .13) for i, f in enumerate((329.6, 311.1, 293.7))]; x(boom(.4, 60), q + 1.62, .12)
EFFECT.update(pete=tight, wife=tight); GAIN.update(pete=1.08, wife=1.05)
c.done(most=14, lose=15, shit=17, keep=17, wife=14, baby=14)
