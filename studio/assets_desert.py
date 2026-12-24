"""Set pieces for a night and a morning in the desert (night 11): dunes and mountains at five times of day, a giant cactus whose arms can do anything (hands up, hold signs, wave), signs that hang on it,
real cactus-shaped shadows, a kangaroo rat, an angry sun, a heat bar for the top of the screen, water bottle, granola bar, glass, ranger, ranger truck, tumbleweed, map pin."""
from assets import *
from assets_ice import lgrad, soft, drops
from assets_sea import nt, shake, pill, cross_, tick_

SAND = {
 'dusk':  dict(sky=('1D1656', '6B2C86', 'E25A72', 'FFB56B'), far=('8A3B78', '5E2A6C', '3B1D58'), pan='F08A72', sand=(('D9766E', '7A3466'), ('B4566A', '5A2860'), ('8E4066', '3A1C50')), crest='FFB08A', ink='2A143F'),
 'night': dict(sky=('07081F', '13143F', '2B2872', '6B4F9F'), far=('3A3278', '272360', '191848'), pan='7A62AE', sand=(('6A5698', '352C68'), ('564684', '2A2459'), ('43376F', '1B1840')), crest='A892D8', ink='12103A'),
 'late':  dict(sky=('040516', '0B0D34', '1A2060', '3C4892'), far=('2A3070', '1C2156', '12163F'), pan='5A66A6', sand=(('4C5690', '252C60'), ('3D4680', '1E2454'), ('303766', '14183C')), crest='8C98D6', ink='0C0E30'),
 'dawn':  dict(sky=('4A58B4', 'C172B4', 'FF9E7C', 'FFE5A6'), far=('B07AA4', '8C5C94', '6C4684'), pan='FFD6A0', sand=(('F7B383', 'B9707E'), ('E89A78', '9A5C78'), ('CF8272', '774C74')), crest='FFE4B0', ink='4A2C54'),
 'hot':   dict(sky=('46A4E4', '9AD4EC', 'F6F2D2', 'FFE9A6'), far=('D9B79C', 'C69C84', 'B08472'), pan='FFF8DC', sand=(('FFE7A6', 'EDB46C'), ('FBD98E', 'E3A15C'), ('F5C878', 'CF8A4E')), crest='FFF9DE', ink='7A4A34'),
}
_des = {}
def _ridge(c, w, y, amp, seed, col, step=26, base=None):
    R = random.Random(seed); ph = [R.uniform(0, 6) for _ in range(5)]; c.new_path(); c.move_to(-20, (base or y) + 80); P = []
    for x in range(-20, w + 41, step): u = x / w; v = .50 * abs(math.sin(u * 5.1 + ph[0])) + .30 * abs(math.sin(u * 11.7 + ph[1])) + .20 * abs(math.sin(u * 23 + ph[2])) + R.uniform(-.05, .05); P.append((x, y - amp * v)); c.line_to(*P[-1])
    c.line_to(w + 40, (base or y) + 80); c.close_path(); fillc(c, col); return P
def desert(tod='night', hz=900, w=1500, h=H, seed=3, sky=True):
    """Sky, two mountain ranges, a white salt pan and three dunes. Blit it at x = -210. sky=False: only the land, to lay over a sun that rises behind it. Cached."""
    key = (tod, hz, w, seed, sky)
    if key in _des: return _des[key]
    P = SAND[tod]; s, c = surface(w, h, not sky); R = random.Random(seed); n = len(P['sky']); dark = tod in ('night', 'late'); c.save(); (c.rectangle(0, 0, w, h) if sky else c.rectangle(0, 0, 0, 0)); c.clip(); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz, w, h)
    if dark:
        for i in range(80): u = R.random(); soft(c, 60 + 1380 * u, hz * (.03 + .80 * u) + R.uniform(-60, 60), R.uniform(110, 250), R.uniform(46, 110), rgb('9A8CF6'), .055, .55)
        for i in range(30): u = R.random(); soft(c, 60 + 1380 * u, hz * (.05 + .80 * u) + R.uniform(-24, 24), R.uniform(50, 150), R.uniform(15, 40), rgb('FFCDE6'), .065, .55)
        for i in range(820): u = R.random(); c.arc(60 + 1380 * u + R.gauss(0, 70), hz * (.03 + .82 * u) + R.gauss(0, 66), R.uniform(.7, 1.9), 0, 2 * math.pi); fillc(c, (1, 1, 1), R.uniform(.15, .7))
    if tod in ('night', 'late', 'dusk'):
        for i in range(190 if dark else 60): c.arc(R.uniform(0, w), R.uniform(0, hz * (.8 if dark else .45)), R.uniform(1.1, 3.0), 0, 2 * math.pi); fillc(c, (1, 1, 1), R.uniform(.25, .95))
    if tod == 'dusk': soft(c, w * .30, hz, 900, 300, rgb('FFD08A'), .75)
    if tod == 'dawn': soft(c, w * .30, hz, 900, 300, rgb('FFF1C0'), .6)
    c.restore()
    for i, (dy, amp) in enumerate(((-6, 250), (6, 165), (16, 92))):
        q = _ridge(c, w, hz + dy, amp, seed * 10 + i, P['far'][i]); c.save(); c.new_path(); c.move_to(-20, hz + 90); [c.line_to(*p) for p in q]; c.line_to(w + 40, hz + 90); c.close_path(); c.clip()
        for a, b in zip(q[::2], q[1::2]): poly(c, [a, b, (b[0] + 60, hz + 60), (a[0] + 10, hz + 60)]); fillc(c, rgb(P['crest']), .10 if tod != 'hot' else .20)
        c.restore()
    c.rectangle(0, hz + 8, w, h); lgrad(c, 0, hz + 8, 0, hz + 90, ((0, P['pan']), (1, mix(rgb(P['pan']), rgb(P['sand'][0][0]), .7)))); c.fill()
    for i, (y0, amp, sd) in enumerate(((hz + 74, 34, 1.1), (hz + 190, 60, 3.0), (hz + 400, 84, 5.2))):
        lt, dk = P['sand'][i]; Q = [(x, y0 + amp * (.62 * math.sin(x / 330 + sd) + .38 * math.sin(x / 151 + sd * 2))) for x in range(-20, w + 41, 20)]; poly(c, Q + [(w + 40, h + 20), (-20, h + 20)]); lgrad(c, 0, y0 - amp, 0, y0 + 260 + 240 * i, ((0, lt), (1, dk))); c.fill(); c.save(); poly(c, Q + [(w + 40, h + 20), (-20, h + 20)]); c.clip()
        for j in range(26):      # wind ripples
            yy = y0 + 46 + (h - y0) * (j / 26) ** 1.35; x = R.uniform(-60, w); L_ = R.uniform(150, 460); c.new_path(); c.move_to(x, yy); c.curve_to(x + L_ * .3, yy - 12, x + L_ * .7, yy + 10, x + L_, yy - 4); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*mix(rgb(dk), rgb(P['ink']), .35), .22); c.set_line_width(4 + 3 * i); c.stroke()
        c.restore(); line(c, Q, 5 + i, rgb(P['crest']), .55)
    for i in range(46): v = R.random() ** 1.2; x, y = R.uniform(0, w), hz + 150 + (h - hz - 150) * v; q = 5 + 16 * v; oval(c, x, y, q, q * .55); fillc(c, mix(rgb(P['sand'][1][1]), rgb(P['ink']), .4), .55); oval(c, x - q * .2, y - q * .2, q * .5, q * .22); fillc(c, rgb(P['crest']), .35)
    for i in range(7): x, y = R.uniform(30, w - 30), hz + R.uniform(110, 190); shrub(c, x, y, R.uniform(26, 54), mix(rgb(P['ink']), rgb('5E8A5A'), .15 if dark else .45), i)
    _des[key] = s; return s
