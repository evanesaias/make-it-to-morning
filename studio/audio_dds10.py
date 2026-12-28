from dd_sound import *
import dds10 as E
# American lamps hum at 60 hertz, a note a little under B. That hum is the bass of this film and the whole tune is tuned to it: a slow western walk for upright bass, vibes and a mouth organ. When the main switch is pulled, the hum, the bass and the tune stop in the same instant. Until the lamps come on again at the very end the tune has no ground under it; then the hum returns and it lands.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, town, crew, one, sand, phone, off, aim, choice, end = [E.L[k] for k, _, _ in E.PLAN]; A = E.A; OFF = E.OFF
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V)
S = {n: r for n, r in zip('1 b3 3 4 5 6 b7'.split(), (1, 1.2, 1.25, 4 / 3, 1.5, 5 / 3, 1.8))}
def tune(s): return [(None if w[0] == '-' else 60 * 2 ** int(w.split(':')[0].split('/')[1]) * S[w.split('/')[0]], float(w.split(':')[1])) for w in s.split()]
WALK = tune('1/0:1 3/0:1 5/0:1 6/0:1 b7/0:1 6/0:1 5/0:1 3/0:1 4/0:1 6/0:1 1/1:1 6/0:1 1/0:1 5/0:1 3/0:1 5/0:1')
LEAD = tune('-:.5 5/2:.5 6/2:.5 1/3:1.5 6/2:.5 5/2:.5 3/2:1.5 -:.5 5/2:1 b7/2:1 6/2:.5 5/2:1.5 -:1 4/2:.5 6/2:.5 1/3:1 6/2:1 5/2:1 3/2:.5 1/2:1.5 -:1')
def walk(a, b, g=1.0, beat=.40, lead='reed', bass_=True):
    if bass_: seq(M, a, b, WALK, beat, lambda f, d: upright(f * 2, .5) * .7 + upright(f, .5), .26 * g, -.1)
    if lead == 'reed': seq(M, a, b, LEAD, beat, lambda f, d: reed(f, d * .92), .085 * g, .2)
    if lead == 'vibes': seq(M, a, b, LEAD, beat, lambda f, d: vibes(f, 1.2, 4), .12 * g, .2)
    t, i = a, 0
    while bass_ and t < b - .05: M.add(filt(white(.07), [4200, 9500], 'band') * decay(.07, .02), t + (beat * .66 if i % 2 else 0), .05 * g, .15); t += beat; i += 1
