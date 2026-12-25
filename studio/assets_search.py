"""Set pieces for Night 18: an avalanche that rolls towards us, a mountain with the scar it left (dusk, night, late, dawn), blocks of snow to dig in, a search party in helmets and goggles, their boss with a frozen moustache,
him in the same helmet, a rescue dog who knows, beacons that can send or search, a photo of somebody with a golden face, the same people from straight above."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink, snowtree, snowpuff
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake

# ---------------- the mountain ----------------
P18 = {
 'dusk':  dict(sky=('14154A', '4B2F86', 'B8558F', 'FFA27C'), far=('6E4C96', 'F0A79E', '51387A'), mtn=('B79AD6', '6C58A8'), dark='4E3F88', path=('F6E3F4', 'B9A2DA'), wall='6F5CB0', tree=('4A3878', '2B2154'), cap='E6CFEE', g=('D9C3EA', '9A84CC', '4C3F88'), bl=('FBEFFA', 'B9A4DE', '7F6CBC'), star=.45, lit=.86),
 'night': dict(sky=('050A24', '0E1B4C', '20407F', '4A6EB0'), far=('31498A', '9FB6EE', '22366E'), mtn=('8FA4E0', '40549C'), dark='2C3C80', path=('D8E4FF', '8397DA'), wall='4A5CA8', tree=('22346E', '121D48'), cap='B9C8F4', g=('B9C8F6', '6478C4', '25316E'), bl=('E8F0FF', '93A6E4', '5668B4'), star=1.0, lit=.74),
 'late':  dict(sky=('03091C', '06213E', '0F4656', '2C8078'), far=('24566A', '8ED6C8', '163E50'), mtn=('6FB0B8', '2A5C70'), dark='1D4558', path=('CDEFEA', '6BA6B2'), wall='33707E', tree=('174452', '0A2530'), cap='A4D6D2', g=('A6D6D4', '4A8694', '15394A'), bl=('E0F8F2', '7FBCC2', '427C8A'), star=1.0, lit=.70),
 'dawn':  dict(sky=('4F63BE', 'C87BB4', 'FF9F7A', 'FFE9AE'), far=('B982AC', 'FFE0C0', '9A6A9E'), mtn=('F3C9C6', 'A98AC4'), dark='9478B8', path=('FFF6E8', 'E9C4D6'), wall='B08CC2', tree=('80548C', '5A3C70'), cap='FFF3E8', g=('FFF1E0', 'E6C2DA', 'A588C6'), bl=('FFFDF6', 'F0CFDC', 'BE9CCB'), star=0.0, lit=1.0),
}
_s18 = {}
RIDGE = [(-20, 700), (90, 640), (170, 668), (300, 560), (380, 590), (470, 500), (560, 528), (690, 395), (760, 420), (850, 318), (930, 372), (1010, 352), (1120, 470), (1210, 440), (1330, 560), (1420, 540), (1520, 640)]
def block18(c, x, y, s, seed=0, tod='night', lw=None, rot=0.0):
    """One block of old avalanche snow. x, y: the middle of its foot; s: its width."""
    P = P18[tod]; R = random.Random(seed * 7 + 3); n = 8; A = []
    for i in range(n): a = math.pi * 2 * i / n + R.uniform(-.22, .22) + .4; r = R.uniform(.42, .56); A.append((math.cos(a) * r, math.sin(a) * r * .74))
    c.save(); c.translate(x, y - s * .30); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); poly(c, A); fillc(c, P['bl'][2]); c.save(); poly(c, A); c.clip()
    top = min(A, key=lambda p: p[1]); mid = (R.uniform(-.10, .12), R.uniform(-.06, .06)); L_ = min(A, key=lambda p: p[0]); Q = max(A, key=lambda p: p[0])
    poly(c, [(L_[0] - .1, L_[1]), mid, (Q[0] + .1, Q[1]), (Q[0] + .1, -1), (L_[0] - .1, -1)]); fillc(c, P['bl'][0]); poly(c, [(L_[0] - .1, L_[1]), mid, (mid[0] + R.uniform(-.06, .08), 1), (-1, 1)]); fillc(c, P['bl'][1]); c.restore()
    poly(c, A); c.set_source_rgb(*mix(rgb(P['bl'][2]), INK, .62)); c.set_line_width((lw or max(5, s * .055)) / s); c.stroke(); c.restore()
def slope18(tod='night', w=1500, h=2300, seed=18):
    """Three layers: the sky, the mountain with the scar, and the field of blocks at its foot. Blit at (-210, -190): then the foot of the mountain is at y = 960."""
    if tod in _s18: return _s18[tod]
    P = P18[tod]; R = random.Random(seed); hz = 1150; sky, c = surface(w, h); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, 960, w, h)
    for _ in range(int(230 * P['star'])): c.new_path(); c.arc(R.uniform(0, w), R.uniform(0, 760), R.uniform(1.0, 3.1), 0, 2 * math.pi); fillc(c, (1, 1, .97), R.uniform(.25, 1))
    for _ in range(int(9 * P['star'])): x, y, r = R.uniform(0, w), R.uniform(60, 420), R.uniform(7, 13); glow(c, x, y, r * 2.4, (.85, .92, 1), .5); line(c, [(x - r, y), (x + r, y)], 2, (1, 1, 1), .9); line(c, [(x, y - r), (x, y + r)], 2, (1, 1, 1), .9)
    A, S, D = P['far']
    for x, y, q in ((120, 610, 330), (430, 660, 260), (1130, 600, 300), (1420, 570, 320), (760, 640, 280)):      # the range behind
        poly(c, [(x, y), (x + q, 1000), (x - q, 1000)]); fillc(c, A); poly(c, [(x, y), (x + q, 1000), (x + q * .1, 1000), (x + q * .16, y + 160), (x - q * .02, y + 90)]); fillc(c, D, .8); poly(c, [(x, y), (x + q * .17, y + 68), (x + q * .06, y + 52), (x - q * .04, y + 92), (x - q * .10, y + 58), (x - q * .22, y + 84)]); fillc(c, S, .85)
    s, c = surface(w, h, True); poly(c, RIDGE + [(w + 20, hz + 60), (-20, hz + 60)]); lgrad(c, 0, 330, 0, hz, ((0, P['mtn'][0], 1), (1, P['mtn'][1], 1))); c.fill(); c.save(); poly(c, RIDGE + [(w + 20, hz + 60), (-20, hz + 60)]); c.clip()
    for (x, y), (x2, y2) in zip(RIDGE[1::2], RIDGE[2::2]): poly(c, [(x, y - 6), (x2 + 10, y2), (x2 + 130, hz + 70), (x + 40, hz + 70), (x + 34, y + 190), (x - 16, y + 120)]); fillc(c, P['dark'], .34)      # the sides that face away
    for i in range(46): x = R.uniform(0, w); y = R.uniform(560, 1080); L_ = R.uniform(40, 160); line(c, [(x, y), (x + L_ * .35, y + L_)], R.uniform(3, 8), rgb(P['mtn'][0]) if i % 3 else rgb(P['cap']), .25)
    # the scar: it broke off under the summit and ran all the way down
    L_ = [(640, 560), (600, 640), (610, 720), (540, 830), (520, 930), (430, 1040), (330, hz + 70)]; Q = [(1300, hz + 70), (1190, 1040), (1130, 930), (1050, 830), (1030, 720), (985, 640), (960, 540)]; crown = [(960, 540), (905, 562), (860, 536), (800, 570), (748, 548), (700, 578), (640, 560)]; F = L_ + Q + crown
    poly(c, F); lgrad(c, 0, 540, 0, hz, ((0, P['path'][1], 1), (.35, P['path'][0], 1), (1, P['path'][0], 1))); c.fill(); c.save(); poly(c, F); c.clip()
    for i in range(60): v = R.random(); y = 590 + 560 * v; hw = 150 + 330 * v; x = 800 + R.uniform(-hw, hw) * .95; ln = 40 + 90 * v; line(c, [(x, y), (x + (x - 800) * .16 * ln / 60, y + ln)], 3 + 5 * v, rgb(P['path'][1]), .55)
    for i in range(26): v = .55 + .45 * R.random(); y = 590 + 560 * v; x = 800 + R.uniform(-1, 1) * (150 + 330 * v) * .9; block18(c, x, y, 14 + 40 * (v - .5), i, tod, 3)
    c.restore(); poly(c, crown + [(x, y + 26) for x, y in crown[::-1]]); fillc(c, P['wall']); line(c, crown, 6, rgb(P['cap'])); line(c, [(x, y + 26) for x, y in crown], 5, mix(rgb(P['wall']), INK, .35), .8); c.restore()
    for i in range(74):      # the wood on both sides of it. Nothing stands in the way of an avalanche
        v = R.random() ** .8; y = 700 + 440 * v; hw = 190 + 400 * v; sd = -1 if i % 2 else 1; x = 800 + sd * (hw + 30 + R.uniform(0, 640)); snowtree(c, x, y, (70 + 170 * v) * R.uniform(.85, 1.15), mix(rgb(P['tree'][0]), rgb(P['mtn'][1]), .35 * (1 - v)), mix(rgb(P['cap']), rgb(P['mtn'][0]), .3), i)
    f, c = surface(w, h, True); c.new_path(); c.move_to(-10, h + 10); [c.line_to(x, hz - 8 + 12 * math.sin(x / 150 + 1) + 7 * math.sin(x / 57)) for x in range(-10, w + 31, 16)]; c.line_to(w + 20, h + 10); c.close_path(); lgrad(c, 0, hz - 20, 0, h, ((0, P['g'][0], 1), (.34, P['g'][1], 1), (1, P['g'][2], 1))); c.fill()
    for i in range(150):      # far blocks are small, near ones are big
        v = (i + .5) / 150; y = hz + 16 + 560 * v ** 1.6; x = R.uniform(-40, w + 40); q = 20 + 120 * v ** 1.5; block18(c, x, y, q * R.uniform(.6, 1.15), i + 50, tod, 3 + 5 * v)
    for i in range(26): v = R.random(); y = hz + 640 + 460 * v; x = R.uniform(-60, w); L_ = R.uniform(120, 380); c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - 16, x + L_ * .7, y - 12, x + L_, y + 6); c.set_source_rgba(1, 1, 1, .13); c.set_line_width(9 + 8 * v); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    _s18[tod] = (sky, s, f); return _s18[tod]
def mount18(c, tod='night', t=0.0, dx=-210, dy=-190, sun=None, tod2=None, k=0.0, layers=(0, 1, 2), par=(1, 1, 1)):
    """The place, painted past its own edges. sun: (x, y, r, k), it stands behind the mountain. tod2, k: fades into another light."""
    for i in layers:
        for q, a in ((tod, 1.0), (tod2, k)):
            if q and a > .003: c.set_source_surface(slope18(q)[i], dx * par[i], dy); p = c.get_source(); p.set_extend(cairo.EXTEND_PAD); c.paint() if a > .997 else c.paint_with_alpha(a)
        if i == 0 and sun: x, y, r, sk = sun; rays(c, x, y, t * .5, .26 * sk, 18); sun_(c, x, y, r, t, sk)
def pile18(c, y, tod='night', seed=1, n=9, s=(120, 230), x0=-80, x1=1160, amp=1.0, fill=True, wob=0.0):
    """A row of big blocks near the camera, with snow below it. For standing in and for digging."""
    P = P18[tod]; R = random.Random(seed); Q = [(x, y + amp * (18 * math.sin(x / 170 + seed) + 9 * math.sin(x / 61 + seed * 2))) for x in range(int(x0) - 40, int(x1) + 60, 16)]
    B = [(lerp(x0, x1, (i + R.uniform(.2, .8)) / n), R.uniform(-14, 22), R.uniform(*s), seed * 31 + i) for i in range(n)]
    for x, dy, q, sd in B: block18(c, x, y + dy + q * .16, q, sd, tod, rot=wob * math.sin(sd))
    if fill: poly(c, Q + [(x1 + 60, y + 1200), (x0 - 40, y + 1200)]); lgrad(c, 0, y - 20, 0, y + 620, ((0, mix(rgb(P['g'][0]), (1, 1, 1), .18), 1), (.3, P['g'][0], 1), (1, P['g'][1], 1))); c.fill_preserve(); c.set_source_rgb(*mix(rgb(P['bl'][2]), INK, .62)); c.set_line_width(9); c.stroke()

# ---------------- the avalanche ----------------
def lobes18(c, L_, lw, hi, lo, a=1.0, ink=None, base=None):
    """A row of cloud: every ball first in ink and a little bigger, then in snow, so only the outside has a line. L_: (x, y, r, light). base: solid down to this height."""
    if lw: c.new_path(); [(c.new_sub_path(), c.arc(x, y, r + lw, 0, 2 * math.pi)) for x, y, r, _ in L_]; c.set_source_rgba(*(ink or INK), a); c.fill()
    if base is not None: P = sorted((x, y) for x, y, _, _ in L_); poly(c, [(P[0][0] - 60, base)] + P + [(P[-1][0] + 60, base)]); fillc(c, mix(rgb(lo), rgb(hi), clamp(L_[0][3] - .2)), a)
    for x, y, r, q in L_:
        top, bot = mix(rgb(lo), rgb(hi), clamp(q + .30)), mix(rgb(lo), rgb(hi), clamp(q - .22)); g = cairo.RadialGradient(x - r * .22, y - r * .55, r * .55, x - r * .06, y - r * .25, r * 1.34); g.add_color_stop_rgba(0, *top, a); g.add_color_stop_rgba(.38, *mix(top, bot, .18), a); g.add_color_stop_rgba(1, *bot, a); c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
def wave18(c, t, y=1300, tall=900, wide=1560, x=540, R0=150, nl=6, per=11, seed=5, hi='FFFFFF', lo='7C8CD6', lw=9, speed=.55, arch=.50, a=1.0, foot=True):
    """A wall of snow that comes straight at us: rows of cloud, born at the foot, that swell and climb over each other. y: its foot, tall: its crest."""
    rows = []
    for j in range(nl):
        v = t * speed + j / nl; p = v % 1; R = random.Random(seed * 100 + j * 13 + int(v) * 7); L_ = []; z0 = min(1, p * 7 + .15)
        for i in range(per): u = (i + .5 + R.uniform(-.28, .28)) / per; z = R.uniform(.72, 1.30); prof = 1 - arch * abs(2 * u - 1) ** 2.2; ph = t * 4.2 + i * 1.7 + j; L_.append((x + (u - .5) * wide * (.88 + .26 * p) + 13 * math.sin(ph), y - tall * prof * p ** .80 + R.uniform(-50, 40) * p + 11 * math.cos(ph) + 40 * (1 - z0), R0 * z * (.50 + .72 * p ** .8) * z0, .06 + .90 * p))
        rows.append((p, L_))
    for p, L_ in sorted(rows, reverse=True):
        lobes18(c, L_, lw, hi, lo, a, mix(rgb(lo), INK, .60), y)
        for bx, by, r, q in L_[1::3]: c.new_path(); c.arc(bx + r * .10, by + r * .12, r * .46, math.pi * .15, math.pi * 1.05); c.set_source_rgba(*mix(rgb(lo), INK, .25), .30 * a); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if foot: R = random.Random(seed + 77); lobes18(c, [(x + (i - 9.5) * wide * 1.1 / 19 + 10 * math.sin(t * 7 + i), y + 14 * math.sin(t * 9 + i * 2.1), R0 * R.uniform(.34, .60), R.uniform(.55, .95)) for i in range(20)], lw, hi, lo, a, mix(rgb(lo), INK, .60))      # spray along the ground
def tumble18(c, t, x0, x1, y, n=9, s=90, seed=3, tod='dusk', v=1.0, hop=120):
    """Blocks that bounce along in front of it."""
    R = random.Random(seed)
    for i in range(n): ph = R.random(); u = (t * v * R.uniform(.8, 1.2) + ph) % 1; xx = lerp(x0, x1, (i + .5) / n) + 40 * math.sin(i * 7); block18(c, xx, y - hop * abs(math.sin(u * math.pi * 2)) * R.uniform(.5, 1.2), s * R.uniform(.5, 1.2), seed * 11 + i, tod, rot=t * R.uniform(3, 7) * (1 if i % 2 else -1))
def flying18(c, t, seed, x, y, s, tod='dusk'):
    """A fir that has been taken along."""
    P = P18[tod]; c.save(); c.translate(x, y); c.rotate(t * 3.4 + seed); snowtree(c, 0, s * .5, s, rgb(P['tree'][0]), rgb(P['cap']), seed); c.restore()

# ---------------- helmets, goggles, vests ----------------
HELM18, NEON, NEON_D = 'E8413F', 'D9F04A', 'A6C22E'
def helm18(c, r, lw, col=HELM18, lit=1.0, lamp=1.0, name=None):
    """A climbing helmet with a lamp on it, drawn about the head at 0,0."""
    q = lambda v: mt(v, lit); ink = mink(lit); H_ = [('M', -r * 1.13, -r * .30), ('C', -r * 1.20, -r * 1.10, -r * .70, -r * 1.56, 0, -r * 1.56), ('C', r * .70, -r * 1.56, r * 1.20, -r * 1.10, r * 1.13, -r * .30), ('C', r * .60, -r * .52, -r * .60, -r * .52, -r * 1.13, -r * .30), 'Z']; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    path(c, *H_); fill_stroke(c, q(col), lw, ink); c.save(); path(c, *H_); c.clip(); path(c, ('M', -r * 1.2, -r * .62), ('C', -r * .6, -r * .84, r * .6, -r * .84, r * 1.2, -r * .62), ('L', r * 1.2, 0), ('L', -r * 1.2, 0), 'Z'); fillc(c, mix(q(col), ink, .24)); oval(c, -r * .50, -r * 1.20, r * .30, r * .14, -.5); fillc(c, (1, 1, 1), .42 * lit)
    for k in (-1, 0, 1): rr(c, k * r * .42 - r * .09, -r * 1.42 + abs(k) * r * .10, r * .18, r * .34, r * .08); fillc(c, mix(q(col), ink, .62))
    c.restore(); path(c, *H_); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    if name: text(c, name, -r * .62, -r * .56, r * .20, q(PAPER))
    if lamp > .02: glow(c, 0, -r * .70, r * 1.5, rgb('FFF6D0'), .55 * lamp)
    rrect_(c, -r * .25, -r * .86, r * .50, r * .32, r * .10, q('3A3F70'), lw * .75, ink); c.new_path(); c.arc(0, -r * .70, r * .115, 0, 2 * math.pi); fill_stroke(c, mix(q('8E97C4'), rgb('FFFBE6'), lamp), lw * .55, ink)
def gog18(c, r, look=(0, 0), up=0.0, lens=('FF9A3D', 'E8458A'), a=.55, frame='F4F1FF', lit=1.0):
    """Ski goggles. up: 0 over the eyes, 1 pushed up on the helmet. a: how dark the lens is."""
    lx, ly = look[0] * r * .10, look[1] * r * .08; dy = -r * lerp(-.04, .92, up); q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(lx * (1 - up), dy + ly * (1 - up)); s = lerp(1.0, .82, up); c.scale(s, s)
    for k in (-1, 1): path(c, ('M', k * r * .66, -r * .20), ('L', k * r * 1.14 / s - lx, -r * .30), ('L', k * r * 1.14 / s - lx, r * .02), ('L', k * r * .66, r * .16), 'Z'); fill_stroke(c, q('3A3F70'), r * .07, ink)
    G = [('M', -r * .80, -r * .20), ('C', -r * .80, -r * .40, r * .80, -r * .40, r * .80, -r * .20), ('L', r * .78, r * .10), ('C', r * .72, r * .36, r * .28, r * .34, r * .16, r * .18), ('C', r * .08, r * .10, -r * .08, r * .10, -r * .16, r * .18), ('C', -r * .28, r * .34, -r * .72, r * .36, -r * .78, r * .10), 'Z']
    path(c, *G); lgrad(c, 0, -r * .36, 0, r * .32, ((0, q(lens[0]), a), (1, q(lens[1]), a))); c.fill(); c.save(); path(c, *G); c.clip(); poly(c, [(-r * .60, r * .3), (-r * .20, -r * .5), (-r * .02, -r * .5), (-r * .42, r * .3)]); fillc(c, (1, 1, 1), .34); poly(c, [(r * .16, r * .3), (r * .50, -r * .5), (r * .58, -r * .5), (r * .24, r * .3)]); fillc(c, (1, 1, 1), .26); c.restore()
    for w, col in ((r * .20, ink), (r * .095, q(frame))): path(c, *G); c.set_source_rgb(*col); c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.restore()
def vest18(c, x, y, r, lit=1.0, word='SEARCH', wide=1.0):
    """The yellow vest over whatever is under it. x, y: the head."""
    q = lambda v: mt(v, lit); ink = mink(lit)
    for k in (-1, 1):
        path(c, ('M', x + k * r * .32 * wide, y + r * 1.10), ('C', x + k * r * .60 * wide, y + r * 1.10, x + k * r * .92 * wide, y + r * 1.26, x + k * r * 1.02 * wide, y + r * 1.44), ('L', x + k * r * 1.15 * wide, y + r * 9), ('L', x + k * r * .07, y + r * 9), ('L', x + k * r * .07, y + r * 1.98), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q(NEON), r * .09, ink)
        for yy in (2.62, 4.6): c.rectangle(min(x + k * r * .11, x + k * r * 1.06 * wide), y + r * yy, r * .95 * wide, r * .24); fillc(c, q('F4F6FF'))
        line(c, [(x + k * r * .11, y + r * 2.62), (x + k * r * 1.06 * wide, y + r * 2.62)], r * .035, ink, .6); line(c, [(x + k * r * .11, y + r * 2.86), (x + k * r * 1.06 * wide, y + r * 2.86)], r * .035, ink, .6)
    if word: rrect_(c, x + r * .22, y + r * 2.04, r * .78, r * .28, r * .05, q('2B2F5C'), r * .055, ink); text(c, word, x + r * .61, y + r * 2.25, r * .185, q(PAPER))
def sendlight18(c, x, y, r, t, k=1.0, big=False):
    """The little box under his jacket. It is still on SEND."""
    on = (t * 2.2) % 1 < .5; glow(c, x, y, r * (1.5 if on else .8), rgb('FF4A4A'), (.75 if on else .25) * k); c.new_path(); c.arc(x, y, r * .13, 0, 2 * math.pi); fillc(c, mix(rgb('8E1626'), rgb('FF7A6A'), 1.0 if on else 0.0), k)
def him18(c, x, y, r, t=0.0, hands=None, bends=(1, -1), front=(True, True), gog=1.0, helm=1.0, vest=1.0, lamp=1.0, send=0.0, snow_=0.0, lit=1.0, tilt=0.0, look=(0, 0), hop=0.0, **face):
    """Him, dressed like everybody else. The brim of his cap still looks out. gog: goggles 1 over the eyes, 0 on the helmet, None: none."""
    face.setdefault('halo', False); H_ = hands or ((-1.0, 3.2), (1.0, 3.2)); y -= hop
    bust(c, x, y, r, t, hands=tuple(h if h and not front[i] else None for i, h in enumerate(H_)), bends=bends, front=(False, False), look=look, tilt=tilt, **face)
    if vest: vest18(c, x, y, r, lit); rr(c, x - r * .62, y + r * .86, r * 1.24, r * .42, r * .2); fill_stroke(c, mix(TEAL, INK, .22), r * .105); head(c, x, y, r, look=look, tilt=tilt, **face)
    if send > .02: sendlight18(c, x - r * .52, y + r * 2.12, r, t, send)
    c.save(); c.translate(x, y); c.rotate(tilt)
    if helm > .02:
        c.save(); c.translate(0, -r * 2.6 * (1 - helm)); helm18(c, r, r * .115, lit=lit, lamp=lamp); c.restore()
        if gog is not None: gog18(c, r, look, 1 - gog, lit=lit)
    if snow_ > .02: [(oval(c, sx * r, sy * r, q * r * snow_, q * r * .6 * snow_), fill_stroke(c, rgb('F6F9FF'), r * .06)) for sx, sy, q in ((-.36, -1.50, .42), (.32, -1.52, .34), (.02, -1.62, .30))]
    c.restore(); a = ((x - r * .82, y + r * 1.75), (x + r * .82, y + r * 1.75)); [sleeve(c, a[i], (x + h[0] * r, y + h[1] * r), r, bends[i]) for i, h in enumerate(H_) if h and front[i]]

# ---------------- the search party ----------------
TEAM = [dict(skin='F0BE98', buff='4B8FE0', hair='B5653A', jac='C93A44', nose=.0), dict(skin='A9694A', buff='F2A93B', hair='2A1C28', jac='C93A44', nose=.03), dict(skin='F6CFAE', buff='8656D6', hair='F0D070', jac='C93A44', nose=-.02), dict(skin='7E4C38', buff='39B08A', hair='1E1624', jac='C93A44', nose=.02),
        dict(skin='E8B088', buff='E8475F', hair='E4E7F2', jac='C93A44', nose=.05), dict(skin='D9A06E', buff='5CC8E8', hair='3A2430', jac='C93A44', nose=.0), dict(skin='F3C6A5', buff='D9F04A', hair='8A4B3A', jac='C93A44', nose=.03)]
def resc18(c, x, y, r, i=0, t=0.0, hands=None, bends=(1, -1), front=(True, True), look=(0, 0), tilt=0.0, lit=1.0, lamp=1.0, up=0.0, talk=0.0, blink=0.0, cheer=0.0, mitt='2B2F5C', body=True, hop=0.0, cry=0.0):
    """One of the party. Buff over the mouth, goggles over the eyes: nobody can tell who is who. up: goggles pushed up, then one sees the eyes. cheer: the buff is down and the mouth is open."""
    T_ = TEAM[i % 7]; q = lambda v: mt(v, lit); ink = mink(lit); lw = r * .110; y -= hop; H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in (hands or (None, None))]; a = ((x - r * .92, y + r * 1.78), (x + r * .92, y + r * 1.78)); jac = q(T_['jac'])
    if body:
        [sleeve(c, a[j], H_[j], r, bends[j], jac, q(mitt)) for j in (0, 1) if H_[j] and not front[j]]
        path(c, ('M', x - r * 1.28, y + r * 9), ('C', x - r * 1.34, y + r * 1.95, x - r * 1.10, y + r * 1.18, x, y + r * 1.02), ('C', x + r * 1.10, y + r * 1.18, x + r * 1.34, y + r * 1.95, x + r * 1.28, y + r * 9), 'Z'); fill_stroke(c, jac, lw, ink); vest18(c, x, y, r, lit, wide=1.08)
    c.save(); c.translate(x, y); c.rotate(tilt); lx, ly = look[0] * r * .13, look[1] * r * .10; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 1): path(c, ('M', k * r * .80, -r * .30), ('C', k * r * 1.08, r * .10, k * r * 1.02, r * .70, k * r * .84, r * 1.02), ('L', k * r * .52, r * .90), 'Z'); fill_stroke(c, q(T_['hair']), lw * .9, ink)
    F = [('M', 0, -r * .98), ('C', r * .62, -r * .98, r * .92, -r * .56, r * .90, 0), ('C', r * .88, r * .56, r * .60, r * 1.04, 0, r * 1.06), ('C', -r * .60, r * 1.04, -r * .88, r * .56, -r * .90, 0), ('C', -r * .92, -r * .56, -r * .62, -r * .98, 0, -r * .98), 'Z']; path(c, *F); fill_stroke(c, q(T_['skin']), lw, ink)
    if up > .3 or cheer > .3:
        for k in (-1, 1):
            ex, ey = k * r * .34 + lx, -r * .04 + ly
            if cheer > .5 or blink > .5: c.new_path(); c.arc(ex, ey + r * .06, r * .14, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
            else: oval(c, ex, ey, r * .105, r * .15); fillc(c, ink); oval(c, ex + r * .03, ey - r * .06, r * .034, r * .04); fillc(c, (1, 1, 1))
            line(c, [(ex - r * .15, ey - r * .26), (ex + r * .15, ey - r * .26)], lw * .75, q(T_['hair']))
            if cry > .02: v = (t * .9 + .3 * k) % 1; oval(c, ex + k * r * .10, ey + r * (.22 + .5 * v), r * .06, r * .09); fillc(c, 'BFE4FF', cry * (1 - v))
    n = T_['nose']; dn = r * .44 * cheer; B = [('M', -r * .93, r * .16 + dn), ('C', -r * .4, r * (.40 - n) + dn, r * .4, r * (.40 - n) + dn, r * .93, r * .16 + dn), ('C', r * .92, r * .78, r * .66, r * 1.20, 0, r * 1.24), ('C', -r * .66, r * 1.20, -r * .92, r * .78, -r * .93, r * .16 + dn), 'Z']
    if cheer > .3: my = r * .52 + ly; path(c, ('M', lx - r * .26, my - r * .06), ('C', lx - r * .22, my + r * (.20 + .18 * talk), lx + r * .22, my + r * (.20 + .18 * talk), lx + r * .26, my - r * .06), 'Z'); fill_stroke(c, q('5A1C2C'), lw * .6, ink)
    path(c, *B); fill_stroke(c, q(T_['buff']), lw, ink); c.save(); path(c, *B); c.clip(); [line(c, [(-r, r * (.60 + .22 * j) + dn), (r, r * (.60 + .22 * j) + dn)], r * .05, mix(q(T_['buff']), ink, .4), .7) for j in range(3)]
    if talk > .08 and cheer < .3: oval(c, lx, r * .62, r * .20, r * .12 * talk); fillc(c, mix(q(T_['buff']), ink, .45))
    c.restore(); oval(c, lx * 1.3, r * .24 + ly, r * .135, r * .115); fill_stroke(c, mix(q(T_['skin']), rgb('F0785A'), .35), lw * .7, ink); helm18(c, r, lw, lit=lit, lamp=lamp); gog18(c, r, look, up, ('5CC8E8', '3A4FC0') if i % 2 else ('FF9A3D', 'E8458A'), .96, lit=lit); c.restore()
    if body: [sleeve(c, a[j], H_[j], r, bends[j], jac, q(mitt)) for j in (0, 1) if H_[j] and front[j]]
def boss18(c, x, y, r, t=0.0, hands=None, bends=(1, -1), front=(True, True), look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, lit=1.0, lamp=1.0, wide=0.0, sun=0.0, hop=0.0, happy=0.0):
    """He leads the search. His moustache froze at about eleven."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = r * .110; y -= hop; H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in (hands or (None, None))]; a = ((x - r * 1.05, y + r * 1.85), (x + r * 1.05, y + r * 1.85)); jac = q('B32E3C'); [sleeve(c, a[j], H_[j], r * 1.06, bends[j], jac, q('2B2F5C')) for j in (0, 1) if H_[j] and not front[j]]
    path(c, ('M', x - r * 1.48, y + r * 9), ('C', x - r * 1.54, y + r * 1.95, x - r * 1.20, y + r * 1.18, x, y + r * 1.02), ('C', x + r * 1.20, y + r * 1.18, x + r * 1.54, y + r * 1.95, x + r * 1.48, y + r * 9), 'Z'); fill_stroke(c, jac, lw, ink); vest18(c, x, y, r, lit, 'BOSS', wide=1.24)
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); w = lw / r; fs = lambda col, k=1.0: fill_stroke(c, q(col), w * k, ink); lx, ly = look[0] * .13, look[1] * .10; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    [(oval(c, k * .95, .10, .15, .22), fs('E8A07E')) for k in (-1, 1)]; path(c, ('M', 0, -.98), ('C', .64, -.98, .98, -.56, .96, .0), ('C', .96, .62, .70, 1.16, 0, 1.18), ('C', -.70, 1.16, -.96, .62, -.96, .0), ('C', -.98, -.56, -.64, -.98, 0, -.98), 'Z'); fs('F0B892'); [(oval(c, k * .56 + lx * .5, .36, .20, .13), fillc(c, q('F0785A'), .55)) for k in (-1, 1)]
    for k in (-1, 1):
        ex, ey = k * .36 + lx, -.05 + ly
        if blink > .5 or happy > .5: c.new_path(); c.arc(ex, ey + .06, .15, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*ink); c.set_line_width(w * .85); c.stroke()
        else:
            if wide > .05: oval(c, ex, ey, .13 + .07 * wide, .16 + .09 * wide); fill_stroke(c, q('FFFFFF'), w * .5, ink)
            oval(c, ex + lx * .4, ey + ly * .4, .100, .135 - .02 * wide); fillc(c, ink); oval(c, ex + lx * .4 + .03, ey - .055, .034, .04); fillc(c, (1, 1, 1))
        line(c, [(ex - .19, ey - .29 - .12 * wide + (.03 if k > 0 else -.02)), (ex, ey - .34 - .12 * wide), (ex + .19, ey - .29 - .12 * wide + (-.02 if k > 0 else .03))], .13, q('EDF1FC')); line(c, [(ex - .02, ey - .30), (ex + .01, ey - .20)], .045, q('CFF2FF'), .9 * (1 - sun))
    if talk > .06: oval(c, lx, .80 + ly, .20, .06 + .17 * min(1, talk)); fs('5A1C2C', .6)
    M = [('M', 0, .38), ('C', .22, .26, .62, .30, .86, .60), ('C', .92, .70, .96, .80, 1.04, .84), ('C', .84, 1.00, .56, .90, .36, .76), ('C', .22, .68, .10, .64, 0, .66), 'Z']
    for k in (-1, 1): path(c, *[(p if p == 'Z' else (p[0],) + tuple((k * v + lx * 1.2 if j % 2 == 0 else v + ly) for j, v in enumerate(p[1:]))) for p in M]); fs('EDF1FC'); [(poly(c, [(k * dx - .045 + lx * 1.2, dy + ly), (k * dx + .045 + lx * 1.2, dy + ly), (k * dx + lx * 1.2, dy + L_ * (1 - .75 * sun) + ly)]), fill_stroke(c, q('CFF2FF'), w * .38, ink)) for dx, dy, L_ in ((.86, .88, .26), (.66, .92, .36), (.46, .84, .22))]
    oval(c, lx * 1.4, .26 + ly, .20, .17); fs('E98F79', .85); c.scale(1 / r, 1 / r); helm18(c, r, lw, 'F2A93B', lit, lamp); gog18(c, r, look, 1.0, ('5CC8E8', '3A4FC0'), .96, lit=lit); c.restore(); [sleeve(c, a[j], H_[j], r * 1.06, bends[j], jac, q('2B2F5C')) for j in (0, 1) if H_[j] and front[j]]
