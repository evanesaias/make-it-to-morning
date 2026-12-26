"""Set pieces for Night 28: a cold river in spring, looked at from downstream (sunset, dusk, night, late night and sunrise), cut open from the side, and from above; a beaver with a pencil behind his ear who can sit, swim, talk and slap his tail, his three kids,
a red canoe from the side, from the front and upside down, him on his back, crawling, holding on and in striped underwear, a tree in the water that lets the river through, a snowman that melts, a lodge without a roof, the same lodge cut open with a canoe on top, a shelter from a tarp, a second canoe."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays, ripples, splash, drops, bubbles, bubble_, longjohns
from assets_ski import cross_, tick_, shake
from assets_cave import soundword
from assets_sea import bustv, herov, sitv, vest_big, VEST, nt
from runstory import bow, heropack, RIB
from assets_poles import face26

def fd(a, b, k): return mix(rgb(a) if isinstance(a, str) else a, rgb(b) if isinstance(b, str) else b, clamp(k))
TOD28 = {
 'sunset': dict(sky=('2A1B5E', '7A3A8E', 'EE6E62', 'FFCB90'), hill='7A4A92', far='533A7E', tree='27325F', near='131E44', snow=('FAD3CC', '9079BA'), bank='3B3566', water=('FFC890', 'E07C74', '8A4F9C', '3B4186', '1E2B66'), foam='FFF1E0', star=.15, lit=.90),
 'dusk':   dict(sky=('10144A', '35357F', '8C5290', 'E09A92'), hill='46417F', far='30376F', tree='1B2854', near='0D1738', snow=('B4AEE4', '5E60A6'), bank='28305A', water=('D09AA4', '77609E', '40488C', '253272', '152050'), foam='E2DEFF', star=.6, lit=.74),
 'night':  dict(sky=('060A28', '111C52', '27478A'), hill='20386F', far='18305F', tree='11254A', near='081430', snow=('7D97D4', '35508F'), bank='1A2A52', water=('4A74B2', '2C5494', '1C3C74', '12295A', '0B1A3C'), foam='C6DCFF', star=1, lit=.62),
 'late':   dict(sky=('040919', '0A1E40', '1A5072'), hill='17455F', far='123A56', tree='0C2A46', near='05142A', snow=('6CA0C2', '2A5478'), bank='11294A', water=('3A7E98', '20607E', '144464', '0C304E', '071C34'), foam='BCECF6', star=1, lit=.56),
 'dawn':   dict(sky=('4E54AE', 'DB7AA2', 'FFB37C', 'FFEBB6'), hill='AE709E', far='90609A', tree='505088', near='2E3268', snow=('FFF3E4', 'DDB0CC'), bank='70598E', water=('FFE8AE', 'FFBE94', 'DC8AA6', '9070B4', '5852A0'), foam='FFFCF0', star=0, lit=1.0),
}
for _q in TOD28.values(): _q['foam'] = rgb(_q['foam'])
HZ28 = 610
def sm28(t, sp, ph=0.0): return math.sin(t * sp + ph)
def bend28(y, hz=HZ28): return 120 * math.exp(-max(0, y - hz) / 90)
def bank28(y, side, hz=HZ28):
    """x of the river bank at height y. side: -1 left, 1 right."""
    dy = max(0, y - hz); hw = 46 + .66 * dy + .00016 * dy * dy; w = clamp(dy / 420, .10, 1.7); return 540 + bend28(y, hz) + side * (hw + w * (15 * math.sin(y * .019 + side * 1.3) + 9 * math.sin(y * .047 + side * 2.2)))
_r28 = {}
def spruce28(c, x, y, s, col, sn=None, seed=0):
    """A spruce with snow on its boughs."""
    pine(c, x, y, s, col, seed)
    if sn:
        R = random.Random(seed + 50)
        for i in range(1, 7):
            w = s * (.035 + .205 * (i / 7) ** .9); yy = y - s + s * .86 * i / 7
            for sd in (-1, 1):
                if R.random() < .62: a = R.uniform(.25, .55); line(c, [(x + sd * w * a, yy - s * .012 - s * .040 * (1 - a)), (x + sd * w * (a + .32), yy + s * .012)], s * .017, sn, .85)
def birch28(c, x, y, s, P, lean=0.0, seed=0, crown=True):
    R = random.Random(seed); lit = P['lit']; ink = mink(lit); w = s * .046; X = lambda u: x + lean * s * u + s * .012 * math.sin(u * 5 + seed); tw = mix(ink, rgb(P['tree']), .35)
    if crown:
        for i in range(13):
            u = R.uniform(.42, .97); sd = 1 if i % 2 else -1; q = 1.25 - u; b = (X(u), y - s * u); e = (b[0] + sd * s * R.uniform(.12, .26) * q, b[1] - s * R.uniform(.10, .19) * q); line(c, [b, ((b[0] + e[0]) / 2 + sd * s * .02, (b[1] + e[1]) / 2 + s * .008), e], w * .36 * q, tw)
            for k in (.45, .75, 1): m = (lerp(b[0], e[0], k), lerp(b[1], e[1], k)); line(c, [m, (m[0] + sd * s * .035, m[1] - s * .055)], w * .15, tw)
    T_ = [(X(u) + side * w * .5 * (1 - .74 * u), y - s * u) for side, U in ((-1, [i / 8 for i in range(9)]), (1, [1 - i / 8 for i in range(9)])) for u in U]; poly(c, T_); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('F4EEE8', lit * .94), w * .30, ink)
    for i in range(12): u = (i + R.uniform(.1, .9)) / 13; sd = R.choice((-1, 1)); q = w * (1 - .74 * u); px = X(u); py = y - s * u; line(c, [(px + sd * q * .42, py), (px + sd * q * .02, py + q * .12)], q * .20, ink, .8)
def sky28(tod, w=1500, h=2300, hz=HZ28 + 190, seed=28):
    """The sky alone. Drawn once per light, 210 px wider on the left and 190 higher than the screen."""
    if ('sky', tod) in _r28: return _r28['sky', tod]
    P = TOD28[tod]; s, c = surface(w, h); R = random.Random(seed); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz + 10, w, h)
    if P['star'] > .05:
        for _ in range(170): c.new_path(); c.arc(R.uniform(0, w), R.uniform(8, hz - 260), R.uniform(1, 2.9), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, P['star'] * R.uniform(.2, .9)); c.fill()
    for i in range(9):      # long flat clouds
        x, y, L_ = R.uniform(0, w), hz - R.uniform(150, 480), R.uniform(190, 460); q = fd(P['sky'][-1], (1, 1, 1), .25) if tod in ('sunset', 'dawn', 'dusk') else rgb(P['sky'][-1])
        for k in range(3): rr(c, x - L_ / 2 + 46 * k, y + 15 * k, L_ - 84 * k, 11, 6); fillc(c, q, .20 if tod != 'late' else .12)
    _r28['sky', tod] = s; return s
def land28(tod, w=1500, h=2300, hz=HZ28 + 190, seed=28):
    """Hills and both banks with their trees, on nothing."""
    if ('land', tod) in _r28: return _r28['land', tod]
    P = TOD28[tod]; s, c = surface(w, h, True); R = random.Random(seed)
    for base, amp, sd, col in ((hz - 34, 92, 3, P['hill']), (hz - 6, 52, 11, P['far'])):
        RR = random.Random(sd); ph = [RR.uniform(0, 6) for _ in range(3)]; c.new_path(); c.move_to(-10, h)
        for x in range(-10, w + 31, 15): u = x / w; c.line_to(x, base - amp * (.55 * math.sin(u * 5 + ph[0]) + .30 * math.sin(u * 12 + ph[1]) + .5) - (4 * math.sin(x * .21) if amp < 60 else 0))
        c.line_to(w + 20, h); c.close_path(); fillc(c, col)
    for i in range(64): x = i * w / 62 + R.uniform(-12, 12); pine(c, x, hz + 16, R.uniform(70, 150), fd(P['far'], P['tree'], R.uniform(.1, .6)), i)
    for side in (-1, 1):      # the banks: snow that is going, wet ground
        ys = list(range(HZ28, 2120, 18)); E = [(bank28(y, side) + 210, y + 190) for y in ys]; edge = -40 if side < 0 else w + 40; poly(c, [(edge, hz - 4)] + E + [(edge, h + 40)]); lgrad(c, 0, hz, 0, h, ((0, fd(P['bank'], P['snow'][1], .45)), (.5, P['bank']), (1, P['near']))); c.fill()
        for i in range(30):
            v = R.random() ** 1.5; y = HZ28 + 14 + 1100 * v; z = .16 + 1.25 * v; x = bank28(y, side) + side * (30 + R.uniform(0, 1) * 760 * (.35 + .65 * v)); a, b = R.uniform(90, 220) * z, R.uniform(18, 36) * z; oval(c, x + 210, y + 190 + b * .3, a * 1.03, b * 1.05); fillc(c, P['snow'][1]); oval(c, x + 210, y + 190, a, b); fillc(c, P['snow'][0])
    for i in range(46):
        side = 1 if i % 2 else -1; v = (i / 46) ** 1.25; y = HZ28 + 10 + 560 * v; z = .28 + 1.35 * v; off = R.uniform(50, 190) * (.5 + z) + (420 * v if i > 36 else 0); x = bank28(y, side) + side * off; q = fd(P['tree'], P['near'], v)
        if R.random() < .20 and v > .12: birch28(c, x + 210, y + 190, 560 * z, P, -side * R.uniform(-.02, .09), i)
        else: spruce28(c, x + 210, y + 190, R.uniform(330, 440) * z, q, fd(P['snow'][0], q, .30) if v > .08 else None, i)
    _r28['land', tod] = s; return s
def water28(c, t, P, y0=HZ28, y1=H + 60, v=1.0, a=1.0, x=None, seed=4, n=74):
    """The river between its banks, running toward us."""
    ys = list(range(int(y0), int(y1), 14)); L_ = [(bank28(y, -1) + 5 * math.sin(t * 2.1 + y * .05), y) for y in ys]; R_ = [(bank28(y, 1) + 5 * math.sin(t * 1.8 + y * .045), y) for y in ys]; c.save(); poly(c, L_ + R_[::-1]); lgrad(c, 0, y0, 0, y1, [(p, q) for p, q in zip((0, .07, .24, .52, 1), P['water'])]); c.fill_preserve(); c.clip()
    R = random.Random(seed)
    for i in range(n):
        sp = R.uniform(.16, .26) * v; u = (R.random() + t * sp) % 1; w = u ** 2.4; y = y0 + (y1 - y0) * w; q = R.uniform(-.96, .96); hw = (bank28(y, 1) - bank28(y, -1)) / 2; m = (bank28(y, 1) + bank28(y, -1)) / 2; z = .05 + 1.1 * w ** .8; Lx = R.uniform(60, 190) * z; X = m + q * hw; k = R.random(); col = P['foam'] if k < .62 else P['water'][min(4, 1 + int(4 * w ** .5))]; al = (R.uniform(.22, .62) if k < .62 else .55) * min(1, 9 * u, 7 * (1 - u))
        dx = q * 22 * z; c.new_path(); c.move_to(X - Lx / 2, y + 7 * z); c.curve_to(X - Lx * .2, y - 9 * z, X + Lx * .2, y - 9 * z, X + Lx / 2 + dx, y + 7 * z); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(2 + 9 * z); c.set_source_rgba(*(rgb(col) if isinstance(col, str) else col), al * a); c.stroke()
    for k in (-1, 1):      # foam along the banks
        for i in range(26): u = (i / 26 + t * .10 * v) % 1; w = u ** 2.0; y = y0 + (y1 - y0) * w; z = .10 + 1.0 * w; oval(c, bank28(y, k) - k * 7 * z, y, 30 * z * (1 + .3 * math.sin(i * 2.1 + t * 3)), 9 * z); fillc(c, P['foam'], .55 * min(1, 8 * u))
    c.restore()
def river28(c, t, tod='sunset', v=1.0, dx=0.0, tod2=None, k=0.0, sun=None, water=True, land=True):
    """The whole view. tod2, k: on the way to another light. sun: (x, y, r, how strong)."""
    P = TOD28[tod]
    def lay(s): c.set_source_surface(s, -210 + dx, -190); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    lay(sky28(tod))
    if sun: rays(c, sun[0], sun[1], t, .07 * sun[3], 16, rgb('FFFFFF'), 1500); sun_(c, sun[0], sun[1], sun[2], t, sun[3])
    if land: blit(c, land28(tod), -210 + dx, -190)
    if water: water28(c, t, P, v=v)
    if tod2 and k > .01: c.push_group(); river28(c, t, tod2, v, dx, water=water, sun=sun, land=land); c.pop_group_to_source(); c.paint_with_alpha(k)
def rock28(c, x, y, s, P, seed=1, t=0.0, snow_=.6, foam=1.0):
    """A stone in the river with the water round it."""
    R = random.Random(seed); lit = P['lit']; ink = mink(lit); pts = [(x + s * .62 * math.cos(a) * R.uniform(.9, 1.1), y - s * .30 + s * .42 * math.sin(a) * R.uniform(.9, 1.1)) for a in [2 * math.pi * i / 9 for i in range(9)]]
    c.save(); c.rectangle(x - s * 2, y - s * 2, s * 4, s * 2 + s * .02); c.clip(); poly(c, pts); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('6E7196', lit), s * .07, ink); c.save(); poly(c, pts); c.clip(); oval(c, x + s * .28, y - s * .05, s * .5, s * .5); fillc(c, mt('4C4F78', lit), .8)
    if snow_ > .02: oval(c, x - s * .08, y - s * .66, s * .56 * snow_ + s * .1, s * .22); fillc(c, P['snow'][0])
    c.restore(); poly(c, pts); c.set_source_rgb(*ink); c.set_line_width(s * .07); c.stroke(); c.restore()
    if foam > .02: [(oval(c, x + s * u * .82, y + s * .05 * math.cos(u * 2) + s * .02 * math.sin(t * 5 + u * 6), s * .16, s * .055), fillc(c, P['foam'], .85 * foam)) for u in [(-1 + 2 * i / 10) for i in range(11)]]

# ---------------- the beaver ----------------
BV, BVD, BVL, BVM, BTAIL, BTOOTH, BPAW = 'A5683E', '74432B', 'C98B58', 'E3B27E', '4B3A48', 'FF9A2E', '5A3630'
KID = ('B9784A', '86502F', 'DB9F68', 'EFC492')
def _bskull(c): path(c, ('M', 0, -.96), ('C', .52, -1.00, .96, -.66, 1.02, -.14), ('C', 1.06, .10, 1.22, .26, 1.14, .54), ('C', 1.04, .86, .66, .98, 0, .98), ('C', -.66, .98, -1.04, .86, -1.14, .54), ('C', -1.22, .26, -1.06, .10, -1.02, -.14), ('C', -.96, -.66, -.52, -1.00, 0, -.96), 'Z')
def pencil28(c, x, y, s, rot, lit=1.0):
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); poly(c, [(-.5, -.09), (.34, -.09), (.54, 0), (.34, .09), (-.5, .09)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('FFC93D', lit), .07, ink); poly(c, [(.34, -.09), (.54, 0), (.34, .09)]); fillc(c, mt('F4DDB8', lit)); poly(c, [(.45, -.04), (.54, 0), (.45, .04)]); fillc(c, ink); line(c, [(-.46, 0), (.32, 0)], .02, ink, .5); rr(c, -.62, -.09, .14, .18, .04); fill_stroke(c, mt('F0708A', lit), .06, ink); c.restore()
def bhead28(c, x, y, r, t=0.0, look=(0, 0), lid=.46, talk=0.0, tilt=0.0, brow=(0, 0), blink=0.0, lit=1.0, pencil=1.0, turn=0.0, kid=False, wet=0.0, mood='calm', ears=0.0, squash=0.0, back=False):
    """The beaver, face to face (back: from behind). r: half the width of his head. lid: how far his eyes are shut (he is never impressed). brow: (left, right) up. turn: his face points left (-1) or right (1). mood: calm, wide, laugh, grin. kid: smaller teeth, bigger eyes, no pencil."""
    A, D, L_, M_ = KID if kid else (BV, BVD, BVL, BVM); ink = mink(lit); q = lambda col, k=0: mt(col, lit); lw = .088; tx = turn * .30
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r * (1 + squash * .10), r * (1 - squash * .12)); fs = lambda col, k=1.0: fill_stroke(c, q(col), lw * k, ink); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 1): ex, ey = k * .80 - tx * .4, -.70 + .06 * ears * math.sin(t * 9 + k); c.new_path(); c.arc(ex, ey, .27, 0, 2 * math.pi); fs(D); c.new_path(); c.arc(ex + k * .01, ey + .03, .14, 0, 2 * math.pi); fillc(c, q('E8A88A'))
    _bskull(c); fs(A); c.save(); _bskull(c); c.clip()
    for k in (-1, 1): oval(c, k * 1.06, .30, .34, .80); fillc(c, q(D), .50)
    oval(c, tx * .5, -.92, .60, .30); fillc(c, q(D), .35); oval(c, -.34, -.62, .30, .15, -.4); fillc(c, q(L_), .55)
    c.restore()
    for i, a in enumerate((-.34, 0, .32)): path(c, ('M', a - .10 + tx * .3, -.90), ('C', a - .06 + tx * .3, -1.10, a + .02 + tx * .3, -1.16, a + .13 + tx * .3, -1.20 + .05 * i), ('C', a + .12 + tx * .3, -1.06, a + .12 + tx * .3, -.98, a + .10 + tx * .3, -.88), 'Z'); fs(A if i != 1 else D, .75)
    if back: (pencil28(c, -.98, -.62, 1.02, 2.62 - math.pi, lit) if pencil > .1 and not kid else None); c.restore(); return
    m = .30 * clamp(talk) if mood != 'laugh' else .24 + .18 * clamp(talk)
    if m > .02 or mood == 'laugh': path(c, ('M', -.40 + tx, .62), ('C', -.36 + tx, .78 + 1.5 * m, .36 + tx, .78 + 1.5 * m, .40 + tx, .62), 'Z'); fs('5A1E2A', .8); oval(c, tx, .76 + .85 * m, .20, .5 * m); fillc(c, q('EE8E8E'))
    else: path(c, ('M', -.30 + tx, .70), ('C', -.22 + tx, .92, .22 + tx, .92, .30 + tx, .70), 'Z'); fs(M_, .8)
    tw_, th = (.115, .24) if kid else (.165, .40)      # two teeth, orange
    for k in (0, 1): X = tx - tw_ + k * tw_; rr(c, X, .60, tw_, th, .05); fs(BTOOTH, .60); line(c, [(X + tw_ * .32, .74), (X + tw_ * .32, .60 + th * .74)], .032, (1, 1, .9), .55 * lit)
    for k in (-1, 1): oval(c, k * .33 + tx, .44, .40, .30, k * .12); fs(M_, .85)
    oval(c, tx, .30, .34, .24); fillc(c, q(M_)); path(c, ('M', tx - .31, .10), ('C', tx - .30, -.06, tx + .30, -.06, tx + .31, .10), ('C', tx + .30, .28, tx + .12, .36, tx, .37), ('C', tx - .12, .36, tx - .30, .28, tx - .31, .10), 'Z'); fs('3A2436', .8); oval(c, tx - .11, .07, .10, .05, -.2); fillc(c, (1, 1, 1), .55 * lit)
    for k in (-1, 1):
        for i in range(3): c.new_path(); c.arc(tx + k * (.36 + .12 * i), .44 + .06 * (i % 2), .026, 0, 2 * math.pi); fillc(c, ink, .85)
        for i in range(2): line(c, [(tx + k * .62, .44 + .10 * i), (tx + k * 1.24, .36 + .24 * i)], .026, ink, .55)
    R_ = .235 if kid else .200
    for i, k in enumerate((-1, 1)):
        ex, ey = k * .44 + tx * .85, -.20; W_ = R_ * (1.22 if mood == 'wide' else 1)
        if mood == 'laugh' or blink > .6: c.new_path(); (c.arc(ex, ey + .10, R_ * .95, math.pi * 1.12, math.pi * 1.88) if mood == 'laugh' else c.arc(ex, ey - .06, R_ * .95, math.pi * .15, math.pi * .85)); c.set_source_rgb(*ink); c.set_line_width(lw * 1.1); c.stroke()
        else:
            oval(c, ex, ey, W_, W_ * 1.10); c.set_source_rgb(*mt((1, 1, 1), .35 + .65 * lit)); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .85); c.stroke(); c.save(); oval(c, ex, ey, W_, W_ * 1.10); c.clip(); px, py = ex + look[0] * .085, ey + .02 + look[1] * .085; c.new_path(); c.arc(px, py, .105 if not kid else .135, 0, 2 * math.pi); fillc(c, ink); c.new_path(); c.arc(px + .035, py - .045, .036, 0, 2 * math.pi); fillc(c, (1, 1, 1))
            l = lid if mood != 'wide' else 0
            if l > .02: c.rectangle(ex - W_ * 1.3, ey - W_ * 1.5, W_ * 2.6, W_ * (.42 + 2.1 * l)); fillc(c, q(D)); line(c, [(ex - W_ * 1.3, ey - W_ * 1.08 + W_ * 2.1 * l), (ex + W_ * 1.3, ey - W_ * 1.08 + W_ * 2.1 * l)], lw * .9, ink)
            c.restore()
        if not kid: b = brow[i]; line(c, [(ex - k * .16, ey - .33 - .15 * b), (ex + k * .20, ey - .36 - .20 * b + .04)], .115, ink)
    if pencil > .1 and not kid: pencil28(c, .98 - tx * .5, -.62, 1.02, -2.62, lit)
    if wet > .05: R = random.Random(5); [(path(c, ('M', a, b - .14), ('C', a + .09, b, a + .06, b + .09, a, b + .09), ('C', a - .06, b + .09, a - .09, b, a, b - .14), 'Z'), fill_stroke(c, rgb('BFE9FA'), .03, ink)) for a, b in [(R.uniform(-1, 1), -.5 + 1.5 * ((t * .8 + R.random()) % 1)) for _ in range(5)]]
    c.restore()
def btail28(c, x, y, s, rot=0.0, lit=1.0, bend=0.0):
    """His tail: a paddle with a net on it. x, y: where it grows; s: its length; rot 0: it points right."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); P = (('M', 0, -.10), ('C', .18, -.22, .36, -.30, .62, -.28 - bend * .1), ('C', .92, -.26 - bend * .3, 1.04, -.12 - bend * .4, 1.04, -bend * .4), ('C', 1.04, .14 - bend * .4, .92, .27 - bend * .3, .62, .28 - bend * .1), ('C', .36, .30, .18, .20, 0, .10), 'Z'); path(c, *P); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt(BTAIL, lit), .052, ink); c.save(); path(c, *P); c.clip(); [(line(c, [(-.1 + .115 * i, -.5), (.35 + .115 * i, .5)], .020, mt('7E6474', lit), .9), line(c, [(-.1 + .115 * i, .5), (.35 + .115 * i, -.5)], .020, mt('7E6474', lit), .9)) for i in range(10)]; c.restore(); path(c, *P); c.set_source_rgb(*ink); c.set_line_width(.052); c.stroke(); c.restore()
