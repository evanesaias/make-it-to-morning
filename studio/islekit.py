"""Widescreen set pieces for a small island far out (Long 12), part 1: nine kinds of light on a warm sea, the island Far Enough from the water, from the beach and from straight above, its lighthouse with a lamp that turns (`tower12`, `beam12`),
the keeper's house, palms that move, hermit crabs who live in anything (`crab12`: a shell, a tin can, a teacup, a light bulb ...), a bottle with a letter in it (`bottle12`), letters of palm leaves on the sand (`sign12`), a plane that can wiggle its wings, a ship, a rowboat, a life jacket.
Rooms, letters and people: roomkit12.py, pagekit.py, idakit.py. Use after `import widescreen`."""
from leapfolk import *
from mountain import once, Look, night, flick, grad

# ---------------- light ----------------
OC.update({
 'eve12':   dict(sky=('2C3A94', '7A55AC', 'E9748E', 'FFB07E', 'FFDFA0'), sea=('FFC596', 'D67C92', '6B5AA6', '2C3480', '161C54'), crest='FFEBC4', k=.86, tint='33276E', st=0, sand=('F6C79C', 'C98F8E'), leaf='3E8A74'),
 'dusk12':  dict(sky=('101A54', '34368A', '7E5AA4', 'D8829A', 'F6B79A'), sea=('C48EA6', '735C9C', '37407E', '18215A', '0D133C'), crest='F2CFD0', k=.70, tint='1C1E5A', st=.25, sand=('C79AA0', '86688E'), leaf='2F6E6E'),
 'night12': dict(sky=('040A26', '081A4C', '103A78', '1E62A0', '3C8CBC'), sea=('3A80B2', '17558C', '0C3264', '071C44', '040F2C'), crest='A6E4F6', k=.56, tint='0A1C4C', st=.45, sand=('7E90BA', '4A5A92'), leaf='1F5A6A'),
 'dark12':  dict(sky=('00020A', '020716', '050F2A', '0A1C44', '123058'), sea=('0F2A50', '081A3A', '040F26', '020816', '01040C'), crest='6F9AD6', k=.30, tint='050C22', st=1, sand=('343E64', '1C2342'), leaf='0E2A38'),
 'morn12':  dict(sky=('3FA6E4', '7CCBEE', 'B6E6EE', 'E9F6E2', 'FFF0CB'), sea=('D6F5E2', '7FDDD2', '35BBC4', '1488AC', '0B5C8A'), crest='FFFFFF', k=1.0, tint='1C5C86', st=0, sand=('FFEFC6', 'F2CB92'), leaf='4FAE62'),
 'noon12':  dict(sky=('1488DA', '3FB0EC', '82D2F4', 'BFEBF6', 'E8FAF4'), sea=('BDF6E4', '52DACE', '1FB4C2', '0D84AE', '0A5A8C'), crest='FFFFFF', k=1.0, tint='1C5C86', st=0, sand=('FFF4D2', 'F6D49C'), leaf='46B45C'),
 'storm12': dict(sky=('060A12', '101C28', '20343E', '3A545A', '58726F'), sea=('4F6E6C', '2A4A50', '153038', '0A1C26', '050F18'), crest='D4EDE6', k=.52, tint='0A1820', st=0, sand=('6C7A7C', '3E4A54'), leaf='1E4A48'),
 'gray12':  dict(sky=('7F93A8', '9FB1BE', 'BCC9CE', 'D8DDD8', 'EBE6D6'), sea=('CBD8D4', '93B0B4', '5D8492', '365C70', '203E54'), crest='F6FAF8', k=.86, tint='3E5468', st=0, sand=('E6D9BE', 'BFA98E'), leaf='5E8E72'),
 'dawn12':  dict(sky=('3A4CB0', '8A6AC0', 'E98AA6', 'FFB184', 'FFE6A6'), sea=('FFDDA4', 'F5A28E', 'A871A8', '4A4A9A', '232B70'), crest='FFF6D8', k=.94, tint='3A2F78', st=0, sand=('FFDDB0', 'E0A08E'), leaf='4C9A72'),
})
DAYS = ('morn12', 'noon12', 'gray12')
CORAL, CORAL_D, CREAM, ROOF = 'EF5A46', 'BC3A34', 'FFF4E2', 'E0503E'
class light12(light_): pass
def sk(tod, i): return rgb(OC[tod]['sky'][i])
def clouds12(c, t, hz, tod, seed=1, n=6, a=1.0, big=1.0):
    """Trade wind clouds: flat feet, all the same height, small ones near the horizon."""
    R = random.Random(seed); P = OC[tod]; lit = mix(rgb(P['crest']), (1, 1, 1), .35 if tod in DAYS else 0); low = mix(rgb(P['sky'][2]), rgb(P['sky'][3]), .5)
    for i in range(n):
        v = i / max(1, n - 1); w = lerp(150, 560, v) * R.uniform(.8, 1.25) * big; y = hz - lerp(34, 300, v ** 1.2) + R.uniform(-14, 14); x = (R.uniform(0, 2600) + t * lerp(3, 13, v)) % 2600 - 340; h = w * R.uniform(.20, .28)
        cloudbank(c, x, y, w, h, mix(low, lit, .45), a * (.95 if tod in DAYS else .7), seed * 9 + i); cloudbank(c, x + h * .2, y - h * .10, w * .86, h * .74, mix(low, lit, .92), a * (.95 if tod in DAYS else .55), seed * 9 + i)
def sky12(c, tod, hz, t=0.0, clouds=5, seed=1, a=1.0): sky3(c, tod, hz, t, tw=1.0 if OC[tod]['st'] > .3 else 0); (clouds12(c, t, hz, tod, seed, clouds, a) if clouds else None)
class Sea12(Water):
    """A warm lagoon: calm, with a pale strip near the sand."""
    def __init__(s, tod, hz=520, amp=.34, rows=9, **k): super().__init__(tod, hz=hz, amp=amp, rows=rows, **k)

