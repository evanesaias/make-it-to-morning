"""python3 thumb_L11.py  -> out/thumb-L11.jpg (1280x720). In a dark cave: him, his head as dark as the rest, with the grin of somebody who has just said that everything is fine, and Lucy, who smiles behind goggles full of mud and has no idea. Or so he thinks.
The corner at the lower right stays free of words: YouTube puts the length of the video there."""
from L11_f import *
def draw(c, t=100.3):
    g = cairo.LinearGradient(0, 0, W, H); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, '0B0A2C'), (.5, '1B1150'), (1, '4A1552'))]; c.set_source(g); c.paint(); R = random.Random(4)
    show = lambda: None; glow(c, 1450, 560, 1000, PINK, .34); glow(c, 430, 640, 800, (.30, .42, 1.0), .30)
    for i in range(3): c.new_path(); c.arc(1440, 640, 430 + 150 * i, 0, 2 * math.pi); c.set_source_rgba(*PINK, .22 - .06 * i); c.set_line_width(15 - 3 * i); c.stroke()      # her voice
    for xx, L_, w_ in ((60, 470, 120), (196, 300, 80), (1010, 520, 120), (1112, 370, 84), (900, 330, 76), (1868, 560, 130), (1770, 360, 84)): sv(c, f'M{xx - w_ * .6} -20 C{xx - w_ * .42} {L_ * .5} {xx - w_ * .10} {L_ * .86} {xx} {L_} C{xx + w_ * .10} {L_ * .86} {xx + w_ * .42} {L_ * .5} {xx + w_ * .6} -20 Z'); fill_stroke(c, rgb('2C2266'), 9)
    x, y, r = 1450, 640, 262
    lit11(c, (x - r * 3, 0, x + r * 3, H), lambda c: lb11(c, x, y, r, t, mood='happy', look=(-.35, 0), tilt=.05), .0, None, 0, DARKB, PINK, 1.0, 11)
    x, y, r = 520, 640, 292; rim = (.52, .62, 1.0)
    lit11(c, (x - r * 3, 0, x + r * 3, H), lambda c: hb11(c, x, y, r, t, 1.0, 0.0, mood='worry', look=(.9, 0), hands=((-1.0, 3.2), (1.0, 3.2))), .30, None, 0, DARKB, rim, .95, 11); disc(c, x, y, r * .955); fillc(c, (.055, .058, .165)); face11(c, x, y, r, 'grin', (.95, -.05), big=1.42); [line(c, [(x + r * (s_ * .36 + .12 - s_ * .16), y - r * (.42 - .0)), (x + r * (s_ * .36 + .12 + s_ * .15), y - r * .30)], r * .062, PAPER, .95) for s_ in (-1, 1)]; capdark11(c, x, y, r, 0, .40)
    sv(c, f'M{x - r * .80} {y - r * .28} C{x - r * .62} {y - r * .0} {x - r * .66} {y + r * .16} {x - r * .80} {y + r * .16} C{x - r * .94} {y + r * .16} {x - r * .98} {y - r * .0} {x - r * .80} {y - r * .28} Z'); fill_stroke(c, rgb('9CC8FF'), 9)
    w = [tw(q, 214) for q in ('SHE', "DOESN'T", 'KNOW')]; gap = 52; k = (W - 110) / (sum(w) + 2 * gap); sz = 214 * k; xx = 55
    for q, ww, col in zip(('SHE', "DOESN'T", 'KNOW'), w, (PAPER, SUN, PAPER)): text(c, q, xx, 40 + sz * .86, sz, col, stroke=46, align='l'); xx += (ww + gap) * k
    vignette(c, .10)
if __name__ == '__main__':
    import cv2, numpy as np, os
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); im = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-L11.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 94]); lab = im.copy(); cv2.rectangle(lab, (1150, 640), (1262, 704), (20, 20, 20), -1); cv2.putText(lab, '9:20', (1160, 688), cv2.FONT_HERSHEY_DUPLEX, 1.3, (255, 255, 255), 2, cv2.LINE_AA)
    small = np.hstack([cv2.resize(lab, (336, 188), interpolation=cv2.INTER_AREA), cv2.copyMakeBorder(cv2.resize(lab, (168, 94), interpolation=cv2.INTER_AREA), 0, 94, 0, 168, cv2.BORDER_CONSTANT, value=(24, 24, 24))]); cv2.imwrite('out/_thumb-L11-small.jpg', small, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(os.path.getsize('out/thumb-L11.jpg') // 1000, 'kB')