def shrub(c, x, y, s, col, seed=0):
    R = random.Random(seed)
    for i in range(11): a = -math.pi / 2 + (i - 5) * .24 + R.uniform(-.08, .08); L_ = s * R.uniform(.7, 1.1); line(c, [(x, y), (x + math.cos(a) * L_ * .6, y + math.sin(a) * L_ * .5), (x + math.cos(a) * L_, y + math.sin(a) * L_)], max(2, s * .07), col); c.arc(x + math.cos(a) * L_, y + math.sin(a) * L_, s * .08, 0, 2 * math.pi); fillc(c, col)
def bg_(c, tod='night', hz=900, dx=-210, dy=0, a=1.0, sky=True):
    """The desert, painted past its own edges."""
    c.set_source_surface(desert(tod, hz, sky=sky), dx, dy); q = c.get_source(); q.set_filter(cairo.FILTER_BILINEAR); q.set_extend(cairo.EXTEND_PAD); c.paint() if a >= .999 else c.paint_with_alpha(a)

# ---------- the cactus ----------
G, G_D, G_L, SPINE = '58B074', '2F7F5C', '9ADB8C', 'FFF3CF'
def _off(P, d):
    out = []
    for i, (x, y) in enumerate(P): a, b = P[max(0, i - 1)], P[min(len(P) - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1; out.append((x - dy / n * d, y + dx / n * d))
    return out
def _tube(c, P, w, q, ink, lw, seed=0, spines=True):
    line(c, P, w + 2 * lw, ink); line(c, P, w, q(G)); line(c, _off(P, w * .30), w * .30, q(G_D), .55); line(c, _off(P, -w * .33), w * .12, q(G_L), .85)
    for k in (-.14, .10, .34): line(c, _off(P, w * k)[1:-1], w * .050, mix(q(G_D), ink, .45), .8)
    if spines:
        R = random.Random(seed)
        for k in (-.27, -.02, .22):
            O = _off(P, w * k)
            for i in range(1, len(O) - 1, 2):
                x, y = O[i]; y += R.uniform(-.004, .004)
                for a in (-2.2, -1.57, -.94): line(c, [(x, y), (x + math.cos(a) * .017, y + math.sin(a) * .017)], .0042, q(SPINE), .95)
def _arm(k, h0, L_, a, reach=.175):
    """The middle line of an arm: out of the trunk, round the elbow, along the forearm. a: 0 up, 1.57 straight out, 3.14 down."""
    S, E_ = (k * .03, -h0), (k * reach, -h0); d = (k * math.sin(a), -math.cos(a)); M_ = (E_[0] + d[0] * .085, E_[1] + d[1] * .085); P = [((1 - u) ** 2 * S[0] + 2 * (1 - u) * u * E_[0] + u * u * M_[0], (1 - u) ** 2 * S[1] + 2 * (1 - u) * u * E_[1] + u * u * M_[1]) for u in [i / 8 for i in range(9)]]; n = 6; return P + [(M_[0] + d[0] * (L_ - .085) * i / n, M_[1] + d[1] * (L_ - .085) * i / n) for i in range(1, n + 1)]
def saguaro(c, x, y, s, t=0, al=0.0, ar=0.0, lit=1.0, lean=0.0, holes=1.0, blink=0.0, flower=0.0, sweat=0.0, feet=0.0, mound=1.0, front=(False, False), hl=.47, hr=.57, ll=.27, lr=.22, tod=None):
    """A giant cactus. x, y: where it stands; s: height; al, ar: angle of the left and the right forearm (0 up, 1.57 straight out, 3.14 down); holes: the two woodpecker holes that look like eyes; feet: root toes that stick out. Returns the tips and middles of both arms on the screen."""
    q = lambda col: nt(col, lit, (.10, .09, .26)); ink = mix((.03, .02, .10), INK, lit); lw = .0135; c.save(); c.translate(x, y); c.rotate(lean); c.scale(s, s); w = .172; aw = .108; PL, PR = _arm(-1, hl, ll, al), _arm(1, hr, lr, ar)
    if feet > .01:
        for i, k in enumerate((-1.1, -.4, .4, 1.1)): f = feet * (.05 + .02 * math.sin(t * 14 + i * 2)); line(c, [(k * .05, -.03), (k * .09, .0 + f * .3), (k * .11, f)], .046, ink); line(c, [(k * .05, -.03), (k * .09, .0 + f * .3), (k * .11, f)], .024, q('B98A5A'))
    soft(c, 0, .004, .21 * min(1, mound), .034, (.06, .03, .12), .55) if mound > .01 else None
    for P, fr, sd in ((PL, front[0], 1), (PR, front[1], 2)): _tube(c, P, aw, q, ink, lw, sd) if not fr else None
    T_ = [(0, .06 - (1.06 - w / 2) * i / 22) for i in range(23)]; c.save(); c.rectangle(-1, -1.6, 2, 1.606); c.clip(); _tube(c, T_, w, q, ink, lw, 5); c.restore()
    if holes > .01:
        for hx, hy, r in ((-.034, -.818, .0175), (.040, -.812, .0195), (.004, -.738, .0150)):
            oval(c, hx, hy, r * 1.36, r * 1.5); fillc(c, q('C79A62'), .95); oval(c, hx, hy, r, r * 1.14)
            if blink > .5 and hy < -.78: fillc(c, q(G)); c.new_path(); c.move_to(hx - r, hy); c.curve_to(hx - r * .5, hy + r * .7, hx + r * .5, hy + r * .7, hx + r, hy); c.set_source_rgb(*ink); c.set_line_width(.0075); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            else: fillc(c, (.05, .03, .09)); oval(c, hx - r * .2, hy + r * .5, r * .5, r * .3); fillc(c, q('7A5236'), .5)
    for P, fr, sd in ((PL, front[0], 1), (PR, front[1], 2)): _tube(c, P, aw, q, ink, lw, sd) if fr else None
    if flower > .01:
        for fx, fy, r in ((-.040, -1.0, .034), (.034, -1.012, .038), (-.002, -1.030, .042)):
            r *= flower; [(oval(c, fx + math.cos(a) * r * .62, fy + math.sin(a) * r * .5, r * .42, r * .30, a), fill_stroke(c, q('FFF8F0'), .006 * flower, ink)) for a in [i * math.pi / 3.5 for i in range(7)]]; c.arc(fx, fy, r * .34, 0, 2 * math.pi); fill_stroke(c, q(SUN), .006 * flower, ink)
    if sweat > .01: v = (t * .9) % 1; oval(c, .070 + .012 * v, -.90 + .16 * v, .011, .017); fill_stroke(c, rgb('AEE6FF'), .006, ink)
    if mound > .01: oval(c, 0, .006, .150 * mound, .024 * mound); fillc(c, q('8C5A6A') if tod is None else mix(rgb(SAND[tod]['sand'][1][0]), rgb(SAND[tod]['sand'][1][1]), .35))
    c.restore(); cs, sn = math.cos(lean), math.sin(lean); W_ = lambda p: (x + s * (p[0] * cs - p[1] * sn), y + s * (p[0] * sn + p[1] * cs)); return dict(tl=W_(PL[-1]), tr=W_(PR[-1]), ml=W_(PL[-4]), mr=W_(PR[-4]), top=W_((0, -1)), eyes=W_((0, -.815)))
def shadow_of(c, draw, x, y, dx, dy, a=.45, col=(.16, .08, .30)):
    """The shadow of something that stands at x, y: draw(c) paints it with its foot at 0, 0. A point one unit up lands dx, dy away on the ground."""
    c.push_group(); c.save(); c.transform(cairo.Matrix(1, 0, -dx, -dy, x, y)); draw(c); c.restore(); g = c.pop_group(); c.set_source_rgba(*col, a); c.mask(g)

# ---------- signs that hang on it ----------
def board_sign(c, x, y, w, h, letter, lab, icon=None, col=EMBER, rot=0.0, hook=None, good=0.0, bad=0.0, size=66, k=1.0, bs=1.0):
    """Cardboard sign on two strings. hook: the point it hangs from."""
    if k <= .02: return
    if hook: [line(c, [(hook[0] + d * 10, hook[1]), (x + d * w * .30, y - h * .46)], 9, INK) for d in (-1, 1)]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); rr(c, -w / 2, -h / 2 + 10, w, h, 18); c.set_source_rgba(0, 0, 0, .30); c.fill(); rr(c, -w / 2, -h / 2, w, h, 18); fill_stroke(c, rgb('E9C48E'), 13); c.save(); rr(c, -w / 2, -h / 2, w, h, 18); c.clip(); [line(c, [(-w / 2, -h / 2 + 14 + i * 22), (w / 2, -h / 2 + 14 + i * 22)], 2.5, rgb('B98A52'), .35) for i in range(int(h / 22) + 1)]; c.restore(); rr(c, -w / 2 + 14, -h / 2 + 14, w - 28, h - 28, 10); c.set_source_rgba(1, .97, .90, .45); c.set_line_width(5); c.stroke()
    if icon: icon(c, 0, -h * .16)
    y0 = h * .30 if icon else h * .10
    for j, q in enumerate(lab): text(c, q, 0, y0 + (j - (len(lab) - 1) / 2) * size * 1.04 + size * .30, size, INK)
    c.arc(-w * .42, -h * .46, 44 * bs, 0, 2 * math.pi); fill_stroke(c, col, 11 * bs); text(c, letter, -w * .42, -h * .46 + 20 * bs, 56 * bs, PAPER)
    if bad > 0: rr(c, -w / 2, -h / 2, w, h, 18); c.set_source_rgba(.10, .08, .22, .50 * min(1, bad * 5)); c.fill(); cross_(c, 0, -h * .04, min(w, h) * .34, bad)
    if good > 0: tick_(c, w * .40, -h * .40, 52, good)
    c.restore()
def timer3(c, x, y, u, r=74):
    """3, 2, 1. u: 0..1."""
    n = max(1, 3 - int(u * 3)); fr = (u * 3) % 1
    with Cam(c, 1 + .18 * (1 - ease(fr * 2.5)), x, y): c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, INK, 6, PAPER); c.set_line_width(14); c.set_source_rgb(*SUN); c.arc(x, y, r - 12, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, 1 - u)); c.stroke(); text(c, str(n), x, y + 30, 88, PAPER)