# ---------------- the beam ----------------
PER12 = 6.0
def th12(t, ph=0.0): return 2 * math.pi * ((t + ph) / PER12 % 1.0)
def beam12(c, x, y, th, L_=2600, a=.55, w=.085, col='FFF3C6', flash=1.0, both=False):
    """The beam of a lamp that turns, seen from the side. th 0: to the right, pi/2: right at us, pi: to the left. Toward us it is short, wide and very bright."""
    q = rgb(col)
    for k in ((0, math.pi) if both else (0,)):
        dx, dz = math.cos(th + k), math.sin(th + k); near = (dz + 1) / 2; L2 = L_ * (.16 + .84 * abs(dx)); ex = x + (dx if abs(dx) > .02 else .02) * L2; hw = L_ * w * (.30 + 1.5 * near ** 1.5) * (.5 + .5 * abs(dx)); aa = a * (.45 + .55 * near)
        for m, b in ((1.0, .50), (.55, .55), (.20, .65)):
            g = cairo.LinearGradient(x, y, ex, y); g.add_color_stop_rgba(0, *q, aa * b); g.add_color_stop_rgba(.35, *q, aa * b * .55); g.add_color_stop_rgba(1, *q, 0); poly(c, [(x, y - 3), (ex, y - hw * m + dz * 26), (ex, y + hw * m + dz * 26), (x, y + 3)]); c.set_source(g); c.fill()
        f = max(0.0, dz) ** 10 * flash
        if f > .01: glow(c, x, y, 60 + 620 * f, q, min(.95, .9 * f)); glow(c, x, y, 40 + 150 * f, (1, 1, 1), min(1, f))
    glow(c, x, y, 95, q, .85)

