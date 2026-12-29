"""python3 thumb_L10.py  -> out/thumb-L10.jpg (1280x720). A page of a calendar: the 28th is crossed out, and out of the box after it, which should be empty, comes a train. And him.
The corner at the lower right stays free of words: YouTube puts the length of the video there."""
from L10_e import *
def draw(c, t=2.05):
    c.rectangle(0, 0, W, H); fillc(c, 'FFF1CF'); glow(c, 300, 300, 900, (1, 1, 1), .5); c.rectangle(0, 0, W, 132); fillc(c, 'F0412B'); [text(c, d, x, 98, 92, rgb('FFF6E9')) for d, x in (('S', 300), ('M', 1290))]; line(c, [(0, 132), (W, 132)], 14, INK)
    text(c, '28', 60, 372, 270, rgb('2E2A5C'), align='l'); [line(c, [(70, 372 - 210 * m0), (470, 372 - 210 * m1)], 34, rgb('F0412B')) for m0, m1 in ((0, 1), (1, 0))]
    P = [(700, 170), (980, 158), (1300, 176), (1620, 160), (1900, 172), (1960, 400), (1960, H + 40), (640, H + 40), (672, 860), (640, 640), (690, 420)]; Q_ = []
    R = random.Random(5)
    for (a, b), (d, e) in zip(P, P[1:] + P[:1]): [Q_.append((lerp(a, d, u) + R.uniform(-13, 13), lerp(b, e, u) + R.uniform(-13, 13))) for u in [i / 9 for i in range(9)]]
    c.save(); poly(c, Q_); c.clip(); g = cairo.LinearGradient(0, 150, 0, H); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, '180A52'), (.55, '3A1C9A'), (1, '5A2AC0'))]; c.set_source(g); c.paint(); glow(c, 1440, 560, 900, rgb('FFB03A'), .75); [(poly(c, [(1440, 560), (1440 + 1900 * math.cos(a), 560 + 1900 * math.sin(a)), (1440 + 1900 * math.cos(a + .13), 560 + 1900 * math.sin(a + .13))]), fillc(c, 'FF9A3C', .50)) for a in [i * math.pi / 11 for i in range(22)]]
    poly(c, [(1220, 1010), (1660, 1010), (2110, H + 60), (770, H + 60)]); fillc(c, '4A3A5A'); [line(c, [(1440 - 260 - 30 * i, 1010 + 26 * i), (1440 + 260 + 30 * i, 1010 + 26 * i)], 13, rgb('A87E5A')) for i in range(4)]
    with light_('car10', 1.0): nose10(c, 1440, 1046, 1.27, t, beam=1.0, halo=.55)
    glow(c, 1440, 1046 - 1.27 * 372, 230, rgb('FFFBE4'), .95); c.restore()
    poly(c, Q_); c.set_source_rgb(*INK); c.set_line_width(20); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); gustext10(c, '29?', 886, 420, 232, rgb('FFFFFF'), 'c', 12, .55, w=.125)
    with light_('dawn10', 1.0): moonl10(c, 330, 640, 60, .3); bust(c, 345, 660, 225, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='shock', look=(1.0, -.25), spark=1.2, tilt=-.05)
    screen(c, 760, 640, 520, 'FFC860', .22)
    w1, w2 = tw('NO SUCH', 196), tw('DAY', 196); x = 60; rr(c, x + 60, 900, w1 + w2 - 40, 100, 20); fillc(c, INK); text(c, 'NO SUCH', x, 1022, 196, PAPER, stroke=48, align='l'); text(c, 'DAY', x + w1 + 46, 1022, 196, SUN, stroke=48, align='l'); vignette(c, .05)
if __name__ == '__main__':
    import cv2, numpy as np, os
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); im = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-L10.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 94]); lab = im.copy(); cv2.rectangle(lab, (1150, 640), (1262, 704), (20, 20, 20), -1); cv2.putText(lab, '9:34', (1160, 688), cv2.FONT_HERSHEY_DUPLEX, 1.3, (255, 255, 255), 2, cv2.LINE_AA)
    small = np.hstack([cv2.resize(lab, (336, 188), interpolation=cv2.INTER_AREA), cv2.copyMakeBorder(cv2.resize(lab, (168, 94), interpolation=cv2.INTER_AREA), 0, 94, 0, 168, cv2.BORDER_CONSTANT, value=(24, 24, 24))]); cv2.imwrite('out/_thumb-L10-small.jpg', small, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(os.path.getsize('out/thumb-L10.jpg') // 1000, 'kB')