def paw28(c, x, y, r, lit=1.0, k=1):
    """A small dark hand with fingers. r: the head it belongs to."""
    ink = mink(lit); [line(c, [(x, y), (x + r * .24 * math.sin(a) * 1.0, y + r * .24 * math.cos(a))], r * .15, ink) for a in (-.7, -.1, .5)]; [line(c, [(x, y), (x + r * .23 * math.sin(a), y + r * .23 * math.cos(a))], r * .075, mt(BPAW, lit)) for a in (-.7, -.1, .5)]; c.new_path(); c.arc(x, y, r * .17, 0, 2 * math.pi); fill_stroke(c, mt(BPAW, lit), r * .07, ink)
def barm28(c, a, h, r, bend, lit=1.0, kid=False):
    e = joint(*a, *h, r * .62, r * .62, bend); ink = mink(lit); line(c, [a, e, h], r * .46, ink); line(c, [a, e, h], r * .31, mt((KID if kid else (BV, BVD))[0], lit)); paw28(c, h[0], h[1], r, lit)
def beaver28(c, x, y, r, t=0.0, lit=1.0, hands=None, front=(True, True), tail=1.0, tside=1, trot=None, kid=False, breathe=1.0, feet=True, hop=0.0, hold=None, item=None, lean=0.0, sq=0.0, **hd):
    """Sitting upright, facing us. x, y: the ground under him; r: half the width of his head (he is about 4.3 r high). hands: from the head, in r. item(c): drawn between his body and his hands. sq: squashed after a jump. Returns the middle of his head."""
    A, D, L_, M_ = KID if kid else (BV, BVD, BVL, BVM); ink = mink(lit); br = .03 * math.sin(t * 2.4) * breathe; y -= hop; Hh = 3.30 * (1 - .10 * sq); hx, hy = x + lean * r, y - r * Hh + r * br; q = lambda col: mt(col, lit); lw = r * .088; c.set_line_join(cairo.LINE_JOIN_ROUND)
    if tail > .02: btail28(c, x + tside * r * .9, y - r * .42, r * 2.1 * tail, (0.05 if tside > 0 else math.pi - .05) if trot is None else trot, lit)
    w = 1 + .08 * sq; P = (('M', hx - r * .74, hy + r * .55), ('C', hx - r * 1.05, hy + r * 1.3, x - r * 1.62 * w, y - r * 1.35, x - r * 1.48 * w, y - r * .42), ('C', x - r * 1.36 * w, y + r * .06, x - r * .7, y + r * .06, x, y + r * .06), ('C', x + r * .7, y + r * .06, x + r * 1.36 * w, y + r * .06, x + r * 1.48 * w, y - r * .42), ('C', x + r * 1.62 * w, y - r * 1.35, hx + r * 1.05, hy + r * 1.3, hx + r * .74, hy + r * .55), 'Z'); path(c, *P); fill_stroke(c, q(A), lw, ink)
    c.save(); path(c, *P); c.clip(); oval(c, x + r * 1.45, y - r * 1.2, r * .55, r * 1.6); fillc(c, q(D), .5); oval(c, x, y - r * .75, r * .98, r * 1.38); fillc(c, q(L_), .92); [line(c, [(x - r * .5 + r * .34 * i, y - r * (1.45 - .22 * (i % 2))), (x - r * .42 + r * .34 * i, y - r * (1.30 - .22 * (i % 2)))], r * .05, q(D), .6) for i in range(4)]; c.restore(); path(c, *P); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    if feet:
        for k in (-1, 1): X = x + k * r * .92; [(oval(c, X + r * .20 * j, y + r * .06, r * .17, r * .24, .25 * j), fill_stroke(c, q(BPAW), r * .07, ink)) for j in (-1, 1, 0)]; oval(c, X, y - r * .10, r * .36, r * .20); fill_stroke(c, q(BPAW), r * .07, ink); oval(c, X, y - r * .14, r * .28, r * .13); fillc(c, q(BPAW))
    hands = hands or ((-.38, 1.62), (.38, 1.62)); SH = [(hx + k * r * .98, hy + r * 1.36) for k in (-1, 1)]; HP = [(hx + h[0] * r, hy + h[1] * r) if h else None for h in hands]
    for i in (0, 1):
        if HP[i] and not front[i]: barm28(c, SH[i], HP[i], r, (1, -1)[i], lit, kid)
    if item: item(c)
    bhead28(c, hx, hy, r, t, lit=lit, kid=kid, **hd)
    for i in (0, 1):
        if HP[i] and front[i]: barm28(c, SH[i], HP[i], r, (1, -1)[i], lit, kid)
    return hx, hy
