from audio_genius import *
# GG21. The band is the kitchen: pots, spoons, a pepper mill and a jaw harp, a G minor funk on what lies around. At night only the pots, dripping; for the lasagna four strings and a choir of glasses; for Linda nothing at all, both times.
c = Sound('gg21'); s, e, x, L, w = c.s, c.e, c.x, c.L, c.w; _ = None
def pot(f, d=.22): return filt(tone(f, d, (1, .1, .55, .1, .35, .2)), 5200) * decay(int(d * SR) / SR, .06)[:len(tone(f, d, (1,)))]
RF = (0, _, 0, 3, _, 5, _, 6, 5, _, 3, _, 0, _, -2, _); PT = (784, 0, 0, 988, 0, 0, 880, 0, 784, 0, 1175, 0, 0, 988, 0, 659)
def kit(a, b, k=0, z=.118, g=1.0, bass=True, pots=True, full=True):
    t = a
    while t < b - .04:
        j = k % 16; n = RF[j]
        if bass and n is not None: c.M.add(upright(98.0 * 2 ** (n / 12), .28), t, .50 * g); full and c.M.add(twang(98.0 * 2 ** (n / 12 + 1), .30), t, .13 * g, -.3)
        if pots and PT[j]: c.M.add(marimba(PT[j], .12), t, .10 * g, .35); c.M.add(ping(PT[j] * 2.01, .16), t, .05 * g, .4)
        if full and j % 8 == 4: c.M.add(clank(420, .16), t, .10 * g, -.2); c.M.add(clap(), t, .10 * g)
        if j % 8 in (0, 5) and full: c.M.add(drum(56, .2), t, .36 * g)
        if j % 2 == 0: c.M.add(shaker(.06), t, .10 * g, .25)
        t += z; k += 1
    return k
