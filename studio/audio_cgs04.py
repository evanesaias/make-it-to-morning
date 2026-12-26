from cg_sound import *
from sound import GAIN, EFFECT
import sound as SND
import cgs04 as E
# A small two-step in F major with a cash register for a drummer. When the register says NO SALE the band has nothing left to play. Eight, eight, nothing: A A F.
SND.ROOM['juettner'] = (.4, .07, 5000, .05); GAIN['juettner'] = 1.0
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, who, rule, hunt, greed, fire, poker, admit, never, sm, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V); Q = .235
BS = notes('F2:1 C3:1 F2:1 C3:1 D2:1 A2:1 D2:1 A2:1 G2:1 D3:1 G2:1 D3:1 C3:1 G2:1 C2:1 E2:1'); OF = notes('-:.5 A3+C4:.5 -:.5 A3+C4:.5 -:.5 A3+C4:.5 -:.5 A3+C4:.5 -:.5 A3+D4:.5 -:.5 A3+D4:.5 -:.5 F3+A3:.5 -:.5 F3+A3:.5 -:.5 As3+D4:.5 -:.5 As3+D4:.5 -:.5 G3+As3:.5 -:.5 G3+As3:.5 -:.5 G3+C4:.5 -:.5 G3+C4:.5 -:.5 As3+E4:.5 -:.5 As3+E4:.5')
TN = notes('A4:.75 As4:.25 C5:1 A4:.5 F4:.5 C4:1 D4:.75 E4:.25 F4:1 A4:1 -:1 As4:.75 A4:.25 G4:1 D5:.5 As4:.5 G4:1 E4:.5 F4:.5 G4:.5 E4:.5 C4:1 -:1'); BR = notes('D2:.5 D2:.25 D2:.25')
def band(a, b, w='boct', g=1.0, off=0, beat=Q):
    if 'b' in w: seq(M, a, b, BS, beat, lambda f, d: pluckb(f, .42), .42 * g)
    if 'o' in w: seq(M, a, b, OF, beat, lambda f, d: accord(f, d * .8), .15 * g, .3)
    if 'c' in w: seq(M, a, b, TN, beat, clar, .19 * g, -.25)
    if 't' in w: seq(M, a, b, BR, beat, lambda f, d: brushk(.11), .10 * g, .4)
def ring_up(t, g=1.0, drawer=False):
    """Key, spring, bell; and the drawer when it opens."""
    X.add(clunk(330, .25), t, .13 * g); X.add(clank(1250, .3), t + .04, .05 * g); X.add(ding(N['F6']) + .7 * ding(N['A6']), t + .10, .13 * g)
    if drawer: X.add(rub(.18, 200, 1800), t + .12, .26 * g); X.add(clunk(180, .4), t + .28, .20 * g); [X.add(clank(1900 + 260 * i, .2), t + .30 + .05 * i, .035 * g, .2 * i) for i in range(3)]
