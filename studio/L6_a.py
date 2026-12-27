"""Long 6, part a: the light that waves first; nights four, three and two at the lake."""
from L6_base import *
import assets_sea as SE
from longform import stamp

# ---------------- small helpers ----------------
def wall6(c, t, tod='eve6', k=None, x0=0.0, snowy=1.0, lamp=None):
    """The outside wall of the ice cream stand, near."""
    with light_(tod, k):
        c.set_source_rgb(*Q('BFE8DC')); c.paint(); [line(c, [(x, -20), (x, H + 20)], 7, Q('6FB8A6'), .8) for x in range(int(-x0) % 160 - 160, W + 160, 160)]; [(c.new_path(), c.arc(x + 24, y, 5, 0, 7), fillc(c, Q('5C9A8C'))) for x in range(int(-x0) % 160 - 160, W + 160, 160) for y in (130, 940)]
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, *rgb(OC[tod]['tint']), .55); g.add_color_stop_rgba(.35, *rgb(OC[tod]['tint']), .10); g.add_color_stop_rgba(1, *rgb(OC[tod]['tint']), .30); c.set_source(g); c.paint()
        if snowy > .02: heap6(c, -60, W + 60, H + 26, 120 * snowy, 81)
    if lamp: glow(c, lamp[0], lamp[1], 900, SUN, .55); glow(c, lamp[0], lamp[1], 380, SUN_L, .5)
def gust6(c, t, a=1.0, seed=3, n=12, col=(1, 1, 1)):
    """Streaks of blown snow close in front."""
    R = random.Random(seed)
    for i in range(n): v = (t * R.uniform(.8, 1.5) + R.random()) % 1; y = R.uniform(40, H - 40); L_ = R.uniform(160, 460); x = lerp(W + 300, -600, v); line(c, [(x, y + 20 * math.sin(v * 5 + i)), (x + L_ * .5, y + 14 * math.sin(v * 5 + i + 1)), (x + L_, y + 20 * math.sin(v * 5 + i + 2))], R.uniform(2, 6), col, a * R.uniform(.25, .7) * math.sin(math.pi * v))
def wavefar(k, wag=0.0, **q): return dict(lan=(lerp(.13, .10 + .22 * wag, k), lerp(-.17, -.44, k)), **q)
def ball6(c, x, y, r, t, s, a=1.0, k=1.0, seed=0, lit=0.0, tod='year6', **pose):
    """The small storm with him in it."""
    light = [x + .1 * s, y - s]
    def fig(c): light[0:2] = kfar6(c, x, y - r * .01, s, t, lit=lit, **pose)
    sh = (x, y - s * .80); lan = pose.get('lan', (.13, -.17)); globe6(c, x, y, r, t, fig, a, k, (sh[0] + lan[0] * s, sh[1] + lan[1] * s - pose.get('up', 0) * s), seed, tod=tod)
def farbank6(c, t, tod, shade=.0): pass
def num6(c, x, y, s, n, k, col=SUN):
    """A round number that pops in."""
    if k <= .02: return
    c.save(); c.translate(x, y); c.scale(k, k); c.new_path(); c.arc(0, 0, s, 0, 7); fill_stroke(c, col, s * .16, INK); text(c, str(n), 0, s * .46, s * 1.30, INK); c.restore()
def dizzy6(c, x, y, r, t, a=1.0):
    for i in range(4): q = t * 4.4 + i * math.pi / 2; starpoly(c, x + math.cos(q) * r, y + math.sin(q) * r * .30, r * .17, SUN, a, q)
def starpoly(c, x, y, r, col, a=1.0, rot=0.0):
    c.new_path(); [c.line_to(x + math.cos(rot + math.pi * i / 5 - math.pi / 2) * (r if i % 2 == 0 else r * .46), y + math.sin(rot + math.pi * i / 5 - math.pi / 2) * (r if i % 2 == 0 else r * .46)) for i in range(10)]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*INK, a); c.set_line_width(r * .5); c.stroke_preserve(); fillc(c, col, a)
def binomask6(c, k=1.0, dx=0.0, dy=0.0, r=430):
    """The world through binoculars."""
    c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.new_path(); c.rectangle(-50, -50, W + 100, H + 100); c.restore(); s, q = surface(W, H, True); q.set_source_rgba(.01, .01, .04, 1); q.paint(); q.set_operator(cairo.OPERATOR_CLEAR); [(q.new_path(), q.arc(960 + j * 300 + dx, 480 + dy, r, 0, 7), q.fill()) for j in (-1, 1)]; q.set_operator(cairo.OPERATOR_OVER); q.new_path(); q.arc(960 - 300 + dx, 480 + dy, r, math.acos(300 / r), 2 * math.pi - math.acos(300 / r)); q.arc(960 + 300 + dx, 480 + dy, r, math.pi + math.acos(300 / r), math.pi - math.acos(300 / r)); q.close_path(); q.set_source_rgba(.05, .06, .16, 1); q.set_line_width(26); q.stroke(); c.set_source_surface(s, 0, 0); c.paint_with_alpha(k)
_bm = {}
def bino6(c, r=430):
    if r not in _bm: s, q = surface(W, H, True); binomask6(q, 1, 0, 0, r); _bm[r] = s
    c.set_source_surface(_bm[r], 0, 0); c.paint()
