from audio_freeze import *
from sound_greg import *
from sound_booth import mouthwhistle
from sound_band import glock
from sound_river import marimba
import gg14 as E
# GG14. Money music: a slow heavy swagger in C minor for tuba, low reeds, finger snaps and a ticking clock that is always there and gets bigger with every watch (a wrist watch, a mantel clock, a church). A light surf guitar for the ex. Harp for the gold. In the restaurant the same tune on vibes, dead at the forty dollar watch, which only beeps twice. The diamond watch gets a fanfare; the silent last picture has the restaurant tune and two beeps.
ep = 'gg14'; EFFECT.update(narrator=tight, deep=deep); GAIN.update(narrator=1.0, deep=1.12); TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); L = E.L; w = E.w
def bleep():
    """The word is not in the sound at all: a tone stands in its place."""
    o = L['small']; x, sr = sf.read(f'audio/{ep}/small.wav'); a, b = [(p - o.t0, q - o.t0) for z, p, q in o.words if 'BEEP' in z.upper()][0]; i, j = int((a - .015) * sr), int((b + .015) * sr); t = np.arange(j - i) / sr; y = .42 * np.sin(2 * np.pi * 1000 * t); f = int(.006 * sr); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); x[i:j] = y; sf.write(f'audio/{ep}/small_b.wav', x, sr); o.wav = f'audio/{ep}/small_b.wav'
