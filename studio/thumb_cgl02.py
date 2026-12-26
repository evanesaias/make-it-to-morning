"""python3 thumb_cgl02.py -> out/thumb-cgl02.jpg (1280x720). A head asleep on a pillow behind bars, and it stops at the neck."""
from cgl02_base import *
import cv2
def draw(c):
    rect(c, 0, 0, W, H, RED); rays(c, 700, 560, 20, 0, 2300, INK, turn=.08, k=.5); ink(c, [(60, 900), (130, 640), (420, 560), (980, 560), (1290, 640), (1360, 900), (1200, 1010), (240, 1010)], PAPER, d=(-26, -22), lw=16)
    fake(c, 590, 450, 318, -.26, crack=0); 
    slab(c, -20, 960, W + 20, H + 20, COAL, d=(0, -16), lw=12)
    for x in (95, 1150, 1500, 1840): line(c, [(x, -20), (x, H + 20)], 62, INK); line(c, [(x, -20), (x, H + 20)], 42, PAPER); line(c, [(x + 12, -20), (x + 12, H + 20)], 12, INK)
    big(c, 'COUNTED', 1440, 410, 236, rot=-.03, drop=RED); big(c, 'ALL NIGHT', 1440, 670, 224, rot=-.03, col=GOLD, drop=RED)
if __name__ == '__main__':
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); a = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-cgl02.jpg', a, [cv2.IMWRITE_JPEG_QUALITY, 93]); sm = cv2.resize(a, (168, 94), interpolation=cv2.INTER_AREA); b = a.copy(); b[-94:, :168] = sm; cv2.imwrite('/tmp/cg/th.jpg', b)
