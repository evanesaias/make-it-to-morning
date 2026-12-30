"""The thumbnail of GL02, 1280x720: python3 thumb_gl02.py out/gl02.jpg"""
import widescreen, sys
out_, sys.argv = (sys.argv[1] if len(sys.argv) > 1 else 'out/gl02.jpg'), ['x']
from gl02_base import *
def text(a, s, x, y, size, col, st=34, rot=-.04):
    H2, W2 = a.shape[:2]; f = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(f); c.select_font_face(FONT); c.set_font_size(size); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(x, y); c.rotate(rot); c.move_to(0, 0); c.text_path(s); c.set_source_rgb(*INK); c.set_line_width(st); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); f.flush(); q = np.frombuffer(f.get_data(), np.uint8).reshape(H2, W2, 4).astype(np.uint16); return np.minimum(255, a.astype(np.uint16) * (255 - q[:, :, 3:]) // 255 + q[:, :, 2::-1]).astype(np.uint8)
K.clear(); cloudsea(1.0, -1.9, z=(-40, -5)); mega(T(0, 0, -.6), -8, -.3, 1.0)
put('soft', T(0, -.10, -.4) @ S(1.9, .10, 1.2), WOOD); boxtop(T(.04, 1.10, -.1) @ RY(-.35) @ S(2.0), RED, '12', flag=1); put('box', T(.04, .5, -.1) @ S(.16, 1.25, .16), WOOD); put('box', T(-.33, .85, .30) @ S(.10, 1.75, .012), YEL, .4); [put('box', T(-.31, .02 + .09 * i, .31) @ S(.05, .012, .004), INK) for i in range(19)]
G_ = T(-1.02, -.42, .55) @ RY(.30) @ S(1.36); you(G_, 1.0, mouth='yell', brow=1.0, by=14, eye=1.24, look_=(.45, 0), sweat=True, hands=((.34, 1.42, .28), (-.42, 1.45, .10)), yaw=.05)
barb(T(1.12, -.40, .50) @ RY(-.28) @ S(1.34), 1.0, clip=False, mouth='flat', eye=1.05, brow=-.4, look_=(-.35, 0), hands=((.30, .9, .1), (-.40, 1.12, .32)))
a = K.shoot((.05, 1.42, 3.55), (.05, 1.20, -.2), 34, dict(HIGH, sunc=(.80, .72, .60), ambs=(.60, .62, .70), low=rgb('BFE4FA'), high=rgb('1F5FC8')), 9)
a = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); a = text(a, '1 INCH', 118, 688, 150, rgb('FFE24A'), 42, 0); a = text(a, 'TOO TALL', 610, 688, 150, WHITE, 42, 0)
cv2.imwrite(out_, cv2.cvtColor(a, cv2.COLOR_RGB2BGR), [1, 93])
