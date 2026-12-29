"""python3 thumb_ddl06.py -> out/thumb-ddl06.jpg (1280x720). Two engines nose to nose, and between them the one man who said no."""
from ddl06_base import *
import cv2
def big(c, s, x, y, size, col, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); w = c.text_extents(s)[4]; c.new_path(); c.move_to(-w / 2, 0); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INKY); c.set_line_width(size * .13); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); c.restore()
def draw(c):
    B = rgb('FFC21F'); sheet(c, B); [strip(c, 960, 620, 960 + 2300 * cos(a), 620 + 2300 * sin(a), 30, rgb('F79A1C'), 330, sh=0, edge=0) for a in [2 * pi * i / 14 + .1 for i in range(14)]]
    slab(c, -60, 930, W + 60, H + 60, rgb('8A4B26'), sh=1, sd=1); rail(c, 930, z=1.6)
    for k, e, p in (('g', 1, (rgb('0E9A5C'), rgb('E8281C'))), ('r', -1, (rgb('E8281C'), rgb('0E9A5C')))): loco(c, 960 - e * 830, 930, 1.72, k, .4 if e > 0 else 1.1, 2.0, left=e < 0, smoke=1, plain=p)
    man(c, 'hanr', 960, 1330, 930, mouth='gasp', brow=-1, armL=(150, 16), armR=(150, 16), coat=rgb('2E6FB5'))
    big(c, 'IT WILL EXPLODE', 960, 262, 236, WHITE, -.02)
if __name__ == '__main__':
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); a = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-ddl06.jpg', a, [cv2.IMWRITE_JPEG_QUALITY, 93]); sm = cv2.resize(a, (168, 94), interpolation=cv2.INTER_AREA); b = a.copy(); b[:94, -168:] = sm; cv2.imwrite('out/th.jpg', b)
