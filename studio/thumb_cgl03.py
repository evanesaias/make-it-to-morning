"""python3 thumb_cgl03.py -> out/thumb-cgl03.jpg (1280x720). A smiling parson opens his cloak, and there is the King's crown, flat."""
from cgl03_base import *
import cv2
def draw(c):
    rect(c, 0, 0, W, H, RED); rays(c, 660, 560, 22, 0, 2300, INK, turn=.05, k=.42)
    bust(c, 'parson', 640, 330, 235, eyes='slit', mouth='smile', beard=False, look=.15, armL=(8, 6), armR=(8, 6))
    for q in (-1, 1): ink(c, [(640 + q * 180, 600), (640 + q * 420, 620), (640 + q * 640, 1120), (640 + q * 330, 1120)], INK, d=(-26, -18), lw=14)
    crown(c, 640, 900, 1.72, rot=-.04, flat_=1)
    big(c, 'AND HE', 1440, 420, 290, rot=-.03, drop=RED); big(c, 'GOT PAID', 1430, 720, 270, rot=-.03, col=GOLD, drop=RED)
if __name__ == '__main__':
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); a = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-cgl03.jpg', a, [cv2.IMWRITE_JPEG_QUALITY, 93]); sm = cv2.resize(a, (168, 94), interpolation=cv2.INTER_AREA); b = a.copy(); b[-94:, :168] = sm; cv2.imwrite('/tmp/cg/th.jpg', b)
