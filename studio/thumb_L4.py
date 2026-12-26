"""python3 thumb_L4.py  -> out/thumb-L4.jpg (1280x720). One half of him is still human. The neighbours reach in from both sides, and the words are the government's own."""
from L4_a import *
def draw(c, t=2.0):
    X, Y, R_ = 960, 392, 278; g = cairo.RadialGradient(X, Y + 40, 120, X, Y + 40, 1180)
    for p, q in ((0, 'F6FF7A'), (.24, 'D6F53C'), (.46, '7CC93A'), (.70, '5A2E9A'), (1, '2A1260')): g.add_color_stop_rgb(p, *rgb(q))
    c.set_source(g); c.paint(); [poly_ray2(c, X, Y + 40, i * math.pi / 9 + .06, 1700, .080, 'FFFFD0', .26) for i in range(18)]
    # the neighbours
    with light_('dayz'):
        for x, y, s, p, f, h in ((1650, 1410, 1080, FAM['gary'], -1, ((-.20, -.02), (-.235, .11))), (270, 1400, 1090, FAM['dad'], 1, ((.235, .10), (.20, -.03)))): zed(c, x, y, s, p, t, 1, face=f, look=(f * 1.0, .1), hands=h, arms='hold', seed=2, lean=.05 * f)
        for x, y, s, p, f in ((60, 1180, 760, BAND[9], 1), (1880, 1200, 780, FAM['pike'], -1)): zed(c, x, y, s, p, t, 1, face=f, look=(f, .1), seed=3)
    # he: left half a person, right half not any more
    def him(): bust(c, X, Y, R_, t, hands=(None, None), mood='shock', look=(-.1, .25))
    him(); c.save(); c.rectangle(X, -200, 1200, 1500); c.clip(); zombify(1); bust(c, X, Y, R_, t, hands=(None, None), mood='tired', look=(.1, .1)); zombify(0); c.restore(); line(c, [(X, Y - R_ * 1.52), (X + 9, Y - R_ * .8), (X - 9, Y - R_ * .2), (X + 9, Y + R_ * .4), (X - 6, Y + R_ * 1.0), (X, Y + R_ * 2.6)], 17, INK)
    grad(c, 0, 700, 0, H, ((0, (.06, .03, .16), 0), (.6, (.06, .03, .16), .70), (1, (.06, .03, .16), .90))); c.paint(); w1, w2 = tw("YOU'RE A", 196), tw('GONER', 286); x1 = (W - w1 - w2 - 62) / 2; x2 = x1 + w1 + 62; [(c.rectangle(x + 30, 870, w - 60, 84), fillc(c, INK)) for x, w in ((x1, w1), (x2, w2))]
    text(c, "YOU'RE A", x1, 972, 196, PAPER, stroke=44, align='l'); text(c, 'GONER', x2, 978, 286, rgb('FF3B3B'), stroke=56, align='l'); vignette(c, .10)
def poly_ray2(c, x, y, a, r, w, col, al): c.new_path(); c.move_to(x, y); c.line_to(x + math.cos(a - w) * r, y + math.sin(a - w) * r); c.line_to(x + math.cos(a + w) * r, y + math.sin(a + w) * r); c.close_path(); fillc(c, col, al)
if __name__ == '__main__':
    import cv2, numpy as np, os
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); im = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-L4.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 94])
    small = np.hstack([cv2.resize(im, (336, 188), interpolation=cv2.INTER_AREA), cv2.copyMakeBorder(cv2.resize(im, (168, 94), interpolation=cv2.INTER_AREA), 0, 94, 0, 168, cv2.BORDER_CONSTANT, value=(24, 24, 24))]); cv2.imwrite('out/_thumb-L4-small.jpg', small, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(os.path.getsize('out/thumb-L4.jpg') // 1000, 'kB')
