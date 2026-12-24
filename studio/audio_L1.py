"""Sound for Long 1. Own score: seven rising notes that never resolve until the road is open, and R's tune on a music box."""
from sound import *
import L1 as E
A, S0, S1, CS, T7 = E.A, E.S0, E.S1, E.CS, E.T7
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = LongMix(TOT), LongMix(TOT), LongMix(TOT), LongMix(TOT); vox = put_voices(E, V); del vox
ST = {}
for (a, f), b in zip(E.SHOTS, E.STARTS[1:]): ST.setdefault(f.__name__, []).append((a, b))
st = lambda name, k=0: ST[name][k]
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
W7 = [60, 62, 64, 65, 67, 69, 71]       # C D E F G A B: one note for every night
# ---------------- the bed: wind outside, fire inside, by shot ----------------
wind = dict(s_open=.25, s_gate=1.0, s_four=.15, s_bookpull=.12, s_flips=.05, s_words=.2, s_title=.8, card1=.6, s_drive=.5, s_tracks=.9, s_nobars=.15, s_radio=.15, s_warm=.18, s_math=.12, s_shelf=.12, s_hearts=.05, s_page1=.10, s_q1=.35, s_door2=.12, s_blanket=.25, s_fight=.4, s_routine=.12, s_cozy=.15, card2=.95, s_fridge=.35, s_full=.1, s_q2=.3, s_opinion=.1, s_page2=.12, s_sausage=.12, s_thaw=.18, s_belly=.12, s_foxwin=.7,
            card3=1.1, s_tap=.35, s_surround=.9, s_page3=.15, s_core=.4, s_alt=.5, s_sadcup=.1, s_car=1.1, s_nowin=.4, s_raddies=.3, s_alone=.35, card4=.9, s_read=.3, s_page4=.12, s_creaks=.3, s_bend=.6, s_lookroof=.6, s_q4=.4, s_tape=.1, s_rake=.6, s_whump=.5, s_genius=.5, s_ash=.25, s_zero=.25, card5=1.1, s_left=.45, s_bob=.4, s_wind=.9, s_sky=.05, s_town=.03, s_moonroad=.05, s_open5=.02, s_face5=.0, s_dont=.0, s_q5=.04, s_doorout=.10, s_up=.10, s_load=.12, s_train=.0, s_slide=.2, s_walk=.25, s_heap=.2, s_floor=.05,
            card6=.12, s_cold6=.15, s_grill=.08, s_dig=.12, s_insul=.10, card7=.12, s_R=.15, s_wait7=.03, s_nobody=.22, s_eight=.18, s_upsnow=.12, s_break=.2, s_climb=.10, s_wood=.08, s_sister=.08, s_one=.12, s_mile=.4, s_crew=.12, s_fall=.10, s_truck=.08, s_help=.08, s_end=.12)
# a little air under every other shot, so nothing ever drops to dead silence
for _, f_ in E.SHOTS: wind.setdefault(f_.__name__, .09)
wind['s_shut'] = .16
fire = dict(s_open=.15, s_bookpull=.3, s_flips=.35, s_warm=.7, s_page1=.45, s_door2=.4, s_blanket=.4, s_fight=.9, s_routine=.75, s_cozy=1.0, s_opinion=.4, s_page2=.4, s_turn=.4, s_sausage=.4, s_pan=.4, s_belly=.8, s_page3=.4, s_melt=.8, s_q3=.6, s_sadcup=.4, s_raddies=.2, s_alone=.5, s_read=.35, s_page4=.35, s_ash=.45, s_fortup=.8, s_drag=.6, s_drop=.3, s_umbles=.35, s_layers=.6, s_dance=.4, s_slat=.8, s_look7=.35, s_q7=.5, s_hold=1.2, s_R=.8, s_back=.4, s_coats=.35)
wc, fc = by_shot(E, wind).astype(np.float32), by_shot(E, fire).astype(np.float32); tt = np.arange(n) / SR
for ch in (0, 1):
    w = white(TOT)[:n]; g = .58 + .30 * np.sin(tt * .7 + ch) * np.sin(tt * .29 + 1) + .18 * np.sin(tt * 1.9 + 2 * ch); B.b[:, ch] += (wc * g * (filt(w, [110, 480], 'band') * .34 + filt(w, [650, 2100], 'band') * .085 * (.5 + .5 * np.sin(tt * .53 + 2 * ch)))).astype(np.float32)
    B.b[:, ch] += (fc * (filt(w, [60, 240], 'band') * .16 * (.7 + .3 * np.sin(tt * 5.1 + ch)))).astype(np.float32); del w, g
ck = crackle(TOT, 15)[:n]; ck = filt(ck, [900, 6500], 'band'); B.b[:, 0] += (fc * ck * .16).astype(np.float32); B.b[:, 1] += (fc * np.roll(ck, 190) * .16).astype(np.float32); del ck, wc, fc, tt

# ---------------- small sounds ----------------
def flip_(t, g=.20): X.add(filt(white(.26), [900, 6500], 'band') * adsr(.26, .06, .16) * (.6 + .4 * np.sin(2 * np.pi * 17 * T(.26))), t, g, .2); X.add(filt(white(.05), [300, 2500], 'band') * decay(.05, .012), t + .22, g * 1.1)
def pencil_(t0, t1, g=.035):
    t = t0; r = np.random.default_rng(int(t0 * 10))
    while t < t1 - .05: d = r.uniform(.05, .14); X.add(filt(white(d), [1800, 5200], 'band') * adsr(d, .02, .03), t, g * r.uniform(.6, 1), .25); t += d + r.uniform(.02, .09)
def cloth(t, g=.22, d=.4, pan=0): X.add(filt(white(d), [250, 2600], 'band') * adsr(d, .08, .26), t, g, pan)
def thud(t, g=.5, f=60): X.add(thump(f), t, g); X.add(filt(white(.12), [150, 1200], 'band') * decay(.12, .03), t, g * .5)
def knock(t, g=.4, f=310): X.add((tone(f, .16, (1, .5, .3)) * decay(.16, .035) + filt(white(.16), [500, 2800], 'band') * decay(.16, .010) * .9), t, g)
def bell(m, t, g=.10, pan=0, d=1.6): X.add(reverb(mbox(hz(m + 12), d), 1.6, .5, 6000, .45), t, g, pan)
def win(t): X.add(ding(), t, .11, .3); X.add(pop(600), t, .2, .3)
def lose(t, pan=-.4): X.add(buzz(), t + .03, .06, pan)
def slam(t, g=.6): X.add(boom(1.4, 50), t, g); X.add(filt(white(.2), [200, 1800], 'band') * decay(.2, .04), t, g * .5)
def ticks(t0, t1, g=.26):
    for i in range(3): X.add(tick((1900, 1900, 2300)[i]), t0 + (t1 - t0) * i / 3, g)
    [X.add(heart(), t0 + .12 + i * .66, .30) for i in range(int((t1 - t0) / .66))]