def ps(k, i): return k.at(i) - .04
# ---- the hook ----
band(.03, at('s_ten')[0], 'boct', .95); X.add(crinkle(.3), .05, .26)
a, b = at('s_spell'); X.add(swish(.35), a + .10, .22); X.add(boing(210, .5), hook.at(7) - .03, .13)
a, b = at('s_walk'); X.add(steps(5, .32, 1000), a + .05, .18, -.3); [X.add(squeaky(.14, 1500, i), a + .2 + .42 * i, .035, .3) for i in range(4)]
ring_up(at('s_ten')[0] + .04, 1.1)
# ---- who he is ----
band(at('s_ny')[0], at('s_him')[0], 'boct', .95); a, b = at('s_ny'); X.add(horn(.25), a + .1, .05, -.5); X.add(horn(.18), a + .42, .04, .5)
a, b = at('s_him'); seq(M, a, b, notes('F2:2 D2:2'), Q, lambda f, d: pluckb(f, .8), .42); M.add(clar(N['A3'], .9), a + .2, .18); X.add(dishes(.4, 5, 3), a + .3, .04, .3)
band(at('s_junk')[0], at('s_badly')[0], 'bct', .95); a, b = at('s_junk'); [X.add(squeaky(.14, 1400, i + 9), a + .1 + .40 * i, .035, .3) for i in range(4)]; [X.add(clank(420 + 130 * (i % 3), .4), a + .18 + .36 * i, .05, .4) for i in range(4)]
a, b = at('s_kitchen'); [(X.add(rub(.16, 300, 2400), a + .10 + .40 * i, .16), X.add(clunk(260, .25), a + .26 + .40 * i, .16)) for i in range(7)]; X.add(bubbling(1.6, 14), a + .4, .06, .5)
a, b = at('s_badly'); X.add(slide_whistle(620, 240, .42), a + .02, .10); X.add(splat(), a + .05, .30)
# ---- why nobody stops him ----
band(at('s_why')[0], at('s_ring1')[0], 'bot', .95); a, b = at('s_why'); X.add(ding(N['C6']), a + .05, .06, .5); X.add(crinkle(.22), a + .75, .18)
ring_up(rule.at(6) - .02, .9)
a, b = at('s_shops'); band(a, b, 'boct', .95); [(X.add(ding(N[k]), a + .10 + .42 * i, .06, -.3 + .15 * i), X.add(scribble(.16), a + .36 + .42 * i, .14, -.3 + .15 * i)) for i, k in enumerate(('C6', 'D6', 'E6', 'F6', 'G6'))]
a, b = at('s_drawer'); X.add(crinkle(.2), a + .35, .20); X.add(clunk(190, .4), a + .58, .22); seq(M, a, b, notes('F2:1 C2:1'), Q, lambda f, d: pluckb(f, .42), .38)
# ---- the hunt: eight, eight, nothing ----
a, b = at('s_agents'); M.add(cluster(43.65, 1.4), a + .02, .20); X.add(lampclick(), a + .04, .16); X.add(steps(3, .3, 800), a + .2, .14)
a, b = at('s_file'); X.add(stamp_(), a + .18, .30); w8 = hunt.at(8); [M.add(clar(N[k], .22) + .7 * pluckb(N[k] / 4, .22), w8 + .02 + .20 * i, .26) for i, k in enumerate(('A4', 'A4', 'F4'))]; X.add(stamp_(), w8 - .03, .40)
band(at('s_pins')[0], at('s_nosale')[0] - .06, 'boct', 1.0); a, b = at('s_pins'); [X.add(tick(1500 + 90 * (i % 5)), a + .18 + .040 * i, .20, -.3 + .2 * (i % 4)) for i in range(28)]
a, b = at('s_warn'); X.add(flutter(b - a - .1, 17), a, .15); X.add(flutter(b - a - .3, 11), a + .2, .10, .5); X.add(stamp_(), hunt.at(17), .36); X.add(stamp_(), hunt.at(22), .24)
a, b = at('s_nosale'); ring_up(a + .02, .9, True); X.add(ding(N['F5']), a + .55, .05); M.add(clar(N['F3'], .6), a + .45, .14)
# ---- greedy and not greedy ----
a, b = at('s_trap'); band(a, at('s_15')[0], 'bt', .95); X.add(woodcreak(.5, seed=5), a + .1, .14); X.add(steps(4, .30, 900), a + .15, .14, -.5); X.add(twang(150, .5), a + 1.0, .06)
a, b = at('s_little'); X.add(steps(4, .22, 1300), a + .03, .14); X.add(bark(.16, 330), a + .55, .06, .4)
ring_up(greed.at(13) - .03, .9)
a, b = at('s_list'); band(a, b - .1, 'boct', .95); X.add(pop(330), greed.at(17), .20, -.2); X.add(keyring(.3), greed.at(18), .13); X.add(bark(.18, 320, 1), greed.at(23) + .02, .11, .2); X.add(bark(.16, 340, 2), greed.at(23) + .30, .08, .2)
# ---- the fire, the snow, the boys ----
a, b = at('s_fire'); X.add(housefire(b - a + .2), a, .20); X.add(siren(b - a, 500, 900, 1.4) * adsr(b - a, .1, .3), a, .045, .4); seq(M, a, at('s_snow')[0], notes('D2:1 F2:1 A2:1 F2:1 As1:1 D2:1 E2:1 C2:1'), Q, lambda f, d: pluckb(f, .42), .42); seq(M, a, at('s_snow')[0], notes('A4:.5 F4:.5 D4:1 As4:.5 G4:.5 E4:1'), Q, clar, .15, -.3)
a, b = at('s_throw'); [X.add(whoosh(.28, False), a + .05 + .30 * i, .12, .2 + .1 * i) for i in range(5)]; X.add(clank(300, .8), a + .85, .12, .4); X.add(dishes(.5, 9, 5), a + 1.25, .09, .5)
a, b = at('s_snow'); X.add(snowslide(1.0) * .8, a + .1, .12); [M.add(vibes(N[k], 1.0), a + .1 + .30 * i, .12, -.2 + .13 * i) for i, k in enumerate(('C6', 'A5', 'F5', 'C5'))]
a, b = at('s_dig'); band(a, at('s_poker')[1] - .05, 'boct', .95); [X.add(crunch(.18), a + .10 + .32 * i, .20, -.2 + .2 * (i % 3)) for i in range(4)]; X.add(gasp(.3), fire.at(25) - .1, .08); X.add(crinkle(.25), fire.at(25), .20)
a, b = at('s_plates'); X.add(clank(520, .8), a + .16, .15, -.2); X.add(clank(610, .8), a + .34, .13, .2)
a, b = at('s_poker'); [X.add(flaps(3, .05), a + .1 + .3 * i, .10, -.4 + .4 * i) for i in range(3)]; X.add(knock(300, .15), poker.at(2), .24)
a, b = at('s_father'); X.add(steps(3, .36, 600), a, .24); X.add(crinkle(.25), a + .5, .18); M.add(clar(N['C3'], 1.5), a + .1, .18)
a, b = at('s_looks'); X.add(pop(200), a + .10, .24); M.add(cluster(65.4, 1.4), a + .05, .24)
# ---- he admits it ----
a, b = at('s_door'); X.add(knock(210, .18), a - .22, .30); X.add(knock(210, .18), a - .06, .30); X.add(woodcreak(.35, seed=31), a + .05, .12)
a, b = at('s_one'); seq(M, a, b, notes('F2:1 -:1 C2:1 -:1'), Q, lambda f, d: pluckb(f, .5), .40); X.add(ding(N['F5']), never.at(6), .06)
# ---- the sum ----
a, b = at('s_sum'); ring_up(a + .03, .7); [X.add(clack_, a + .16 + .07 * i, .12) for i, clack_ in enumerate([click(1900) for _ in range(int((b - a - .16) / .07))])]
a, b = at('s_5000'); band(a, at('s_year')[0], 'bot', .95); X.add(flutter(1.0, 21), a, .14); X.add(stamp_(), sm.at(5) + .08, .40)
a, b = at('s_cost'); X.add(crinkle(.2), a + .1, .14); X.add(scribble(.3), sm.at(16) - .02, .22); M.add(clar(N['As3'], .8), sm.at(16), .16)
a, b = at('s_year'); X.add(clank(170, 1.2), a + .04, .30); [X.add(scribble(.05), a + .22 + .042 * i, .10) for i in range(20)]; M.add(clar(N['D3'], 1.0), a + .05, .16)
band(at('s_out')[0], at('s_fine')[0] - .05, 'bct', .95); a, b = at('s_out'); X.add(woodcreak(.4, seed=77), a + .06, .16); X.add(steps(4, .28, 1000), a + .35, .16, .3); X.add(bird(3100, 2), a + .5, .035, .5)
a, b = at('s_judge'); X.add(knock(170, .25), a + .45, .44)
ring_up(end.at(20) - .04, 1.1, True)
a, b = at('s_check'); band(a, TOT - .06, 'boct', .95); X.add(crinkle(.3), a + .05, .20)
clear_words(E, V, M, X, B, music=.64, more={'hook': 10, 'end': 10, 'admit': 12, 'never': 12}); shot_levels(E, V, M, X, B); mixdown(E, 'cgs04', V, M, X, B, music=.64)