# ---------- the sun ----------
def mad_sun(c, x, y, r, t=0, k=1.0, col=None, rays_=True):
    """The sun. k: how angry it is."""
    col = col or mix(SUN, rgb('FF4A2E'), .45 * k); glow(c, x, y, r * 3.6, mix(SUN_L, rgb('FF7A3A'), k), .75)
    if rays_: [(c.save(), c.translate(x, y), c.rotate(i * math.pi / 8 + t * .35), poly(c, [(r * 1.16, -r * .13), (r * (1.52 + .10 * math.sin(t * 7 + i * 2)), 0), (r * 1.16, r * .13)]), c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, col, r * .055), c.restore()) for i in range(16)]
    c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, mix(col, SUN_L, .25), r * .075)
    if k > .05:
        for q in (-1, 1): c.arc(x + q * r * .36, y + r * .02, r * .125, 0, 2 * math.pi); fillc(c, INK); c.arc(x + q * r * .36 + r * .04, y - r * .03, r * .04, 0, 2 * math.pi); fillc(c, (1, 1, 1)); line(c, [(x + q * r * .60, y - r * .36 * k), (x + q * r * .16, y - r * .10 * k)], r * .115, INK)
        c.new_path(); c.arc(x, y + r * .66, r * .30, math.pi * 1.18, math.pi * 1.82); c.set_source_rgb(*INK); c.set_line_width(r * .095); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def heat_hud(c, minute, deg, t, a=1.0, y=214):
    """After sunrise the bar on top is a thermometer."""
    if a <= .01: return
    if a < .999: c.push_group()
    p = clamp((deg - 70) / 45); rr(c, 84, y - 62, 912, 124, 62); c.set_source_rgba(*mix(INK, rgb('5A1420'), .75 * p), .88); c.fill(); hm, ap = fmt(minute); text(c, hm, 122, y + 25, 74, PAPER, align='l'); text(c, ap, 128 + tw(hm, 74), y + 25, 36, SUN, align='l'); x0, x1 = 440, 776; c.set_line_cap(cairo.LINE_CAP_ROUND); line(c, [(x0, y), (x1, y)], 26, (1, 1, 1), .16)
    lgrad(c, x0, 0, x1, 0, ((0, 'FFD23F'), (.55, 'FF7A2E'), (1, 'F0283C'))); c.set_line_width(26); c.move_to(x0, y); c.line_to(max(x0 + .1, lerp(x0, x1, p)), y); c.stroke(); mad_sun(c, x0 - 6, y, 25, t, .3 + .7 * p, rays_=False); text(c, f'{int(deg)}', 814, y + 25, 74, mix(SUN, rgb('FF6A4A'), p), align='l'); q = 822 + tw(f'{int(deg)}', 74); c.arc(q + 12, y - 20, 11, 0, 2 * math.pi); c.set_source_rgb(*mix(SUN, rgb('FF6A4A'), p)); c.set_line_width(7); c.stroke()
    if a < .999: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def shimmer(c, t, y0=900, y1=1300, n=9, a=.35):
    """Hot air over the ground."""
    for i in range(n): y = lerp(y0, y1, i / n) + 8 * math.sin(t * 3 + i); x = (i * 173 + t * 60) % 1300 - 110; P = [(x + 26 * j, y + 9 * math.sin(j * 1.1 + t * 7 + i)) for j in range(9)]; line(c, P, 7, (1, 1, .92), a * (.5 + .5 * math.sin(t * 2 + i * 1.7)))

