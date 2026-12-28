from audio_freeze import *
from sound_greg import *
import gg09 as E
# GG09. Supermarket bossa from the ceiling: vibes, soft organ chords, upright bass, brushes and a rim click, thin like a store speaker. When Greg is on sale the same tune becomes a samba at double speed. Her living room: a clock and knitting needles, no music.
# It stops dead when Kyle's elbow touches the scale, and comes back as the samba when Greg has the microphone.
ep = 'gg09'; TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); L = E.L; w = E.w
def shout(x): y = x + .55 * filt(x, 1500, 'high'); return np.tanh(y / (np.abs(y).max() + 1e-6) * 2.4)
EFFECT.update(pa=pa, gregpa=pa, machine=machine, gladys=shout, stock=shout, kyle=tight, greg=lambda x: x); GAIN.update(pa=1.05, gregpa=1.10, machine=1.05, gladys=1.10, stock=1.12, kyle=1.02, greg=1.05); put_voices(E, V); at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; s = lambda n: at[n][0]
MEL = (4, None, None, 7, None, None, 11, None, 9, None, 7, None, None, 4, None, None, 2, None, None, 5, None, None, 9, None, 7, None, 5, None, None, 2, None, None, 0, None, None, 4, None, 7, None, 12, 11, None, 9, None, None, 7, None, None, 5, None, 4, None, 2, None, None, -1, 0, None, None, None, None, None, None, None)
CHD = ((0, 4, 7, 11), (0, 4, 7, 11), (2, 5, 9, 12), (-5, -1, 2, 5), (0, 4, 7, 11), (-3, 0, 4, 7), (2, 5, 9, 12), (-5, -1, 2, 5)); R = 349.2; F = lambda n: R * 2 ** (n / 12)
Z = Mix(TOT)
def bossa(a, b, k=0, e=.125, g=1.0, wild=0):
    t = a
    while t < b - .04:
        j = k % 64; c = CHD[j // 8]; m = MEL[j]
        if m is not None: Z.add(vibes(F(m + 12 * (wild > 1)), .5), t, .17 * g, .2); wild and Z.add(reed(F(m), .11), t, .11 * g, -.2)
        if j % 8 in (0, 3, 6): [Z.add(epiano(F(q), .22), t, .05 * g, -.25) for q in c[1:]]
        if j % 8 in (0, 3, 4, 7): Z.add(upright(F(c[0] - 24 + (7 if j % 8 in (3, 7) else 0)), .26), t, .42 * g)
        Z.add(brush(.035), t, (.07 if j % 2 == 0 else .045) * g, .35)
        if j % 16 in (0, 3, 6, 10, 12): Z.add(clunk(820, .05), t, .055 * g, -.3)
        if wild: j % 4 == 0 and Z.add(drum(64, .13), t, .26 * g); j % 4 == 2 and Z.add(clap(), t, .12 * g, .2); j % 2 == 0 and Z.add(shaker(.06), t, .07 * g, .4)
        t += e; k += 1
    return k
k = bossa(.02, s('s_un2') - .02); k = bossa(s('s_kyle1'), s('s_rem') - .02, k); k = bossa(s('s_off'), s('s_real') + .02, k, g=.9); k = bossa(s('s_499'), s('s_clear') - .03, k); k = bossa(s('s_sale'), L['sale'].t1 + .05, k, .118, 1.0, 1)
q = bossa(s('s_rush'), s('s_kyell') - .02, 0, .082, 1.15, 2); q = bossa(s('s_kyell'), s('s_coup') - .02, q, .082, .8, 1); q = bossa(s('s_coup2'), s('s_god') - .02, q, .100, 1.0, 1); k = bossa(s('s_back'), s('s_ban') - .02, 32, .135, .8); k = bossa(s('s_come'), s('s_stup') - .02, k, .135, .8); k = bossa(s('s_omg') + .45, s('s_elbow') - .01, 0, .118, .9)
bossa(L['end'].t0 - .02, L['end'].t0 + .04, 0, .1, .5); bossa(L['end'].t1 + .08, TOT, 0, .080, 1.2, 2)
y = np.stack([filt(Z.b[:, i], [170, 5200], 'band') for i in (0, 1)], 1); M.b += y * 1.15 + .15 * Z.b
# the store
hall = [(0, s('s_god')), (s('s_back'), s('s_elbow'))]; [B.add(crowd(b - a, 8 + i) * adsr(b - a, .1, .1), a, .020) for i, (a, b) in enumerate(hall)]; [X.add(scanbeep(1760), t, .025, p) for t, p in ((3.2, .7), (5.4, -.7), (13.9, .6), (30.2, -.6), (36.0, .7), (45.2, .8))]
a = s('s_un'); X.add(scanbeep(1980), .06, .16); a = s('s_un2'); X.add(buzz(), a, .20); X.add(buzz(), a + .26, .16); X.add(whoosh(.14), a - .12, .14)
for q, g in (('att', .20), ('sale', .20), ('back', .18), ('end', .20)): X.add(bingbong(), max(0, L[q].t0 - .42), g)
X.add(whine(.12, 2600), s('s_kyle1') + .02, .03); X.add(slide_whistle(700, 380, .3), s('s_dumb'), .06); X.add(ding(988), s('s_dumb') + .26, .10); X.add(orch_hit(82.4, .4), s('s_rem') - .02, .18); X.add(buzz(), s('s_rem'), .14); X.add(whoosh(.2), s('s_off') + .02, .16); X.add(squeaky(.14, 1400), s('s_off') + .30, .10)
X.add(slurp(.35), s('s_sir') + .02, .06); X.add(tick(1500), s('s_real') + .02, .12); X.add(tick(1300), s('s_real') + .30, .12); X.add(string(196, .8, .9), s('s_real') + .55, .18); X.add(gulps(1), s('s_real') + .62, .16)
def laser_(a, b): B.add(mains(b - a, 110, 1.0), a, .06); X.add(scanbeep(2100, .16), b - .10, .34)
laser_(s('s_scan'), w('scan', 'greg') + .30); X.add(kaching(), s('s_499') + .02, .20); X.add(crinkle(.25), s('s_check') + .05, .12)
a = s('s_clear'); X.add(crunch(.3), a + .02, .34); X.add(boom(.7, 52), a, .42); [X.add(clunk(200 + 40 * (i % 5), .3), a + .1 + .09 * i, .20, (-.6, .6)[i % 2]) for i in range(9)]
a = w('sale', 'two') - .05; X.add(whoosh(.2), s('s_sale') + .62, .16); X.add(clunk(420, .3), s('s_sale') + .86, .24); X.add(scribble(.2), a, .16); X.add(splat(.4), a + .06, .20); X.add(ding(1568), a + .1, .10)
a = s('s_heads'); X.add(whoosh(.16), a + .08, .34); X.add(orch_hit(65.4, .4), a + .16, .16)
a, b = s('s_rush'), s('s_kyell'); X.add(footsteps(b - a, 13, 5, many=6), a, .42); X.add(boom(1.2, 44), a, .4); X.add(chain(.5, 4, 20), a + .05, .12); X.add(shouting(ep, 1.3, words=('Mine!', 'Move!', 'Greg!', 'I saw him first!'), name='rush'), a + .02, .20); aa = L['down'].t0 + .62; X.add(scream(.5, 500, 860), L['down'].t1 - 2.35 if 0 else s('s_tug') + .55, .10); [X.add(rub(.18, 300, 1500), s('s_tug') + .1 + .22 * i, .12) for i in range(4)]
X.add(whine(.35, 2900), s('s_kyell') + .02, .05); X.add(clunk(180, .4), s('s_limit') + .06, .26); X.add(crowd(L['coup'].t0 - s('s_limit'), 3), s('s_limit'), .05); a = s('s_coup'); X.add(orch_hit(98, .4), a - .02, .18); X.add(boom(.5, 55), a, .3); X.add(crinkle(.3), a + .1, .14); X.add(shimmer((784, 988, 1175, 1568)), s('s_coup2') + .02, .09)
X.add(clunk(220, .5), L['sold'].t0 + .22, .30); X.add(clack(1.4, 3, 6, gap=.12), s('s_sold') + .2, .16); [X.add(squeaky(.09, 1700), s('s_sold') + .3 + .28 * i, .05) for i in range(5)]; X.add(bell(196, 2.0), s('s_god') + .02, .12)
a, b = at['s_home']; [X.add(tick(1500 - 260 * (i % 2)), a + .06 + .40 * i, .26) for i in range(int((b - a) / .40))]; [X.add(clink(2300 + 200 * (i % 2), i + 1), a + .14 + .225 * i, .045) for i in range(int((b - a - .2) / .225))]; X.add(purr(b - a - .2), a + .1, .05); X.add(crinkle(.4, 5), a + .72, .10); X.add(gulps(1), a + 1.15, .12)
X.add(breath_out(.7), s('s_back') + .02, .10); X.add(clunk(160, .4), L['broke'].t0 - .03, .30); X.add(chain(.3, 3, 9), L['broke'].t0, .10); [X.add(thump(70), s('s_broke') + .26 * i, .26) for i in range(1, 5)]; X.add(shimmer((1175, 1480, 1760)), s('s_ban') + .04, .07); X.add(theremin(740, .7), s('s_ban') + .5, .02)
X.add(slurp(.4), L['come'].t1 + .02, .07); X.add(clunk(150, .5), s('s_bin') + .02, .30); X.add(splat(.3), w('bin', 'open') - .04, .20); X.add(splat(.35), s('s_stup') + .10, .26); X.add(thump(80), s('s_stup') + .10, .30)
a = s('s_want'); [M.add(string(f, .8, .5), a + .08 + .30 * i, .20) for i, f in enumerate((349.2, 329.6, 261.6, 207.7, 174.6))]; X.add(sniff(2), L['want'].t1 + .02, .12)
X.add(breath_in(.4), s('s_omg') + .02, .08); X.add(clank(260, .4), s('s_omg') + .72, .20); X.add(whine(.5, 3100), s('s_omg') + .76, .04); X.add(footsteps(.8, 7, 5), s('s_stomp'), .34); [X.add(scanbeep(400, .12), w('hard', 'banana') + .35 + .2 * i, .05) for i in range(2)]
a = s('s_elbow'); X.add(thump(70), a + .04, .45); X.add(squeaky(.10, 700), a + .10, .06); [X.add(squeaky(.05, 500 + 40 * i), s('s_eye') + .04 + .09 * i, .05) for i in range(4)]; B.add(mains(s('s_kscan') - a, 60, .5), a, .025)
laser_(s('s_kscan'), w('kyle', 'kyle') + .32); X.add(kaching(), s('s_99') + .02, .20); X.add(gulps(1), s('s_oh') + .05, .12); X.add(whoosh(.16), s('s_oh') + .22, .30); X.add(orch_hit(65.4, .4), s('s_oh') + .30, .12); X.add(boom(.9, 44), L['end'].t1 + .10, .40); X.add(footsteps(TOT - L['end'].t1 - .12, 13, 6, many=6), L['end'].t1 + .12, .34); X.add(shouting(ep, .9, words=('Mine!', 'Move!', 'I saw him first!'), name='rush', seed=5), L['end'].t1 + .16, .14); X.add(chomp(), L['end'].t1 + .45, .20)
M.b *= .85; clear_words(E, V, M, X, B, more={q: 10 for q in L}); shot_levels(E, V, M, X, B); mixdown(E, ep, V, M, X, B)
