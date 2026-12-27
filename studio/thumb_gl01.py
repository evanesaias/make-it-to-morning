"""The thumbnail of GL01, 1280x720: python3 thumb_gl01.py out/gl01.jpg"""
import widescreen, sys
from gl01_base import *
out_, sys.argv = (sys.argv[1] if len(sys.argv) > 1 else 'out/gl01.jpg'), ['x']
def text(a, s, x, y, size, col, st=30):
    H2, W2 = a.shape[:2]; f = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(f); c.select_font_face(FONT); c.set_font_size(size); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(x, y); c.rotate(-.045); c.move_to(0, 0); c.text_path(s); c.set_source_rgb(*INK); c.set_line_width(st); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); f.flush(); q = np.frombuffer(f.get_data(), np.uint8).reshape(H2, W2, 4).astype(np.uint16); return np.minimum(255, a.astype(np.uint16) * (255 - q[:, :, 3:]) // 255 + q[:, :, 2::-1]).astype(np.uint8)
K.clear(); lawn(GRASS, 200); put('box', T(0, .004, 3) @ S(140, .02, 3.6), rgb('555B6B')); tower(0, z=20, x=.4, h=13, lemon_=False); lemon(T(.6, 14.6, 17) @ RY(.5), 36); [tree(T(x, 0, 14), 1.6, kind=k) for x, k in ((-7, 0), (-9.5, 1), (9, 0))]
R_ = RY(math.pi)
# seen from Greg's side of the table: she stands in front, he leans in, both look at us
G_ = T(.98, -.36, -.45) @ RY(math.pi + .10) @ S(1.24); you(G_, 1.0, mouth='wobble', brow=1.0, by=16, eye=1.2, look_=(.75, .35), sweat=True, hands=((.33, .98, .32), (-.33, .98, .32))); gsign(G_ @ T(0, .985, .40) @ RZ(-.04), ['45¢'], .60, .29)
kid(T(-.58, .16, -.75) @ RY(math.pi - .12), 1.0, **BOSS, mouth='flat', eye=.72, brow=-.3, hands=((.10, .60, .22), (-.10, .60, .22)), look_=(0, 0))
cup(T(-.58, .16, -.75) @ RY(math.pi - .12) @ T(0, .60, .27), 1, 1.3)
a = K.shoot((.12, 1.42, -3.3), (.12, 1.36, 0), 34, dict(sun=(.45, .75, -.75), fogd=.002, mid=(0, 1, -.5)), 9)
a = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); a = text(a, "SHE'S NINE.", 575, 138, 118, rgb('FFD62E'))
cv2.imwrite(out_, cv2.cvtColor(a, cv2.COLOR_RGB2BGR), [1, 93]); print(a.shape)