# ---------------- the lighthouse, the house, the palms ----------------
def tower12(c, x, y, s, t=0.0, on=1.0, th=None, win=0.0, him=None, dark=0.0, num='36', beam=True, L_=2600, a=.55, lw=.011, hat=None, flash=1.0, door=0.0):
    """White, one red band with the number 36 in it. (x, y): its foot; s: from the foot to the lamp. on: the lamp. him: a function that draws somebody on the gallery at (0, 0), one unit = the height of the tower. Returns where the lamp is."""
    c.save(); c.translate(x, y); c.scale(s, s); ink = inkk(); T_ = lambda: sv(c, 'M-.150 .012 C-.126 -.30 -.108 -.62 -.100 -.880 L.100 -.880 C.108 -.62 .126 -.30 .150 .012 Z')
    T_(); fs(c, CREAM, lw); c.save(); T_(); c.clip(); c.rectangle(-.2, -.66, .4, .27); fl8(c, CORAL); c.rectangle(.035, -.95, .2, 1.0); fl8(c, '7E88B4', .30); c.rectangle(-.2, -.95, .115, 1.0); fl8(c, (1, 1, 1), .22)
    if num: text(c, num, -.004, -.468, .165, Q('FFF6E6'))
    c.restore(); T_(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    for yy in (-.27, -.77): rr(c, -.022, yy - .032, .044, .064, .020); fill_stroke(c, mix(Q('34406E'), rgb('FFD98A'), win), lw * .8, ink)
    rr(c, -.040, -.108, .080, .120, .040); fs(c, '2FA7A2', lw * .9)
    if door > .02: rr(c, -.034, -.102, .068 * door, .114, .02); fillc(c, mix(Q('1A2148'), rgb('FFD98A'), win))
    disc(c, .022, -.045, .006); fl8(c, 'FFD34E')
    sv(c, 'M-.132 -.880 L.132 -.880 L.150 -.918 L-.150 -.918 Z'); fs(c, '35406E', lw)
    lx, ly = 0, -1.0
    if on > .01: glow(c, 0, ly, .50, rgb('FFF0BE'), .55 * on)
    c.rectangle(-.074, -1.075, .148, .160); fill_stroke(c, mix(Q('4E6A98'), rgb('FFF6D2'), on), lw, ink)
    if on > .01: oval(c, 0, ly, .040, .058); fillc(c, (1, 1, 1), on)
    else: oval(c, 0, ly, .034, .050); fl8(c, 'A9C0DE', .75); [line(c, [(-.030, ly + q), (.030, ly + q)], .005, ink, .5) for q in (-.02, .0, .02)]
    [line(c, [(q, -1.075), (q, -.918)], lw * .62, ink) for q in (-.025, .025)]
    sv(c, 'M-.098 -1.070 C-.080 -1.165 .080 -1.165 .098 -1.070 Z'); fs(c, ROOF, lw); line(c, [(0, -1.14), (0, -1.205)], lw * 1.5, ink); disc(c, 0, -1.150, .017); fs(c, ROOF, lw * .8)
    if him: him(c)
    [line(c, [(q, -.918), (q, -.982)], lw * .62, ink) for q in (-.146, -.098, -.05, 0, .05, .098, .146)]; line(c, [(-.150, -.982), (.150, -.982)], lw * .95, ink); c.restore(); X, Y = x, y - s
    if on > .02 and beam: beam12(c, X, Y, th12(t) if th is None else th, L_, a * on, flash=flash)
    return X, Y
def house12(c, x, y, s, t=0.0, win=0.0, lw=.022, door=0.0, chim=True):
    """The keeper's house: one room, a red roof with a gutter, a pipe that goes into the ground. (x, y): the middle of its foot; s: its width."""
    with At(c, x, y, s):
        c.rectangle(-.44, -.40, .88, .42); fs(c, CREAM, lw); c.rectangle(.20, -.40, .24, .42); fl8(c, '7E88B4', .22)
        if chim: c.rectangle(.20, -.78, .11, .26); fs(c, 'B9563E', lw)
        sv(c, 'M-.54 -.38 L-.36 -.70 L.36 -.70 L.54 -.38 Z'); fs(c, ROOF, lw); [line(c, [(-.46 + .06 * k, -.46 - .08 * k), (.46 - .06 * k, -.46 - .08 * k)], lw * .5, inkk(), .30) for k in range(3)]
        line(c, [(-.55, -.375), (.55, -.375)], lw * 2.4, inkk()); line(c, [(-.55, -.375), (.55, -.375)], lw * 1.1, Q('8FA3C4')); line(c, [(.47, -.36), (.47, .01)], lw * 2.3, inkk()); line(c, [(.47, -.36), (.47, .01)], lw * 1.0, Q('8FA3C4'))
        rr(c, -.30, -.25, .19, .27, .03); fs(c, '2FA7A2', lw * .9); disc(c, -.15, -.11, .014); fl8(c, 'FFD34E')
        if door > .02: rr(c, -.295, -.245, .18 * door, .26, .02); fillc(c, mix(Q('1A2148'), rgb('FFD98A'), win))
        rr(c, .02, -.28, .22, .17, .02); fill_stroke(c, mix(Q('3E5486'), rgb('FFD98A'), win), lw * .9, inkk()); line(c, [(.13, -.28), (.13, -.11)], lw * .6, inkk()); line(c, [(.02, -.195), (.24, -.195)], lw * .6, inkk())
def palm12(c, x, y, h, lean=.18, seed=1, t=0.0, wind=1.0, nuts=True, lw=None, face=1):
    """A palm. (x, y): its foot; h: its height; lean: how far its head is over to one side."""
    R = random.Random(seed); lw = lw or h * .012; sway = .022 * math.sin(t * 1.3 + seed) * wind + .05 * max(0, wind - 1); tx, ty = x + face * h * (lean + sway), y - h; mx, my = x + face * h * (lean * .22), y - h * .55; n = 14; P = []
    for i in range(n + 1): v = i / n; P.append(((1 - v) ** 2 * x + 2 * v * (1 - v) * mx + v * v * tx, (1 - v) ** 2 * y + 2 * v * (1 - v) * my + v * v * ty))
    wd = lambda v: h * lerp(.040, .022, v); L1 = [(p[0] - wd(i / n), p[1]) for i, p in enumerate(P)]; R1 = [(p[0] + wd(i / n), p[1]) for i, p in enumerate(P)]; poly(c, L1 + R1[::-1]); fs(c, 'B98A62', lw); [line(c, [(P[i][0] - wd(i / n) * .9, P[i][1]), (P[i][0] + wd(i / n) * .8, P[i][1] + h * .006)], lw * .55, inkk(), .45) for i in range(1, n)]
    G = OC_LEAF(); fr = [(-2.75, .56), (-2.25, .60), (-.40, .60), (-.88, .60), (-3.30, .50), (.16, .52), (-1.95, .50), (-1.20, .52), (-1.57, .42)]
    for j, (a0, L0) in enumerate(fr):
        a = a0 + .045 * math.sin(t * (1.5 + .2 * j) + j * 1.7) * wind + (.20 * (wind - 1) if wind > 1 else 0); L_ = h * L0 * R.uniform(.92, 1.06); dx, dy = math.cos(a), math.sin(a); droop = L_ * (.34 + .16 * abs(dx)); Q_ = []
        for i in range(10): v = i / 9; Q_.append((tx + dx * L_ * v, ty + dy * L_ * v + droop * v * v))
        up, dn = [], []
        for i, p in enumerate(Q_):
            v = i / 9; w = h * .070 * math.sin(math.pi * min(1, v * .92 + .06)) ** .7; q0, q1 = Q_[max(0, i - 1)], Q_[min(9, i + 1)]; an = math.atan2(q1[1] - q0[1], q1[0] - q0[0]); nx, ny = -math.sin(an), math.cos(an); s_ = 1 if ny > 0 else -1
            up.append((p[0] - nx * w * .42 * s_, p[1] - ny * w * .42 * s_)); dn.append((p[0] + nx * w * s_, p[1] + ny * w * s_))
            if 0 < i < 9: m = Q_[i]; dn.append((lerp(m[0], Q_[i + 1][0], .42) + nx * w * .38 * s_, lerp(m[1], Q_[i + 1][1], .42) + ny * w * .38 * s_))
        poly(c, up + dn[::-1]); fs(c, mix(rgb(G), INK, .16 * (j % 3)) if j != 3 else mix(rgb(G), (1, 1, .7), .12), lw); line(c, Q_, lw * .6, inkk(), .5)
    if nuts: [(disc(c, tx + q * h, ty + h * w, h * .030), fs(c, '8A5A3C', lw * .9)) for q, w in ((-.035, .030), (.030, .036), (.0, .058))]
_leaf = ['46B45C']
def OC_LEAF(): return _leaf[0]

# ---------------- hermit crabs ----------------
HOMES = ('shell', 'can', 'cup', 'shell2', 'bulb', 'cap', 'bucket', 'shell3', 'shoe', 'dice')
def home12(c, kind, lw):
    """What a crab lives in, about one unit wide, its opening on the right, its foot at y 0."""
    if kind.startswith('shell'):
        col, d2 = {'shell': ('E8B07A', 'B8744A'), 'shell2': ('B9A6E0', '7E68B8'), 'shell3': ('F2A6A6', 'C46A78')}[kind]; sv(c, 'M.34 -.06 C.40 -.40 .16 -.72 -.20 -.70 C-.56 -.68 -.70 -.40 -.60 -.20 C-.52 -.02 -.20 .0 .34 -.06 Z'); fs(c, col, lw); curve(c, 'M.24 -.12 C.24 -.40 .06 -.58 -.20 -.56 C-.44 -.54 -.52 -.32 -.40 -.22 C-.28 -.14 -.10 -.24 -.18 -.36', lw * .9, d2)
    elif kind == 'can': rr(c, -.52, -.66, .72, .62, .05); fs(c, 'C9D2E4', lw); c.rectangle(-.52, -.52, .72, .34); fs(c, 'E8483E', lw * .7); text(c, 'BEANS', -.16, -.29, .20, Q('FFF6E6'))
    elif kind == 'cup': sv(c, 'M-.56 -.68 L.26 -.68 C.26 -.24 .10 -.04 -.14 -.04 C-.40 -.04 -.56 -.24 -.56 -.68 Z'); fs(c, 'F7F9FF', lw); c.new_path(); c.arc(-.60, -.44, .14, math.pi * .4, math.pi * 1.7); c.set_source_rgb(*inkk()); c.set_line_width(lw * 1.3); c.stroke(); line(c, [(-.53, -.50), (.22, -.50)], lw * .9, Q('4A8AE0'))
    elif kind == 'bulb': disc(c, -.24, -.38, .33); fs(c, 'FFF3B8', lw); rr(c, .04, -.52, .26, .30, .05); fs(c, 'AEB8CC', lw * .8); [line(c, [(.10 + .07 * k, -.51), (.10 + .07 * k, -.23)], lw * .5, inkk(), .6) for k in range(3)]; curve(c, 'M-.10 -.38 L-.22 -.30 L-.26 -.46 L-.36 -.34', lw * .6, 'E08A3C')
    elif kind == 'cap': sv(c, 'M-.50 -.06 L-.44 -.44 L.16 -.44 L.22 -.06 Z'); fs(c, '3FA7E8', lw); [line(c, [(-.40 + .13 * k, -.40), (-.44 + .145 * k, -.10)], lw * .6, inkk(), .5) for k in range(5)]
    elif kind == 'bucket': sv(c, 'M-.54 -.70 L.26 -.70 L.16 -.04 L-.44 -.04 Z'); fs(c, 'FFC93A', lw); line(c, [(-.52, -.58), (.24, -.58)], lw * .8, inkk(), .6); curve(c, 'M-.52 -.70 C-.40 -1.02 .12 -1.02 .24 -.70', lw * 1.1, '161832')
    elif kind == 'shoe': sv(c, 'M-.56 -.62 L-.22 -.64 C-.18 -.44 .02 -.40 .26 -.32 C.38 -.28 .38 -.06 .28 -.04 L-.54 -.04 Z'); fs(c, 'E8628A', lw); line(c, [(-.54, -.09), (.31, -.09)], lw * 1.6, Q('FFF6E6')); [line(c, [(-.20 + .10 * k, -.44 + .03 * k), (-.12 + .10 * k, -.36 + .03 * k)], lw * .7, Q('FFF6E6')) for k in range(3)]
    elif kind == 'dice': rr(c, -.48, -.66, .62, .62, .10); fs(c, 'FFF6E6', lw); [(disc(c, -.17 + a * .16, -.35 + b * .16, .055), fl8(c, '161832')) for a, b in ((-1, -1), (1, 1), (0, 0), (1, -1), (-1, 1))]
def crab12(c, x, y, s, t=0.0, i=0, face=1, look=(.4, 0), walk=0.0, blink=0.0, home=None, mood='calm', claw=0.0, lw=.055, tilt=0.0, hide=0.0):
    """One of the nineteen. (x, y): the sand under it; s: about its width. claw: 0..1 raises the front claw; hide: only its eyes look out."""
    kind = home or HOMES[i % len(HOMES)]; p = t * 13 * walk + i; col, cd = ('F2703E', 'C24A2A') if i % 3 else ('E8566A', 'B0384E')
    with At(c, x, y - abs(math.sin(p)) * s * .03 * (walk > 0), s, tilt, face):
        for k in range(3): q = math.sin(p + k * 2.1) * .06 * (walk > 0); line(c, [(.20 + .10 * k, -.18), (.32 + .13 * k + q, -.16), (.34 + .14 * k + q, .0)], .085 * (1 - .5 * hide), inkk()); line(c, [(.20 + .10 * k, -.18), (.32 + .13 * k + q, -.16), (.34 + .14 * k + q, -.01)], .035, Q(cd))
        ex = .40 - .22 * hide
        for k in (-1, 1): line(c, [(ex + k * .055, -.24), (ex + .04 + k * .10, -.52 + .24 * hide)], .062, inkk()); line(c, [(ex + k * .055, -.24), (ex + .04 + k * .10, -.52 + .24 * hide)], .026, Q(col))
        oval(c, .30 - .1 * hide, -.22, .20 * (1 - .4 * hide), .16); fs(c, col, lw); home12(c, kind, lw)
        for k in (-1, 1):
            px, py = ex + .04 + k * .10, -.56 + .24 * hide; disc(c, px, py, .092); fill_stroke(c, (1, 1, 1) if AMB[0] > .4 else mix((1, 1, 1), AMB[1], .25), lw * .75, inkk())
            if blink > .6: line(c, [(px - .07, py), (px + .07, py)], lw * .8, inkk())
            else: disc(c, px + look[0] * .034, py + look[1] * .034, .044); fillc(c, inkk())
            if mood == 'sad': line(c, [(px - k * .09, py - .15), (px + k * .07, py - .11)], lw * .7, inkk())
            elif mood == 'cross': line(c, [(px - k * .10, py - .055), (px + k * .09, py - .150)], lw * 1.1, inkk())
        if hide < .5:
            for k, (qx, qy) in enumerate(((.62, -.12), (.52, -.10))): yy = qy - .42 * claw * (k == 0); line(c, [(.40, -.18), (qx - .02, yy)], .10, inkk()); line(c, [(.40, -.18), (qx - .02, yy)], .045, Q(col)); oval(c, qx + .07, yy - .02, .12, .085, -.3 - .9 * claw * (k == 0)); fs(c, col, lw); line(c, [(qx + .06, yy - .03), (qx + .19, yy - .06 - .08 * claw)], lw * .7, inkk())
def crabs12(c, t, P, **k):
    """Several of them: P = [(x, y, size, number, face), ...]"""
    for x, y, s, i, f in P: crab12(c, x, y, s, t, i, f, **k)

# ---------------- the bottle ----------------
def bottle12(c, x, y, s, rot=0.0, letter=1.0, cork=1.0, label=True, lw=.045, a=1.0, wet=0.0, full=0.0, fat=0.0):
    """Lying or standing, its length is s. rot 0: standing, its foot at (x, y + s / 2). letter: the roll of paper in it; full: lemonade; fat: so many sheets that it is stuffed."""
    if a < .01: return
    c.push_group() if a < .99 else None
    with At(c, x, y, s, rot):
        B_ = lambda: sv(c, 'M-.070 -.40 L-.070 -.24 C-.075 -.14 -.180 -.10 -.180 .06 L-.180 .44 C-.180 .49 -.150 .50 -.120 .50 L.120 .50 C.150 .50 .180 .49 .180 .44 L.180 .06 C.180 -.10 .075 -.14 .070 -.24 L.070 -.40 Z')
        B_(); fillc(c, Q('BFEFD8'), .55); c.save(); B_(); c.clip()
        if full > .01: c.rectangle(-.2, .47 - .50 * full, .4, .6); fl8(c, 'FFE36A', .92)
        if letter > .01:
            w = .062 + .075 * fat; rr(c, -w, -.20, 2 * w, .62, .02); fs(c, 'FBF6EA', lw * .55); [line(c, [(-w * .9, -.12 + .10 * k), (w * .9, -.09 + .10 * k)], lw * .5, Q('5B7FE0'), .55) for k in range(5)]; (line(c, [(-w * 1.02, .10), (w * 1.02, .10)], .030, Q('E8354A')) if not fat else None)
        c.restore()
        if label: rr(c, -.180, .16, .360, .22, .01); fs(c, 'FFD94A', lw * .7); text(c, 'LEMONADE', 0, .295, .072, Q('C24A2A'))
        B_(); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); line(c, [(-.125, .02), (-.125, .12)], lw * .8, (1, 1, 1), .85); line(c, [(-.035, -.36), (-.035, -.25)], lw * .6, (1, 1, 1), .8)
        rr(c, -.088, -.435, .176, .055, .02); fill_stroke(c, Q('9FD8C0'), lw * .7, inkk())
        if cork > .01: dy = -.30 * (1 - cork); rr(c, -.060, -.525 + dy, .120, .110, .02); fs(c, 'D9A46A', lw * .75)
    if a < .99: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)