def binoc6(c, x, y, s, rot=0.0):
    """The binoculars in his hands, seen from the front."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ink = inkk()
    for k in (-1, 1): rr(c, k * .30 - .22, -.20, .44, .50, .12); fill_stroke(c, Q('3A4270'), .06, ink); c.new_path(); c.arc(k * .30, .06, .25, 0, 7); fill_stroke(c, Q('20264C'), .07, ink); c.new_path(); c.arc(k * .30, .06, .16, 0, 7); fillc(c, Q('8FD0F0')); c.new_path(); c.arc(k * .30 - .05, .00, .05, 0, 7); fillc(c, (1, 1, 1), .9)
    rr(c, -.12, -.10, .24, .20, .05); fill_stroke(c, Q('3A4270'), .06, ink); c.restore()
def boat_row6(c, y, s, x0, dx, ns, t, snowy=.7, tod='eve6', bury=.35, hooks=(8,), **k): [swan6(c, x0 + dx * i, y + 6 * math.sin(i * 2.1), s, min(7, n), t, None, snowy, tilt=.03 * math.sin(i * 1.7), bury=bury, hook=n in hooks, blink=1 if (t * .7 + i * .37) % 3 < .12 else 0, **k) for i, n in enumerate(ns)]

# ---------------- the cold open: aurora, a ball of snow, somebody in it ----------------
def lake_open(c, t, tod='aur6', aur=1.0, hz=430, **k): lake6(c, t, tod, hz=hz, aur=aur, seed=3, trees=1.0, **k)
def s_open(c, t, u, d):
    """The first picture has to say it all: a frozen lake, a small storm in the middle of a clear night, and somebody in it with a light."""
    with Look(c, cam(u, d, 1000, 1070), cam(u, d, 545, 560), cam(u, d, 1.02, 1.16)):
        lake_open(c, t); ball6(c, 1200, 706, 196, t, 230, k=1 + .25 * pop(t, A('h1', 14) + .1, .4)); shore6(c, 'aur6', 930, 60, 2)
        with light_('aur6', .74): back6(c, 560, 1000, 430, t, look=.03 * math.sin(t * .9))
    vignette(c, .42)
def s_wave(c, t, u, d, HW_=None, rew=0.0):
    a, b, e = HW_ or HW[0]; w1 = ease((t - a) / .42) * (1 - ease((t - e) / .5)); w2 = ease((t - b) / .42) * (1 - ease((t - e - .3) / .5))
    with Look(c, 1000, 560, 1.0):
        lake6(c, t, 'aur6', hz=360, aur=1.0, seed=3); ball6(c, 1290, 790, 330, t, 400, **wavefar(w1, math.sin((t - a) * 9.5) * w1)); shore6(c, 'aur6', 1010, 40, 5)
        with light_('aur6', .74): bback6(c, 560, 590, 132, t, up=(0, w2), wag=math.sin((t - b) * 9.5) * w2, tilt=.05)
    vignette(c, .42)
def s_again(c, t, u, d):
    """The same picture once more: first it runs backwards, then slowly, with numbers."""
    if t < RW[0]:
        q = t - (S0('h3') - .05); tt = HW[0][2] + .1 - q * 2.6; s_wave(c, tt, 0, 1); c.set_source_rgba(.75, .85, 1, .10); c.paint(); R = random.Random(int(t * 20))
        for i in range(7): y = R.uniform(0, H); c.rectangle(0, y, W, R.uniform(3, 26)); fillc(c, (1, 1, 1), R.uniform(.08, .30))
        [(c.new_path(), c.move_to(1700 - 90 * j, 180), c.line_to(1620 - 90 * j, 230), c.line_to(1700 - 90 * j, 280), c.close_path(), c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, PAPER, 12, INK)) for j in (0, 1)]
    else:
        a, b, e = RW; w1 = ease((t - a) / .55) * (1 - ease((t - e) / .6)); w2 = ease((t - b) / .55) * (1 - ease((t - e - .3) / .6)); z = 1 + .05 * ease((t - a) / (e - a))
        with Look(c, 1000, 560, z):
            lake6(c, t, 'aur6', hz=360, aur=1.0, seed=3); ball6(c, 1290, 790, 330, t, 400, **wavefar(w1, math.sin((t - a) * 6) * w1)); shore6(c, 'aur6', 1010, 40, 5)
            with light_('aur6', .74): bback6(c, 560, 590, 132, t, up=(0, w2), wag=math.sin((t - b) * 6) * w2, tilt=.05)
            num6(c, 1650, 330, 74, 1, pop(t, a + .08)); num6(c, 300, 360, 74, 2, pop(t, b + .08), PAPER)
    vignette(c, .42)
def s_copy(c, t, u, d):
    """His face. The light in his eyes takes its hand down, and then he does."""
    k = ease((t - A('h4', 4) - .05) / .5); lk = ease((t - A('h4', 5)) / .3)
    with Look(c, 960, 530, cam(u, d, 1.0, 1.09)):
        lake6(c, t, 'aur6', hz=300, cover=1.0, seed=9, aur=.5)
        with light_('aur6', .62): stand6(c, 1530, 830, 560, t, lan=1, lanlit=0, cone=True)
        glow(c, 960, 900, 900, SUN, .20); bust(c, 960, 500, 188, t, hands=((-1.0, 3.4), (lerp(1.78, 1.52, k), lerp(-.42, 2.9, k) )), bends=(1, 1 if k > .55 else -1), mood='scared', look=(lerp(.0, .8, lk), lerp(-.2, .35, lk)), spark=1.0 + .15 * noise(t * 2), shiver=.25 * k)
    vignette(c, .55)
def s_title(c, t, u, d):
    """The same card as in Night 1, this time out on the lake."""
    lake6(c, t, 'aur6', hz=640, aur=.9, seed=3); wk = t * 6.4; x = 860 + 44 * u; f = ((-.10 * math.cos(wk), -.045 * max(0, math.sin(wk))), (.10 * math.cos(wk), -.045 * max(0, -math.sin(wk)))); ball6(c, x, 905, 172, t, 190, feet=f); bliz6(c, t, .25, .7, 0, layers=(0,)); title_words(c, u + .06, 330); vignette(c, .5)

# ---------------- night four ----------------
def cardshot(n, tod, k=None):
    def f(c, t, u, d):
        big = {4: lambda: pop(t, A('n4a', 7), .3), 3: lambda: 0, 2: lambda: 0, 1: lambda: 1}[n](); wig = 1 if n == 4 and A('n4a', 5) < t < A('n4a', 11) + .4 else None; z = cam(u, d, 1.0, 1.10)
        with Look(c, cam(u, d, 960, 1010 if n == 4 else 960), 520, z):
            wall6(c, t, tod, k, 40, snowy=1.0, lamp=(1500, 60) if n in (4, 3) else None)
            with light_(tod, max(.86, k or 0) if tod != 'eve6' else .97): countsign6(c, 960, 540, 760, n, u, t, .012 * math.sin(t * 1.3), None, wig, big if n == 4 else 0, clamp(u / .26))
        vignette(c, .35)
    f.__name__ = f'card{n}'; return f
def yearfield(c, t, x=900, y=850, s=980, lights=0.0, hz=400, storm=1.0, seed=4, tod='year6', **k):
    lake6(c, t, tod, hz=hz, cover=1.0, seed=seed)
    with light_(tod): road6(c, x, y, s, t, tod, lights=lights, **k)
    if storm: bliz6(c, t, storm, 1.0, .10 * storm)
def s_died(c, t, u, d):
    die = A('n4b', 9) + .10; k = t - die; lt = 1.0 if k < .05 else (1.0 if (int(k * 22) % 3 == 0 and k < .55) else 0.0); sh = 7 * max(0, 1 - abs(k - .1) * 3)
    with Look(c, 960 + sh * noise(t * 9), 560 + sh * noise(t * 8, 2), cam(u, d, 1.02, 1.10)):
        yearfield(c, t, 840, 890, 1040, lt, storm=0, bury=.3, cover=.55, driver=dict(mood='scared', look=(.6, 0)))
        if k > .05: [puff(c, 1240 - 150 * v + 14 * math.sin(i * 3), 560 - 260 * v, 22 + 80 * v, (.86, .88, .97), .7 * (1 - v)) for i, v in [(i, (k - .05) * 1.0 - i * .07) for i in range(9)] if 0 < v < 1]
        bliz6(c, t, 1.0, 1.0, .10)
    vignette(c, .5)
def s_fieldlight(c, t, u, d):
    on = pop(t, A('n4b', 20) - .12, .3, 2.2)
    with Look(c, cam(u, d, 960, 1040), cam(u, d, 540, 480), cam(u, d, 1.0, 1.18)): incar6(c, t, 'year6', .28, (1330, 372, .95 * on) if on > .02 else None, lambda c: bback6(c, 905, 560, 158, t, tilt=.04), gifts=True)
    vignette(c, .45)

# the show: he has told it a hundred times
def audience6(c, t, look=(0, -.3), carl=0.0, y=0, asleep=1.0, front=True):
    """Everybody who has heard it before: Thunder, the beaver, the owl, Carl."""
    import assets_ridge as RG, assets_river as RV, assets_bin as BI, assets_rollbed as RB
    with light_('four6', .80):
        rr(c, 180, 905 + y, 1560, 90, 30); fill_stroke(c, Q('8A5A44'), 16, inkk()); rr(c, 240, 975 + y, 70, 260, 16); fill_stroke(c, Q('6A4434'), 14, inkk()); rr(c, 1610, 975 + y, 70, 260, 16); fill_stroke(c, Q('6A4434'), 14, inkk())
        RG.dogsit31(c, 440, 922 + y, 500, t, lit=.86, wag=.5, look=look, blink=1 if (t * .5) % 1 > .8 else 0, mood='calm'); RV.beaver28(c, 830, 912 + y, 92, t, .86, look=look, blink=1 if (t * .43 + .3) % 1 > .75 else 0); RB.owl33(c, 1210, 905 + y, 100, t, .86, asleep=asleep, blink=asleep); BI.crow27(c, 1530, 908 + y, 86, t, .86, face=-1, talk=carl, look=(-.4, -.3))
def screen6(c, t, slide, x=960, y=420, w=1180, h=640, on=1.0):
    """The sheet between two poles that his pictures land on."""
    ink = INK
    for k in (-1, 1): line(c, [(x + k * (w / 2 + 34), y - h / 2 - 60), (x + k * (w / 2 + 34), H + 40)], 34, ink); line(c, [(x + k * (w / 2 + 34), y - h / 2 - 60), (x + k * (w / 2 + 34), H + 40)], 18, rgb('8A5A44'))
    glow(c, x, y, w * .8, rgb('FFF3D0'), .28 * on); c.rectangle(x - w / 2, y - h / 2, w, h); fill_stroke(c, mix(rgb('2A2E60'), rgb('FFF8E6'), on), 16, ink); c.save(); c.rectangle(x - w / 2 + 8, y - h / 2 + 8, w - 16, h - 16); c.clip(); c.translate(x, y); (slide(c) if slide and on > .3 else None); c.restore()
def sl_walk(c):      # did not walk to it
    c.rectangle(-700, -400, 1400, 800); fillc(c, '4B5BB0'); c.rectangle(-700, 60, 1400, 400); fillc(c, 'AEB9EA'); car(c, -330, 190, 330, lights=0, cover=.6, bury=.2, shade=.05); far_light(c, 380, 66, .9, 0); [(c.new_path(), c.arc(-120 + 62 * i, 150 - 9 * i, 9, 0, 7), fillc(c, INK, .7)) for i in range(8)]; crossmark6(c, 110, 60, 150)
def crossmark6(c, x, y, s): [line(c, [(x - s * a, y - s), (x + s * a, y + s)], w, q) for w, q in ((62, INK), (38, rgb('F0283C'))) for a in (1, -1)]
def tickmark6(c, x, y, s): [line(c, [(x - s, y), (x - s * .25, y + s * .7), (x + s, y - s * .8)], w, q) for w, q in ((62, INK), (38, rgb('39C46D')))]
def sl_stay(c): c.rectangle(-700, -400, 1400, 800); fillc(c, '4B5BB0'); c.rectangle(-700, 60, 1400, 400); fillc(c, 'AEB9EA'); car(c, -60, 220, 760, lights=0, cabin=.4, cover=.7, bury=.25, driver=dict(mood='calm', look=(.2, 0)), shade=.05); tickmark6(c, 420, -130, 110)
def sl_awake(c): c.rectangle(-700, -400, 1400, 800); fillc(c, '2E3478'); [starpoly(c, -520 + 170 * i, -230 + 40 * math.sin(i * 2), 20, SUN) for i in range(7)]; bust(c, -60, 40, 150, 0, mood='calm', look=(.3, 0)); tickmark6(c, 420, -30, 110); text(c, '4 AM', -420, 60, 110, SUN)
def showroom6(c, t):
    lake6(c, t, 'four6', hz=700, seed=11, trees=2.2, tw=.6)
def s_story(c, t, u, d):
    """The front row knows every word. Carl says it along with him."""
    with Look(c, 960, 560, cam(u, d, 1.0, 1.07)):
        showroom6(c, t); c.save(); c.new_path(); c.move_to(960, 400); c.line_to(-200, H + 100); c.line_to(W + 200, H + 100); c.close_path(); fillc(c, SUN_L, .13); c.restore(); glow(c, 960, 400, 460, SUN_L, .8)
        with light_('four6', .86): [line(c, [(960, 470), (960 + k * 90, 900)], 26, inkk()) for k in (-1, 0, 1)]; rr(c, 850, 330, 220, 150, 26); fill_stroke(c, Q('3A4270'), 14, inkk()); c.new_path(); c.arc(960, 402, 50, 0, 7); fill_stroke(c, SUN_L, 12, inkk())
        TI_him(c, 1250, 890, 560, t, lit=.92, facing=-1, mood='happy', look=(.4, .1), hands=((-.14, .19), (.34, -.02 + .02 * math.sin(t * 9)))); audience6(c, t, (-.1, -.4), talk('n4c', t) * .9, 0)
    vignette(c, .45)
def s_slides(c, t, u, d):
    i = 0 if t < A('n4c', 12) - .06 else 1 if t < A('n4c', 17) - .06 else 2; f = (sl_walk, sl_stay, sl_awake)[i]; b = min(abs(t - A('n4c', 12) + .06), abs(t - A('n4c', 17) + .06)); on = clamp(b / .07)
    showroom6(c, t); screen6(c, t, f, 960, 400, 1240, 660, max(.25, on)); p = .04 * math.sin(t * 5)
    with light_('four6', .86): line(c, [(1640, 700), (1420, 560 + 200 * p)], 16, inkk()); line(c, [(1640, 700), (1420, 560 + 200 * p)], 7, Q('C99A6A'))
    bust(c, 1740, 590, 104, t, hands=((-1.0, 1.15), (1.0, 3.3)), mood='smug', look=(-.8, -.2))
    import assets_ridge as RG, assets_bin as BI
    with light_('mid6', .55): RG.dogback31(c, 330, 960, 128, t, .55); BI.crowhead27(c, 1330, 975, 92, t, talk=talk('n4c', t) * .8, lit=.62, face=-1)
    vignette(c, .4)
def s_four(c, t, u, d, T4=None, still=False):
    """Around four, something hits the window."""
    T4 = T4 or T_FOUR; k = t - T4; hit = clamp(k / .05); sh = 16 * math.exp(-max(0, k) * 7) * (k > 0)
    with Look(c, 960 + sh * noise(t * 11), 540 + sh * noise(t * 9, 1), cam(u, d, 1.02, 1.08)):
        incar6(c, t, 'three6', .42, (690, 300, .8), lambda c: bust(c, 960, 520, 150, t, mood='tired' if k < 0 else 'shock' if k < .7 else 'calm', look=(-.6, -.2) if k < 0 else (.9, -.3), tilt=.05 if k < 0 else -.06, blink=1 if k < 0 and (t * .8) % 1 > .8 else 0, hands=((-1.1, 2.6), (1.1, 2.6))), splat=hit, drip=clamp(k / 2.2), sn=.8, clock_='4:32', dark=.10)
    if k > 0 and k < .5: stamp(c, 'THUMP!', 1420, 250, 130, k, PAPER, -.10)
    vignette(c, .5)
def s_dawn(c, t, u, d):
    k = (u / d) ** 1.6; sh = 10 * k; lake6(c, t, 'dawn6', hz=400, cover=1.0, seed=4, sun=(1180, 372, 60))
    with light_('dawn6'):
        road6(c, 520, 860, 700, t, 'dawn6', ribbon=330, bury=.6, cover=1.0); plow_front(c, lerp(1230, 1330, k) + sh * noise(t * 11), lerp(560, 900, k) + sh * noise(t * 9), lerp(230, 760, k), t, 1.0)
    bliz6(c, t, .25, .5); vignette(c, .3)
def s_asks(c, t, u, d):
    """He asks who lives out there, and the man looks at the field."""
    q = ease((t - A('n4d', 4) + .1) / .3); quiet = t > A('n4d', 8); k = ease((t - A('n4d', 8)) / 1.2)
    with Look(c, 960, 520, cam(u, d, 1.0, 1.06)):
        lake6(c, t, 'light6', hz=430, cover=1.0, seed=4); far_light(c, 930, 442, .8, t, day=.25)
        with light_('light6'): dbust6(c, 1400, 430, 158, t, mood='grim' if quiet else 'calm', look=(-.8, .1) if t < A('n4d', 8) + .4 else (lerp(-.8, .1, k), .15), blink=1 if A('n4d', 11) + .1 < t < A('n4d', 11) + .22 else 0)
        bust(c, 480, 480, 146, t, hands=((-1, 3.2), (lerp(1.0, 2.5, q), lerp(3.2, .30, q))), bends=(1, 1), mood='tired', look=(.8, -.1), talk=0); bliz6(c, t, .2, .5, 0, layers=(0,)); wash(c, (.10, .14, .36), .30 * k)
    vignette(c, .3 + .25 * ease(u / d))
def s_nobody(c, t, u, d):
    with Look(c, 960, 520, cam(u, d, 1.03, 1.12)):
        lake6(c, t, 'light6', hz=420, cover=1.0, seed=4)
        with light_('light6'): dbust6(c, 960, 470, 250, t, mood='grim', look=(0, .1), talk=talk('d1', t) * .8)
        wash(c, (.10, .14, .36), .34)
    vignette(c, .55)
def lakesign6(c, x, y, s, k):
    c.save(); c.translate(x, y); c.rotate(-.06); c.scale(s * k, s * k); rr(c, -13, -60, 26, 220, 8); fill_stroke(c, rgb('9A6B46'), 11); rr(c, -190, -260, 380, 212, 24); fill_stroke(c, SUN, 15); text(c, 'DANGER', 0, -172, 84, INK); text(c, 'THIN ICE', 0, -90, 80, rgb('D4202F')); c.restore()
def s_islake(c, t, u, d):
    """The wind takes the snow away, and the field is a lake."""
    k = ease((t - A('d1', 1)) / .75); sh = 5 * k * (1 - k) * 4
    with Look(c, 960 + sh * noise(t * 8), 540, cam(u, d, 1.10, 1.0)):
        lake6(c, t, 'light6', hz=420, cover=1.0, seed=4); c.save(); c.new_path(); c.save(); c.translate(960, 430); c.scale(lerp(40, 1500, k), lerp(10, 900, k)); c.arc(0, 0, 1, 0, math.pi); c.restore(); c.close_path(); c.clip(); lake6(c, t, 'light6', hz=420, cover=.12, seed=4); c.restore(); R = random.Random(5)
        if 0 < k < 1: [puff(c, 960 + lerp(40, 1500, k) * math.cos(a) + R.uniform(-30, 30), 430 + lerp(10, 900, k) * math.sin(a) + R.uniform(-26, 10), R.uniform(30, 110) * (.4 + k), (1, 1, 1), .8 * (1 - k * k)) for a in [math.pi * i / 45 for i in range(46)]]
        far_light(c, 1150, 452, 1.0, t, day=.2); q = pop(t, A('d1', 3) - .02, .28, 1.8); (lakesign6(c, 430, 880, 1.25, q) if q > .02 else None)
    vignette(c, .35)
def s_prints(c, t, u, d):
    """They come from the light, over the ice, and stop right here."""
    k = ease(ramp(t, A('n4e', 6), A('n4e', 19) + .1)); PT = [(1290, 470), (1180, 520), (1010, 600), (880, 720), (820, 880), (800, 1010)]
    with Look(c, lerp(1240, 900, k), lerp(480, 700, k), lerp(1.9, 1.18, k)):
        lake6(c, t, 'light6', hz=420, cover=.35, seed=4); trail6(c, PT, 60, 10, 84, clamp(.10 + .92 * k), tod='light6', y0=440, y1=1010); far_light(c, 1300, 452, .85, t, day=.2)
        with light_('light6'): c.save(); c.translate(-60, 0); rr(c, 380, 1000, 1100, 500, 60); fill_stroke(c, Q(TEAL), 20, inkk()); rr(c, 560, 1032, 700, 260, 60); fill_stroke(c, rgb('1B2154'), 18, inkk()); heap6(c, 420, 1420, 1004, 50, 71); c.restore()
    vignette(c, .35)
def s_bare(c, t, u, d):
    """No boots. Only feet. As long as his own boot, which he puts down next to them."""
    top6(c, t, 'light6', .92, 60, 40, 5); k = ease((t - A('n4e', 20) + .15) / .5); z = cam(u, d, 1.0, 1.08)
    with Look(c, 960, 540, z):
        with light_('light6'): rr(c, 200, -260, 1700, 380, 60); fill_stroke(c, Q(TEAL), 22, inkk()); rr(c, 430, -260, 1100, 270, 50); fill_stroke(c, rgb('1B2154'), 18, inkk()); heap6(c, 260, 1880, 128, 46, 72)
        for i, (x, y, r_, sd) in enumerate(((760, 1130, .10, -1), (980, 830, .04, 1), (850, 480, -.05, -1), (1070, 470, .05, 1))): bprint6(c, x, y, 285, r_, sd, 1, 'light6')
        c.save(); c.translate(lerp(1800, 1400, k), lerp(760, 462, k)); c.scale(330, 330); topboot6(c); c.restore()
    vignette(c, .35)
def topboot6(c, old=0.0):
    """His own boot from above, for comparison."""
    ink = INK; q = mix(EMBER, rgb('B8805E'), old); c.new_path(); c.move_to(-.17, .46); c.curve_to(-.24, .20, -.17, .05, -.21, -.16); c.curve_to(-.25, -.46, .25, -.50, .24, -.14); c.curve_to(.20, .05, .24, .22, .17, .46); c.curve_to(.10, .56, -.10, .56, -.17, .46); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q, .055, ink); oval(c, 0, .20, .155, .20); fill_stroke(c, mix(TEAL, INK, .35), .05, ink); [line(c, [(-.12, -.03 - .08 * i), (.12, -.05 - .08 * i)], .030, SUN) for i in range(3)]
def s_arrive(c, t, u, d):
    """A year later: the beach in January, and he walks in with his yellow pack."""
    ph = t * 6.2; k = u / d
    with Look(c, cam(u, d, 900, 1010), 560, cam(u, d, 1.02, 1.07)):
        lake6(c, t, 'eve6', hz=400, seed=3, sun=(420, 372, 44), clouds=((200, 200, 520, 60, 2, 6), (1300, 130, 620, 70, 3, 5)), road=(1900, 2700)); shore6(c, 'eve6', 790, 60, 2)
        with light_('eve6'):
            boat_row6(c, 800, 190, 1010, 150, (1, 2, 3, 4, 5, 6), t); chair6(c, 760, 820, 250); stand6(c, 1440, 900, 620, t, lan=1)
            TI_him(c, lerp(250, 560, k), 968, 330, t, feet=TIw(ph), mood='calm', look=(.6, -.1), hands=((-.15, .18), (.12, .19)))
    vignette(c, .28)
import assets_tide as TI
def TI_him(c, x, y, s, t, boots='old', lit=.96, **k): return TI.him29(c, x, y, s, t, boots, lit=lit, **k)
def TIw(ph, a=.12, h=.05): return ((a * math.sin(ph), -h * max(0, math.cos(ph))), (-a * math.sin(ph), -h * max(0, -math.cos(ph))))
def counterhim(t, look=(0, 0), mood='calm', hands=None, talk_=0.0, dx=0.0, dy=0.0, over=None, **k):
    """Him behind the counter, in the units of the stand."""
    def f(c): c.save(); c.translate(-.12 + dx, -.485 + dy); c.scale(.001, .001); bust(c, 0, 0, 74, t, hands=hands or ((-1.5, 2.0), (1.5, 2.0)), mood=mood, look=look, talk=talk_, halo=False, **k); (over(c) if over else None); c.restore()
    return f
def s_stand(c, t, u, d):
    """It was cheap. It is January."""
    jan = t > A('n4g', 22) - .02; k = t - A('n4g', 23) - .1; fl = ease(k / .26) if k > 0 else 0
    with Look(c, 960, cam(u, d, 540, 520), cam(u, d, 1.0, 1.05)):
        lake6(c, t, 'eve6', hz=470, seed=3, road=None); shore6(c, 'eve6', 900, 40, 4)
        with light_('eve6'):
            stand6(c, 1000, 990, 1060, t, counterhim(t, (0, -.5 if jan else 0), 'happy' if not jan else 'shock' if k < .5 else 'cold'), lamp=.9, lan=1, snow_=1.0, flap=.2 + .8 * (k > 0) * math.exp(-max(0, k) * 2))
            if .0 < k: y = lerp(300, 560, fl); (heap6(c, 640, 1130, y, 90 * (1 - .75 * ease((k - .26) / .2)), 91, None, 9) if k < .45 else heap6(c, 700, 1060, 628, 46, 92, None, 8)); [puff(c, 880 + R_.uniform(-330, 330), 600 + R_.uniform(-60, 60) - 60 * clamp(k - .2), R_.uniform(14, 50) * (1 + k), (1, 1, 1), .8 * (1 - clamp((k - .2) / .7))) for R_ in [random.Random(4)] for _ in range(22) if k > .2]
            q = pop(t, A('n4g', 19) - .05)
            if q > .02: line(c, [(1682, 1040), (1670, 600)], 34, inkk()); line(c, [(1682, 1040), (1670, 600)], 17, Q('C99A6A')); c.save(); c.translate(1664, 520); c.rotate(.06); c.scale(q * .9, q * .9); rr(c, -190, -110, 380, 220, 22); fill_stroke(c, Q(PAPER), 13, inkk()); text(c, 'FOR RENT', 0, -34, 70, Q('2B7FD0')); text(c, '$9', -52, 68, 112, Q('E8354A')); text(c, 'A MONTH', 86, 58, 38, Q(INK)); c.restore()
    vignette(c, .28)
def s_beach(c, t, u, d):
    """The camera goes along: a beach, a lifeguard chair, seven swans in a row."""
    k = ease(ramp(t, S0('n4g') + 6.9, A('n4g', 38) + .5)); px = 1500 * k
    lake6(c, t, 'eve6', hz=380, seed=3, px=px * .25, clouds=((200, 170, 520, 60, 2, 6), (1300, 110, 620, 70, 3, 5))); c.save(); c.translate(-px, 0); shore6(c, 'eve6', 760, 40, 2, -60, 4000)
    with light_('eve6'):
        c.save(); c.translate(300, 880); c.rotate(.05); line(c, [(0, 40), (0, -430)], 34, inkk()); line(c, [(0, 40), (0, -430)], 17, Q('F4EBDD')); [(c.new_path(), c.move_to(0, -470), c.curve_to(-230 + 115 * i, -450, -290 + 116 * i, -360, -290 + 116 * i, -300), c.line_to(-174 + 116 * i, -300), c.curve_to(-174 + 116 * i, -360, -115 + 115 * i, -450, 0, -470), c.close_path(), c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, Q('E8505B' if i % 2 == 0 else 'FFF6E9'), 11, inkk())) for i in range(5)]; heap6(c, -200, 200, -424, 70, 95, None, 9); c.restore()
        rr(c, 470, 860, 330, 36, 14); fill_stroke(c, Q('3E8EE0'), 11, inkk()); line(c, [(500, 870), (440, 720)], 26, inkk()); line(c, [(500, 870), (440, 720)], 13, Q('3E8EE0')); heap6(c, 480, 790, 862, 50, 96, None, 8)
        chair6(c, 1120, 940, 640); [swan6(c, 1640 + 262 * i, 930 + 5 * math.sin(i * 2), 300, i + 1, t, None, .8, tilt=.02 * math.sin(i * 1.7), bury=.35, blink=1 if (t * .7 + i * .37) % 3 < .12 else 0) for i in range(7)]
    c.restore(); vignette(c, .28)
def s_eight(c, t, u, d):
    """Seven, and seven again. The last one has a hook on its beak, and no frost."""
    k = pop(t, A('n4g', 41) - .06, .3)
    with Look(c, cam(u, d, 960, 1000), 560, cam(u, d, 1.0, 1.06)):
        lake6(c, t, 'eve6', hz=360, seed=3, px=600); shore6(c, 'eve6', 740, 40, 2)
        with light_('eve6'):
            [swan6(c, 210 + 560 * i, 930, 620, n, t, None, .8, bury=.25, look=1.5 if i == 1 and k > .3 else 0, blink=1 if (t * .7 + i * .37) % 3 < .12 else 0) for i, n in enumerate((6, 7))]; swan6(c, 1370, 930, 620, 7, t, None, .8, bury=.25, hook=True)
        [(c.save(), c.translate(x, 838), c.scale(q, q), c.new_path(), c.arc(0, 0, 74, 0, 7), c.set_source_rgb(*SUN), c.set_line_width(15), c.stroke(), c.restore()) for x, q in ((915, pop(t, A('n4g', 39))), (1515, k)) if q > .02]
    vignette(c, .3)
def s_stops(c, t, u, d):
    """The plow at the stand, and a man who takes his time."""
    k = ease(u / .8)
    with Look(c, 960, 540, cam(u, d, 1.0, 1.05)):
        lake6(c, t, 'eve6', hz=400, seed=3, px=300); shore6(c, 'eve6', 800, 40, 4)
        with light_('eve6'):
            plow_front(c, lerp(480, 420, k), 850, lerp(560, 600, k), t, .7); stand6(c, 1360, 960, 900, t, counterhim(t, (-.8, .1), 'happy' if t > A('n4h', 5) else 'calm', hands=((-1.5, 2.0), (1.7, .1 + .15 * math.sin(t * 12)) if t > A('n4h', 5) else (1.5, 2.0))), lamp=.9)
            driver6(c, 890, 985, 560, t, hands=((-.20, .28), (.13, .06)) if t > A('n4h', 5) else None, look=(.8, 0), mood='smile' if t > A('n4h', 5) else 'calm')
    vignette(c, .28)
def s_looks(c, t, u, d):
    """The boots. He looks at them for a very long time."""
    with Look(c, 960, cam(u, d, 540, 560), cam(u, d, 1.0, 1.10)):
        lake6(c, t, 'eve6', hz=330, seed=3, px=900, cover=.6); shore6(c, 'eve6', 720, 30, 3)
        with light_('eve6'):
            q = math.sin(t * 1.5); dbust6(c, 960, 430, 158, t, mood='grim', look=(q * 1.3, 1.5), blink=1 if (u % 2.1) > 1.98 else 0, tilt=.05 * q); shift = .5 + .5 * math.sin(t * 5.2) if u > 1.1 else 0
            for k in (-1, 1): x = 960 + k * 500; dy = -34 * shift * (k > 0); line(c, [(x + k * 10, 620 + dy), (x + k * 70, -60)], 214, inkk()); line(c, [(x + k * 10, 620 + dy), (x + k * 70, -60)], 170, Q('3A3F70')); soft(c, x, 905, 230, 36, (.1, .08, .3), .4); boot29(c, x, 912 + dy, 430, .98, 1.0, k, 0, 'ribbon' if k > 0 else 'yellow', 0, t)
    vignette(c, .4)
def s_size(c, t, u, d):
    """What size are those? Ten. Why? Just asking."""
    with Look(c, cam(u, d, 980, 940), 520, cam(u, d, 1.03, 1.08)):
        lake6(c, t, 'eve6', hz=400, seed=3, px=300); shore6(c, 'eve6', 860, 40, 4)
        with light_('eve6'):
            stand6(c, 1560, 1130, 1500, t, counterhim(t, (-.9, .3), 'calm', talk_=talk('n4i', t) * .9, tilt=-.04 if t > A('n4i', 1) else 0), lamp=.9, cone=False); dbust6(c, 560, 420, 176, t, mood='calm', look=(.8, .5) if t < A('n4i', 0) else (-.9, .1) if t > S0('d3') else (.8, 0), talk=max(talk('d2', t), talk('d3', t)) * .9, blink=1 if A('d3', 1) + .5 < t < A('d3', 1) + .62 else 0)
    vignette(c, .3)
def onchair6(c, t, bino=True, **k):
    """Him up there, in the units of the chair: he sits on the board at y -.60, his feet hang down."""
    c.save(); c.rectangle(-1, -2, 2, 1.41); c.clip(); c.translate(0, -.90); c.scale(.001, .001); bust(c, 0, 0, 86, t, hands=((-.95, 1.35), (.95, 1.35)) if bino else None, **{**dict(mood='calm', look=(-.6, .2), halo=False), **k}); (binoc6(c, 0, 118, 150) if bino else None); c.restore()
    for j in (-1, 1): sw = .010 * math.sin(t * 2.1 + j); line(c, [(j * .065, -.585), (j * .072 + sw, -.40)], .062, inkk()); line(c, [(j * .065, -.585), (j * .072 + sw, -.40)], .034, Q('3A3F70')); rr(c, j * .072 + sw - .036 + j * .010, -.43, .076, .062, .022); fill_stroke(c, Q('C88462'), .014, inkk())
def s_947(c, t, u, d):
    """9:47. He sits where a lifeguard sits."""
    k = pop(t, S0('n4j'), .25)
    with Look(c, 960, 540, cam(u, d, 1.02, 1.08)):
        lake6(c, t, 'four6', hz=430, seed=3, moon=(330, 210, 44, .30)); shore6(c, 'four6', 900, 40, 2)
        with light_('four6', .78):
            chair6(c, 1380, 1000, 760, who=lambda c: onchair6(c, t)); [swan6(c, 300 + 190 * i, 985, 230, i + 5 if i < 3 else 7, t, None, .8, bury=.3) for i in range(3)]
        text(c, '9:47', 620, 560, 330 * k + .01, SUN_L, stroke=30 * k) if k > .02 else None
    vignette(c, .42)
def s_empty(c, t, u, d):
    """No houses. No lights. Nobody."""
    q = sum(ease((t - A('n4j', i) + .16) / .42) for i in (12, 14, 16)); lake6(c, t, 'four6', hz=470, seed=3, px=-780 + 300 * q + 12 * u, trees=1.0); c.save(); c.translate(0, 6 * math.sin(t * 1.9)); bino6(c); c.restore()
def s_there(c, t, u, d):
    """And then there it is."""
    a = A('n4j', 19) - .05; k = pop(t, a, .45, 1.2); r = 190 * k
    lake6(c, t, 'four6', hz=470, seed=3, px=120 + 6 * u)
    if k > .02: ball6(c, 960, 700, max(4, r), t, 214 * k, a=clamp((t - a) / .15), k=1 + .9 * math.exp(-(t - a) * 4)); glow(c, 960, 560, 900 * math.exp(-(t - a) * 3), SUN_L, .5 * math.exp(-(t - a) * 3)) if t > a else None
    c.save(); c.translate(0, 5 * math.sin(t * 1.9)); bino6(c); c.restore()
def s_middle(c, t, u, d):
    """Right in the middle, and it is snowing on it."""
    with Look(c, 960, 560, cam(u, d, 1.0, 1.30)):
        lake6(c, t, 'four6', hz=400, seed=3, px=120, aur=.25); ball6(c, 960, 830, 360, t, 420)
    vignette(c, .45)
def s_here(c, t, u, d):
    """Here there are only stars."""
    with Look(c, 960, 540, cam(u, d, 1.0, 1.05)):
        lake6(c, t, 'four6', hz=620, seed=5, trees=1.4)
        with light_('four6', .80): bust(c, 760, 520, 170, t, hands=((-1.0, 3.2), (2.15, .75 + .03 * math.sin(t * 3))), bends=(1, -1), mood='calm', look=(.8, .4) if u > .5 else (.2, -1))
        glow(c, 1500, 640, 420, SUN, .14)
    vignette(c, .4)
def s_onlythere(c, t, u, d):
    with Look(c, cam(u, d, 960, 990), 540, cam(u, d, 1.0, 1.08)):
        lake6(c, t, 'four6', hz=430, seed=3, moon=(300, 170, 40, .30), aur=.25); ball6(c, 1220, 720, 190, t, 220); shore6(c, 'four6', 930, 40, 2)
        with light_('four6', .74): chair6(c, 420, 1010, 520, who=lambda c: (c.save(), c.translate(0, -.60), c.scale(1, 1), back6(c, 0, .16, .62, t, ribbon=False), c.restore()))
    vignette(c, .42)
# ---------------- night three ----------------
def drill6(c, x, y, s, spin=0.0, depth=0.0):
    """A hand drill for ice. x, y: where it touches the ice; s: its length."""
    ink = inkk(); c.save(); c.translate(x, y + depth * s * .30); c.scale(s, s); line(c, [(0, -.34), (0, -.98)], .050, ink); line(c, [(0, -.34), (0, -.98)], .024, Q('C4CCE4')); k = math.cos(spin)
    line(c, [(0, -.62), (.16 * k, -.62), (.16 * k, -.78), (0, -.78)], .050, ink); line(c, [(0, -.62), (.16 * k, -.62), (.16 * k, -.78), (0, -.78)], .024, Q('E8505B')); c.new_path(); c.arc(0, -1.0, .062, 0, 7); fill_stroke(c, Q('E8505B'), .028, ink)
    c.new_path(); c.move_to(-.085, -.34); c.line_to(.085, -.34); c.line_to(.085, -.02); c.line_to(0, .03); c.line_to(-.085, -.02); c.close_path(); fill_stroke(c, Q('8FA3C8'), .026, ink); c.save(); c.rectangle(-.085, -.34, .17, .36); c.clip(); [line(c, [(-.10, -.40 + .10 * i + (spin * .032) % .10), (.10, -.33 + .10 * i + (spin * .032) % .10)], .024, Q('E9F1FF')) for i in range(6)]; c.restore(); c.restore()
def chips6(c, x, y, t, s=1.0, n=14, col=(1, 1, 1)):
    R = random.Random(8)
    for i in range(n): v = (t * 1.7 + R.random()) % 1; a = R.uniform(-2.7, -.45); q = 150 * s * R.uniform(.5, 1.2); X, Y = x + math.cos(a) * q * v, y + math.sin(a) * q * v * 1.2 + 190 * s * v * v; c.save(); c.translate(X, Y); c.rotate(v * 7 + i); c.rectangle(-7 * s, -5 * s, 14 * s, 10 * s); fillc(c, mix(col, rgb('BFE4F2'), R.random()), 1 - v ** 3); c.restore()
def vesthim(c, x, y, s, t, lit=1.0, **k): return SE.herov(c, x, y, s, lit=lit, **k)
def gear6(c, x, y, s, t):
    """A sled with what one takes along."""
    ink = inkk(); c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.move_to(.62, -.30); c.curve_to(.60, -.02, .48, 0, .36, 0); c.line_to(-.56, 0); c.set_source_rgb(*ink); c.set_line_width(.075); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve(); c.set_source_rgb(*Q('E8505B')); c.set_line_width(.040); c.stroke(); rr(c, -.52, -.20, .92, .10, .04); fill_stroke(c, Q('C99A6A'), .03, ink); rr(c, -.44, -.52, .40, .32, .05); fill_stroke(c, Q('2B7FD0'), .03, ink); c.new_path(); c.arc(.18, -.36, .16, 0, 7); fill_stroke(c, Q('F6F1E6'), .03, ink); c.new_path(); c.arc(.18, -.36, .07, 0, 7); fill_stroke(c, Q('E8505B'), .03, ink); c.restore()
def s_first(c, t, u, d):
    """By day, with everything one needs."""
    ph = t * 5.6; k = u / d; x = lerp(820, 1050, k)
    with Look(c, cam(u, d, 960, 1000), 560, cam(u, d, 1.04, 1.0)):
        lake6(c, t, 'day6', hz=400, seed=3, sun=(1500, 170, 42), clouds=((260, 170, 560, 70, 2, 8), (980, 120, 420, 52, 4, 6)))
        with light_('day6'):
            c.save(); c.translate(0, -8); stand6(c, 330, 520, 250, t); chair6(c, 640, 516, 120); [swan6(c, 730 + 62 * i, 516, 76, min(7, i + 1), t, None, .8, bury=.3) for i in range(8)]; c.restore()
            line(c, [(x - 120, 760), (x - 205, 830), (x - 300, 872)], 9, inkk()); line(c, [(x - 120, 760), (x - 205, 830), (x - 300, 872)], 4, Q('F4E3C2')); gear6(c, x - 420, 905, 230, t); soft(c, x, 935, 130, 18, (.1, .3, .45), .5)
            vesthim(c, x, 930, 470, t, feet=TIw(ph), mood='smug', look=(.6, 0), hands=((-.24, -.12), (.17, .10))); c.save(); c.translate(x + 92, 736); c.rotate(.9); drill6(c, 0, 150, 330); c.restore()
    vignette(c, .25)
def s_tell(c, t, u, d):
    """Where, and when back: the driver writes it down."""
    k = ease(u / .4)
    with Look(c, 960, 540, cam(u, d, 1.0, 1.05)):
        lake6(c, t, 'day6', hz=330, seed=3, cover=.4); shore6(c, 'day6', 760, 30, 3)
        with light_('day6'):
            dbust6(c, 470, 400, 170, t, mood='calm', look=(.6, .6)); c.save(); c.translate(1150, lerp(760, 500, k)); c.rotate(.045 + .01 * math.sin(t * 2)); ink = inkk(); rr(c, -420, -350, 840, 740, 30); fill_stroke(c, Q('A5683F'), 18, ink); rr(c, -372, -300, 744, 660, 14); fill_stroke(c, Q('FFF8E8'), 9, ink); rr(c, -120, -392, 240, 92, 26); fill_stroke(c, Q('C9D2E8'), 14, ink)
            for a, s_, yy, sz, col in ((A('n3a', 17) - .1, 'WHERE', -190, 58, '2B7FD0'), (A('n3a', 19) - .15, 'middle of the lake', -78, 84, INK), (A('n3a', 21) - .05, 'BACK BY', 80, 58, '2B7FD0'), (A('n3a', 24) - .10, '4 PM', 236, 150, 'E8354A')):
                q = clamp((t - a) / .35)
                if q > .01: n = max(1, int(len(s_) * q + .5)); text(c, s_[:n], -318, yy, sz, Q(col), font='Schoolbell' if s_[0] not in 'WB' else 'Lilita One', align='l')
            c.new_path(); c.arc(-404, 180, 62, 0, 7); fill_stroke(c, Q('7A5646'), 16, ink); c.restore()
    vignette(c, .28)
def s_vest(c, t, u, d):
    """The life jacket, and one hole after the other."""
    k = A('n3a', 30) - .1; hole = clamp((t - k) / 1.7)
    if t < k:
        with Look(c, 960, 520, cam(u, d, 1.0, 1.05)):
            lake6(c, t, 'day6', hz=380, seed=3, px=300, clouds=((260, 170, 560, 70, 2, 8),)); q = punch(max(0, t - A('n3a', 27)), .05) if t > A('n3a', 27) else 1
            with Cam(c, q, 960, 520): SE.bustv(c, 960, 420, 150, t, mood='smug', look=(.2, .1), hands=((-.55, 1.75), (.55, 1.75)))
    else:
        with Look(c, cam(u, d, 960, 990), 560, 1.05):
            lake6(c, t, 'day6', hz=360, seed=3, px=500, clouds=((260, 150, 560, 70, 2, 8),))
            with light_('day6'):
                [(oval(c, 1010 - 190 * i, 905 - 6 * i, 40, 11), fillc(c, Q('1E5A80')), soft(c, 1010 - 190 * i, 916 - 6 * i, 74, 14, (1, 1, 1), .5)) for i in range(1, 5)]; vesthim(c, 1130, 925, 520, t, facing=-1, mood='calm', look=(-.5, .7), hands=((-.24, -.02 + .03 * math.sin(t * 9)), (-.21, .10 + .03 * math.cos(t * 9))), lean=-.10); drill6(c, 1010, 900, 330, t * 9, hole * .6); chips6(c, 1010, 890, t, .8)
    vignette(c, .25)
def inches6(c, x, y0, y1, words, k, col=PAPER, side=1):
    """A bracket that says how thick it is."""
    if k <= .02: return
    y1 = lerp(y0, y1, clamp(k)); [line(c, P_, w, q) for w, q in ((22, INK), (10, col)) for P_ in ([(x, y0), (x, y1)], [(x - 22, y0), (x + 22, y0)], [(x - 22, y1), (x + 22, y1)])]; kk = min(1.1, k); c.save(); c.translate(x + side * 40, (y0 + y1) / 2); c.scale(kk, kk); text(c, words, 0, 30, 88, col, stroke=15, align='l' if side > 0 else 'r'); c.restore()
THK = lambda x: lerp(150, 300, ease((x - 1500) / 260))
def s_four8(c, t, u, d):
    """Clear ice, four inches. White ice, eight."""
    k = ease(ramp(t, A('n3b', 11) - .25, A('n3b', 11) + .8)); px = 980 * k
    with Look(c, 960, 540, cam(u, d, 1.0, 1.03)):
        lake6(c, t, 'day6', hz=260, cover=.4, seed=4, px=px * .4); c.save(); c.translate(-px, 0)
        def on(c):
            wk = ramp(t, A('n3b', 11) - .25, A('n3b', 11) + 1.1); x = lerp(560, 1960, ease(wk)); ph = x * .05; soft(c, x, 505, 100, 14, (.1, .3, .45), .5); vesthim(c, x, 504, 380, t, feet=TIw(ph) if 0 < wk < 1 else None, mood='happy' if A('n3b', 5) < t < A('n3b', 11) - .2 else 'calm', look=(.4, .6), hands=((-.15, .19), (.16, .12)))
        P = OC['day6']; top = [(x, 500 + 2 * math.sin(x * .02)) for x in range(-60, 3200, 20)]; bot = [(x, 500 + THK(x) + 5 * math.sin(x * .017 + 1)) for x in range(-60, 3200, 20)]; poly(c, bot + [(3200, H + 40), (-60, H + 40)]); grad(c, 0, 560, 0, H, ((0, '2E8FB4'), (.4, '15628E'), (1, '0A3560'))); c.fill(); R = random.Random(6)
        for i in range(14): x = 60 + 240 * i; c.new_path(); c.move_to(x, 500 + THK(x)); c.line_to(x + 70, 500 + THK(x)); c.line_to(x - 60, H); c.line_to(x - 240, H); c.close_path(); fillc(c, (.75, .95, 1), .06 + .02 * math.sin(t * .9 + i))
        fishy6(c, 700 + 90 * math.sin(t * .5), 860, 60, t, 1 if math.cos(t * .5) > 0 else -1); poly(c, top + bot[::-1]); g = cairo.LinearGradient(0, 500, 0, 650); g.add_color_stop_rgb(0, *rgb('E8FAFF')); g.add_color_stop_rgb(1, *rgb('8FD0E6')); c.set_source(g); c.fill(); c.save(); poly(c, top + bot[::-1]); c.clip(); [line(c, [(x, 510 + y), (x + 50, 510 + y + 20)], 4, (1, 1, 1), .45) for x, y in [(R.uniform(-60, 1500), R.uniform(0, 110)) for _ in range(26)]]; c.new_path(); c.move_to(1560, 480); [c.line_to(1560 + 22 * math.sin(i * 2.2), 480 + 40 * i) for i in range(1, 10)]; c.line_to(3200, 900); c.line_to(3200, 480); c.close_path(); fillc(c, 'F4F8FC'); [(c.new_path(), c.arc(R.uniform(1600, 3100), R.uniform(515, 780), R.uniform(4, 13), 0, 7), c.set_source_rgba(*rgb('9DB8CE'), .9), c.set_line_width(3), c.stroke()) for _ in range(120)]; c.restore(); line(c, top, 9, INK); line(c, bot, 8, INK, .85)
        [heap6(c, x, x + q, 501, h_, i + 70, rgb('FFFFFF')) for i, (x, q, h_) in enumerate([(R.uniform(-40, 3000), R.uniform(80, 240), R.uniform(8, 20)) for _ in range(20)])]; on(c)
        inches6(c, 1010, 500, 650, '4 INCHES', pop(t, A('n3b', 0), .3)); text(c, 'CLEAR ICE', 300, 600, 66, INK) if t > A('n3b', 3) - .1 else None; inches6(c, 2330, 500, 800, '8 INCHES', pop(t, A('n3b', 19) - .05, .3)); text(c, 'WHITE ICE', 1990, 670, 66, INK) if t > A('n3b', 11) + .3 else None; c.restore()
    vignette(c, .22)
def s_never(c, t, u, d):
    """The sign that says so goes through."""
    a = A('n3b', 28) + .30; k = clamp((t - a) / .55); q = ease(k)
    with Look(c, 960, 540 + (8 * math.exp(-(t - a) * 8) * noise(t * 11) if t > a else 0), cam(u, d, 1.0, 1.06)):
        lake6(c, t, 'day6', hz=380, seed=3, px=700)
        with light_('day6'):
            cracks6(c, 1110, 850, 520, clamp((t - A('n3b', 24)) / .9), 5, 9, .32, 9); c.save(); c.rectangle(0, 0, W, 852 + 8); c.clip(); c.translate(1110, 850 + 640 * q * q + 26 * k); c.rotate(.02 + .22 * q); line(c, [(0, 20), (0, -330)], 36, inkk()); line(c, [(0, 20), (0, -330)], 18, Q('C99A6A')); rr(c, -300, -560, 600, 260, 26); fill_stroke(c, Q('39B56A'), 18, inkk()); text(c, 'THIS ICE IS', 0, -462, 72, Q(PAPER)); text(c, '100% SAFE', 0, -350, 108, Q(PAPER)); c.restore()
            if k > .1: oval(c, 1110, 856, 210 * ease(k * 2), 44 * ease(k * 2)); fillc(c, Q('17587E')); [puff(c, 1110 + (i - 5) * 40, 850 - 260 * math.sin(math.pi * clamp((k - .1) * 1.2)) * (.4 + .6 * math.sin(i * 2.1) ** 2), 16, Q('E6F7FC'), .9 * (1 - k)) for i in range(11)]
            SE.bustv(c, 440, 450, 140, t, mood='calm' if k <= .1 else 'shock', look=(.9, .2 + .5 * k), hands=((-1.0, 3.2), (1.0, 3.2)))
    vignette(c, .28)
def s_circle(c, t, u, d):
    """From straight above: a round patch of new snow in the middle of old ice."""
    with Look(c, cam(u, d, 960, 1040), 540, cam(u, d, 1.0, 1.12)): top6(c, t, 'day6', 0, 100 + 20 * u, 40, 2, ring=(1160, 520, 330)); himtop5(c, lerp(180, 600, u / d), 590, 170, -.06, t * .9, t)
    vignette(c, .4)
PATH3 = [(1160, 540), (1330, 470), (1560, 380), (1900, 250), (2300, 100)]
def s_start(c, t, u, d):
    """Bare feet, and before the first one there is nothing."""
    k = clamp((t - A('n3c', 16)) / 2.6)
    with Look(c, cam(u, d, 1190, 1240), 500, cam(u, d, 1.55, 1.36)):
        top6(c, t, 'day6', 0, 180, 40, 2, ring=(1160, 520, 330)); trail6(c, PATH3, 30, 100, 100, .06 + .60 * k, tod='day6', persp=False, gap=.30); q = pop(t, A('n3c', 27) - .05, .3)
        if q > .02: c.save(); c.translate(1090, 560); c.scale(q, q); c.new_path(); c.set_dash([26, 20]); c.arc(0, 0, 92, 0, 7); c.set_source_rgb(*rgb('E8354A')); c.set_line_width(12); c.stroke(); c.set_dash([]); text(c, 'START', 0, 160, 62, rgb('E8354A'), stroke=13, stroke_col=PAPER); c.restore()
        himtop5(c, 800, 720, 118, -.42, 0, t)
    vignette(c, .4)
def s_straight(c, t, u, d):
    """Straight to the road, to an empty place."""
    k = clamp(u / 1.8); PT = [(700, 1060), (790, 860), (900, 700), (990, 580), (1040, 500), (1060, 462)]
    with Look(c, cam(u, d, 960, 1030), cam(u, d, 540, 480), cam(u, d, 1.0, 1.42)):
        lake6(c, t, 'day6', hz=410, seed=3, road=(1100, 2200), clouds=((260, 170, 560, 70, 2, 8),)); trail6(c, PT, 60, 12, 100, .12 + .88 * k, tod='day6', y0=460, y1=1060); g = pop(t, A('n3d', 8) - .05, .3); a = .55 + .45 * math.sin(t * 6)
        if g > .02: c.save(); c.translate(1070, 398); c.scale(g * .15, g * .15); c.set_dash([60, 40]); [(poly(c, P_), c.set_source_rgba(*rgb('E8354A'), .55 + .45 * a), c.set_line_width(26), c.set_line_join(cairo.LINE_JOIN_ROUND), c.stroke()) for P_ in ([(-480, -60), (-480, -300), (-380, -500), (60, -500), (190, -300), (480, -240), (480, -60)],)]; [(c.new_path(), c.arc(x, -50, 92, 0, 7), c.stroke()) for x in (-280, 280)]; c.set_dash([]); c.restore()
    vignette(c, .28)
def s_none(c, t, u, d):
    """All of them point the same way."""
    with Look(c, cam(u, d, 930, 1000), 540, 1.0):
        top6(c, t, 'day6', .35, 300, 180, 3); O_ = trail6(c, [(-80, 640), (500, 560), (1100, 520), (2050, 430)], 40, 130, 130, 1, tod='day6', persp=False, gap=.30); himtop5(c, 620 + 210 * u / d, 850, 170, -.35 + .5 * math.sin(t * 2.2), t * .5, t)
        for i in range(7):
            q = pop(t, S0('n3d') + 3.75 + i * .10, .2); x = 180 + 260 * i; y = lerp(610, 440, i / 7) - 170
            if q > .02: c.save(); c.translate(x, y); c.rotate(-.08); c.scale(q, q); [(line(c, P_, w_, cc)) for w_, cc in ((40, INK), (20, SUN)) for P_ in ([(-62, 0), (62, 0)], [(20, -44), (66, 0), (20, 44)])]; c.restore()
    vignette(c, .35)
def road_end6(c, t, tod='day6', y=560):
    """Where the road goes over the creek: a pipe in the bank, and water that comes out of it under the ice."""
    ink = inkk(); poly(c, [(1500, y + 60), (1560, y - 130), (W + 200, y - 150), (W + 200, H + 40), (1640, H + 40), (1590, y + 240)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q('7C6A72'), 14, ink); heap6(c, 1520, W + 200, y - 122, 60, 88, None, 10); c.new_path(); c.arc(1660, y + 130, 88, 0, 7); fill_stroke(c, Q('9AA6BE'), 18, ink); c.new_path(); c.arc(1660, y + 130, 60, 0, 7); fillc(c, Q('12283E')); line(c, [(1600, y - 160), (1600, y - 270)], 16, ink); line(c, [(1760, y - 170), (1760, y - 280)], 16, ink); line(c, [(1560, y - 262), (W + 40, y - 280)], 26, ink); line(c, [(1560, y - 262), (W + 40, y - 280)], 13, Q('DCE3F2'))
THIN = lambda x: lerp(140, 46, ease((x - 700) / 620))
def s_creek(c, t, u, d):
    """The creek under the road eats the ice from below."""
    with Look(c, cam(u, d, 900, 1130), 560, cam(u, d, 1.0, 1.12)):
        def on(c): soft(c, 470, 565, 90, 12, (.1, .3, .45), .5); vesthim(c, 470, 562, 360, t, mood='calm' if t < A('n3e', 13) else 'scared', look=(.8, .5), hands=((-.15, .19), (.15, .19))); trail6(c, [(610, 556), (1010, 548), (1480, 540)], 40, 62, 62, 1, tod='day6', y0=500, y1=600); road_end6(c, t)
        cut6(c, t, 'day6', 560, THIN, on=on, creek=1.0, hz=280)
        q = pop(t, A('n3e', 14) - .05, .3)
        for i in range(3):
            if q > .02: v = (t * .9 + i / 3) % 1; x = 1560 - 420 * v; [line(c, [(x + 30, 700 - s_ * 26), (x, 700), (x + 30, 700 + s_ * 26)], w, col, math.sin(math.pi * v)) for w, col in ((26, INK), (13, PAPER)) for s_ in (-1, 1)]
    vignette(c, .25)
def s_drill2(c, t, u, d):
    """One more hole, and the ruler."""
    k = clamp((t - A('n3e', 20) - .1) / 1.1); r_ = pop(t, A('n3e', 25) - .08, .3)
    with Look(c, cam(u, d, 1050, 1080), cam(u, d, 470, 480), cam(u, d, 1.30, 1.45)):
        def on(c): soft(c, 1010, 565, 90, 12, (.1, .3, .45), .5); vesthim(c, 1000, 562, 370, t, mood='scared' if r_ > .1 else 'calm', look=(.6, .9), hands=((.18, .02 + .03 * math.sin(t * 9) * (k < 1)), (.21, .12 + .03 * math.cos(t * 9) * (k < 1))), lean=.08, crouch=.2); (drill6(c, 1090, 556, 250, t * 11 * (k < 1), k * .30), chips6(c, 1090, 552, t, .6)) if k < 1 else None; road_end6(c, t)
        cut6(c, t, 'day6', 560, lambda x: lerp(140, 46, ease((x - 500) / 420)), on=on, creek=1.0, hz=280, holes=[(1090, k)]); inches6(c, 1170, 560, 606, '2 INCHES', r_, SUN)
    vignette(c, .3)
def s_somebody(c, t, u, d):
    """He stops. The footprints do not."""
    PT = [(860, 1010), (960, 850), (1080, 700), (1180, 590), (1240, 520), (1262, 488)]
    with Look(c, cam(u, d, 960, 1060), cam(u, d, 545, 500), cam(u, d, 1.0, 1.24)):
        lake6(c, t, 'day6', hz=420, seed=6, road=(1200, 2600)); c.save(); c.translate(1290, 446); [(c.new_path(), c.arc(0, 0, r, 0, 7), fill_stroke(c, q, 6, INK)) for r, q in ((24, rgb('9AA6BE')), (14, rgb('12283E')))]; c.restore(); soft(c, 1270, 590, 330, 90, rgb('1E5A80'), .55); soft(c, 1240, 700, 260, 60, rgb('1E5A80'), .35); trail6(c, PT, 60, 14, 104, 1, tod='day6', y0=480, y1=1010)
        with light_('day6'):
            for x, y, s_ in ((520, 900, 1.0), (1500, 880, .95)): c.save(); c.translate(x, y); c.scale(s_, s_); [line(c, [(0, 20), (0, -190)], w, q) for w, q in ((20, inkk()), (10, Q('E8505B')))]; poly(c, [(0, -190), (92, -160), (0, -126)]); fill_stroke(c, Q('E8505B'), 9, inkk()); c.restore()
            line(c, [(520, 760), (1010, 800), (1500, 745)], 12, inkk()); line(c, [(520, 760), (1010, 800), (1500, 745)], 5, Q(SUN))
        back = 1; c.save(); c.translate(640, 1000); SE.backview(c, 0, 0, 150, t) if hasattr(SE, 'backview') else back6v(c, 0, 20, 420, t); c.restore()
    vignette(c, .3)
def back6v(c, x, y, s, t):
    with light_('day6'): back6(c, x, y, s, t, ribbon=False, look=.05 * math.sin(t * 1.4))
def bedroom6(c, t, awake=0.0, ping=0.0, look=(0, 0), mood='calm', z=1.0):
    """Where he sleeps: under the counter, between tubs of vanilla, and the window on the lake."""
    with Look(c, 960, 540, z):
        lake6(c, t, 'moon6', hz=330, seed=3, moon=(1380, 150, 40, .4)); rr_hole6(c, 560, 60, 900, 400, 26, '3A5A74'); [line(c, [(x, 0), (x, H)], 6, rgb('2A4660'), .8) for x in list(range(60, 560, 120)) + list(range(1520, 1960, 120))]
        with light_('moon6', .82):
            rr(c, 540, 40, 940, 440, 34); c.set_source_rgb(*inkk()); c.set_line_width(26); c.stroke(); rr(c, 540, 40, 940, 440, 34); c.set_source_rgb(*Q('F4F0E6')); c.set_line_width(11); c.stroke(); rr(c, 500, 470, 1020, 40, 14); fill_stroke(c, Q('F4F0E6'), 12, inkk())
            for i, (x, y) in enumerate(((110, 700), (330, 700), (110, 500), (1590, 700), (1800, 700), (1700, 500), (330, 500))): rr(c, x - 100, y, 200, 188, 22); fill_stroke(c, Q('FFF6E9'), 13, inkk()); c.rectangle(x - 92, y + 62, 184, 70); fillc(c, Q('F3C766')); text(c, 'VANILLA', x, y + 113, 42, Q('8A5A3A')); rr(c, x - 108, y - 16, 216, 34, 14); fill_stroke(c, Q('E8505B'), 11, inkk())
            c.rectangle(-20, 890, W + 40, 240); fillc(c, Q('8A6A54')); line(c, [(-20, 890), (W + 20, 890)], 12, inkk()); rr(c, 470, 740, 1000, 210, 90); fill_stroke(c, Q('5A6AC0'), 16, inkk())
            rr(c, 1170, 640, 320, 150, 66); fill_stroke(c, Q('FFF8EE'), 14, inkk()); k = awake; head(c, lerp(1290, 1240, k), lerp(690, 560, k), 112, tilt=lerp(1.15, 0, k), blink=1 if k < .1 else 0, mood=mood, look=look, halo=False)
            q = [(420, 930), (440, 740), (620, lerp(720, 690, k)), (900, lerp(700, 640, k)), (1130, lerp(740, 660, k)), (1240, lerp(790, 740, k)), (1300, 850), (1330, 960), (420, 960)]; poly(c, q); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q('E8505B'), 16, inkk()); [line(c, [(lerp(460, 1300, v), 950), (lerp(480, 1220, v), lerp(740, 760, v) - 40 * math.sin(math.pi * v))], 8, Q('FFF6E9'), .8) for v in (.2, .4, .6, .8)]
            if k > .5: [(c.new_path(), c.arc(1240 + s_ * 80, 720, 30, 0, 7), fill_stroke(c, Q(EMBER), 11, inkk())) for s_ in (-1, 1)]
def rr_hole6(c, x, y, w, h, r, col):
    c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(-300, -300, W + 600, H + 600); rr(c, x, y, w, h, r); fillc(c, col); c.restore()
def s_wakes(c, t, u, d):
    a = PINGS[0][0]; k = ease((t - a - .05) / .22); bedroom6(c, t, k, 0, (0, -.6) if k > .5 else (0, 0), 'shock' if k > .5 else 'calm', cam(u, d, 1.0, 1.06)); (glow(c, 1000, 260, 700 * (1 + (t - a)), rgb('CFF2FF'), .6 * math.exp(-(t - a) * 5)) if t > a else None); vignette(c, .5)
SONG = [((380, 620), 0, 1), ((1380, 900), 1, -1), ((860, 720), 2, 1), ((1500, 700), 3, -1), ((520, 860), 4, 1), ((1120, 640), 5, 1)]
def singcracks(c, t, k=1.0):
    """Every note runs along a crack as light."""
    for (P0, i, dr), (a, g, x, _) in zip(SONG, PINGS):
        v = (t - a) / .85
        if 0 < v < 2.4:
            R = random.Random(i + 20); x, y = P0; w_ = clamp((y - 430) / 600); P = [(x, y)]
            for j in range(13): x += dr * R.uniform(50, 130) * (.5 + w_); y += R.uniform(-22, 24) * (.3 + w_); P.append((x, y))
            m = max(2, int(14 * clamp(v))); f = 1 - clamp((v - .8) / 1.6); Q_ = P[:m]; line(c, Q_, 46 * g, rgb('9FE8FF'), .18 * f); line(c, Q_, 20 * g, rgb('CFF6FF'), .45 * f); line(c, Q_, 8 * g + 2, (1, 1, 1), .95 * f); glow(c, *Q_[-1], 210 * g, rgb('CFF6FF'), .8 * f); [line(c, [Q_[j], (Q_[j][0] + R.uniform(-60, 60), Q_[j][1] + R.uniform(-26, 26))], 4, (1, 1, 1), .7 * f) for j in range(2, m, 3)]
            [(c.new_path(), c.save(), c.translate(*P0), c.scale(1, .24), c.arc(0, 0, 90 + 520 * v * (.6 + .4 * j), 0, 7), c.restore(), c.set_source_rgba(.85, .97, 1, .55 * f * (1 - .3 * j)), c.set_line_width(7), c.stroke()) for j in range(2)]
def s_sings(c, t, u, d):
    with Look(c, 960, 540, cam(u, d, 1.0, 1.07)):
        lake6(c, t, 'moon6', hz=410, seed=3, moon=(1240, 190, 58, .75), clouds=((300, 160, 560, 60, 2, 5),)); singcracks(c, t)
    vignette(c, .42)
def s_stretch(c, t, u, d):
    """What it is: the ice grows and shrinks, and that is a string being tuned."""
    a, b, e = A('n3f', 11), A('n3f', 13), A('n3f', 17); s_ = 1 + .05 * math.sin((t - a) * 5) * (t > a - .1); cold = t < b - .1
    with Look(c, 960, 540, cam(u, d, 1.04, 1.0)):
        def on(c): pass
        cut6(c, t, 'moon6', 560, lambda x: 120 + 14 * math.sin(x * .004 + t * 2.2), creek=0, hz=330, crack=0); col = rgb('8FD8FF') if cold else rgb('FFB27A')
        for k in (-1, 1): x = 960 + k * (560 + 70 * (s_ - 1) / .05); [line(c, P_, w, q) for w, q in ((46, INK), (24, col)) for P_ in ([(x - k * 190, 620), (x, 620)], [(x - k * 70, 560), (x, 620), (x - k * 70, 680)])]
        q = pop(t, a - .05)
        if q > .02: c.save(); c.translate(430, 330); c.scale(q, q); thermo(c, 0, -90, 190, .18 if cold else .62, None); text(c, 'COLDER' if cold else 'WARMER', 70, 28, 88, col, stroke=16, align='l'); c.restore()
        if t > A('n3f', 20) - .1: cracks6(c, 1000, 600, 520, clamp((t - A('n3f', 20) + .1) / .5), 7, 7, .35, 10)
        if t > A('n3f', 23) - .1: [note5(c, [(700 + 180 * i, 520 - 60 * i), (760 + 180 * i, 360 - 50 * i)], t, a=clamp((t - A('n3f', 23)) / .2)) for i in range(0)]; [notes6(c, 1060 + 190 * i, 440 - 46 * i - 60 * clamp(t - A('n3f', 23)), 60, i, clamp((t - A('n3f', 23) - .1 * i) / .25), rgb('CFF6FF')) for i in range(3)]
    vignette(c, .35)
def notes6(c, x, y, s, i=0, a=1.0, col=PAPER, rot=0.0):
    """One note one can see."""
    if a <= .02: return
    c.save(); c.translate(x, y); c.rotate(-.1 + .12 * math.sin(i * 2.3) + rot); c.scale(s / 50, s / 50)
    for w, q in ((13, INK), (0, col)):
        c.save(); c.rotate(-.35); oval(c, 0, 0, 17, 12); c.restore(); (c.set_source_rgba(*q, a), c.set_line_width(w * 1.4), c.stroke() if w else c.fill()); line(c, [(15, -4), (15, -62)], 6 + w, q, a); (line(c, [(15, -62), (34, -46), (34, -32)], 7 + w, q, a) if i % 2 == 0 else None)
    c.restore()
def humnotes(c, t, notes, xy, s=44, who=None, up=170, col=(rgb('FFC23D'), rgb('CFE4FF'))):
    """Every note that is hummed rises from the one who hums it."""
    for i, (a, d_, n, w) in enumerate(notes):
        if who is not None and w != who: continue
        v = (t - a) / 1.5
        if 0 <= v < 1: x, y = xy[w]; notes6(c, x + 26 * math.sin(i * 2.1) + 40 * v, y - up * v - (n - 62) * 7, s * (.6 + .4 * min(1, v * 6)), i, (1 - ease((v - .6) / .4)), col[w])
def s_hum(c, t, u, d):
    """From very far away, somebody hums along."""
    with Look(c, cam(u, d, 960, 1010), cam(u, d, 540, 500), cam(u, d, 1.0, 1.30)):
        lake6(c, t, 'moon6', hz=430, seed=3, moon=(420, 180, 50, .75)); ball6(c, 1240, 545, 62, t, 72, k=1 + .3 * max([math.exp(-(t - a) * 3) for a, _, _, w in H_NIGHT if w == 1 and t > a] + [0])); humnotes(c, t, H_NIGHT, {0: (1130, 480), 1: (1262, 470)}, 24, None, 110); shore6(c, 'moon6', 960, 40, 2)
        with light_('moon6', .80): bback6(c, 590, 640, 120, t, tilt=.10 * ease((t - Z('n3g', 6)) / .5), up=(0, 0))
    vignette(c, .45)
def s_know(c, t, u, d):
    """His face. Lakes don't do that."""
    k = ease((t - A('n3h', 0)) / .3)
    with Look(c, 960, 500, cam(u, d, 1.0, 1.14)):
        lake6(c, t, 'moon6', hz=330, seed=9, cover=.8)
        with light_('moon6', .66): stand6(c, 420, 860, 620, t, lan=1)
        bust(c, 1000, 490, 196, t, mood='calm' if k < .5 else 'shock', look=(.5, -.2), tilt=-.05 * (1 - k), hands=((-1, 3.4), (1, 3.4)))
    vignette(c, .5)
