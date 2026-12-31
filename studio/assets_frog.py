"""Set pieces for Night 52 (a frog in Alaska thinks that Kyle is doing great). Everything is seen from the height of a wood frog: leaves as big as cars, boots like houses, faces far up.
The floor of a birch wood in October and in April (`floor52`, `trunk52`, `leaf52`, leaves that whirl up `whirl52`), the frog from the front with any face, any place for its hands and ice that climbs from its toes to its eyes (`frog52`), in a mitten (`fmit52`), cut open with heart and lungs (`xray52`), and the leaf on which it gives its points (`score52`).
Kyle from Night 16, now in shorts: his head with teeth that chatter (`khead52`), all of him walking or falling (`kfull52`), sitting at a trunk (`ksit52`), his legs from the frog's point of view (`legs52`) and his two knees, which have faces (`knee52`). Two people in one sleeping bag (`burrito52`), a phone as big as a billboard (`bigphone52`), ice that grows over the whole picture (`iced52`), the same place all winter long (`winter52`)."""
import rig
from assets_walk import *
from assets_dud import kyle_head, HOOD, VEST, HAIRK, SKK, rrect_
from assets_elbert import sarw50, sil50
from assets_poles import side26
from assets_shell import lamp46

HZ52 = 905
TOD52 = {
 'night': dict(sky=(('060A2A', 0), ('0E1A58', .42), ('26408F', .80), ('4470BC', 1)), far=('1A2F72', '14235A'), bark='B9C6F2', barks='6C80CC', mark='151D50', soil=('2A3580', '0C1140'), lit=.60, tint=(.12, .16, .46)),
 'spring': dict(sky=(('5FB2EA', 0), ('9AD6F4', .45), ('D9F0E6', .80), ('FFF3CC', 1)), far=('9CC79A', '7FB07E'), bark='FFFDF6', barks='DCD6E6', mark='4A4460', soil=('B7C46A', '6F8440'), lit=1.0, tint=(1, 1, 1)),
 'winter': dict(sky=(('050A2C', 0), ('0C2262', .42), ('2C5AA6', .80), ('7FB4E2', 1)), far=('6F92D0', '4E70B6'), bark='D6E2FF', barks='8FA6E0', mark='1C2860', soil=('DCEBFF', '8FB0EA'), lit=.55, tint=(.12, .18, .46)),
}
LEAFC = ('F7BE34', 'F2A02E', 'E8742A', 'D8443A', 'B4304A', 'C98A3C', 'F0D05A', '9C5A3A')
# ---------------- leaves ----------------
def leafpath52(c, kind):
    if kind == 'aspen': path(c, ('M', 0, .46), ('C', .56, .50, .72, .02, .40, -.26), ('C', .22, -.42, .08, -.46, 0, -.64), ('C', -.08, -.46, -.22, -.42, -.40, -.26), ('C', -.72, .02, -.56, .50, 0, .46), 'Z')
    elif kind == 'cran': path(c, ('M', 0, .48), ('C', .20, .46, .30, .38, .36, .26), ('L', .46, .28), ('C', .50, .12, .58, 0, .74, -.14), ('C', .54, -.16, .40, -.14, .27, -.06), ('C', .26, -.28, .16, -.48, 0, -.72), ('C', -.16, -.48, -.26, -.28, -.27, -.06), ('C', -.40, -.14, -.54, -.16, -.74, -.14), ('C', -.58, 0, -.50, .12, -.46, .28), ('L', -.36, .26), ('C', -.30, .38, -.20, .46, 0, .48), 'Z')
    elif kind == 'birch':
        P = [(0, .50)]; n = 7
        for i in range(1, n + 1): u = i / n; w = .40 * math.sin(math.pi * (.18 + .80 * u) ** .92) + .02; P += [(w + .055, .50 - 1.12 * u + .05), (w - .01, .50 - 1.12 * u)]
        P.append((0, -.70)); poly(c, P + [(-a, b) for a, b in P[::-1]])
    else: path(c, ('M', 0, .60), ('C', .24, .34, .22, -.30, 0, -.72), ('C', -.22, -.30, -.24, .34, 0, .60), 'Z')      # willow
def leaf52(c, x, y, s, rot=0.0, kind='aspen', col='F7BE34', lit=1.0, sq=1.0, ink=None, lw=.045, vein=True, tint=None, a=1.0, hole=None):
    """One leaf. sq: how flat it lies; hole(c): something cut out of it."""
    q = mt(col, lit); ink = ink or mink(lit); c.save(); c.translate(x, y); c.scale(1, sq); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    line(c, [(0, .44), (.03, .70), (.09, .92)], lw * 1.3, ink, a); leafpath52(c, kind)
    if lw: c.set_source_rgba(*q, a); c.fill_preserve(); c.set_source_rgba(*ink, a); c.set_line_width(lw); c.stroke()
    else: fillc(c, q, a)
    if vein:
        v = mix(q, ink, .34); line(c, [(0, .44), (0, -.52)], .028, v, a)
        for i, b in enumerate((.26, .04, -.18)): w = (.34, .32, .20)[i] * (.62 if kind == 'willow' else 1); [line(c, [(0, b), (k * w, b - .20)], .020, v, a) for k in (-1, 1)]
        leafpath52(c, kind); c.save(); c.clip(); c.new_path(); c.save(); c.translate(-.24, -.10); c.rotate(.5); c.scale(.16, .42); c.arc(0, 0, 1, 0, 7); c.restore(); fillc(c, (1, 1, 1), .13 * a * lit); c.restore()
    if hole: hole(c)
    c.restore()
def _litter52(g, R, P, w, h, hz, n, kinds, cols, y0=0.0, y1=1.0, bare=None):
    """Leaves on the ground from far to near."""
    for i in range(n):
        u = (y0 + (y1 - y0) * (i + R.random()) / n); y = hz + 8 + (h - hz + 60) * u ** 1.55; z = clamp((y - hz) / (h - hz)); s = 11 + 250 * z ** 1.18; x = R.uniform(-60, w + 60)
        if bare and bare(x, y): continue
        k = R.choice(kinds); col = R.choice(cols); l = P['lit'] * (.60 + .40 * z) * R.uniform(.82, 1.12); leaf52(g, x, y, s * R.uniform(.72, 1.15), R.uniform(0, 6.3), k, mix(rgb(col), P['tint'], .30 * (1 - z) if P['lit'] < .9 else .0), l, .40 + .10 * z, lw=.050 if s > 40 else 0, vein=s > 34)
def _pines52(g, w, hz, P, seed=3):
    R = random.Random(seed)
    for j, (n, a, b) in enumerate(((26, 150, 250), (17, 240, 400))):
        for i in range(n): pine(g, (i + R.uniform(.1, .9)) * w / n, hz + 14 + 10 * j, R.uniform(a, b), rgb(P['far'][j]), i + 40 * j)
def trunk52(g, x, w, P, y1=1010, seed=1, y0=-40, roots=True, lw=9, lit=1.0):
    """A birch, from the ground up and out of the picture."""
    R = random.Random(seed); ink = rgb(P['mark']); L_ = [(x - w * (.50 + .05 * math.sin(i * .9 + seed)), lerp(y1, y0, i / 9)) for i in range(10)]; RR = [(x + w * (.50 + .05 * math.sin(i * .8 + seed * 2)), lerp(y1, y0, i / 9)) for i in range(10)]
    def shape():
        g.new_path()
        if roots: g.move_to(x - w * .98, y1 + 24); g.curve_to(x - w * .66, y1 - 4, x - w * .55, y1 - 60, *L_[1])
        else: g.move_to(*L_[0])
        [g.line_to(*p) for p in L_[1:]]; [g.line_to(*p) for p in RR[::-1][:-1]]
        if roots: g.curve_to(x + w * .55, y1 - 60, x + w * .70, y1 - 4, x + w * 1.02, y1 + 24); g.curve_to(x + w * .5, y1 + 44, x - w * .5, y1 + 44, x - w * .98, y1 + 24)
        else: g.line_to(*RR[0])
        g.close_path()
    g.set_line_join(cairo.LINE_JOIN_ROUND); shape(); g.set_source_rgb(*mt(P['bark'], lit)); g.fill_preserve(); g.set_source_rgb(*ink); g.set_line_width(lw); g.stroke(); g.save(); shape(); g.clip(); lgrad(g, x - w * .5, 0, x + w * .5, 0, ((0, P['barks'], 0), (.55, P['barks'], .15), (1, P['barks'], .95))); g.paint()
    for i in range(int((y1 - y0) / max(20, w * .32))):
        y = y1 - 70 - i * w * .34 + R.uniform(-9, 9); xx = x + R.uniform(-.40, .40) * w; l_ = w * R.uniform(.14, .40); line(g, [(xx - l_ / 2, y), (xx + l_ / 2, y + R.uniform(-3, 3))], max(2.0, w * R.uniform(.022, .050)), ink, .85)
    for i in range(4): y = lerp(y1 - w * .8, y0 + w, (i + .3) / 4); k = (-1, 1)[i % 2]; xx = x + k * w * .50; poly(g, [(xx + k * 6, y - w * .20), (xx - k * w * .16, y - w * .07), (xx - k * w * .30, y + w * .01), (xx - k * w * .12, y + w * .05), (xx + k * 6, y + w * .16)]); g.set_source_rgb(*ink); g.fill()
    g.restore()