bleep(); put_voices(E, V); at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; s = lambda n: at[n][0]
ME = (0, None, None, 0, 3, None, 5, None, 6, None, 5, None, 3, None, 0, None, None, None, 0, None, 3, None, 5, None, 7, None, None, 6, 5, None, 3, None); BS = (0, None, 7, None, 0, None, 6, 5); R = 261.6
def swag(a, b, k=0, z=.138, g=1.0, lead='reed', big=0, up=0):
    t = a; F = lambda n: R * 2 ** ((n + up) / 12)
    while t < b - .04:
        j = k % 32; m = ME[j]; q = t + (.026 if j % 2 else 0)
        if m is not None: M.add(vibes(F(m + 12), .6), q, .16 * g, .2) if lead == 'vibes' else (M.add(twangy(F(m), .5, wet=.2), q, .20 * g, .2) if lead == 'surf' else (M.add(reed(F(m - 12), .20), q, .20 * g, .15), M.add(marimba(F(m), .3), q, .10 * g, -.25)))
        n = BS[j // 2 % 8] if j % 2 == 0 else None
        if n is not None: M.add(upright(F(n - 24), .3), t, .44 * g); big and M.add(tuba(F(n - 24), .28), t, .22 * g * big)
        if j % 8 == 4: M.add(snap(), t, .16 * g, -.3); big and M.add(clap(), t, .10 * g, .3)
        j % 4 == 0 and big > 1 and M.add(drum(50, .3), t, .34 * g); j % 2 == 0 and M.add(brush(.03), t, .05 * g, .35); t += z; k += 1
    return k
def ticks(a, b, f=2100, g=.10, z=.276): [X.add(tick(f - 300 * (i % 2)), a + z * i, g) for i in range(int((b - a) / z))]
def tock(a, b, g=.20): [X.add(clunk(170 - 30 * (i % 2), .2), a + .55 * i, g) for i in range(int((b - a) / .55) + 1)]
def cash(t, g=.11): X.add(kaching(), t, g)
k = swag(.02, s('s_buy') - .02, 0, .138, .8); k = swag(s('s_buy'), s('s_ex') - .02, 0, .138, 1.0, big=1); swag(s('s_ex'), s('s_62') - .02, 0, .120, 1.0, 'surf', up=3); k = swag(s('s_62'), s('s_rip') - .03, 0, .150, 1.1, big=2, up=-2); k = swag(s('s_ext'), s('s_fit') - .02, 0, .138, .95, big=1); k = swag(s('s_fit'), L['fit'].t1 - .16, k, .138, .8); k = swag(s('s_tail'), s('s_din') - .02, 0, .112, 1.0); swag(s('s_din'), s('s_guy') - .02, 0, .150, 1.0, 'vibes', big=1); swag(s('s_180') + .3, s('s_end') - .02, 0, .138, 1.1, big=2, up=2); k = swag(s('s_end'), s('s_last') - .02, 0, .150, .8, big=1, up=2); swag(s('s_last'), TOT, 0, .138, 1.0, 'vibes')
X.add(squeaky(.10, 1500), .06, .08); [X.add(small_, t_, g_, .5) for small_, t_, g_ in ((squeaky(.06, 1900), 1.05, .08), (squeaky(.06, 2100), 1.18, .08), (squeaky(.06, 1950), 1.31, .08))]
cash(s('s_buy') + .16); X.add(shimmer((1047, 1319, 1568, 2093)), s('s_buy') + .1, .06); ticks(s('s_dist'), s('s_ex'), 2300, .10); [X.add(whoosh(.2), s('s_dist') + .1 + .75 * i, .10, (-.5, .5)[i % 2]) for i in range(2)]; X.add(gasp(.35), L['dist'].t1 - .1, .10)
X.add(shimmer((1319, 1760, 2093, 2637)), L['ex'].t1 - .12, .09); X.add(ping(2600, .7), L['ex'].t1 - .05, .06); X.add(orch_hit(98, .4), s('s_ex2') - .02, .16); cash(s('s_ex2') + .26); ticks(s('s_ex2') + .6, s('s_62'), 1500, .11)
q = s('s_62'); B.add(motor(.95, 40, 34, .7), q, .20); [X.add(scanbeep(1100, .12), q + .08 + .26 * i, .05, .4) for i in range(4)]; X.add(clunk(120, .5), q + .82, .30); cash(q + .26)
q = s('s_drag'); X.add(slide_whistle(700, 160, .24), q + .02, .09); X.add(boom(.8, 42), q + .30, .55); X.add(clank(180, .8), q + .30, .34); X.add(crunch(.3), q + .32, .20); [X.add(tick(900), q + .5 + .2 * i, .05) for i in range(3)]
q, e = at['s_rip']; X.add(tape_zip(.45), q + .10, .34); X.add(tape_zip(.35), q + .55, .24); X.add(tear(.4) if 'tear' in globals() else crackle_ice(.4), q + .12, .16); [X.add(pluck(1400 - 60 * i, .08), q + .15 + .07 * i, .07) for i in range(9)]; X.add(scream(at['s_ouch'][1] - s('s_ouch') - .06, 600, 950), s('s_ouch') + .02, .50)
q = s('s_ext'); cash(q + .26); [X.add(glock(1047 * 2 ** (n / 12), .7), q + .30 + (E.L['ext'].t1 - q) * .6 / 8 * i, .09, -.3) or X.add(clank(520 + 40 * i, .25), q + .30 + (E.L['ext'].t1 - q) * .6 / 8 * i, .13, -.3) for i, n in enumerate((0, 2, 3, 5, 7, 8, 10, 12))]
q = s('s_fit'); f = L['fit'].t1 - .15; [X.add(creak(.35, 200 + 50 * i, 300 + 60 * i, i + 1), q + .15 + .5 * i, .12) for i in range(int((f - q) / .5))]; X.add(tape_zip(.2), f - .02, .30); X.add(pop(300), f, .40); X.add(boom(.3, 70), f, .22); [X.add(ping(1900 + 150 * i, .15), f + .14 + .09 * i, .06, (-.6, .6)[i % 2]) for i in range(4)]
q, e = at['s_tail']; [(X.add(tick(3000), q + .05 + .175 * i, .16), X.add(crinkle(.08), q + .06 + .175 * i, .09)) for i in range(int((e - q) / .175))]; [X.add(whoosh(.15), q + .2 + .4 * i, .12, (-.6, .6)[i % 2]) for i in range(int((e - q) / .4))]; cash(s('s_rack') + .24); X.add(chatter(9, .07), s('s_rack') + .5, .08); B.add(filt(white(s('s_din') - s('s_rack')), [300, 1400], 'band'), s('s_rack'), .03)
q, e = at['s_din']; B.add(crowd(s('s_180') - q, 5), q, .035); [(X.add(clunk(110, .4), q + .15 + .52 * i, .30), X.add(boom(.25, 56), q + .15 + .52 * i, .16)) for i in range(int((e - q) / .52))]; X.add(dishes(.4, 6), q + 1.2, .06); X.add(gasp(.4), q + .8, .10)
q = s('s_guy'); X.add(ding(1568), q, .06); [X.add(scanbeep(3100, .06), L['guy'].t1 - .30 + .14 * i, .12) for i in (0, 1)]; [M.add(string(f_, .8, .5), s('s_sad') + .05 + .20 * i, .20) for i, f_ in enumerate((311.1, 293.7, 261.6))]; X.add(whine(.5, 420), s('s_sad') + .05, .05)
q = s('s_180'); X.add(boom(1.2, 40), q + .30, .50); X.add(orch_hit(130.8, .7), q + .28, .22); X.add(bell(130.8, 2.6), q + .32, .22); cash(q + .66, .12); X.add(shimmer((1047, 1319, 1568, 2093, 2637)), q + .5, .11); X.add(shimmer((1175, 1480, 1760, 2349)), q + 1.6, .07); tock(q + .9, s('s_last'), .15)
q = s('s_end'); X.add(footsteps(.4, 5, 2), q, .16); X.add(whoosh(.14), q + .55, .20); X.add(thump(70), q + .70, .30); X.add(squeaky(.10, 900), q + .80, .08)
q = s('s_last'); B.add(crowd(TOT - q, 5), q, .035); [X.add(scanbeep(3100, .06), q + .12 + .14 * i, .12) for i in (0, 1)]; X.add(squeaky(.14, 700), q + .50, .11); X.add(rub(.35, 700, 3000), q + .52, .10); X.add(whine(.7, 460), q + .85, .09); X.add(ding(1319), q + 1.35, .06)
M.b *= .85; clear_words(E, V, M, X, B, most=13.0, more={q: 11 for q in L}); shot_levels(E, V, M, X, B); mixdown(E, ep, V, M, X, B)