# ---------------- the island from the water ----------------
PALMS12 = ((-560, -34, 330, .26, 1, -1), (-450, -46, 410, .16, 4, 1), (560, -30, 300, .22, 7, 1))
def isle12(c, x, y, s, t=0.0, tod='night12', on=1.0, th=None, win=0.0, wind=1.0, him=None, front=None, sign=True, beam=True, a=.55, tower_him=None, over=0.0, house=True, L_=2600, flash=1.0, door=0.0, crabs=0):
    """Far Enough. (x, y): the middle of its water line; s: 1.0 is an island 1,500 pixels wide. over: 0..1 the sea stands higher (storm). Returns where the lamp is."""
    P = OC[tod]; _leaf[0] = P['leaf']; X = lambda q: x + q * s
    with light12(tod):
        with At(c, x, y, s):
            sv(c, 'M-770 26 C-700 -10 -640 -22 -520 -40 C-360 -72 -180 -84 40 -86 C260 -86 420 -66 560 -36 C660 -16 730 0 780 26 Z'); g = cairo.LinearGradient(0, -90, 0, 30); g.add_color_stop_rgb(0, *rgb(P['sand'][0])); g.add_color_stop_rgb(1, *rgb(P['sand'][1])); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*inkk()); c.set_line_width(7); c.stroke()
            for q, w in ((-260, 120), (300, 90), (-60, 70)): curve(c, f'M{q - w} -58 C{q - w * .4} -66 {q + w * .4} -66 {q + w} -56', 5, P['sand'][1], .9, 1.0)
            for qx, qy, w, h in ((690, 14, 62, 44), (640, 10, 40, 30), (-706, 16, 44, 30), (742, 22, 30, 22)): sv(c, f'M{qx - w} {qy + 8} C{qx - w} {qy - h * .8} {qx - w * .3} {qy - h * 1.2} {qx + w * .2} {qy - h} C{qx + w * .8} {qy - h * .8} {qx + w} {qy - h * .2} {qx + w} {qy + 8} Z'); fs(c, '7C80A0', 6)
            for i in range(17): R = random.Random(i); q = -500 + 63 * i + R.uniform(-20, 20); yy = -48 - 34 * math.cos((q) / 560 * 1.3) + 6; [line(c, [(q + k * 5, yy + 4), (q + k * 11 + 3 * math.sin(t * 1.7 + i) * wind, yy - R.uniform(16, 26))], 5, Q(P['leaf'], 1.0)) for k in (-1, 0, 1)]
            [palm12(c, px, py, h, ln_, sd, t, wind, face=f) for px, py, h, ln_, sd, f in PALMS12[:2]]
            if house: house12(c, 30, -74, 230, t, win, door=door)
            if sign: board12(c, -236, -70, 118, 'FAR|ENOUGH')
        X0, Y0 = x + 268 * s, y - 72 * s; lamp = tower12(c, X0, Y0, 560 * s, t, on, th, win, tower_him, beam=False)
        with At(c, x, y, s):
            [palm12(c, px, py, h, ln_, sd, t, wind, face=f) for px, py, h, ln_, sd, f in PALMS12[2:]]
            if crabs: [crab12(c, -420 + 46 * i + 8 * math.sin(i * 5), -30 - 24 * math.cos((-420 + 46 * i) / 560), 44, t + i * .3, i, 1, blink=1.0 if (t + i * .7) % 3.3 < .12 else 0) for i in range(crabs)]
            if him: him(c)
    if on > .02 and beam: beam12(c, *lamp, th12(t) if th is None else th, L_, a * on, flash=flash)
    if front: front(c)
    return lamp