def bstick28(c, x, y, L_, w, rot=0.0, lit=1.0, bites=True, seed=1):
    """A stick, chewed at both ends."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); P = [(-L_ / 2, -w * .10), (-L_ / 2 + w * .7, -w / 2), (L_ / 2 - w * .7, -w / 2), (L_ / 2, -w * .06), (L_ / 2 - w * .7, w / 2), (-L_ / 2 + w * .7, w / 2)]; poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('8A5E46', lit), w * .22, ink)
    for k in (-1, 1): poly(c, [(k * L_ / 2, -w * .08), (k * (L_ / 2 - w * .7), -w * .42), (k * (L_ / 2 - w * .95), w * .02), (k * (L_ / 2 - w * .7), w * .42)]); fillc(c, mt('F0CD98', lit))
    R = random.Random(seed); [line(c, [(a, R.uniform(-.25, .25) * w), (a + w * .8, R.uniform(-.25, .25) * w)], w * .09, ink, .5) for a in [R.uniform(-L_ * .4, L_ * .34) for _ in range(max(2, int(L_ / w / 2)))]]; c.restore()
def bswim28(c, x, wl, r, t=0.0, P=None, face=1, lit=.8, wake=1.0, back=1.0, kid=False, item=None, dip=0.0, **hd):
    """Swimming: his head on the water, a hump behind it, and a wake. wl: the water line; face: which way he swims."""
    P = P or TOD28['dusk']; b = r * .05 * math.sin(t * 5); ink = mink(lit); A = (KID if kid else (BV,))[0]; y = wl - r * .42 + b + dip * r
    c.save(); c.rectangle(x - 12 * r, wl - 9 * r, 24 * r, 9 * r + r * .05); c.clip()
    if back > .02: path(c, ('M', x - face * r * .6, wl + r * .4), ('C', x - face * r * 1.0, wl - r * .52, x - face * r * 2.6, wl - r * .50, x - face * r * 3.1, wl + r * .4), 'Z'); fill_stroke(c, mt(A, lit), r * .088, ink)
    if item: item(c, x, y)
    bhead28(c, x, y, r, t, lit=lit, turn=hd.pop('turn', face * .8), kid=kid, wet=hd.pop('wet', 0), **hd); c.restore()
    if wake > .02:
        for i in range(4): u = ((t * .9 + i / 4) % 1); L_ = r * (1.3 + 4.2 * u); [line(c, [(x + face * r * 1.15 - face * L_ * .10, wl + r * .06), (x + face * r * .6 - face * L_ * .55, wl + k * r * .16 * (1 + 2.2 * u)), (x - face * L_, wl + k * r * .30 * (1 + 2.2 * u))], r * .10 * (1 - .5 * u), P['foam'], .75 * (1 - u) * wake) for k in (-.35, 1)]
        [(oval(c, x + r * u, wl + r * .05 * math.sin(i * 1.9 + t * 6), r * .22, r * .09), fillc(c, P['foam'], .9)) for i, u in enumerate((-1.05, -.7, -.35, 0, .35, .7, 1.05))]

# ---------------- canoes ----------------
RED28, WOODG = 'D93A3E', 'C98F4E'
def _hull28(c): path(c, ('M', -.53, -.185), ('C', -.42, -.055, -.18, -.010, 0, -.010), ('C', .18, -.010, .42, -.055, .53, -.185), ('C', .57, -.10, .53, .055, .43, .115), ('C', .30, .165, -.30, .165, -.43, .115), ('C', -.53, .055, -.57, -.10, -.53, -.185), 'Z')
def canoe28(c, x, y, s, rot=0.0, lit=1.0, col=RED28, name='TIPSY', him=None, flip=1, inside=True, wl=None, stripe='FFF0DC'):
    """A canoe from the side. x, y: its middle; s: its length; flip -1: upside down. him(c): drawn inside, in units of s, sitting at (0, 0). wl: hide what is under this height on the screen."""
    ink = mink(lit); c.save()
    if wl is not None: c.rectangle(x - 2 * s, y - 3 * s, 4 * s, wl - y + 3 * s); c.clip()
    c.translate(x, y); c.rotate(rot); c.scale(s, s * flip); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if inside: path(c, ('M', -.50, -.165), ('C', -.40, -.10, -.18, -.065, 0, -.065), ('C', .18, -.065, .40, -.10, .50, -.165), ('C', .40, -.02, -.40, -.02, -.50, -.165), 'Z'); fill_stroke(c, mt('8A5A34', lit), .018, ink)
    if him: c.save(); c.rectangle(-2, -3, 4, 3.02); c.clip(); him(c); c.restore()
    _hull28(c); fill_stroke(c, mt(col, lit), .022, ink); c.save(); _hull28(c); c.clip(); path(c, ('M', -.7, .075), ('C', -.3, .125, .3, .125, .7, .075), ('L', .7, .3), ('L', -.7, .3), 'Z'); fillc(c, fd(mt(col, lit), ink, .34)); path(c, ('M', -.60, -.075), ('C', -.35, .032, .35, .032, .60, -.075)); c.set_source_rgba(*mt(stripe, lit), .95); c.set_line_width(.020); c.stroke(); c.restore()
    path(c, ('M', -.53, -.185), ('C', -.42, -.055, -.18, -.010, 0, -.010), ('C', .18, -.010, .42, -.055, .53, -.185)); c.set_source_rgb(*ink); c.set_line_width(.046); c.stroke_preserve(); c.set_source_rgb(*mt(WOODG, lit)); c.set_line_width(.024); c.stroke()
    if name: c.save(); c.scale(1, flip); text(c, name, -.25, (.082 if flip > 0 else -.045), .078, mt(stripe, lit)); c.restore()
    c.restore()
def canoefront28(c, x, y, s, roll=0.0, lit=1.0, col=RED28, him=None, bottom=0.0, stripe='FFF0DC', wl=None):
    """The same canoe coming straight at us. s: its width. roll: radians it has turned over. bottom: more than .5 shows its wet belly."""
    ink = mink(lit); c.save()
    if wl is not None: c.rectangle(x - 4 * s, y - 6 * s, 8 * s, wl - y + 6 * s); c.clip()
    c.translate(x, y); c.rotate(roll); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    oval(c, 0, -.20, .47, .13); fill_stroke(c, mt('6E4428', lit), .030, ink)
    if him: c.save(); c.rectangle(-4, -6, 8, 6.02); c.clip(); him(c); c.restore()
    H_ = (('M', 0, -.46), ('C', .06, -.34, .30, -.30, .50, -.22), ('C', .53, .06, .30, .38, 0, .44), ('C', -.30, .38, -.53, .06, -.50, -.22), ('C', -.30, -.30, -.06, -.34, 0, -.46), 'Z'); path(c, *H_); fill_stroke(c, mt(col, lit), .036, ink); c.save(); path(c, *H_); c.clip(); path(c, ('M', 0, -.46), ('L', .8, -.5), ('L', .8, .6), ('L', 0, .6), 'Z'); fillc(c, fd(mt(col, lit), ink, .16)); path(c, ('M', -.52, -.10), ('C', -.30, -.16, -.08, -.18, 0, -.30), ('C', .08, -.18, .30, -.16, .52, -.10)); c.set_source_rgba(*mt(stripe, lit), .95); c.set_line_width(.034); c.stroke(); c.restore()
    line(c, [(0, -.44), (0, .42)], .030, ink, .75); path(c, ('M', -.50, -.22), ('C', -.30, -.30, -.06, -.34, 0, -.46), ('C', .06, -.34, .30, -.30, .50, -.22)); c.set_source_rgb(*ink); c.set_line_width(.074); c.stroke_preserve(); c.set_source_rgb(*mt(WOODG, lit)); c.set_line_width(.038); c.stroke(); c.restore()
def paddle28(c, x, y, L_, rot=0.0, lit=1.0, col='E8B566'):
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(L_, L_); line(c, [(0, -.5), (0, .22)], .052, ink); line(c, [(0, -.5), (0, .22)], .028, mt(col, lit)); line(c, [(-.045, -.5), (.045, -.5)], .052, ink); line(c, [(-.045, -.5), (.045, -.5)], .026, mt(col, lit)); path(c, ('M', -.030, .16), ('C', -.09, .24, -.095, .36, -.07, .47), ('C', -.04, .52, .04, .52, .07, .47), ('C', .095, .36, .09, .24, .030, .16), 'Z'); fill_stroke(c, mt(RED28, lit), .022, ink); line(c, [(0, .2), (0, .46)], .012, ink, .5); c.restore()
def bag28(c, x, y, s, rot=0.0, lit=1.0, t=0.0, open_=0.0, ribbon=1.0, wet=0.0):
    """His yellow bag. x, y: its middle; s: its height."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); path(c, ('M', -.12, -.50), ('C', -.12, -.66, .12, -.66, .12, -.50)); c.set_source_rgb(*ink); c.set_line_width(.10); c.stroke_preserve(); c.set_source_rgb(*mt('D98E1E', lit)); c.set_line_width(.045); c.stroke()
    rr(c, -.36, -.50, .72, 1.0, .20); fill_stroke(c, mt(SUN, lit), .07, ink); rr(c, -.26, .02, .52, .36, .09); fill_stroke(c, mix(mt(SUN, lit), ink, .14), .05, ink); line(c, [(-.26, .14), (.26, .14)], .035, ink, .8)
    if open_ > .02: oval(c, 0, -.44, .33, .11 * open_ + .02); fill_stroke(c, mix(ink, mt(SUN, lit), .15), .05, ink)
    else: line(c, [(-.30, -.28), (.30, -.28)], .045, ink, .85); rr(c, -.05, -.33, .10, .16, .03); fill_stroke(c, mt(PAPER, lit), .03, ink)
    c.restore(); (bow(c, x + s * .30 * math.cos(rot) - s * .30 * math.sin(rot) * -1, y - s * .30, s * .30, t, .5, clamp(lit + .25), ink) if ribbon > .5 else None)