# ---------- things ----------
def bottle(c, x, y, s, rot=0.0, fill=0.0, t=0.0, cap_=False):
    """Water bottle, mouth up. x, y: its middle; s: height; fill: how full."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .040; c.set_line_join(cairo.LINE_JOIN_ROUND)
    def body(): c.new_path(); c.move_to(-.17, -.24); c.curve_to(-.17, -.33, -.085, -.34, -.085, -.41); c.line_to(.085, -.41); c.curve_to(.085, -.34, .17, -.33, .17, -.24); c.line_to(.17, .42); c.curve_to(.17, .48, .15, .50, .10, .50); c.line_to(-.10, .50); c.curve_to(-.15, .50, -.17, .48, -.17, .42); c.close_path()
    body(); c.set_source_rgba(.78, .93, 1, .42); c.fill()
    if fill > .01: c.save(); body(); c.clip(); c.rotate(-rot); yy = lerp(.5, -.34, fill); poly(c, [(-1, yy + .012 * math.sin(t * 8)), (1, yy - .012 * math.sin(t * 8)), (1, 1), (-1, 1)]); fillc(c, '5CC4F5', .95); c.restore()
    body(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke(); line(c, [(-.095, -.16), (-.095, .34)], .035, (1, 1, 1), .75); rr(c, -.17, .02, .34, .20, .01); fill_stroke(c, rgb('3E8FE0'), lw * .7); rr(c, -.105, -.50 if cap_ else -.455, .21, .10 if cap_ else .055, .02); fill_stroke(c, rgb('3E8FE0') if cap_ else rgb('BFE6FA'), lw * .8); c.restore()
def drop_(c, x, y, r, col='8FDCFF', lw=None): c.new_path(); c.move_to(x, y - r * 1.5); c.curve_to(x + r * .9, y - r * .2, x + r, y + r * .2, x + r, y + r * .25); c.arc(x, y + r * .25, r, 0, math.pi); c.curve_to(x - r, y + r * .2, x - r * .9, y - r * .2, x, y - r * 1.5); c.close_path(); fill_stroke(c, rgb(col), lw or r * .28); c.arc(x - r * .34, y + r * .10, r * .22, 0, 2 * math.pi); fillc(c, (1, 1, 1), .9)
def straw(c, a, b, w=20):
    line(c, [a, b], w + 12, INK); line(c, [a, b], w, PAPER); n = 9
    for i in range(n): u, v = (i + .1) / n, (i + .55) / n; line(c, [(lerp(a[0], b[0], u), lerp(a[1], b[1], u)), (lerp(a[0], b[0], v), lerp(a[1], b[1], v))], w * .86, rgb('F0283C')) if i % 2 == 0 else None
def granola(c, x, y, s, rot=0.0, wrap=1.0, bite=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .035; rr(c, -.50, -.15, 1.0, .30, .05); fill_stroke(c, rgb('C98F4E'), lw); R = random.Random(4); [(oval(c, R.uniform(-.44, .44), R.uniform(-.11, .11), R.uniform(.025, .05), R.uniform(.018, .034), R.uniform(0, 3)), fillc(c, (rgb('F2D9A0'), rgb('7A4A2A'), rgb('E8B45C'))[i % 3])) for i in range(34)]
    if wrap > .02: c.new_path(); xx = lerp(-.5, .20, wrap); c.move_to(-.56, -.19); c.line_to(xx, -.19); [c.line_to(xx + (.05 if i % 2 else 0), -.19 + .38 * i / 6) for i in range(1, 7)]; c.line_to(-.56, .19); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('E8475F'), lw); line(c, [(-.48, -.19), (-.48, .19)], .018, INK, .5); text(c, 'GRANOLA', (xx - .44) / 2, .033, min(.13, (xx + .44) / 3.75), PAPER)
    c.restore()
def tumbler(c, x, y, s, fill=.7, col='7ADB4E', t=0.0, fizz=1.0, lab=None):
    """A big drinking glass. x, y: the middle of its foot."""
    c.save(); c.translate(x, y); c.scale(s, s); lw = .032
    def body(): c.new_path(); c.move_to(-.36, -1.0); c.line_to(-.27, 0); c.line_to(.27, 0); c.line_to(.36, -1.0); c.close_path()
    body(); c.set_source_rgba(.85, .95, 1, .30); c.fill(); c.save(); body(); c.clip(); yy = -.96 * fill; P = [(-.4 + .08 * i, yy + .012 * math.sin(i * 1.4 + t * 6)) for i in range(11)]; poly(c, P + [(.4, .1), (-.4, .1)]); lgrad(c, 0, yy, 0, 0, ((0, mix(rgb(col), (1, 1, 1), .35)), (.25, col), (1, mix(rgb(col), INK, .25)))); c.fill(); R = random.Random(3)
    if fizz > .01:
        for i in range(26): v = (t * R.uniform(.5, 1.2) + R.random()) % 1; px = R.uniform(-.26, .26); r = R.uniform(.010, .030); c.arc(px + .01 * math.sin(v * 14 + i), lerp(-.03, yy, v), r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .75); c.set_line_width(.008); c.stroke()
    c.restore(); body(); c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); line(c, [(-.26, -.86), (-.20, -.20)], .030, (1, 1, 1), .7)
    if lab: rr(c, -.24, -.52, .48, .24, .03); fill_stroke(c, PAPER, lw * .8); [text(c, q, 0, -.435 + .105 * j, .095, INK) for j, q in enumerate(lab)]
    c.restore()
def tumbleweed(c, x, y, r, t=0.0, col='A8743E'):
    c.save(); c.translate(x, y); c.rotate(t * 5); R = random.Random(5)
    for i in range(16): a = R.uniform(0, 6.28); b = a + R.uniform(1.6, 3.4); c.new_path(); c.move_to(math.cos(a) * r, math.sin(a) * r); c.curve_to(R.uniform(-r, r) * .7, R.uniform(-r, r) * .7, R.uniform(-r, r) * .7, R.uniform(-r, r) * .7, math.cos(b) * r, math.sin(b) * r); c.set_source_rgb(*(INK if i < 5 else rgb(col))); c.set_line_width(r * (.09 if i < 5 else .06)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()
def map_pin(c, x, y, s, lab=('YOU ARE', 'HERE')):
    """Red pin, its point at x, y."""
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.move_to(0, 0); c.curve_to(-.10, -.28, -.42, -.44, -.42, -.80); c.arc(0, -.80, .42, math.pi, 2 * math.pi); c.curve_to(.42, -.44, .10, -.28, 0, 0); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('F0283C'), .045); oval(c, -.20, -1.02, .10, .05, -.7); fillc(c, (1, 1, 1), .6); [text(c, q, 0, -.80 + .17 * j, .155, PAPER) for j, q in enumerate(lab)]; c.restore()
def rock(c, x, y, s, tod='hot', seed=1):
    P = SAND[tod]; R = random.Random(seed); Q = [(x + s * (-.5 + i / 6), y - s * (.34 + R.uniform(-.06, .10)) * math.sin(math.pi * (i + .35) / 6.7)) for i in range(7)]; poly(c, [(x - s * .55, y)] + Q + [(x + s * .56, y)]); c.set_line_join(cairo.LINE_JOIN_ROUND); lgrad(c, 0, y - s * .4, 0, y, ((0, mix(rgb(P['crest']), rgb(P['sand'][1][1]), .45)), (1, mix(rgb(P['sand'][2][1]), rgb(P['ink']), .35)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(max(5, s * .055)); c.stroke()

# ---------- the kangaroo rat ----------
FURR, FURR_D, FURR_L = 'E9B473', 'B97F48', 'FFF3DD'
def krat(c, x, y, s, t=0, face=1, hop=0.0, look=(0, 0), blink=0.0, lit=1.0, paw=0.0, smug=0.0, tail=0.0, mouth=0.0):
    """A kangaroo rat. x, y: ground; s: its height; hop: in the air; paw: a small hand held up."""
    q = lambda col: nt(col, lit, (.10, .09, .26)); ink = mix((.03, .02, .10), INK, lit); lw = .036; c.save(); c.translate(x, y - hop); c.scale(face * s, s); fs = lambda col, k=1.0: fill_stroke(c, q(col), lw * k, ink); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); w = .06 * math.sin(t * 3) + tail
    for wd, cc in ((.095, ink), (.045, q(FURR_D))): c.new_path(); c.move_to(-.26, -.16); c.curve_to(-.62, -.02, -.86, -.20 + w, -1.02, -.58 + w); c.set_source_rgb(*cc); c.set_line_width(wd); c.stroke()
    c.save(); c.translate(-1.04, -.64 + w); c.rotate(-.5); oval(c, 0, -.06, .085, .17); fs('6A4630', .8); oval(c, 0, -.17, .055, .075); fs('FFFFFF', .7); c.restore()      # the tuft
    f = clamp(hop / max(1, s * .3)); line(c, [(-.10, -.16), (-.24, -.03 + .16 * f), (.20 - .22 * f, -.02 + .10 * f)], .125, ink); line(c, [(-.10, -.16), (-.24, -.03 + .16 * f), (.20 - .22 * f, -.02 + .10 * f)], .062, q(FURR_L))      # the long foot
    c.new_path(); c.move_to(.12, -.62); c.curve_to(-.20, -.66, -.46, -.42, -.40, -.17); c.curve_to(-.36, .02, .10, .02, .22, -.13); c.curve_to(.32, -.28, .30, -.50, .12, -.62); c.close_path(); fs(FURR); c.save(); c.new_path(); c.move_to(.12, -.62); c.curve_to(-.20, -.66, -.46, -.42, -.40, -.17); c.curve_to(-.36, .02, .10, .02, .22, -.13); c.curve_to(.32, -.28, .30, -.50, .12, -.62); c.close_path(); c.clip(); oval(c, .20, -.20, .19, .30, .25); fillc(c, q(FURR_L)); oval(c, -.26, -.30, .16, .34, .5); fillc(c, q(FURR_D), .35); c.restore()
    oval(c, -.13, -.20, .185, .155, -.35); fs(FURR, .8)
    for a in ((.235, -.36), (.16, -.33)): h = (a[0] + .14, a[1] + .02 - .22 * paw * (a[0] > .2)); line(c, [a, (a[0] + .09, a[1] + .07 - .06 * paw), h], .070, ink); line(c, [a, (a[0] + .09, a[1] + .07 - .06 * paw), h], .032, q(FURR_L))
    oval(c, .085, -.925, .085, .105, -.35); fs(FURR_D, .8); oval(c, .275, -.940, .075, .095, .1); fs(FURR, .8); oval(c, .275, -.930, .040, .056, .1); fillc(c, q('F2A9A0'))      # ears
    c.new_path(); c.move_to(.02, -.80); c.curve_to(.06, -.98, .34, -.99, .43, -.80); c.curve_to(.475, -.75, .535, -.68, .522, -.618); c.curve_to(.55, -.53, .36, -.50, .20, -.52); c.curve_to(.02, -.55, -.02, -.68, .02, -.80); c.close_path(); fs(FURR); c.save(); c.new_path(); c.move_to(.02, -.80); c.curve_to(.06, -.98, .34, -.99, .43, -.80); c.curve_to(.475, -.75, .535, -.68, .522, -.618); c.curve_to(.55, -.53, .36, -.50, .20, -.52); c.curve_to(.02, -.55, -.02, -.68, .02, -.80); c.close_path(); c.clip(); oval(c, .40, -.53, .26, .10); fillc(c, q(FURR_L)); oval(c, .10, -.70, .06, .05); fillc(c, q(FURR_L)); c.restore()
    ex, ey = .315, -.765; oval(c, ex, ey, .088, .098)
    if blink > .5: fillc(c, q(FURR_D)); c.new_path(); c.arc(ex, ey - .02, .075, .2, math.pi - .2); c.set_source_rgb(*ink); c.set_line_width(.03); c.stroke()
    else:
        fillc(c, (.06, .04, .10)); c.arc(ex + .028 + .02 * look[0], ey - .034 + .02 * look[1], .028, 0, 2 * math.pi); fillc(c, (1, 1, 1)); c.arc(ex - .030, ey + .034, .013, 0, 2 * math.pi); fillc(c, (1, 1, 1), .8)
        if smug > .1: c.rectangle(ex - .092, ey - .100, .184, .060); c.set_source_rgb(*q(FURR)); c.fill(); line(c, [(ex - .10, ey - .040), (ex + .10, ey - .040)], .028, ink)
    oval(c, .520, -.640, .030, .024); fillc(c, q('E8788A')); [line(c, [(.45, -.590 + .02 * i), (.61 + .02 * i, -.605 + .07 * i)], .008, (1, 1, 1), .8) for i in (-1, 0, 1)]
    if mouth > .05: oval(c, .43, -.560, .03, .035 * mouth); fillc(c, ink)
    c.restore()

# ---------- the ranger ----------
SKIN, SKIN_D, HAIR, SHIRT, HATC = 'B9784F', '8E5636', '2E1E2A', 'D9CFA8', 'D8AE6C'
def ranger_head(c, x, y, r, look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, mood='calm', shades=0.0, t=0.0, face=True):
    """shades: 0 no sunglasses, 1 on her eyes, .5 pushed down her nose."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); lw = .115; fs = lambda col, k=1.0: fill_stroke(c, rgb(col) if isinstance(col, str) else col, lw * k); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    sw = .05 * math.sin(t * 2.2); c.new_path(); c.move_to(.52, .30); c.curve_to(1.02, .42, 1.14 + sw, 1.05, .98 + sw, 1.72); c.curve_to(.86 + sw, 1.86, .72 + sw, 1.70, .70 + sw, 1.50); c.curve_to(.72, 1.10, .60, .86, .40, .70); c.close_path(); fs(HAIR); rr(c, .70, 1.10, .34, .15, .05); fs('E8475F', .7)      # plait
    c.arc(0, 0, 1.0, 0, 2 * math.pi); fs(SKIN if face else HAIR)
    if face:
        lx, ly = look[0] * .13, look[1] * .10; c.save(); c.arc(0, 0, .95, 0, 2 * math.pi); c.clip(); c.new_path(); c.move_to(-1.1, -.10); c.curve_to(-.7, -.02, -.5, -.42, .1, -.46); c.curve_to(.5, -.44, .8, -.2, 1.1, -.12); c.line_to(1.1, -1.2); c.line_to(-1.1, -1.2); c.close_path(); fillc(c, HAIR); c.restore(); c.arc(0, 0, 1.0, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
        for k in (-1, 1): oval(c, k * .60 + lx * .5, .36, .14, .09); fillc(c, 'E8735A', .45)
        for k in (-1, 1):
            px, py = k * .36 + lx, .06 + ly
            if blink > .5: c.set_source_rgb(*INK); c.set_line_width(.09); c.move_to(px - .12, py); c.line_to(px + .12, py); c.stroke()
            elif mood == 'shock': oval(c, px, py, .20, .24); fill_stroke(c, (1, 1, 1), .06); c.arc(px + lx * .4, py + ly * .5, .085, 0, 2 * math.pi); fillc(c, INK)
            else: oval(c, px, py, .105, .155); fillc(c, INK); c.arc(px + .035, py - .06, .036, 0, 2 * math.pi); fillc(c, (1, 1, 1))
            b = .10 if mood in ('shock', 'worry') else 0; line(c, [(px - k * .16, py - .30 - b * 1.4), (px + k * .15, py - .28 + b * .2)], .085, rgb(HAIR))
        c.new_path(); c.arc(lx * 1.3, .28 + ly, .085, .1 * math.pi, .9 * math.pi); c.set_source_rgb(*rgb(SKIN_D)); c.set_line_width(.07); c.stroke(); my = .56 + ly
        if talk > .08: oval(c, lx, my, .17, .05 + .13 * min(1, talk)); fs('5A1C2C', .6)
        elif mood in ('worry', 'shock'): c.move_to(lx - .15, my + .03); c.line_to(lx + .15, my + .03); c.set_source_rgb(*INK); c.set_line_width(.085); c.stroke()
        else: c.new_path(); c.arc(lx, my - .14, .24, .2 * math.pi, .8 * math.pi); c.set_source_rgb(*INK); c.set_line_width(.085); c.stroke()
        if shades > .02:
            yy = lerp(.40, .05, clamp(shades * 2 - 1)) if shades < 1 else .05
            for k in (-1, 1): rr(c, k * .37 - .27 + lx, yy - .18, .54, .37, .15); fill_stroke(c, rgb('23264E'), .07); line(c, [(k * .37 - .12 + lx, yy - .08), (k * .37 - .02 + lx, yy + .08)], .05, (1, 1, 1), .4)
            line(c, [(-.12 + lx, yy - .05), (.12 + lx, yy - .05)], .08, INK)
    # the flat hat
    c.new_path(); c.move_to(-.68, -.56); c.curve_to(-.66, -1.02, -.56, -1.42, -.34, -1.46); c.curve_to(-.20, -1.48, -.12, -1.36, 0, -1.36); c.curve_to(.12, -1.36, .20, -1.48, .34, -1.46); c.curve_to(.56, -1.42, .66, -1.02, .68, -.56); c.close_path(); fs(HATC); line(c, [(-.20, -1.30), (-.12, -1.02)], .05, rgb('9C7238')); line(c, [(.20, -1.30), (.12, -1.02)], .05, rgb('9C7238')); poly(c, [(-.69, -.74), (.69, -.74), (.70, -.56), (-.70, -.56)]); fs('6A4326', .7); oval(c, 0, -.56, 1.55, .20); fs(HATC); oval(c, 0, -.60, 1.25, .10); fillc(c, 'F0CB8C', .7); c.restore()
def ranger(c, x, y, r, t=0, hands=None, bends=(1, -1), front=(True, True), face_=True, **k):
    """Waist up. hands: from the head, in r."""
    lw = r * .115; a = ((x - r * .84, y + r * 1.75), (x + r * .84, y + r * 1.75)); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in (hands or ((-1.0, 3.2), (1.0, 3.2)))]
    for i in (0, 1): sleeve(c, a[i], H_[i], r * .92, bends[i], rgb(SHIRT), rgb(SKIN)) if H_[i] and not front[i] else None
    c.new_path(); c.move_to(x - r * 1.16, y + r * 9); c.curve_to(x - r * 1.20, y + r * 1.9, x - r * 1.0, y + r * 1.16, x, y + r * 1.02); c.curve_to(x + r * 1.0, y + r * 1.16, x + r * 1.20, y + r * 1.9, x + r * 1.16, y + r * 9); c.close_path(); fill_stroke(c, rgb(SHIRT), lw); c.save(); c.rectangle(x - r * 1.3, y + r * 4.5, r * 2.6, r * 5); c.clip(); c.new_path(); c.move_to(x - r * 1.16, y + r * 9); c.line_to(x - r * 1.17, y + r * 4.5); c.line_to(x + r * 1.17, y + r * 4.5); c.line_to(x + r * 1.16, y + r * 9); c.close_path(); fill_stroke(c, rgb('4C6A4A'), lw); c.restore(); rr(c, x - r * 1.17, y + r * 4.36, r * 2.34, r * .30, r * .05); fill_stroke(c, rgb('6A4326'), lw * .8)
    if face_:
        poly(c, [(x - r * .46, y + r * 1.02), (x, y + r * 1.42), (x - r * .22, y + r * 1.66), (x - r * .66, y + r * 1.20)]); fill_stroke(c, rgb('EFE7C6'), lw * .7); poly(c, [(x + r * .46, y + r * 1.02), (x, y + r * 1.42), (x + r * .22, y + r * 1.66), (x + r * .66, y + r * 1.20)]); fill_stroke(c, rgb('EFE7C6'), lw * .7); line(c, [(x, y + r * 1.5), (x, y + r * 4.3)], r * .05, INK, .6); [(c.arc(x, y + r * q, r * .05, 0, 2 * math.pi), fillc(c, INK)) for q in (2.0, 2.7, 3.4)]
        c.save(); c.translate(x + r * .56, y + r * 2.15); c.new_path(); [c.line_to(math.cos(-math.pi / 2 + i * math.pi / 5) * r * (.24 if i % 2 == 0 else .11), math.sin(-math.pi / 2 + i * math.pi / 5) * r * (.24 if i % 2 == 0 else .11)) for i in range(10)]; c.close_path(); fill_stroke(c, SUN, lw * .6); c.restore(); rr(c, x - r * .92, y + r * 2.02, r * .74, r * .26, r * .05); fill_stroke(c, rgb('3E5A3C'), lw * .6); text(c, 'RANGER', x - r * .55, y + r * 2.21, r * .165, PAPER)
    rr(c, x - r * .30, y + r * .82, r * .60, r * .34, r * .1); fill_stroke(c, rgb(SKIN_D), lw * .8) if face_ else None; ranger_head(c, x, y, r, t=t, face=face_, **k)
    for i in (0, 1): sleeve(c, a[i], H_[i], r * .92, bends[i], rgb(SHIRT), rgb(SKIN)) if H_[i] and front[i] else None