def flower52(c, x, y, s, t=0.0, lit=1.0, ph=0.0):
    """A pasque flower: purple, with fur on its stem, up as soon as the snow lets it."""
    ink = mink(lit); sw = .07 * math.sin(t * 1.6 + ph); c.save(); c.translate(x, y); c.rotate(sw); c.scale(s, s); line(c, [(0, 0), (.02, -.35), (0, -.72)], .11, ink); line(c, [(0, 0), (.02, -.35), (0, -.72)], .06, mt('8FB45A', lit))
    [line(c, [(0, -.30), (k * .16, -.42), (k * .26, -.38)], .045, mt('8FB45A', lit)) for k in (-1, 1)]
    for a in (-.62, .62, -.24, .24, 0): c.save(); c.translate(0, -.72); c.rotate(a); path(c, ('M', 0, .06), ('C', .13, -.06, .12, -.30, 0, -.42), ('C', -.12, -.30, -.13, -.06, 0, .06), 'Z'); fs48(c, mt('A47AE0', lit), .040, ink); c.restore()
    c.new_path(); c.arc(0, -.78, .075, 0, 7); fs48(c, mt('FFD24A', lit), .03, ink); c.restore()
def _floor52(tod, snow_=0.0):
    P = TOD52[tod]; W_, H_ = 1400, 2080
    def d(g):
        G = cairo.LinearGradient(0, 0, 0, HZ52 + 30); [G.add_color_stop_rgb(p, *rgb(q)) for q, p in P['sky']]; g.set_source(G); g.paint(); R = random.Random(52)
        if tod != 'spring': [(g.new_path(), g.arc(R.uniform(0, W_), 16 + 700 * R.random() ** 1.3, R.uniform(1.0, 3.0), 0, 7), fillc(g, (1, 1, 1), R.uniform(.25, .95))) for _ in range(130)]
        _pines52(g, W_, HZ52, P); g.rectangle(0, HZ52, W_, H_ - HZ52); lgrad(g, 0, HZ52, 0, H_, ((0, P['soil'][0]), (1, P['soil'][1]))); g.fill()
        for x, w, sd in ((120, 46, 3), (330, 34, 5), (1120, 40, 8), (1270, 58, 9)): trunk52(g, x, w, dict(P, bark=mix(rgb(P['bark']), rgb(P['far'][1]), .45), barks=mix(rgb(P['barks']), rgb(P['far'][1]), .45), mark=P['far'][1] if tod == 'night' else P['mark']), HZ52 + 12, sd, lw=4)
        if tod == 'night': _litter52(g, R, P, W_, H_, HZ52, 620, ('aspen', 'birch', 'cran', 'willow'), LEAFC)
        elif tod == 'spring':
            _litter52(g, R, P, W_, H_, HZ52, 170, ('aspen', 'birch', 'willow'), ('C79A6A', 'B98556', 'D8B07C', 'A8784E'))
            for i in range(150): u = (i + R.random()) / 150; y = HZ52 + 10 + (H_ - HZ52) * u ** 1.5; z = clamp((y - HZ52) / (H_ - HZ52)); x = R.uniform(-20, W_ + 20); h = 12 + 150 * z; [line(g, [(x + k * h * .10, y), (x + k * h * .16, y - h * .5), (x + k * h * R.uniform(.2, .42), y - h * R.uniform(.7, 1.0))], max(2, h * .055), rgb(R.choice(('7FA63C', '93BC4A', '6C9436')))) for k in (-1, 0, 1)]
            for x, y, w in ((250, 985, 210), (1090, 1010, 250), (760, 950, 130), (110, 1330, 240)): soft(g, x, y, w * 1.05, w * .24, rgb('6F8440'), .5); path(g, ('M', x - w, y + w * .05), ('C', x - w * .8, y - w * .22, x + w * .7, y - w * .26, x + w, y + w * .05), ('C', x + w * .6, y + w * .16, x - w * .6, y + w * .17, x - w, y + w * .05), 'Z'); fillc(g, 'F6FBFF'); path(g, ('M', x - w * .8, y + w * .07), ('C', x - w * .4, y + w * .13, x + w * .4, y + w * .13, x + w * .8, y + w * .07), ('C', x + w * .4, y + w * .17, x - w * .4, y + w * .17, x - w * .8, y + w * .07), 'Z'); fillc(g, 'BFD6F2')
        else:
            for i in range(26): y = HZ52 + 16 + i * i * 1.62; x = R.uniform(-100, W_); l_ = R.uniform(160, 380) * (1 + i * .05); g.set_line_cap(cairo.LINE_CAP_ROUND); g.set_source_rgba(1, 1, 1, .30); g.set_line_width(4 + i * .6); g.move_to(x, y); g.curve_to(x + l_ * .3, y - 16, x + l_ * .7, y - 12, x + l_, y + 6); g.stroke()
    return tex49('fl' + tod, W_, H_, d)
def aurora52(c, t, a=1.0, y0=250, cols=('5CFFB0', '58D8FF', 'B07CFF')):
    """Northern lights: curtains of thin bars that wander."""
    if a <= .01: return
    c.save(); c.set_operator(cairo.OPERATOR_ADD)
    for j, (dy, col) in enumerate(zip((0, 90, 40), cols)):
        for i in range(46):
            x = -40 + i * 26; b = y0 + dy + 60 * math.sin(x / 210 + t * .35 + j * 2.1) + 26 * math.sin(x / 74 - t * .5 + j); h = 190 + 90 * math.sin(x / 130 + j * 1.7 + t * .6); q = a * .20 * (.55 + .45 * math.sin(x / 47 + t * 1.3 + j * 2.6))
            if q > .01: g = cairo.LinearGradient(0, b - h, 0, b + 34); g.add_color_stop_rgba(0, *rgb(col), 0); g.add_color_stop_rgba(.75, *rgb(col), q); g.add_color_stop_rgba(1, *rgb(col), 0); c.set_source(g); c.rectangle(x, b - h, 27, h + 34); c.fill()
    c.restore()