def board12(c, x, y, s, words, rot=-.03, post=True, col='C98F58', tcol='FFF6E6', lw=.045, size=.27):
    """A wooden sign on a post. words: rows with | between them."""
    rows = words.split('|'); h = .30 * len(rows) + .16; w = max(tw(q, 100) / 100 for q in rows) * size * 1.0 + .22
    with At(c, x, y, s, rot):
        if post: rr(c, -.055, -.60, .11, .64, .02); fs(c, 'A06C42', lw)
        rr(c, -w / 2, -.55 - h, w, h, .05); fs(c, col, lw); [line(c, [(-w / 2 + .05, -.55 - h * q), (w / 2 - .06, -.55 - h * q + .01)], lw * .4, inkk(), .22) for q in (.33, .7)]
        for i, q in enumerate(rows): text(c, q, 0, -.55 - h + .30 * i + .33, size, Q(tcol), stroke=.0)
def ship12(c, x, y, s, t=0.0, face=1, lit=1.0, col='2E3B66', lw=.012):
    """A freighter, far out, with its lights on. (x, y): its water line; s: its length."""
    with At(c, x, y, s, .006 * math.sin(t * .8), face):
        sv(c, 'M-.50 -.10 L.50 -.13 L.43 .02 L-.44 .02 Z'); fs(c, col, lw); line(c, [(-.46, -.012), (.445, -.018)], lw * 1.6, Q('C24A3C'))
        for i, q in enumerate((-.10, .01, .12, .23)): rr(c, q, -.19 - .03 * (i % 2), .095, .085 + .03 * (i % 2), .006); fs(c, ('C96A4A', '4A8AB0', 'D9A84A', '6A9A6A')[i], lw * .8)
        rr(c, -.42, -.30, .19, .20, .012); fs(c, 'E9EDF6', lw); rr(c, -.44, -.345, .23, .060, .012); fs(c, 'F7F9FF', lw); rr(c, -.36, -.44, .07, .10, .008); fs(c, 'E0503E', lw * .9)
        for k in range(4): c.rectangle(-.415 + .052 * k, -.332, .036, .034); fillc(c, mix(Q('4A5A86'), rgb('FFE9A0'), lit))
        for k in range(3): disc(c, -.38 + .055 * k, -.22, .012); fillc(c, mix(Q('4A5A86'), rgb('FFE9A0'), lit))
        line(c, [(.36, -.12), (.36, -.26)], lw, inkk())
        if lit > .1: glow(c, .36, -.27, .10, rgb('FFFFFF'), .8 * lit); glow(c, -.325, -.32, .22, rgb('FFE9A0'), .45 * lit)
def dinghy12(c, x, y, s, t=0.0, rot=0.0, who=None, broken=0.0, oars=1.0, lw=.022, col='4FB6C4', phase=0.0, face=1):
    """His rowboat. who(c) draws somebody in it, in units of its length, sitting on (0, -.10)."""
    with At(c, x, y, s, rot, face):
        if who: c.save(); c.rectangle(-3, -4, 6, 4.0); c.clip(); who(c); c.restore()      # nothing hangs out below the hull
        sv(c, 'M-.50 -.17 C-.30 -.12 .28 -.12 .52 -.21 C.48 -.04 .40 .07 .24 .09 L-.32 .09 C-.44 .06 -.49 -.05 -.50 -.17 Z'); fs(c, col, lw); line(c, [(-.49, -.155), (-.30, -.118), (0, -.108), (.28, -.128), (.51, -.195)], lw * 2.4, inkk()); line(c, [(-.49, -.155), (-.30, -.118), (0, -.108), (.28, -.128), (.51, -.195)], lw * 1.2, Q('F6E2B8')); curve(c, 'M-.46 -.06 C-.20 -.01 .20 -.02 .47 -.09', lw * .6, '161832', .5)
        if broken > .05: poly(c, [(-.10, .10), (-.04, -.02), (.02, .03), (.08, -.04), (.13, .02), (.17, .10)]); fillc(c, Q('1A2148')); poly(c, [(-.10, .10), (-.04, -.02), (.02, .03), (.08, -.04), (.13, .02), (.17, .10)], False); c.set_source_rgb(*inkk()); c.set_line_width(lw * .8); c.stroke()
        if oars: a = .5 * math.sin(phase); line(c, [(-.02, -.20), (-.20 + .10 * a, .16 + .05 * math.cos(phase))], lw * 2.0, inkk()); line(c, [(-.02, -.20), (-.20 + .10 * a, .16 + .05 * math.cos(phase))], lw * .9, Q('E0B57A')); oval(c, -.215 + .11 * a, .19 + .05 * math.cos(phase), .030, .070, .4); fs(c, 'E0B57A', lw * .8)
