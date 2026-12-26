"""python3 thumb_L3.py  -> out/thumb-L3.jpg (1280x720). He sits in the door of a very small raft. Something very large with one eye open stands behind him."""
from L3_base import *
def draw(c, t=2.2):
    AMB[:] = [1.0, rgb('0A2A3A'), .16]; vgrad(c, [(0, '050F22'), (.30, '0A3446'), (.58, '2E8F8C'), (.74, 'BFF0CE'), (1, 'BFF0CE')]); stars(c, W, 330, 60, 5, .8)
    X = 1400; glow(c, X, 640, 1000, rgb('D8FFE0'), .8); c.arc(X + 30, 400, 470, 0, 2 * math.pi); fillc(c, 'EFFFE8', .62)
    w = Water('storm', 800, amp=1.0, sharp=.3, foam=.3, rows=9, bottom=1180); w.draw(c, t, upto=3); s = 2420; tl = -.030; Y = 1180
    # the ship: a black wall with one eye open
    with light_('storm', .035, .02): penfront(c, X, Y, s, t, tl, foam=0)
    ex, ey = X - .062 * s * math.cos(tl) + .352 * s * math.sin(tl), Y - .352 * s * math.cos(tl) - .062 * s * math.sin(tl); R = .040 * s
    glow(c, ex, ey, 430, rgb('FFC93A'), .55); glow(c, ex, ey, 210, rgb('FFE27A'), .9); c.arc(ex, ey, R * 1.18, 0, 2 * math.pi); fill_stroke(c, rgb('E0921E'), 17); c.arc(ex, ey, R * .86, 0, 2 * math.pi); fill_stroke(c, rgb('FFE45C'), 12)
    c.new_path(); c.move_to(ex, ey - R * .74); c.curve_to(ex + R * .34, ey - R * .2, ex + R * .34, ey + R * .2, ex, ey + R * .74); c.curve_to(ex - R * .34, ey + R * .2, ex - R * .34, ey - R * .2, ex, ey - R * .74); c.close_path(); fillc(c, INK); c.arc(ex - R * .42, ey - R * .42, R * .15, 0, 2 * math.pi); fillc(c, (1, 1, 1), .9)
    w.draw(c, t, start=5, upto=6)
    # his very small house, and he
    AMB[:] = [1.0, rgb('0A2A3A'), .16]; x, y, z = 452, 1052, 1240; raft3(c, x, y, z, t, .035, None, anchor=False, painter=False, name=False); hx, hy, r = 462, 606, 262
    c.save(); c.rectangle(-100, -100, 1500, y - .13 * z + 100); c.clip(); bustv(c, hx, hy, r, t, hands=((-1.0, 3.0), (1.0, 3.0)), mood='shock', look=(.95, -.42), lit=1.0, tilt=-.05); c.save(); c.arc(hx, hy, r * .94, 0, 2 * math.pi); c.clip(); g = cairo.RadialGradient(hx + r * 1.3, hy - r * .5, 0, hx + r * 1.3, hy - r * .5, r * 1.5); g.add_color_stop_rgba(0, 1, .82, .25, .85); g.add_color_stop_rgba(.55, 1, .82, .25, .30); g.add_color_stop_rgba(1, 1, .82, .25, 0); c.set_source(g); c.paint(); c.restore(); c.restore()
    c.save(); c.translate(x, y); c.rotate(.035); c.scale(z, z); rr(c, -.478, -.193, .956, .125, .0625); fsq(c, RUB, .0125); line(c, [(-.44, -.163), (.44, -.163)], .016, Q('9FAAE6'), .75); c.restore(); [(c.arc(hx + k * r * 1.02, y - .175 * z + k * 14, 58, 0, 2 * math.pi), fsq(c, EMBER, 19)) for k in (-1, 1)]
    w.draw(c, t, start=8); text(c, 'BEHIND', 1392, 792, 196, PAPER, stroke=42); text(c, 'YOU', 1392, 990, 228, rgb('FFD23F'), stroke=46); vignette(c, .16)
if __name__ == '__main__':
    import cv2, numpy as np, os
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); im = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-L3.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 94])
    small = np.hstack([cv2.resize(im, (336, 188), interpolation=cv2.INTER_AREA), cv2.copyMakeBorder(cv2.resize(im, (168, 94), interpolation=cv2.INTER_AREA), 0, 94, 0, 168, cv2.BORDER_CONSTANT, value=(24, 24, 24))]); cv2.imwrite('out/_thumb-L3-small.jpg', small, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(os.path.getsize('out/thumb-L3.jpg') // 1000, 'kB')