def floor52(c, t=0.0, tod='night', dx=0.0, tree=(838, 236), aur=.8, warm=None, near=True, moon_=None):
    """The whole place, seen from the ground. tree: (x, width) of the big birch; warm: (x, y, r, a) of a lantern; near: dark leaves right in front of us."""
    c.set_source_surface(_floor52(tod), -160 + dx * .35, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    if tod != 'spring' and aur: c.save(); c.rectangle(-300, -300, 1700, HZ52 + 160); c.clip(); aurora52(c, t, aur); c.restore()
    if moon_: moon(c, moon_[0], moon_[1], moon_[2])
    if tod == 'spring': sun_(c, 232, 470, 62, t, .8)
    if tree: s = tex49(f'tk{tod}{tree[1]}', tree[1] * 3, 1240, lambda g: trunk52(g, tree[1] * 1.5, tree[1], TOD52[tod], 1140, 4, lw=11)); c.set_source_surface(s, tree[0] - tree[1] * 1.5 + dx, -92); c.paint()
    if warm: lampon52(c, *warm)
def lampon52(c, x, y, r, a=1.0):
    """Lantern light on everything around it."""
    spot49(c, x, y, r * 1.5, r * 1.2, rgb('FF9A3C'), .50 * a); spot49(c, x, y + r * .10, r * .8, r * .62, rgb('FFD27A'), .55 * a)
def front52(c, t=0.0, tod='night', lit=.42, y=1700, side=None):
    """Big leaves right in front of the lens, at the bottom of the picture."""
    for i, (x, dy, s, r, k, col) in enumerate(((40, 60, 330, .5, 'cran', 'B4304A'), (360, 210, 300, -1.2, 'aspen', 'E8942A'), (700, 170, 320, 2.2, 'birch', 'C96A2A'), (1050, 40, 340, -.6, 'aspen', 'D8443A'))): leaf52(c, x, y + dy, s, r + .02 * math.sin(t * .9 + i), k, col if tod != 'spring' else ('B98556', 'C79A6A', 'A8784E', 'B98556')[i], lit, .62, lw=.040)
def whirl52(c, x, y, u, n=16, r=420, seed=1, lit=.8, s=56, up=1.0):
    """Leaves that fly up when something falls into them. u: seconds since."""
    if u <= 0 or u > 1.9: return
    R = random.Random(seed)
    for i in range(n): b = -math.pi * R.uniform(.12, .88); v = R.uniform(.5, 1.1) * r * 2.1; X = x + math.cos(b) * v * (1 - math.exp(-u * 1.9)) / 1.4 + 26 * math.sin(u * 5 + i); Y = y + math.sin(b) * v * up * (1 - math.exp(-u * 2.4)) / 1.3 + 210 * u * u * .9; leaf52(c, X, Y, s * R.uniform(.6, 1.3), R.uniform(0, 6) + u * R.uniform(-6, 6), R.choice(('aspen', 'birch', 'cran')), R.choice(LEAFC), lit, .55 + .45 * math.sin(u * 7 + i) ** 2, lw=.055, a=1 - ramp(u, 1.3, 1.9))
# ---------------- the frog ----------------
FROG = dict(skin='CF9460', dark='A66C42', belly='F8E6C8', mask='3B2340', lip='FFF0D2', eye='FFD04A', pup='17142E', ink=None)
ICED = dict(skin='BFDDF6', dark='94BBE4', belly='EAF6FF', mask='7E9BD0', lip='FFFFFF', eye='F2FAFF', pup='B9D2F0', ink='5C7CBC')
def _frog52(c, P, t, lit, look, lid, blink, mouth, talk, hands, puff_, brow, part, wide, frozen):
    q = lambda k: mt(P[k], lit) if not frozen else rgb(P[k]); ink = rgb(P['ink']) if P['ink'] else mink(lit); lw = .034; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); H_ = hands or (None, None)
    def toes(x, y, k, n=3, l_=.13, w=.052):
        for ww, col in ((w + lw * 1.7, ink), (w, q('skin'))):
            for i in range(n): b = (.10 + .52 * i / max(1, n - 1)); line(c, [(x, y), (x + k * l_ * math.cos(b * 1.9 - .25), y + l_ * .36 * math.sin(b * 2.2 - .15))], ww, col)
    if part != 'head':
        for k in (-1, 1): toes(k * .43, -.035, k, 3, .22, .058); oval(c, k * .37, -.20, .235, .215, -k * .35); fs48(c, q('dark'), lw, ink); [line(c, [(k * (.27 + .11 * i), -.36 + .05 * i), (k * (.33 + .11 * i), -.24 + .05 * i)], .030, mix(q('dark'), ink, .45)) for i in (0, 1)]
        path(c, ('M', -.27, -.62), ('C', -.42, -.42, -.41, -.12, -.27, -.025), ('L', .27, -.025), ('C', .41, -.12, .42, -.42, .27, -.62), 'Z'); fs48(c, q('skin'), lw, ink); oval(c, 0, -.27, .225, .245); fillc(c, q('belly')); [line(c, [(-.10 + .02 * i, -.17 + .055 * i), (.10 - .02 * i, -.17 + .055 * i)], .012, mix(q('belly'), ink, .22)) for i in (0, 1)]
        for i, k in enumerate((-1, 1)):
            if H_[i]: continue
            A_ = [(k * .265, -.45), (k * .33, -.22), (k * .215, -.045)]; line(c, A_, .125, ink); line(c, A_, .125 - lw * 1.7, q('skin')); toes(k * .215, -.035, k, 4, .10, .040)
    pf = 1 + puff_; oval(c, 0, -.50, .29 * (1 + .25 * puff_), .125 * pf); fs48(c, q('belly'), lw, ink)
    def skull(): path(c, ('M', -.485, -.665), ('C', -.50, -.86, -.33, -.955, 0, -.955), ('C', .33, -.955, .50, -.86, .485, -.665), ('C', .45, -.53, .24, -.475, 0, -.475), ('C', -.24, -.475, -.45, -.53, -.485, -.665), 'Z')
    ey = -.905; [(c.new_path(), c.arc(k * .285, ey, .168, 0, 7), c.set_source_rgb(*ink), c.set_line_width(lw * 2), c.stroke()) for k in (-1, 1)]; skull(); c.set_source_rgb(*ink); c.set_line_width(lw * 2); c.stroke(); skull(); fillc(c, q('skin')); [(c.new_path(), c.arc(k * .285, ey, .168, 0, 7), fillc(c, q('skin'))) for k in (-1, 1)]
    c.save(); skull(); c.clip(); path(c, ('M', -.60, -.612), ('C', -.24, -.572, .24, -.572, .60, -.612), ('L', .60, -.40), ('L', -.60, -.40), 'Z'); fillc(c, q('lip')); [oval(c, x_, y_, r_, r_ * .75) or fillc(c, q('dark'), .8) for x_, y_, r_ in ((-.06, -.90, .030), (.07, -.875, .022), (.0, -.835, .018))]; c.restore()
    for k in (-1, 1): path(c, ('M', k * .045, -.700), ('C', k * .10, -.800, k * .16, -.905, k * .285, -1.045), ('C', k * .42, -1.03, k * .47, -.90, k * .497, -.72), ('C', k * .50, -.66, k * .47, -.635, k * .43, -.628), ('C', k * .30, -.640, k * .14, -.650, k * .045, -.700), 'Z'); c.save(); c.clip(); skull(); c.new_sub_path(); c.arc(k * .285, ey, .168, 0, 7); fillc(c, q('mask')); c.restore()      # the mask of a robber
    path(c, ('M', -.12, -.70), ('C', -.05, -.715, .05, -.715, .12, -.70), ('L', .10, -.66), ('C', .04, -.67, -.04, -.67, -.10, -.66), 'Z'); fillc(c, q('mask'))
    for k in (-1, 1):
        x_, r_ = k * .285, .118 * (1 + .16 * wide); c.new_path(); c.arc(x_, ey, r_, 0, 7); fs48(c, q('eye') if not frozen else rgb(P['eye']), lw * .8, ink); pr = r_ * (.60 - .16 * wide); px, py = x_ + look[0] * .042, ey + look[1] * .038
        if not frozen: oval(c, px, py, pr, pr * .92); fillc(c, rgb(P['pup'])); c.new_path(); c.arc(px + .024, py - .026, .021, 0, 7); fillc(c, (1, 1, 1)); c.new_path(); c.arc(px - .022, py + .024, .010, 0, 7); fillc(c, (1, 1, 1), .8)
        else: oval(c, px, py, pr * .8, pr * .74); fillc(c, rgb(P['pup']), .8)
        L_ = max(lid, blink)
        if L_ > .02:
            c.save(); c.new_path(); c.arc(x_, ey, r_, 0, 7); c.clip(); y_ = ey - r_ + 2 * r_ * L_; path(c, ('M', x_ - .3, ey - .3), ('L', x_ + .3, ey - .3), ('L', x_ + .3, y_ - k * brow * .05), ('L', x_ - .3, y_ + k * brow * .05), 'Z'); fillc(c, mix(q('skin'), q('mask'), .38)); line(c, [(x_ - .3, y_ + k * brow * .05), (x_ + .3, y_ - k * brow * .05)], lw * .75, ink); c.restore(); c.new_path(); c.arc(x_, ey, r_, 0, 7); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    [(oval(c, k * .046, -.765, .014, .010), fillc(c, ink)) for k in (-1, 1)]
    m = {'flat': 0.0, 'smile': .055, 'sad': -.050, 'proud': .075, 'oh': 0.0, 'calm': .020}.get(mouth, 0); y0 = -.605
    if talk > .06 or mouth == 'oh': o = .035 + .085 * talk if mouth != 'oh' else .07; w = .27 if mouth != 'oh' else .075; path(c, ('M', -w, y0 - m * .7), ('C', -w * .5, y0 + .012, w * .5, y0 + .012, w, y0 - m * .7), ('C', w * .7, y0 + o * 1.5, -w * .7, y0 + o * 1.5, -w, y0 - m * .7), 'Z'); fs48(c, '6A2338' if not frozen else P['mask'], lw * .8, ink); (oval(c, 0, y0 + o * .92, w * .45, o * .32), fillc(c, 'E8707A' if not frozen else P['dark'])) if mouth != 'oh' else None
    else: line(c, dense49([(-.335, y0 - m), (-.17, y0 + .012 + m * .25), (0, y0 + .024 + m * .45), (.17, y0 + .012 + m * .25), (.335, y0 - m)], 6), lw * .95, ink)
    for i, k in enumerate((-1, 1)):
        if H_[i]: hx, hy = H_[i]; e = joint(k * .265, -.45, hx, hy, .24, .24, -k); A_ = [(k * .265, -.45), e, (hx, hy)]; line(c, A_, .125, ink); line(c, A_, .125 - lw * 1.7, q('skin')); b0 = math.atan2(hy - e[1], hx - e[0]); [[line(c, [(hx, hy), (hx + .10 * math.cos(b0 + b), hy + .10 * math.sin(b0 + b))], ww, col) for b in (-.7, -.24, .24, .7)] for ww, col in ((.040 + lw * 1.6, ink), (.040, q('skin')))]
def icelevel52(c, y, w=1.5, seed=2):
    """The jagged edge up to which something is frozen (a clip)."""
    R = random.Random(seed); c.new_path(); c.move_to(-w, .4); c.line_to(-w, y); n = 22; [c.line_to(-w + 2 * w * i / n, y + R.uniform(-.035, .035) * (1 if i % 2 else -1)) for i in range(n + 1)]; c.line_to(w, .4); c.close_path()