def vest12(c, sh, hip, w, col='FF8A2E'):
    """A life jacket over the body of a small figure (for hero(): draw it with hero_v12)."""
def plane12(c, x, y, s, t=0.0, roll=0.0, face=1, lw=.016, lights=0.0):
    """The plane from the side and a little from below, white with an orange stripe. roll: it wiggles its wings (radians)."""
    with At(c, x, y, s, 0, face):
        r = math.sin(roll)
        poly(c, [(-.02, -.02), (.10, -.02), (-.06, .30 * (.55 + .9 * r) + .02), (-.17, .30 * (.55 + .9 * r) + .02)]) if r > -.6 else None
        sv(c, 'M-.10 -.03 L.10 -.03 L-.02 %.3f L-.12 %.3f Z' % (-.34 * (.55 - .9 * r), -.34 * (.55 - .9 * r))); fs(c, 'DDE4F2', lw)
        for k in (.42, .78): disc(c, lerp(.08, -.03, k), -.34 * (.55 - .9 * r) * k - .01, .026); fs(c, 'B9C4DC', lw * .7)
        sv(c, 'M-.50 -.05 C-.30 -.085 .28 -.095 .42 -.07 C.52 -.05 .53 .01 .44 .035 C.30 .07 -.20 .06 -.50 -.01 Z'); fs(c, 'F9FBFF', lw); sv(c, 'M.15 -.085 L.23 -.088 L.17 .058 L.09 .060 Z'); fl8(c, 'FF6A2E'); sv(c, 'M.25 -.088 L.275 -.088 L.215 .056 L.19 .057 Z'); fl8(c, '2F62C4')
        sv(c, 'M-.50 -.04 L-.58 -.24 L-.47 -.24 L-.36 -.065 Z'); fs(c, 'FF6A2E', lw); sv(c, 'M-.48 -.03 L-.60 .02 L-.52 .03 L-.38 .0 Z'); fs(c, 'DDE4F2', lw * .9)
        rr(c, .36, -.062, .09, .042, .018); fs(c, '35406E', lw * .8); [(disc(c, -.26 + .075 * k, -.022, .012), fl8(c, '35406E')) for k in range(5)]
        poly(c, [(-.02, .02), (.12, .02), (-.04, .36 * (.50 + .9 * r) + .04), (-.16, .36 * (.50 + .9 * r) + .04)]); fs(c, 'EEF2FA', lw)
        for k in (.42, .78): px, py = lerp(.08, -.05, k), .02 + (.34 * (.50 + .9 * r) + .02) * k; disc(c, px + .02, py, .030); fs(c, 'C9D3E8', lw * .7); oval(c, px + .055, py, .010, .055 * (.5 + .5 * abs(math.sin(t * 40 + k * 9)))); fillc(c, (1, 1, 1), .55)
        if lights > .05: glow(c, -.56, -.22, .10, rgb('FF4A3E'), lights * (.5 + .5 * math.sin(t * 6)))
def planetop12(c, x, y, s, rot=0.0, shadow=False, a=1.0, bank=0.0):
    """The plane from straight above, or only its shadow."""
    with At(c, x, y, s, rot):
        w = .5 * math.cos(bank); S_ = 'M.50 0 C.48 -.05 .40 -.055 .22 -.055 L.10 -.055 L-.04 -%.3f L-.14 -%.3f L-.08 -.05 L-.36 -.038 L-.46 -.17 L-.53 -.17 L-.50 0 L-.53 .17 L-.46 .17 L-.36 .038 L-.08 .05 L-.14 %.3f L-.04 %.3f L.10 .055 L.22 .055 C.40 .055 .48 .05 .50 0 Z' % (w, w, w, w); sv(c, S_)
        if shadow: fillc(c, (.02, .10, .22), a); return
        fs(c, 'F9FBFF', .014); c.rectangle(.12, -.053, .07, .106); fl8(c, 'FF6A2E'); [(disc(c, .02 - .06 * abs(k) * 2, k * w * 1.4, .022), fs(c, 'C9D3E8', .010)) for k in (-.55, -.30, .30, .55)]; rr(c, .36, -.032, .07, .064, .02); fs(c, '35406E', .01)

# ---------------- from straight above ----------------
def frond12(c, x, y, L_, rot, col='46B45C', lw=2.6, k=1.0, w=.17, seed=0):
    """One palm leaf that lies on the sand. (x, y): its middle; L_: its length."""
    if k < .02: return
    R = random.Random(seed); L_ *= k; n = 11; up, dn = [], []
    with At(c, x, y, 1, rot):
        for i in range(n + 1):
            v = i / n; xx = -L_ / 2 + L_ * v; yy = L_ * .035 * math.sin(v * math.pi); ww = L_ * w * math.sin(math.pi * min(1, .10 + v * .9)) ** .75 * R.uniform(.85, 1.1)
            up.append((xx, yy - ww)); up.append((xx + L_ / n * .55, yy - ww * .35)); dn.append((xx, yy + ww)); dn.append((xx + L_ / n * .55, yy + ww * .35))
        c.save(); c.translate(3, 7); poly(c, up + dn[::-1]); fillc(c, (.45, .30, .18), .30); c.restore(); poly(c, up + dn[::-1]); fs(c, col, lw); line(c, [(-L_ / 2, 0), (-L_ / 4, L_ * .024), (L_ / 4, L_ * .024), (L_ / 2, 0)], lw * 1.1, inkk(), .55)