def s_song(c, t, u, d):
    """That night, in the car: he makes it up, so that he won't fall asleep."""
    N_ = phrase(A('n3h', 5), HA, 0) + phrase(A('n3h', 5) + 3.6, HA2, 0); on = max([math.sin(math.pi * clamp((t - a) / q)) if a <= t < a + q else 0 for a, q, _, _ in N_] + [0])
    with Look(c, 960, 540, cam(u, d, 1.02, 1.12)):
        incar6(c, t, 'three6', .45, (690, 300, .9), lambda c: bust(c, 960, 520, 150, t, mood='tired' if t < A('n3h', 17) else 'woozy', look=(-.5, -.2), talk=.35 * on, tilt=.06 * math.sin(t * 2.6), hands=((-1.1, 2.7), (1.1, 2.7))), sn=.8, clock_='3:15'); humnotes(c, t, N_, {0: (1130, 420)}, 50, None, 190)
    vignette(c, .5)

# ---------------- night two ----------------
def s_raise(c, t, u, d):
    q = pose6(t); p = pose6(t + LEAD)
    with Look(c, 1000, 560, cam(u, d, 1.0, 1.04)):
        lake6(c, t, 'aur6', hz=360, aur=1.0, seed=3); ball6(c, 1290, 790, 330, t, 400, **far_pose(t, LEAD)); shore6(c, 'aur6', 1010, 40, 5)
        with light_('aur6', .74): bback6(c, 560, 590, 132, t, up=(q['l'], q['r']), wag=q['wag'], tilt=.05)
    vignette(c, .42)
