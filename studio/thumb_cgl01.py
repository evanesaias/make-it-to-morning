"""python3 thumb_cgl01.py -> out/thumb-cgl01.jpg (1280x720). The jeweler, a diamond, and the one who is not impressed."""
from cgl01_base import *
import cv2
def draw(c):
    rect(c, 0, 0, W, H, RED); rays(c, 1180, 700, 20, 0, 2200, INK, turn=.08, k=.5); dot(c, 1240, 690, 560, INK); dot(c, 1240, 690, 536, GOLD)
    who(c, 'tiff', 330, 1990, 1800, look=.8, eyes='wide', mouth='o', armL=(8, 4), armR=(8, 4))
    gem(c, 800, 830, 200, 'diamond', -.10); star(c, 900, 660, 130)
    ant(c, 1400, 1035, 2.35, 0, 0, flip=True, look=1)
    big(c, 'THE ANT KNEW', 1205, 300, 250, col=PAPER, rot=-.025, drop=RED)
if __name__ == '__main__':
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); a = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-cgl01.jpg', a, [cv2.IMWRITE_JPEG_QUALITY, 93]); sm = cv2.resize(a, (168, 94), interpolation=cv2.INTER_AREA); b = a.copy(); b[-94:, :168] = sm; cv2.imwrite('/tmp/cg/th.jpg', b)