def frog52(c, x, y, s, t=0.0, lit=.8, look=(0, 0), lid=.30, blink=0.0, mouth='flat', talk=0.0, hands=None, puff=0.0, brow=0.0, ice=0.0, tilt=0.0, part=None, wide=0.0, shadow=True, flip=1, squash=0.0, sparkle=1.0):
    """A wood frog from the front. x, y: the ground under it; s: how tall (its eyes are on top). lid: 0 wide awake, .3 as always, 1 shut; ice: 0 to 1, from the toes to the eyes; hands: two places in s (None: on the ground)."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s * flip * (1 + .16 * squash), s * (1 - .16 * squash))
    if shadow and part != 'head': oval(c, 0, .01, .62, .075); fillc(c, (0, 0, .06), .38)
    a = (c, None, t, lit, look, lid, blink, mouth, talk, hands, puff, brow, part, wide)
    if ice < .985: _frog52(c, FROG, *a[2:], False)
    if ice > .01:
        c.save()
        if ice < .985: icelevel52(c, .06 - 1.16 * ice); c.clip()
        _frog52(c, ICED, *a[2:], True); R = random.Random(8)
        for i in range(26): X, Y = R.uniform(-.5, .5), -R.uniform(0, 1.0); k = max(0, math.sin(t * 2.2 + i * 1.9)) ** 6 * sparkle; (line(c, [(X - .035 * k, Y), (X + .035 * k, Y)], .010, (1, 1, 1), .9), line(c, [(X, Y - .045 * k), (X, Y + .045 * k)], .010, (1, 1, 1), .9)) if k > .1 else None
        c.restore()
        if ice < .985: R = random.Random(2); w = .60; y_ = .06 - 1.16 * ice; line(c, [(-w + 2 * w * i / 14, y_ + R.uniform(-.03, .03)) for i in range(15)], .014, (1, 1, 1), 0.0)
    c.restore()
def score52(c, x, y, s, words='10', rot=0.0, lit=1.0, col='F7BE34', k=1.0, stick=True):
    """Its points, on a leaf. x, y: where the hand holds the stem."""
    if k <= .02: return
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s * k); line(c, [(0, .06), (.01, -.30)], .075, ink); line(c, [(0, .06), (.01, -.30)], .036, mt('8A5A3A', lit)); leaf52(c, .01, -.74, .92, 0, 'aspen', col, lit, 1.0, lw=.046, vein=False); w = tw(words, 100) / 100; z = min(.56, .80 / w); text(c, words, .01, -.60, z, ink); c.restore()
MITT = 'FF6438'
def mitten52(c, x, y, s, lit=1.0, back=False, flat=1.0):
    """His orange mitten, standing on its fingers, open at the top. back: only the inside behind whoever sits in it."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s * flat); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if back: path(c, ('M', -.36, -.62), ('C', -.36, -.78, .36, -.78, .36, -.62), ('L', .33, -.30), ('L', -.33, -.30), 'Z'); fs48(c, q('8E2E1E'), .036, ink); c.restore(); return
    path(c, ('M', .27, -.32), ('C', .44, -.46, .62, -.46, .64, -.30), ('C', .66, -.14, .48, -.05, .28, -.04), 'Z'); fs48(c, q(mix(rgb(MITT), INK, .10)), .036, ink)
    path(c, ('M', -.33, -.44), ('C', -.42, -.20, -.40, .02, -.18, .03), ('L', .18, .03), ('C', .40, .02, .42, -.20, .33, -.44), 'Z'); fs48(c, q(MITT), .036, ink); [line(c, dense49([(-.31 + .03 * i, -.29 + .11 * i), (0, -.25 + .11 * i), (.31 - .03 * i, -.29 + .11 * i)], 5), .016, mix(q(MITT), ink, .35)) for i in range(3)]
    path(c, ('M', -.40, -.62), ('C', -.20, -.54, .20, -.54, .40, -.62), ('C', .43, -.55, .43, -.47, .39, -.41), ('C', .20, -.33, -.20, -.33, -.39, -.41), ('C', -.43, -.47, -.43, -.55, -.40, -.62), 'Z'); fs48(c, q(mix(rgb(MITT), rgb('FFB070'), .45)), .036, ink); [line(c, dense49([(-.385, y_ - .012), (0, y_ + .062), (.385, y_ - .012)], 6), .014, mix(q(MITT), ink, .30)) for y_ in (-.555, -.490)]
    c.restore()
def fmit52(c, x, y, s, t=0.0, lit=1.0, deep=0.0, **k):
    """The frog in the mitten. s: how tall the mitten is; deep: how far down it sits."""
    mitten52(c, x, y, s, lit, True); c.save(); c.rectangle(x - s, y - s * 2.2, s * 2, s * 1.74); c.clip(); frog52(c, x, y + s * (-.175 + deep), s * .90, t, lit, part='head', shadow=False, **k); c.restore(); mitten52(c, x, y, s, lit); ink = mink(lit)
    if k.get('ice', 0) < .6 and deep < .1:
        for m in (-1, 1): [[line(c, [(x + m * s * .24 + dx * s, y - s * .60), (x + m * s * .24 + dx * s * 1.5, y - s * .50)], w, col) for dx in (-.055, 0, .055)] for w, col in ((s * .075, ink), (s * .040, mt(FROG['skin'], lit)))]
def heartshape52(c, x, y, s): path(c, ('M', x, y + s * .55), ('C', x - s * 1.05, y - s * .12, x - s * .50, y - s * .95, x, y - s * .38), ('C', x + s * .50, y - s * .95, x + s * 1.05, y - s * .12, x, y + s * .55), 'Z')
def xray52(c, x, y, s, t, ice=0.0, beat=0.0, breath_=0.0):
    """The frog with a window into its middle: lungs that go up and down, a heart that beats, until the ice comes by."""
    frog52(c, x, y, s, t, 1.0, lid=.30 if ice < .9 else .55, ice=ice, mouth='calm', shadow=False); c.save(); c.translate(x, y); c.scale(s, s); oval(c, 0, -.27, .235, .24); fs48(c, '1B2A66' if ice < .60 else '9CC4EE', .030, INK if ice < .35 else rgb('5C7CBC')); oval(c, 0, -.27, .22, .225); c.clip(); k = 1 + .16 * breath_; fz = ice > .52
    for m in (-1, 1): c.save(); c.translate(m * .115, -.285); c.scale(k, k); path(c, ('M', -m * .030, -.105), ('C', m * .065, -.13, m * .085, .06, m * .055, .105), ('C', m * .01, .13, -m * .04, .08, -m * .030, -.105), 'Z'); fs48(c, 'F59AB4' if not fz else 'E4F2FF', .016, INK if not fz else rgb('5C7CBC')); c.restore()
    z = .092 * (1 + .22 * beat); heartshape52(c, 0, -.245, z); fz = ice > .66; fs48(c, 'F0283C' if not fz else 'CFE6FF', .018, INK if not fz else rgb('5C7CBC')); (oval(c, -z * .38, -.245 - z * .32, z * .16, z * .12, -.6), fillc(c, (1, 1, 1), .85)); c.restore()

