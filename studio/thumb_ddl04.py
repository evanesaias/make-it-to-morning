"""python3 thumb_ddl04.py -> out/thumb-ddl04.jpg (1280x720). A gentleman in a top hat, a handkerchief at his nose, and the smell that climbs in over the window sill."""
from ddl04_base import *
import cv2
def big(c, s, x, y, size, col, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); w = c.text_extents(s)[4]; c.new_path(); c.move_to(-w / 2, 0); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INKY); c.set_line_width(size * .13); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); c.restore()
def draw(c):
    sheet(c, rgb('C92F3A')); [strip(c, 760, 560, 760 + 2200 * cos(a), 560 + 2200 * sin(a), 30, rgb('DA4650'), 320, sh=0, edge=0) for a in [pi * 2 * i / 12 + .2 for i in range(12)]]
    slab(c, -60, 960, W + 60, H + 60, rgb('6E1C2C'), sh=1, sd=1); G = rgb('9BE021')
    for i, (x, s) in enumerate(((120, 3.6), (1690, 4.2), (1900, 3.4))): wisp(c, x, 1130, s, 1.1 + i, 290, i, col=G, a=1, w=52)
    who(c, 'mp1', 700, 1560, 1420, top=rgb('FFD21F'), hanky=True, look=(.9, -.2), skin=rgb('FFD3A8'), brow=-1)
    X, Y = 1290, 1060; wisp(c, X, Y - 380, 3.0, .4, 200, 1, col=G, a=1, w=44); wisp(c, X + 150, Y - 380, 3.0, 1.9, 190, 2, col=G, a=1, w=44); parcel(c, X + 60, Y, 2.05, 0, .05, stink=0, col=rgb('F0B25C'), eyes=True)
    big(c, 'IT STINKS.', 1390, 300, 232, rgb('FFE23F'), -.03)
if __name__ == '__main__':
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); a = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-ddl04.jpg', a, [cv2.IMWRITE_JPEG_QUALITY, 93]); sm = cv2.resize(a, (168, 94), interpolation=cv2.INTER_AREA); b = a.copy(); b[:94, -168:] = sm; cv2.imwrite('/tmp/th.jpg', b)
