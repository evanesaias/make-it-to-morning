"""Sea, villa, tent, phone posts and diving things for Bad Idea Greg (from GG16 on)."""
from gg_money import *
SEA = rgb('2FB6D6'); SAND = rgb('F2DCA4')
def sea(t, z0=-60, z1=-1.6, y=0.0, col=SEA): put('box', T(0, y - .05, (z0 + z1) / 2) @ S(90, .1, z1 - z0), col); [put('soft', T(((i * 3.7 + t * .35) % 9) - 4.5, y + .012, z1 - .35 - (i * 1.31) % 9) @ S(.7 + .4 * (i % 3), .025, .06), mix(col, WHITE, .7)) for i in range(26)]
def palmtree(M, t=0.0, s=1.0):
    M = M @ S(s); P = [(.10 * i * i * .25, .42 * i, 0) for i in range(6)]; [put('cyl', M @ along(a, b, .095 - .008 * i), rgb('A8743E') if i % 2 else rgb('8A5A34')) for i, (a, b) in enumerate(zip(P, P[1:]))]; C_ = M @ T(*P[-1])
    for i in range(7): a = i * .898; L1 = C_ @ RY(a) @ RZ(.10 * math.sin(t * 2 + i)); put('soft', L1 @ T(.32, .06, 0) @ RZ(-.05) @ S(.70, .05, .22), rgb('3FA34D')); put('soft', L1 @ T(.82, -.12, 0) @ RZ(-.65) @ S(.60, .045, .17), rgb('57B04A'))
    [put('ball', C_ @ T(.10 * math.cos(a), -.06, .10 * math.sin(a)) @ S(.075), rgb('6A4428')) for a in (0, 2.1, 4.2)]
def flamingo(M, puff=1.0):
    """A swim ring with a face. puff 0: it has given up."""
    p = rgb('FF7FB0'); f = max(.25, puff); [put('ball', M @ T(.34 * math.cos(a), 0, .30 * math.sin(a)) @ S(.115, .10 * f, .115), p) for a in np.arange(16) * math.pi / 8]; N = M @ T(.16, .02, .34) @ RX(.9 * (1 - f)); [put('ball', N @ T(0, .10 * i, .03 * math.sin(i * .9)) @ S(.052), p) for i in range(5)]; H_ = N @ T(0, .50, .05); put('ball2', H_ @ S(.085, .085, .10), p); put('cone', H_ @ T(0, -.02, .12) @ RX(2.0) @ S(.035, .11, .035), INK); [put('ball', H_ @ T(s * .062, .025, .045) @ S(.020), WHITE if f > .5 else INK) for s in (1, -1)]; f > .5 and [put('ball', H_ @ T(s * .076, .025, .052) @ S(.011), INK) for s in (1, -1)]
def mask(H_, up=0.0, tube=True):
    """Diving mask and snorkel. up=1: on the forehead."""
    Q = H_ @ T(0, .17 * up, .012 - .05 * up) @ RX(-.55 * up); put('soft', Q @ T(0, .03, .215) @ S(.37, .185, .05), rgb('FFC533')) if up else [put('box', Q @ T(0, .03 + y, .222) @ S(.38, .028, .05), rgb('FFC533')) for y in (.088, -.088)] + [put('box', Q @ T(s * .182, .03, .200) @ S(.028, .19, .06), rgb('FFC533')) for s in (1, -1)]; up and put('soft', Q @ T(0, .03, .235) @ S(.31, .13, .03), rgb('BFE6FF')); [put('box', Q @ T(s * .212, .03, .08) @ S(.02, .05, .26), INK) for s in (1, -1)]
    if tube: put('cyl', H_ @ along((.245, -.12, .10), (.265, .42, .02), .022), rgb('FF5A3A')); put('cyl', H_ @ T(.265, .42, .02) @ S(.028, .05, .028), WHITE)
def fish3(M, t=0.0, col='FF8A3D', eye=1.0, mouth=0.0):
    """Swims to +x, .5 long."""
    c = rgb(col); put('ball2', M @ S(.22, .16, .085), c); put('taper', M @ T(-.27, 0, 0) @ RY(.35 * math.sin(t * 12)) @ RZ(-math.pi / 2) @ S(.24, .15, .03), mix(c, INK, .12)); put('cone', M @ T(-.02, .17, 0) @ S(.09, .10, .02), mix(c, INK, .12)); put('box', M @ T(.03, 0, 0) @ S(.05, .27, .150), WHITE); [(put('ball', M @ T(.125, .04, s * .062) @ S(.044, .044 * eye, .03), WHITE), put('ball', M @ T(.135, .04, s * .088) @ S(.020), INK)) for s in (1, -1)]; put('ball', M @ T(.215, -.03, 0) @ S(.028, .022 + .03 * mouth, .035), mix(c, RED, .5))
def villa(M, t=0.0):
    """On stilts. Straw roof, a deck, a price."""
    w = rgb('C98F55'); [put('cyl', M @ T(x, -.35, z) @ S(.06, 1.1, .06), WOOD_D) for x in (-1.3, 0, 1.3) for z in (-1.1, 1.3)]; put('soft', M @ T(0, .20, .1) @ S(3.1, .10, 3.0), w); put('box', M @ T(0, .95, -.45) @ S(2.2, 1.5, 1.5), rgb('F6E3B8')); put('box', M @ T(0, .80, .31) @ S(.8, 1.2, .04), rgb('6FC4D8'), .2); [put('box', M @ T(s * .80, .95, .31) @ S(.42, .55, .04), rgb('6FC4D8'), .2) for s in (1, -1)]; put('cone', M @ T(0, 2.30, -.45) @ RY(math.pi / 4) @ S(2.0, 1.3, 1.75), rgb('D9A94E')); put('cone', M @ T(0, 2.75, -.45) @ RY(math.pi / 4) @ S(1.1, .9, .95), rgb('E8BC62'))