def small18(c, x, y, s, i=0, t=0.0, feet=None, hands=None, lean=0.0, face=1, lit=1.0, lamp=1.0, look=(0, 0), him=False, crouch=0.0, tool=None, rot=0.0, far=0.0):
    """Somebody from the party, whole. x, y: ground; s: height. him: it is him. tool: 'shovel' or 'probe' in the front hand."""
    T_ = TEAM[i % 7]; q = lambda v: mt(v, lit); ink = mink(lit); w = s * .050; jac = q(TEAL if him else T_['jac']); hip = (x - lean * s * .10, y - s * (.34 - crouch * .16)); sh = (hip[0] + math.sin(lean) * s * .25, hip[1] - math.cos(lean) * s * .25); r = s * (.165 if him else .135); hd = (sh[0] + math.sin(lean) * r * 1.1, sh[1] - r * 1.05); feet = feet or ((-.09, 0), (.09, 0)); hands = hands or ((-.16, .20), (.16, .20))
    def arm(h):
        h = (sh[0] + h[0] * s, sh[1] + h[1] * s); a = (sh[0], sh[1] + s * .045); e = joint(*a, *h, s * .14, s * .14, face); line(c, [a, e, h], w * 1.9, ink); line(c, [a, e, h], w * 1.1, jac); c.new_path(); c.arc(*h, w * .85, 0, 2 * math.pi); fill_stroke(c, EMBER if him else q('2B2F5C'), w * .42, ink); return h
    arm(hands[0])
    for fx, fy in feet: f = (x + fx * s, y + fy * s - s * .02); k = joint(*hip, *f, s * .175, s * .175, -face); line(c, [hip, k, f], w * 1.9, ink); line(c, [hip, k, f], w * 1.1, q('3A3F70')); c.save(); c.translate(f[0] + face * s * .018, f[1]); rrect_(c, -s * .05, -s * .034, s * .11, s * .058, s * .024, EMBER if him else q('4A2B2A'), w * .42, ink); c.restore()
    P = [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)]; line(c, P, s * .205, ink); line(c, P, s * .160, jac); line(c, P, s * .100, q(NEON)); m = (lerp(P[0][0], P[1][0], .45), lerp(P[0][1], P[1][1], .45)); line(c, [(m[0] - s * .045, m[1]), (m[0] + s * .045, m[1])], s * .032, q('F4F6FF'))
    if him: head(c, *hd, r, look=look, halo=False, tilt=lean * .4); c.save(); c.translate(*hd); c.rotate(lean * .4); helm18(c, r, r * .12, lit=lit, lamp=lamp); gog18(c, r, look, 0, lit=lit); c.restore()
    else:
        c.save(); c.translate(*hd); c.rotate(lean * .4); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, q(T_['skin']), r * .13, ink); path(c, ('M', -r * .96, r * .18), ('C', -r * .4, r * .42, r * .4, r * .42, r * .96, r * .18), ('C', r * .9, r * .8, r * .6, r * 1.15, 0, r * 1.18), ('C', -r * .6, r * 1.15, -r * .9, r * .8, -r * .96, r * .18), 'Z'); fill_stroke(c, q(T_['buff']), r * .12, ink); helm18(c, r, r * .12, lit=lit, lamp=lamp); gog18(c, r, look, 0, ('5CC8E8', '3A4FC0') if i % 2 else ('FF9A3D', 'E8458A'), .96, lit=lit); c.restore()
    h = arm(hands[1])
    if tool == 'shovel': shovel18(c, h[0], h[1], s * .52, rot, lit)
    if tool == 'probe': line(c, [(h[0], h[1] - s * .62), (h[0], y + s * .02)], s * .030, ink); line(c, [(h[0], h[1] - s * .62), (h[0], y + s * .02)], s * .015, q('FFC23D'))
    return dict(head=hd, r=r, hand=h)