# ---------------- him in the river ----------------
def _boot28(c, x, y, r, rot, lit): c.save(); c.translate(x, y); c.rotate(rot); rr(c, -r * .30, -r * .24, r * .80, r * .48, r * .19); fill_stroke(c, mt(EMBER, lit), r * .10, mink(lit)); c.restore()
def onback28(c, x, y, r, t=0.0, lit=1.0, vest=True, arms=(.0, .0), toes=1.0, legs=True, hand=None, **face):
    """Him on his back in the water, seen from the side: his head on the left, his toes up on the right. x, y: his head. arms: the angle of each mitten that paddles. hand: a point his near hand holds."""
    ink = mink(lit); J = mt(TEAL, lit); face.setdefault('halo', False); face.setdefault('tilt', -.42)
    if legs:
        for i, k in enumerate((-1, 1)):
            q = .05 * math.sin(t * 5 + i * 2); P = [(x + r * 3.2, y + r * (.72 + .04 * k)), (x + r * 4.35, y + r * (.46 + q + .10 * k)), (x + r * 5.6, y + r * (.58 + q + .10 * k))]; line(c, P, r * .66, ink); line(c, P, r * .44, mt('3A3F70', lit)); _boot28(c, P[2][0] + r * .12, P[2][1] - r * .26 * toes, r, -math.pi / 2 * toes, lit)
    a = (x + r * 1.45, y + r * .55); h = (a[0] + r * 1.25, a[1] - r * .55 + r * .18 * math.sin(t * 4)); (sleeve(c, a, h, r * .92, -1, J, mt(EMBER, lit)) if not hand else None)
    path(c, ('M', x + r * .62, y + r * .16), ('C', x + r * 1.5, y - r * .24, x + r * 2.6, y - r * .12, x + r * 3.5, y + r * .28), ('C', x + r * 3.75, y + r * .60, x + r * 3.65, y + r * 1.0, x + r * 3.4, y + r * 1.12), ('C', x + r * 2.4, y + r * 1.42, x + r * 1.3, y + r * 1.42, x + r * .5, y + r * 1.0), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, J, r * .115, ink)
    if vest:
        path(c, ('M', x + r * .92, y + r * .06), ('C', x + r * 1.5, y - r * .28, x + r * 2.3, y - r * .24, x + r * 2.85, y - r * .02), ('C', x + r * 3.0, y + r * .5, x + r * 2.95, y + r * .9, x + r * 2.8, y + r * 1.28), ('C', x + r * 2.1, y + r * 1.40, x + r * 1.4, y + r * 1.36, x + r * .86, y + r * 1.18), ('C', x + r * 1.0, y + r * .8, x + r * 1.0, y + r * .4, x + r * .92, y + r * .06), 'Z'); fill_stroke(c, mt(VEST, lit), r * .10, ink)
        for u in (1.45, 2.15): line(c, [(x + r * u, y - r * .16), (x + r * (u + .08), y + r * .6), (x + r * u, y + r * 1.32)], r * .17, ink); line(c, [(x + r * u, y - r * .16), (x + r * (u + .08), y + r * .6), (x + r * u, y + r * 1.32)], r * .09, mt('3C4480', lit))
    head(c, x, y, r, **face); a = (x + r * 1.25, y + r * .80); h = hand or (a[0] + r * (1.15 + .25 * math.cos(t * 4)), a[1] + r * (.45 + .22 * math.sin(t * 4))); sleeve(c, a, h, r * .98, 1 if not hand else -1, J, mt(EMBER, lit))
def crawl28(c, x, y, r, t=0.0, lit=1.0, vest=True, reach=None, **face):
    """Him on his belly, swimming hard to the left, head up. x, y: his head."""
    ink = mink(lit); J = mt(TEAL, lit); w = t * 9; face.setdefault('halo', False); face.setdefault('look', (-1, .1)); sg = -1
    for i, k in enumerate((-1, 1)): q = math.sin(t * 16 + i * math.pi); P = [(x + r * 3.2, y + r * .92), (x + r * 4.3, y + r * (.95 + .18 * q)), (x + r * 5.4, y + r * (.92 - .28 * q))]; line(c, P, r * .64, ink); line(c, P, r * .42, mt('3A3F70', lit)); _boot28(c, P[2][0] + r * .15, P[2][1], r, .3 * q, lit)
    def arm_(ph, near):
        a = (x + r * (1.10 if near else 1.35), y + r * .95); u = (w + ph) % (2 * math.pi); h = (a[0] - r * 1.75 * math.cos(u) - r * .25, a[1] - r * 1.35 * max(-.35, math.sin(u))); sleeve(c, a, h, r * .98, 1 if math.sin(u) > 0 else -1, J, mt(EMBER, lit))
    arm_(math.pi, False); path(c, ('M', x + r * .55, y + r * .30), ('C', x + r * 1.4, y - r * .02, x + r * 2.6, y + r * .12, x + r * 3.5, y + r * .55), ('C', x + r * 3.7, y + r * .85, x + r * 3.6, y + r * 1.2, x + r * 3.3, y + r * 1.32), ('C', x + r * 2.3, y + r * 1.62, x + r * 1.2, y + r * 1.58, x + r * .45, y + r * 1.12), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, J, r * .115, ink)
    if vest: path(c, ('M', x + r * .95, y + r * .20), ('C', x + r * 1.5, y + r * .02, x + r * 2.2, y + r * .06, x + r * 2.8, y + r * .26), ('C', x + r * 2.95, y + r * .7, x + r * 2.9, y + r * 1.1, x + r * 2.75, y + r * 1.48), ('C', x + r * 2.1, y + r * 1.58, x + r * 1.4, y + r * 1.54, x + r * .88, y + r * 1.34), 'Z'); fill_stroke(c, mt(VEST, lit), r * .10, ink); line(c, [(x + r * 1.9, y + r * .06), (x + r * 1.98, y + r * .8), (x + r * 1.9, y + r * 1.54)], r * .16, ink); line(c, [(x + r * 1.9, y + r * .06), (x + r * 1.98, y + r * .8), (x + r * 1.9, y + r * 1.54)], r * .085, mt('3C4480', lit))
    head(c, x, y, r, **face); arm_(0, True)
def onwater28(c, wl, fn, t, P, x0=0, x1=W, sub=.30, amp=6.0):
    """Draw fn(c) so that what is under the water line can only just be seen, and lay the water line over it."""
    c.push_group(); fn(c); g = c.pop_group(); W_ = [(x, wl + amp * math.sin(x * .021 + t * 4) + amp * .5 * math.sin(x * .05 - t * 3)) for x in range(-200, W + 221, 20)]
    c.save(); poly(c, [(-200, -500)] + W_ + [(W + 220, -500)]); c.clip(); c.set_source(g); c.paint(); c.restore(); c.save(); poly(c, W_ + [(W + 220, H + 500), (-200, H + 500)]); c.clip(); c.set_source(g); c.paint_with_alpha(sub); c.restore()
    line(c, [p for p in W_ if x0 - 30 <= p[0] <= x1 + 30], 9, P['foam'], .85)