def stage6(c, t, x0=520, x1=1400, y=900, s=440, rad=310, zoom=1.0, zx=960):
    """Both of them on one line of ice, he on the left, the light on the right."""
    q = pose6(t); p = pose6(t + LEAD)
    with Look(c, zx, 560, zoom):
        lake6(c, t, 'aur6', hz=420, aur=1.0, seed=3)
        def flat(c, x, turn, f):      # turning round: narrow, then the other side
            k = math.cos(turn * 2 * math.pi); c.save(); c.translate(x, 0); c.scale(max(.10, abs(k)), 1); c.translate(-x, 0); f(k > 0); c.restore()
        fp = far_pose(t, LEAD); up = fp.pop('up'); tr = p.get('turn', 0)
        ball6(c, x1, y - 6, rad, t, s * .94, up=up, face=1 if math.cos(tr * 2 * math.pi) >= 0 else -1, **fp); (dizzy6(c, x1 + 20, y - 6 - s * 1.02, 74, t + .3, p['dizzy']) if p['dizzy'] > .05 else None)
        with light_('aur6', .80):
            def me(front):
                w = lerp(.30, -.32, q['r']), lerp(.30, -.32, q['l'])
                if front: back6(c, x0, y, s, t, q['ph'], (q['l'], q['r']), q['wag'], hop=q['hop'], lean=q['lean'])
                else: soft(c, x0, y + 4, s * .22, s * .03, (.02, .02, .08), .45); frontme6(c, x0, y - q['hop'] * s, s, t, q)
            flat(c, x0, q.get('turn', 0), me)
        (dizzy6(c, x0, y - s * 1.0, 78, t, q['dizzy']) if q['dizzy'] > .05 else None)
