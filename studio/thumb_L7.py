"""python3 thumb_L7.py  -> out/thumb-L7.jpg (1280x720). He sits in his boat, tied to buoy six, and looks out of the corner of his eye. Behind his back the lighthouse is sneaking past on its own two feet."""
from L7_b import *
OC['thumb7'] = dict(sky=('03122A', '062348', '0A3E68', '11648A', '1C96A4', '46C8B4'), sea=('2A9AA0', '1A7486', '10546C', '0A3A52', '06263A'), crest='D8FFF4', k=1.0, tint='0A2A3C', st=.8)
def legs_(c, x, y, s):
    """Long, thin, in striped socks, and on tiptoe."""
    c.save(); c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0); hip = y - .36 * s
    for k, foot, kn, rot in ((-1, (x - .20 * s, y - .01 * s), (x - .10 * s, y - .20 * s), .0), (1, (x + .25 * s, y - .12 * s), (x + .21 * s, y - .33 * s), -.42)):
        h = (x + k * .055 * s, hip); P = bez([h, ((lerp(h[0], kn[0], .6), h[1] + .02 * s), kn, kn), ((lerp(kn[0], foot[0], .4), lerp(kn[1], foot[1], .4)), foot, foot)], 10); line(c, P, .088 * s, INK); line(c, P, .052 * s, rgb('F2B79A')); q = [p for p in P if p[1] > lerp(kn[1], foot[1], .25)][-9:]
        c.save(); c.translate(*foot); c.rotate(-rot); c.new_path(); c.move_to(-.07 * s, -.055 * s); c.curve_to(.0, -.075 * s, .03 * s, -.03 * s, .13 * s, -.02 * s); c.curve_to(.175 * s, .0, .16 * s, .045 * s, .11 * s, .045 * s); c.line_to(-.07 * s, .045 * s); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('9A5230'), .022 * s); c.restore()
    c.restore()
def draw(c, t=2.0):
    hz = 640; sky7(c, 'thumb7', hz, t, ((1660, 470, 360, 50, 5, 0),), seed=4); glow(c, 960, 640, 1100, rgb('6AF0D8'), .30); glow(c, 1440, 150, 640, rgb('FFE9A0'), .55); w = Sea7('thumb7', hz, 1.0, .3, foam=.2); w.draw(c, t, upto=3)
    lx, ly, ls = 1440, 800, 560; lamp = (lx, ly - .36 * ls - .865 * ls)
    for (x1, y0, y1), a in (((-60, -40, 470), .78), ((1990, 40, 250), .60)): g = cairo.LinearGradient(lamp[0], 0, x1, 0); g.add_color_stop_rgba(0, 1, .96, .70, a); g.add_color_stop_rgba(1, 1, .90, .55, a * .28); poly(c, [(lamp[0], lamp[1] - 26), (x1, y0), (x1, y1), (lamp[0], lamp[1] + 26)]); c.set_source(g); c.fill()
    with light_('thumb7', 1.0):
        legs_(c, lx, ly, ls); light7(c, lx, ly - .34 * ls, ls, t, 1.0, legs=0, house=False, rock=False, lean=-.05, lw=.017); glow(c, *lamp, 230, rgb('FFF6C8'), .9)
        buoy7(c, 205, 1000, 800, t, -.06, 1.0)
    redlight(c, 205, 318, .60, 620, .0)
    with light_('thumb7', 1.0): bustv(c, 740, 470, 270, t, hands=((-1.0, 3.1), (1.0, 3.1)), mood='shock', look=(1.0, -.15), spark=1.1); c.rectangle(-20, 900, W + 40, 300); fsq(c, RED, 16); c.rectangle(-20, 850, W + 40, 62); fsq(c, CREAM, 16)
    c.rectangle(830, 900, 880, 96); fsq(c, INK, 1); text(c, 'IT MOVED', 1262, 1022, 222, PAPER, stroke=48); vignette(c, .08)      # the bar: no boat inside the O
if __name__ == '__main__':
    import cv2, numpy as np, os
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); im = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-L7.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 94])
    small = np.hstack([cv2.resize(im, (336, 188), interpolation=cv2.INTER_AREA), cv2.copyMakeBorder(cv2.resize(im, (168, 94), interpolation=cv2.INTER_AREA), 0, 94, 0, 168, cv2.BORDER_CONSTANT, value=(24, 24, 24))]); cv2.imwrite('out/_thumb-L7-small.jpg', small, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(os.path.getsize('out/thumb-L7.jpg') // 1000, 'kB')
