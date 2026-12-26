from cg_sound import *
import cgs05 as E
# A jig in D minor (six to the bar) that climbs: every door lifts it one step of the scale, and on the roof it has got to the top. When he goes back the same scale falls down the stairs, and with the blanket it runs up again.
# The blanket has a tune of its own, a lullaby in F major. At the end it is alone.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); Q = .165
hook, who, room, nail, doors, roof, back, down, after, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V)
BS = notes('D2:3 A2:3 D2:3 F2:3 C2:3 G2:3 A2:3 E2:3'); OF = notes('-:1 A3+D4+F4:.8 A3+D4+F4:.8 -:.4 -:1 A3+D4+F4:.8 A3+D4+F4:.8 -:.4 -:1 G3+C4+E4:.8 G3+C4+E4:.8 -:.4 -:1 A3+Cs4+E4:.8 A3+Cs4+E4:.8 -:.4')
TN = notes('D4:2 E4:1 F4:2 A4:1 G4:1 F4:1 E4:1 F4:2 D4:1 E4:2 G4:1 C4:2 E4:1 A4:1 G4:1 E4:1 Cs4:3')
LU = notes('A3:3 C4:3 As3:2 A3:1 G3:3 F3:3 A3:3 G3:6'); LB = notes('F2:6 C2:6 As1:6 C2:6')
def band(a, b, w='boct', g=1.0, up=1.0, beat=Q):
    if 'b' in w: seq(M, a, b, BS, beat, lambda f, d: pluckb(f * up, .42), .40 * g)
    if 'o' in w: seq(M, a, b, OF, beat, lambda f, d: accord([q * up for q in f], d * .8), .15 * g, .3)
    if 'c' in w: seq(M, a, b, TN, beat, lambda f, d: clar(f * up, d), .19 * g, -.25)
    if 's' in w:
        t = a; n = 0
        while t < b - .1: M.add(brushk(.10) if n % 3 else fsnap(), t, (.06 if n % 3 else .10) * g, .3); t += beat; n += 1
def lull(a, b, g=1.0, beat=.17): seq(M, a, b, LU, beat, lambda f, d: clar(f * 2, d) * .8 + .5 * vibes(f * 2, d + .3)[:len(clar(f * 2, d))], .20 * g, -.1); seq(M, a, b, LB, beat, lambda f, d: pluckb(f * 2, .9), .30 * g)
def ps(k, i): return k.at(i) - .04
def crash(t, g=1.0): X.add(clunk(120, .9), t, .42 * g); X.add(woodcreak(.4, seed=31), t + .02, .22 * g); X.add(clank(520, .5), t + .03, .10 * g); [X.add(stone(420 + 90 * i, .14), t + .10 + .07 * i, .10 * g, .4 * (-1) ** i) for i in range(4)]
def irons(a, b, gap=.33, g=1.0):
    t = a; i = 0
    while t < b - .1: X.add(chain(.22, seed=3 + i % 5, n=4), t, .11 * g, .25 * (-1) ** i); t += gap; i += 1