def hum(a, b, g=1.0, fi=.05, fo=.01): d = b - a; B.add(mains(d) * adsr(d, fi, fo), a, .050 * g)
def drone_(a, b, g=1.0): d = b - a; t = T(d); x = filt(np.tanh(sum(np.sin(2 * np.pi * f * t + k) / (k + 1) for k, f in enumerate((60, 61.3, 120, 181)))) * (.8 + .2 * np.sin(2 * np.pi * 19 * t)) + white(d) * .22, 560); B.add(x * adsr(d, .1, .15), a, .12 * g)
def fall(t, d=.5, g=.05): X.add(incoming_(d, 1300, 520), t - d, g)
def hit(t, g=.5, p=0): X.add(sonic(1.0), t, g, p); B.add(peak1(filt(white(1.0), [700, 4200], 'band') * decay(1.0, .22, .03)), t + .12, .13)
hum(0, OFF, 1.0)
# ---- a town and a switch ----
a, b = at('s_drop'); drone_(0, at('s_us')[1], 1.2); walk(.02, at('s_fight')[0] - .05, .95); X.add(incoming_(1.8, 1500, 700), .15, .035); X.add(clank(240, .5), .02, .06)
a, b = at('s_fall'); X.add(paper(.2), a, .12); X.add(incoming_(1.6, 900, 330), a, .05)
a, b = at('s_us'); X.add(paper(.24), a, .16); X.add(tap(220), a + .04, .2)
a, b = at('s_fight'); X.add(whoosh(.3), a, .14); X.add(clank(330, .5), a + .36, .16); [M.add(upright(60 * 2 * q, .5), a + .05 + .4 * i, .32) for i, q in enumerate((1, 1.25, 1.5, 5 / 3, 1.5))]
walk(town.t0 - .02, one.t0 - .45, .95, lead='vibes')
a, b = at('s_name'); X.add(tap(180), a + .02, .22); B.add(crickets(at('s_crew')[0] - a, 7, 4), a, .05)
a, b = at('s_beds'); [X.add(snoring(.6, 1 + i, 78 + 12 * (i % 3)), a + .15 + .75 * i, .07, .5 * (-1) ** i) for i in range(3)]
a, b = at('s_four'); q = A(town, 'four') - .25; [(X.add(lampclick(5 + i), q + .16 * i, .13, (-.5, -.3, .3, .5)[i]), M.add(vibes(480 * r_, 1.0), q + .16 * i, .11)) for i, r_ in enumerate((1, 1.25, 1.5, 2))]
a, b = at('s_crew'); drone_(a, at('s_map')[0], 1.5); X.add(static(.25), a + .1, .07); X.add(static(.2), a + 1.5, .06)
a, b = at('s_target'); X.add(click(1400), a + .02, .16); X.add(tap(230), a + .28, .15); [X.add(tick(1700), a + .5 + .3 * i, .05) for i in range(5)]
a, b = at('s_map'); X.add(paper(.3), a, .22); drone_(a, b, .7); q = A(crew, 'more') - .05; X.add(slide_whistle(420, 760, .6), q, .025); X.add(tap(230), A(crew, 'forty') + .05, .18)
# ---- six bangs, mostly sand ----
a, b = at('s_garage'); q = A(one, 'roof') - .04; drone_(a + .5, at('s_church')[0] - .1, .7); drone_(at('s_church')[0] + .5, at('s_sand')[0], .7); fall(q, .45, .06); hit(q, .55); X.add(peak1(dishes(.6)) if False else crunch(.3), q + .1, .22); [X.add(clink(1300 + 200 * i, i), q + .35 + .13 * i, .05, .4 * (-1) ** i) for i in range(4)]; [M.add(upright(120 * r_, .5), a + .50 + .36 * i, .26) for i, r_ in enumerate((1, 1.5, 1.5, 1.2))]
a, b = at('s_church'); q = A(one, 'beside') - .12; fall(q, .5, .06); hit(q, .55, .4); X.add(bell(392, 2.2), q + .10, .07, -.2); [M.add(upright(120 * r_, .5), a + .52 + .36 * i, .26) for i, r_ in enumerate((4 / 3, 5 / 3, 5 / 3, 1.5, 1.5, 1.2))]
walk(sand.t0 - .02, at('s_truck')[0], .9, lead='vibes')
a, b = at('s_sand'); X.add(paper(.26), a, .2); X.add(fuse_(.5), A(sand, 'four'), .06); q = A(sand, 'ninety') - .05; y = filt(white(1.0), [1800, 6500], 'band') * adsr(1.0, .05, .3); X.add(y / np.abs(y).max(), q, .12, .1); X.add(tap(200), q + .06, .2)
a, b = at('s_truck'); X.add(pickup(b - a), a, .10, -.3); q = A(sand, 'misses') + .06; fall(q, .5, .06); hit(q, .50, .4); X.add(squeal(.6) if False else brakes(.5), q - .05, .05, -.3); [X.add(clank(200, .3), q + .16 + .15 * i, .07, -.3) for i in range(3)]
walk(phone.t0 - .02, OFF - .02, 1.0)
a, b = at('s_tells'); X.add(paper(.24), a, .16); X.add(woodcreak(.8), a + .3, .04)
a, b = at('s_picnic'); X.add(tap(210), a, .18); X.add(brassbell(f=1750, hits=9, gap=.05, ring=.2), a + .05, .06, -.3); X.add(crackle(.5, 40), a + 1.0, .04)
a, b = at('s_white'); X.add(flutter(b - a, 8), a, .16); X.add(tap(230), a + .3, .16)
# ---- off ----
a, b = at('s_plant'); X.add(paper(.24), a, .16); [X.add(step(), a + .3 + .4 * i, .08, -.4) for i in range(4)]; X.add(creak(.3, 260, 200), OFF - .32, .10); X.add(breaker(120), OFF - .04, .5); X.add(power_down(.7), OFF, .10); X.add(clank(180, .8), OFF - .03, .30)
B.add(crickets(at('s_six')[0] - OFF - .5, 7, 5), OFF + .5, .075)
a, b = at('s_quiet'); drone_(a, b, .45)
# ---- morning: the tune with no ground under it ----
seq(M, aim.t0 - .02, choice.t0 - .1, LEAD, .40, lambda f, d: reed(f, d * .92), .12, .1)
a, b = at('s_six'); X.add(paper(.24), a, .16); [X.add(tap(240 + 22 * i), aim.t0 + .02 + .13 * i, .15, .5 * (-1) ** i) for i in range(6)]
a, b = at('s_nobody'); B.add(crowd(b - a, 4), a, .07); [X.add(bird(3200 + 300 * i, i + 1), a + .2 + .5 * i, .03, .6) for i in range(2)]
a, b = at('s_mayor'); X.add(zipper(.45), a + .05, .06); X.add(stamp_(), a + .5, .2)
seq(M, choice.t0 - .02, at('s_lead')[0] - .1, LEAD, .44, lambda f, d: vibes(f, 1.2, 4), .13, .1)
a, b = at('s_nav'); X.add(paper(.24), a, .16); [X.add(creak(.22, 420, 360, 3 + i), a + .2 + .45 * i, .05, .4) for i in range(3)]
a, b = at('s_doors'); X.add(tap(210), a, .16); X.add(knock(300, .15), A(choice, 'court') - .02, .22, -.4); X.add(knock(240, .15), A(choice, 'war') - .02, .22, .4)
a, b = at('s_went'); X.add(footsteps(b - a, 5.0, 2, many=3), a, .14); X.add(motor(b - a), a, .05)
a, b = at('s_lead'); drone_(a, at('s_radar')[0], 1.7); seq(M, a + .02, at('s_cloud')[0], WALK, .36, lambda f, d: upright(f * 2, .5), .30, -.1); seq(M, a + .02, at('s_cloud')[0], LEAD, .36, lambda f, d: reed(f, d * .92), .09, .2)
a, b = at('s_head'); X.add(pass_by(1.0), a, .12); X.add(tap(220), A(end, 'berlin') - .02, .18)
a, b = at('s_cloud'); X.add(whoosh(.5), a, .14); B.add(doorwind(at('s_home')[0] - a, 5) * .7, a, .11)
a, b = at('s_radar'); [X.add(ping(880), a + .02 + .3 * i, .08) for i in range(1)]; X.add(zap(.25), a + .2, .08); X.add(tap(210), a + .44, .18)
a, b = at('s_blind'); drone_(a, b, 1.0); X.add(click(1400), a + .02, .14)
# ---- the lamps come on ----
a, b = at('s_home'); q = a + .45; drone_(a, TOT, .8); hum(q, TOT, 1.2, .5, .2); [X.add(lampclick(8 + i), q + .12 * i, .10, .5 * (-1) ** i) for i in range(5)]; walk(q, end.t1 + .02, .75, .40); [M.add(vibes(240 * r_, 2.2, 4), end.t1 + .06 + .12 * i, .15) for i, r_ in enumerate((1, 1.25, 1.5, 2))]; M.add(upright(60, 1.0) + upright(120, 1.0), end.t1 + .06, .40)
clear_words(E, V, M, X, B, music=.86, more={'hook': 10, 'end': 10, 'one': 9, 'sand': 9, 'phone': 9, 'crew': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'dds10', V, M, X, B, music=.86)
