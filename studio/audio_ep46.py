from sound_shell import *
from sound_river import plopp, marimba, woodblock
from sound_bin import wingbeats, cornflow
from sound_greg import pitter
from sound_put import putt
from sound_bison import gallop40
from sound_rattle import owlasks, tss, slither, flick
from sound_rollbed import barefoot
from sound_ridge import winmotor
from sound_boots import steplight44
from sound_tent import rustle
from sound_raft import rubbery
from sound_fjord import rockfall, pebbles
import ep46 as E
# One tune, two speeds (shell46). A banjo runs with everybody; the tortoise has the same notes on a sousaphone, two and a half times as slow. When the man pulls his head in he has got it, too: the clarinet that belongs to him plays it at her speed. In the morning both speeds fit on top of each other, in major. The fire is loud outside, dull in the hole, and nearly gone when the door sits down.
R0 = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160); LOWV = lambda x: x + .55 * filt(x, 2200, 'high') - .30 * filt(x, 150)
ROOM['gopher'] = (.35, .06, 6500, .04); EFFECT['gopher'] = LOWV; GAIN['gopher'] = 1.06; ROOM['goslow'] = ROOM['gopher']; EFFECT['goslow'] = LOWV; GAIN['goslow'] = 1.10
K = Kit(E); X, M, B, at, L, song, chord = K.X, K.M, K.B, K.at, E.L, K.song, K.chord; TOT = K.TOT; clamp, lerp, ramp = E.clamp, E.lerp, E.ramp
hook, road, title, hole, guest, him, never, look, right, now, door, light, sun, soft_, end = [L[k] for k, _, _ in E.PLAN]; we = lambda l, i: l.words[i][2]
def env(x, a, pts): t = np.arange(len(x)) / SR + a; e = np.interp(t, [q[0] for q in pts], [q[1] for q in pts]); return x * (e[:, None] if x.ndim == 2 else e)
S = lambda k: at.get('s_' + k + '46') or at['s_' + k + '_46']; SO = ('sousa', 'pizzlow')
# ---- the fire, outside and from down here ----
fire = unit(wildfire46(TOT + .2)[:int(TOT * SR)]); dull = unit(inhole46(fire)); a = lambda k: S(k)[0]; b_ = lambda k: S(k)[1]; J = .012
def steps_(l): out = []; [out.extend(((t0, v0), (t1 - J, v1))) for t0, t1, v0, v1 in l]; return out
B.b += env(fire, 0, steps_([(0, b_('run'), .26, .26), (a('tort'), b_('tort'), .09, .09), (a('cross'), a('cross') + .30, .20, .25), (a('cross') + .30, b_('cross'), .30, .62), (a('down'), b_('down'), .34, .12), (a('title'), a('sand'), .0, .0), (a('sand'), a('sand') + .55, .10, .08), (a('sand') + .56, a('him'), .0, .0), (a('him'), b_('him'), .20, .24), (a('shell'), b_('shell'), .12, .14), (a('out'), b_('out'), .22, .30), (a('no'), b_('never'), .06, .05), (a('lookf'), b_('lookf'), .36, .50), (a('lookm'), b_('lookm'), .07, .06), (a('back'), b_('back'), .22, .16), (a('park'), b_('park'), .13, .13), (a('win'), a('win') + .75, .22, .06), (a('win') + .76, b_('proud'), .05, .03), (a('here'), b_('here'), .16, .85), (a('nodoor'), b_('nodoor'), .60, .66), (a('legs'), b_('legs'), .50, .34), (a('sit'), a('sit') + .50, .26, .04), (a('sit') + .51, TOT - 1.6, .012, .0), (TOT - 1.0, TOT, .0, .24)]))
B.b += env(dull, 0, steps_([(0, a('title') - J, 0, 0), (a('title'), b_('title'), .42, .22), (a('cut'), b_('cut'), .16, .12), (a('sand'), b_('sand'), .10, .08), (a('all'), b_('not'), .12, .10), (a('him'), b_('lookm'), .0, .0), (a('win'), a('win') + .3, .0, .10), (a('win') + .31, b_('pull'), .34, .26), (a('proud'), b_('proud'), .16, .14), (a('here'), b_('here'), .20, .55), (a('nodoor'), b_('nodoor'), .30, .34), (a('legs'), b_('legs'), .40, .36), (a('sit'), a('sit') + .5, .40, .26), (a('sit') + .51, b_('warm'), .24, .20), (a('over'), b_('over'), .24, .20), (a('knows'), b_('knows'), .16, .10), (a('sleep'), b_('sleep'), .06, .0), (a('sun'), TOT, 0, 0)]))
# ---- everybody runs ----
p, q = S('run'); song(shell46(0, 16, q / 16.0, ('banjo', 'pizz'), kick=.8), .012, q, -25.0, cut=True); X.add(gallop40(1.9, .30, 3), .10, .16, -.3); [X.add(whoosh(.40), t, .07, pn) for t, pn in ((.05, -.4), (.75, .4), (1.35, -.2))]; X.add(wingbeats(5, .20, 3), .45, .05, .4)
p, q = S('tort'); song(shell46(0, 4, (q - p) / 4.0, SO, slow=True, comp=.8), p + .03, q, -30.5, cut=True); X.add(chew46(2, .40), p + .30, .07, .1)
p, q = S('cross'); z = road.at(5) - .02; X.add(whoosh(1.15, True), z - 1.0, .22, 0); X.add(boom(1.6, 40), z, .38, 0); chord([38, 45, 50, 53, 56], p, q - p - .02, -27, 14, .8, trem=11.0, att=.8, rel=.03); X.add(rockfall(1.2, 5), z, .12, 0); X.add(brakes(.32, 1500, 4), z + .22, .05, 0); M.add(bassdrum(1.1, 1.2, 3), z, .20, 0)
p, q = S('down'); song(shell46(4, 8, (q - p) / 4.0, SO, slow=True, comp=.9), p + .02, q, -28.0, cut=True); X.add(burrow(1.4, 9, 12.0), p + .10, .10, 0); X.add(whoosh(.30), p + .40, .05, .4)
p, q = S('title'); M.add(bassdrum(1.2, 1.3, 3), p + .05, .28); chord([26, 38, 50, 57, 62, 65], p + .05, q - p - .05, -29.5, 13, .7, att=.04, rel=.4); [(M.add(harp(m2(k - 12), 1.7, i), p + .12 + .27 * i, .11, -.3 + .15 * i), M.add(pizz(k - 12, .5, i + 1), p + .12 + .27 * i, .09, 0)) for i, k in enumerate((74, 76, 77, 74, 81))]; X.add(sandrun46(1.2, 4), p + .3, .055, .3); X.add(plopp(170), p + .10, .06, 0)
# ---- fifteen feet ----
p, q = S('cut'); X.add(tape_zip(.62), p + .02, .13, -.1); X.add(pop(620), hole.at(1), .13, .3); X.add(ding(m2(86)), hole.at(1) + .02, .06, .3); song(shell46(8, 12, (q - p) / 4.0, SO, slow=True, comp=.7), p, q, -30.0, cut=True); X.add(sandrun46(1.2, 6), p + .4, .035, 0)
p, q = S('sand'); z = hole.at(5); X.add(flame46s(1.25, z - p - .02), p + .03, .24, -.1); X.add(poof(.5), z + .44, .13, 0); [M.add(pizz(k, .5, i), p + .06 + .14 * i, .10, -.2 + .1 * i) for i, k in enumerate((62, 65, 69, 74))]; [M.add(pizz(k, .5, i), z + .06 + .13 * i, .10, .2 - .1 * i) for i, k in enumerate((74, 69, 65, 62, 50))]; M.add(bassdrum(.9, .8, 3), z + .44, .16)
p, q = S('all'); song(shell46(8, 16, (q - p) / 8.0, ('pizz', 'sousa'), bass_=.8, comp=.6, brush_=.6), p, q, -28.5, cut=True); X.add(pitter(1.6, 13, 4, 1900), p + .05, .11, .2)
p, q = S('rabbit'); X.add(boing(210, .35), p + .05, .10, -.2); [M.add(banjo46(k, .3, i), p + .06 + .11 * i, .11, -.2) for i, k in enumerate((74, 77, 81))]
p, q = S('owl'); X.add(owlasks(), p + .06, .15, .2)
p, q = S('mouse'); [X.add(squeaky(.07, 3300 + 300 * i, i + 2), p + .10 + .16 * i, .055, .3) for i in range(3)]; [M.add(glock(m2(k + 12), .5), p + .10 + .13 * i, .06, .3) for i, k in enumerate((81, 86, 84))]
p, q = S('snake'); X.add(slither(1.7, 24), p + .02, .10, -.2); X.add(tss(.42, 50), p + .16, .06, -.3); chord([38, 39, 45], p, q - p - .02, -31, 15, .6, trem=7.0, att=.5, rel=.02); [M.add(bassoon(m2(k), .16), t, .12, -.2) for k, t in ((50, guest.at(7)), (49, guest.at(10)), (47, guest.at(12)))]; X.add(gulps(1, .2), we(guest, 12) + .05, .10, .3)
p, q = S('not'); [X.add(tick(1500), p + .34 + .19 * i, .085, -.2) for i in range(6)]; M.add(tuba(m2(38), .30), guest.at(14) + .28, .11, 0); [M.add(harp(m2(k), 1.2, i), guest.at(14) + .28, .05, 0) for i, k in enumerate((50, 57, 62, 66))]
# ---- him ----
p, q = S('him'); X.add(two(footsteps(.7, 3.2, 5)), p + .15, .05, .2); song(shell46(0, 6, (q - p) / 6.0, ('clar', 'pizz'), bass_=.9, comp=.5, brush_=.5), p, q, -28.0, cut=True)
p, q = S('shell'); X.add(two(putt(38, q - p - .05, 21.0, 2)), p, .055, 0); X.add(pop(560), him.at(7), .12, 0); X.add(pop(700), him.at(9), .09, -.2); [X.add(pop(480 + 90 * i), him.at(11) + .11 * i, .09, -.3 + .6 * i) for i in (0, 1)]; song(shell46(0, 7, (q - p) / 7.0, ('clar', 'sousa'), slow=True, comp=.6, bass_=.8), p, q, -29.0, cut=True)
p, q = S('out'); X.add(clunk(150, .6), p + .10, .16, 0); X.add(woodcreak(.5), p + .16, .04, 0); [X.add(beltchime(), p + .42 + .52 * i, .070, .2) for i in range(3)]; chord([45, 46, 52], p + .1, q - p - .12, -29, 16, .6, trem=8.0, att=1.0, rel=.02)
p, q = S('no'); [(M.add(bassdrum(1.1, .7, 3), never.at(i) + .03, .26, 0), M.add(p46(wind([(0, .22, k, 1.0)], .5, 'sousa')), never.at(i) + .03, .17, 0), M.add(p46(wind([(0, .22, k + 12, 1.0)], .5, 'bone')), never.at(i) + .03, .08, .2)) for i, k in enumerate((38, 37, 36))]
p, q = S('never'); [(M.add(p46(wind([(0, .30, k, 1.0)], .6, 'sousa')), never.at(i), .13, 0), M.add(pizz(k + 12, .4, 2), never.at(i), .09, 0)) for i, k in ((3, 38), (4, 41), (5, 45), (8, 38))]; chord([38, 45, 50, 53], never.at(8), q - never.at(8) - .05, -32, 17, .5, att=.03, rel=.2); M.add(bassdrum(1.0, .9, 3), never.at(8), .20)
p, q = S('lookf'); chord([38, 44, 50, 53], p, q - p - .02, -28, 18, .8, trem=11.0, att=.5, rel=.02); X.add(boom(1.0, 46), look.at(4), .20, 0); X.add(squeaky(.12, 2500), look.at(4) + .22, .035, .2)
p, q = S('lookm'); X.add(chew46(3, .36, 5), p + .16, .085, 0); X.add(tick(1900), q - .10, .03, 0)
p, q = S('back'); z = look.at(12) - .02; X.add(two(footsteps(max(.2, z - p - .35), 7.5, 3)), p + .06, .12, 0); X.add(clunk(120, .7), z, .26, 0); X.add(knock(96, .25), z, .30, 0); X.add(buckle(), z + .36, .11, .1); M.add(p46(wind([(0, .35, 38, 1.0)], .7, 'sousa')), z, .13, 0); [M.add(harp(m2(k), 1.3, i), z + .36 + .04 * i, .05, 0) for i, k in enumerate((57, 62, 65))]
# ---- what a tortoise would do ----
p, q = S('park'); X.add(two(putt(38, q - p - .25, 24.0, 2)), p, .075, 0); X.add(pebbles(7, 4), p + .15, .05, .3); X.add(two(cornflow(1.1, 260.0, 4, 900.0, 5200.0)), p + .1, .055, 0); X.add(brakes(.26, 1350, 4), q - .42, .045, 0); X.add(clunk(200, .4), q - .16, .08, 0); song(shell46(0, 8, (q - p) / 8.0, ('clar', 'pizz'), bass_=1.0, comp=.6, brush_=.7), p, q, -28.0, cut=True)
p, q = S('win'); X.add(winmotor(.66), p + .06, .15, 0); X.add(knock(140, .14), p + .72, .16, 0); song(shell46(8, 12, (q - p) / 4.0, ('clar', 'pizz'), bass_=1.0, comp=.6, brush_=.0), p, q, -29.0, cut=True)
p, q = S('vent'); [X.add(click(1400 + 160 * i), right.at(9) + .10 + .10 * i, .10, -.3 + .2 * i) for i in range(4)]; X.add(knock(300, .10), right.at(10) + .06, .13, 0); song(shell46(12, 16, (q - p) / 4.0, ('clar', 'pizz'), bass_=1.0, comp=.6, brush_=.0), p, q, -29.0, cut=True)
p, q = S('floor'); X.add(thump(72), right.at(14) - .06, .24, 0); X.add(two(rustle(.8, 5)), right.at(15) - .05, .11, 0); song(shell46(16, 22, (q - p) / 6.0, ('clar', 'sousa'), slow=True, comp=.6), p, q, -29.5, cut=True)
p, q = S('pull'); song(shell46(4, 8, (q - p) / 4.0, ('clar', 'sousa', 'pizzlow'), slow=True, comp=1.0), p, q, -26.5, cut=True); X.add(plopp(230), right.at(23) + .02, .15, 0); X.add(two(rustle(.35, 8)), right.at(20) + .1, .06, 0)
p, q = S('proud'); chord([38, 45, 54, 57, 62], p, q - p - .05, -30, 19, .7, att=.10, rel=.3); z = now.at(3); [(M.add(harp(m2(k), 1.8, i), z + .03 * i, .075, -.3 + .1 * i)) for i, k in enumerate((50, 57, 62, 66, 69, 74))]; M.add(glass(m2(86), 2.0), z, .06, .2); X.add(chew46(3, .34, 9), z + .85, .11, 0); M.add(p46(wind([(0, .7, 38, 1.0)], 1.1, 'sousa')), z, .12, 0)
# ---- it is here ----
p, q = S('here'); chord([33, 38, 44, 50], p, S('nodoor')[1] - p - .02, -26, 20, .8, trem=12.0, att=1.2, rel=.05); X.add(boom(1.8, 36), door.at(2), .42, 0); X.add(whoosh(1.0, True), door.at(2) - .85, .16, 0); X.add(rockfall(1.4, 7), door.at(2) + .05, .12, 0)
p, q = S('nodoor'); M.add(two(strings([76, 77], q - p - .02, 5, .7, trem=13.0, att=1.6, rel=.02)), p, .075, 0); [X.add(squeaky(.08, 3300 + 200 * i, i), p + .5 + .34 * i, .04, (-.4, .4)[i % 2]) for i in range(3)]; X.add(gasp(.30, 4), p + .12, .06, -.2); X.add(heartbeat(), door.at(4), .16, 0); X.add(heartbeat(), door.at(4) + .75, .18, 0); X.add(two(sandrun46(1.7, 9)), p + .1, .06, 0)
# ---- the door ----
p, q = S('legs'); lt = lighttune(.50, 'glass', 2.0); M.add(lt[:int(4.4 * SR)], light.at(2) - .06, .16, .1); [X.add(steplight44(i), p + .16 + .48 * i, .11, (.3, -.1, 0)[i]) for i in range(3)]; chord([38, 50, 57, 62, 65], p + .3, S('warm')[1] - p, -35, 21, .4, att=.8, rel=.5)
p, q = S('sit'); X.add(thump(80), light.at(6) - .02, .20, 0); X.add(two(rustle(.5, 6)), light.at(6) - .20, .09, 0); X.add(two(sandrun46(.5, 3)), light.at(6) + .04, .05, 0)
p, q = S('warm'); X.add(clink(2700), p + .10, .10, -.2); [M.add(glass(m2(k), 1.7), p + .12 + .12 * i, .05, .2) for i, k in enumerate((81, 86))]; X.add(two(rustle(.2, 9)), p + .5, .03, 0)
p, q = S('over'); X.add(blinker(q - p - .1) if q - p > .5 else tick(), p + .08, .09, .3); chord([38, 53, 57, 62, 67], p, S('knows')[1] - p, -35, 22, .4, att=.5, rel=.5)
p, q = S('knows'); lt2 = lighttune(.40, 'mbox', 2.0); M.add(lt2[:int(2.6 * SR)], p + .30, .055, -.2); M.add(harp(m2(38), 2.0, 3), light.at(24), .09, 0)
p, q = S('sleep'); X.add(snoring(.55, 4, 120.0), p + .10, .060, -.2); X.add(at_pitch(snoring(.40, 7), 1.9), p + .62, .035, .3); X.add(at_pitch(snoring(.30, 5), 3.0), p + .92, .018, .1)
# ---- morning ----
p, q = S('sun'); [M.add(harp(m2(k), 2.0, i), p + .02 + .035 * i, .080, -.4 + .1 * i) for i, k in enumerate((38, 50, 57, 62, 66, 69, 74, 78, 81))]; chord([50, 57, 62, 66, 69], p, q - p + .3, -30, 23, .8, att=.15, rel=.4); X.add(chirps(9, 3500, 5), p + .35, .035, .4); M.add(cymbals(1.8, 2), p, .07, 0)
p, q = S('mouse2'); z = S('comes')[0]; song(shell46(0, 16, (z - p) / 16.0, ('banjo', 'whistle'), True, bass_=0, comp=.9, kick=.6), p, z, -26.0, cut=True); song(shell46(0, 5, (z - p) / 5.0, SO, True, slow=True, comp=.0, bass_=.5), p, z, -27.0, cut=True); X.add(pitter(1.7, 15, 3, 2600), sun.at(3) - .1, .10, .3); X.add(tss(.30, 51), q - .55, .08, -.3); X.add(slither(.6, 23), q - .40, .10, -.2)
p, q = S('comes'); song(shell46(8, 13, (q - p) / 5.0, ('clar', 'sousa'), True, slow=True, comp=.8), p, q, -27.5, cut=True); X.add(clunk(150, .5), p + .12, .13, 0); [X.add(crunch(.16), soft_.at(3) + .1 + .42 * i, .06, .1) for i in range(3)]
p, q = S('soft'); [M.add(harp(m2(k), 1.6, i), soft_.at(7) + .03 * i, .055, 0) for i, k in enumerate((57, 61, 64, 69))]; X.add(two(rubbery(.24, 420, 3)), soft_.at(9) + .06, .10, 0); X.add(toy_squeak(), soft_.at(9) + .08, .07, 0); [M.add(p46(wind([(0, d_, k, 1.0)], .8, 'sousa')), soft_.at(9) + .42 + t, .12, 0) for t, d_, k in ((0, .16, 45), (.20, .36, 38))]
# ---- two weeks ----
p, q = S('black'); X.add(two(air45(1.6)), p, .10, 0); X.add(two(ash39(1.3)), p, .05, 0); chord([38, 45, 50, 53], p, S('sad')[1] - p - .02, -32, 24, .4, att=.3, rel=.05); X.add(woodcreak(.6), p + .50, .035, .4)
p, q = S('sad'); song(shell46(4, 8, (q - p) / 4.0, ('clar',), slow=True, bass_=.0, comp=.0), p + .02, q, -28.5, cut=True)
p, q = S('two'); [X.add(woodblock(900 if i % 2 else 760, .07), p + .10 + .105 * i, .055, (-.2, .2)[i % 2]) for i in range(int((q - p - .1) / .105))]; g = grow46(q - p - .25); M.add(g, p + .12, .20, 0); X.add(whoosh(1.2, True), p + .3, .06, 0)
p, q = S('salad'); z = end.at(11); X.add(crunch(.18), z + .56, .20, 0); X.add(two(chomp()), z + .54, .14, 0); [X.add(crunch(.15), z + .98 + .36 * i, .13 - .02 * i, 0) for i in range(2)]; [M.add(p46(wind([(0, d_, k, 1.0)], .9, 'sousa')), z + t, .13, 0) for t, d_, k in ((.02, .20, 45), (.28, .42, 38))]; [M.add(harp(m2(k), 1.8, i), z + .28 + .02 * i, .06, -.2 + .1 * i) for i, k in enumerate((50, 57, 62, 66, 69))]; X.add(chirps(4, 3300, 4), p + .06, .03, .5)
X.add(pop(620), TOT - .97, .08, 0); song(shell46(24, 30, .151, ('banjo', 'pizz'), bass_=.6, comp=.5, brush_=.6), TOT - 6 * .151, TOT, -28.0, cut=True)
if __name__ == '__main__': K.finish('ep46', {'title': 9.5, 'hook': 14, 'road': 12, 'him': 12, 'never': 12, 'door': 12, 'right': 12, 'guest': 11.5, 'light': 12, 'soft': 12}, ((hook, 4, .30), (hook, 5, .30), (hook, 6, .25), (hook, 7, .10)))