k = kit(.02, s('s_thief') - .02, 0, g=.9); k = kit(s('s_thief'), s('s_name') - .02, k); k = kit(s('s_name'), w('name', 'gone') - .05, 0); k = kit(w('name', 'note') - .1, s('s_note') + .02, 0, full=False); k = kit(s('s_note') + .55, s('s_sauce') - .02, 8, g=.7, bass=False)
k = kit(s('s_sauce'), s('s_gone2') - .03, 0, .108, 1.05); k = kit(s('s_note2') + .5, s('s_now') - .02, 8, g=.7, bass=False); k = kit(s('s_now'), w('now', 'goes') - .05, 0, .124, 1.0)
kit(s('s_care') + .05, s('s_night') - .05, 0, .124, .9, pots=True)
[c.M.add(marimba(f, .5), s('s_night') + .1 + .52 * i, .15, (-.3, .3)[i % 2]) for i, f in enumerate((392, 466, 370, 392, 311, 392, 466, 370))]
[c.M.add(string(98 * m, 1.6, .5), s('s_gus') + .05, .16) for m in (1, 1.5, 2.4)]; kit(s('s_tongs'), s('s_two') - .05, 0, .118, .7, full=False)
q = s('s_two'); [c.M.add(string(f, 1.3, .5), q + .15 + .8 * i, .15) for i, f in enumerate((196, 233.1, 293.7, 311.1))]; [c.M.add(epiano(f, .9), q + .15 + .8 * i, .10) for i, f in enumerate((392, 466, 587, 622))]
q = s('s_las'); [c.M.add(string(f, 1.8, .7), q + .04 + .03 * i, .16) for i, f in enumerate((196, 246.9, 293.7, 392, 493.9))]; [c.M.add(sing(f, 1.4, i + 1), q + .1, .10, (-.4, .4)[i % 2]) for i, f in enumerate((392, 493.9, 587.3))]; [c.M.add(vibes(f, 1.1), q + .15 + .15 * i, .11) for i, f in enumerate((784, 988, 1175, 1568, 1976))]
q = s('s_cry'); [c.M.add(string(f, .9, .6), q + .10 + .45 * i, .18) for i, f in enumerate((587.3, 554.4, 523.3, 493.9))]
kit(s('s_next'), w('next', 'gone') - .05, 0, .112, .9); kit(s('s_hole') + .02, s('s_again') - .02, 0, .096, 1.1); kit(s('s_again'), w('again', 'goes') - .02, 0, .118, 1.0); kit(s('s_scoot') + .05, s('s_end') - .12, 8, .118, .7, pots=False)
B = lambda a, b, g=.05: c.bed(crowd(b - a, 6), a, g)
x(splat(.4), .04, .20); x(slurp(.5), .10, .08); x(bubbling(.6, 14), .1, .06); x(whoosh(.2), .82, .10); x(clank(900, .2), 1.06, .10); B(0, s('s_thief'))
q = s('s_thief'); x(creak(.25, 180, 260), q, .08); c.bed(mains(e('s_thief') - q) * .3, q, .02); x(scream(.45, 520, 720), L['thief'].t1 + .0, .16)
q = s('s_name'); x(crunch(.2), q + .12, .16); x(poof(.4), w('name', 'gone') - .03, .24); x(clap(), w('name', 'note') - .12, .0); x(crinkle(.2), L['name'].t1 - .02, .16); x(boom(.5, 55), L['note'].t0 - .10, .16); x(sniff(1), L['note'].t1 + .05, .08)
q = s('s_sauce'); x(sizzle(e('s_sauce') - q), q, .09); [x(plip(700 + 60 * i), q + .25 + .588 * i, .12) for i in range(4)]; x(clunk(260, .3), w('sauce', 'illegal') - .04, .16); x(siren(.5, 600, 1000), w('sauce', 'nine') + .05, .04); q = s('s_gone2'); x(poof(.4), q + .10, .22); c.bed(torchroar(s('s_now') - q), q, .13); x(crinkle(.2), s('s_note2') - .06, .16)
q = s('s_now'); B(q, s('s_night'), .045); [x(squeaky(.06, 1300 + 200 * (i % 2)), q + .3 + .55 * i, .04) for i in range(2)]; q = s('s_walk'); c.steps(q, q + .5, .2, .20, 260); x(chomp(), L['now'].t1 + .02, .34); q = s('s_linda'); x(slurp(.35), L['linda'].t1 + .02, .10)
q = s('s_care'); [x(chomp(), q + .12 + .33 * i, .09, (-.5, .5)[i % 2]) for i in range(5)]; [x(plip(1500), q + .3 + .4 * i, .03) for i in range(4)]; x(chatter(6, .09), L['care'].t1 + .02, .12)
q = s('s_night'); c.bed(neonhum(s('s_las') - q, False), q, .010); [x(tick(1700 - 300 * (i % 2)), q + .05 + .5 * i, .16) for i in range(4)]; x(drip(900), q + .75, .10); x(creak(.7, 120, 260), w('night', 'door') - .12, .26)
q = s('s_gus'); x(boom(1.0, 40), q, .40); c.steps(q + .28, q + .8, .26, .30, 110); [x(breath_in(.5), q + .15, .20), x(breath_out(.6), q + 1.2, .20)]
q = s('s_tongs'); [x(clank(1300, .12), q + .15 + .5 * i, .08) for i in range(2)]; x(growl(1.1, 60, 80, .5), q + .1, .12); x(bubbling(1.0, 16), q + .1, .08); q = s('s_trash'); x(boom(.6, 60), q + .20, .40); x(clank(200, .4), q + .21, .20); x(blow(.6), q + .32, .28); c.bed(torchroar(s('s_two') - q - .3), q + .3, .16)
q = s('s_two'); x(suck if 0 else rub(.25), q + .06, .12); x(squeaky(.12, 800), q + .12, .08); q = s('s_las'); x(clunk(180, .4), q + .36, .18)
q = s('s_cry'); [x(plip(900 + 90 * (i % 4)), q + .15 + .17 * i, .09, (-.3, .3)[i % 2]) for i in range(11)]; x(sniff(3), L['cry'].t1 + .02, .18); c.bed(lapping(e('s_cry') - q), q, .05)
q = s('s_next'); B(q, c.TOT); x(ding(1760), q + .06, .07); x(clank(1500, .1), q + .1, .07); q = s('s_hole'); x(orch_hit(98, .5), q, .16); x(twang(110, .8), q + .02, .2)
q = s('s_again'); x(slide_whistle(300, 620, .25), w('again', 'turkey') - .12, .05); q = s('s_scoot'); x(gasp(.3), q - .06, .16); x(rub(.3, 200, 1200), L['scoot'].t1 + .0, .18)
q = s('s_end'); x(whoosh(.2), q - .16, .10); x(squeaky(.08, 1500), L['end'].t1 + .10, .05); x(slurp(.45), L['end'].t1 + .18, .16); x(crickets(.7, 3), L['end'].t1 + .3, .08)
EFFECT['gus'] = tight; GAIN['gus'] = 1.05; GAIN['linda'] = 1.05
c.done(most=14, scoot=13, linda=14, end=14)
