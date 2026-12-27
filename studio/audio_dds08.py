from dd_sound import *
import dds08 as E
# One left hand, eight notes to the bar. Awake it is a boogie-woogie on an upright piano in C, the music of 1943. Asleep the very same notes come one at a time on vibes, four times as slowly, and when the bats are too cold it stops in the middle of a bar. The last "And they did" puts it back to sleep.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, idea, nut, cold, one, two, photo, warm, roof, gate, oops, oops2, end = [E.L[k] for k, _, _ in E.PLAN]; A = E.A
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V)
def piano(f, d=.4):
    d = max(.25, d) + .12; t = T(d); x = sum(np.sin(2 * np.pi * f * k * (1 + .0004 * k * k) * t * q) * np.exp(-t * (2.2 + 1.5 * k)) / k ** 1.05 for k in range(1, 9) for q in (1, 1.0025)); h = filt(white(.02), [900, 4200], 'band') * decay(.02, .004); x[:len(h)] += h * .6; return x * adsr(d, .002, .07) * .45
LH = notes('C2:.5 E2:.5 G2:.5 A2:.5 C3:.5 A2:.5 G2:.5 E2:.5 C2:.5 E2:.5 G2:.5 A2:.5 C3:.5 A2:.5 G2:.5 E2:.5 F2:.5 A2:.5 C3:.5 D3:.5 F3:.5 D3:.5 C3:.5 A2:.5 C2:.5 E2:.5 G2:.5 A2:.5 C3:.5 A2:.5 G2:.5 E2:.5 G2:.5 B2:.5 D3:.5 E3:.5 F2:.5 A2:.5 C3:.5 D3:.5 C2:.5 E2:.5 G2:.5 A2:.5 C3:.5 G2:.5 E2:.5 G2:.5')
RH = notes('-:.5 E5:.5 G5:.5 E5:.5 As5:.5 G5:.5 E5:1 -:.5 Ds5:.25 E5:.25 G5:.5 C6:.5 A5:.5 G5:.5 E5:1 -:.5 C5:.5 F5:.5 A5:.5 C6:.5 A5:.5 F5:1 -:.5 Ds5:.25 E5:.25 C5:.5 G5:.5 E5:.5 C5:.5 A4:1 G5:.5 F5:.5 D5:.5 B4:.5 F5:.5 D5:.5 C5:.5 A4:.5 C5:1 E5:.5 G5:.5 C5:1 -:1')
def awake(a, b, g=1.0, beat=.36, right=True):
    seq(M, a, b, LH, beat, lambda f, d: piano(f * 2, .2) * .5 + piano(f, .22), .24 * g, -.15)
    if right: seq(M, a, b, RH, beat, lambda f, d: piano(f, d * .8), .17 * g, .22)
    t, n = a, 0
    while t < b - .1: M.add(filt(white(.09), [3800, 9000], 'band') * decay(.09, .025), t, (.05 if n % 2 == 0 else .085) * g, .1); t += beat; n += 1