# ---- out, in, blanket ----
a, b = at('s_out'); crash(.05, 1.0); band(.12, b, 'bocs', .95); irons(.5, b)
a, b = at('s_in'); X.add(tape_stop(pluckb(N['D3'], .4), .4) if 0 else swish(.3), a, .16); seq(M, a, b, notes('D3:1 Cs3:1 C3:1 B2:1 As2:1 A2:2'), .17, lambda f, d: pluckb(f, .3), .42); irons(a + .1, b, .25, .8)
a, b = at('s_blanket'); X.add(swish(), a, .18); X.add(crinkle(.25), a + .12, .12); lull(a + .05, b + .02, 1.1)
# ---- who he is ----
a, b = at('s_london'); X.add(splat(), a, .22); X.add(bell(196, 2.4), a + .1, .10, .4); band(a + .05, at('s_sentence')[0] - .04, 'bocs', .95)
a, b = at('s_rob'); X.add(swish(), a, .18); [X.add(knock(320, .16), a + .20 + .393 * i, .22, -.4) for i in range(7)]; X.add(clink(2600), a + 1.05, .10, .5); X.add(gasp(.25), a + 1.3, .03, .5)
a, b = at('s_sentence'); M.add(cluster(73.4, 1.5), a + .04, .24); X.add(knock(170, .25), who.at(18) - .06, .40)
a, b = at('s_three'); X.add(swish(), a, .18); [(X.add(clunk(190, .5), a + .14 + .30 * i, .26, -.4 + .4 * i), M.add(pluckb(N[k], .4), a + .14 + .30 * i, .40)) for i, k in enumerate(('D3', 'E3', 'F3'))]
# ---- the strongest room ----
a, b = at('s_castle'); X.add(splat(), a, .20); X.add(clunk(75, 1.6), a + .10, .40); M.add(cluster(55, 2.2), a + .1, .20); X.add(cavedrip(1190), a + 1.2, .10, .3)
[(X.add(clank(300 + 60 * i, .9), room.at(k) + .01, .24, -.3 + .3 * i), X.add(chain(.4, 5 + i), room.at(k) + .05, .16)) for i, k in enumerate((8, 9, 13))]; X.add(clunk(90, 1.0), room.at(13) + .02, .34)
# ---- a nail ----
a, b = at('s_nail'); X.add(swish(), a, .18); X.add(ding(N['A6']), ps(nail, 3), .12); X.add(clink(3300), ps(nail, 3), .10); seq(M, a, b, notes('D2:3 -:3 A1:3 -:3'), Q, lambda f, d: pluckb(f, .5), .40)
a, b = at('s_chainoff'); X.add(clunk(420, .3), a + .08, .28); X.add(clank(900, .5), a + .10, .14); X.add(chain(.8, 9, 16), a + .20, .30); M.add(pluckb(N['D2'], .6), a + .08, .44)
band(at('s_chimney')[0], at('s_seven')[0] - .04, 'bocs', .92); a, b = at('s_chimney'); X.add(knock(240, .2), a + .45, .24); X.add(clank(260, 1.0), a + .47, .20); [X.add(stone(500 + 80 * i, .12), a + .9 + .13 * i, .10, .5 * (-1) ** i) for i in range(6)]; X.add(clank(300, .9), nail.at(21) + .05, .22)
a, b = at('s_start'); irons(a + .1, a + .8, .3); X.add(clank(480, .4), a + .9, .10)
# ---- the doors: one step up each time ----
a, b = at('s_seven'); X.add(swish(), a, .18); X.add(doorwind(1.6), a, .10); seq(M, a, doors.at(10) - .1, notes('D2:3 D2:3'), Q * 1.4, lambda f, d: pluckb(f, .6), .36); crash(doors.at(10) - .02, 1.1); band(doors.at(10) + .02, b, 'bcs', .95, N['E4'] / N['D4'])
a, b = at('s_wall'); X.add(swish(), a, .18); band(a, b, 'bcos', .92, N['F4'] / N['D4']); w = doors.at(20) - .02; X.add(boom(.9, 70), w, .34); [X.add(stone(380 + 70 * i, .16), w + .04 + .05 * i, .18, .4 * (-1) ** i) for i in range(8)]; X.add(rub(.35, 300, 2400), doors.at(24) - .08, .28); X.add(clunk(260, .4), doors.at(24) + .28, .26)
a, b = at('s_half'); X.add(swish(), a, .18); [X.add(tick(1500 if i % 2 else 1900), a + .08 + .09 * i, .14, -.4) for i in range(12)]; X.add(creak(.9, 150, 230, 7), a + .1, .20, .3); band(a, b, 'bc', .9, N['G4'] / N['D4'])
a, b = at('s_six'); W_ = [E.when(n) for n in range(1, 7)]
for n, k in enumerate(('D3', 'E3', 'F3', 'G3', 'A3', 'As3')):
    lo = W_[0]; u = np.interp((W_[n] - lo) / (.97 - lo), [E.ease(i / 200) for i in range(201)], [i / 200 for i in range(201)]); t = a + max(.02, u * (b - a)); M.add(pluckb(N[k], .4) + 0, t, .44); M.add(clar(N[k] * 2, .3), t, .24, -.2); X.add(clunk(170 + 20 * n, .4), t, .24, .2 * (-1) ** n)