# ---------------- the river cut open ----------------
def side28(c, t, tod='sunset', wl=900, floor=1500, v=1.0, bank=True, dx=0.0, stones=True, deep=1.0):
    """The river from the side, running to the right: sky, the other bank, water, stones. wl: water line, floor: the bottom."""
    P = TOD28[tod]; c.set_source_surface(sky28(tod), -210, wl - HZ28 - 190 - 120); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    if bank:
        R = random.Random(7); base = wl - 96; c.new_path(); c.move_to(-60, wl + 10); [c.line_to(x, base - 130 - 50 * math.sin(x * .004 + 1) - 22 * math.sin(x * .013)) for x in range(-60, W + 81, 20)]; c.line_to(W + 80, wl + 10); c.close_path(); fillc(c, P['hill'])
        for i in range(30): x = (i * 71 + dx * .5) % (W + 420) - 210; pine(c, x, base - 10, 150 + 90 * R.random(), fd(P['far'], P['tree'], R.random()), i)
        for i in range(13): x = (i * 141 + dx) % (W + 640) - 320; (birch28(c, x, base + 30, 420, P, .03, i) if i % 5 == 2 else spruce28(c, x, base + 30 + 14 * (i % 3), 330 + 110 * R.random(), fd(P['tree'], P['near'], R.random() * .7), fd(P['snow'][0], P['tree'], .3), i))
        c.new_path(); c.move_to(-60, wl + 30); [c.line_to(x, base + 8 * math.sin(x * .011 + dx * .011)) for x in range(-60, W + 81, 20)]; c.line_to(W + 80, wl + 30); c.close_path(); fillc(c, P['bank'])
        for i in range(12): x = (i * 173 + dx) % (W + 500) - 250; oval(c, x, base + 26 + 10 * (i % 3), 120, 17); fillc(c, P['snow'][0], .95)
    lgrad(c, 0, wl, 0, max(floor, wl + 300) + 100, ((0, fd(P['water'][1], P['water'][2], .5)), (.18, P['water'][2]), (.55, P['water'][3]), (1, P['water'][4]))); c.rectangle(-80, wl, W + 160, H + 600); c.fill(); R = random.Random(11)
    for i in range(int(34 * deep)):
        u = (R.random() + t * R.uniform(.35, .7) * v) % 1; x = -260 + (W + 520) * u; y = wl + 40 + (floor - wl - 60) * R.random(); L_ = R.uniform(90, 260); line(c, [(x, y), (x + L_ * .5, y + 9 * math.sin(i + t * 3)), (x + L_, y)], R.uniform(3, 9), P['foam'], .22 * math.sin(math.pi * u))
    if stones:
        c.new_path(); c.move_to(-80, H + 500); [c.line_to(x, floor + 16 * math.sin(x * .012 + dx * .012) + 8 * math.sin(x * .03 + 2)) for x in range(-80, W + 101, 20)]; c.line_to(W + 100, H + 500); c.close_path(); lgrad(c, 0, floor, 0, H, ((0, fd(P['water'][3], 'A08C7C', .42)), (1, fd(P['water'][4], '3A2E3A', .5)))); c.fill(); ink = mink(P['lit'])
        for i in range(17): x = (i * 83 + dx) % (W + 330) - 165; s_ = 44 + 60 * random.Random(i).random(); oval(c, x, floor + 26 + 13 * (i % 3), s_, s_ * .52); fill_stroke(c, fd(mt(('7C7F9E', '98899A', '6A6C8C')[i % 3], P['lit']), P['water'][3], .34), 8, ink); oval(c, x - s_ * .25, floor + 14 + 13 * (i % 3), s_ * .36, s_ * .12); fillc(c, (1, 1, 1), .14)
    line(c, [(x, wl + 7 * math.sin(x * .017 - t * 6 * v) + 4 * math.sin(x * .041 - t * 9 * v)) for x in range(-80, W + 101, 16)], 12, P['foam'], .95)
