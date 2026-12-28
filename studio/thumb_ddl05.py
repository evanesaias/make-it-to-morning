"""python3 thumb_ddl05.py -> out/thumb-ddl05.jpg (1280x720). The first man over the line, arms up, the tape on his chest. Behind him the car he came in."""
from ddl05_base import *
import cv2
def big(c, s, x, y, size, col, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); w = c.text_extents(s)[4]; c.new_path(); c.move_to(-w / 2, 0); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INKY); c.set_line_width(size * .13); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); c.restore()
def draw(c):
    B = rgb('12A5A0'); sheet(c, B); [strip(c, 640, 480, 640 + 2300 * cos(a), 480 + 2300 * sin(a), 30, shade(B, -.16), 330, sh=0, edge=0) for a in [2 * pi * i / 12 + .1 for i in range(12)]]
    slab(c, -60, 880, W + 60, H + 60, rgb('E2572F'), sh=1, sd=1); [line(c, [(-20, a), (W + 20, a)], 12, CREAM) for a in (955, 1040)]
    auto(c, 1370, 975, 1.42, .1, rgb('D9201F'), (), driver=None, dead=True)
    man(c, 'lorz', 440, 1330, 1290, num=False, coat=rgb('FFC81E'), armL=(158, 8), armR=(158, 8), mouth='grin', look=(.6, 0), skin=rgb('FFD0A0')); bib(c, 31, 440, 660, 290, -.02)
    P = [(-60, 830), (180, 800), (440, 850), (640, 822), (800, 790), (900, 836)]; cut(c, [(a, b - 34) for a, b in P] + [(a, b + 34) for a, b in P[::-1]], WHITE, sh=1.2, sd=3); line(c, P, 12, RED)
    big(c, 'FIRST PLACE?', 1275, 390, 238, rgb('FFE23F'), -.04)
if __name__ == '__main__':
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); a = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-ddl05.jpg', a, [cv2.IMWRITE_JPEG_QUALITY, 93]); sm = cv2.resize(a, (168, 94), interpolation=cv2.INTER_AREA); b = a.copy(); b[:94, -168:] = sm; cv2.imwrite('out/th.jpg', b)