irons(a, b, .2, .7)
# ---- the roof ----
a, b = at('s_roof'); X.add(bell(233, 3.0), a + .06, .34, -.4); M.add(clar(N['D5'], .9), a + .1, .13); M.add(accord((N['D4'], N['Fs4'], N['A4']), .9), a + .1, .16, .3); wd = at('s_far')[1] - a; X.add(filt(white(wd), [250, 1100], 'band') * adsr(wd, .3, .3) * (.6 + .4 * np.sin(2 * np.pi * .7 * T(wd))), a, .06)
a, b = at('s_nobody'); X.add(snoring(.61), a + .10, .16, -.3); X.add(snoring(.61, 2), a + .85, .14, -.3); seq(M, a, b, notes('D2:3 A1:3'), Q, lambda f, d: pluckb(f, .5), .30)
a, b = at('s_far'); X.add(swish(.3), a, .18); M.add(slide_whistle(880, 180, .95), a + .25, .07); X.add(chain(.3, 4), a + .08, .14)
# ---- back ----
a, b = at('s_need'); X.add(swish(), a, .18); seq(M, a + .1, b, notes('A2:3 Gs2:3 G2:6'), Q, lambda f, d: pluckb(f, .6), .38)
a, b = at('s_incell'); lull(a + .02, b, 1.05)
a, b = at('s_goback'); dn = [N[k] for k in 'D5 C5 As4 A4 G4 F4 E4 D4 C4 As3 A3 G3 F3 E3 D3 C3 As2 A2 G2 F2 E2 D2'.split()]; t0, t1 = a + .15, back.at(26) + .30; n = len(dn)
for i, f in enumerate(dn):
    t = t0 + (t1 - t0) * (i / n); M.add(pluckb(f if f < 400 else f / 2, .3), t, .38); M.add(clar(f, .17), t, .15, -.2)
    if i % 2 == 0: X.add(under(knock(200, .12), 1400), t, .16, .3 * (-1) ** (i // 2))
irons(t0, t1, .22, .9); X.add(crunch(.18), t1 + .02, .22); X.add(flutter(.3, 14), t1 + .28, .22); [M.add(vibes(N[k], .8), t1 + .30 + .12 * i, .15) for i, k in enumerate(('A4', 'C5', 'F5'))]
a, b = at('s_again'); up = dn[::-1]; [(M.add(pluckb(f if f < 400 else f / 2, .16), a + (b - a) * i / n, .34), M.add(clar(f, .07), a + (b - a) * i / n, .17, -.2)) for i, f in enumerate(up)]; X.add(flutter(b - a, 16), a, .18); X.add(whoosh(.6), a + .2, .16)
# ---- down ----
a, b = at('s_pin'); X.add(splat(), a, .18); X.add(bell(233, 3.0), a + .06, .32, .4); [X.add(knock(330, .14), a + .95 + .30 * i, .22, -.3) for i in range(4)]; lull(a + .15, b, .9)
a, b = at('s_slide'); X.add(rub(1.0, 250, 1700), a + .10, .24); M.add(slide_whistle(700, 260, .9), a + .10, .05); X.add(thump(70), a + 1.05, .34); X.add(chain(.3, 6), a + 1.06, .20)
a, b = at('s_nap'); X.add(swish(), a, .16); X.add(snoring(.61, 3), a + .22, .15); M.add(vibes(N['F4'], 1.2), a + .05, .13); M.add(vibes(N['A4'], 1.0), a + .30, .11)
a, b = at('s_stairs'); [(X.add(woodcreak(.22, seed=40 + i), a + .05 + .49 * i, .14, .2), M.add(pluckb(N[k], .2), a + .05 + .49 * i, .34)) for i, k in enumerate(('A2', 'F2', 'D2'))]; X.add(chain(.25, 8, 5), a + .33, .20)
# ---- after ----
a, b = at('s_found'); X.add(splat(), a, .18); X.add(crowd(b - a, 6), a, .035); X.add(dishes(.5, 7, 4), a + .2, .07, .4); band(a, a + 1.75, 'bo', .7, beat=Q * 1.25); X.add(thump(62), a + 1.42, .34); X.add(steps(3, .22, 700), a + .85, .18, -.4)
a, b = at('s_quiet'); seq(M, a + .10, b - .05, LU, .235, clar, .17, -.05)
a, b = at('s_open'); X.add(swish(), a, .18); band(a, TOT - .30, 'bocs', .95)
[X.add(clunk(180 + 18 * i, .3), a + .12 + .16 * i, .20, -.4 + .4 * (i % 3)) for i in range(6)]
a, b = at('s_home'); X.add(steps(5, .33, 900), a + .1, .16); X.add(bell(196, 1.6), a + .1, .08, .4); M.add(accord((N['D3'], N['A3'], N['D4']), .32), TOT - .30, .18)
clear_words(E, V, M, X, B, music=.64, more={'hook': 10, 'end': 10, 'after': 11}); shot_levels(E, V, M, X, B); mixdown(E, 'cgs05', V, M, X, B, music=.64)