def truck(c, x, y, s, t=0, dust=1.0, rolling=1.0):
    """Ranger pickup from the side, facing left. x, y: ground under its middle; s: length."""
    c.save(); c.translate(x, y); c.scale(s, s); b = .006 * math.sin(t * 31) * rolling; lw = .016
    if dust > .02:
        for i in range(12): v = (t * 1.2 + i / 12) % 1; puff(c, .40 + .75 * v, -.05 - .22 * v * (1 + .4 * math.sin(i * 2)), .06 + .15 * v, rgb('F2D29A'), .60 * (1 - v) * dust)
    c.save(); c.translate(0, b); c.set_line_join(cairo.LINE_JOIN_ROUND); c.new_path(); c.move_to(-.50, -.10); c.line_to(-.50, -.24); c.curve_to(-.48, -.28, -.36, -.29, -.27, -.30); c.line_to(-.19, -.44); c.curve_to(-.17, -.46, -.15, -.46, -.12, -.46); c.line_to(.09, -.46); c.curve_to(.11, -.46, .12, -.45, .12, -.43); c.line_to(.12, -.30); c.line_to(.50, -.30); c.line_to(.50, -.10); c.close_path(); fill_stroke(c, rgb('F7F4EA'), lw); c.save(); c.clip(); c.restore()
    poly(c, [(-.235, -.30), (-.168, -.425), (-.05, -.425), (-.05, -.30)]); fill_stroke(c, rgb('9FD6F0'), lw * .8); poly(c, [(-.02, -.30), (-.02, -.425), (.085, -.425), (.085, -.30)]); fill_stroke(c, rgb('9FD6F0'), lw * .8); c.rectangle(-.49, -.205, .98, .05); fillc(c, '3E7A4C'); text(c, 'RANGER', .30, -.215, .075, rgb('3E7A4C')); line(c, [(-.035, -.29), (-.035, -.12)], .010, INK); rr(c, -.010, -.262, .05, .016, .006); fillc(c, INK); rr(c, -.51, -.225, .035, .055, .01); fill_stroke(c, SUN_L, lw * .7); rr(c, -.525, -.125, .06, .040, .01); fill_stroke(c, rgb('8E97B4'), lw * .7); rr(c, -.13, -.505, .20, .040, .015); fill_stroke(c, rgb('FFB02E'), lw * .8); c.restore()
    for wx in (-.31, .31): c.arc(wx, -.085, .098, 0, 2 * math.pi); fillc(c, INK); c.arc(wx, -.085, .045, 0, 2 * math.pi); fill_stroke(c, rgb('C9D0E0'), lw * .7); [line(c, [(wx, -.085), (wx + .035 * math.cos(-t * 12 * rolling + j * 2.09), -.085 + .035 * math.sin(-t * 12 * rolling + j * 2.09))], .008, INK) for j in range(3)]
    c.restore()

