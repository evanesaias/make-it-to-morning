"""python3 thumb_L9.py  -> out/thumb-L9.jpg (1280x720). Left what the kids have drawn on the street for a hundred years, right the same toad, for real, in the flood, with the same wave. And him.
The corner at the lower right stays free of words: YouTube puts the length of the video there."""
from L9_a import *
from rhymefolk import *
OC['thumb9'] = dict(OC['rain9'], sea=('2FB4C8', '1590B0', '0E6A94', '0A4470', '062A50'), crest='DFFBFF', k=1.0, tint='1A1450', st=0)
def draw(c, t=2.05):
    g = cairo.LinearGradient(0, 0, 0, 760); [g.add_color_stop_rgb(i / 4, *rgb(q)) for i, q in enumerate(('0A0530', '221064', '5A2298', 'A83CB4', 'FF6A9A'))]; c.set_source(g); c.paint(); glow(c, 1230, 360, 820, rgb('9CFF6A'), .60)
    with light_('thumb9', 1.0):
        [flat_house9(c, x, y, q, i, 'thumb9') for x, y, q, i in ((790, 950, 330, 3), (1840, 900, 300, 5))]; toad9(c, 1215, 1200, 1130, -.03, t, base=False, wave=.02); sea9(c, t, 'thumb9', 836, 12)
    c.save(); poly(c, [(-20, -20), (720, -20), (610, H + 20), (-20, H + 20)]); c.clip(); asphalt9(c, 'day9'); wash(c, rgb('0C0F28'), .74); f = lambda c: (c.translate(322, 412), c.scale(352, 352), ctoad(c, 0, 1, .078)); dusty(c, f, 1, 2, soft_=.55); c.restore()
    line(c, [(720, -20), (610, H + 20)], 38, INK); line(c, [(720, -20), (610, H + 20)], 18, PAPER)
    w1, w2 = tw("IT'S", 192), tw('WAVING', 192); x = 74; text(c, "IT'S", x, 1016, 192, PAPER, stroke=46, align='l'); text(c, 'WAVING', x + w1 + 44, 1016, 192, SUN, stroke=46, align='l')
    with light_('thumb9', 1.0): c.save(); c.translate(1668, 0); c.scale(-1, 1); bustv(c, 0, 716, 212, t, hands=((-1.0, 3.1), (1.0, 3.1)), mood='shock', look=(.9, -.5), spark=1.1); c.restore()
    vignette(c, .06)
if __name__ == '__main__':
    import cv2, numpy as np, os
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); im = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-L9.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 94]); lab = im.copy(); cv2.rectangle(lab, (1150, 640), (1262, 704), (20, 20, 20), -1); cv2.putText(lab, '9:54', (1160, 688), cv2.FONT_HERSHEY_DUPLEX, 1.3, (255, 255, 255), 2, cv2.LINE_AA)
    small = np.hstack([cv2.resize(lab, (336, 188), interpolation=cv2.INTER_AREA), cv2.copyMakeBorder(cv2.resize(lab, (168, 94), interpolation=cv2.INTER_AREA), 0, 94, 0, 168, cv2.BORDER_CONSTANT, value=(24, 24, 24))]); cv2.imwrite('out/_thumb-L9-small.jpg', small, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(os.path.getsize('out/thumb-L9.jpg') // 1000, 'kB')