def shovel18(c, x, y, L_, rot=0.0, lit=1.0, load=0.0, tod='night'):
    """Avalanche shovel. x, y: the middle of its handle; the blade points down when rot is 0."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(L_, L_); line(c, [(0, -.46), (0, .32)], .085, ink); line(c, [(0, -.46), (0, .32)], .040, q('C9D0EE')); line(c, [(-.11, -.47), (.11, -.47)], .115, ink); line(c, [(-.11, -.47), (.11, -.47)], .060, q('2B2F5C')); path(c, ('M', -.17, .28), ('L', .17, .28), ('L', .19, .58), ('C', .16, .70, -.16, .70, -.19, .58), 'Z'); fill_stroke(c, q('F2A93B'), .042, ink); line(c, [(-.07, .36), (-.08, .58)], .022, ink, .5); line(c, [(.07, .36), (.08, .58)], .022, ink, .5)
    if load > .02: oval(c, 0, .48, .24 * load, .15 * load); fill_stroke(c, rgb(P18[tod]['bl'][0]), .035, mix(rgb(P18[tod]['bl'][2]), INK, .6))
    c.restore()

# ---------------- the dog ----------------
FUR18, FUR18D, WHITE18 = 'C27A44', '8A4E30', 'FFF8EE'
def dogface18(c, x, y, r, look=(0, 0), lids=.52, brow=0.0, bark=0.0, tongue=0.0, ears=0.0, tilt=0.0, blink=0.0, lit=1.0, sad=0.0, glad=0.0):
    """Doug, face to face. lids: how much he has seen today. brow: one goes up. bark: the mouth opens. ears: 0 hanging, 1 flying."""
    q = lambda v: mt(v, lit); ink = mink(lit); w = .095; fs = lambda col, k=1.0: fill_stroke(c, q(col), w * k, ink); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); lx, ly = look[0] * .10, look[1] * .08
    for k in (-1, 1):
        c.save(); c.translate(k * .62, -.62); c.rotate(-k * 1.35 * ears + k * .04); path(c, *flip_x([('M', -.12, -.16), ('C', .20, -.26, .50, -.06, .60, .30), ('C', .70, .66, .62, 1.02, .42, 1.10), ('C', .22, 1.14, .12, .82, .06, .52), ('C', .02, .30, -.10, .16, -.12, -.16), 'Z'], k)); fs(FUR18D); c.restore()
    F = [('M', 0, -.96), ('C', .46, -.98, .80, -.74, .82, -.32), ('C', .84, -.02, .82, .20, .90, .46), ('C', .98, .86, .66, 1.10, 0, 1.12), ('C', -.66, 1.10, -.98, .86, -.90, .46), ('C', -.82, .20, -.84, -.02, -.82, -.32), ('C', -.80, -.74, -.46, -.98, 0, -.96), 'Z']
    path(c, *F); fs(FUR18); c.save(); path(c, *F); c.clip(); path(c, ('M', -.13, -1.1), ('C', -.10, -.5, -.16, -.2, -.40, .06), ('C', -.74, .30, -1.1, .40, -1.1, .60), ('L', -1.1, 1.3), ('L', 1.1, 1.3), ('L', 1.1, .60), ('C', 1.1, .40, .74, .30, .40, .06), ('C', .16, -.2, .10, -.5, .13, -1.1), 'Z'); fillc(c, q(WHITE18)); [(oval(c, k * .44, -.18, .34, .40, k * .25), fillc(c, q(FUR18D), .55)) for k in (-1, 1)]; c.restore(); path(c, *F); c.set_source_rgb(*ink); c.set_line_width(w); c.stroke()
    for k in (-1, 1):
        ex, ey = k * .38 + lx, -.13 + ly
        if blink > .5 or glad > .5: c.new_path(); c.arc(ex, ey + (.10 if glad > .5 else -.06), .15, *((math.pi * 1.1, math.pi * 1.9) if glad > .5 else (math.pi * .1, math.pi * .9))); c.set_source_rgb(*ink); c.set_line_width(w * .9); c.stroke()
        else:
            oval(c, ex, ey, .17, .19); fill_stroke(c, q('FFFFFF'), w * .6, ink); c.save(); oval(c, ex, ey, .165, .185); c.clip(); c.new_path(); c.arc(ex + lx * .75, ey + ly * .6 + .02, .098, 0, 2 * math.pi); fillc(c, q('4A2B22')); c.new_path(); c.arc(ex + lx * .75, ey + ly * .6 + .02, .055, 0, 2 * math.pi); fillc(c, ink); c.new_path(); c.arc(ex + lx * .75 + .035, ey + ly * .6 - .02, .028, 0, 2 * math.pi); fillc(c, (1, 1, 1)); L_ = clamp(lids - (.34 * brow if k > 0 else 0)); c.rectangle(ex - .3, ey - .3, .6, .11 + .38 * L_); fillc(c, q(mix(rgb(FUR18), rgb(FUR18D), .45))); path(c, ('M', ex - .2, ey + .13), ('C', ex - .06, ey + .20, ex + .06, ey + .20, ex + .2, ey + .13), ('L', ex + .2, ey + .3), ('L', ex - .2, ey + .3), 'Z'); fillc(c, q('E98C8C')); c.restore(); line(c, [(ex - .17, ey - .19 + .38 * L_ + .03 * k * sad), (ex + .17, ey - .19 + .38 * L_ - .03 * k * sad)], w * .70, ink)
        up = .16 * brow if k > 0 else 0; oval(c, ex + k * .02, ey - .34 - up + (.05 * lids), .11, .062, k * (.30 - .5 * sad)); fillc(c, q('F0C08A')); oval(c, ex + k * .02, ey - .34 - up + .05 * lids, .11, .062, k * (.30 - .5 * sad)); c.set_source_rgb(*ink); c.set_line_width(w * .35); c.stroke()
    if tongue > .02: path(c, ('M', .02, .80), ('L', .40, .78), ('C', .46, 1.0 + .34 * tongue, .40, 1.14 + .42 * tongue, .22, 1.14 + .42 * tongue), ('C', .06, 1.14 + .42 * tongue, .0, 1.0 + .3 * tongue, .02, .80), 'Z'); fs('F0788C', .75); line(c, [(.21, .86), (.22, 1.02 + .30 * tongue)], .045, q('C24E66'))
    if bark > .05: path(c, ('M', -.52, .74), ('C', -.50, 1.05 + .62 * bark, .50, 1.05 + .62 * bark, .52, .74), 'Z'); fs('FFF8EE', .9); path(c, ('M', -.42, .74), ('C', -.40, .98 + .52 * bark, .40, .98 + .52 * bark, .42, .74), 'Z'); fillc(c, q('5A1C2C')); oval(c, 0, .92 + .30 * bark, .23, .08 + .12 * bark); fillc(c, q('F0788C'))
    for k in (-1, 1): path(c, *flip_x([('M', 0, .46), ('C', .30, .40, .66, .46, .74, .72), ('C', .78, .94, .52, 1.02, .30, .94), ('C', .14, .88, .04, .80, 0, .70), 'Z'], k)); fs(WHITE18, .85); [(c.new_path(), c.arc(k * (.30 + .13 * i) + lx * .5, .68 + .05 * (i % 2), .024, 0, 2 * math.pi), fillc(c, ink)) for i in range(3)]
    path(c, ('M', -.20 + lx, .20 + ly), ('C', -.10 + lx, .12 + ly, .10 + lx, .12 + ly, .20 + lx, .20 + ly), ('C', .22 + lx, .38 + ly, .08 + lx, .46 + ly, lx, .50 + ly), ('C', -.08 + lx, .46 + ly, -.22 + lx, .38 + ly, -.20 + lx, .20 + ly), 'Z'); fillc(c, ink); oval(c, -.06 + lx, .22 + ly, .065, .032); fillc(c, (1, 1, 1), .55); c.restore()
def barrel18(c, x, y, s, lit=1.0, name='DOUG'):
    """The little barrel under his chin, with his name on it."""
    q = lambda v: mt(v, lit); ink = mink(lit); path(c, ('M', x - s * .46, y - s * .24), ('C', x - s * .2, y - s * .36, x + s * .2, y - s * .36, x + s * .46, y - s * .24), ('L', x + s * .46, y + s * .24), ('C', x + s * .2, y + s * .36, x - s * .2, y + s * .36, x - s * .46, y + s * .24), 'Z'); fill_stroke(c, q('C98A4B'), s * .09, ink); [(line(c, [(x + k * s * .39, y - s * .25), (x + k * s * .39, y + s * .25)], s * .11, ink), line(c, [(x + k * s * .39, y - s * .23), (x + k * s * .39, y + s * .23)], s * .05, q('C9D0EE'))) for k in (-1, 1)]; text(c, name, x, y + s * .085, s * .245, ink)
def leg18(c, a, b, w, lit=1.0, col=WHITE18, paw=True, toes=True):
    q = lambda v: mt(v, lit); ink = mink(lit); line(c, [a, b], w * 1.38, ink); line(c, [a, b], w, q(col))
    if paw: oval(c, b[0], b[1], w * .82, w * .58); fill_stroke(c, q(WHITE18), w * .20, ink); [line(c, [(b[0] + k * w * .26, b[1] + w * .12), (b[0] + k * w * .28, b[1] + w * .42)], w * .13, ink) for k in (-1, 1)] if toes else None
def dogsit18(c, x, y, s, t=0.0, lit=1.0, wag=1.0, point=0.0, palm=0.0, side=1, hold=None, lean=0.0, **face):
    """Doug sits. x, y: the ground between his paws; s: height. point: one paw is lifted towards somebody at `side`. palm: that paw over his eyes. hold: (dx, dy) in s, where the paw holds something, drawn by the scene."""
    q = lambda v: mt(v, lit); ink = mink(lit); w = s * .030; c.save(); c.translate(x, y); c.rotate(lean); soft(c, 0, 0, s * .48, s * .07, (.04, .04, .16), .45); a = .5 * math.sin(t * 9) * wag; c.set_line_join(cairo.LINE_JOIN_ROUND)
    for ww, col in ((.150, ink), (.095, q(FUR18))): c.new_path(); c.move_to(-side * s * .16, -s * .10); c.curve_to(-side * s * .40, -s * .06, -side * s * (.50 + .06 * a), -s * .16, -side * s * (.50 + .05 * a), -s * (.30 + .06 * a)); c.set_source_rgb(*col); c.set_line_width(ww * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for k in (-1, 1): oval(c, k * s * .225, -s * .125, s * .150, s * .150); fill_stroke(c, q(FUR18), w, ink); oval(c, k * s * .275, -s * .025, s * .105, s * .050); fill_stroke(c, q(WHITE18), w, ink)
    path(c, ('M', -s * .20, -s * .04), ('C', -s * .31, -s * .30, -s * .25, -s * .60, 0, -s * .62), ('C', s * .25, -s * .60, s * .31, -s * .30, s * .20, -s * .04), 'Z'); fill_stroke(c, q(FUR18), w, ink); path(c, ('M', -s * .115, -s * .04), ('C', -s * .17, -s * .30, -s * .14, -s * .56, 0, -s * .56), ('C', s * .14, -s * .56, s * .17, -s * .30, s * .115, -s * .04), 'Z'); fillc(c, q(WHITE18))
    V = [('M', -s * .262, -s * .40), ('C', -s * .23, -s * .58, s * .23, -s * .58, s * .262, -s * .40), ('L', s * .270, -s * .205), ('C', s * .10, -s * .150, -s * .10, -s * .150, -s * .270, -s * .205), 'Z']; path(c, *V); fill_stroke(c, q('E8413F'), w, ink); c.save(); path(c, *V); c.clip(); c.rectangle(-s * .4, -s * .255, s * .8, s * .030); fillc(c, q('F4F6FF')); c.restore()
    up = max(point, palm, 1 if hold else 0); [leg18(c, (k * s * .095, -s * .22), (k * s * .095, -s * .030), s * .092, lit) for k in (-1, 1) if not (k == side and up > .02)]
    barrel18(c, 0, -s * .375, s * .235, lit); dogface18(c, 0, -s * .70, s * .250, lit=lit, **face)
    if up > .02:      # the paw that has something to say goes over everything else
        goal = (hold[0] * s, hold[1] * s) if hold else (side * s * (.40 + .015 * math.sin(t * 9)), -s * .40) if point >= palm else (side * s * .055, -s * .735); sh = (side * s * .150, -s * .36); b = (lerp(side * s * .095, goal[0], up), lerp(-s * .030, goal[1], up)); e = joint(*sh, *b, s * .19, s * .19, side); line(c, [sh, e, b], s * .127, ink); line(c, [sh, e, b], s * .092, q(FUR18)); leg18(c, e, b, s * .092, lit)
    c.restore()
def dogrun18(c, x, y, s, t=0.0, lit=1.0, **face):
    """Doug comes straight at us. x, y: the ground; s: height."""
    q = lambda v: mt(v, lit); ink = mink(lit); w = s * .030; g = t * 15; b = abs(math.sin(g / 2)); c.save(); c.translate(x, y - s * .16 * b); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k in (-1, 1): leg18(c, (k * s * .20, -s * .30), (k * s * .27, -s * (.02 + .10 * (1 - b)) - s * .02), s * .085, lit, FUR18)
    oval(c, 0, -s * .40, s * .27, s * .24); fill_stroke(c, q('E8413F'), w, ink); oval(c, 0, -s * .30, s * .15, s * .15); fillc(c, q(WHITE18))
    for k in (-1, 1): leg18(c, (k * s * .12, -s * .30), (k * s * (.13 + .05 * b), s * (.02 + .10 * b)), s * .100, lit)
    barrel18(c, s * .05 * math.sin(g), -s * .32 + s * .03 * math.cos(g), s * .225, lit); dogface18(c, 0, -s * .62, s * .255, ears=.25 + .75 * b, lit=lit, **face); c.restore()

# ---------------- the beacon ----------------
def beacon18(c, x, y, s, rot=0.0, mode=1.0, num='0', unit='FT', arrow=0.0, t=0.0, lit=1.0, col='F2A93B', word=True):
    """It can send, or it can search. mode: 0 SEND, 1 SEARCH. num: how far; arrow: where, 0 is up. s: height."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); w = .028; c.set_line_join(cairo.LINE_JOIN_ROUND); rrect_(c, -.33, -.52, .66, 1.04, .13, q('2B2F5C'), w, ink); rrect_(c, -.285, -.47, .57, .94, .10, q(col), w * .7, ink); L_ = mix(rgb('FF6A5A'), rgb('9CF7B4'), mode)
    glow(c, 0, .02, .62, L_, .30); rrect_(c, -.235, -.235, .47, .50, .05, mix(rgb('0E1A2E'), L_, .16), w * .8, ink)
    if mode > .5:
        c.save(); c.translate(0, -.125); c.rotate(arrow); poly(c, [(0, -.082), (.075, .052), (0, .018), (-.075, .052)]); fillc(c, L_); c.restore(); n = text(c, num, -.045 if unit else 0, .185, .245, L_); text(c, unit, -.045 + n / 2 + .015, .185, .095, L_, align='l') if unit else None
    else:
        on = (t * 2.2) % 1 < .5; [(c.new_path(), c.arc(0, .015, .06 + .055 * i, -.75 + (math.pi if k else 0), .75 + (math.pi if k else 0)), c.set_source_rgba(*L_, (1 if on else .35) * (1 - .22 * i)), c.set_line_width(.026), c.stroke()) for i in range(3) for k in (0, 1)]; c.new_path(); c.arc(0, .015, .030, 0, 2 * math.pi); fillc(c, L_, 1 if on else .5)
    rrect_(c, -.225, -.425, .45, .135, .065, q('2B2F5C'), w * .7, ink); xx = lerp(-.112, .112, mode); rrect_(c, xx - .105, -.412, .21, .109, .05, mix(rgb('E8413F'), rgb('39C46D'), mode), w * .5, ink)
    if word: text(c, 'SEND', -.112, -.340, .060, PAPER if mode < .5 else rgb('7C84B8')); text(c, 'SEARCH', .112, -.342, .047, PAPER if mode > .5 else rgb('7C84B8'))
    [(rrect_(c, k * .13 - .075, .315, .15, .085, .035, q('3A3F70'), w * .55, ink)) for k in (-1, 1)]; c.restore()