def ground28(c, P, y, t=0.0, snow_=1.0, seed=3, x0=-80, x1=W + 80):
    """The bank under his feet: wet ground with old snow and last year's grass."""
    ink = mink(P['lit']); R = random.Random(seed); c.new_path(); c.move_to(x0, H + 80); [c.line_to(x, y + 14 * math.sin(x * .009 + seed) + 6 * math.sin(x * .031)) for x in range(x0, x1 + 21, 20)]; c.line_to(x1, H + 80); c.close_path(); lgrad(c, 0, y, 0, H, ((0, fd(P['bank'], '6A5A50', .30)), (1, P['near']))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(10); c.stroke()
    for i in range(12): v = R.random(); px = R.uniform(x0, x1); a = R.uniform(90, 230) * (.6 + .8 * v); py = y + 46 + (H - y - 60) * v; oval(c, px, py + 7, a, a * .20); fillc(c, P['snow'][1], snow_); oval(c, px, py, a * .97, a * .18); fillc(c, P['snow'][0], snow_)
    for i in range(34): v = R.random(); px = R.uniform(x0, x1); py = y + 24 + (H - y - 40) * v; k = 15 + 26 * v; line(c, [(px - k * .5, py - k), (px, py), (px + k * .4, py - k * 1.15)], 3 + 3 * v, fd('B79A6A', P['near'], .45), .8)

# ---------------- where he sits, and what he sits on ----------------
LOG28 = ((250, 1545), (900, 1118))      # the log: his end, and the end under the canoe
def logg28(c, a, b, w, lit=1.0, seed=2, wet=0.0, cut_=(1, 1)):
    """A long log from a to b, w thick, with bark and a pale cut end."""
    ink = mink(lit); L_ = math.hypot(b[0] - a[0], b[1] - a[1]); c.save(); c.translate(*a); c.rotate(math.atan2(b[1] - a[1], b[0] - a[0])); rr(c, 0, -w / 2, L_, w, w * .30); fill_stroke(c, mt('7A5442', lit), w * .11, ink); c.save(); rr(c, 0, -w / 2, L_, w, w * .30); c.clip(); c.rectangle(0, w * .10, L_, w); fillc(c, ink, .22); R = random.Random(seed)
    for i in range(int(L_ / w * 2.6)): q = R.uniform(0, L_); y = R.uniform(-.36, .36) * w; line(c, [(q, y), (q + R.uniform(.25, .8) * w, y + R.uniform(-.05, .05) * w)], w * .055, ink, .55)
    for q in (.30, .62): oval(c, L_ * q, -w * .08, w * .16, w * .11); fill_stroke(c, mt('5E3E34', lit), w * .05, ink)
    c.restore()
    for k, X in ((0, 0), (1, L_)):
        if cut_[k]: oval(c, X, 0, w * .20, w * .47); fill_stroke(c, mt('EFC98E', lit), w * .10, ink); oval(c, X, 0, w * .10, w * .26); c.set_source_rgba(*mt('B07E4C', lit), .9); c.set_line_width(w * .05); c.stroke()
    c.restore()
def perch28(c, t, P, k=0.0, ledge=True, log=True):
    """The corner of the bank where he sits, and his log. It runs out into the river, under the water and on to where the canoes come by. k: how far his end has gone down."""
    ink = mink(P['lit']); (ax, ay), (bx, by) = LOG28; a, b = (ax, ay + 46 * k), (bx, by - 60 * k)
    if log:
        m = .56; mid = (lerp(a[0], b[0], m), lerp(a[1], b[1], m)); c.push_group(); logg28(c, a, b, 64, P['lit']); g = c.pop_group(); W_ = (mid[0], mid[1])
        c.save(); poly(c, [(-100, -100), (mid[0] - 40, -100), (mid[0] + 34, H), (-100, H)]); c.clip(); c.set_source(g); c.paint(); c.restore(); c.save(); poly(c, [(mid[0] - 40, -100), (W + 100, -100), (W + 100, H), (mid[0] + 34, H)]); c.clip(); c.set_source(g); c.paint_with_alpha(.30); c.restore()
        for i in range(7): u = i / 6 * 2 - 1; oval(c, mid[0] + 8 + u * 30, mid[1] + u * 40, 24, 11); fillc(c, P['foam'], .9)
    if ledge:
        path(c, ('M', -60, 1470), ('C', 60, 1440, 190, 1452, 330, 1490), ('C', 470, 1528, 560, 1600, 640, 1720), ('C', 690, 1800, 720, 1900, 730, H + 60), ('L', -60, H + 60), 'Z'); lgrad(c, 0, 1450, 0, H, ((0, fd(P['bank'], '6A5A50', .35)), (1, P['near']))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(14); c.stroke()
        for x, y, a_, b_ in ((60, 1760, 190, 34), (430, 1850, 170, 30), (520, 1690, 74, 15)): oval(c, x, y + 8, a_, b_); fillc(c, P['snow'][1]); oval(c, x, y, a_ * .97, b_ * .9); fillc(c, P['snow'][0])
        for i in range(9): q = 1530 + 40 * i; x = 590 + (q - 1640) * .42; oval(c, x + 18 * math.sin(i * 2.2 + t * 3), q + 30, 30, 12); fillc(c, P['foam'], .75) if q > 1600 else None
        R = random.Random(4); [line(c, [(x - 12, y - 26), (x, y), (x + 11, y - 30)], 6, fd('B79A6A', P['near'], .35), .9) for x, y in [(R.uniform(20, 520), R.uniform(1600, 1880)) for _ in range(12)]]
def count28(c, n, u, x, y, s=170, col=PAPER): z = 1 + .35 * math.exp(-u * 12); c.save(); c.translate(x, y); c.scale(z, z); text(c, str(n), 0, s * .36, s, col, stroke=s * .13); c.restore()
# ---------------- the tree in the water ----------------
def strainer28(c, t, P, y=1010, x0=-120, x1=985, s=1.0, bag=1.0, ribbon=1.0, foam=1.0, v=1.0, shake_=0.0, rib=.30):
    """A spruce that lies in the river: trunk, bare branches up and down, water that goes through, and his bag that does not."""
    lit = P['lit']; ink = mink(lit); X = lambda u: lerp(x0, x1, u); Y = lambda u: y - 26 * s + 44 * s * u + shake_ * 5 * math.sin(t * 40 + u * 9); R = random.Random(8)
    for i in range(17):      # branches that hang in the river, and the water that they comb
        u = .10 + .86 * i / 16; L_ = s * R.uniform(80, 170) * (1.1 - .5 * u); a = R.uniform(-.25, .35); line(c, [(X(u), Y(u)), (X(u) + a * L_, Y(u) + L_)], s * 15, ink, .55); line(c, [(X(u), Y(u)), (X(u) + a * L_, Y(u) + L_)], s * 7, mt('5E4238', lit), .55)
        for k in range(3): q = (t * 1.5 * v + R.random()) % 1; line(c, [(X(u) + s * 26 * (k - 1), Y(u) + s * (30 + 210 * q)), (X(u) + s * 26 * (k - 1), Y(u) + s * (74 + 230 * q))], s * 8, P['foam'], .75 * (1 - q) * min(1, 6 * q) * foam)
    w = lambda u: s * lerp(78, 20, u); T_ = [(X(i / 12), Y(i / 12) - w(i / 12) / 2) for i in range(13)] + [(X(1 - i / 12), Y(1 - i / 12) + w(1 - i / 12) / 2) for i in range(13)]; poly(c, T_); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('8A6250', lit), s * 10, ink); c.save(); poly(c, T_); c.clip()
    poly(c, [(X(0), Y(0) + s * 6), (X(1), Y(1) + s * 2), (X(1), Y(1) + s * 60), (X(0), Y(0) + s * 80)]); fillc(c, ink, .28); [line(c, [(X(u), Y(u) + d * s), (X(u) + 50 * s, Y(u) + d * s + 2)], s * 5, ink, .5) for u, d in [(R.random(), R.uniform(-24, 20)) for _ in range(26)]]; c.restore()
    for i in range(19):      # and those that stand up
        u = .10 + .88 * i / 18; L_ = s * R.uniform(120, 250) * (1.15 - .72 * u); a = -math.pi / 2 + .62 + R.uniform(-.34, .26); b = (X(u), Y(u) - w(u) * .35); e = (b[0] + math.cos(a) * L_, b[1] + math.sin(a) * L_); line(c, [b, e], s * 17, ink); line(c, [b, e], s * 9, mt('7A5546', lit))
        for k in (.38, .60, .82): m = (lerp(b[0], e[0], k), lerp(b[1], e[1], k)); [(line(c, [m, (m[0] + math.cos(a + sg * .75) * s * 46 * (1.3 - k), m[1] + math.sin(a + sg * .75) * s * 46 * (1.3 - k))], s * 9, ink), line(c, [m, (m[0] + math.cos(a + sg * .75) * s * 42 * (1.3 - k), m[1] + math.sin(a + sg * .75) * s * 42 * (1.3 - k))], s * 4, mt('4E7A5A', lit))) for sg in (-1, 1)]
    for i in range(24): u = i / 23; oval(c, X(u) + 10 * math.sin(t * 4 + i), Y(u) + w(u) * .55 + 5 * math.sin(i * 1.7 + t * 5), s * 34, s * 13); fillc(c, P['foam'], .92 * foam)
    if ribbon: bow(c, X(rib), Y(rib) - s * 34, s * 66, t, .9, clamp(lit + .25), ink)
    if bag: bag28(c, X(.60), Y(.60) + s * 6 + s * 5 * math.sin(t * 6), s * 150, -.35 + .06 * math.sin(t * 5), lit, t)
    return X, Y
# ---------------- yesterday it was snow ----------------
def snowman28(c, x, y, s, k, t, P):
    """A snowman on the bank. k: 0 whole, 1 a puddle with a hat."""
    lit = P['lit']; ink = mink(lit); W1, W2 = fd(P['snow'][0], (1, 1, 1), .35), P['snow'][1]; fs = lambda col: fill_stroke(c, col, s * .030, ink); d = lambda a: a * k
    oval(c, x + s * .10 * k, y + s * .02, s * (.34 + .55 * k), s * (.06 + .05 * k)); fillc(c, '9CC0F2', .85); R = random.Random(3); h1, h2, h3 = s * .56 * (1 - .62 * k), s * .42 * (1 - .60 * k), s * .32 * (1 - .52 * k); w1, w2, w3 = s * (.33 + .14 * k), s * (.25 + .09 * k), s * (.19 + .04 * k); y1 = y - h1 * .5; y2 = y - h1 * .88 - h2 * .42; y3 = y2 - h2 * .42 - h3 * .42; tl = .30 * k
    def blob(cx, cy, a, b):
        P_ = [(cx + a * math.cos(q) * (1 + .05 * k * math.sin(q * 5 + t)), cy + b * math.sin(q) * (1 if math.sin(q) < 0 else 1 + .10 * k * abs(math.sin(q * 3)))) for q in [i * math.pi / 14 for i in range(28)]]; poly(c, P_); c.set_line_join(cairo.LINE_JOIN_ROUND); fs(W1); c.save(); poly(c, P_); c.clip(); oval(c, cx + a * .55, cy + b * .35, a * .8, b * .9); fillc(c, W2, .55); c.restore()
    blob(x, y1, w1, h1 * .55); [line(c, [(x + sg * w2 * .7, y2), (x + sg * (w2 + s * .20), y2 - s * .10 + s * .26 * k), (x + sg * (w2 + s * .30), y2 - s * .20 + s * .44 * k)], s * .035, ink) for sg in (-1, 1)]; blob(x + s * .03 * k, y2, w2, h2 * .55)
    c.save(); c.translate(x + s * .08 * k, y3); c.rotate(tl); blob(0, 0, w3, h3 * .58); [(c.new_path(), c.arc(sg * w3 * .38, -h3 * .08 + s * .03 * k * (sg > 0), s * .024, 0, 2 * math.pi), fillc(c, ink)) for sg in (-1, 1)]
    ny = h3 * .10 + s * .10 * k; poly(c, [(-s * .02, ny - s * .035), (s * .24, ny + s * .02 + s * .05 * k), (-s * .02, ny + s * .035)]); fs(mt('FF8A2E', lit)); c.new_path(); (c.arc(0, h3 * .22, w3 * .42, math.pi * .2, math.pi * .8) if k < .35 else c.arc(0, h3 * .56, w3 * .36, math.pi * 1.2, math.pi * 1.8)); c.set_source_rgb(*ink); c.set_line_width(s * .022); c.stroke()
    rr(c, -w3 * .95, -h3 * .62, w3 * 1.9, s * .05, s * .02); fs(mt('2E3460', lit)); rr(c, -w3 * .62, -h3 * .62 - s * .20, w3 * 1.24, s * .21, s * .03); fs(mt('2E3460', lit)); c.rectangle(-w3 * .60, -h3 * .62 - s * .06, w3 * 1.2, s * .045); fillc(c, mt('E0484F', lit)); c.restore()
    for i in range(int(3 + 9 * k)): v = (t * R.uniform(.9, 1.5) + R.random()) % 1; px = x + R.uniform(-1, 1) * w1; oval(c, px, y - h1 * .5 + h1 * .5 * v * v, s * .012, s * .022); fillc(c, P['foam'], .9)
# ---------------- his dam, and a house without a roof ----------------
def sticks28(c, pts, n, L_, w, lit, seed=1, ang=.5, jit=26):
    R = random.Random(seed)
    for i in range(n): u = R.random() * (len(pts) - 1); j = int(u); f = u - j; x, y = lerp(pts[j][0], pts[j + 1][0], f), lerp(pts[j][1], pts[j + 1][1], f); bstick28(c, x + R.uniform(-jit, jit), y + R.uniform(-jit, jit), L_ * R.uniform(.6, 1.2), w * R.uniform(.7, 1.2), R.uniform(-ang, ang), lit * R.uniform(.86, 1.04), True, i)
def dome28(c, x, y, a, b, lit, seed=3, roof=0.0, door=True):
    """The lodge from outside. a, b: half its width, its height. roof 0: open on top."""
    ink = mink(lit); top = 1.0 if roof else .70; P_ = [(x + a * math.cos(q), y - b * math.sin(q) ** .9) for q in [math.pi * i / 24 for i in range(25)]]; P_ = [(px, max(py, y - b * top)) for px, py in P_]; poly(c, P_ + [(x - a, y + 30), (x + a, y + 30)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('5E4440', lit), 13, ink); R = random.Random(seed); c.save(); c.rectangle(x - a * 1.3, y - b * top - (60 if roof else 6), a * 2.6, b * 1.4 + 80); c.clip()
    for i in range(64): q = math.pi * R.uniform(.03, .97); f = R.uniform(.2, .98); px, py = x + a * f * math.cos(q), y - b * f * math.sin(q); (bstick28(c, px, py, R.uniform(110, 230), R.uniform(17, 28), (q - math.pi / 2) * .8 + R.uniform(-.4, .4), lit * R.uniform(.84, 1.05), True, i) if py > y - b * top - 12 else None)
    c.restore()
    if not roof:      # rafters, and nothing on them
        for i in range(5): u = -1 + 2 * i / 4; bx = x + u * a * .62; line(c, [(bx, y - b * .62), (x + u * a * .16, y - b * 1.06)], 25, ink); line(c, [(bx, y - b * .62), (x + u * a * .16, y - b * 1.06)], 14, mt('B98A5E', lit))
        bstick28(c, x, y - b * 1.05, a * .55, 22, .03, lit)
def umbr28(c, x, y, s, lit, t=0.0):
    ink = mink(lit); line(c, [(x, y), (x + s * .10, y - s * .9)], s * .055, ink); c.save(); c.translate(x + s * .10, y - s * .86); c.rotate(.12 + .03 * math.sin(t * 2)); path(c, ('M', -s * .62, 0), ('C', -s * .55, -s * .62, s * .55, -s * .62, s * .62, 0), ('C', s * .46, -s * .10, s * .32, -s * .10, s * .21, 0), ('C', s * .10, -s * .10, -s * .10, -s * .10, -s * .21, 0), ('C', -s * .32, -s * .10, -s * .46, -s * .10, -s * .62, 0), 'Z'); fill_stroke(c, mt('F2C94A', lit), s * .045, ink); [line(c, [(0, -s * .46), (k * s * .21, 0)], s * .03, ink, .7) for k in (-1, 1)]; c.restore()
def woodsign28(c, x, y, w, words, lit=1.0, rot=0.0, size=70, post=170):
    """A board that he has cut with his teeth."""
    ink = mink(lit); h = size * (1.05 * len(words) + .62); line(c, [(x, y - 20), (x, y + h / 2 + post)], 40, ink); line(c, [(x, y - 20), (x, y + h / 2 + post)], 22, mt('8A5E46', lit)); c.save(); c.translate(x, y); c.rotate(rot); R = random.Random(len(words[0])); E = [(-w / 2 + R.uniform(-9, 9), -h / 2 + h * i / 5) for i in range(6)] + [(w / 2 + R.uniform(-9, 9), h / 2 - h * i / 5) for i in range(6)]; poly(c, E); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('E2B77C', lit), 13, ink); [line(c, [(-w * .42, q), (w * .40, q + 5)], 4, mt('B07E4C', lit), .8) for q in (-h * .30, h * .02, h * .33)]; [text(c, q, 0, (i - (len(words) - 1) / 2) * size * 1.05 + size * .35, size, mt('5A3226', lit)) for i, q in enumerate(words)]; c.restore()
def dam28(c, t, tod='sunset', roof=0.0, him=None, umbrella=True, sign_=True):
    """His place: a pond, a dam of sticks that holds it, a lodge that is not quite finished."""
    P = TOD28[tod]; lit = P['lit']; c.set_source_surface(sky28(tod), -210, -190); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); R = random.Random(5); c.new_path(); c.move_to(-60, 900); [c.line_to(x, 700 - 60 * math.sin(x * .005 + 1) - 20 * math.sin(x * .014)) for x in range(-60, W + 81, 20)]; c.line_to(W + 80, 900); c.close_path(); fillc(c, P['hill'])
    for i in range(34): pine(c, i * 34 - 20, 800, 120 + 100 * R.random(), fd(P['far'], P['tree'], R.random()), i)
    for i in range(9): x = (-40, 60, 150, 930, 1010, 1100, 860, 220, 1150)[i]; spruce28(c, x, 850 + 10 * (i % 3), 420 + 90 * R.random(), fd(P['tree'], P['near'], R.random() * .7), fd(P['snow'][0], P['tree'], .3), i)
    lgrad(c, 0, 800, 0, 1330, ((0, P['water'][0]), (.35, P['water'][1]), (1, P['water'][2]))); c.rectangle(-80, 806, W + 160, 700); c.fill(); [line(c, [(x, y), (x + L_, y)], 5, P['foam'], .5 * abs(math.sin(t * 1.4 + i))) for i, (x, y, L_) in enumerate([(R.uniform(-20, W), R.uniform(830, 1240), R.uniform(50, 170)) for _ in range(26)])]
    dome28(c, 640, 1130, 330, 330, lit, 3, roof, False); [(oval(c, 330 + 26 * i, 1152 + 4 * math.sin(i + t * 3), 24, 9), fillc(c, P['foam'], .7)) for i in range(25)]
    if umbrella and not roof: umbr28(c, 646, 900, 250, lit, t)
    if him: him(c)
    ink = mink(lit); path(c, ('M', -80, 1290), ('C', 200, 1240, 700, 1240, W + 80, 1300), ('L', W + 80, H + 80), ('L', -80, H + 80), 'Z'); fill_stroke(c, mt('4A3638', lit), 14, ink); [sticks28(c, [(-60, 1290 + 92 * j), (300, 1262 + 92 * j), (760, 1262 + 92 * j), (W + 60, 1300 + 92 * j)], 34, 250, 33, lit * (1 - .06 * j), 20 + j, .30, 34) for j in range(8)]
    for k, x in enumerate((210, 560, 905)): [line(c, [(x + 12 * q, 1300), (x + 12 * q + 6 * math.sin(t * 6 + q), H)], 11, P['foam'], .16 + .10 * math.sin(t * 9 + q * 2 + k)) for q in range(-3, 4)]
    if sign_: woodsign28(c, 236, 1085, 300, ('MY', 'RIVER'), lit, -.05, 88)