# ---------------- Kyle, in shorts ----------------
SHORTS, SOCK, SHOE = '3E5BC0', 'C4E84A', 'F6F2FF'
def khead52(c, x, y, r, t=0.0, look=(0, 0), mood='fine', chat=0.0, talk=0.0, blink=0.0, tilt=0.0, lit=1.0, cold=0.0, hat=0.0, hair=True, drool=0.0):
    """Kyle's head. mood: fine (nothing is wrong), chatter (his teeth; chat: 0 shut to 1 open), mumble, sleep, oh, grin. cold: a red nose and blue lips; hat: somebody has put one on him."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = .115; fs = lambda col, k=1.0: fill_stroke(c, q(col), lw * k, ink); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); lx, ly = look[0] * .12, look[1] * .09; skn = mix(rgb(SKK), rgb('B9C6EE'), .30 * cold)
    path(c, ('M', -.78, -.62), ('C', -1.12, -.2, -1.16, .60, -1.02, 1.26), ('L', -.86, 1.10), ('L', -.76, 1.38), ('L', -.60, 1.12), ('L', -.46, 1.30), ('L', -.40, .9), ('L', .40, .9), ('L', .46, 1.30), ('L', .60, 1.12), ('L', .76, 1.38), ('L', .86, 1.10), ('L', 1.02, 1.26), ('C', 1.16, .60, 1.12, -.2, .78, -.62), 'Z'); fs(HAIRK); [(poly(c, [(k * 1.02, 1.26), (k * .86, 1.10), (k * .76, 1.38), (k * .70, 1.24), (k * .94, .96)]), fillc(c, q('5A3A2E'))) for k in (-1, 1)]
    for k in (-1, 1): oval(c, k * .90, .12, .17, .24); fs(skn); oval(c, k * .91, .13, .07, .12); fillc(c, q(mix(rgb('E09A76'), rgb('FF5A5A'), .5 * cold)), .8)
    face_ = [('M', 0, -.98), ('C', .60, -.98, .90, -.60, .88, -.06), ('C', .87, .40, .84, .70, .62, .92), ('C', .40, 1.12, .20, 1.14, 0, 1.14), ('C', -.20, 1.14, -.40, 1.12, -.62, .92), ('C', -.84, .70, -.87, .40, -.88, -.06), ('C', -.90, -.60, -.60, -.98, 0, -.98), 'Z']; path(c, *face_); fs(skn)
    [(oval(c, k * .54 + lx * .5, .42, .17, .11), fillc(c, q('F58A6E'), .5 * (1 - .6 * cold))) for k in (-1, 1)]; my = .62 + ly; lip = mix(rgb('D97A6A'), rgb('5A6AD0'), cold)
    if mood == 'chatter':
        o = .05 + .11 * chat; rr(c, lx - .40, my - .13 - o * .3, .80, .30 + o, .13); fs(lip, .75); c.save(); rr(c, lx - .345, my - .085 - o * .3, .69, .21 + o, .08); c.clip(); c.rectangle(lx - .5, my - .4, 1, 1); fillc(c, '5A1C2C')
        for b, (yy, hh) in enumerate(((my - .10 - o * .3, .115), (my + .035 + o * .75, .13))): c.rectangle(lx - .4, yy, .8, hh); fillc(c, q('FFFFFF')); [line(c, [(lx + u, yy), (lx + u, yy + hh)], .022, ink, .75) for u in (-.24, -.12, 0, .12, .24)]; (c.rectangle(lx - .005, yy - .01, .11, hh), fillc(c, '5A1C2C')) if b == 0 else None
        c.restore()
    elif mood == 'grin' or (talk > .06 and mood != 'mumble'):
        m = .22 + .34 * min(1, talk); path(c, ('M', lx - .40, my - .11), ('C', lx - .18, my - .02, lx + .18, my - .02, lx + .40, my - .11), ('C', lx + .36, my + m, lx - .36, my + m, lx - .40, my - .11), 'Z'); fs('5A1C2C', .75); c.save(); c.clip_extents(); path(c, ('M', lx - .40, my - .11), ('C', lx - .18, my - .02, lx + .18, my - .02, lx + .40, my - .11), ('C', lx + .36, my + m, lx - .36, my + m, lx - .40, my - .11), 'Z'); c.clip(); c.rectangle(lx - .5, my - .2, 1.0, .235); fillc(c, q('FFFFFF')); c.rectangle(lx - .005, my - .2, .10, .235); fillc(c, '5A1C2C'); c.restore()
    elif mood == 'mumble': w = (.04 + .13 * talk) * math.sin(t * 13); path(c, ('M', lx - .30, my + .06), ('C', lx - .12, my - .06 + w, lx + .02, my + .16 - w, lx + .30, my - .02 + w), ('C', lx + .20, my + .20, lx - .16, my + .24, lx - .30, my + .06), 'Z'); fs(mix(lip, rgb('5A1C2C'), .5), .75)
    elif mood == 'oh': oval(c, lx, my + .06, .13, .20); fs('5A1C2C', .7)
    elif mood == 'sleep': line(c, dense49([(lx - .22, my + .06), (lx, my + .02), (lx + .20, my + .07)], 5), lw * .9, mix(q(lip), ink, .35))
    else: line(c, [(lx - .26, my + .05), (lx + .05, my + .01), (lx + .28, my - .06)], lw * .85, ink)
    oval(c, lx * 1.4, .24 + ly, .17, .145); fs(mix(rgb('EEA47E'), rgb('FF4A4A'), .75 * cold), .75)
    low = {'mumble': .56, 'sleep': .86, 'fine': .34}.get(mood, 0)
    for k in (-1, 1):
        ex, ey = k * .36 + lx, -.14 + ly
        if blink > .5: line(c, [(ex - .14, ey), (ex + .14, ey)], lw * .75, ink); continue
        oval(c, ex, ey, .19, .225); fill_stroke(c, q('FFFFFF'), lw * .6, ink); c.new_path(); c.arc(ex + lx * .75, ey + ly * .9, .085, 0, 7); fillc(c, INK)
        if low: c.save(); oval(c, ex, ey, .19, .225); c.clip(); y_ = ey - .225 + .45 * low; c.rectangle(ex - .3, ey - .4, .6, y_ - ey + .4); fillc(c, q(mix(skn, rgb('B98A9A'), .25))); line(c, [(ex - .3, y_), (ex + .3, y_)], lw * .7, ink); c.restore(); oval(c, ex, ey, .19, .225); c.set_source_rgb(*ink); c.set_line_width(lw * .6); c.stroke()
    line(c, [(-.56 + lx, -.47 + ly * .4), (-.36 + lx, -.55 + ly * .4), (-.18 + lx, -.49 + ly * .4)], .125, q('C99A3A')); c.save(); c.translate(.38 + lx, -.52); c.rotate(-.18); rrect_(c, -.21, -.075, .42, .15, .07, q('FFB98A'), .05, ink); c.rectangle(-.075, -.05, .15, .10); fillc(c, q('FFDCC2')); c.restore()
    if hair: path(c, ('M', -.86, -.34), ('C', -.96, -.90, -.56, -1.20, 0, -1.20), ('C', .56, -1.20, .96, -.90, .86, -.34), ('L', .66, -.62), ('L', .50, -.52), ('L', .30, -.72), ('L', .08, -.60), ('L', -.14, -.74), ('L', -.34, -.60), ('L', -.54, -.70), 'Z'); fs(HAIRK)
    if hat > .02:      # a knitted hat with flaps and a bobble, pulled down
        c.save(); c.translate(0, -1.9 * (1 - hat)); [(path(c, ('M', k * .98, -.42), ('C', k * 1.12, -.05, k * 1.10, .34, k * .90, .52), ('C', k * .74, .40, k * .74, -.05, k * .80, -.42), 'Z'), fs('E2464A'), line(c, [(k * .90, .52), (k * .92, .92)], .10, ink), line(c, [(k * .90, .52), (k * .92, .92)], .05, q('FFF1D8'))) for k in (-1, 1)]; path(c, ('M', -1.02, -.36), ('C', -1.10, -1.02, -.60, -1.46, 0, -1.46), ('C', .60, -1.46, 1.10, -1.02, 1.02, -.36), 'Z'); fs('E2464A'); c.save(); path(c, ('M', -1.02, -.36), ('C', -1.10, -1.02, -.60, -1.46, 0, -1.46), ('C', .60, -1.46, 1.10, -1.02, 1.02, -.36), 'Z'); c.clip(); P = [(-1.1 + .22 * i, -.86 + (.10 if i % 2 else -.10)) for i in range(11)]; line(c, P, .13, q('FFF1D8')); line(c, [(a, b - .26) for a, b in P], .06, q('FFD24A')); c.restore(); rr(c, -1.08, -.60, 2.16, .34, .16); fs('FFF1D8'); [line(c, [(u, -.55), (u, -.31)], .035, mix(q('FFF1D8'), ink, .3)) for u in [-.90 + .20 * i for i in range(10)]]; c.new_path(); c.arc(0, -1.56, .24, 0, 7); fs('FFD24A'); c.restore()
    c.restore()
def knee52(c, x, y, r, t=0.0, mood='flat', lit=1.0, plaster=False, cold=0.0, lw=None, look=0.0, blink=0.0):
    """One of Kyle's knees. It has a face, if one looks at it for as long as a frog does. The one on the left wears a plaster."""
    ink = mink(lit); lw = lw or r * .11; sk = mix(rgb(SKK), rgb('B9C6EE'), .34 * cold); c.save(); c.translate(x, y); c.scale(r, r); w = lw / r; c.new_path(); c.arc(0, 0, 1, 0, 7); fs48(c, mt(sk, lit), w, ink); soft(c, 0, .10, .75, .55, mt('F0806A', lit), .42)
    for k in (-1, 1): (line(c, [(k * .34 - .12, -.10), (k * .34 + .12, -.10)], .10, ink) if blink > .5 else (oval(c, k * .34 + look * .08, -.10, .095, .125), fillc(c, ink))); (line(c, [(k * .52, -.42), (k * .20, -.34)], .09, ink) if mood in ('grump', 'cold') else None)
    m = {'flat': 0, 'grump': -.16, 'cold': 0, 'smile': .20}[mood]
    if mood == 'cold': line(c, [(-.30 + .12 * i, .36 + (.07 if i % 2 else -.03)) for i in range(6)], .09, ink)
    else: line(c, dense49([(-.32, .36 - m * .6), (0, .36 + m * .7), (.32, .36 - m * .6)], 5), .09, ink)
    if cold > .3: [(c.new_path(), c.arc(.78 * math.cos(b) * q_, .78 * math.sin(b) * q_, .035, 0, 7), fillc(c, mix(mt(sk, lit), (1, 1, 1), .45))) for b, q_ in [(i * 1.1, .72 + .28 * (i % 3) / 2) for i in range(16)]]
    if plaster: c.save(); c.translate(-.30, -.60); c.rotate(-.35); rrect_(c, -.40, -.15, .80, .30, .14, mt('FFB98A', lit), .07, ink); c.rectangle(-.14, -.10, .28, .20); fillc(c, mt('FFDCC2', lit)); c.restore()
    c.restore()
