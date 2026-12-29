"""Sound for Evan's "Good thinking, genius" stories (gg_genius.py). audio_gg132.py and so on: c = Sound('gg132'), c.play(...) for the tune, c.x(...) for effects, c.done(). Every story has its own tune, voice and beat."""
from audio_freeze import *
from sound_greg import *
from sound_band import glock
from sound_river import marimba
import importlib
VO = dict(reed=lambda f, d: reed(f, max(.12, d * 1.1)), surf=lambda f, d: twangy(f, .6, wet=.18), steel=lambda f, d: steelpan(f, .7), uke=lambda f, d: uke(f, .5), vibes=lambda f, d: vibes(f, .7), epiano=lambda f, d: epiano(f, .4), mbox=lambda f, d: mbox(f * 2, .9), flute=lambda f, d: flute(f * 2, d * 1.6), pluck=lambda f, d: pluck(f, .22, 3200), marimba=lambda f, d: marimba(f, .35), glock=lambda f, d: glock(f * 2, .6), string=lambda f, d: string(f, .7, .7), synth=lambda f, d: np.tanh(filt(tone(f, max(.1, d * .9), (1, .6, .5, .35, .3, .2)), 2600) * 1.6) * adsr(max(.1, d * .9), .004, .05))
class Sound:
    def __init__(c, ep, tail=()):
        c.ep = ep; c.E = E = importlib.import_module(ep); EFFECT.update(narrator=tight, deep=deep); GAIN.update(narrator=1.0, deep=1.12); c.TOT = T_ = E.TOTAL; c.V, c.M, c.X, c.B = Mix(T_), Mix(T_), Mix(T_), Mix(T_); c.L, c.w = E.L, E.w; put_voices(E, c.V); c.at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}
    def s(c, n): return c.at[n][0]
    def e(c, n): return c.at[n][1]
    def x(c, y, t, g=.1, p=0.0): t = max(0, t); t < c.TOT - .02 and c.X.add(y, t, g, p)
    def bed(c, y, t, g): c.B.add(y, max(0, t), g)
    def play(c, a, b, mel, bas, z=.14, root=220.0, v='reed', beat='snap', g=1.0, k=0, up=0, v2=None, swing=.02, low=2.0):
        """mel: 32 steps (None is a rest), bas: 8 steps, one per quarter. beat: snap, rock, four, brush, half, none."""
        t = a; F = lambda n: root * 2 ** ((n + up) / 12); N = len(mel)
        while t < b - .04:
            j = k % N; m = mel[j]; q = t + (swing if j % 2 else 0)
            if m is not None: c.M.add(VO[v](F(m), z), q, .17 * g, .18); v2 and c.M.add(VO[v2](F(m + 12), z), q, .07 * g, -.25)
            n = bas[(k // 4) % len(bas)] if j % 4 == 0 else (bas[(k // 4) % len(bas)] + 7 if j % 4 == 3 and beat in ('rock', 'four') else None)
            if n is not None: c.M.add(upright(F(n) / low / (2 if F(n) / low > 120 else 1), .30), t, .46 * g)
            if beat in ('snap', 'brush') and j % 8 == 4: c.M.add(snap(), t, .15 * g, -.3); beat == 'snap' and c.M.add(clap(), t, .08 * g, .3)
            if beat in ('rock', 'half') and j % (8 if beat == 'rock' else 16) == (4 if beat == 'rock' else 8): c.M.add(clap(), t, .18 * g, .1); c.M.add(filt(white(.12), 1800, 'high') * decay(.12, .035), t, .10 * g)
            if (beat == 'rock' and j % 8 in (0, 3)) or (beat == 'four' and j % 4 == 0) or (beat == 'half' and j % 16 in (0, 6)): c.M.add(drum(52, .24), t, .40 * g)
            if beat == 'four' and j % 8 == 4: c.M.add(clap(), t, .14 * g, .1)
            if beat != 'none' and j % 2 == 0: c.M.add(brush(.03), t, .055 * g, .35)
            if beat == 'four' and j % 4 == 2: c.M.add(shaker(.07), t, .11 * g, .4)
            t += z; k += 1
        return k
    def cash(c, t, g=.11): c.x(kaching(), t, g)
    def steps(c, a, b, gap=.3, g=.2, f=150): [c.x(clunk(f + 25 * (i % 2), .25), a + gap * i, g, (-.2, .2)[i % 2]) for i in range(max(1, int((b - a) / gap)))]
    def sad(c, t, r=311.1, g=.2): [c.M.add(string(r * 2 ** (-n / 12), .9, .5), t + .22 * i, g) for i, n in enumerate((0, 1, 2, 3))]
    def done(c, most=13.0, want=11, **k):
        c.M.b *= .85; [c.x(boom(.45, 44), o.t0 - .14, .13) for o in c.L.values() if o.who == 'deep']; clear_words(c.E, c.V, c.M, c.X, c.B, most=most, more={**{q: want for q in c.L}, **k}); shot_levels(c.E, c.V, c.M, c.X, c.B); mixdown(c.E, c.ep, c.V, c.M, c.X, c.B)