STROKES = {'H': [((0, 0), (0, 1)), ((.62, 0), (.62, 1)), ((0, .5), (.62, .5))], 'E': [((0, 0), (0, 1)), ((0, 0), (.56, 0)), ((0, .5), (.48, .5)), ((0, 1), (.56, 1))], 'L': [((0, 0), (0, 1)), ((0, 1), (.56, 1))],
           'O': [((.06, .30), (.32, 0)), ((.34, 0), (.62, .30)), ((.62, .32), (.62, .68)), ((.62, .70), (.34, 1)), ((.32, 1), (.06, .70)), ((.04, .68), (.04, .32))], 'P': [((0, 0), (0, 1)), ((0, .02), (.46, .04)), ((.52, .06), (.52, .48)), ((.46, .52), (0, .54))]}
def leafletter12(c, ch, x, y, h, k=1.0, seed=0, gone=0.0, drift=(0, 0), turn=0.0, col='46B45C', only=None):
    """A letter of palm leaves, h high, its upper left corner at (x, y). k: how much of it lies there already (stroke by stroke); gone: the water takes it."""
    S_ = STROKES[ch]; n = len(S_)
    for i, (a, b) in enumerate(S_):
        if only is not None and i not in only: continue
        kk = clamp(k * n - i)
        if kk < .02 or gone > .98: continue
        ax, ay, bx, by = x + a[0] * h, y + a[1] * h, x + b[0] * h, y + b[1] * h; L_ = math.hypot(bx - ax, by - ay); rot = math.atan2(by - ay, bx - ax); m = max(1, round(L_ / (h * .50))); R = random.Random(seed * 13 + i)
        for j in range(m):
            v = (j + .5) / m; g = gone ** 1.4; px = lerp(ax, bx, v) + drift[0] * g * R.uniform(.6, 1.4); py = lerp(ay, by, v) + drift[1] * g * R.uniform(.6, 1.4); frond12(c, px, py, L_ / m * 1.16, rot + R.uniform(-.06, .06) + turn * g * R.uniform(-2, 2), mix(rgb(col), (1, 1, .6), R.uniform(0, .16)), 3.0, kk * (1 - .55 * g), .20, seed * 7 + i * 3 + j)
def top12(c, t, tod='noon12', cam=(0, 0, 1.0), wave=0.0, on=0.0, front=None, sand_only=False, sun_=1.0, reef=True, rot=0.0):
    """The island from straight above. World: the middle of the island is (0, 0), it is about 1,900 wide and 1,150 high; the beach with room for five letters is the lower half. wave: 0..1 how far the water comes up the beach. cam: x, y, zoom."""
    P = OC[tod]; deep, mid, shal = rgb(P['sea'][3]), rgb(P['sea'][2]), rgb(P['sea'][1]); c.set_source_rgb(*deep); c.paint()
    def blob(k, dy=0.0, w=0.0, ph=0.0):
        n = 40; A = []
        for i in range(n):
            a = i / n * 2 * math.pi; r = 1 + .055 * math.sin(3 * a + 1.1) + .035 * math.sin(5 * a + 2.0) + w * math.sin(9 * a + ph); A.append((950 * k * r * math.cos(a), 575 * k * r * math.sin(a) + dy))
        m = [((A[i][0] + A[(i + 1) % n][0]) / 2, (A[i][1] + A[(i + 1) % n][1]) / 2) for i in range(n)]; c.new_path(); c.move_to(*m[-1])
        for i in range(n): p0 = m[i - 1]; p1 = A[i]; p2 = m[i]; c.curve_to(p0[0] + 2 / 3 * (p1[0] - p0[0]), p0[1] + 2 / 3 * (p1[1] - p0[1]), p2[0] + 2 / 3 * (p1[0] - p2[0]), p2[1] + 2 / 3 * (p1[1] - p2[1]), *p2)
        c.close_path()
    with light12(tod), Look(c, *cam, rot=rot):
        R = random.Random(4)
        for i in range(150):      # small strokes on the deep water
            x, y = R.uniform(-3600, 3600), R.uniform(-2200, 2200); q = R.uniform(24, 90); d = 14 * math.sin(t * R.uniform(.5, 1.1) + i); line(c, [(x - q + d, y), (x - q * .3 + d, y - 7), (x + q * .3 + d, y - 7), (x + q + d, y)], 6, mix(deep, rgb(P['crest']), .35), .30 + .25 * math.sin(t * 1.3 + i * 2))
        for k, col, a in ((1.62, mix(deep, mid, .5), 1), (1.44, mid, 1), (1.26, mix(mid, shal, .6), 1), (1.13, shal, 1)): blob(k, 0, .012, t * .6 + k * 5); fillc(c, col, a)
        if reef:
            for i in range(34): a = i / 34 * 2 * math.pi + .1; rr_ = R.uniform(1.34, 1.52); oval(c, 950 * rr_ * math.cos(a), 575 * rr_ * math.sin(a), R.uniform(26, 58), R.uniform(16, 34), R.uniform(-.6, .6)); fillc(c, mix(mid, rgb('5A4A6A'), .55), .75)
        blob(1.0); g = cairo.RadialGradient(0, -60, 100, 0, 0, 1000); g.add_color_stop_rgb(0, *rgb(P['sand'][0])); g.add_color_stop_rgb(1, *mix(rgb(P['sand'][0]), rgb(P['sand'][1]), .8)); c.set_source(g); c.fill()
        for i in range(260): a, q = R.uniform(0, 6.28), R.random() ** .5 * .93; disc(c, 950 * q * math.cos(a), 575 * q * math.sin(a), R.uniform(1.5, 4.5)); fillc(c, rgb(P['sand'][1]), .55)
        if front: front(c, 'sand')
        # the water that runs up the beach and back: a ring that closes in from below
        w = wave; c.save(); blob(1.02); c.clip(); c.push_group(); c.set_source_rgba(*shal, .72); c.paint(); c.set_operator(cairo.OPERATOR_DEST_OUT); blob(.975 - .06 * w, -330 * w, .010, t * 1.6); c.set_source_rgba(0, 0, 0, 1); c.fill(); c.set_operator(cairo.OPERATOR_OVER); gg = c.pop_group(); c.set_source(gg); c.paint(); c.restore()
        blob(.975 - .06 * w, -330 * w, .010, t * 1.6); c.save(); c.set_source_rgba(1, 1, 1, .92 if AMB[0] > .5 else .45); c.set_line_width(13); c.stroke(); c.restore()
        if not sand_only:
            for x, y, r, sd in ((-560, -250, 150, 1), (-430, -330, 175, 4), (640, -230, 140, 7)):
                _crown12(c, x, y, r, sd, t, P['leaf'], sun_)
            c.save(); c.translate(34, 40); c.rectangle(-40, -330, 230, 170); fillc(c, (.30, .22, .20), .26 * sun_); c.restore(); c.rectangle(-40, -330, 230, 170); fs(c, ROOF, 7); line(c, [(-40, -245), (190, -245)], 7, inkk()); [line(c, [(-40, -330 + 28 * k), (190, -330 + 28 * k)], 2.5, inkk(), .30) for k in range(1, 6)]; rr(c, 130, -306, 34, 34, 4); fs(c, 'B9563E', 6)
            tx, ty = 330, -250; c.save(); c.translate(tx, ty); c.rotate(.62); c.rectangle(0, -66, 520 * sun_, 132); fillc(c, (.30, .22, .20), .22 * sun_); disc(c, 520 * sun_, 0, 66); fillc(c, (.30, .22, .20), .22 * sun_); c.restore(); disc(c, tx, ty, 96); fs(c, CREAM, 8); disc(c, tx, ty, 74); fs(c, '35406E', 7); disc(c, tx, ty, 52); fill_stroke(c, mix(Q('8FA3C4'), rgb('FFF6D2'), on), 6, inkk()); [line(c, [(tx, ty), (tx + 50 * math.cos(a), ty + 50 * math.sin(a))], 4, inkk()) for a in (i * math.pi / 3 for i in range(6))]; disc(c, tx, ty, 26); fs(c, ROOF, 6)
            if on > .02:
                a = th12(t); L_ = 3400; g = cairo.LinearGradient(tx, ty, tx + L_ * math.cos(a), ty + L_ * math.sin(a)); g.add_color_stop_rgba(0, 1, .95, .74, .75 * on); g.add_color_stop_rgba(.4, 1, .95, .74, .34 * on); g.add_color_stop_rgba(1, 1, .95, .74, 0); poly(c, [(tx, ty), (tx + L_ * math.cos(a - .10), ty + L_ * math.sin(a - .10)), (tx + L_ * math.cos(a + .10), ty + L_ * math.sin(a + .10))]); c.set_source(g); c.fill(); glow(c, tx, ty, 260, rgb('FFF3C6'), .9 * on)
        if front: front(c, 'top')
