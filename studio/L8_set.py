"""Long 8: the two rooms and the two plains as they are at any second of the film, so that every shot shows the same place in the right state."""
from L8_base import *
from scipy.interpolate import PchipInterpolator
def path8(K):
    """A smooth way through (time, value) points that never runs back."""
    f = PchipInterpolator([a for a, _ in K], [b for _, b in K]); lo, hi = K[0], K[-1]; return lambda t: lo[1] if t <= lo[0] else hi[1] if t >= hi[0] else float(f(t))
HS = 430                                      # how tall he and June are in their rooms
HB = lambda x, s=HS: (x, FL8 + 6 - s * .745)   # the middle of his head when he stands at x
def hole(x, y, r=250, k=.50): return (x, y, r, .95, k)
GROW = [(0, 0), (S0('n2i') - .4, 0), (S0('n2i') - .39, .04), (S0('n2j') - .16, .34), (S0('n2j') - .15, .70), (S1('n2k') + .5, .80), (S0('n2l') - .16, .80), (S0('n2l') - .15, .96), (S1('n2l'), 1.0)]
def grow8(t):
    for (a, x), (b, y) in zip(GROW, GROW[1:]):
        if t <= b: return lerp(x, y, ramp(t, a, b))
    return 1.0
def cal_(t): m, n = dlabel(day8(t)); return (m, None, int(n) - 1)
SKY8 = [(-90, 'high8'), (-13, 'set8'), (-.6, 'last8'), (4, 'dusk8'), (38, 'night8'), (150, 'glow8'), (170, 'pre8'), (181.5, 'sun8'), (190, 'day8')]
def tod8(t): d = day8(t); return [n for q, n in SKY8 if d >= q][-1]
def northtod(t): d = day8(t); return 'nnoon8' if 70 < d < 120 else 'nday8' if d < 176 else 'neve8' if d < 186.6 else 'nlast8' if d < 192 else 'nnight8'
def hview(c, t, tod=None, snowing=0.0, mast=True, aur=0.0, lamp=0.0, k=.235, y0=600, extra=None, flags=True):
    """What one sees out of his window: the line of flags and the mast, far away."""
    tod = tod or tod8(t); c.save(); c.scale(k, k); c.translate(-960, -y0); plain8(c, tod, 640, t, turn=turn8(t), aur=aur, sun=(1180, .2, 80) if tod in ('sun8', 'set8') else (1200, 3.0, 70) if tod == 'day8' else None)
    with light_(tod):
        if mast: mast8(c, 640, 700, 420, t, lamp)
        if flags: [flag8(c, 760 + 110 * i, 740 + 40 * i, 90 + 34 * i, t, .5, seed=i) for i in range(5)]
    if extra: extra(c)
    c.restore()
    if snowing > .02: c.save(); c.scale(.5, .5); c.translate(-960, -540); snow(c, t, 2.0, .5, snowing, (0, 1), 1.0); c.restore(); wash(c, rgb('8FA2C0'), .45 * snowing)
def jview(c, t, tod=None, bear='tan', k=.235, bx=1230, y0=640, sx=720, boot=False, **b):
    """What June sees: the ice, the sun, and usually the bear."""
    tod = tod or northtod(t); up = {'nday8': 3.4, 'nnoon8': 5.0, 'neve8': .5}.get(tod); c.save(); c.scale(k, k); c.translate(-960, -y0); plain8(c, tod, 640, t, turn=turn8(t), sun=(sx, up, 95) if up else None, kind='n')
    with light_(tod): bear8(c, bx, 960, 560, t, bear, shades=1.0 if bear == 'tan' and tod != 'nnight8' else 0, prop='boot' if boot else None, **b) if bear else None
    c.restore()