# ---------------- his picture ----------------
def flyer18(c, x, y, w, rot=0.0, t=0.0, lit=1.0, tape=False):
    """MISSING. He was gold that day. x, y: the middle; w: width."""
    h = w * 1.34; c.save(); c.translate(x, y); c.rotate(rot); rr(c, -w / 2 + w * .02, -h / 2 + w * .035, w, h, w * .02); fillc(c, (0, 0, 0), .30); rrect_(c, -w / 2, -h / 2, w, h, w * .02, mt('FFFBF0', lit), w * .022, mink(lit)); text(c, 'MISSING', 0, -h * .355, w * .205, mt('E8384F', lit), track=w * .008); px, py, pw, ph = -w * .43, -h * .315, w * .86, h * .575
    c.save(); rr(c, px, py, pw, ph, w * .02); c.clip(); lgrad(c, 0, py, 0, py + ph, ((0, mt('6FB8F0', lit), 1), (.7, mt('CFEBFA', lit), 1), (1, mt('E9F6FF', lit), 1))); c.paint(); sun_(c, px + pw * .84, py + ph * .16, w * .055, t, .8 * lit); poly(c, [(px, py + ph), (px, py + ph * .72), (px + pw * .20, py + ph * .48), (px + pw * .38, py + ph * .70), (px + pw * .74, py + ph * .40), (px + pw, py + ph * .66), (px + pw, py + ph)]); fillc(c, mt('8FA8D8', lit)); poly(c, [(px + pw * .74, py + ph * .40), (px + pw * .86, py + ph * .52), (px + pw * .76, py + ph * .54), (px + pw * .68, py + ph * .60), (px + pw * .62, py + ph * .50)]); fillc(c, mt('FFFFFF', lit)); r = w * .195; bust(c, -w * .05, py + ph * .52, r, 0, hands=((-1.05, 3.2), (1.46, .30)), bends=(1, -1), sun=1.0, mood='happy', halo=False); hx, hy = -w * .05 + 1.46 * r, py + ph * .52 + .30 * r; [line(c, [(hx + dx * r * .12, hy - r * .16), (hx + dx * r * .26, hy - r * .56)], r * .26, INK) for dx in (-1, 1)]; [line(c, [(hx + dx * r * .12, hy - r * .16), (hx + dx * r * .26, hy - r * .56)], r * .13, EMBER) for dx in (-1, 1)]
    if lit < .98: c.set_source_rgba(.05, .06, .20, .55 * (1 - lit)); c.paint()
    c.restore(); rr(c, px, py, pw, ph, w * .02); c.set_source_rgb(*mink(lit)); c.set_line_width(w * .016); c.stroke(); text(c, 'HAVE YOU SEEN HIM?', 0, h * .375, w * .098, mink(lit)); text(c, 'CAP: ORANGE.  HEAD: BIG, ROUND.', 0, h * .445, w * .052, mt('6A6E98', lit))
    if tape: c.save(); c.translate(0, -h / 2); c.rotate(-.05); c.rectangle(-w * .13, -w * .045, w * .26, w * .09); fillc(c, 'FFE7A8', .85); c.restore()
    c.restore()