# ---------------- on land ----------------
def fleece28(c, x, y, r, t=0.0, lit=1.0, hands=None, front=(True, True), bends=(1, -1), k=1.0, **face):
    """Him from the waist up in a big brown coat that is all fluff. x, y: his head. k: how fluffy."""
    ink = mink(lit); A, D, L_ = (mt(q, lit) for q in ('B07A48', '87582F', 'D3A06C')); hands = hands or ((-.95, 3.0), (.95, 3.0)); SH = [(x + s * r * 1.02, y + r * 1.8) for s in (-1, 1)]; H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]; face.setdefault('halo', False)
    def fluff(P, amp=.12, step=.24):      # a line with tufts on it
        Q = []; d = 0
        for (ax, ay), (bx, by) in zip(P, P[1:]):
            L = math.hypot(bx - ax, by - ay); n = max(1, int(L / (r * step))); nx, ny = (by - ay) / max(1, L), -(bx - ax) / max(1, L)
            for i in range(n): u = i / n; Q += [(lerp(ax, bx, u), lerp(ay, by, u)), (lerp(ax, bx, u + .5 / n) + nx * r * amp * k, lerp(ay, by, u + .5 / n) + ny * r * amp * k)]
        return Q + [P[-1]]
    def arm_(i):
        a, h = SH[i], H_[i]; e = joint(*a, *h, r * 1.15, r * 1.1, bends[i]); line(c, [a, e, h], r * .92, ink); line(c, [a, e, h], r * .72, A); R = random.Random(i)
        for _ in range(9): u = R.random(); p_ = (lerp(a[0], e[0], u), lerp(a[1], e[1], u)) if R.random() < .5 else (lerp(e[0], h[0], u), lerp(e[1], h[1], u)); line(c, [(p_[0] - r * .12, p_[1]), (p_[0] - r * .02, p_[1] + r * .13), (p_[0] + r * .10, p_[1])], r * .055, D, .9)
        c.new_path(); c.arc(h[0], h[1], r * .30, 0, 2 * math.pi); fill_stroke(c, mt(EMBER, lit), r * .10, ink)
    for i in (0, 1):
        if H_[i] and not front[i]: arm_(i)
    Pts = fluff([(x - r * 1.25, y + r * 9), (x - r * 1.42, y + r * 3.4), (x - r * 1.32, y + r * 1.9), (x - r * .92, y + r * 1.12), (x, y + r * .98), (x + r * .92, y + r * 1.12), (x + r * 1.32, y + r * 1.9), (x + r * 1.42, y + r * 3.4), (x + r * 1.25, y + r * 9)]); poly(c, Pts); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, A, r * .115, ink); c.save(); poly(c, Pts); c.clip(); oval(c, x + r * 1.2, y + r * 3.6, r * .55, r * 3); fillc(c, D, .45); R = random.Random(6)
    for _ in range(34): a, b = x + R.uniform(-1.2, 1.2) * r, y + R.uniform(1.4, 6.5) * r; line(c, [(a - r * .13, b), (a, b + r * .15), (a + r * .13, b)], r * .06, D if R.random() < .6 else L_, .85)
    c.restore(); line(c, [(x, y + r * 1.4), (x, y + r * 9)], r * .10, ink); [(oval(c, x, y + r * (1.75 + .85 * i), r * .11, r * .16), fill_stroke(c, mt('F2DDB2', lit), r * .06, ink)) for i in range(5)]
    Pc = fluff([(x - r * .98, y + r * 1.32), (x - r * .78, y + r * .80), (x + r * .78, y + r * .80), (x + r * .98, y + r * 1.32)], .12) + [(x + r * .5, y + r * 1.52), (x - r * .5, y + r * 1.52)]; poly(c, Pc); fill_stroke(c, L_, r * .10, ink); head(c, x, y, r, **face)
    for i in (0, 1):
        if H_[i] and front[i]: arm_(i)
def undies28(c, x, y, r, t=0.0, lit=1.0, hands=None, front=(True, True), bends=(1, -1), **face):
    """Him from the waist up in his striped underwear."""
    hands = hands or ((-1.0, 3.1), (1.0, 3.1)); a = ((x - r * .82, y + r * 1.75), (x + r * .82, y + r * 1.75)); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]; ST = mt('F6EFE4', lit); face.setdefault('halo', False)
    def arm_(i):
        e = joint(*a[i], *H_[i], r * 1.15, r * 1.1, bends[i]); P = [a[i], e, H_[i]]; line(c, P, r * .60, mink(lit)); line(c, P, r * .40, ST)
        for A, B in ((P[0], P[1]), (P[1], P[2])):
            n = 4; L = math.hypot(B[0] - A[0], B[1] - A[1]) or 1; d = ((B[1] - A[1]) / L * r * .17, -(B[0] - A[0]) / L * r * .17); [line(c, [(lerp(A[0], B[0], (j + .5) / n) - d[0], lerp(A[1], B[1], (j + .5) / n) - d[1]), (lerp(A[0], B[0], (j + .5) / n) + d[0], lerp(A[1], B[1], (j + .5) / n) + d[1])], r * .12, mt('E23A44', lit), .95) for j in range(n)]
        c.new_path(); c.arc(*P[2], r * .26, 0, 2 * math.pi); fill_stroke(c, mt(MOON, lit), r * .10, mink(lit))
    for i in (0, 1):
        if H_[i] and not front[i]: arm_(i)
    c.push_group(); longjohns(c, x, y, r); c.pop_group_to_source(); c.paint(); wash_ = 1 - lit
    if wash_ > .02: c.push_group(); longjohns(c, x, y, r); g = c.pop_group(); c.set_source_rgba(.05, .05, .20, .62 * wash_); c.mask(g)
    head(c, x, y, r, **face)
    for i in (0, 1):
        if H_[i] and front[i]: arm_(i)
def jacket28(c, x, y, s, t, lit=1.0, squeeze=0.0, drip=1.0, vest=False):
    """His wet jacket, held up by its shoulders. x, y: the middle of its collar; s: its length."""
    ink = mink(lit); J = mt(TEAL, lit); q = 1 - .45 * squeeze; c.save(); c.translate(x, y); c.rotate(.03 * math.sin(t * 2)); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k in (-1, 1): line(c, [(k * .24 * q, .10), (k * .44 * q, .62)], .20, ink); line(c, [(k * .24 * q, .10), (k * .44 * q, .62)], .135, mix(J, ink, .22))
    path(c, ('M', -.29 * q, .02), ('C', -.36 * q, .30, -.36 * q, .62, -.32 * q, .90), ('C', -.15, .96, .15, .96, .32 * q, .90), ('C', .36 * q, .62, .36 * q, .30, .29 * q, .02), ('C', .15, .10, -.15, .10, -.29 * q, .02), 'Z'); fill_stroke(c, J, .034, ink); [line(c, [(k * .16 * q, .08), (k * .18 * q, .92)], .085, ink) or line(c, [(k * .16 * q, .08), (k * .18 * q, .92)], .045, mt(SUN, lit)) for k in (-1, 1)]; c.restore()
    if drip > .02:
        R = random.Random(5)
        for i in range(int(9 * drip)): v = (t * R.uniform(.8, 1.3) + R.random()) % 1; px = x + R.uniform(-.34, .34) * s; py = y + s * .94 + 260 * v * v; oval(c, px, py, 8, 13); fill_stroke(c, rgb('BFE9FA'), 5, ink)
def bark28(c, x, y, w, rows, t=0.0, lit=1.0, rot=0.0, title=None, size=74):
    """A sheet of birch bark that he writes on. rows: (words, mark or None, how far it is there 0..1); mark: 'x', 'v' or None."""
    ink = mink(lit); n = len(rows); h = size * (1.42 * n + (1.75 if title else .5)) + 40; c.save(); c.translate(x, y); c.rotate(rot); R = random.Random(2); E = [(-w / 2 + R.uniform(-8, 8), -h / 2 + h * i / 7) for i in range(8)] + [(w / 2 + R.uniform(-8, 8), h / 2 - h * i / 7) for i in range(8)]; poly(c, E); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('F3E9DC', lit), 14, ink); [line(c, [(a, b), (a + L_, b)], 6, mt('5C4A48', lit), .45) for a, b, L_ in [(R.uniform(-w * .46, w * .36), R.uniform(-h * .46, h * .46), R.uniform(18, 62)) for _ in range(16)]]; yy = -h / 2 + size * (.95 if title else 1.0) + 20
    if title: text(c, title, 0, yy + size * .12, size * 1.06, mt('C23A40', lit)); line(c, [(-w * .38, yy + size * .42), (w * .38, yy + size * .40)], 7, ink, .8); yy += size * 1.50
    for i, (wd, mark, k) in enumerate(rows):
        if k > .02: c.save(); c.translate(-w * .40, yy + size * 1.42 * i); c.scale(1, 1); c.push_group(); text(c, wd, 0, size * .10, size, ink, align='l'); c.pop_group_to_source(); c.paint_with_alpha(clamp(k * 1.6)); c.restore()
        if mark and k > .5: (cross_ if mark == 'x' else tick_)(c, w * .34, yy + size * 1.42 * i - size * .25, size * (.40 if mark == 'x' else .46), (k - .5) * .8)
    c.restore(); return h
def boughs28(c, x, y, w, h, lit, seed=1, n=26):
    """A thick bed of fir branches."""
    R = random.Random(seed); ink = mink(lit); oval(c, x, y, w * .52, h * .8); fillc(c, mt('1E4A3E', lit))
    for i in range(n): a, b = x + R.uniform(-.5, .5) * w, y + R.uniform(-.45, .35) * h; q = R.uniform(-.35, .35) + (math.pi if R.random() < .5 else 0); L_ = w * R.uniform(.16, .28); e = (a + math.cos(q) * L_, b + math.sin(q) * L_ * .6); line(c, [(a, b), e], 7, ink); [line(c, [(lerp(a, e[0], u), lerp(b, e[1], u)), (lerp(a, e[0], u) + math.cos(q + sg * 1.0) * L_ * .30, lerp(b, e[1], u) + math.sin(q + sg * 1.0) * L_ * .30)], 9, mt(('2F7A5C', '3C9068', '256650')[i % 3], lit)) for u in (.15, .35, .55, .75, .95) for sg in (-1, 1)]
