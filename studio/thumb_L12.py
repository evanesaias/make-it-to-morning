"""python3 thumb_L12.py  -> out/thumb-L12.jpg (1280x720). A letter in his own blue handwriting, everything smeared except four words: TURN OFF THE LIGHT, a thumbprint beside them. He stares at it, the bottle under his arm; behind him the lighthouse, and it is on.
The corner at the lower right stays free of words: YouTube puts the length of the video there."""
from L12_set import *
from pagekit import _hand, hw, print12
def draw(c, t=100.35):
    g = cairo.LinearGradient(0, 0, 0, H); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, '0A0F3C'), (.55, '1B2F8C'), (1, '2A6FC4'))]; c.set_source(g); c.paint(); R = random.Random(4); [(disc(c, R.uniform(0, W), R.uniform(0, 700), R.uniform(1.5, 4.5)), fillc(c, (1, 1, 1), R.uniform(.3, .95))) for _ in range(120)]
    lx, ly = 1700, 176
    for w_, a in ((330, .16), (210, .20), (110, .26)): poly(c, [(lx, ly - 14), (lx, ly + 14), (-200, 250 + w_), (-200, 250 - w_)]); g = cairo.LinearGradient(lx, 0, 300, 0); g.add_color_stop_rgba(0, 1, .95, .72, min(1, a * 3)); g.add_color_stop_rgba(1, 1, .95, .72, a * .6); c.set_source(g); c.fill()
    tower12(c, lx, 1330, 1180, t, 1, beam=False, num=None); glow(c, lx, ly, 460, rgb('FFF3C6'), .95); glow(c, lx, ly, 150, (1, 1, .94), .9)
    # the letter
    x, y, rot, w2, h2 = 588, 545, -.045, 600, 470
    c.save(); c.translate(x, y); c.rotate(rot); c.save(); c.translate(18, 26); rr(c, -w2, -h2, 2 * w2, 2 * h2, 22); c.set_source_rgba(0, 0, .08, .45); c.fill(); c.restore(); rr(c, -w2, -h2, 2 * w2, 2 * h2, 22); c.set_source_rgb(*rgb('FFF8E6')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke()
    [smear12(c, a, b, yy, 1, s, 1.0, 92) for a, b, yy, s in ((-520, -90, -352, 3), (0, 520, -352, 5))]
    def word(s, yy, wide):
        size = 100 * wide / hw(s, 100); c.select_font_face(HAND); c.set_font_size(size); c.move_to(-wide / 2 - 6, yy); c.text_path(s); c.set_source_rgb(*INKW); c.set_line_width(size * .05); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.fill(); return size
    print(word('TURN OFF', -52, 1050), word('THE LIGHT', 246, 1080)); print12(c, 330, 366, 128, .35, 1.0); c.restore()
    # and he
    hx, hy, r = 1558, 690, 276; c.save(); c.translate(2 * hx, 0); c.scale(-1, 1); bust(c, hx, hy, r, t, mood='shock', look=(.95, -.05), pack=False, hands=((-1.0, 3.2), (1.0, 3.2))); c.restore(); bottle12(c, 368, 948, 560, 1.44, letter=0.0, cork=0.0, label=False); vignette(c, .08)
if __name__ == '__main__':
    import cv2, numpy as np, os
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); im = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-L12.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 94]); lab = im.copy(); cv2.rectangle(lab, (1150, 640), (1262, 704), (20, 20, 20), -1); cv2.putText(lab, '9:52', (1160, 688), cv2.FONT_HERSHEY_DUPLEX, 1.3, (255, 255, 255), 2, cv2.LINE_AA)
    small = np.hstack([cv2.resize(lab, (336, 188), interpolation=cv2.INTER_AREA), cv2.copyMakeBorder(cv2.resize(lab, (168, 94), interpolation=cv2.INTER_AREA), 0, 94, 0, 168, cv2.BORDER_CONSTANT, value=(24, 24, 24))]); cv2.imwrite('out/_thumb-L12-small.jpg', small, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(os.path.getsize('out/thumb-L12.jpg') // 1000, 'kB')