def shoe52(c, x, y, s, lit=1.0, k=1, rot=0.0):
    """A sneaker from the front. x, y: the ground; s: how wide."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); path(c, ('M', -.42, -.34), ('C', -.44, -.66, .44, -.66, .42, -.34), ('L', .50, -.14), ('L', -.50, -.14), 'Z'); fs48(c, mt(SHOE, lit), .075, ink); path(c, ('M', -.34, -.16), ('C', -.34, -.42, .34, -.42, .34, -.16), 'Z'); fs48(c, mt('D8D2EE', lit), .055, ink); [line(c, [(-.18, -.44 - .07 * i), (.18, -.44 - .07 * i)], .045, mt('F0283C', lit)) for i in (0, 1)]; rr(c, -.54, -.17, 1.08, .17, .07); fs48(c, mt('FFF6E9', lit), .07, ink); c.restore()
def leg52(c, hip, knee, foot, w, lit=1.0, t=0.0, plaster=False, mood='flat', cold=0.0, hem=.62, look=0.0, shoe=True, blink=0.0, sit_=False):
    """One bare leg with a piece of his shorts. hem: how much of the thigh they cover; sit_: he sits, and the shin is in front of the thigh."""
    ink = mink(lit); sk = mt(mix(rgb(SKK), rgb('B9C6EE'), .34 * cold), lit); an = (lerp(knee[0], foot[0], .84), lerp(knee[1], foot[1], .84))
    if sit_: th = (hip[0], lerp(knee[1], foot[1], .30)); line(c, [(knee[0], knee[1] + w * .5), th], w * 1.9 + w * .22, ink); line(c, [(knee[0], knee[1] + w * .5), th], w * 1.9, mt(SHORTS, lit))
    line(c, [knee, an], w * 1.0 + w * .20, ink)
    if not sit_: line(c, [hip, knee], w * 1.28 + w * .20, ink); line(c, [hip, knee], w * 1.28, sk)
    line(c, [knee, an], w * 1.0, sk)
    if shoe: s0 = (lerp(knee[0], foot[0], .62), lerp(knee[1], foot[1], .62)); line(c, [s0, an], w * 1.22, ink); line(c, [s0, an], w * 1.02, mt(SOCK, lit)); [line(c, [(lerp(s0[0], an[0], v) - w * .42, lerp(s0[1], an[1], v)), (lerp(s0[0], an[0], v) + w * .42, lerp(s0[1], an[1], v))], w * .10, mt('FFF6E9', lit)) for v in (.12, .40)]; shoe52(c, foot[0], foot[1], w * 2.0, lit)
    if sit_: knee52(c, knee[0], knee[1], w * .74, t, mood, lit, plaster, cold, w * .10, look, blink); return
    h = (lerp(hip[0], knee[0], hem), lerp(hip[1], knee[1], hem)); d = math.atan2(knee[1] - hip[1], knee[0] - hip[0]); n = (-math.sin(d), math.cos(d)); W_ = w * .98; P = [(hip[0] + n[0] * W_ * .9, hip[1] + n[1] * W_ * .9), (h[0] + n[0] * W_, h[1] + n[1] * W_), (h[0] - n[0] * W_, h[1] - n[1] * W_), (hip[0] - n[0] * W_ * .9, hip[1] - n[1] * W_ * .9)]; poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt(SHORTS, lit), w * .12, ink); line(c, [(lerp(P[1][0], P[0][0], .12), lerp(P[1][1], P[0][1], .12)), (lerp(P[2][0], P[3][0], .12), lerp(P[2][1], P[3][1], .12))], w * .07, mt('FFF6E9', lit), .8)
    knee52(c, knee[0], knee[1], w * .74, t, mood, lit, plaster, cold, w * .10, look, blink)
def ksit52(c, x, y, s, t=0.0, lit=.8, sh=0.0, mood='chatter', chat=0.0, look=(0, 0), cold=.8, tilt=0.0, knees='cold', wet=1.0, arms='hug', blink=0.0, talk=0.0, hat=0.0, dry=0.0):
    """Kyle on the ground with his back against a trunk. x, y: the ground under him; s: how tall he sits. sh: how much he shakes; wet: the hoodie drips; dry: he wears the dry sweater."""
    jx, jy = sh * s * .010 * math.sin(t * 62), sh * s * .006 * math.sin(t * 57 + 1); x += jx; y0 = y; y += jy; ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .020; r = s * .150; hx, hy = x + s * .30 * math.sin(tilt) * .5, y - s * .745 + s * .10 * (1 - math.cos(tilt)); H1, V1 = (HOOD, VEST) if dry < .5 else ('F4A8C4', 'F4A8C4')
    path(c, ('M', x - s * .235, y - s * .02), ('C', x - s * .27, y - s * .34, x - s * .23, y - s * .56, x, y - s * .60), ('C', x + s * .23, y - s * .56, x + s * .27, y - s * .34, x + s * .235, y - s * .02), 'Z'); fs48(c, q(V1), lw, ink)
    if dry < .5: [line(c, [(x - s * .22, y - s * v), (x + s * .22, y - s * v)], lw * .5, ink, .5) for v in (.16, .27, .38, .48)]; line(c, [(x, y - s * .02), (x, y - s * .56)], s * .055, ink); line(c, [(x, y - s * .02), (x, y - s * .56)], s * .034, q(H1))
    path(c, ('M', x - s * .125, y - s * .545), ('C', x - s * .10, y - s * .635, x + s * .10, y - s * .635, x + s * .125, y - s * .545), ('C', x + s * .07, y - s * .49, x - s * .07, y - s * .49, x - s * .125, y - s * .545), 'Z'); fs48(c, q(mix(rgb(H1), INK, .14)), lw * .9, ink)
    khead52(c, hx, hy, r, t, look, mood, chat, talk, blink, tilt + sh * .02 * math.sin(t * 49), lit, cold, hat)
    kn = sh * s * .012 * math.sin(t * 62 + 2)
    for k in (-1, 1): leg52(c, (x + k * s * .12, y - s * .13), (x + k * (s * .098 - kn), y - s * .345 + sh * s * .004 * math.sin(t * 55 + k)), (x + k * s * .135, y0), s * .092, lit, t, k < 0, knees, cold, .55, 0, True, blink if knees != 'cold' else 0, True)
    for k in (-1, 1):
        if arms == 'hug': A_ = [(x + k * s * .185, y - s * .485), (x + k * s * .270, y - s * .300), (x + k * s * .040, y - s * .255)]
        else: A_ = [(x + k * s * .195, y - s * .485), (x + k * s * .275, y - s * .270), (x + k * s * .285, y - s * .055)]
        line(c, A_, s * .098 + lw, ink); line(c, A_, s * .098, q(H1)); c.new_path(); c.arc(*A_[-1], s * .044, 0, 7); fs48(c, q(mix(rgb(SKK), rgb('B9C6EE'), .34 * cold)), lw * .8, ink); [line(c, [(A_[-1][0] - k * s * .010, A_[-1][1] + s * (-.018 + .018 * i)), (A_[-1][0] - k * s * .044, A_[-1][1] + s * (-.018 + .018 * i))], lw * .45, ink, .55) for i in range(3)] if arms == 'hug' else None
    if wet > .02 and dry < .5:
        for i in range(5): v = (t * .7 + i * .37) % 1.6; X = x + (-.21, .20, -.10, .13, .23)[i] * s; Y = y0 - s * (.42, .36, .20, .24, .16)[i] + s * .5 * v * v * wet; (path(c, ('M', X, Y - s * .022), ('C', X + s * .014, Y, X + s * .010, Y + s * .014, X, Y + s * .014), ('C', X - s * .010, Y + s * .014, X - s * .014, Y, X, Y - s * .022), 'Z'), fillc(c, '9CD4FF', .9)) if Y < y0 - 4 else None
def kfull52(c, x, y, s, t=0.0, lit=.85, walk=0.0, feet=None, hands=((-.17, .20), (.17, .20)), lean=0.0, face=1, tilt=0.0, plaster=True, cold=.4, **f):
    """All of Kyle, on his feet. x, y: the ground between them; s: how tall."""
    ink = mink(lit); q = lambda v: mt(v, lit); w = s * .052; r = s * .150; p = t * walk; hip = (x - lean * s * .10, y - s * .37); shd = (hip[0] + math.sin(lean) * s * .26, hip[1] - math.cos(lean) * s * .26); hd = (shd[0] + math.sin(lean) * r, shd[1] - r * 1.04)
    feet = feet or (((-.11 * math.sin(p), -.07 * max(0, math.cos(p))), (.11 * math.sin(p), -.07 * max(0, -math.cos(p)))) if walk else ((-.085, 0), (.085, 0)))
    def arm(h): h = (shd[0] + h[0] * s, shd[1] + h[1] * s); a = (shd[0], shd[1] + s * .05); e = joint(*a, *h, s * .155, s * .15, face); line(c, [a, e, h], w * 1.85, ink); line(c, [a, e, h], w * 1.2, q(HOOD)); c.new_path(); c.arc(*h, w * .78, 0, 7); fs48(c, q(SKK), w * .36, ink)
    arm(hands[0])
    for i, (fx, fy) in enumerate(feet): ft = (x + fx * s, y + fy * s); an = (ft[0], ft[1] - s * .045); k = joint(*hip, *an, s * .185, s * .185, -face); line(c, [hip, k, an], w * 1.75, ink); line(c, [hip, k, an], w * 1.12, q(mix(rgb(SKK), rgb('B9C6EE'), .30 * cold))); m = (lerp(hip[0], k[0], .72), lerp(hip[1], k[1], .72)); line(c, [hip, m], w * 2.35, ink); line(c, [hip, m], w * 1.75, q(SHORTS)); a1 = (lerp(k[0], an[0], .60), lerp(k[1], an[1], .60)); line(c, [a1, an], w * 1.75, ink); line(c, [a1, an], w * 1.2, q(SOCK)); rr(c, ft[0] - s * .045 + face * s * .014, ft[1] - s * .060, s * .105, s * .060, s * .024); fs48(c, q(SHOE), w * .40, ink); (rrect_(c, k[0] - w * .55, k[1] - w * .34, w * 1.1, w * .52, w * .2, q('FFB98A'), w * .20, ink) if plaster and i == 0 else None)
    line(c, [(hip[0], hip[1] - s * .01), (shd[0], shd[1] + s * .06)], s * .21, ink); line(c, [(hip[0], hip[1] - s * .01), (shd[0], shd[1] + s * .06)], s * .165, q(VEST)); [line(c, [(lerp(hip[0], shd[0], v) - s * .075, lerp(hip[1], shd[1], v)), (lerp(hip[0], shd[0], v) + s * .075, lerp(hip[1], shd[1], v))], w * .22, ink, .55) for v in (.2, .55, .9)]
    khead52(c, hd[0], hd[1], r, t, lit=lit, tilt=tilt + lean * .3, cold=cold, **f); arm(hands[1]); return dict(head=hd, r=r, shoulder=shd)
def burrito52(c, x, y, s, t=0.0, lit=.95, kmood='sleep', chat=0.0, hmood='calm', klook=(0, 0), hlook=(0, 0), kblink=0.0, sh=0.0, hat=1.0, breathe=0.0, ktalk=0.0, glow_=0.0, htalk=0.0, hblink=0.0, sun=None, hot=(0, 0, 0)):
    """The two of them in one sleeping bag, cheek to cheek. x, y: the ground; s: how tall. hot: chest, neck and head of Kyle glow warm."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .018; x += sh * s * .008 * math.sin(t * 62); w = 1 + .02 * math.sin(t * 1.8) * breathe; r = s * .150
    path(c, ('M', x - s * .30 * w, y - s * .52), ('C', x - s * .46 * w, y - s * .30, x - s * .46, y - s * .02, x - s * .34, y), ('L', x + s * .34, y), ('C', x + s * .46, y - s * .02, x + s * .46 * w, y - s * .30, x + s * .30 * w, y - s * .52), ('C', x + s * .16, y - s * .60, x - s * .16, y - s * .60, x - s * .30 * w, y - s * .52), 'Z'); fs48(c, q('3C6CD8'), lw, ink); c.save(); c.clip_extents()
    path(c, ('M', x - s * .30 * w, y - s * .52), ('C', x - s * .46 * w, y - s * .30, x - s * .46, y - s * .02, x - s * .34, y), ('L', x + s * .34, y), ('C', x + s * .46, y - s * .02, x + s * .46 * w, y - s * .30, x + s * .30 * w, y - s * .52), ('C', x + s * .16, y - s * .60, x - s * .16, y - s * .60, x - s * .30 * w, y - s * .52), 'Z'); c.clip()
    for i, v in enumerate((.42, .31, .20, .09)): line(c, dense49([(x - s * .46, y - s * v), (x, y - s * (v - .035)), (x + s * .46, y - s * v)], 6), lw * .8, mix(q('3C6CD8'), ink, .55)); line(c, dense49([(x - s * .46, y - s * (v - .012)), (x, y - s * (v - .047)), (x + s * .46, y - s * (v - .012))], 6), lw * .35, mix(q('3C6CD8'), (1, 1, 1), .35))
    if hot[0] > .02: glow(c, x - s * .155, y - s * .36, s * .26, rgb('FF7A2E'), .95 * hot[0])
    c.restore()
    khead52(c, x - s * .150, y - s * .655, r, t, klook, kmood, chat, ktalk, kblink, .13 + sh * .02 * math.sin(t * 49), lit, .75 - .45 * max(hot), hat); head(c, x + s * .155, y - s * .650, r * 1.02, mood=hmood, look=hlook, tilt=-.12, talk=htalk, blink=hblink, sun=sun, halo=False)
    path(c, ('M', x - s * .33 * w, y - s * .515), ('C', x - s * .20, y - s * .575, x - s * .02, y - s * .500, x, y - s * .475), ('C', x + s * .02, y - s * .500, x + s * .20, y - s * .575, x + s * .33 * w, y - s * .515), ('C', x + s * .37, y - s * .47, x + s * .34, y - s * .43, x + s * .30, y - s * .425), ('C', x + s * .14, y - s * .455, x + s * .05, y - s * .42, x, y - s * .395), ('C', x - s * .05, y - s * .42, x - s * .14, y - s * .455, x - s * .30, y - s * .425), ('C', x - s * .34, y - s * .43, x - s * .37, y - s * .47, x - s * .33 * w, y - s * .515), 'Z'); fs48(c, q('FFC861'), lw, ink)
    if hot[1] > .02: glow(c, x - s * .15, y - s * .50, s * .17, rgb('FF7A2E'), .95 * hot[1])
    if hot[2] > .02: glow(c, x - s * .15, y - s * .70, s * .24, rgb('FF7A2E'), .75 * hot[2])

