from audio_genius import *
from sound_band import cymbals
# GG36. A lazy lounge vibraphone for the nap that he mistakes for home; the future gets a low synth march (the sad dictatorship of furniture), Daddy gets an orchestra that dies on "Sir". Store music from the ceiling for the rug. The second nap is the first tune on a music box that has almost run down.
c = Sound('gg36'); s, e, x, L, w = c.s, c.e, c.x, c.L, c.w; _ = None
LOU = (7, _, _, 4, _, 0, _, _, 9, _, 7, _, 4, _, _, _, 5, _, _, 9, _, 12, _, _, 11, _, 7, _, 2, _, _, _); LB = (0, 9, 5, 7, 5, 2, 7, 7)
SYN = (0, _, 0, 0, 3, _, 2, _, 0, _, 0, 0, -4, _, -5, _, 0, _, 0, 0, 7, _, 6, _, 3, _, 2, _, 0, _, _, _); SB = (0, 0, -4, -5, 0, 0, -5, 0)
c.play(.02, s('s_fam') - .04, LOU, LB, .125, 233.1, 'vibes', 'rock', 1.0, v2='string'); c.play(s('s_fam') + .02, s('s_oh') - .10, LOU, LB, .150, 233.1, 'vibes', 'brush', .95)
c.play(s('s_bad'), s('s_table') - .04, SYN, SB, .118, 146.8, 'synth', 'half', 1.05, v2='string')
q = s('s_table'); [c.M.add(string(f, 1.0, .8), q + .20 * i, .10 + .012 * i, (-.3, .3)[i % 2]) for i, f in enumerate((146.8, 174.6, 220, 293.7, 349.2, 440, 587.3))]; [c.x(drum(70, .3), q + .1 * i, .05 + .018 * i) for i in range(14)]
[c.M.add(string(f, 1.6, .8), s('s_home') + .02, .11) for f in (146.8, 185, 220, 293.7, 370)]
[c.M.add(filt(vibes(233.1 * 2 ** (n / 12), .8), [500, 3400], 'band'), s('s_rug') + .55 + .16 * i, .16) for i, n in enumerate((7, 4, 0, 9, 7, 4)) if s('s_rug') + .55 + .16 * i < s('s_down') - .1]
c.play(s('s_down') + .02, s('s_again') - .5, LOU, LB, .165, 233.1, 'vibes', 'brush', .80)
[c.M.add(mbox(466.2 * 2 ** (n / 12), 1.0), s('s_again') + .02 + t_, .15) for t_, n in ((0, 7), (.36, 4), (.74, 0), (1.18, 9), (1.70, 7), (2.32, 4)) if s('s_again') + t_ < s('s_ow') - .2]
q = s('s_wake'); x(scream(.34, 520, 900), .0, .05); x(boing(150, .5), q + 1.35, .08); q = s('s_knee'); x(slide_whistle(900, 260, .8), q + .30, .05)
q = s('s_fam'); [x(creak(.16, 260 + 40 * (i % 2), 330), q + .22 + .45 * i, .06, (-.4, .4)[i % 2]) for i in range(8)]; x(squeaky(.08, 1200), s('s_one') + .3, .05); x(sparkle(.6), L['one'].t1 + .0, .08); x(orch_hit(98, .4), s('s_oh') - .16, .20); x(crickets(.4), L['oh'].t1 + .04, .05)
c.bed(filt(white(s('s_down') - s('s_bad')), 300), s('s_bad'), .05); c.bed(neonhum(s('s_down') - s('s_bad'), False), s('s_bad'), .010)
q = s('s_fruit'); x(squeaky(.18, 900), w('fut', 'plastic') + .42, .12); x(clunk(500, .1), w('fut', 'plastic') + .40, .10); q = s('s_tv'); x(tear(.2), q + .10, .16); q = s('s_arrows'); [x(clunk(150 + 25 * (i % 2), .2), q + .30 * i, .12, (-.3, .3)[i % 2]) for i in range(int((e('s_arrows') - q) / .30))]
q = s('s_exit'); x(sniff(2), L['exit'].t1 + .02, .18); c.steps(q, e('s_exit') - .3, .22, .08, 200)
q = s('s_home'); x(cymbals(.9), q - .20, .10); x(clunk(400, .12), L['home'].t1 + .20, .20); x(squeaky(.10, 1000), L['home'].t1 + .30, .10)
q = s('s_rug'); x(crinkle(.3), q + .12, .06); x(rub(.35, 300, 3000), q + .12, .12); x(ding(1760), L['sir'].t1 + .02, .05); x(crickets(.7, 3), L['sir'].t1 + .18, .06)
q = s('s_down'); x(creak(.3, 160, 240), q + .1, .08); x(snoring(.6), L['dumb'].t1 + .0, .14); x(lampclick(), s('s_again') - .36, .16)
q = s('s_again'); c.bed(filt(white(c.TOT - q), 260), q, .05); x(cavedrip(1190), q + .9, .06); x(scream(.30, 420, 700), q + .02, .04)
q = s('s_pull'); x(creak(.26, 240, 520), L['pull'].t1 - .02, .14)
L['ow'].t1 and x(boing(210, .4), L['ow'].t1 + .02, .07); q = L['ow'].t1 + .28; x(boom(.8, 44), q, .20); [x(rub(.22, 200, 1400), q + .15 + .42 * i, .08, (-.4, .4)[i % 2]) for i in range(5)]; x(smallcough(1.0), q + .75, .12, -.4); [c.M.add(mbox(466.2 * 2 ** (n / 12), 1.2), q + .30 + .42 * i, .13) for i, n in enumerate((7, 4, 0, -1))]
EFFECT.update(wife=tight, clerk=lambda y: y, greg=tight); GAIN.update(wife=1.05, clerk=1.05, greg=1.15)
c.done(most=14, sir=17, ow=16, one=14, funny=14, oh=14)