def panels(ta, tb): [(X.add(whoosh(.26), q - .10, .10, p), X.add(pop(f), q + .14, .09, p)) for q, p, f in ((ta, -.5, 430), (tb, .5, 520))]
def sting(notes, t, d=1.2, g=.22, cut=1500, a=.02): M.add(pad([hz(m) for m in notes], d, a, d * .6, cut, .006), t, g)
# ---------------- music tools ----------------
def arp(t0, t1, chords, bpm=84, g=.10, inst=pluck, step=.5, per=8, oct_=0, pat=(0, 1, 2, 1, 3, 2, 1, 2), d=.6, sw=0.0):
    s = 60 / bpm * step; i = 0; t = t0
    while t < t1 - .05:
        ch = chords[(i // per) % len(chords)]; m = ch[pat[i % len(pat)] % len(ch)] + 12 * oct_ + (12 if pat[i % len(pat)] >= len(ch) else 0); M.add(inst(hz(m), d), t + (sw * s if i % 2 else 0), g * (1 if i % 4 == 0 else .72), .35 * np.sin(i * 1.3)); i += 1; t += s
def bed_(t0, t1, chords, bpm=84, beats=4, g=.16, cut=1100, det=.004):
    s = 60 / bpm * beats; i = 0; t = t0
    while t < t1 - .05: d = min(s, t1 - t) + .5; M.add(pad([hz(m) for m in chords[i % len(chords)]], d, .35, .6, cut, det), t, g); i += 1; t += s
def low(t0, t1, roots, bpm=84, g=.22, pat=(1, 0, 0, 1, 0, 0, 1, 0), step=.5):
    s = 60 / bpm * step; i = 0; t = t0
    while t < t1 - .05: (M.add(bass(hz(roots[(i // len(pat)) % len(roots)]), .34), t, g) if pat[i % len(pat)] else None); i += 1; t += s
def beat(t0, t1, bpm=84, k=(1, 0, 0, 0, 1, 0, 0, 0), h=(0, 0, 1, 0, 0, 0, 1, 0), sn=(0,) * 8, g=1.0, step=.5):
    s = 60 / bpm * step; i = 0; t = t0
    while t < t1 - .04:
        if k[i % len(k)]: X.add(drum(68, .4), t, .20 * g)
        if h[i % len(h)]: M.add(filt(white(.05), 7000, 'high') * decay(.05, .013), t, .055 * g, .3)
        if sn[i % len(sn)]: M.add(filt(white(.16), [900, 5200], 'band') * decay(.16, .045), t, .10 * g, -.1)
        i += 1; t += s
TUNE = [(67, 1), (72, 1), (76, 1), (74, .5), (72, .5), (69, 1), (72, 1), (76, 2), (65, 1), (69, 1), (74, 1), (72, .5), (69, .5), (67, 1), (71, 1), (74, 2), (67, 1), (72, 1), (76, 1), (79, .5), (76, .5), (69, 1), (72, 1), (77, 1), (76, .5), (74, .5), (76, 1), (74, 1), (72, 1), (71, 1), (72, 4)]
TCH = [(48, 55, 64), (45, 52, 60), (41, 57, 60), (43, 55, 59), (48, 55, 64), (41, 57, 60), (43, 55, 62), (48, 55, 64)]
def tune(t0, t1, bpm=84, g=.10, inst=None, start=0, tr=0, chords=True, cg=.10):
    """R's tune from bar `start`, as far as it fits."""
    inst = inst or (lambda f, d: reverb(mbox(f, 1.6), 1.4, .5, 5500, .4)); q = 60 / bpm; t = t0; beats = 0; skip = start * 4
    for m, l in TUNE:
        if beats >= skip:
            if t > t1 - .1: break
            M.add(inst(hz(m + tr), min(1.6, l * q + .5)), t, g, .15); t += l * q
        beats += l
    if chords:
        i = start; t = t0
        while t < t1 - .1 and i < 8: d = min(4 * q, t1 - t) + .4; M.add(pad([hz(m + tr) for m in TCH[i]], d, .25, .5, 1000), t, cg); t += 4 * q; i += 1
def dread(t0, t1, g=.30, root=29, up=0.0, a=.6):
    M.add(pad([hz(m) for m in (root, root + 12, root + 13, root + 19)], t1 - t0 + .1, a, .4, 420, .009), t0, g)
    if up: M.add(pad([hz(m) for m in (root + 48, root + 49, root + 54)], t1 - t0, max(.1, t1 - t0 - .1), .05, 2400, .008), t0, up)

# ================ opening ================
a, b = st('s_open'); X.add(creak(.45, 210, 300, 3), .02, .14, -.4); X.add(whoosh(.3), .22, .2, -.3); slam(.42, .62); X.add(filt(white(.8), [300, 3200], 'band') * adsr(.8, .02, .6), .45, .16, -.3); [X.add(crunch(.09), .75 + i * .09, .13, -.4) for i in range(5)]; sting((41, 48, 53, 56), .42, 1.5, .26, 900)
a, b = st('s_gate'); X.add(whoosh(.35, False), a - .02, .18); X.add(clunk(150, 1.1), a + .32, .34); slam(a + .32, .5); dread(a, st('s_four')[0], .26, 29, 0, .1); [X.add(tick(900), a + .5 + i * .45, .05, -.6) for i in range(4)]
a, b = st('s_four'); [(knock(A('hook1', 11) - .12 + i * .13 + .05, .32, 260 + 34 * i), M.add(pluck(hz(W7[i]), .5), A('hook1', 11) - .12 + i * .13 + .05, .16)) for i in range(4)]; [X.add(buzz(), A('hook1', 13) + .02 + i * .09, .07, .3 + .2 * i) for i in range(3)]; dread(a, b + .1, .22, 29, 0, .1)
a, b = st('s_bookpull'); X.add(filt(white(.9), [200, 1500], 'band') * adsr(.9, .3, .4), a + .5, .10); X.add(whoosh(.3), a - .16, .10); t0 = a; t1 = st('s_words')[0]; tune(a + .1, t1 + .3, 78, .085, cg=.07)
a, b = st('s_flips'); [flip_(a + (b - a) / 3.6 * i + .02, .22) for i in range(3)]
a, b = st('s_words'); w0 = A('hook2', 22) - .05; dread(a, b + .2, .30, 29, .07, 1.2); [X.add(heart(), a + .3 + i * .84, .40) for i in range(5)]; X.add(whoosh(.5, False), w0 - .3, .14); [X.add(reverb(filt(white(.3), [1600, 4200], 'band') * adsr(.3, .05, .2), 1.2, .4, 5000, .7), w0 + .3 + i * .85, .05, (-.5, .5, -.2)[i]) for i in range(3)]; X.add(sweep(60, 240, .8) * adsr(.8, .7, .05), b - .55, .10)
a, b = st('s_title'); tt_ = S0('title') - .06; X.add(boom(2.0, 46), tt_, .72); X.add(whoosh(.3), tt_ - .24, .15); sting((36, 48, 55, 60, 63), tt_, 2.6, .16, 700, .04); ts = A('title', 6) - .04
for i in range(7): bell(W7[i], ts + i * .13 + .02, .085, -.6 + .2 * i); X.add(pop(420 + 50 * i), ts + i * .13, .05)
X.add(whoosh(.35), b - .42, .12, .5)
# ================ chapter cards ================
for k in range(1, 8):
    a, b = st(f'card{k}'); X.add(boom(2.1, 44 if k < 5 else 38), a + .02, .66); X.add(whoosh(.34), a - .26, .15); sting(((36, 48, 55, 60), (36, 48, 55, 58), (33, 45, 52, 57), (34, 46, 53, 58), (31, 43, 50, 55), (29, 41, 48, 53), (32, 44, 51, 56))[k - 1], a, 2.0, .20, 900, .03)
    if k > 1: bell(W7[k - 2], a + .57, .17, .7, 2.0); X.add(pop(700), a + .55, .12, .7)
    [X.add(pop(300 + 30 * i), a + .37 + i * .07, .07, -.4) for i in range(4)]
bell(W7[6], T7, .22, .5, 2.4); X.add(pop(700), T7, .14, .7)
# ================ night one ================
C1 = [(48, 55, 60, 64), (45, 52, 57, 60), (41, 53, 57, 60), (43, 50, 55, 59)]
a, b = st('s_drive'); X.add(motor(b - a + .1, 42, 47, .35) * adsr(b - a + .1, .1, .15), a, .15); arp(a, st('s_tracks')[0] + 1.2, C1, 104, .10, pluck); low(a, st('s_tracks')[0] + 1.2, (36, 33, 29, 31), 104, .16)
g_ = A('n1a', 9) + .43; X.add(whoosh(.4, False), g_ - .42, .16); X.add(clunk(150, 1.2), g_, .34); slam(g_, .5); dread(g_, st('s_nobars')[0], .22, 29, 0, .1)
a, b = st('s_nobars'); X.add(click(1100), a + .05, .15); [X.add(tone(440, .16, (1, .3)) * adsr(.16, .01, .05), A('n1b', 3) + i * .2, .055) for i in range(2)]; si = A('n1b', 5); X.add(pop(520), si, .16); X.add(tone(880, .12) * adsr(.12, .01, .08) + 0, si + .1, .05); win(si + .47)
a, b = st('s_radio'); X.add(static(.9), a, .11); X.add(static(.3), a + 1.1, .07); X.add(pop(400), A('n1b', 19) - .2, .2); X.add(boom(1, 60), A('n1b', 19) - .02, .30)
a, b = st('s_warm'); X.add(whoosh(.6), a + .1, .16); arp(a + .2, st('s_math')[0], C1, 84, .10, pluck); bed_(a + .2, st('s_math')[0], C1, 84, 4, .12); [X.add(crunch(.07), A('n1b', 26) + i * .26, .10, .3 - .15 * i) for i in range(4)]; [bell(m, A('n1b', 34) + i * .11, .05, -.3 + .2 * i) for i, m in enumerate((72, 76, 79, 84))]
a, b = st('s_math'); P4 = [A('n1c', 6) + .02, A('n1c', 7) - .02, A('n1c', 8) - .05, A('n1c', 9) - .08]; [(knock(t, .42, 280 + 34 * i), M.add(pluck(hz(W7[i]), .7), t, .18)) for i, t in enumerate(P4)]; t2 = A('n1c', 9) + .55; [X.add(buzz(), t2 + i * .09, .075, .3 + .2 * i) for i in range(3)]; slam(t2 + .16, .45); dread(t2, b, .24, 29, 0, .1)
a, b = st('s_shelf'); X.add(filt(white(.7), [250, 1600], 'band') * adsr(.7, .2, .3), a + .8, .12, .3); tune(a, S0('r1') - .3, 88, .085, cg=.08)
a, b = st('s_hearts'); flip_(a + .02); 
a, b = st('s_page1'); flip_(a + .2, .24); pencil_(S0('r1'), S1('r1'), .040); pencil_(S1('r1') + .1, S1('r1') + .45, .055); X.add(filt(white(.4), [1200, 4200], 'band') * adsr(.4, .05, .2), A('n1e', 5) - .06, .06); M.add(pad((130.8, 196, 246.9), S1('n1e') - S0('r1') + .3, .6, .6, 900), S0('r1'), .09); bell(67, A('n1e', 5), .07)
def pulse(t0, t1, roots, g=.26, bpm=120): low(t0, t1, roots, bpm, g, (1, 1, 1, 1, 1, 1, 1, 1)); beat(t0, t1, bpm, (1, 0, 0, 1, 0, 0, 1, 0), (0, 1) * 4, g=.8)
panels(A('q1', 3) - .1, A('q1', 8) - .1); ticks(S1('q1') + .05, S0('a1')); win(S0('a1')); lose(S0('a1')); pulse(st('s_q1')[0], S0('a1'), (36, 36, 32, 31))
a, b = st('s_door2'); thud(a + .56, .6, 66); X.add(creak(.45, 160, 220, 5), a + .06, .08, .3); [X.add(filt(white(.16), [500, 3500], 'band') * adsr(.16, .03, .08), A('a1', 6) + .15 + i * .2, .10, -.2 + .1 * i) for i in range(5)]; arp(a, st('s_fight')[0], C1, 100, .10, pluck); low(a, st('s_fight')[0], (36, 33, 29, 31), 100, .15); beat(a, st('s_fight')[0], 100, g=.6)
a, b = st('s_blanket'); cloth(a + .5, .26, .5); thud(a + .95, .2, 90)
a, b = st('s_fight'); k = A('n1f', 7) - .05; X.add(filt(white(k - a + .3), [2200, 7000], 'band') * adsr(k - a + .3, .8, .3), a, .06); dread(a, k, .16, 29, .05, .3); [X.add(clunk(700, .9), k + q, .20) for q in (0, .17)]; [(X.add(whoosh(.14), k + .2 + i * .24, .12, (-1) ** i * .5), thud(k + .27 + i * .24, .32, 84)) for i in range(6)]; X.add(whoosh(.7), k, .20); sting((48, 55, 60, 64, 67), k, 1.6, .2, 1800)
a, b = st('s_routine'); knock(a + 1.05, .30, 190); X.add(crackle(.8, 90), a + 1.1, .30); X.add(whoosh(.5), a + 1.1, .12); sw = A('n1g', 8); [X.add(filt(white(.7), [140, 700], 'band') * adsr(.7, .3, .3) * (.6 + .4 * np.sin(2 * np.pi * 26 * T(.7))), sw + .1 + i * .9, .16) for i in range(2)]; tune(a, st('s_cozy')[1] - .2, 80, .10, cg=.12)
# ================ night two ================
f0 = A('n2a', 4) - .06; [X.add(static(.09, 500), f0 + q, .16) for q in (0, .16, .30, .52)]; X.add(sweep(240, 36, 1.0) * adsr(1.0, .01, .5), A('n2a', 6), .20); slam(A('n2a', 6), .5)
a, b = st('s_fridge'); q = A('n2a', 10); X.add(filt(np.tanh(tone(60, q - a + .2, (1, .6, .4, .3)) * 1.6), 420) * adsr(q - a + .2, .05, .2), a, .13); X.add(clunk(90, .7), q + .12, .24); dread(b - .3, st('s_q2')[0], .12)
a, b = st('s_full'); X.add(whoosh(.24), a - .1, .12); X.add(click(700), a, .3); PZ = [(48, 55, 60, 63), (43, 50, 55, 58), (44, 51, 56, 60), (43, 50, 55, 59)]; arp(a, st('s_q2')[0], PZ, 116, .13, pluck, .5, 8, 0, (0, 2, 1, 3))
panels(A('q2', 4) - .1, A('q2', 11) - .1); ticks(S1('q2') + .05, st('s_opinion')[0] - .05); pulse(st('s_q2')[0], st('s_opinion')[0] - .05, (36, 39, 32, 31))
a, b = st('s_opinion'); X.add(whoosh(.22, False), a, .16); slam(a + .22, .75); X.add(filt(white(.5), [200, 1500], 'band') * decay(.5, .12), a + .22, .25)
a, b = st('s_page2'); flip_(a + .02, .24); pencil_(S0('r2a'), S1('r2a'), .040); arp(a + .3, b, [(48, 55, 60, 64), (43, 50, 55, 59)], 108, .085, pluck, .5, 8, 0, (0, 2, 1, 2)); low(a + .3, b, (36, 31), 108, .12, (1, 0, 0, 0)); bell(84, A('r2a', 15), .05)
a, b = st('s_turn'); flip_(a + .5, .30)
a, b = st('s_sausage'); pencil_(S0('r2b'), S1('r2b'), .040); [M.add(pluck(hz(m), .7), S1('r2b') + .15 + i * .24, .20) for i, m in enumerate((55, 54, 53))]; M.add(bass(hz(36), .6), S1('r2b') + .87, .3)
a, b = st('s_q2', 1); win(a + .05); lose(a + .05)
a, b = st('s_hours'); [X.add(tick(1500 if i % 2 else 1250), a + .5 + i * .42, .07, .3) for i in range(12)]; [(X.add(pop(380), t, .2, .3), X.add(sweep(300, 900, 1.0) * adsr(1.0, .1, .3), t + .05, .025, .3)) for t in (A('a2', 10) - .1, A('a2', 16) - .1)]; arp(a, st('s_thaw')[0], PZ, 96, .085, pluck, .5, 8, 0, (0, 2, 1, 2)); low(a, st('s_thaw')[0], (36, 31, 32, 31), 96, .13)
a, b = st('s_thaw'); [X.add(sweep(1500, 700, .07) * decay(.07, .02), a + .5 + i * .37, .10, (-1) ** i * .4) for i in range(8)]; tf = A('a2', 24); [X.add(crunch(.05), tf + i * .09, .16, .7 - .1 * i) for i in range(5)]; X.add(sweep(700, 1250, .10) * adsr(.10, .02, .05) + 0, tf + .42, .07, .3); X.add(whoosh(.16), tf + .55, .16); [M.add(pluck(hz(m), .4), tf + i * .11, .15) for i, m in enumerate((60, 63, 66, 69, 72))]
a, b = st('s_pan'); X.add(filt(white(b - a + .1), [2500, 9000], 'band') * adsr(b - a + .1, .1, .1) * (.7 + .3 * np.sin(2 * np.pi * 7 * T(b - a + .1))), a, .075); X.add(crackle(b - a, 70), a, .18); thud(A('n2d', 3), .36); thud(A('n2d', 6), .42); BO = [(48, 52, 55, 60), (43, 47, 50, 55)]; arp(a, S1('n2e') - .2, BO, 126, .10, pluck, .5, 8, 0, (0, 2, 1, 2)); low(a, st('s_belly')[1], (36, 31), 126, .2, (1, 0, 0, 0, 1, 0, 0, 0)); beat(a, st('s_belly')[1], 126, (1, 0, 0, 0), (0, 0, 1, 0), g=.7)
a, b = st('s_belly'); [X.add(crunch(.08), a + .15 + i * .19, .16, -.2) for i in range(8)]; X.add(sweep(150, 78, .35) * adsr(.35, .03, .15) * (.6 + .4 * np.sin(2 * np.pi * 21 * T(.35))), b - .5, .16)
a, b = st('s_foxwin'); X.add(sweep(900, 420, .9, 1.4) * adsr(.9, .08, .4), S1('n2e') - .15, .05); X.add(filt(white(.4), [900, 3500], 'band') * adsr(.4, .1, .25), a + .3, .05); M.add(pad([hz(m) for m in (48, 55, 63)], b - a, .4, .8, 900), a, .12)
# ================ night three ================
a, b = st('s_tap'); X.add(creak(.5, 420, 560, 7), A('n3a', 3), .09); cg = E.L['n3a'].words[8][2] - .02; [X.add(filt(white(.12), [200, 1800], 'band') * decay(.12, .05), cg + i * .13, .30) for i in range(3)]; X.add(motor(.5, 30, 22, .8), cg, .20); X.add(ice(1.6, 3200), A('n3a', 9) + .1, .13); M.add(pad([hz(m) for m in (45, 52, 59, 60)], b - a + .2, .8, .6, 800), a, .13)
a, b = st('s_surround'); ts = [A('n3b', 6) + q * .8 for q in (0, .35, .6, .85, 1.1, 1.3)]; [(X.add(pop(330 + 60 * i), t, .20, (-.6, .6, -.7, .7, -.2, .3)[i]), M.add(pluck(hz(W7[i] + 0), .6), t, .13)) for i, t in enumerate(ts)]; X.add(whoosh(1.2, False), a + .2, .08)
a, b = st('s_page3'); flip_(a + .02, .24); pencil_(S0('r3'), S1('r3'), .040); tune(a + .1, b, 72, .06, tr=-3, cg=.07)
a, b = st('s_core'); [X.add(tick(2600 + 200 * (i % 2)), a + .8 + i * .075, .035) for i in range(28)]; X.add(sweep(520, 160, b - a - .2) * adsr(b - a - .2, .1, .2), a + .1, .035); X.add(crunch(.14), a + .15, .16)
MI = [(45, 52, 57, 60), (41, 48, 53, 57), (48, 55, 60, 64), (43, 50, 55, 59)]; a = st('s_core')[0]; b = st('s_q3')[0]; arp(a, b, MI, 92, .085, pluck); low(a, b, (33, 29, 36, 31), 92, .15); bed_(a, b, MI, 92, 4, .10)
a, b = st('s_melt'); X.add(filt(white(b - a), [2000, 7000], 'band') * adsr(b - a, .3, .3), a, .05)
a, b = st('s_boil'); [X.add(sweep(r_, r_ * 1.9, .05) * decay(.05, .02), a + i * .07, .09, .7 * np.sin(i)) for i, r_ in enumerate(rng.uniform(220, 700, int((b - a) / .07)))]; kl = A('n3c', 20) - .15; [(X.add(pop(640 + 70 * i), kl + i * .10, .22, .6 * np.sin(i * 2)), X.add(sweep(1200, 500, .08) * decay(.08, .02), kl + i * .10, .06)) for i in range(7)]
a, b = st('s_q3'); [X.add(click(1700), S0('q3') + i * .11, .14) for i in range(9)]; ticks(S1('q3') + .12, S0('a3')); [X.add(tone(2090, .05, (1, .5)) * decay(.05, .02), S0('a3') + i * .045, .06) for i in range(10)]; win(S0('a3') + .05); pulse(a, S0('a3'), (33, 33, 29, 31), .22)
a, b = st('s_alt'); ln = A('a3', 13) - .15; X.add(whoosh(.9), A('a3', 9) - .1, .13); X.add(filt(white(.5), [1500, 5000], 'band') * adsr(.5, .05, .1), ln, .05); [X.add(pop(f), t, .2) for f, t in ((360, A('a3', 5) - .1), (480, ln + .15), (560, A('a3', 17) - .1))]; bell(76, A('a3', 17), .08); arp(a, st('s_sadcup')[0], MI, 92, .075, pluck); bed_(a, st('s_sadcup')[0], MI, 92, 4, .10)
a, b = st('s_sadcup'); knock(A('n3d', 8) + .1, .2, 1400); s_ = A('n3d', 11); [M.add(pluck(hz(m), .7), s_ + .05 + i * .22, .15) for i, m in enumerate((60, 59, 57))]; X.add(sweep(1300, 600, .08) * decay(.08, .03), s_ + .8, .10)
a, b = st('s_car'); dread(a, st('s_raddies')[0], .24, 33, 0, 1.0); X.add(whoosh(2.2), a + .4, .10); X.add(filt(white(1.4), [100, 700], 'band') * adsr(1.4, .5, .6), st('s_nowin')[0], .16); [X.add(crunch(.2), st('s_nowin')[0] + .2 + i * .3, .10) for i in range(4)]
a, b = st('s_raddies'); d9 = A('n3f', 7); X.add(static(d9 - a + .2, 160), a, .075); X.add(tone(620, .5, (1, .2)) * adsr(.5, .1, .2), a + .2, .012); X.add(sweep(420, 40, .9) * adsr(.9, .01, .3), d9 - .05, .14); X.add(clunk(120, .6), A('n3f', 9) + .3, .16); [X.add(static(.05), A('n3f', 9) + q, .10) for q in (.42, .71)]
a, b = st('s_alone'); tune(A('n3g', 9) - 1.7, b, 72, .11, cg=.10)
# ================ night four ================
a, b = st('s_read'); bed_(a, b, [(45, 52, 57, 60)], 80, 4, .12); [X.add(tick(1300), a + .2 + i * .5, .035, .5) for i in range(5)]
a, b = st('s_ahead'); hp = [A('n4b', 12) - .1 + i * .42 for i in range(4)]; [(X.add(pop(300 + 60 * i), t, .20, -.4 + .2 * i), M.add(mbox(hz(W7[i] + 12)), t + .02, .09)) for i, t in enumerate(hp)]; X.add(pop(700), hp[3] + .2, .2, .4); M.add(pad([hz(m) for m in (45, 52, 60, 63)], b - a, .3, .4, 900), a, .12)
a, b = st('s_page4'); flip_(a + .02, .24); pencil_(S0('r4'), S1('r4'), .040); X.add(reverb(creak(1.3, 70, 96, 12), 1.6, .5, 1600, .6), A('r4', 6) + .3, .10, .4)
a, b = st('s_creaks'); X.add(reverb(creak(1.0, 80, 120, 3), 1.4, .4, 2200, .5), a, .30); p = A('n4c', 1); X.add(snap(), p, .50); slam(p, .4); X.add(snap(), p + .24, .2, .5); [thud(A('n4c', 2) + .05 + i * .16, .26, 88) for i in range(9)]; dread(a, st('s_lookroof')[0], .28, 31, .04, .2)
a, b = st('s_bend'); X.add(reverb(creak(1.7, 55, 130, 9), 1.4, .4, 1800, .5), a + .1, .26); go = A('n4c', 17); slam(go - .1, .4); [X.add(step(), go + i * .15, .30, -.1 * i) for i in range(6)]
a, b = st('s_lookroof'); X.add(reverb(creak(1.2, 60, 84, 12), 1.6, .5, 1600, .6), a + 1.2, .10, .4); M.add(pad([hz(m) for m in (43, 50, 58)], b - a, .3, .3, 800), a, .14)
panels(S0('q4') - .05, A('q4', 5) - .1); ticks(S1('q4') + .05, S0('a4')); win(S0('a4')); lose(S0('a4')); pulse(st('s_q4')[0], S0('a4'), (34, 34, 30, 29))
a, b = st('s_tape'); [X.add(filt(white(.16), [1500, 7500], 'band') * adsr(.16, .02, .04), a + .15 + i * .24, .20) for i in range(5)]; G4 = [(50, 57, 62, 66), (43, 50, 55, 59), (45, 52, 57, 61)]; arp(a, S0('n4d'), G4, 112, .11, pluck); low(a, S0('n4d'), (38, 31, 33), 112, .17); beat(a, S0('n4d'), 112, g=.7)
a, b = st('s_rake'); [X.add(filt(white(.5), [500, 3600], 'band') * adsr(.5, .15, .2), a + .2 + i * 2.094, .16, -.2) for i in range(2)]; [X.add(crunch(.12), a + 1.0 + i * .21, .14, .1) for i in range(12)]
h = A('n4d', 4) - .1; X.add(filt(white(.8), [60, 900], 'band') * adsr(.8, .6, .05) * 1.5, h - .02, .40, .3); X.add(sweep(300, 60, .75) * adsr(.75, .3, .02), h, .12); X.add(boom(2.4, 40), h + .75, 1.0); X.add(filt(white(1.8), [100, 2600], 'band') * decay(1.8, .42), h + .75, .55); X.add(creak(.3, 300, 420, 5), h - .15, .1)
a, b = st('s_genius'); k = A('n4e', 5) - .1; [M.add(pluck(hz(m), .6), a + .3 + i * .23, .16) for i, m in enumerate((50, 54, 57, 62, 57, 54, 50))]; X.add(pop(420), k + .25, .24); X.add(ding(1046), k + .27, .08); fx_ = S1('n4e') - .3; X.add(crunch(.1), fx_, .2, .5); X.add(sweep(760, 1300, .1) * adsr(.1, .02, .05), fx_ + .3, .07, .5)
a, b = st('s_ash'); X.add(crackle(b - a, 26), a, .25); X.add(filt(white(1.4), [80, 420], 'band') * adsr(1.4, .4, .8), A('n4f', 3), .18); tune(a, b, 66, .07, tr=-3, cg=.08); knock(A('n4f', 5), .16, 150)
a, b = st('s_zero'); [bell(W7[i], A('n4f', 7) - .1 + i * .12, .13, -.5 + .2 * i) for i in range(4)]; [M.add(bass(hz(33 - i), .4), A('n4f', 10) - .1 + i * .12, .22) for i in range(3)]; slam(A('n4f', 13) - .1, .7); dread(A('n4f', 13) - .1, b, .26, 29, 0, .2)
# ================ night five ================
a, b = st('s_left'); [(X.add(clunk(230, .6), A('n5z', i) + .06, .24, p), thud(A('n5z', i) + .06, .3, 90)) for i, p in ((6, -.3), (10, .3))]; M.add(pad([hz(m) for m in (45, 52, 57)], b - a, .3, .4, 700), a, .12)
a, b = st('s_bob'); [M.add(pluck(hz(m), .5), a + .2 + i * .15, .18) for i, m in enumerate((48, 55, 54, 55))]; X.add(sweep(140, 300, .35) * adsr(.35, .02, .2) * (1 + .5 * np.sin(2 * np.pi * 18 * T(.35))), a + .58, .14); X.add(sweep(300, 180, .3) * adsr(.3, .02, .2) * (1 + .5 * np.sin(2 * np.pi * 14 * T(.3))), a + 1.35, .08)
a, b = st('s_wind'); w_ = A('n5a', 3) + .2; X.add(filt(white(1.6), [200, 1600], 'band') * adsr(1.6, .3, 1.2), w_ - 1.0, .16)
a, b = st('s_sky'); LY = [(48, 55, 64, 71), (45, 52, 60, 67), (41, 53, 60, 69), (43, 55, 62, 67)]; bed_(a + .1, S0('n5c') - .1, LY, 66, 4, .17, 1500); arp(A('n5a', 14) - .1, S0('n5c') - .1, LY, 66, .075, lambda f, d: mbox(f, 1.3), .5, 8, 1); [M.add(reverb(flute(hz(m), 1.9), 2, .6, 4500, .5), a + .8 + i * 1.9, .05) for i, m in enumerate((79, 76, 74))]
a, b = st('s_town'); X.add(pop(380), A('n5b', 3), .14, .4); [(X.add(pop(420 + 80 * i), A('n5b', 5 + i) - .06, .18, (-.5, 0, .5)[i]), bell((72, 76, 79)[i], A('n5b', 5 + i) - .05, .08)) for i in range(3)]; X.add(filt(white(.8), [500, 2500], 'band') * adsr(.8, .2, .4), A('n5b', 6), .03)
a, b = st('s_open5'); cloth(a + .2, .08); flip_(a + 1.5, .16); dread(a + .5, S0('n5e') - .2, .15, 31, 0, 2.0)
a, b = st('s_face5'); [X.add(heart(), A('n5d', 4) + .05 + i * .80, .42) for i in range(4)]
for i in range(3): t = A('n5e', i) - .05; X.add(boom(1.5, (46, 43, 38)[i]), t, .72); X.add(drum(70, .5), t, .42); X.add(filt(white(.3), [300, 2400], 'band') * decay(.3, .06), t, .25)
dread(S0('n5e'), st('s_blank')[0], .34, 29, 0, .1); X.add(whoosh(.2), A('n5f', 2) - .15, .13); X.add(boom(1.2, 44), A('n5f', 2) - .05, .4)
a, b = st('s_blank'); [flip_(a + (b - a) / 5.2 * i + .05, .22 - .02 * i) for i in range(5)]
a, b = st('s_q5'); X.add(boom(1.2, 44), a + .03, .4); X.add(boom(1.2, 40), A('q5', 3) - .1, .4); tm = S1('q5') + .10; te = S0('n5g') - .05; [X.add(tick((1700, 1700, 2100)[i]), tm + (te - tm) * i / 3, .30) for i in range(3)]; [X.add(heart(), a + .3 + i * .70, .46) for i in range(int((b - a) / .70))]; dread(a, b, .20, 29, .05, .4)
a, b = st('s_boots'); [X.add(filt(white(.14), [1500, 6000], 'band') * adsr(.14, .03, .05), a + .2 + i * .27, .14, (-1) ** i * .3) for i in range(5)]; X.add(creak(1.0, 150, 230, 4), A('n5g', 5) + .1, .16, -.2); [X.add(heart(), A('n5g', 5) + .3 + i * .78, .42) for i in range(5)]; dread(a, st('s_load')[0], .22, 31, .06, 1.5)
a, b = st('s_load'); M.add(pad([hz(m) for m in (24, 36, 37, 43)], st('s_shut')[0] - a, 1.0, .2, 380, .01), a, .34); M.add(pad([hz(m) for m in (72, 73, 78)], b - a, 2.5, .3, 2600, .006), a, .06); [X.add(ice(1.2, 900), a + 1.6 + i * 1.1, .07, .4 * (-1) ** i) for i in range(2)]
a, b = st('s_when'); X.add(sweep(90, 420, 2.2) * adsr(2.2, .3, .2), a + .1, .05); X.add(pop(500), A('a5', 19), .22)
a, b = st('s_shut'); thud(a + .52, .8, 58); X.add(clunk(260, .5), a + .78, .22); X.add(filt(white(1.0), [250, 1400], 'band') * adsr(1.0, .3, .6), a + 1.2, .05)
a, b = st('s_train'); d = S1('n5i') - S0('n5i') + .3; r0 = S0('n5i') + .8; X.add(filt(white(d), [26, 130], 'band') * adsr(d, d * .8, .1) * 2.6, r0, .55); X.add(tone(32, d, (1, .6, .3)) * adsr(d, d * .8, .1), r0, .30); [X.add(tone(rng.uniform(2600, 3600), .04) * decay(.04, .010), r0 + .9 + i * .052, .05 * min(1, i / 16), .4) for i in range(38)]
a, b = st('s_slide'); X.add(snap(), a + .22, .55, .2); X.add(boom(2.6, 34), a + .45, 1.0); d = b - a + 1.4; e = adsr(d, .9, 2.4); X.add(filt(white(d), [30, 260], 'band') * e * 2.2, a + .1, .85); X.add(filt(white(d), [200, 1500], 'band') * e * (.75 + .25 * np.sin(2 * np.pi * 3.1 * T(d))), a + .3, .62, -.15); X.add(filt(white(d), [1200, 5200], 'band') * adsr(d, 1.6, 2.6), a + .5, .20, .2); [X.add(snap(), a + 1.7 + i * .42, .34, (-.5, .4, -.2, .6, 0)[i]) for i in range(5)]; [X.add(boom(1.8, 36), a + 1.2 + i * .8, .5) for i in range(4)]
M.add(pad([hz(m) for m in (24, 25, 31, 36, 37)], 5.0, .3, 1.8, 520, .012), a, .40)
a, b = st('s_walk'); k = A('n5j', 6) - .1; X.add(filt(white(3.0), [80, 700], 'band') * decay(3.0, .9, .01), a - .1, .30); [(X.add(pop(330), k + .35 + i * .30, .12), X.add(buzz(), k + .75 + i * .30, .05, .4 - .25 * i)) for i in range(4)]; M.add(pad([hz(m) for m in (36, 43, 51)], st('s_floor')[0] - a, 1.0, 1.0, 600), a, .18)
a, b = st('s_heap'); X.add(buzz(), A('n5k', 13), .08); X.add(reverb(creak(1.0, 60, 74, 12), 1.6, .5, 1300, .6), a + .4, .08, .3)
a, b = st('s_floor'); tune(a + .1, b, 70, .075, tr=-3, cg=.09); [X.add(reverb(bird(f, i), .8, .2, 8000, .3), a + 2.8 + i * .7, .03, p) for i, (f, p) in enumerate(((3300, -.6), (2800, .5), (3500, .2)))]
# ================ night six ================
a, b = st('s_cold6'); X.add(sweep(700, 120, b - a - .3) * adsr(b - a - .3, .1, .2), a + .1, .035); [X.add(ice(1.0, 3000 + 500 * i), a + .4 + i * .8, .05, .5 * (-1) ** i) for i in range(4)]; M.add(pad([hz(m) for m in (69, 76, 81)], b - a + 1.5, 1.2, .8, 3200, .003), a, .06); dread(a, st('s_grill')[0], .20, 29, 0, 1.0)
a, b = st('s_empty'); X.add(clunk(180, .8), a + .1, .20); X.add(filt(white(.7), [300, 1600], 'band') * adsr(.7, .25, .4), a + .8, .06)
a, b = st('s_grill'); X.add(clunk(300, .6), A('q6', 4), .2); X.add(pop(330), A('q6', 5), .14, .4); arp(a, st('s_q6')[0], PZ, 104, .10, pluck, .5, 8, 0, (0, 2, 1, 3))
te = S0('a6'); panels(A('q6', 7) - .08, A('q6', 12) - .1); ticks(S1('q6') + .05, te); pulse(st('s_q6')[0], te, (36, 39, 32, 31)); lose(te, -.5); lose(te + .05, .5); slam(te + .05, .8)
a, b = st('s_co'); kl = A('a6', 14); X.add(pop(400), A('a6', 6), .14, -.4); X.add(pop(440), A('a6', 10), .14, -.4); X.add(filt(white(.3), [600, 3000], 'band') * adsr(.3, .1, .1), A('a6', 11), .07); X.add(filt(white(.3), [600, 3000], 'band') * adsr(.3, .1, .1), A('a6', 12), .07); dread(a, b, .15, 31, 0, 1.5); d = b - kl; M.add(pad([hz(m) for m in (58, 59, 64)], d, .3, .3, 1600, .02), kl, .11); [X.add(heart(), kl + .1 + i * .7, .32) for i in range(3)]
a, b = st('s_table'); no = A('n6b', 12) - .05; X.add(click(800), A('n6b', 9), .3); slam(no, .4); X.add(buzz(), no + .25, .09); X.add(filt(white(1.4), [250, 1600], 'band') * adsr(1.4, .5, .6), A('n6b', 14), .07); arp(a, b, PZ, 104, .085, pluck, .5, 8, 0, (0, 2, 1, 2)); low(a, b, (36, 31, 32, 31), 104, .14)
a, b = st('s_bunk'); X.add(click(800), a + .05, .3); [(X.add(pop(420 + 60 * i), A('n6b', q) - .04, .18, .4), bell((67, 71, 74)[i], A('n6b', q), .08, .3)) for i, q in enumerate((22, 24, 26))]; bed_(a, b, [(48, 55, 60, 64)], 84, 4, .13)
a, b = st('s_sorry'); go = S1('n6c') + .1; [X.add(filt(white(.17), [700, 4200], 'band') * adsr(.17, .03, .05) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 85 * T(.17)))), go + i * .196, .28 if i % 2 else .22) for i in range(int((b - go) / .196))]; [M.add(pluck(hz(m), .7), S0('n6c') + .1 + i * .3, .14) for i, m in enumerate((55, 51))]
a, b = st('s_drag'); FO = [(48, 55, 60, 64), (53, 57, 60, 65), (43, 50, 55, 59), (48, 55, 60, 64)]; arp(a, S1('n6d') + .2, FO, 100, .10, pluck); low(a, S1('n6d') + .2, (36, 41, 31, 36), 100, .15); beat(a, st('s_insul')[0], 100, g=.6); [X.add(filt(white(.34), [160, 1300], 'band') * adsr(.34, .08, .12), a + .2 + i * .46, .20, .3) for i in range(8)]
a, b = st('s_fortup'); up = A('n6c2', 12) + .3; cloth(up - .1, .30, .55); [thud(up + .3 + i * .12, .16, 100) for i in range(2)]; f3 = A('n6c2', 22) - .02; X.add(filt(white(.35), [1500, 6000], 'band') * adsr(.35, .02, .1), f3, .04); win(f3 + .25)
a, b = st('s_insul'); X.add(whoosh(.5), A('n6d', 8) - .25, .12); [bell(m, A('n6d', 8) + i * .11, .045, .4) for i, m in enumerate((84, 88, 91, 95))]; X.add(whoosh(.4, False), A('n6d', 14) - .2, .10); [X.add(pop(500 + 60 * (i % 2)), A('n6d', 14) + .2 + i * .42, .08, (-1) ** i * .5) for i in range(5)]; cloth(A('n6d', 19) - .05, .16, .5)
a, b = st('s_dig'); [X.add(crunch(.22), a + .15 + i * 1.047, .26, -.3) for i in range(3)]; [X.add(ding(1318), t, .06) for t in (A('n6d', 26) + .1, A('n6d', 28) + .2)]
a, b = st('s_drop'); td = A('n6e', 2) - .1; hit = td + .712; X.add(sweep(1100, 380, .68, 1.2) * adsr(.68, .05, .02), td, .05); X.add(filt(white(.5), [1800, 9000], 'band') * decay(.5, .06), hit, .55); [X.add(tone(f, .35) * decay(.35, .06), hit + i * .035, .10, .5 * (-1) ** i) for i, f in enumerate((2300, 3100, 2700, 3900, 3400))]; dread(a, st('s_layers')[0], .24, 29, .035, 1.0)
a, b = st('s_umbles'); [X.add(tick(2600 + 200 * (i % 2)), a + .1 + i * .075, .025) for i in range(24)]; [X.add(filt(white(.10), [1500, 6000], 'band') * adsr(.10, .02, .04), a + .3 + i * .22, .09) for i in range(8)]; tk = A('n6e', 14); [X.add(filt(np.tanh(tone(112 + 14 * np.sin(i * 1.7), .17, (1, .8, .6, .4, .3)) * 1.5), (420, 700, 520)[i % 3]) * adsr(.17, .04, .07), tk + i * .19, .10, .2) for i in range(7)]; slam(A('n6e', 19) - .15, .36)
a, b = st('s_throat'); [X.add(ice(1.1, 2600 + 600 * i), a + .1 + i * .55, .07, .5 * (-1) ** i) for i in range(4)]; X.add(growl(.7, 30, 26, .15), S1('n6f') - .1, .20)
a, b = st('s_layers'); cloth(a + .3, .24, .5); X.add(whoosh(.2), A('n6g', 2) - .15, .1); bell(72, A('n6g', 4), .08); X.add(filt(white(.35), [900, 3600], 'band') * adsr(.35, .1, .1), A('n6g', 5), .05); [X.add(step(), A('n6g', 6) + i * .35, .22) for i in range(3)]
# the dance: 120 beats a minute, on the same clock as his feet
a, b = st('s_dance'); q0 = np.ceil(a * 2) / 2; DA = [(57, 60, 64), (57, 60, 64), (55, 59, 62), (52, 56, 59)]; beat(q0, b, 120, (1, 0, 1, 0, 1, 0, 1, 0), (0, 1, 0, 1, 0, 1, 0, 1), (0, 0, 1, 0, 0, 0, 1, 0), 1.5); low(q0, b, (33, 33, 31, 28), 120, .34, (1, 1, 0, 1, 1, 0, 1, 1)); t = q0; i = 0
while t < b - .05: ch = DA[(i // 8) % 4]; [M.add(np.tanh(filt(tone(hz(m + 12), .16, (1, .7, .5, .4, .3)), 2400) * 1.2) * adsr(.16, .01, .07), t + .25, .060, .3) for m in ch] if i % 2 == 0 else None; t += .25 * (1 if True else 0) * 2 / 2; i += 1
for i, (m, l) in enumerate(((69, .5), (72, .5), (76, .5), (74, .25), (72, .25), (71, .5), (74, .5), (79, .5), (76, .5), (72, .5))): M.add(np.tanh(filt(tone(hz(m), .4, (1, .8, .6, .5, .4)), 2800) * 1.1) * adsr(.4, .02, .15), q0 + sum(x[1] for x in ((69, .5), (72, .5), (76, .5), (74, .25), (72, .25), (71, .5), (74, .5), (79, .5), (76, .5), (72, .5))[:i]), .085, -.2)
slam(A('n6g', 12) - .05, .34); slam(A('n6g', 13) - .05, .34); [X.add(step(), q0 + i * .5, .20) for i in range(int((b - q0) * 2))]
a, b = st('s_dawn6'); bed_(a, b, [(48, 55, 60, 64, 67), (41, 53, 57, 60, 65)], 84, 4, .26, 1900); [M.add(pluck(hz(m), 1.2, 4200), a + .3 + i * .15, .10, .5 * np.sin(i)) for i, m in enumerate((60, 64, 67, 72, 76, 79))]; X.add(boom(1.2, 56), A('n6h', 6) - .1, .4)
# ================ night seven ================
a, b = st('s_slat'); knock(A('n7a', 9), .30, 170); X.add(crackle(1.2, 80), A('n7a', 9), .30); X.add(whoosh(.8), A('n7a', 9) + .05, .12); bed_(a, b, [(45, 52, 57, 60)], 72, 4, .13)
a, b = st('s_pb'); [(X.add(filt(white(.16), [150, 900], 'band') * decay(.16, .05), t + .13, .5), thud(t + .13, .3, 74)) for t in (A('n7a', 14) - .1, A('n7a', 17) - .1)]; X.add(pop(620), S1('n7a') - .05, .2); [M.add(pluck(hz(m), .5), a + .25 + i * .28, .14) for i, m in enumerate((48, 52, 55, 52, 48, 52, 55, 60))]
a, b = st('s_look7'); X.add(reverb(creak(1.0, 90, 70, 4), 1.4, .4, 1800, .5), a + .6, .08, -.4); X.add(reverb(creak(.8, 70, 96, 6), 1.4, .4, 1800, .5), a + 1.9, .06, .4); z = A('n7b', 6); M.add(pad([hz(m) for m in (45, 52, 57, 64)], b - a, 1.0, .5, 900), a, .13); bell(67, z, .06)
a, b = st('s_q7'); panels(S0('q7') - .05, A('q7', 4) - .1); tm = S1('q7') + .10; te = S0('n7c') - .35; [X.add(tick((1500, 1500, 1800)[i]), tm + (te - tm) * i / 3, .22) for i in range(3)]; [X.add(heart(), tm + .15 + i * .74, .36) for i in range(3)]; dread(a, te, .18, 29, 0, .6); X.add(sweep(500, 260, .5) * adsr(.5, .02, .3), te, .05)
a, b = st('s_hold'); X.add(filt(white(b - a + .6), [70, 900], 'band') * adsr(b - a + .6, .2, .5) * (.7 + .3 * np.sin(2 * np.pi * 6 * T(b - a + .6))), a, .28)
a, b = st('s_R'); tune(a + .1, S0('n7d') + .2, 80, .15, cg=.16); pencil_(a + .3, b - .3, .030)
a, b = st('s_back'); knock(a + .55, .26, 210); tune(a + .4, st('s_wait7')[0] + 1.0, 80, .09, start=5, cg=.11)
a, b = st('s_coats'); ks = [A('n7d', 6) - .05 + i * .42 for i in range(4)]; [(cloth(t, .26, .3, (-.3, .3, -.2, .2)[i]), X.add(sweep(300 + 60 * i, 520 + 70 * i, .12) * adsr(.12, .02, .06), t + .05, .05), M.add(pluck(hz((48, 52, 55, 60)[i]), .4), t, .16)) for i, t in enumerate(ks)]; X.add(creak(.5, 700, 900, 5), ks[3] + .7, .04)
a, b = st('s_wait7'); t0 = A('n7e', 8) - .25; M.add(pad([hz(m) for m in (36, 48, 55, 60)], t0 - a + .3, .8, .3, 600), a, .11); [X.add(tick(1100), a + .4 + i * .62, .04) for i in range(4)]
M.add(pad([hz(m) for m in (36, 48, 55, 64, 67, 72)], T7 - t0 + .1, T7 - t0 - .2, .1, 2200), t0, .30); M.add(pad([hz(m) for m in (43, 55, 59, 62, 67, 71)], b - T7 + .6, .05, 1.2, 2300), T7, .34); X.add(boom(1.5, 56), T7, .42); [M.add(pluck(hz(m), 1.3, 4400), T7 + .1 + i * .10, .10, .5 * np.sin(i)) for i, m in enumerate((59, 62, 67, 71, 74, 79))]; [X.add(reverb(bird(f, i), .8, .2, 8000, .3), t0 + .9 + i * .55, .04, p) for i, (f, p) in enumerate(((3300, -.6), (2700, .5), (3900, .7), (3100, -.4), (2800, .3)))]
# ================ the morning ================
a, b = st('s_nobody'); M.add(pad([hz(m) for m in (43, 50, 55)], 1.6, .05, 1.2, 700), a, .10); X.add(reverb(bird(2900, 3), 1.6, .5, 6000, .8), a + 2.4, .025, -.5)
a, b = st('s_eight'); [X.add(reverb(tick(1000), 1.0, .3, 3000, .5), a + .1 + i * .5, .10) for i in range(7)]; X.add(crunch(.1), A('n8a', 3), .14, -.5); X.add(crunch(.1), A('n8a', 3) + .18, .12, -.45); M.add(pad([hz(m) for m in (45, 52)], b - a, .5, .6, 600), a, .08)
a, b = st('s_upsnow'); br = st('s_break')[0]; d = br - a + 2.6; X.add(motor(d, 30, 44, .7) * np.clip(T(d) / (d - 1.6), .03, 1) ** 2 * np.clip((d - T(d)) / .7, 0, 1), a + .1, .30, -.1); X.add(filt(white(d), [500, 3800], 'band') * np.clip(T(d) / (d - 1.6), .02, 1) ** 2 * np.clip((d - T(d)) / .7, 0, 1), a + .1, .22, -.2)
RI = [(48, 55, 60, 64), (43, 55, 59, 62), (45, 52, 60, 64), (41, 53, 57, 60)]; M.add(pad([hz(m) for m in (43, 50, 55, 59, 62)], br - A('n8b', 4) + .2, br - A('n8b', 4) - .2, .2, 1500), A('n8b', 4), .24)
slam(br + .1, .55); X.add(boom(2.0, 44), br + .1, .42); c0 = st('s_climb')[0]; bed_(br + .1, c0 + .2, [(48, 55, 60, 64, 72)], 100, 8, .34, 2300); arp(br + .1, c0 + .2, RI, 132, .16, pluck, .5, 8, 0, (0, 1, 2, 3, 2, 1, 2, 3)); beat(br + .1, c0 + .2, 132, (1, 0, 0, 1, 0, 0, 1, 0), (0, 1) * 4, (0, 0, 1, 0, 0, 0, 1, 0), 1.4); low(br + .1, c0 + .2, (36, 31, 33, 29), 132, .32); [bell(72 + q, br + .15 + .08 * i, .10, .3 * (-1) ** i) for i, q in enumerate((0, 4, 7, 12))]; [X.add(crunch(.2), br + .1 + i * .17, .26, .6 * np.sin(i)) for i in range(14)]
a, b = st('s_climb'); X.add(motor(1.4, 40, 20, .6) * adsr(1.4, .05, 1.0), a, .16, -.4); [X.add(clunk(420, .3), a + .15 + i * .3, .10, -.2) for i in range(2)]; thud(a + .85, .4, 70); X.add(crunch(.16), a + .85, .3)
a, b = st('s_looks'); [X.add(crunch(.12), a + .1 + i * .4, .14, -.2) for i in range(3)]; bed_(a, S0('r8a') - .1, [(41, 53, 57, 60)], 72, 8, .12)
a, b = st('s_voice'); k = A('n8d', 4) - .15; tune(a - .1, st('s_sister')[0] + .2, 84, .15, cg=.16); [X.add(whoosh(.2), k + i * .16, .05, (-1) ** i * .6) for i in range(6)]
a, b = st('s_sister'); [X.add(buzz(), a + .15 + i * .28, .06, .4) for i in range(2)]; [X.add(tick(1800), a + .35 + i * .06, .05, .4) for i in range(26)]; arp(a + .2, st('s_hand')[0], BO, 104, .09, pluck, .5, 8, 0, (0, 2, 1, 2)); low(a + .2, st('s_hand')[0], (36, 31), 104, .14, (1, 0, 0, 0))
a, b = st('s_one'); X.add(pop(420), A('n8d2', 1), .18, .5); X.add(motor(b - a, 34, 40, .7) * adsr(b - a, .2, .3), a, .10); X.add(filt(white(b - a), [600, 3600], 'band') * adsr(b - a, .2, .3), a, .045)
a, b = st('s_hand'); cloth(a + .5, .12); flip_(A('n8e', 6) + .3, .24); M.add(pad([hz(m) for m in (45, 52, 60, 64)], S0('r8b') - a, .8, .6, 900), a, .14); fl = A('n8e', 22) - .2; [X.add(boom(1.2, 44), t, .26) for t in (fl, fl + .3)]; bell(64, A('n8e', 23) + .1, .06)
a, b = st('s_mile'); [X.add(filt(crunch(.14), 1100), a + .2 + i * .52, .05, .3 - .1 * i) for i in range(7)]; X.add(filt(white(b - a), [120, 500], 'band') * adsr(b - a, 1.5, .4), a, .08); dread(a, b, .12, 33, 0, .8)
a, b = st('s_lefthand'); pencil_(A('r8c', 1), b - .4, .085); M.add(pad([hz(m) for m in (45, 52, 57, 60)], b - a, .4, .5, 900), a, .12)
a, b = st('s_same'); hd = A('n8f', 4) - .1; X.add(whoosh(.25), A('n8f', 2) - .2, .12); X.add(pop(400), A('n8f', 2), .16); tune(A('n8f', 0) - .05, st('s_fall')[0], 84, .13, start=0, cg=.18); [bell(m, hd + i * .12, .08, .2) for i, m in enumerate((72, 76, 79, 84))]; X.add(boom(1.4, 54), hd, .34)
fl_ = lambda f, d: reverb(flute(f, d), 1.8, .5, 4500, .45)
a, b = st('s_fall'); X.add(motor(1.6, 34, 26, .5) * adsr(1.6, .1, .5), a, .18, -.4); s6 = A('n8g', 6) - .1; [knock(s6 + i * .42, .28, 230 + 20 * i) for i in range(4)]; tune(a, st('s_help')[0], 88, .075, fl_, 4, 0, True, .16); arp(a, st('s_help')[0], TCH[4:], 88, .075, pluck, .5, 8, 1, (0, 1, 2, 1))
a, b = st('s_truck'); X.add(creak(.8, 200, 150, 7), a + .3, .12); slam(a + .25, .3)
a, b = st('s_help'); T_ = [A('n8h', i) - .06 for i in range(7)]; [(knock(t + .20, .34, 240 + 26 * i), M.add(pluck(hz(W7[i]), 1.0, 3200), t + .20, .20), bell(W7[i], t + .20, .07)) for i, t in enumerate(T_)]; bed_(a, T_[0], [(43, 50, 55, 59)], 88, 8, .12); M.add(pad([hz(m) for m in (43, 55, 62, 65)], T_[6] - T_[0], 1.6, .1, 1500), T_[0], .16); yes = T_[6] + .42
M.add(pad([hz(m) for m in (36, 48, 55, 60, 64, 72)], b - yes + .4, .04, .9, 2400), yes, .36); bell(72, yes, .20, 0, 2.4); X.add(boom(1.4, 54), yes, .42); [M.add(pluck(hz(m), 1.2, 4400), yes + i * .07, .11, .5 * np.sin(i)) for i, m in enumerate((60, 64, 67, 72, 76, 79))]; X.add(sweep(760, 1300, .1) * adsr(.1, .02, .05), b - .8, .06, .5)
a, b = st('s_notes'); pencil_(A('n8i', 17), A('n8i', 22) + .4, .030); pencil_(A('n8i', 25), S1('n8i'), .030); tune(a + .1, b + .2, 84, .07, cg=.12); X.add(pop(500), S1('n8i') + .15, .14)
a, b = st('s_end'); e0 = A('end', 0) - .05; [bell(W7[i], e0 + i * .16, .07, -.6 + .2 * i, 2.0) for i in range(7)]; bell(72, e0 + 7 * .16 + .12, .11, 0, 2.6); q = A('end', 4) - .15; X.add(boom(1.4, 54), q, .38); X.add(whoosh(.3), q - .2, .12)
tune(e0 + 1.0, TOT - .2, 92, .10, fl_, 0, 0, True, .20); arp(e0 + 1.0, TOT - 1.0, TCH, 92, .10, pluck, .5, 8, 1, (0, 1, 2, 1, 2, 1, 2, 1)); low(e0 + 1.0, TOT - 1.2, (36, 33, 29, 31, 36, 29, 31, 36), 92, .20, (1, 0, 0, 1, 0, 0, 1, 0)); beat(S1('end') + .3, TOT - 1.2, 92, (1, 0, 0, 1, 0, 0, 1, 0), (0, 1) * 4, (0, 0, 1, 0, 0, 0, 1, 0), 1.0)
[X.add(reverb(bird(f, i), .8, .2, 8000, .3), a + .6 + i * 1.7, .035, p) for i, (f, p) in enumerate(((3300, -.6), (2700, .5), (3900, .7), (3100, -.4), (2800, .3), (3500, -.2)))]
# fade the very end
k = int(1.0 * SR); r_ = np.linspace(1, 0, k)[:, None].astype(np.float32); [m.b.__setitem__(slice(n - k, n), m.b[n - k:n] * r_) for m in (M, X, B)]
mixdown_long(E, 'L1', V, M, X, B)