def tent(M, c='E0563F'): c = rgb(c); put('roof', M @ RY(math.pi / 2) @ S(2.0, 1.45, 1.9), c); put('cone', M @ T(0, .52, 1.01) @ S(.42, 1.04, .03), INK); [put('cyl', M @ along((s * .95, 0, 1.0), (s * 1.3, 0, 1.35), .012), WHITE) for s in (1, -1)]
def campfire(M, t): [put('cyl', M @ RY(a) @ along((-.26, .05, 0), (.22, .16, 0), .045), WOOD_D) for a in (0, 1.05, 2.1)]; flames(M @ T(0, .10, 0), t, 8, .40, .55); [put('ball', M @ T(.36 * math.cos(a), .04, .36 * math.sin(a)) @ S(.08, .06, .08), rgb('8A93A8')) for a in np.arange(9) * .7]
def fmt(n): return f'{n:,}'
def screen(c, name, likes, note, hot, low=0):
    """What a phone puts around a picture. The middle is left open."""
    W_, H_ = 540, 960; c.set_source_rgb(*INK); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(0, 0, W_, H_); c.rectangle(34, 150, W_ - 68, 440); c.fill(); c.set_source_rgb(1, 1, 1); c.rectangle(34, 62, W_ - 68, 88); c.fill(); c.rectangle(34, 590, W_ - 68, 330); c.fill(); c.arc(82, 106, 28, 0, 7); c.set_source_rgb(*rgb('FF7FB0')); c.fill(); c.arc(82, 98, 10, 0, 7); c.arc(82, 122, 17, math.pi, 0); c.set_source_rgb(1, 1, 1); c.fill()
    c.select_font_face(FONT); c.set_font_size(38); c.set_source_rgb(*INK); c.move_to(124, 119); c.show_text(name); x, y, s = 84, 650 + low, .30 + .05 * hot; c.save(); c.translate(x, y); c.scale(s, s); c.move_to(0, 90); c.curve_to(-128, 0, -108, -100, -44, -100); c.curve_to(-16, -100, -2, -78, 0, -64); c.curve_to(2, -78, 16, -100, 44, -100); c.curve_to(108, -100, 128, 0, 0, 90); c.restore(); c.set_source_rgb(*(rgb('FF3A5E') if hot >= 0 else rgb('C4C8D4'))); c.fill(); c.set_font_size(62); c.set_source_rgb(*INK); c.move_to(136, 672 + low); c.show_text(likes)
    if note: c.set_font_size(44 if not low else 36); c.set_source_rgb(*rgb('6A7084')); c.move_to(60, 760 + low * .78); c.show_text(note)
def post(eye, to, fov, name, likes, note='', hot=0.0, low=172):
    """Lays a phone over the shot. The picture itself is the upper middle: aim the camera so that it sits there."""
    q = math.tan(math.radians(fov / 2)) * GB.WIDE.get(GB.NOW[0], 1.0); M = np.linalg.inv(look(np.array(eye, float), to)) @ T(0, 0, -.6) @ S(1.2 * q * 9 / 16, 1.2 * q, 1); hot = round(hot, 1); K.pic(('post', name, likes, note, hot, low), lambda c: screen(c, name, likes, note, hot, low), M, 540, 960, 1.0)
UNDER = dict(sun=(.25, .95, .30), sunc=(.62, .62, .56), ambs=(.50, .62, .74), ambg=(.20, .38, .50), low=rgb('38A8C8'), high=rgb('8FE6F2'), fogd=.05)
def reef(t):
    put('box', T(0, -.05, 0) @ S(60, .1, 60), rgb('D8D2A0')); [put('ball', T(x, .1, z) @ S(r, r * .8, r), rgb(c)) for x, z, r, c in ((-1.5, -2.6, .7, 'E8708A'), (1.7, -3.2, .9, 'B07AD8'), (-2.6, -4.2, 1.1, '6A88B8'), (2.9, -4.6, 1.2, 'E89A5A'))]
    for i in range(9): x, z = ((i * 1.7) % 6) - 3, -2.2 - (i * .77) % 3; x += .6 * (1 if x >= 0 else -1); [put('ball', T(x + .07 * j * math.sin(t * 1.6 + i + j * .5), .16 + .26 * j, z) @ S(.055, .17, .03), rgb('3FA36A')) for j in range(5)]
    [put('box', T(-2.4 + 1.3 * i + .2 * math.sin(t * .7 + i), 3.4, -5) @ RZ(.22) @ S(.28, 7, .02), rgb('C8F6FF'), .55) for i in range(0)]
def bubbles(p, t, n=9, h=1.6, s=1.0): [put('ball', T(p[0] + .07 * math.sin(i * 3 + t * 4), p[1] + h * ((t * .55 + i / n) % 1), p[2] + .05 * math.cos(i * 5)) @ S((.018 + .020 * (i % 3)) * s * (.6 + .6 * ((t * .55 + i / n) % 1))), rgb('E6FBFF'), .6) for i in range(n)]
def cheeks(H_): [put('ball', H_ @ T(s * .125, -.115, .130) @ S(.085), mix(SKIN, RED, .12)) for s in (1, -1)]