SL = [(f * 4 if f else None, b_) for f, b_ in LH]
def asleep(a, b, g=1.0, beat=.92, off=0): return seq(M, a, b, SL, beat, lambda f, d: vibes(f, 1.5, 3.0), .13 * g, .1, off=off)
def flutters(a, b, g=1.0, n=3): t = a; i = 0; [None for _ in ()]; return [X.add(flaps(5, .055, 900 + 120 * (i % 3)), a + (b - a) * i / n + .03, .09 * g, .6 * (-1) ** i) for i in range(n)]
def fire_(a, b, g=1.0): d = b - a; x = housefire(d, 93 + int(a)); B.add(x / np.abs(x).max() * adsr(d, .15, .15), a, .60 * g)
def chirp_(t, g=.05, p=0, k=0): X.add(chirps(3 + k, 5200 + 300 * k, 3), t, g, p)
def drone_(a, b, g=1.0): d = b - a; t = T(d); x = filt(np.tanh(sum(np.sin(2 * np.pi * f * t + k) / (k + 1) for k, f in enumerate((74, 75.4, 148, 222)))) * (.8 + .2 * np.sin(2 * np.pi * 23 * t)) + white(d) * .2, 520); B.add(x * adsr(d, .1, .2), a, .10 * g)
# ---- six bats, one airfield ----
a, b = at('s_fire'); fire_(a, at('s_new')[1], 1.0); awake(.02, at('s_asleep')[0] - .04, .85); flutters(a + .1, b, 1.1, 5); [chirp_(a + .5 + .7 * i, .05, .4 * (-1) ** i, i) for i in range(3)]; X.add(whoosh(.4), .02, .10)
a, b = at('s_new'); X.add(tap(200), a, .22); X.add(creak(.4, 260, 200), a + .5, .05)
a, b = at('s_asleep'); X.add(paper(.26), a, .14); asleep(a + .05, b, 1.2, .5); X.add(snoring(.6), a + .35, .05, -.3); X.add(snoring(.6, 2, 95), a + 1.25, .04, .4)
# ---- the idea ----
a, b = at('s_dentist'); X.add(paper(.26), a, .2); X.add(clink(2600, 2), a + .45, .08, -.2); X.add(gulps(2, .2), a + 1.0, .05, .3); [M.add(piano(N[k], .4), a + .1 + .36 * i, .22) for i, k in enumerate(('C3', 'E3', 'G3', 'A3', 'As3'))]
a, b = at('s_tie'); X.add(whoosh(.3), a + .1, .08); X.add(squeak(.14, 800), a + .55, .04); X.add(tap(230), a + .72, .18); flutters(a, b, .8, 3); [M.add(piano(N[k], .4), a + .1 + .36 * i, .22) for i, k in enumerate(('A3', 'G3', 'E3', 'C3', 'E3'))]
a, b = at('s_drop'); X.add(paper(.2), a, .1); drone_(a, b, 1.0); X.add(slide_whistle(900, 420, .6), a + .05, .025); X.add(pop(260), a + .42, .14); [X.add(flaps(3, .05, 1000 + 50 * i), a + .5 + .12 * i, .05, .7 * (-1) ** i) for i in range(12)]; X.add(tap(230), a + .82, .18)
a, b = at('s_roofplan'); X.add(tap(200), a, .2); [X.add(scribble(.2), a + .06 + .2 * i, .10) for i in range(3)]; q = A(idea, 'roost') - .1; [X.add(flaps(3, .05), q + .1 * i, .06, .5 * (-1) ** i) for i in range(4)]; asleep(q + .1, b, .9, .42)
a, b = at('s_nut'); X.add(paper(.3), a, .2); [X.add(tick(1700), a + .27 + .3 * i, .07) for i in range(3)]; X.add(knock(420, .12), a + .97, .28, .3); X.add(tap(520), a + 1.12, .10, .3); [M.add(piano(N[k], .8), a + .1, .13) for k in ('C3', 'G3', 'E4')]; [M.add(piano(N[k], .8), a + 1.3, .13) for k in ('F3', 'A3', 'C4')]
# ---- how to put a bat to sleep ----
a, b = at('s_sit'); X.add(paper(.26), a, .14); awake(a + .02, b - .04, .8, .30); flutters(a, b, 1.3, 6); [chirp_(a + .3 + .6 * i, .05, .5 * (-1) ** i, i) for i in range(3)]
a, b = at('s_chill'); X.add(paper(.24), a, .14); q = A(cold, 'chill'); B.add(doorwind(b - a, 5) * .6, a, .06); X.add(crackle_ice(.6, 3), q + .1, .07); X.add(crackle_ice(.7, 5), q + .7, .08, .3); asleep(q, b, 1.2, .56); X.add(tap(220), A(cold, 'hibernates') + .06, .2, -.4)
a, b = at('s_alarm'); [X.add(tick(2100 if i % 2 else 1750), a + .1 + .25 * i, .07, -.4) for i in range(int((A(cold, 'time') - .2 - a) / .25))]; X.add(brassbell(hits=5, gap=.055, ring=.3), A(cold, 'time') + .14, .10, -.3); X.add(squeaky(.15, 1700), cold.t1 + .02, .05, .4)
# ---- test one, test two ----
a, b = at('s_plane1'); X.add(paper(.26), a, .14); drone_(a, b, 1.3); X.add(tap(210), a + .05, .2)
a, b = at('s_cube'); X.add(ice(1.0) if False else crackle_ice(.8, 9, 1.3), a + .02, .16); X.add(tap(700), a + .03, .16); B.add(doorwind(b - a, 6) * .6, a, .05)
a, b = at('s_late'); X.add(brassbell(hits=9, gap=.055, ring=.25), a + .02, .07, 0); [X.add(tap(300), a + 1.0 + .3 * i, .06) for i in range(2)]; asleep(a + .3, b, 1.0, .6, 3)
a, b = at('s_mexico'); X.add(paper(.26), a, .2); drone_(a, b, .9); awake(a + .06, at('s_pose')[0] - .06, .85); X.add(tap(210), a + .1, .18)
a, b = at('s_dummy'); X.add(tap(170), a, .24); X.add(stamp_(), A(two, 'works') - .04, .24)
a, b = at('s_off'); flutters(a, b, 1.5, 9); [chirp_(a + .2 + .45 * i, .05, .6 * (-1) ** i, i % 3) for i in range(4)]
# ---- the pictures ----
a, b = at('s_pose'); X.add(paper(.26), a, .2); q = A(photo, 'pictures') - .02; X.add(shutter(), q, .22, .2); X.add(poof(.5), q + .02, .16, .1); [M.add(piano(N[k], .35), a + .12 + .32 * i, .20) for i, k in enumerate(('G3', 'E4', 'D4', 'C4'))]
a, b = at('s_sixc'); asleep(a + .05, at('s_desert')[0] - .05, 1.0, .56); X.add(crackle_ice(.5, 12), a + .1, .05); [X.add(clink(1800 + 90 * i, 20 + i), A(photo, 'and') + .02 + .02 * i, .05) for i in range(3)]; [X.add(tick(1400 + 60 * i), A(photo, 'real') - .1 + .05 * i, .10, -.5 + .2 * i) for i in range(6)]
a, b = at('s_nice'); X.add(shutter(), a + .02, .12, .3); X.add(tap(220), a + .37, .14, -.5); X.add(snoring(.6), photo.t1 + .02, .06)
# ---- warm ----
a, b = at('s_desert'); [X.add(drip(900 + 130 * (i % 3)), a + .15 + .42 * i, .07, .5 * (-1) ** i) for i in range(4)]; B.add(crickets(at('s_eye')[1] - a, 7, 4), a, .05); [M.add(vibes(N[k], 1.0), a + .1 + .5 * i, .09) for i, k in enumerate(('C4', 'E4', 'G4'))]
a, b = at('s_eye'); q = A(warm, 'warm') + .05; X.add(plip(700), q + .02, .13, -.2); X.add(plip(880), q + .32, .13, .2); X.add(drip(1000), q + .75, .07); [M.add(piano(N[k], .16), q + .52 + .11 * i, .20) for i, k in enumerate(('G3', 'A3', 'As3', 'B3'))]
a, b = at('s_under'); X.add(whoosh(.36), a, .18); awake(a + .02, at('s_oops')[0] - .10, .95, .33); [X.add(tick(1900 if i % 2 else 1600), a + .30 + .13 * i, .08, .4) for i in range(6)]
a, b = at('s_barr'); q = A(roof, 'goes') - .1; X.add(whoof(.7), q, .34); fire_(q, at('s_secret')[1], 1.0); X.add(brassbell(hits=1), at('s_tower')[0] + .02, .0)
a, b = at('s_tower'); X.add(whoof(.8), a + .04, .30); X.add(crackle(1.0, 60), a + .4, .25)
# ---- the gate ----
a, b = at('s_engines'); X.add(paper(.2), a, .1); y = firesiren(2.2); X.add(y / np.abs(y).max(), a + .15, .20, .3); X.add(brassbell(hits=6, gap=.16, ring=.3), a + .3, .10, -.4); X.add(pickup(2.4) if 'pickup' in globals() else motor(2.4), a + .05, .05); X.add(airbrake(.8), a + 2.0, .07)
a, b = at('s_gate'); X.add(clank(260, .7), a + .02, .20); X.add(chain(.5), a + .1, .09)
a, b = at('s_secret'); X.add(tap(210), a + .22, .22); X.add(whoof(.6), a + .3, .12)
# ---- a little mistake ----
a, b = at('s_oops'); B.add(crackle(at('s_ash')[1] - a, 14) * .6, a, .22); X.add(smallcough() if 'smallcough' in globals() else huff(), oops.t0 - .0 + oops.t1 - oops.t0 + .02, .0)
a, b = at('s_ash'); X.add(tap(190), a, .16); X.add(under(thump(60), 700), oops2.t1 + .06, .26, -.4); X.add(clank(180, .5), oops2.t1 + .1, .05, -.4); B.add(doorwind(b - a, 4) * .6, a, .06)
# ---- and they did ----
a, b = at('s_never'); X.add(paper(.26), a, .2); X.add(stamp_(), A(end, 'never') + .19, .22); [M.add(piano(N[k], .5), a + .15 + .5 * i, .20) for i, k in enumerate(('C3', 'G2', 'A2', 'E2'))]
a, b = at('s_whole'); X.add(paper(.26), a, .16); awake(a + .05, A(end, 'and') - .22, .62, .38, False)
a, b = at('s_list'); X.add(tap(230), a, .18); [X.add(scribble(.16), A(end, 'bats', 1) - .05 + .34 * i, .15) for i in range(3)]
a, b = at('s_did'); X.add(crackle_ice(.6, 21), a + .1, .05); [M.add(vibes(N[k], 1.6, 3.0), end.t1 + .02 + .24 * i, .13) for i, k in enumerate(('G4', 'E4', 'C4'))]; X.add(snoring(.6), end.t1 + .28, .06)
clear_words(E, V, M, X, B, music=.88, more={'hook': 10, 'end': 10, 'oops': 12, 'roof': 9, 'gate': 9, 'idea': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'dds08', V, M, X, B, music=.88)