def outline18(c, x, y, r, t=0.0, a=1.0, col=PAPER, w=.10, mark=True):
    """Where somebody should be: only a dotted line. It has a cap with a brim, and a very round head."""
    c.save(); c.translate(x, y); c.scale(r, r); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); P = [('M', -1.18, 5.2), ('C', -1.26, 1.9, -1.02, 1.20, -.62, .98), ('C', -.92, .72, -1.04, .34, -1.02, -.06), ('C', -1.06, -.98, -.62, -1.34, 0, -1.34), ('C', .52, -1.34, .86, -1.02, .98, -.60), ('C', 1.26, -.60, 1.66, -.46, 1.62, -.30), ('C', 1.40, -.20, 1.20, -.26, 1.0, -.20), ('C', 1.06, .34, .92, .72, .62, .98), ('C', 1.02, 1.20, 1.26, 1.9, 1.18, 5.2)]
    path(c, *P); c.set_source_rgba(*INK, .55 * a); c.set_line_width(w * 2.0); c.stroke(); path(c, *P); c.set_dash([.20, .24], -t * .5); c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke(); c.set_dash([]); c.restore()
    if mark: text(c, '?', x, y + r * .42, r * 1.25, col, stroke=r * .09)

# ---------------- from straight above ----------------
def restop18(c, x, y, s, rot=0.0, i=0, t=0.0, lit=1.0, beam=1.0, num='0', reach=1.0):
    """One of the party from above, a beacon held out in front. rot: where they look (0: right)."""
    q = lambda v: mt(v, lit); ink = mink(lit); T_ = TEAM[i % 7]; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if beam > .02: lgrad(c, .3, 0, 2.6, 0, ((0, rgb('9CF7B4'), .55 * beam), (1, rgb('9CF7B4'), 0))); poly(c, [(.55, -.07), (2.6, -.40), (2.6, .40), (.55, .07)]); c.fill()
    for k in (-1, 1): a, h, e = (-.04, k * .36), (.56, k * .10), (.24, k * .48); line(c, [a, e, h], .215, ink); line(c, [a, e, h], .145, q(T_['jac'])); c.new_path(); c.arc(h[0], h[1], .09, 0, 2 * math.pi); fill_stroke(c, q('2B2F5C'), .034, ink)
    oval(c, -.06, 0, .27, .50); fill_stroke(c, q(NEON), .036, ink); rrect_(c, .56, -.13, .26, .26, .05, q('F2A93B'), .034, ink); rrect_(c, .60, -.085, .16, .17, .02, rgb('9CF7B4'), .022, ink); c.new_path(); c.arc(0, 0, .30, 0, 2 * math.pi); fill_stroke(c, q(HELM18), .040, ink); [(rr(c, -.16, k * .11 - .025, .22, .05, .02), fillc(c, mix(q(HELM18), ink, .6))) for k in (-1, 0, 1)]; rrect_(c, .20, -.08, .13, .16, .03, q('3A3F70'), .028, ink); glow(c, .32, 0, .30, rgb('FFF6D0'), .8); c.restore()