def himroom(c, t, lamp=1.0, dark=None, him=None, out=True, view=None, clock_=None, **k):
    """His hut now. him: (x, y) of his head: it gives a little light."""
    dark = (.46 if lamp > .5 else .74) if dark is None else dark; tod = tod8(t); H_ = list(k.pop('holes', ())); H_ += [hole(*him)] if him else []; tied = t >= S1('n2l') - 1.3
    if out: outside8(c, tod, t, turn=turn8(t), aur=k.pop('aur', 0.0))
    q = dict(view=view or (lambda c: hview(c, t)), lamp=lamp, dark=dark, holes=H_, grow=grow8(t), fd=fdir8(t), tie=tied and t < S0('m1'), vol=vol8(t), bed=bedx8(t), clock_=clock_ if clock_ is not None else 420, cal=cal_(t), curtain=None); q.update(k); room8(c, t, 'him', **q)
def juneroom(c, t, out=True, view=None, lamp=0.0, dark=0.0, clock_=None, tod=None, **k):
    """June's hut now, by day."""
    tod = tod or northtod(t); day = tod in ('nday8', 'nnoon8', 'neve8')
    if out: outside8(c, tod, t, 'n', sun=(330, 3.0 if tod != 'neve8' else .7, 62) if day else None, turn=turn8(t))
    q = dict(view=view or (lambda c: jview(c, t, tod)), lamp=lamp, dark=dark, heat=0.0 if day else 1.0, curtain=0.0, sunbeam=(.95 if tod != 'neve8' else .7) if day else 0.0, sunx=60 * math.sin(t * .2), cal=cal_(t), clock_=clock_ if clock_ is not None else 420, vol=.8, toaster=False); q.update(k); room8(c, t, 'june', **q)
def blend8(c, a, fa, fb):
    """Picture fa, with fb over it at strength a."""
    if a < .999: fa(c)
    if a > .001: c.push_group(); fb(c); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(clamp(a))
def title8(c, u, y=330, size=1.0):
    g = cairo.LinearGradient(0, y - 80, 0, y + 140); [g.add_color_stop_rgb(q, *rgb(col)) for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438'))]
    with Cam(c, max(.02, popk(u, .26, 1.5)) * size, 960, y, rot=-.02 * (1 - ease(u / .3))): text(c, 'CAN YOU MAKE IT TO', 960, y - 80, 118, PAPER, stroke=17, track=2); text(c, 'MORNING?', 960, y + 125, 220, source=g, stroke=24, track=2)
def mitt8(c, x, y, s, rot=0.0, col=EMBER, cuff=PAPER, sl=TEAL, thumb=1):
    """One big mitten from above, its sleeve coming from below."""
    with At(c, x, y, s, rot): rr(c, -.34, .40, .68, 3.2, .20); fs(c, sl, .085); rr(c, -.40, .30, .80, .30, .12); fs(c, cuff, .075); oval(c, thumb * .40, .02, .15, .26, thumb * .55); fs(c, col, .075); rr(c, -.36, -.52, .72, .92, .34); fs(c, col, .085)
def seat8(c, who, x, ytop, s=HS, facing=1, spread=.13, cr=.25, **k):
    """Somebody who sits on an edge at height ytop, seen from the side. x: where the hip is."""
    y = ytop + s * (.32 - cr * .16) - s * .03; (hero if who == 'him' else june8)(c, x, y, s, feet=((facing * spread, 0), (facing * (spread + .07), 0)), crouch=cr, facing=facing, **({'pack': False} if who == 'him' else {}), **k); return x, y - s * (.745 - cr * .16)
def label8(c, s, x, y, size=52, k=1.0, col=PAPER, bg=INK, rot=0.0, pad=34):
    """A word on a rounded strip."""
    if k < .02: return
    w = tw(s, size) + 2 * pad
    with At(c, x, y, k, rot): rr(c, -w / 2, -size * .72, w, size * 1.44, size * .5); fill_stroke(c, bg if isinstance(bg, tuple) else rgb(bg), 7); text(c, s, 0, size * .36, size, col)
