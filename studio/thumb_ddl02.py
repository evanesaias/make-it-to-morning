"""python3 thumb_ddl02.py -> out/thumb-ddl02.jpg (1280x720). A burning space station over a ranger who writes a ticket."""
from ddl02_base import *
import cv2
def big(c, s, x, y, size, col, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); w = c.text_extents(s)[4]; c.new_path(); c.move_to(-w / 2, 0); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INKY); c.set_line_width(size * .13); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); c.restore()
def draw(c, v=0):
    sheet(c, rgb('3A2A86')); [strip(c, 1250 + 60 * math.cos(a), 420 + 60 * math.sin(a), 1250 + 1900 * math.cos(a), 420 + 1900 * math.sin(a), 30, rgb('4A38A0'), 280, sh=0, edge=0) for a in [math.pi * 2 * i / 12 + .2 for i in range(12)]]; stars(c, 0, 60, 6, 700)
    ridge(c, 900, rgb('D8562C'), 16, 900, 1, sd=3)
    for s, q in ((1.0, RUST), (.66, MUST), (.36, rgb('FFF0B0'))): cut(c, [(1180 + 30 * s, 560 + 170 * s), (1500, 330 - 200 * s), (1760, 60 - 230 * s), (2050, -120), (2050, 220 * s + 60), (1760, 330 * s + 120), (1500, 520 * s + 170)], q, sh=0, edge=0, sd=4)
    skylab(c, 1240, 480, .92, 0, -.42, wing=.9, hot=.25)
    hl, hr = who(c, 'ranger', 400, 1620, 1420, armR=(62, 74), armL=(14, 8), look=(1, -.7), brow=1.1, mouth='frown'); ticket(c, hr[0] + 90, hr[1] - 30, 430, -.08)
    big(c, 'WHO PAYS?', 1250, 1010, 240, rgb('FFE23F'), -.02)
if __name__ == '__main__':
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); a = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-ddl02.jpg', a, [cv2.IMWRITE_JPEG_QUALITY, 93]); sm = cv2.resize(a, (168, 94), interpolation=cv2.INTER_AREA); b = a.copy(); b[:94, -168:] = sm; cv2.imwrite('/tmp/th.jpg', b)