def signpost(c, x, y, s, boards, lit=1.0, t=0.0):
    """A leaning post with boards that point nowhere good. boards: (words, side)."""
    c.save(); c.translate(x, y); c.rotate(-.05); c.scale(s, s); q = lambda col: nt(col, lit); ink = mix((.03, .02, .10), INK, lit); rr(c, -.035, -1.0, .07, 1.02, .012); fill_stroke(c, q('A8764A'), .022, ink)
    for i, (lab, sd) in enumerate(boards):
        w, h, yy = .84, .17, -.90 + i * .215; c.save(); c.translate(sd * .06, yy); c.rotate((-.04, .05, -.02)[i % 3]); a, b = -w / 2, w / 2; pts = [(a, -h / 2), (b, -h / 2), (b + .11, 0), (b, h / 2), (a, h / 2)] if sd > 0 else [(b, -h / 2), (a, -h / 2), (a - .11, 0), (a, h / 2), (b, h / 2)]; poly(c, pts); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('E9C48E'), .022, ink); text(c, lab, sd * .02, .042, .118, INK); c.restore()
    c.restore()
def cracked(c, tod='dusk', seed=2, w=1300, h=H):
    """Dry ground from straight above, broken into plates. Cached; blit at -110."""
    key = ('crk', tod, seed)
    if key in _des: return _des[key]
    P = SAND[tod]; s, q = surface(w, h); vgrad(q, [(0, P['sand'][0][0]), (1, P['sand'][1][1])], 0, h, w, h); R = random.Random(seed); n, m = 7, 11; X = [[(i * w / (n - 1) + (R.uniform(-60, 60) if 0 < i < n - 1 else 0), j * h / (m - 1) + R.uniform(-56, 56)) for i in range(n)] for j in range(m)]
    for j in range(m - 1):
        for i in range(n - 1):
            Q = [X[j][i], X[j][i + 1], X[j + 1][i + 1], X[j + 1][i]]; cx, cy = sum(p[0] for p in Q) / 4, sum(p[1] for p in Q) / 4; Q = [(lerp(cx, a, .94), lerp(cy, b, .94)) for a, b in Q]; poly(q, Q); q.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(q, mix(rgb(P['sand'][0][0]), rgb(P['sand'][1][1]), R.uniform(0, .5)), 9, mix(rgb(P['ink']), (0, 0, 0), .2)); line(q, [Q[0], Q[1]], 6, rgb(P['crest']), .5); line(q, [Q[0], Q[3]], 5, rgb(P['crest']), .3)
    _des[key] = s; return s