def himtop18(c, x, y, s, rot=0.0, t=0.0, lit=1.0, dig=0.0):
    """Him from above, in his helmet. The brim gives him away."""
    from assets_ice import topdown
    topdown(c, x, y, s, rot, t, 1.0, dig); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.new_path(); c.arc(-.02, 0, .315, 0, 2 * math.pi); fill_stroke(c, mt(HELM18, lit), .040, mink(lit)); [(rr(c, -.18, k * .115 - .027, .24, .054, .02), fillc(c, mix(mt(HELM18, lit), INK, .6))) for k in (-1, 0, 1)]; rrect_(c, .19, -.08, .13, .16, .03, rgb('3A3F70'), .028); glow(c, .32, 0, .30, rgb('FFF6D0'), .8); c.restore()
def hole18(c, x, y, r, tod='night', seed=1):
    """A hole somebody has dug, from above, with the snow thrown around it."""
    P = P18[tod]; R = random.Random(seed); [block18(c, x + math.cos(a) * r * 1.35, y + math.sin(a) * r * 1.35 + r * .1, r * R.uniform(.35, .6), seed * 9 + i, tod, max(3, r * .04)) for i in range(9) for a in [i * .698 + R.uniform(-.2, .2)]]; oval(c, x, y, r, r * .92); fill_stroke(c, mix(rgb(P['bl'][2]), INK, .45), max(4, r * .07), mix(rgb(P['bl'][2]), INK, .7)); oval(c, x - r * .06, y + r * .14, r * .80, r * .70); fillc(c, mix(rgb(P['bl'][2]), INK, .66))
