"""Icon and banner of Bad Idea Greg. python3 gg_brand.py icon|insta|banner out.png (insta: the icon with room around it, for the round crop on Instagram, 1080x1080)"""
import sys, g3d
KIND = sys.argv[1]; INSTA = KIND == 'insta'; KIND = 'icon' if INSTA else KIND; g3d.W, g3d.H = (1600, 1600) if KIND == 'icon' else (2560, 1440)
from gg_cast import *
import cv2, gg_cast as C
W, H = g3d.W, g3d.H
def over(a, f):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); f(c); s.flush(); q = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4).astype(np.float32); return np.clip(a * (1 - q[:, :, 3:] / 255) + q[:, :, 2::-1], 0, 255).astype(np.uint8)
def icon():
    L = dict(sun=(-.35, .7, .95), sunc=(.80, .70, .52), ambs=(.62, .62, .66), ambg=(.46, .40, .38), low=rgb('FFC21F'), high=rgb('FFA11A'), fogd=0)
    for i in range(12): a = 2 * math.pi * i / 12 + .13; put('box', T(0, 1.42, -3) @ RZ(a) @ T(0, 3, 0) @ S(.42, 6, .02), rgb('FFDB6B'), 1)
    you(T(0, 0, 0), .5, mouth='grin', brow=-.45, by=10, eye=1.08, look_=(.0, 0), hands=((.36, 1.40, .30), (-.42, .9, .1)), tilt=-.08, breath=False)
    h = (.36, 1.40, .30); M = T(*h) @ RZ(.02) @ RX(.10); put('cyl', M @ T(0, .20, 0) @ S(.024, .42, .024), WOOD); put('soft', M @ T(0, .44, 0) @ S(.34, .17, .17), rgb('8D95A8')); put('soft', M @ T(.15, .44, 0) @ S(.06, .19, .19), rgb('B9C0CE'))
    return K.shoot((.05, 1.58, 2.15), (.105, 1.60, 0) if INSTA else (.085, 1.575, 0), 29.5 if INSTA else 23.5, L)
def banner():
    lawn(); put('box', T(0, .004, 9.2) @ S(90, .02, 4), rgb('555B6B')); house(T(-7.4, 0, -9)); house(T(8.6, 0, -9), rgb('BBD8F2'), rgb('4B5A7A'), RED); house(T(20, 0, -10), rgb('CDE8B5'), rgb('A8553F')); house(T(-19, 0, -10), rgb('F6B7B0'), rgb('7A5A8A')); fence(-6, 3, 4.6, along_z=True); tree(T(-12.6, 0, -4), 1.1); tree(T(12.8, 0, -4), 1.1, kind=1); tree(T(1.0, 0, -13), 1.7, kind=1); tree(T(-2.4, 0, -14), 1.6); bush(T(-4, 0, -6)); bush(T(6, 0, -6)); tufts(-10, 10, -5, 5, 160, GRASS)
    for x, y, z, s in ((-9, 13, -34, 1.5), (9, 14, -36, 1.6), (0, 17, -40, 1.4), (-20, 16, -40, 1.6), (21, 17, -42, 1.7)): cloud(x, y, z, s)
    for i in range(14): a = i * .9; put('ball', T(-7.4 + 1.7 + .30 * math.sin(a) + .10 * i, 5.2 + .52 * i, -9.6) @ S(.38 + .07 * i), mix(rgb('4A4652'), rgb('9A98A8'), i / 14), .25)
    [put('cone', T(-5.72 + .16 * (i - 1), 5.25 + .12 * (i % 2), -9.45) @ S(.17, .75 + .25 * (i % 2), .17), (rgb('FF7A2F'), rgb('FFC533'))[i % 2], 1) for i in range(3)]
    r = np.random.default_rng(3); [poop(T(x, 0, z) @ RY(x), s) for x, z, s in zip(r.uniform(-9, 9, 34), r.uniform(-3.4, 2.6, 34), r.uniform(1.1, 1.8, 34)) if abs(x) > 1.2 or z < 0]
    # the three of them, with the heads in the strip that phones show
    Z = 2.0; M = T(1.93, .0, Z) @ RY(-.16); h = (.44, 1.62, .22); you(M, .5, mouth='grin', brow=-.45, by=10, eye=1.08, look_=(-.3, 0), hands=(h, (-.40, 1.34, .30)), tilt=.08, breath=False); G = M @ T(*h) @ RZ(-.35); put('cyl', G @ T(0, .20, 0) @ S(.024, .44, .024), WOOD); put('soft', G @ T(0, .44, 0) @ S(.32, .16, .16), rgb('8D95A8'))
    suitdog(T(-1.90, .42, Z) @ RY(.20), .3, glasses=True, eye=.6, brow=-.35, smug=True, case=-1, hands=((.26, .74, .26), (-.33, .52, .05)), look_=(.3, 0)); put('soft', T(-1.90, .21, Z) @ S(.75, .42, .6), WOOD_D); cat(T(-2.75, 0, Z + .3) @ RY(.4), .4, shades=True, eye=1)
    sign(T(3.10, 0, Z - .3) @ RY(-.22), 'bn', ['NO', 'POOPING'], post=.98, w=.95, h=.62); a = K.shoot((0, 1.42, 9.6), (0, 1.34, 0), 32, dict(sun=(.40, .75, .85)), reach=14)
    def tx(c):
        for s, y, z, col in (('BAD IDEA', 690, 196, (1, 1, 1)), ('GREG', 850, 196, rgb('FFD23F'))):
            c.select_font_face(FONT); c.set_font_size(z); e = c.text_extents(s); x = W / 2 - e[2] / 2 - e[0]; c.set_line_join(cairo.LINE_JOIN_ROUND)
            for d in range(16, -1, -4): c.move_to(x, y + d); c.text_path(s); c.set_source_rgb(*INK); c.set_line_width(44); c.stroke()
            c.move_to(x, y); c.text_path(s); c.set_source_rgb(*col); c.fill()
        c.set_font_size(50); s = 'EVERY FIX MAKES IT WORSE'; e = c.text_extents(s); x = W / 2 - e[2] / 2; c.move_to(x, 918); c.text_path(s); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke(); c.move_to(x, 918); c.set_source_rgb(1, 1, 1); c.show_text(s)
    return over(a, tx)
a = icon() if KIND == 'icon' else banner(); a = a[:, :, ::-1]
if KIND == 'icon': a = cv2.resize(a, (1080, 1080) if INSTA else (1024, 1024), interpolation=cv2.INTER_AREA)
cv2.imwrite(sys.argv[2], a, [cv2.IMWRITE_JPEG_QUALITY, 94] if sys.argv[2].endswith('jpg') else [])