def frontme6(c, x, y, s, t, q, mood='calm'):
    """Him from the front, whole, small."""
    r = s * .185; ink = inkk(); w = s * .050; hip, sh = (x, y - s * .30), (x + q['lean'] * s, y - s * .55); f = math.sin(q['ph'])
    for j in (-1, 1): h = max(0, j * f); fx, fy = x + j * s * .070, y - h * s * .06; line(c, [(x + j * s * .055, hip[1]), (fx, fy - s * .05)], s * .100, ink); line(c, [(x + j * s * .055, hip[1]), (fx, fy - s * .05)], s * .052, Q('3A3F70')); rr(c, fx - s * .055, fy - s * .10, s * .110, s * .10, s * .03); fill_stroke(c, Q('C88462'), s * .020, ink)
    line(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)], s * .235, ink); line(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)], s * .190, Q(TEAL)); [line(c, [(sh[0] + j * s * .055, sh[1] + s * .02), (sh[0] + j * s * .06, hip[1])], s * .030, Q(SUN)) for j in (-1, 1)]
    for j, u in ((-1, q['r']), (1, q['l'])): arm6(c, (sh[0] + j * s * .085, sh[1] + s * .055), (lerp(sh[0] + j * s * .150, sh[0] + j * s * .27, u), lerp(sh[1] + s * .245, sh[1] - s * .24, u)), w, j, TEAL, bend=1 if u < .5 else -1)
    head(c, sh[0], y - s * .745, r, mood='woozy' if q['dizzy'] > .3 else mood, halo=False)
