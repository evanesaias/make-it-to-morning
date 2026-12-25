"""python3 thumb_ddl01.py -> out/thumb-ddl01.jpg (1280x720). The ship goes over; the admiral, in front, looks at us."""
from ddl01_base import *
import cv2
def big(c, s, x, y, size, col, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.select_font_face('Anton'); c.set_font_size(size); w = c.text_extents(s)[4]; c.new_path(); c.move_to(-w / 2, 0); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INKY); c.set_line_width(size * .13); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); c.restore()
def draw(c, v=0):
    sheet(c, rgb('F7A62B')); [strip(c, 1150 + 60 * math.cos(a), 760 + 60 * math.sin(a), 1150 + 1700 * math.cos(a), 760 + 1700 * math.sin(a), 30, rgb('FFC247'), 260, sh=.3) for a in [math.pi + math.pi * (i + .5) / 9 for i in range(9)]]
    sea(c, 0, 760, (rgb('2FA3A0'),), amp=20); ship(c, 1330, 800, .92, 1.0, .50, sails=((0, 0), (1, .9), (1, .9)), hull=rgb('A03A22'), trim=rgb('FFD23F')); sea(c, 3, 870, (rgb('1F8088'), rgb('155C6C')), gap=90, amp=22)
    who(c, 'fleming', 430, 1640, 1450, look=(1, -.35), brow=-1.2, mouth='gasp', armL=(16, 0), armR=(18, 0))
    big(c, 'THEY KNEW', 1270, 985, 244, rgb('FFF4DC'), -.02)
if __name__ == '__main__':
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); a = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-ddl01.jpg', a, [cv2.IMWRITE_JPEG_QUALITY, 93]); sm = cv2.resize(a, (168, 94), interpolation=cv2.INTER_AREA); b = a.copy(); b[:94, -168:] = sm; cv2.imwrite('/tmp/th.jpg', b)