def leanto28(c, t, P, x=560, y=1230, s=1.0, him=None, wind=0.0, dry_=True, bed=1.0):
    """A tarp between two birches, open to us: his lodge. him(c): drawn inside, on the bed."""
    lit = P['lit']; ink = mink(lit); T_ = ((x - 330 * s, y - 520 * s), (x + 330 * s, y - 520 * s)); b = 10 * math.sin(t * 7) * wind; path(c, ('M', x - 300 * s, y - 455 * s), ('L', x + 300 * s, y - 455 * s), ('L', x + 400 * s, y + 24 * s), ('L', x - 400 * s, y + 24 * s), 'Z'); lgrad(c, 0, y - 455 * s, 0, y, ((0, fd('123A48', ink, .35)), (1, fd('1E5A60', ink, .25)))); c.fill()
    if bed > .02: boughs28(c, x, y - 4 * s, 640 * s, 120 * s, clamp(lit + .10), 2, 34)
    if him: him(c)
    for k in (-1, 1): birch28(c, x + k * 345 * s, y + 40 * s, 1050 * s, P, -.02 * k, 5 + k)
    line(c, [(x - 345 * s, y - 455 * s), (x + 345 * s, y - 455 * s)], 13 * s, ink); path(c, ('M', x - 318 * s, y - 470 * s), ('C', x - 100 * s, y - 452 * s + b, x + 100 * s, y - 452 * s - b, x + 318 * s, y - 470 * s), ('L', x + 292 * s, y - 330 * s + b), ('C', x + 120 * s, y - 306 * s - b, x - 120 * s, y - 306 * s + b, x - 292 * s, y - 330 * s - b), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('2F9AA0', lit), 13 * s, ink)
    for k in (-1, 1): path(c, ('M', x + k * 318 * s, y - 470 * s), ('L', x + k * 292 * s, y - 330 * s), ('C', x + k * 300 * s, y - 200 * s, x + k * (330 - b * .6) * s, y - 100 * s, x + k * 420 * s, y + 30 * s), ('L', x + k * 470 * s, y + 20 * s), 'Z'); fill_stroke(c, mt('24808A', lit), 13 * s, ink); line(c, [(x + k * 462 * s, y + 16 * s), (x + k * 540 * s, y + 62 * s)], 7 * s, ink)
def bird28(c, x, y, s, t=0.0, lit=1.0, face=1, col='4E8FD0', blink=0.0, look=0.0):
    ink = mink(lit); c.save(); c.translate(x, y); c.scale(s * face, s); c.set_line_join(cairo.LINE_JOIN_ROUND); [line(c, [(a, 0), (a, .16)], .045, ink) for a in (-.05, .09)]; poly(c, [(-.30, -.30), (-.72, -.42), (-.66, -.22)]); fill_stroke(c, mt(col, lit), .055, ink); path(c, ('M', -.42, -.30), ('C', -.34, .06, .24, .10, .34, -.26), ('C', .40, -.46, .30, -.72, .06, -.72), ('C', -.14, -.72, -.18, -.52, -.42, -.30), 'Z'); fill_stroke(c, mt(col, lit), .065, ink); path(c, ('M', .33, -.30), ('C', .24, .04, -.05, .04, -.12, -.02), ('C', .0, -.20, .16, -.30, .33, -.30), 'Z'); fillc(c, mt('F4A15A', lit)); poly(c, [(.27, -.56), (.52, -.48), (.27, -.42)]); fill_stroke(c, mt('F2B63C', lit), .045, ink); (line(c, [(.08, -.52), (.18, -.52)], .05, ink) if blink > .5 else (c.new_path(), c.arc(.13 + .03 * look, -.53, .052, 0, 2 * math.pi), fillc(c, ink))); c.restore()
# ---------------- 3 AM ----------------
def slap28(c, t, k, P, x=560, wl=1050, s=720):
    """The tail comes down on the water. k: seconds from the hit (negative: on its way)."""
    lit = P['lit']; up = ease(clamp(-k / .34)); rot = math.pi + .10 + 1.15 * up; r_ = s * .34
    c.save(); c.rectangle(-60, -60, W + 120, wl + 70); c.clip(); btail28(c, x + s * .62, wl + 6, s, rot, clamp(lit + .16), .25 * up); oval(c, x + s * .74, wl + 40, r_ * 1.0, r_ * .72); fill_stroke(c, mt(BV, lit), 16, mink(lit)); c.restore()
    if k > 0: splash(c, x, wl + 14, k, 1.55, 6, 9, dur=.95, wide=1.25); ripples(c, x + 60, wl + 26, t, 460, 3, .16, .8 * (1 - ramp(k, .6, 1.4)), .8, P['foam'])
# ---------------- the lodge from inside, with a new roof ----------------
def lodge28(c, t, door=0.0, him=None):
    """Cut open: a round room of sticks and mud, warm light, and TIPSY on top of it."""
    P = TOD28['dawn']; c.set_source_surface(sky28('dawn'), -210, -260); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); R = random.Random(4); ink = INK
    for i in range(20): pine(c, i * 60 - 30, 760, 150 + 90 * R.random(), fd(P['far'], P['tree'], R.random()), i)
    lgrad(c, 0, 740, 0, 1500, ((0, P['water'][0]), (.4, P['water'][1]), (1, P['water'][3]))); c.rectangle(-60, 742, W + 120, H); c.fill(); [line(c, [(x, y), (x + L_, y)], 6, P['foam'], .6 * abs(math.sin(t * 1.4 + i))) for i, (x, y, L_) in enumerate([(R.uniform(-20, W), R.uniform(770, 1000), R.uniform(50, 170)) for _ in range(18)])]
    path(c, ('M', -40, 1330), ('C', 20, 1000, 190, 760, 330, 690), ('L', 750, 690), ('C', 890, 760, 1060, 1000, 1120, 1330), ('L', 1120, H + 60), ('L', -40, H + 60), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('5E4440'), 16)
    for i in range(80): sd = -1 if i % 2 else 1; u = R.random(); x0 = 540 + sd * lerp(300, 560, u ** .8); y0 = lerp(720, 1330, u) + R.uniform(-10, 90); bstick28(c, x0, y0, R.uniform(120, 210), R.uniform(20, 30), sd * (.95 - .55 * u) + R.uniform(-.3, .3), R.uniform(.82, 1.0), True, i)
    sticks28(c, [(-40, 1560), (300, 1580), (780, 1580), (1120, 1560)], 60, 210, 30, .86, 9, .4, 70); sticks28(c, [(-40, 1760), (540, 1770), (1120, 1760)], 70, 220, 32, .72, 19, .4, 90)
    path(c, ('M', 128, 1470), ('C', 118, 1120, 250, 830, 400, 760), ('L', 680, 760), ('C', 830, 830, 962, 1120, 952, 1470), 'Z'); c.save(); c.clip_preserve(); lgrad(c, 0, 760, 0, 1470, ((0, '7A4630'), (.6, 'A8643A'), (1, '6A3C30'))); c.paint(); glow(c, 540, 1010, 560, rgb('FFC45A'), .85); [line(c, [(120, 900 + 90 * i), (960, 900 + 90 * i + 14)], 7, ink, .16) for i in range(7)]; c.restore(); path(c, ('M', 128, 1470), ('C', 118, 1120, 250, 830, 400, 760), ('L', 680, 760), ('C', 830, 830, 962, 1120, 952, 1470), 'Z'); c.set_source_rgb(*ink); c.set_line_width(16); c.stroke()
    c.save(); c.translate(540, 1010); sw = .05 * math.sin(t * 1.6); c.rotate(sw); line(c, [(0, -250), (0, -84)], 8, ink); rr(c, -46, -84, 92, 118, 26); c.set_source_rgba(1, .90, .55, .45); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(10); c.stroke(); rr(c, -38, -104, 76, 26, 8); fill_stroke(c, rgb('8A5E46'), 9); [glow(c, 26 * math.sin(t * 2.1 + i * 2), -22 + 34 * math.cos(t * 1.7 + i * 1.7), 34, rgb('F6FF9A'), .95) for i in range(5)]; c.restore()      # a jar with fireflies
    if him: him(c)
    path(c, ('M', 88, 1470), ('C', 260, 1446, 820, 1446, 992, 1470), ('L', 992, 1540), ('L', 88, 1540), 'Z'); fill_stroke(c, rgb('5A3A34'), 14)
    canoe28(c, 540, 640, 900, .01 * math.sin(t * 3), 1.0, flip=-1)
def aluminum28(c, x, y, s, t, him=None, her=True, lit=1.0, note=0.0, wave=0.0, talk=0.0, rot=0.0, wl=None):
    """The second canoe, silver, from the front, with somebody in it who has come to look."""
    def crew(c):
        if her: ranger28(c, 0, -.70, .175, t, lit, wave, note, talk)
        if him: him(c)
    canoefront28(c, x, y, s, rot, lit, 'B9C6D8', crew, stripe='F6FAFF', wl=wl)
def ranger28(c, x, y, r, t=0.0, lit=1.0, wave=0.0, note=0.0, talk=0.0, look=(.2, .2), mood='happy'):
    """Somebody who has come to look for him. x, y: her head."""
    ink = mink(lit); q = lambda v: mt(v, lit); hw = (x + r * 1.9, y - r * (.2 + .9 * wave) + r * .25 * math.sin(t * 11) * wave); sh = [(x + k * r * 1.02, y + r * 1.95) for k in (-1, 1)]
    path(c, ('M', x - r * 1.30, y + r * 6), ('C', x - r * 1.36, y + r * 1.9, x - r * 1.05, y + r * 1.25, x, y + r * 1.10), ('C', x + r * 1.05, y + r * 1.25, x + r * 1.36, y + r * 1.9, x + r * 1.30, y + r * 6), 'Z'); fill_stroke(c, q('5E7F5A'), r * .12, ink)
    for k in (-1, 1): path(c, ('M', x + k * r * .14, y + r * 6), ('L', x + k * r * .14, y + r * 1.7), ('L', x + k * r * .55, y + r * 1.22), ('C', x + k * r * 1.02, y + r * 1.4, x + k * r * 1.10, y + r * 1.9, x + k * r * 1.10, y + r * 6), 'Z'); fill_stroke(c, q('F07A3A'), r * .11, ink)
    c.new_path(); c.save(); c.translate(x, y + r * .02); c.scale(1, 1.02); c.restore(); path(c, ('M', x - r * 1.02, y - r * .1), ('C', x - r * 1.35, y + r * .7, x - r * 1.2, y + r * 1.7, x - r * .80, y + r * 2.0), ('L', x - r * .45, y + r * .9), 'Z'); fill_stroke(c, q('7A3E2A'), r * .11, ink); face26(c, x, y, r, 14, mood=mood, look=look, lit=lit, talk=talk, hat=True)
    path(c, ('M', x - r * 1.0, y - r * .02), ('C', x - r * 1.02, y - r * .5, x - r * .6, y - r * .62, x, y - r * .62), ('C', x + r * .6, y - r * .62, x + r * 1.02, y - r * .5, x + r * 1.0, y - r * .02), ('C', x + r * .9, y - r * .36, x + r * .5, y - r * .44, x, y - r * .44), ('C', x - r * .5, y - r * .44, x - r * .9, y - r * .36, x - r * 1.0, y - r * .02), 'Z'); fillc(c, q('7A3E2A'))
    path(c, ('M', x - r * .80, y - r * .46), ('C', x - r * .92, y - r * 1.5, x - r * .5, y - r * 1.62, x, y - r * 1.42), ('C', x + r * .5, y - r * 1.62, x + r * .92, y - r * 1.5, x + r * .80, y - r * .46), 'Z'); fill_stroke(c, q('8C7A50'), r * .12, ink); line(c, [(x - r * .78, y - r * .62), (x + r * .78, y - r * .62)], r * .18, q('4A3A2C')); oval(c, x, y - r * .46, r * 1.55, r * .25); fill_stroke(c, q('9A8858'), r * .12, ink)
    a = sh[1]; e = joint(*a, *hw, r * 1.2, r * 1.15, -1); line(c, [a, e, hw], r * .62, ink); line(c, [a, e, hw], r * .42, q('5E7F5A')); c.new_path(); c.arc(*hw, r * .27, 0, 2 * math.pi); fill_stroke(c, q('B9774F'), r * .10, ink)