def s_hop(c, t, u, d): stage6(c, t, zoom=cam(u, d, 1.0, 1.03)); vignette(c, .42)
def s_spin(c, t, u, d): stage6(c, t, 560, 1360, 900, 480, 320, cam(u, d, 1.04, 1.10)); vignette(c, .42)
def s_dance(c, t, u, d):
    """The worst dance, twice."""
    stage6(c, t, 500, 1400, 910, 480, 390, cam(u, d, 1.0, 1.04)); vignette(c, .42)
def s_better(c, t, u, d):
    """Better, by a year of practice."""
    k = pop(t, A('n2c', 12) + .1, .3)
    with Look(c, 960, 560, cam(u, d, 1.0, 1.06)):
        lake6(c, t, 'aur6', hz=420, aur=1.25, seed=3); [(c.save(), c.new_path(), c.move_to(960 + j * 620, -60), c.line_to(960 + 330 * math.sin(t * 1.6 + j) - 210, 900), c.line_to(960 + 330 * math.sin(t * 1.6 + j) + 210, 900), c.close_path(), fillc(c, SUN_L, .10), c.restore()) for j in (-1, 1)]
        v = (t - A('n2c', 11)) / STEP6; tw_ = math.sin(math.pi * v); jp = clamp((t - A('n2c', 14)) / 1.1); spin = ease(jp) * 3; ball6(c, 1230, 910, 480, t, 540, k=1.1, up=.08 * abs(math.sin(math.pi * v)) + .14 * math.sin(math.pi * jp), lan=(.10 + .24 * math.sin(math.pi * v + 1), -.42), free=(-.30, -.10 - .18 * abs(tw_)), feet=((-.07 - .16 * max(0, tw_), -.20 * max(0, tw_)), (.07 + .16 * max(0, -tw_), -.20 * max(0, -tw_))), face=1 if math.cos(spin * math.pi) >= 0 else -1, lean=.5 * tw_)
        a = A('n2c', 11) + .02; q = pop(t, a); q2 = pop(t, a + .22)      # what the jury says
        if q > .02: c.save(); c.translate(350, 330); c.scale(q, q); rr(c, -250, -78, 500, 156, 40); c.set_source_rgba(*INK, .82); c.fill(); head(c, -168, 6, 46, mood='sad', halo=False); starpoly(c, -60, 4, 34, SUN); c.restore()
        if q2 > .02: c.save(); c.translate(350, 530); c.scale(q2, q2); rr(c, -250, -78, 500, 156, 40); c.set_source_rgba(*INK, .82); c.fill(); lantern6(c, -168, -46, 100, 1, t, 0, .6); [starpoly(c, -84 + 74 * i, 4, 34 * k_, SUN, 1, .12 * math.sin(t * 5 + i)) for i in range(5) for k_ in [pop(t, a + .30 + .10 * i, .22)] if k_ > .03]; c.restore()
    vignette(c, .42)
