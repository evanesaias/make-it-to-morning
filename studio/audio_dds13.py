from dd_sound import *
import dds13 as E
# A beat band of 1967 in D: twangy guitar, a small electric organ, bass, tambourine. The band stands on the left of the picture. At "stops" it stops dead, tiptoes over the road while the clock ticks, and at "Go" it plays on, on the right.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, left, vote, work, moose, stop, safe, end = [E.L[k] for k, _, _ in E.PLAN]; A = E.A; GO = E.GO
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V)
def organ67(f, d): t = T(d); v = 1 + .007 * np.sin(2 * np.pi * 6.4 * t); ph = 2 * np.pi * np.cumsum(f * v) / SR; return filt(sum(np.sin(ph * k) * a for k, a in ((1, .8), (2, .7), (3, .25), (4, .45), (8, .2))), 4200) * adsr(d, .008, .05) * .5
def git(f, d): x = np.tanh(string(f, max(.5, d + .25), .85, .994) * 1.6); t = T(len(x) / SR)[:len(x)]; return x * (1 + .16 * np.sin(2 * np.pi * 7 * t))
def tamb(g=1): return filt(white(.09), [5200, 12500], 'band') * decay(.09, .022) * g
def snare(): return filt(white(.13), [900, 7000], 'band') * decay(.13, .035) + tone(190, .13) * decay(.13, .03) * .7
def kick(): return sweep(120, 48, .16, .5) * decay(.16, .06)
LEAD = notes('D4:1 Fs4:1 A4:1.5 B4:.5 A4:1 Fs4:1 E4:2 - D4:1 E4:1 G4:1.5 A4:.5 G4:1 E4:1 Cs4:1 E4:1 D4:1 Fs4:1 A4:1.5 D5:.5 C5:1 A4:1 B4:2 G4:1 B4:1 A4:1 G4:1 E4:1 Cs4:1 D4:2')
BASS = notes('D2:1 D3:1 A2:1 Fs2:1 G2:1 G3:1 A2:1 A3:1 E2:1 E3:1 B2:1 G2:1 A2:1 A3:1 A2:1 Cs3:1')
CH_ = (('D4', 'Fs4', 'A4'), ('G4', 'B4', 'D5'), ('E4', 'G4', 'B4'), ('A4', 'Cs5', 'E5'))
P = [-.55]
def band(a, b, g=1.0, lead='git', beat=.40, drums=1.0):
    p = P[0]; seq(M, a, b, BASS, beat, lambda f, d: upright(f, .5), .30 * g, p * .6)
    if lead == 'git': seq(M, a, b, LEAD, beat / 2, git, .10 * g, p)
    if lead == 'org': seq(M, a, b, LEAD, beat / 2, lambda f, d: organ67(f * 2, d * .85), .055 * g, p)
    t, i = a, 0
    while t < b - .06:
        if i % 2: [M.add(organ67(N[n], .11), t, .035 * g, p) for n in CH_[(i // 8) % 4]]; M.add(tamb(), t, .07 * g * drums, p); 
        if i % 4 == 0: M.add(kick(), t, .26 * g * drums, p * .5)
        if i % 4 == 2: M.add(snare(), t, .10 * g * drums, p)
        t += beat / 2; i += 1
def road(a, b, g=1.0): B.add(motor(b - a, 34, 38, .5) * adsr(b - a, .1, .1), a, .05 * g, P[0] * .5)
# ---- left ----
a, b = at('s_turn'); band(.02, at('s_left')[0] - .05, .95); band(left.t0 + .42, at('s_vote')[0] - .02, .95); X.add(squeaky(.30, 900) if False else woodcreak(1.4), .85, .10, -.1); X.add(tap(230), 2.55, .22)
a, b = at('s_sides'); X.add(paper(.24), a, .16); q = A(hook, 'about'); X.add(peak1(filt(white(.9), [500, 3000], 'band') * adsr(.9, .2, .3)), q, .07)
a, b = at('s_left'); road(a + .45, at('s_neigh')[0], 1.2); X.add(toot(520, .2), a + .7, .05, -.5)
a, b = at('s_neigh'); [X.add(tap(210 + 40 * i), a + .10 + .16 * i, .20, .2 * i) for i in range(3)]
a, b = at('s_wheel'); road(a, at('s_vote')[0], 1.2); X.add(flutter(1.2, 9), a + .3, .04, -.7); X.add(pop(420), A(left, 'steering'), .08)
a, b = at('s_over'); X.add(whoosh(.3), A(left, 'overtake'), .10); q = A(left, 'asked') + .1; X.add(honk(470, .22), q, .06, .5)
band(vote.t0 - .02, A(vote, 'said') - .1 if False else at('s_parl')[0] - .05, .9, 'org')
a, b = at('s_vote'); [X.add(paper(.08), a + .1 + .11 * i, .10, -.3) for i in range(12)]; X.add(stamp_(), A(vote, '83') - .02, .30)
a, b = at('s_parl'); X.add(tap(200), a, .18); [X.add(tick(1500), a + .15 + .15 * i, .09) for i in range(8)]; X.add(creak(.4, 300, 380), A(vote, 'parliament') - .1, .07); X.add(boing(260, .4), A(vote, 'yes') - .10, .10)
band(work.t0 - .02, at('s_song')[0], .95)
a, b = at('s_doors'); X.add(paper(.24), a, .16); [X.add(snip(), a + .35 + .30 * i, .26, -.2) for i in range(9)]
a, b = at('s_signs'); [X.add(clank(300 + 60 * (i % 3), .25), a + .2 + .37 * i, .06, .2 * (-1) ** i) for i in range(7)]; X.add(stamp_(), A(work, '360,000') - .02, .2)
a, b = at('s_song'); band(a, b, 1.5, 'git'); [M.add(git(N[n], .8), a + .02 * i, .10, -.3) for i, n in enumerate(('D3', 'A3', 'D4', 'Fs4'))]
band(b, moose.t0 - .06, .9, 'org')
a, b = at('s_pants'); X.add(flutter(b - a, 7), a, .09)
a, b = at('s_h'); X.add(tap(240), a, .2); X.add(tap(300), A(work, 'höger') - .02, .16); X.add(whoosh(.25), A(work, 'right') - .05, .1, .4)
band(moose.t0 - .02, at('s_told')[0], .85, 'org')
a, b = at('s_flip'); X.add(paper(.24), a, .16); X.add(woodcreak(.7), A(moose, 'flipped') - .2, .09); [X.add(creak(.12, 700, 900), a + .4 + .3 * i, .03, .5) for i in range(4)]; X.add(pop(380), A(moose, 'dangerous') - .08, .08, .5)
a, b = at('s_told'); X.add(moose_grunt(.55), a + 1.25, .22, -.2); [X.add(bird(3000 + 300 * i, i + 1), a + .1 + .6 * i, .03, .6) for i in range(2)]; M.add(upright(N['D2'], .9), a + .02, .3, -.3)
# ---- ten to five ----
a, b = at('s_ten'); band(a + .02, A(stop, 'stops') + .08, .9, 'git')
q = A(stop, 'stops') + .06; X.add(brakes(.55), q - .05, .09, -.4); X.add(brakes(.45, 1900, 6), q + .05, .06, .4)
a, b = at('s_halt'); road(a, q, 1.2)
t = q + .5; i = 0
while t < GO - .05: X.add(tick(1900 if i % 2 else 1500), t, .13); t += .40; i += 1
a, b = at('s_cross'); [M.add(pizz(N[n], .3), a + .2 + .20 * i, .20, lerp_) for i, (n, lerp_) in enumerate(zip(('D3', 'E3', 'Fs3', 'G3', 'A3', 'B3', 'Cs4', 'D4'), np.linspace(-.6, .6, 8)))]; X.add(motor(b - a, 30, 30, .4) * adsr(b - a, .2, .2), a, .06)
a, b = at('s_wait'); X.add(filt(white(b - a), [3000, 9000], 'band') * adsr(b - a, .1, .1), a, .010); [X.add(tap(260), a + .3 + .13 * i, .10, -.4) for i in range(4)]
P[0] = .55
X.add(bell(392, 2.2), A(stop, 'five', 1) - .10, .10); a, b = at('s_go'); road(GO, at('s_fear')[0], 1.6); [X.add(toot(480 + 60 * i, .16), GO + .25 + .22 * i, .05, .5) for i in range(3)]
M.add(kick(), GO, .5, .3); band(GO, at('s_fewer')[0] - .04, 1.2)
a, b = at('s_fear'); X.add(paper(.24), a, .16); [X.add(thump(80), a + .3 + .5 * i, .2) for i in range(2)]
# the number: no jokes, only the organ
a, b = at('s_fewer'); [M.add(organ67(N[n], b - a - .05) * .8, a, .030, .4) for n in ('D3', 'A3', 'D4', 'Fs4')]; X.add(tap(200), A(safe, '236') + .1, .16)
band(at('s_sure')[0], at('s_back')[0] - .02, .8, 'org')
a, b = at('s_sure'); road(a, b, .9); [X.add(pop(330 + 50 * i), a + .2 + .25 * i, .07, .3 * (i - 1)) for i in range(3)]
a, b = at('s_used'); X.add(paper(.24), a, .16); X.add(big_yawn(.9, 170), a + .55, .05, .2)
a, b = at('s_back'); [M.add(organ67(N[n], b - a - .05) * .8, a, .030, .4) for n in ('E3', 'B3', 'E4', 'G4')]
band(at('s_still')[0], TOT - .55, .95)
a, b = at('s_still'); [X.add(squeak(.12, 600 + 60 * (i % 2)), a + .3 + .75 * i, .03, .4 * (-1) ** i) for i in range(4)]
a, b = at('s_last'); [X.add(step(), a + .1 + .25 * i, .16, .5) for i in range(5)]; X.add(woodcreak(.62), end.t1 - .38, .10); X.add(tap(230), end.t1 + .26, .22); [M.add(git(N[n], 1.0), end.t1 + .28 + .02 * i, .12, .4) for i, n in enumerate(('D3', 'A3', 'D4', 'Fs4'))]
clear_words(E, V, M, X, B, music=.86, more={'hook': 10, 'work': 9, 'stop': 9, 'end': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'dds13', V, M, X, B, music=.86)
