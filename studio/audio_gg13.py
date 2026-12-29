from audio_freeze import *
from sound_greg import *
from sound_fjord import snoretrio
from sound_tide import suck
from sound_rollbed import quakerumble
import gg13 as E
# GG13. The breaking-news theme in D minor: strings that saw in eighths, a low drum, a horn call. It cannot stay awake either: with everybody who goes down it gets slower and lower, until it is hardly a pulse. No sound at all while the anchor fights his yawn.
# The planet snores to a music box, and the bus at 3 AM has only breathing in it. When the yawn comes back, so does the theme, at full speed.
ep = 'gg13'; TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); L = E.L; w = E.w
def news(x): y = x + .35 * filt(x, 2200, 'high'); return np.tanh(y / (np.abs(y).max() + 1e-6) * 2.0)
EFFECT.update(anchor=news, carol=tight, prof=lambda x: x, greg=lambda x: x); GAIN.update(anchor=1.05, carol=1.06, prof=1.06, greg=1.05); put_voices(E, V); at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; s = lambda n: at[n][0]
SAW = (0, 0, 3, 0, 7, 0, 3, 0, 0, 0, 3, 0, 8, 0, 7, 3, -2, -2, 2, -2, 5, -2, 2, -2, 0, 0, 3, 0, 7, 8, 7, 3); LOW = (0, 0, 8, 8, -2, -2, 0, 0); R = 293.7
def theme(a, b, k=0, z=.105, g=1.0, low=0, droop=0.0):
    """droop: the pitch sinks and the beat gets longer while it plays."""
    t = a
    while t < b - .04:
        u = (t - a) / max(.1, b - a); f = 2 ** ((low - droop * u * 3) / 12); j = k % 32; n = SAW[j]; e = z * (1 + droop * u * .6)
        M.add(string(R * f * 2 ** (n / 12), .16, .9), t, .17 * g, -.25); M.add(string(R * f * 2 ** ((n + 12) / 12), .12, .8), t, .06 * g, .3)
        if j % 8 == 0: M.add(drum(58, .30), t, .40 * g); M.add(upright(R / 4 * f * 2 ** (LOW[j // 4 % 8] / 12), .4), t, .40 * g)
        if j % 8 in (3, 6): M.add(drum(74, .16), t, .20 * g)
        j % 2 and M.add(tick(3200), t, .03 * g, .4)
        if j % 16 == 0 and droop < .5: [M.add(reed(R * f * 2 ** (q / 12), .22), t + d, .11 * g, .15) for d, q in ((0, 0), (z * 3, 7))]
        t += e; k += 1
    return k
def yawn(t, d, f, g=.34, pan=0): X.add(big_yawn(d, f), t, g, pan)
def thud(t, g=.40): X.add(thump(58), t, g); X.add(clunk(150, .4), t, g * .5); X.add(boom(.4, 50), t, g * .5)
yawn(0, .10, 330, .10); X.add(suck(.9, 160, 420), .02, .10); X.add(orch_hit(73.4, .5), 0, .10); yawn(L['look'].t1 - .02, .40, 250, .50); X.add(whoosh(.4), .9, .10, -.5); X.add(whoosh(.35), 1.2, .10, .5); X.add(flutter(.5), .55, .05, .4)
k = theme(.02, s('s_wave'), 0, .100, .95); k = theme(s('s_wave'), s('s_busout'), k, .106, .85, -.5)
[yawn(s('s_wave') + .06 + .10 * i, .55, f, .13, p) for i, (f, p) in enumerate(((210, -.6), (330, .6), (240, -.3), (380, .4)))]
a, b = at['s_busout']; k = theme(a, b, k, .118, .75, -1, .3); X.add(snoretrio(b - a), a, .16); X.add(creak(.8, 120, 170), a + .1, .10)
a, b = at['s_busyawn']; yawn(a + .03, b - a - .05, 120, .60); X.add(liftdoor(.3), a, .14); X.add(brakes(.35, 1500), b - .30, .05)
k = theme(s('s_live'), s('s_carol'), 0, .108, .95, -1); k = theme(s('s_carol'), L['carol'].t1 + .20, k, .122, .55, -2, .4); [B.add(snore(.9), s('s_carol') + .1 + 1.15 * i, .05, (-.6, .6)[i % 2]) for i in range(4)]
yawn(L['carol'].t1 + .30, .80, 420, .50); a = L['oh'].t1; X.add(slide_whistle(900, 300, .22), a + .0, .05); thud(a + .22); X.add(clunk(420, .3), at['s_oh'][1] - .09, .24); X.add(whine(.22, 2400), at['s_oh'][1] - .06, .04)
X.add(orch_hit(69.3, .5), s('s_lost') - .02, .20); k = theme(s('s_lost'), s('s_prof') - .02, 0, .108, .9, -2)
a, b = at['s_prof']; k = theme(a, b, 0, .135, .45, -3, .1); X.add(tick(1500), a + .12, .16); X.add(tick(1500), w('prof', 'hear') - .02, .14); k = theme(b, L['prof'].t1, k, .150, .35, -3, .5); X.add(twang(120, .5), L['prof'].t1 + .02, .07); yawn(L['prof'].t1 + .30, .82, 170, .50)
a = s('s_damn') + .72; thud(a, .45); X.add(glass(1400, .5), a + .02, .08, -.4); X.add(glass(1760, .5), a + .06, .07, .4); X.add(snore(.5), a + .12, .12)
a = s('s_cows'); k = theme(a, s('s_volc') - .02, 0, .128, .95, -3, .2); X.add(honk(170, .4), a + .04, .06); [thud(a + t, g) for t, g in ((.33, .30), (.47, .26), (.59, .24))]
a = s('s_bridge'); X.add(creak(.7, 90, 130), a + .02, .20); yawn(a + .10, .70, 95, .34); X.add(chain(.6, 5, 9), a + .05, .10)
a = s('s_volc'); e = L['cows'].t1; X.add(quakerumble(e - a + .15), a, .30); X.add(orch_hit(55, .6), a - .02, .18); yawn(e - .02, .62, 78, .70); X.add(hiss(.5), e + .40, .10); X.add(pop(620), e + .64, .16); X.add(snore(.35), e + .72, .20)
X.add(ding(988), s('s_good') + .02, .08); a = s('s_not'); X.add(orch_hit(73.4, .4), a - .02, .18); k = theme(a, L['not'].t1 + .02, 0, .112, .85, -1); X.add(clunk(160, .4), L['not'].t0 + .62, .24); [X.add(clap(), a + .30 + .30 * i, .07) for i in range(4)]
a = s('s_fight'); X.add(squeaky(.12, 420), a + .24, .05); X.add(big_yawn(.18, 260), a + .46, .09); X.add(squeaky(.08, 700), a + .66, .06); X.add(big_yawn(.18, 280), a + .93, .12); X.add(clunk(300, .15), a + 1.13, .12); X.add(whine(.14, 480), a + 1.34, .08); X.add(breath_out(.3), a + 1.52, .10)
a = s('s_you'); X.add(tick(900), a, .05); X.add(string(73.4, 2.4, .6), a + .05, .10); X.add(string(77.8, 1.4, .6), w('you', "aren") - .06, .07)
a = s('s_son'); yawn(a + .14, L['son'].t0 - a - .20, 220, .60); thud(L['son'].t1 + .24, .45); X.add(snore(.4), L['son'].t1 + .36, .10)
a, b = at['s_earth']; [M.add(mbox(R * 2 * 2 ** (n / 12), 1.2), a + .06 + .19 * i, .22) for i, n in enumerate((7, 3, 3, 5, 2, 2, 0, 2, 3)) if a + .06 + .19 * i < b]; X.add(snoring(.61, 1, 60), a + .10, .30); X.add(snoring(.61, 2, 60), a + .95, .28); B.add(quakerumble(b - a), a, .04)
a, b = at['s_awake']; [B.add(snore(.95), a + .05 + .62 * i, .06, (-.7, .5, -.2, .8)[i % 4]) for i in range(int((b - a) / .62) + 1)]; B.add(mains(b - a + .4, 60, .4), a, .02); [X.add(tick(1200 - 200 * (i % 2)), a + .1 + .5 * i, .08) for i in range(int((b - a) / .5))]
a = s('s_again'); X.add(breath_in(.40), a + .02, .22); yawn(a + .36, TOT - a - .38, 250, .62); X.add(suck(.8, 160, 420), a + .42, .10); X.add(orch_hit(73.4, .4), a + .44, .16); theme(a + .45, TOT, 0, .100, .95); X.add(shouting(ep, .7, words=('No!', 'Oh no!', 'Stop him!'), name='bus'), a + .50, .10)
M.b *= .85; clear_words(E, V, M, X, B, most=13.0, more={**{q: 10 for q in L}, 'bus': 13, 'live': 14, 'lost': 14, 'cows': 12}); shot_levels(E, V, M, X, B); mixdown(E, ep, V, M, X, B)
