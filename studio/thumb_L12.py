"""python3 thumb_L12.py  -> out/thumb-L12.jpg (1280x720). He, shocked, with a letter in front of him: TURN OFF THE LIGHT, in his own blue handwriting, everything else is smeared, a thumbprint in the corner. Behind him the lighthouse.
The corner at the lower right stays free of words: YouTube puts the length of the video there."""
from L12_set import *
from L12_c import onsheet12
from pagekit import _hand, hw
def draw(c, t=100.35):
    g = cairo.LinearGradient(0, 0, 0, H); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, '0A0F3C'), (.55, '1B2F8C'), (1, '2A6FC4'))]; c.set_source(g); c.paint(); R = random.Random(4); [(disc(c, R.uniform(0, W), R.uniform(0, 700), R.uniform(1.5, 4.5)), fillc(c, (1, 1, 1), R.uniform(.3, .95))) for _ in range(120)]
    lx, ly = 300, 218; tower12(c, 300, 1010, 1010, t, 1, beam=False, num=None); [beam12(c, lx, ly, a, 2600, 1.0, .17, flash=0) for a in (.02,)]; glow(c, lx, ly, 520, rgb('FFF3C6'), .85)
    # the letter
    x, y, z, rot = 1330, 500, .80, .045; c.save(); c.translate(x, y); c.rotate(rot); c.save(); c.translate(16, 24); rr(c, -585, -420, 1170, 840, 22); c.set_source_rgba(0, 0, .08, .42); c.fill(); c.restore(); rr(c, -585, -420, 1170, 840, 22); c.set_source_rgb(*rgb('FFF8E6')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(17); c.stroke()
    [smear12(c, a, b, yy, 1, s, 1.0, 84) for a, b, yy, s in ((-520, 40, -318, 3), (110, 520, -318, 5), (-520, -230, 330, 7))]
    def word(s, xx, yy, size): c.select_font_face(HAND); c.set_font_size(size); c.move_to(xx, yy); c.text_path(s); c.set_source_rgb(*INKW); c.set_line_width(size * .058); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.fill()
    s1 = 372; word('TURN OFF', -hw('TURN OFF', s1) / 2 - 4, 12, s1); word('THE LIGHT', -hw('THE LIGHT', s1) / 2 - 4, 288, s1); c.restore()
    # and he
    hx, hy, r = 440, 640, 292; bust(c, hx, hy, r, t, mood='shock', look=(.95, -.1), pack=False, hands=((-1.0, 3.2), None)); mitten12(c, 800, 760, 190, 1.25, thumb=-1); vignette(c, .08)
if __name__ == '__main__':
    import cv2, numpy as np, os
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); im = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-L12.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 94]); lab = im.copy(); cv2.rectangle(lab, (1150, 640), (1262, 704), (20, 20, 20), -1); cv2.putText(lab, '9:52', (1160, 688), cv2.FONT_HERSHEY_DUPLEX, 1.3, (255, 255, 255), 2, cv2.LINE_AA)
    small = np.hstack([cv2.resize(lab, (336, 188), interpolation=cv2.INTER_AREA), cv2.copyMakeBorder(cv2.resize(lab, (168, 94), interpolation=cv2.INTER_AREA), 0, 94, 0, 168, cv2.BORDER_CONSTANT, value=(24, 24, 24))]); cv2.imwrite('out/_thumb-L12-small.jpg', small, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(os.path.getsize('out/thumb-L12.jpg') // 1000, 'kB')
