"""Sound for the frozen-statue stories (gg_freeze.py). audio_gg122.py and so on call run('gg122'). Each one has its own tune, its own instrument and the noise of its place."""
from sound_more import *
import importlib
def deep(x): low = filt(x, 220); y = x + .55 * low + .5 * filt(x, 1400, 'high'); y = np.tanh(y / (np.abs(y).max() + 1e-6) * 1.8); r = reverb(y, .9, .22, 2600, .06, 3); r = r.mean(1) if r.ndim > 1 else r; n = max(len(y), len(r)); z = np.zeros(n); z[:len(r)] += r; z[:len(y)] += .25 * y; return z[:len(x)]
def tight(x): y = x + .25 * filt(x, 2500, 'high'); return np.tanh(y / (np.abs(y).max() + 1e-6) * 1.7)
# ep: (voice, eighth, root, scale steps of the tune, bass steps, minor)
TUNE = dict(gg122=('twang', .165, 196.0, (0, 0, 7, 0, 5, 4, 2, 0, 0, 0, 7, 9, 7, 0, 4, 0), (0, 7, 5, 7)), gg123=('steel', .150, 220.0, (0, 4, 7, 0, 12, 0, 9, 7, 5, 0, 9, 0, 7, 4, 2, 0), (0, 0, 5, 7)), gg124=('uke', .175, 261.6, (0, 4, 7, 4, 9, 7, 4, 0, 5, 9, 12, 9, 7, 4, 2, 0), (0, 9, 5, 7)), gg125=('vibes', .180, 233.1, (0, 0, 3, 0, 7, 6, 0, 3, 0, 0, 10, 0, 8, 7, 3, 2), (0, 8, 5, 7)), gg126=('epiano', .130, 174.6, (0, 0, 12, 0, 0, 10, 0, 7, 0, 0, 12, 0, 15, 0, 10, 7), (0, 0, 3, 5)), gg127=('mbox', .190, 293.7, (0, 2, 4, 0, 7, 0, 4, 2, 5, 4, 2, 0, 4, 0, 0, 0), (0, 5, 7, 0)), gg128=('flute', .200, 246.9, (0, 0, 4, 0, 7, 0, 11, 9, 0, 7, 0, 4, 5, 0, 2, 0), (0, 9, 2, 7)))
def note(v, f, d): return dict(twang=lambda: twangy(f, .7, wet=.15), steel=lambda: steelpan(f, .7), uke=lambda: uke(f, .5), vibes=lambda: vibes(f, .8), epiano=lambda: epiano(f, .4), mbox=lambda: mbox(f * 2, .9), flute=lambda: flute(f * 2, d * 1.6))[v]()
def run(ep):
    E = importlib.import_module(ep); EFFECT.update(narrator=tight, deep=deep, whisper=lambda x: x); GAIN.update(narrator=1.0, deep=1.12, whisper=1.12)
    TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); L = E.L; put_voices(E, V); S_ = [(f.__name__, a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])]; P = E.X['place']; v, e, root, mel, bas = TUNE[ep]; F = lambda n: root * 2 ** (n / 12); fr = next(a for n, a, b in S_ if n == 'freeze'); fe = next(b for n, a, b in S_ if n == 'freeze'); lab = [(a, b) for n, a, b in S_ if n == 'label']; wn = next(a for n, a, b in S_ if n == 'warn')
    def tune(a, b, g=1.0, k=0):
        t = a
        while t < b - .05:
            j = k % 64; m = mel[j % 16]
            if j % 16 == 0 or m or j % 4 == 0: M.add(note(v, F(m + (2 if 32 <= j < 48 else 0)), e), t, .15 * g * (1 if m or j % 16 == 0 else .4), .2)
            if j % 4 == 0: M.add(upright(F(bas[j // 16] - 24 if root > 200 else bas[j // 16] - 12), .3), t, .42 * g)
            if j % 4 == 2: M.add(snap() if v != 'epiano' else clap(), t, .10 * g, -.3); M.add(brush(.04), t, .05 * g, .3)
            if v == 'epiano' and j % 2 == 0: M.add(drum(58, .16), t, .22 * g * (j % 4 == 0))
            t += e; k += 1
        return k
    k = tune(0, fr - .02); k = tune(fe + .1, wn - .05, .9, k); tune(wn + (L[list(L)[-1]].t1 - wn) * .75, TOT, .6, k)
    for key in E.DEEP: X.add(boom(.45, 44), L[key].t0 - .16, .15)
    # the place
    if P == 'truck': B.add(motor(fr, 34, 40, .4), 0, .13); X.add(brakes(.7), max(0, fr - .9), .10); X.add(siren(1.2, 560, 1100), L['l01'].t0 - .1, .06); X.add(clank(240, .4), fr - .15, .12)
    if P == 'porta': B.add(crowd(TOT, 6), 0, .05); q = np.zeros(int(TOT * SR)); [q.__setitem__(slice(i, i + len(d_)), q[i:i + len(d_)] + d_[:len(q) - i]) for i in range(0, len(q), int(.48 * SR)) for d_ in [drum(52, .25)]]; B.add(filt(q, 260), 0, .16)
    if P == 'park': [X.add(bird(3000 + 300 * (i % 3), i + 1), .4 + 3.7 * i, .05, (-.6, .6)[i % 2]) for i in range(int(TOT / 3.7))]; X.add(siren(1.0, 560, 1000), L['l01'].t0, .05); X.add(splat(.5), .25, .12)
    if P == 'hosp': [X.add(beeper(.10, 1650), .5 * i, .045) for i in range(int(6 / .5))]; X.add(footsteps(1.6, 7, 3, many=4), L['l01'].t0 + .6, .26); [X.add(liftding(2), L['l01'].t0 - .05, .12)]
    if P == 'school': B.add(neonhum(TOT, False), 0, .010); X.add(footsteps(1.2, 1.8, 2), L['l01'].t0, .30); X.add(keyring(.8), L['l01'].t0 + .2, .12); X.add(drip(1150), 1.0, .08)
    if P == 'alley': q = np.zeros(int(TOT * SR)); [q.__setitem__(slice(i, i + len(d_)), q[i:i + len(d_)] + d_[:len(q) - i]) for i in range(0, len(q), int(.52 * SR)) for d_ in [drum(48, .3)]]; B.add(filt(q, 170), 0, .22); X.add(creak(.5, 180, 300), L['l01'].t0 - .1, .09); X.add(drip(900), .8, .06)
    if P == 'plane': B.add(filt(white(TOT), 420), 0, .10); X.add(liftding(1), L['l01'].t0 - .2, .22); [X.add(clunk(150 + 20 * i, .3), .9 + .3 * i, .14, (-.4, .4)[i % 2]) for i in range(6)]; X.add(squeal(.4, f=1400), L['l09'].t0 + .05, .03); X.add(boom(.8, 50), L['l09'].t0 + .1, .3)
    X.add(gulps(1), .5, .10)
    for n, a, b in S_:
        if n == 'alarm': X.add(gasp(.3), a + .02, .14)
        if n == 'freeze': X.add(crackle_ice(.4), a, .10); X.add(string(988, .8, .8), a + .02, .06)
        if n == 'heart_': [X.add(heartbeat(1.0), a + .05 + .42 * i, .34) for i in range(int((b - a) / .42))]
        if n == 'visit': X.add(creak(.5, 200, 340), a, .10); X.add(footsteps(.8, 4, 4), a + .05, .28)
        if n == 'quote': X.add(whoosh(.2), a - .10, .20)
        if n == 'label': X.add(ding(1318), a + .06, .10); X.add(clunk(260, .4), a + .04, .30)
        if n == 'order': X.add(crinkle(.25), a + .05, .14); X.add(scribble(.3), a + .35, .12)
        if n == 'leave': X.add(creak(.4, 220, 340), a + .10, .10); X.add(doorslam(.6) if P != 'park' else footsteps(.8, 4, 5), a + .50, .34)
        if n == 'hours': [X.add(tick(1900 - 300 * (i % 2)), a + .05 + .07 * i, .12) for i in range(9)]
        if n == 'passers': X.add(footsteps(max(.4, b - a - .05), 4, 6, many=2), a, .26)
        if n == 'numb': X.add(snoring(.6), a + .1, .12)
        if n == 'shakes': X.add(chatter(8, .07), a + .05, .14)
        if n == 'cramp': X.add(string(587, .5, .8), a + .03, .08); X.add(creak(.7, 260, 440), a + .1, .12)
        if n == 'frozen': X.add(crackle_ice(.6, 3), a, .16); X.add(chatter(10, .06, 2), a + .1, .10); X.add(shimmer((1568, 1976, 2349)), a + .05, .05)
        if n == 'fail': X.add(power_down(.7, 180), a + .05, .10)
        if n == 'still': X.add(squeaky(.10, 1100), a + .3, .07)
        if n == 'turn': X.add(creak(.6, 150, 260), a + (b - a) * .35, .14)
        if n == 'year': X.add(tape_zip(.35), a - .02, .10); X.add(crickets(.8), a + .2, .04)
        if n == 'warn': X.add(reverse_swell(orch_hit(73.4, .5), .7), a - .72, .10)
    X.add(plip(700), TOT - .55, .10)
    M.b *= .85; clear_words(E, V, M, X, B, more={q: 10 for q in L}); shot_levels(E, V, M, X, B); mixdown(E, ep, V, M, X, B)