def s_stopp(c, t, u, d):
    """It stops, and it points."""
    k = ease((t - T_POINT) / .20); z = 1 + .14 * ease((t - T_POINT + .1) / 1.2)
    with Look(c, lerp(960, 1010, ease(u / d)), 560, z):
        lake6(c, t, 'aur6', hz=360, aur=.7, seed=3); ball6(c, 1270, 850, 390, t, 480, free=(lerp(-.14, -.315, k), lerp(.24, -.02, k)), lan=(.13, -.20)); shore6(c, 'aur6', 1010, 40, 5)
        with light_('aur6', .74): bback6(c, 470, 610, 136, t, tilt=.05 * math.sin(t * .8), up=(.0, .0))
    vignette(c, .5)
def s_behind(c, t, u, d):
    """Not at him."""
    k = ease((t - A('n2e', 10) + .1) / .35)
    with Look(c, 960, 500, cam(u, d, 1.02, 1.20)):
        c.set_source_rgb(*rgb('0A1020')); c.paint(); grad(c, 0, 0, 0, H, ((0, '0A1226'), (1, '16283A'))); c.paint(); [flat_pine(c, x, 1010, 700 + 90 * math.sin(i * 2), rgb('0C1A2A'), i) for i, x in enumerate(range(-60, 2060, 180))]; glow(c, 960, 900, 800, SUN, .14)
        bust(c, 960, 500, 205, t, mood='scared', look=(lerp(0, .95, k), lerp(-.1, 0, k)), spark=1.0, shiver=.5, hands=((-1, 3.4), (1, 3.4)))
    vignette(c, .7)
