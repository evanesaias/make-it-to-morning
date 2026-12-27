"""python3 thumb_ddl03.py -> out/thumb-ddl03.jpg (1280x720). The road of the Narrows Bridge, twisted like a ribbon, with one red car on it."""
from ddl03_base import *
import cv2
def big(c, s, x, y, size, col, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); w = c.text_extents(s)[4]; c.new_path(); c.move_to(-w / 2, 0); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INKY); c.set_line_width(size * .13); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); c.restore()
def draw(c):
    sheet(c, rgb('F2A93B')); [strip(c, 1100, 470, 1100 + 2000 * cos(a), 470 + 2000 * sin(a), 30, rgb('F7C04F'), 300, sh=0, edge=0) for a in [pi * 2 * i / 12 + .2 for i in range(12)]]
    sea(c, 640, 1.0, 30, 0, (rgb('1C7C9C'), rgb('145F7E'), rgb('0E4660')))
    r = Road(0, tw=.74, ph=.25, hor=470, half=1350, drop=900, vx=1080); r.draw(c, col=rgb('4FC08A'), lamps=False)
    x, y, h, a = r.put(3.3, .18); carback(c, x, y, h / 400, rgb('E8261C'), a, face_=True)
    big(c, 'TOO BENDY?', 700, 290, 270, rgb('FFE23F'), -.03)
if __name__ == '__main__':
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); a = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-ddl03.jpg', a, [cv2.IMWRITE_JPEG_QUALITY, 93]); sm = cv2.resize(a, (168, 94), interpolation=cv2.INTER_AREA); b = a.copy(); b[:94, -168:] = sm; cv2.imwrite('/tmp/th.jpg', b)
