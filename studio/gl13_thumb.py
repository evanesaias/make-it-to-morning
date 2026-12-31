"""The thumbnail of GL13: python3 gl13_thumb.py out/gl13-thumb.jpg"""
import sys; dst = sys.argv[1]; sys.argv = ['x']
from gl13_base import *
LIT = dict(IN, sun=(-.30, .50, .85), sunc=(.80, .72, .58), ambs=(.60, .58, .64), ambg=(.44, .40, .44))
def pic_():
    K.clear(); put('box', T(0, 1.5, -2.2) @ S(16, 9, .1), rgb('F2B21E'), .5); [put('cone', T(-.55, 1.2, -2.0) @ RZ(a) @ T(0, 4.6, 0) @ RX(math.pi) @ S(1.25, 9.2, .02), rgb('FFD34A'), .6) for a in np.arange(12) * math.pi / 6]
    frog(T(-.60, .52, .75), 1.0, 0, 1.55, k=.25); you(T(.40, -.62, .10) @ RY(-.28) @ S(1.62), 1.0, mouth='yell', eye=1.35, brow=1.0, by=10, sweat=True, look_=(-.6, .1), hands=((.30, 1.58, .20), (-.30, 1.58, .20))); return K.shoot((.20, 1.42, 3.05), (.20, 1.30, 0), 42, LIT)
a = pic_().copy(); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND)
c.save(); c.translate(1690, 235); c.rotate(-.08); c.arc(0, 0, 165, 0, 7); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke(); ctext(c, '$1', 0, 72, 210, INK); c.set_source_rgb(*RED); c.set_line_width(30); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-135, 95); c.line_to(135, -95); c.stroke(); c.restore()
c.save(); c.translate(1330, 945); c.rotate(-.05); ctext(c, '$412,000', 0, 60, 236, WHITE, stroke=60); c.restore(); s.flush(); q = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4); al = 255 - q[:, :, 3:].astype(np.uint16); a = np.minimum(255, a.astype(np.uint16) * al // 255 + q[:, :, 2::-1]).astype(np.uint8)
cv2.imwrite(dst, cv2.cvtColor(cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR), [1, 92])