# ---------------- his friend, from down here ----------------
def boot52(c, x, y, s, lit=1.0, k=1, rot=0.0, size=True):
    """One of his new boots, from the front. x, y: the ground; s: how wide the sole is. They are so new that the size is still on them."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); path(c, ('M', -.34, -1.10), ('L', -.33, -.50), ('C', -.50, -.42, -.50, -.20, -.48, -.12), ('L', .48, -.12), ('C', .50, -.20, .50, -.42, .33, -.50), ('L', .34, -1.10), 'Z'); fs48(c, q(EMBER), .062, ink); path(c, ('M', -.40, -.14), ('C', -.42, -.42, .42, -.42, .40, -.14), 'Z'); fs48(c, q('E2512A'), .045, ink); [line(c, [(-.17, -.56 - .13 * i), (.17, -.50 - .13 * i)], .060, ink) or line(c, [(-.17, -.50 - .13 * i), (.17, -.56 - .13 * i)], .060, ink) for i in range(4)]; [line(c, [(-.17, -.56 - .13 * i), (.17, -.50 - .13 * i)], .034, q('FFF6E9')) or line(c, [(-.17, -.50 - .13 * i), (.17, -.56 - .13 * i)], .034, q('FFF6E9')) for i in range(4)]; rr(c, -.52, -.15, 1.04, .16, .05); fs48(c, q('FFF1D8'), .055, ink); rr(c, -.42, -1.20, .84, .17, .06); fs48(c, q(PAPER), .055, ink)
    if size: c.save(); c.translate(.30 * k, -.94); c.rotate(.12 * k); rr(c, -.13, -.10, .26, .20, .03); fs48(c, 'FFD24A', .03, ink); text(c, '10', 0, .065, .19, INK); c.restore()
    c.restore()
def comes52(c, x, y, s, t=0.0, step=1.0, lit=.95, lamp=1.0, lx=1.0, ly=-.75):
    """His friend from the knees down, with the old lantern in his hand. x, y: the ground between the boots; s: how wide a boot is; step: 0 the right foot is still in the air, 1 it stands."""
    ink = mink(lit)
    for k in (-1, 1): up = (1 - step) * s * 1.5 if k > 0 else 0; line(c, [(x + k * s * .72, y - s * 7), (x + k * s * .66, y - s * 1.1 - up)], s * .80, ink); line(c, [(x + k * s * .72, y - s * 7), (x + k * s * .66, y - s * 1.1 - up)], s * .66, mt('2C3566', lit)); boot52(c, x + k * s * .66, y - up, s, lit, k, .16 * (1 - step) * (k > 0))
    if lamp > .02: X, Y = x + s * lx, y + s * ly; line(c, [(X + s * .10, Y - s * 6), (X, Y - s * 1.72)], s * .52, ink); line(c, [(X + s * .10, Y - s * 6), (X, Y - s * 1.72)], s * .38, mt(TEAL, lit)); lamp46(c, X, Y, s * 1.45, t, lamp); c.new_path(); c.arc(X, Y - s * 1.56, s * .26, 0, 7); fs48(c, mt(EMBER, lit), s * .07, ink)
def bare52(c, a, h, w, lit=1.0, gold=0.0, up=False):
    """His arm with nothing on the hand: he has given the mitten away. The hand has the colour of the moon. a: the shoulder side, h: the hand."""
    ink = mink(lit); sk = mt(mix(MOON, GOLD, gold), lit); d = math.atan2(h[1] - a[1], h[0] - a[0]); wr = (h[0] - math.cos(d) * w * .52, h[1] - math.sin(d) * w * .52); line(c, [a, wr], w * 1.26, ink); line(c, [a, wr], w * .92, mt(TEAL, lit)); c.save(); c.translate(*h); c.rotate(d); c.scale(w, w); rr(c, -.72, -.52, .30, 1.04, .10); fs48(c, mt(PAPER, lit), .13, ink)
    F = [(-.62, .74), (-.22, .92), (.18, .90), (.55, .74)]; T = [(.02, -.34), (.20, -.86)]
    for ww, col in ((.36, ink), (.20, sk)): [line(c, [(.10, b * .42), (r_ * math.cos(b * .5), r_ * math.sin(b * .85))], ww, col) for b, r_ in F]; line(c, T, ww, col)
    oval(c, .08, 0, .42, .42); fs48(c, sk, .10, ink); [line(c, [(.10, b * .42), (r_ * math.cos(b * .5), r_ * math.sin(b * .85))], .20, sk) for b, r_ in F]; line(c, T, .20, sk); c.new_path(); c.arc(-.02, .10, .09, 0, 7); fillc(c, mt(mix(CRATER, rgb('FFC25E'), gold), lit)); c.restore()
def hoodie52(c, x, y, s, rot=0.0, lit=.9, t=0.0, flap=0.0):
    """Kyle's wet hoodie, on its way through the air."""
    ink = mink(lit); q = lambda v: mt(v, lit); f = flap * .10 * math.sin(t * 17); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k in (-1, 1): A_ = [(k * .26, -.30), (k * .52, -.02 + f * k), (k * .60, .30 + f)]; line(c, A_, .24, ink); line(c, A_, .18, q(HOOD)); line(c, [(k * .585, .24 + f), (k * .605, .32 + f)], .20, q(mix(rgb(HOOD), INK, .2)))
    path(c, ('M', -.34, -.36), ('C', -.38, 0, -.34 + f, .30, -.32 + f, .46), ('L', .32 + f, .46), ('C', .34 + f, .30, .38, 0, .34, -.36), ('C', .16, -.44, -.16, -.44, -.34, -.36), 'Z'); fs48(c, q(VEST), .034, ink); [line(c, [(-.33, y_), (.33, y_)], .016, ink, .5) for y_ in (-.14, .06, .26)]; line(c, [(0, -.38), (f, .44)], .11, ink); line(c, [(0, -.38), (f, .44)], .07, q(HOOD)); path(c, ('M', -.22, -.38), ('C', -.22, -.66, .22, -.66, .22, -.38), ('C', .10, -.30, -.10, -.30, -.22, -.38), 'Z'); fs48(c, q(mix(rgb(HOOD), INK, .15)), .034, ink); c.restore()
def drops52(c, x, y, u, n=12, r=240, seed=3, col='9CD4FF'):
    """Water that flies off something. u: seconds since."""
    if not 0 < u < .8: return
    R = random.Random(seed)
    for i in range(n): b = R.uniform(-math.pi, 0); v = R.uniform(.5, 1.2) * r; X, Y = x + math.cos(b) * v * u * 2.2, y + math.sin(b) * v * u * 2.4 + 620 * u * u; w = R.uniform(7, 15) * (1 - u); oval(c, X, Y, w * .7, w, 0); fillc(c, col, .95)