def _crown12(c, x, y, r, seed, t, leaf, sun_=1.0):
    R = random.Random(seed); n = 9
    for sh in (1, 0):
        if sh and sun_ < .05: continue
        for i in range(n):
            a = i / n * 2 * math.pi + seed + .03 * math.sin(t * 1.4 + i); L_ = r * R.uniform(.92, 1.12); c.save(); c.translate(x + 30 * sh, y + 36 * sh); c.rotate(a); up, dn = [], []
            for j in range(8): v = j / 7; ww = r * .17 * math.sin(math.pi * min(1, .12 + v * .88)) ** .8; up += [(L_ * v, -ww), (L_ * v + L_ * .07, -ww * .42)]; dn += [(L_ * v, ww), (L_ * v + L_ * .07, ww * .42)]
            poly(c, up + dn[::-1]); (fillc(c, (.30, .22, .20), .24 * sun_) if sh else (fs(c, mix(rgb(leaf), INK, .12 * (i % 3)), 5), line(c, [(0, 0), (L_, 0)], 4, inkk(), .45))); c.restore()
    disc(c, x, y, r * .10); fs(c, '8A5A3C', 5)
def topman12(c, x, y, s, rot=0.0, arms=(0.0, 0.0), look=0.0, carry=False):
    """He from straight above: a cap, two shoulders, two mittens, a yellow pack."""
    with At(c, x, y, s, rot):
        c.save(); c.translate(.16, .20); oval(c, 0, 0, .50, .36); fillc(c, (.30, .22, .20), .28); c.restore(); rr(c, -.26, .10, .52, .34, .10); fs(c, SUN, .05)
        for k, a in zip((-1, 1), arms): hx, hy = k * (.44 + .10 * a), -.10 - .55 * a; line(c, [(k * .30, .04), (hx, hy)], .22, inkk()); line(c, [(k * .30, .04), (hx, hy)], .13, Q(TEAL)); disc(c, hx, hy, .12); fs(c, EMBER, .05)
        oval(c, 0, .04, .40, .24); fs(c, TEAL, .05)
        with At(c, 0, 0, 1, look): sv(c, 'M-.24 -.12 C-.24 -.42 .24 -.42 .24 -.12 Z'); fs(c, EMBER_D, .045); disc(c, 0, .0, .27); fs(c, EMBER, .05); [curve(c, f'M0 -.0 C{.12 * math.cos(a)} {.12 * math.sin(a)} {.2 * math.cos(a)} {.2 * math.sin(a)} {.26 * math.cos(a)} {.26 * math.sin(a)}', .025, 'B8431F') for a in (.5, 2.1, 3.7, 5.3)]; disc(c, 0, 0, .05); fs(c, EMBER_D, .03)
if __name__ == '__main__':
    import sys
    def draw(c, t):
        i = int(t); u = 1.3
        if i < 6:
            tod = ('dusk12', 'night12', 'morn12', 'storm12', 'dark12', 'dawn12')[i]; sky12(c, tod, 620, u, seed=2); w = Sea12(tod, 620, amp=1.2 if tod == 'storm12' else .34, sharp=.8 if tod == 'storm12' else 0, foam=.6 if tod == 'storm12' else 0); w.draw(c, u, ins=((3, lambda c: isle12(c, 960, 720, .82, u, tod, on=1.0 if tod in ('dusk12', 'night12', 'storm12') else 0, win=1.0 if tod in ('night12',) else 0, crabs=19 if tod == 'morn12' else 0)),))
        elif i == 6: top12(c, u, 'noon12', (0, 40, .74), front=lambda c, q: [leafletter12(c, ch, -640 + 270 * j, 80, 300, 1, j) for j, ch in enumerate('HELLO')] + [topman12(c, 720, 330, 90, .4), planetop12(c, 260, -420, 620, .4, True, .28)] if q == 'sand' else None)
        elif i == 7: top12(c, u, 'night12', (0, 40, .60), on=1.0, sun_=0)
        elif i == 8:
            c.set_source_rgb(*rgb('F2CB92')); c.paint(); [crab12(c, 170 + 350 * (k % 5), 400 + 330 * (k // 5), 240, u, k, 1) for k in range(10)]; [bottle12(c, 200 + 300 * k, 900, 300, (0, 1.4, -.4, 0)[k], full=(0, 0, 0, .8)[k], letter=(1, 1, 1, 0)[k], fat=(0, 0, 1, 0)[k]) for k in range(4)]; plane12(c, 1500, 900, 620, u, .3)
        elif i == 9: sky12(c, 'dusk12', 520, u); w = Sea12('dusk12', 520); w.draw(c, u, ins=((3, lambda c: ship12(c, 500, 610, 500, u)), (5, lambda c: dinghy12(c, 1300, 800, 620, u, broken=1))))
    stills(draw, range(10), sys.argv[1], 4, .32)