def egg(c, x, y, s, k=1.0, t=0.0):
    """An egg that fries on a rock. k: how done it is."""
    c.save(); c.translate(x, y); c.scale(s, s * .55); c.new_path()
    for i in range(14): a = i * math.pi / 7; r = .5 * (1 + .14 * math.sin(i * 2.4)) * (.6 + .4 * k); c.line_to(math.cos(a) * r, math.sin(a) * r)
    c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(rgb('E8F4FF'), (1, 1, 1), k), .06); c.restore(); c.save(); c.translate(x, y - s * .06); c.scale(1, .72); c.arc(0, 0, s * .17, 0, 2 * math.pi); fill_stroke(c, rgb('FFB52E'), s * .035); c.arc(-s * .05, -s * .05, s * .045, 0, 2 * math.pi); fillc(c, (1, 1, 1), .9); c.restore()
    for i in range(3): v = (t * .8 + i / 3) % 1; P_ = [(x + s * (-.22 + .22 * i) + 9 * math.sin(j * 1.2 + t * 6), y - s * (.16 + .5 * v) - j * s * .05) for j in range(6)]; line(c, P_, 7, (1, 1, 1), .7 * (1 - v) * k)
def mercury(c, x, y0, y1, v, t=0.0, burst=0.0, w=84):
    """A big thermometer. v: 0..1; burst: the top blows off."""
    rr(c, x - w / 2, y0, w, y1 - y0 + 40, w / 2); fill_stroke(c, PAPER, 16); c.arc(x, y1 + 66, w * .86, 0, 2 * math.pi); fill_stroke(c, PAPER, 16); yy = lerp(y1, y0 + 30, clamp(v)); line(c, [(x, y1 + 60), (x, yy)], w * .42, rgb('F0283C')); c.arc(x, y1 + 66, w * .60, 0, 2 * math.pi); fillc(c, 'F0283C'); c.arc(x - w * .2, y1 + 50, w * .14, 0, 2 * math.pi); fillc(c, (1, 1, 1), .8)
    for i in range(6): line(c, [(x + w * .20, lerp(y1, y0 + 40, i / 5)), (x + w * .44, lerp(y1, y0 + 40, i / 5))], 7, INK)
    if burst > 0:
        R = random.Random(2)
        for i in range(22): a = R.uniform(-2.9, -.24); d = 640 * burst * R.uniform(.5, 1.1); drop_(c, x + math.cos(a) * d, y0 + math.sin(a) * d + 620 * burst * burst, R.uniform(12, 24), 'F0283C') if burst < 1 else None