def above18(c, tod='night', seed=4, dx=0.0, dy=0.0):
    """The field from above. Cached; dx, dy slide it."""
    key = ('above', tod)
    if key not in _s18:
        P = P18[tod]; s, k = surface(1600, 2500); lgrad(k, 0, 0, 1600, 2500, ((0, mix(rgb(P['g'][0]), rgb(P['g'][1]), .25), 1), (1, mix(rgb(P['g'][1]), rgb(P['g'][2]), .12), 1))); k.paint(); R = random.Random(seed)
        for i in range(70): x, y, L_ = R.uniform(-50, 1600), R.uniform(0, 2500), R.uniform(90, 340); k.new_path(); k.move_to(x, y); k.curve_to(x + L_ * .3, y - 30, x + L_ * .7, y - 26, x + L_, y + 10); k.set_source_rgba(1, 1, 1, .15); k.set_line_width(R.uniform(8, 20)); k.set_line_cap(cairo.LINE_CAP_ROUND); k.stroke()
        for i in range(120): block18(k, R.uniform(0, 1600), R.uniform(0, 2500), R.uniform(24, 84), i, tod, 5)
        _s18[key] = s
    c.set_source_surface(_s18[key], -260 + dx, -290 + dy); p = c.get_source(); p.set_extend(cairo.EXTEND_PAD); c.paint()