def sweater52(c, x, y, s, lit=1.0, rot=0.0):
    """A dry one. Somebody has knitted a moose into it."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); C_ = 'F08AB0'
    for k in (-1, 1): A_ = [(k * .27, -.30), (k * .52, .02), (k * .56, .34)]; line(c, A_, .25, ink); line(c, A_, .19, q(C_)); line(c, [(k * .552, .28), (k * .562, .35)], .20, q('FFF1D8'))
    path(c, ('M', -.36, -.38), ('L', -.34, .46), ('L', .34, .46), ('L', .36, -.38), ('C', .16, -.44, -.16, -.44, -.36, -.38), 'Z'); fs48(c, q(C_), .034, ink); c.rectangle(-.335, .36, .67, .085); fillc(c, q('FFF1D8')); [line(c, [(-.30 + .06 * i, .37), (-.30 + .06 * i, .44)], .012, ink, .35) for i in range(11)]; path(c, ('M', -.17, -.40), ('C', -.10, -.50, .10, -.50, .17, -.40), ('C', .10, -.32, -.10, -.32, -.17, -.40), 'Z'); fs48(c, q('FFF1D8'), .030, ink)
    for yy, xs in ((-.12, (-.10, .10)), (-.06, (-.14, -.10, .10, .14)), (0, (-.10, -.05, 0, .05, .10)), (.05, (-.05, 0, .05)), (.10, (-.05, 0, .05)), (.15, (-.05, 0, .05)), (.20, (0,))): [(c.rectangle(u - .024, yy - .024, .048, .048), fillc(c, q('7A3E2A'))) for u in xs]
    [(c.rectangle(u - .014, .036, .028, .028), fillc(c, q('FFF1D8'))) for u in (-.05, .05)]; c.restore()
def bigphone52(c, x, y, s, t, u=0.0, talk=0.0, rot=-.10, lit=1.0):
    """His friend's phone, on speaker, between the leaves. For a frog it is a billboard. u: how long the call has been on."""
    def scr(g):
        g.set_source_rgb(*rgb('0E1A4A')); g.paint(); text(g, 'EMERGENCY', 0, -330, 74, rgb('9CC8FF')); text(g, '911', 0, -100, 300, PAPER); m = int(u) + 47; text(g, f'0:{m:02d}', 0, 10, 88, SUN)
        for i in range(13): h = 16 + 118 * talk * abs(math.sin(i * 1.7 + t * 21)) * (1 - abs(i - 6) / 9); rr(g, -240 + i * 40 - 11, 150 - h / 2, 22, h, 11); fillc(g, '6FE7D8')
        g.new_path(); g.arc(0, 380, 92, 0, 7); fillc(g, 'F0283C'); g.save(); g.translate(0, 380); g.rotate(0); g.set_line_cap(cairo.LINE_CAP_ROUND); g.set_source_rgb(*PAPER); g.set_line_width(24); g.arc(0, 26, 44, math.pi * 1.12, math.pi * 1.88); g.stroke(); g.restore(); rr(g, 140, 320, 120, 120, 60); fillc(g, 'F4F7FF', .95); poly(g, [(168, 366), (188, 366), (212, 344), (212, 416), (188, 394), (168, 394)]); fillc(g, '0E1A4A'); [(g.new_path(), g.arc(212, 380, r_, -.7, .7), g.set_source_rgb(*rgb('0E1A4A')), g.set_line_width(8), g.stroke()) for r_ in (18, 32)]
    spot49(c, x, y, 520 * s * 1.5, 760 * s * 1.35, rgb('8FC4FF'), .55); phone(c, x, y, s, rot + .004 * talk * math.sin(t * 60), scr)
def waves52(c, x, y, t, a=1.0, r0=60, r1=460, n=3, col='6FE7D8', dirs=(-1,)):
    """Sound, as it comes out of a loudspeaker."""
    for k in dirs:
        for i in range(n): v = (t * 1.4 + i / n) % 1; r = lerp(r0, r1, v); c.new_path(); m = 0 if k > 0 else math.pi; c.arc(x, y, r, m - .62, m + .62); c.set_source_rgba(*rgb(col), a * (1 - v) * .8); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
# ---------------- ice over everything ----------------
_ice52 = {}
def _icemap52():
    """When which place of the picture freezes: from the edge inwards, along needles first."""
    if 'T' in _ice52: return _ice52
    h, w = 960, 540; r = np.random.default_rng(52); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); d = np.minimum(np.minimum(xx, w - xx) / 270, np.minimum(yy, h - yy) / 440); nz = sum(cv2.resize(r.random((a, b)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) * k for a, b, k in ((9, 5, .5), (30, 17, .3), (96, 54, .2))); B = np.zeros((h, w), np.float32)
    def needle(x, y, a, L_, g, wd): x1, y1 = x + math.cos(a) * L_, y + math.sin(a) * L_; cv2.line(B, (int(x), int(y)), (int(x1), int(y1)), g, wd, cv2.LINE_AA); return x1, y1
    for i in range(110):
        side = i % 4; x, y, a = ((r.uniform(0, w), 0, math.pi / 2), (r.uniform(0, w), h, -math.pi / 2), (0, r.uniform(0, h), 0), (w, r.uniform(0, h), math.pi))[side]; a += r.normal(0, .42); L_ = r.uniform(110, 330); needle(x, y, a, L_, 1.0, 3)
        for q in np.arange(.12, .96, .085): px, py = x + math.cos(a) * L_ * q, y + math.sin(a) * L_ * q; [needle(px, py, a + s_ * 1.0, L_ * .30 * (1 - q) + 9, .75, 2) for s_ in (-1, 1)]
    P = np.stack([r.uniform(0, w, 330), r.uniform(0, h, 330)], 1).astype(np.float32); sm = np.full((h, w), 1e9, np.float32); s2 = sm.copy(); idx = np.zeros((h, w), np.int32)
    for i, (px, py) in enumerate(P): q = (xx - px) ** 2 + (yy - py) ** 2; n1 = q < sm; s2 = np.where(n1, sm, np.minimum(s2, q)); idx = np.where(n1, i, idx); sm = np.where(n1, q, sm)
    ed = np.clip(1 - (np.sqrt(s2) - np.sqrt(sm)) / 3.2, 0, 1); shd = r.uniform(.2, 1, 330).astype(np.float32)[idx]; _ice52.update(T=(d * .95 + .30 * (nz - .5) - .24 * B).astype(np.float32), E=np.maximum(ed * .75, B * .9).astype(np.float32), S=shd, G=cv2.GaussianBlur(shd, (0, 0), 5)); return _ice52
def iced52(c, k, t=0.0, a=1.0, w=1080, h=1920):
    """The picture freezes over. k: 0 nothing, .5 only a hole in the middle is left, 1.25 all of it."""
    if k <= .005 or a <= .01: return
    m = _icemap52(); q = np.clip((k - m['T']) / .10, 0, 1); rim = q * (1 - q) * 4; al = np.clip(q * (.56 + .30 * m['G'] + .30 * m['E']) + rim * .30, 0, 1) * a; wt = np.clip(.42 + .30 * m['S'] + .55 * m['E'] + rim * .6, 0, 1); col = [np.clip(lo + (255 - lo) * wt, 0, 255) for lo in (232, 178, 116)]; buf = np.zeros((960, 540, 4), np.uint8)
    for i in range(3): buf[..., i] = (col[i] * al).astype(np.uint8)
    buf[..., 3] = (al * 255).astype(np.uint8); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); st = np.ndarray((960, s.get_stride() // 4, 4), np.uint8, s.get_data()); st[:, :540] = buf; s.mark_dirty(); c.save(); c.scale(w / 540, h / 960); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()
# ---------------- five months ----------------
MON52 = ('OCT', 'NOV', 'DEC', 'JAN', 'FEB', 'MAR', 'APR')
def monthbar52(c, v, y=214):
    """The clock at the top, but for a frog. v: 0 October to 6 April."""
    p = clamp(v / 6); x0, x1 = 396, 938; rr(c, 84, y - 62, 912, 124, 62); c.set_source_rgba(*INK, .82); c.fill(); text(c, MON52[int(min(6, v + .5))], 122, y + 25, 74, PAPER, align='l'); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(16); c.set_source_rgba(1, 1, 1, .16); c.move_to(x0, y); c.line_to(x1, y); c.stroke(); g = cairo.LinearGradient(x0, 0, x1, 0); g.add_color_stop_rgb(0, *rgb('F2A02E')); g.add_color_stop_rgb(.45, *rgb('9CD4FF')); g.add_color_stop_rgb(.7, *rgb('DDF0FF')); g.add_color_stop_rgb(1, *rgb('8FD05A')); xp = lerp(x0, x1, p); c.set_source(g); c.move_to(x0, y); c.line_to(max(x0 + .1, xp), y); c.stroke()
    for i in range(7): c.new_path(); c.arc(lerp(x0, x1, i / 6), y, 7, 0, 7); fillc(c, PAPER, .9 if i / 6 <= p + .001 else .35)
    glow(c, xp, y, 52, rgb('DDE2FF'), .5); c.arc(xp, y, 24, 0, 7); fillc(c, mix(rgb('F1F3FF'), SUN_L, ease(ramp(p, .85, 1)))); c.save(); c.translate(x1, y); c.set_source_rgb(*SUN); [(c.save(), c.rotate(i * math.pi / 4), rr(c, -4, -39, 8, 15, 4), c.fill(), c.restore()) for i in range(8)] if p < .99 else None; c.restore()
def snowfront52(c, y, col=('EAF3FF', '9DBBF0'), amp=16, t=0.0):
    """Snow in front of everything, up to the height y."""
    P = [(-20, 2000)] + [(x, y + amp * math.sin(x / 150 + 1) + amp * .5 * math.sin(x / 61)) for x in range(-20, 1110, 22)] + [(1110, 2000)]; poly(c, P); lgrad(c, 0, y - 20, 0, y + 700, ((0, col[0]), (1, col[1]))); c.fill(); line(c, P[1:-1], 9, (1, 1, 1), .95)