def s_turn(c, t, u, d):
    """Very slowly: the world goes round behind him."""
    k = ease(ramp(t, A('n2f', 1), A('n2f', 4) + .5)); px = 2700 * k; lake6(c, t, 'aur6', hz=430, aur=.8, seed=3, px=px * .30)
    ball6(c, 1420 - px, 640, 120, t, 140) if px < 1700 else None; c.save(); c.translate(-px, 0); shore6(c, 'aur6', 840, 40, 2, -60, 4700)
    with light_('aur6', .74): chair6(c, 2150, 900, 520); [swan6(c, 2500 + 230 * i, 900, 260, 6 if i == 0 else 7, t, None, .8, bury=.3) for i in range(2)]; stand6(c, 3560, 960, 900, t, lan=1)
    c.restore(); bust(c, 760, 500, 184, t, mood='scared', look=(lerp(-.6, 1.0, ramp(k, .1, .5)), 0), spark=.9, shiver=.3, hands=((-1, 3.4), (1, 3.4))); vignette(c, .5)
def s_hook(c, t, u, d):
    """A lantern on a hook. And a sign that says when they are open."""
    wall6(c, t, 'aur6', .62); z = cam(u, d, 1.0, 1.28)
    with Look(c, cam(u, d, 960, 990), cam(u, d, 540, 500), z):
        with light_('aur6', .74):
            line(c, [(1150, 1200), (1150, 180)], 62, inkk()); line(c, [(1150, 1200), (1150, 180)], 36, Q('C99A6A')); line(c, [(1150, 214), (980, 214), (980, 262)], 26, inkk()); lantern6(c, 980, 262, 330, 0, t, .05 * math.sin(t * 1.9)); rr(c, 1230, 520, 480, 380, 24); fill_stroke(c, Q('FFF6E9'), 17, inkk()); text(c, "WE'RE OPEN", 1470, 628, 80, Q('E8505B')); text(c, 'WHEN THE', 1470, 728, 68, Q(INK)); text(c, 'LIGHT IS ON', 1470, 826, 72, Q(INK)); heap6(c, 1236, 1704, 520, 46, 26, None, 9)
        glow(c, 958, 480, 60, SUN, .55 * (.5 + .5 * math.sin(t * 2.2)) * ease((u - 1.2) / 1.5))
    vignette(c, .6)
SHOTS_A = [(0, s_open), (S1('h1') + .10, s_wave), (S0('h3') - .05, s_again), (S0('h4') - .12, s_copy), (S0('title') - .20, s_title),
           (CS[4], cardshot(4, 'eve6')), (S0('n4b') - .10, s_died), (A('n4b', 16) - .06, s_fieldlight), (S0('n4c') - .10, s_story), (A('n4c', 7) - .06, s_slides), (A('n4c', 20) - .06, s_four), (A('n4c', 28) - .06, s_dawn), (S0('n4d') - .06, s_asks), (S0('d1') - .08, s_nobody), (A('d1', 1) - .04, s_islake), (S0('n4e') - .10, s_prints), (A('n4e', 20) - .10, s_bare),
           (S0('n4g') - .15, s_arrive), (A('n4g', 12) - .06, s_stand), (A('n4g', 24) - .06, s_beach), (A('n4g', 39) - .08, s_eight), (S0('n4h') - .08, s_stops), (A('n4h', 8) - .06, s_looks), (S0('d2') - .08, s_size), (S0('n4j') - .20, s_947), (A('n4j', 6) - .06, s_empty), (A('n4j', 17) - .10, s_there), (S0('n4k') - .10, s_middle), (A('n4k', 9) - .06, s_here), (A('n4k', 13) - .06, s_onlythere),
           (CS[3], cardshot(3, 'eve6')), (A('n3a', 2) - .06, s_first), (A('n3a', 13) - .06, s_tell), (A('n3a', 25) - .06, s_vest), (S0('n3b') - .10, s_four8), (A('n3b', 22) - .08, s_never), (S0('n3c') - .10, s_circle), (A('n3c', 12) - .08, s_start), (S0('n3d') - .10, s_straight), (A('n3d', 11) - .08, s_none), (S0('n3e') - .10, s_creek), (A('n3e', 20) - .08, s_drill2), (A('n3e', 27) - .08, s_somebody),
           (S0('n3f') - .12, s_wakes), (PINGS[1][0] - .06, s_sings), (A('n3f', 9) - .08, s_stretch), (S0('n3g') - .12, s_hum), (A('n3g', 7) - .06, s_know), (A('n3h', 4) - .06, s_song),
           (CS[2], cardshot(2, 'aur6', .80)), (S0('n2b') - .12, s_raise), (A('n2b', 7) - .06, s_hop), (A('n2b', 12) - .10, s_spin), (S0('n2c') - .10, s_dance), (A('n2c', 11) - .06, s_better), (S0('n2e') - .10, s_stopp), (A('n2e', 7) - .06, s_behind), (S0('n2f') - .12, s_turn), (A('n2f', 5) - .10, s_hook)]
