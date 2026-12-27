"""python3 thumb_L6.py  -> out/thumb-L6.jpg (1280x720). Northern lights, a frozen lake, a small storm in the middle of it, and somebody in there who waves with a light."""
from L6_a import *
def draw(c, t=2.0):
    lake6(c, t, 'aur6', hz=440, aur=2.6, seed=3); g = cairo.RadialGradient(660, 520, 40, 640, 420, 620); g.add_color_stop_rgba(0, 1, .80, .30, .50); g.add_color_stop_rgba(.45, 1, .55, .20, .16); g.add_color_stop_rgba(1, .3, .1, .4, 0); c.set_source(g); c.paint()
    x, y, r = 560, 768, 392; ball6(c, x, y, r, 7.3, 500, k=1.35, lan=(.20, -.44), free=(-.24, .10), feet=((-.09, 0), (.09, 0))); glow(c, x + .20 * 500, y - (.80 + .44) * 500, 330, SUN_L, .85); glow(c, x + .20 * 500, y - (.80 + .44) * 500, 110, (1, 1, .9), 1)
    glow(c, 1440, 420, 640, rgb('6A3AE0'), .50)
    bust(c, 1440, 410, 292, t, hands=((-1.0, 3.1), (1.0, 3.1)), mood='shock', look=(-1, -.05), spark=1.1); glow(c, 1190, 420, 260, SUN, .30)
    grad(c, 0, 720, 0, H, ((0, (.01, .03, .10), 0), (.5, (.01, .03, .10), .78), (1, (.01, .03, .10), .95))); c.paint()
    a, b, s = 'NOBODY', 'LIVES THERE', 184; w1, w2 = tw(a, s), tw(b, s); x1 = (W - w1 - w2 - 56) / 2; x2 = x1 + w1 + 56
    text(c, a, x1, 1010, s, rgb('FF4A3A'), stroke=44, align='l'); text(c, b, x2, 1010, s, PAPER, stroke=44, align='l'); vignette(c, .10)
if __name__ == '__main__':
    import cv2, numpy as np, os
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); im = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-L6.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 94])
    small = np.hstack([cv2.resize(im, (336, 188), interpolation=cv2.INTER_AREA), cv2.copyMakeBorder(cv2.resize(im, (168, 94), interpolation=cv2.INTER_AREA), 0, 94, 0, 168, cv2.BORDER_CONSTANT, value=(24, 24, 24))]); cv2.imwrite('out/_thumb-L6-small.jpg', small, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(os.path.getsize('out/thumb-L6.jpg') // 1000, 'kB')
