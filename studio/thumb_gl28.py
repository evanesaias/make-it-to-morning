"""The thumbnail of GL28, 1280x720: python3 thumb_gl28.py out/gl28.jpg"""
import widescreen, sys
out_, sys.argv = (sys.argv[1] if len(sys.argv) > 1 else 'out/gl28.jpg'), ['x']
from gl28_base import *
def text(a, s, x, y, size, col, st=34, rot=-.04):
    H2, W2 = a.shape[:2]; f = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(f); c.select_font_face(FONT); c.set_font_size(size); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(x, y); c.rotate(rot); c.move_to(0, 0); c.text_path(s); c.set_source_rgb(*INK); c.set_line_width(st); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); f.flush(); q = np.frombuffer(f.get_data(), np.uint8).reshape(H2, W2, 4).astype(np.uint16); return np.minimum(255, a.astype(np.uint16) * (255 - q[:, :, 3:]) // 255 + q[:, :, 2::-1]).astype(np.uint8)
K.clear(); TNOW[0] = 1.0
room(rgb('FFC04A'), rgb('B9794A'), -2.5); M = T(.18, 0, -2.42) @ S(1.12); door_(M, rgb('2F8FD0'), light=1.0); K.pic('tw', lambda c: (c.set_source_rgb(*RED), c.paint(), ctext(c, 'OCCUPIED', 256, 104, 96, WHITE)), M @ T(0, 1.78, .09) @ S(.74, .22, 1), 512, 152)
[put('box', M @ T(s * .13, .03, .10) @ S(.13, .06, .012), INK) for s in (1, -1)]
G_ = T(-.86, -.40, .30) @ RY(.22) @ S(1.36); you(G_, 1.0, mouth='grit', brow=1.0, by=14, eye=1.22, look_=(.55, 0), sweat=True, hands=((.14, .92, .30), (-.14, .92, .30)), yaw=.1)
gary(T(1.02, .52, .30), 1.0, .42, mouth='yell', brow=1.0, eye=1.25, col=rgb('FF5A2A'), arms=((1.25, 2.1, .3), (-1.2, 1.3, .5)), sweat=True)
a = K.shoot((.10, 1.45, 2.75), (.16, 1.28, -.4), 36, dict(IN, sunc=(.62, .56, .46), ambs=(.62, .60, .62)), 9)
a = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); a = text(a, "WHO'S IN", 215, 575, 118, WHITE, rot=-.02); a = text(a, "THERE?", 420, 696, 132, rgb('FFE24A'), rot=-.02)
cv2.imwrite(out_, cv2.cvtColor(a, cv2.COLOR_RGB2BGR), [1, 93])