def title18(c, u, y=780):
    """The words of the channel, and one of them is about somebody else."""
    k = out_back(u / .24, 1.7); g = cairo.LinearGradient(0, y - 20, 0, y + 180)
    for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438')): g.add_color_stop_rgb(q, *rgb(col))
    with Cam(c, max(.02, k), CX, y, rot=-.03 * (1 - ease(u / .3))): text(c, 'CAN HE', CX, y - 220, 104, PAPER, stroke=15); text(c, 'MAKE IT TO', CX, y - 60, 158, PAPER, stroke=20, track=2); text(c, 'MORNING?', CX, y + 125, 188, source=g, stroke=21, track=1)

# ---------------- people who dig, lamps, signs ----------------
def digger18(c, x, y, s, ph, i=0, t=0.0, face=1, lit=1.0, him=False, lamp=1.0, tod='night', look=None):
    """Somebody who shovels. ph: 0..1 once round: in, up, over the shoulder. x, y: the ground."""
    u = ph % 1; dig = ease(ramp(u, .0, .30)) * (1 - ease(ramp(u, .38, .62))); up = ease(ramp(u, .38, .62)) * (1 - ease(ramp(u, .80, 1.0))); lean = face * (.10 + .34 * dig - .10 * up); c.save(); c.translate(x, y); c.scale(face, 1); q = small18(c, 0, 0, s, i, t, feet=((-.13, 0), (.11, 0)), hands=((.13 - .02 * up, .13 + .04 * dig - .12 * up), (.23 + .02 * dig - .02 * up, .23 + .05 * dig - .20 * up)), lean=abs(lean) if lean * face > 0 else -abs(lean), face=1, lit=lit, lamp=lamp, him=him, crouch=.35 * dig, look=look or (.4, .5 * dig - .4 * up))
    hx, hy = q['hand']; rot = lerp(-.72, -2.05, up) + .16 * dig; shovel18(c, hx + s * .05, hy - s * .02 + s * .10 * dig, s * .55, rot, lit, load=1.0 if .30 < u < .66 else 0.0, tod=tod); c.restore()
    if .62 < u:      # over the shoulder it goes
        v = (u - .62) / .38; R = random.Random(i * 5 + int(ph)); [block18(c, x + face * s * (.42 - (.75 + .5 * R.random()) * v * 1.3) + R.uniform(-20, 20), y - s * (.95 + 1.0 * v * (1 - v) * 1.8 - .6 * v * v) + R.uniform(-20, 20), s * R.uniform(.06, .13), j, tod, 3, rot=v * 6 * R.random()) for j in range(5)]
def beam18(c, x, y, ang, L_=700, spread=.16, a=.5, col=rgb('FFF6D0')):
    """The light of a lamp."""
    g = cairo.RadialGradient(x, y, 0, x, y, L_); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.new_path(); c.move_to(x, y); c.arc(x, y, L_, ang - spread, ang + spread); c.close_path(); c.fill()
def lamp18(c, x, y, r, a=1.0): glow(c, x, y, r * 7, rgb('FFE9B0'), .42 * a); glow(c, x, y, r * 2.4, (1, 1, .94), .9 * a); c.new_path(); c.arc(x, y, r * .55, 0, 2 * math.pi); fillc(c, (1, 1, .97), a)
def sign18(c, x, y, s, words=('EASY', 'TRAIL'), rot=0.0, lit=1.0):
    """A wooden sign on a post. x, y: the ground; s: width of the board."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); line(c, [(0, 0), (0, -s * 1.35)], s * .15, ink); line(c, [(0, 0), (0, -s * 1.35)], s * .085, q('8A5A3E')); path(c, ('M', -s * .5, -s * 1.42), ('L', s * .38, -s * 1.42), ('L', s * .58, -s * 1.14), ('L', s * .38, -s * .86), ('L', -s * .5, -s * .86), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('B9764A'), s * .045, ink); [text(c, w, -s * .04, -s * (1.18 - .24 * i), s * .23, q(PAPER)) for i, w in enumerate(words)]; path(c, ('M', -s * .52, -s * 1.40), ('C', -s * .3, -s * 1.56, s * .2, -s * 1.54, s * .42, -s * 1.40), 'Z'); fill_stroke(c, q('F6F9FF'), s * .035, ink); c.restore()
def bubble18(c, x, y, w, h, tail, k=1.0, col=PAPER):
    """Speech bubble with a tail to a point."""
    if k <= .03: return
    with Cam(c, k, *tail):
        a = math.atan2(tail[1] - y, tail[0] - x); bx, by = x + math.cos(a) * w * .30, y + math.sin(a) * h * .30; n = (-math.sin(a) * w * .10, math.cos(a) * w * .10)
        for m, q in ((14, INK), (0, col)): rr(c, x - w / 2 - m, y - h / 2 - m, w + 2 * m, h + 2 * m, h * .42); fillc(c, q); poly(c, [(bx + n[0] * (1 + m / 30), by + n[1] * (1 + m / 30)), (tail[0] + math.cos(a) * m, tail[1] + math.sin(a) * m), (bx - n[0] * (1 + m / 30), by - n[1] * (1 + m / 30))]); fillc(c, q)
def thumb18(c, x, y, s, rot=0.0, col=EMBER):
    """A mitten with the thumb up. x, y: the middle of the fist."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -.20, -.95, .36, .75, .18); fill_stroke(c, col, .13); rr(c, -.52, -.40, 1.0, .82, .36); fill_stroke(c, col, .13); line(c, [(-.02, -.06), (.30, -.06)], .075, mix(col, INK, .5)); line(c, [(-.02, .16), (.28, .16)], .075, mix(col, INK, .5)); c.restore()
def odds18(c, u, t=0.0, x0=120, x1=960, y0=560, y1=1130, cut=.44):
    """How long somebody can wait, drawn as the slope it is: flat for fifteen minutes, then a cliff. u: 0..1 how far the sled has got. Returns where it is and how steep."""
    X = lambda v: lerp(x0, x1, v); f = lambda v: y0 + 26 * v if v < cut else y0 + 26 * cut + (y1 - y0 - 26 * cut) * (1 - (1 - (v - cut) / (1 - cut)) ** 2.3) ** .92
    P = [(X(i / 90), f(i / 90)) for i in range(91)]; poly(c, P + [(x1 + 400, y1), (x1 + 400, y1 + 1200), (x0 - 400, y1 + 1200), (x0 - 400, y0)]); lgrad(c, 0, y0, 0, y1 + 260, ((0, 'E8F0FF', 1), (.6, '8FA3E4', 1), (1, '4A5CB0', 1))); c.fill(); line(c, [(x0 - 400, y0)] + P + [(x1 + 400, y1)], 26, INK); line(c, [(x0 - 400, y0 - 5)] + P + [(x1 + 400, y1)], 12, rgb('FFFFFF')); v = clamp(u); e = .004; return X(v), f(v), math.atan2(f(min(1, v + e)) - f(max(0, v - e)), X(min(1, v + e)) - X(max(0, v - e))), X(cut), f(cut)

def point18(c, a, h, r, lit=1.0, col='C93A44', bend=1):
    """An arm from a to h with a finger that points on past h."""
    q = lambda v: mt(v, lit); ink = mink(lit); d = math.atan2(h[1] - a[1], h[0] - a[0]); line(c, [a, h], r * .60, ink); line(c, [a, h], r * .40, q(col)); c.save(); c.translate(*h); c.rotate(d); rrect_(c, -r * .30, -r * .29, r * .2, r * .58, r * .08, q(PAPER), r * .09, ink); rrect_(c, r * .16, -r * .20, r * .62, r * .24, r * .12, q('2B2F5C'), r * .09, ink); rrect_(c, -r * .14, -r * .28, r * .52, r * .58, r * .22, q('2B2F5C'), r * .10, ink); line(c, [(r * .06, r * .02), (r * .30, r * .02)], r * .06, mix(q('2B2F5C'), (1, 1, 1), .35)); c.restore()
