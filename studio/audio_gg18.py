import math
from audio_genius import *
# GG18. One tune, a small minuet in F, that moves house with him: a dry reed in the studio, electric piano, vibraphone and a band as the rent goes up, a slow music box when he can afford nothing, strings and harpsichord for the big house. In the closet the dry reed again, and the party comes through the ceiling.
c = Sound('gg18'); s, e, x, L, w = c.s, c.e, c.x, c.L, c.w; _ = None
A = (0, _, 4, 5, 7, _, 7, _, 9, _, 5, 7, 4, _, 0, _, 2, _, 4, 5, 7, _, 4, _, 5, 4, 2, 0, -1, _, _, _); BA = (0, 0, 5, 0, 7, 0, 7, 7); MI = tuple(None if n is None else {4: 3, 9: 8, -1: -1}.get(n, n) for n in A)
c.play(.02, s('s_one') - .02, A, (0,), .155, 349.2, 'reed', 'none', .75)
k = c.play(s('s_one'), s('s_ex') - .02, A, BA, .145, 174.6, 'epiano', 'snap', 1.0); c.play(s('s_ex'), s('s_lease') - .02, A, BA, .140, 349.2, 'uke', 'brush', 1.05)
k = c.play(s('s_lease'), s('s_furn') - .02, A, BA, .140, 174.6, 'epiano', 'snap', 1.0, v2='vibes'); c.play(s('s_furn'), s('s_lord') - .02, A, BA, .130, 174.6, 'synth', 'rock', .95, k=k, v2='marimba')
c.play(s('s_sub') + .62, s('s_evict') - .02, A, BA, .120, 174.6, 'steel', 'four', 1.05, k=8)
c.play(s('s_owe') + .1, s('s_condo') - .02, MI, (0, _, _, _) if 0 else (0, 0, 5, 7), .230, 349.2, 'reed', 'none', .75)
c.play(s('s_condo'), s('s_cant') - .02, A, BA, .135, 174.6, 'pluck', 'rock', 1.05, v2='vibes'); c.play(s('s_cant'), s('s_moves') - .02, MI, (0, 0, 5, 7), .250, 174.6, 'mbox', 'none', .9)
c.play(s('s_moves'), s('s_list') - .02, A, BA, .150, 349.2, 'uke', 'brush', 1.0); c.play(s('s_list'), s('s_buy') - .02, A, BA, .120, 174.6, 'pluck', 'rock', .9)
k = c.play(s('s_buy'), s('s_rent') - .02, A, BA, .130, 174.6, 'string', 'rock', 1.15, v2='pluck'); c.play(s('s_rent'), s('s_guests') - .03, A, BA, .108, 174.6, 'string', 'four', 1.10, k=k, v2='pluck')
q = s('s_last'); c.play(q + .05, c.TOT - .1, A, (0,), .155, 349.2, 'reed', 'none', .75)
P_ = Mix(c.TOT); old = c.M; c.M = P_; c.play(s('s_guests') + .8, c.TOT, A, BA, .122, 174.6, 'synth', 'four', 1.8); c.M = old; m = P_.b.copy(); a = int((q + .75) * SR); z = int((q + 1.75) * SR); low = np.stack([filt(filt(m[:, i], 260), 260) for i in (0, 1)], 1) * 1.25; op = np.stack([filt(m[:, i], 1400) for i in (0, 1)], 1) * .55; g = np.clip((np.arange(len(m)) - a) / max(1, z - a), 0, 1)[:, None]; m = low * (1 - g) + op * g; m[:int(q * SR)] = 0; c.M.b += m
def water(a, b, g=.05): c.bed(filt(white(b - a), [900, 6000], 'band'), a, g); c.bed(sizzle(b - a), a, g * .9)
def brushing(a, b): [x(filt(white(.05), [2500, 8000], 'band') * decay(.05, .02), t, .16) for t in np.arange(a, b, .13)]
water(0, s('s_one'), .07); brushing(.05, s('s_one') - .1); x(drip(1100), .03, .12)
q = s('s_one'); c.cash(w('one', '$')); x(creak(.4, 200, 300), q + .1, .06); q = s('s_success'); x(ringtone(1), q - .30, .05); x(squeaky(.08, 1500), L['one'].t1 + .02, .08)
q = s('s_ex'); x(shimmer((784, 988, 1175)), q + .05, .05); [x(bird(3000 + 300 * i, i + 1), q + .3 + .7 * i, .05, (-.5, .5)[i % 2]) for i in range(2)]; x(bark(.18, f0=260, f1=700, f2=1200), L['ex2'].t1 + .10, .20); x(clunk(300, .3), s('s_exdog') + .36, .16)
q = s('s_lease'); x(scribble(.4), q + .15, .12); x(paper_ if 0 else crinkle(.5), q + .5, .10); c.cash(w('lease', '$')); x(clunk(420, .2), q + 1.3, .12)
q = s('s_furn'); [(x(whoosh(.18), q + .25 + .36 * i, .10), x(boom(.4, 60 + 8 * i), q + .47 + .36 * i, (.42, .16, .22, .10, .05)[i]), x((dishes(.4, 8), clank(240, .4), crunch(.2), clunk(260, .3), clunk(200, .1))[i], q + .47 + .36 * i, .10)) for i in range(5)]; c.cash(w('furn', '$'), .14); x(meow(560, .4), L['furn'].t1 + .06, .14)
q = s('s_lord'); x(behind_door(crowd(1.1, 7)), q, .16); x(groan_ice(.1) * 0, q, 0); x(knock(240, .18), L['lord'].t1 + .02, .16)
q = s('s_sub'); x(doorslam(.5), q - .04, .26); x(crickets(.7, 3), q + .1, .06); x(tuba(116, .30), L['sub'].t1 + .10, .34, .3); x(tuba(87.3, .45), L['sub'].t1 + .42, .34, .3)
q = s('s_evict'); x(doorslam(.5), q - .30, .36); x(whoosh(.4), q + .45, .16); x(slide_whistle(500, 1300, .4), q + .3, .05); x(scream(.42, 560, 860), L['evict'].t1 + .12, .22); q = s('s_owe'); x(boom(.5, 48), q - .10, .34); x(slapf if 0 else clap(), q + .60, .22); c.steps(q + .8, q + 2.3, .33, .10, 230); c.cash(w('owe', '$'), .09); x(sniff(2), L['owe'].t1 + .10, .14)
q = s('s_condo'); [x(ding(1800 + 130 * ((i * 7) % 6)), q + .45 + .050 * i, .035, (-.4, .4)[i % 2]) for i in range(38)]; x(keyring(1.5, 3, 22), q + .45, .14); c.cash(w('condo', '$'))
q = s('s_cant'); c.bed(filt(white(e('s_cant') - q), 500), q, .05); x(slurp(.45), L['cant'].t1 + .02, .16); x(siren(1.2, 560, 900), q + .1, .015)
q = s('s_moves'); [x(ding(1500), q + .28 + 1.26 * i, .05) for i in range(2)]; x(chomp(), L['moves'].t1 - .02, .10); q = s('s_six'); c.cash(w('six', '$'), .09); [x(clunk(600 + 60 * i, .1), q + 1.05 + .07 * i, .10) for i in range(5)]; x(shimmer((784, 988, 1175, 1568)), L['six'].t1 + .04, .06)
q = s('s_list'); [(x(clunk(160, .3), t, .34), x(boom(.3, 70), t, .22)) for t in np.arange(q + .50, s('s_buy') - .1, math.pi / 9)]
q = s('s_buy'); [x(orch_hit(174.6 * r, .5), q - .10, .06) for r in (1, 1.25, 1.5)]; c.cash(w('buy', '$'), .15); x(partyhorn(.5, 440), L['buy'].t1 + .04, .10)
q = s('s_rent'); c.bed(crowd(e('s_cover') - q, 9), q, .09); c.steps(q + .05, s('s_cover'), .13, .14, 200); x(squeaky(.1, 1500), q + .7, .06); x(liftding(1), q + .02, .10); q = s('s_cover'); [x(thump(110), q + .16 * i, .20) for i in range(1, 6)]; x(boing(200, .5), q + .70, .14)
q = s('s_guests'); x(liftding(2), q - .02, .20); x(tape_stop(filt(tone(349, .4, (1, .5, .4)), 2000), .35), q - .02, .12); x(string(740, .9, .8), q + .36, .10); x(gulps(1), q + .72, .30); x(dishes(.1, 1) * 0, q, 0)
q = s('s_last'); water(q, c.TOT, .055); brushing(q + .1, q + .75); [x(thump(58), q + .80 + .366 * i, .26) for i in range(7)]; x(ding(988), q + 1.97, .16); x(power_down(.6, 180), q + 2.10, .12); x(crowd(1.6, 8), q + 1.3, .05)
c.done(most=17, list=16, evict=16, owe=15, condo=14)
