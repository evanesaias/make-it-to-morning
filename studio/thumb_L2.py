"""python3 thumb_L2.py  -> out/thumb-L2.jpg (1280x720). The valley burns, and across it one single light is still on."""
from L2_base import *
from rig import cap
def star(c, x, y, r, col, k=1.0):
    """A lamp that shines straight at us."""
    glow(c, x, y, r * 5.2, col, .85 * k); glow(c, x, y, r * 2.4, mix(col, (1, 1, 1), .55), 1.0 * k)
    for a, l, w in ((0, 5.6, .30), (math.pi / 2, 4.2, .30), (math.pi / 4, 2.5, .20), (-math.pi / 4, 2.5, .20)):
        for s in (-1, 1): dx, dy = math.cos(a) * s, math.sin(a) * s; poly(c, [(x - dy * r * w, y + dx * r * w), (x + dx * r * l, y + dy * r * l), (x + dy * r * w, y - dx * r * w)]); c.set_source_rgba(1, 1, 1, .95 * k); c.fill()
    c.arc(x, y, r * .80, 0, 2 * math.pi); fillc(c, (1, 1, 1))
def draw(c, t=2.35):
    vgrad(c, [(0, '1B0A4A'), (.30, '5A0F55'), (.58, 'E8321F'), (.80, 'FF8A1E'), (1, 'FFD23F')]); stars(c, W, 300, 70, 5, .9); glow(c, 1000, 1080, 1250, rgb('FFB02E'), .75)
    ICE = rgb('5CC8FF'); lx, ly = 1392, 470
    # far mountains, then the one that counts
    poly(c, [(-20, 1100), (-20, 760), (160, 640), (330, 780), (560, 600), (760, 790), (980, 690), (1130, 800), (1130, 1100)]); fillc(c, '7A1440'); poly(c, [(1500, 1100), (1640, 760), (1760, 830), (1940, 660), (1940, 1100)]); fillc(c, '7A1440')
    glow(c, lx, ly, 640, ICE, .75)
    l, r = mount(c, lx, 690, 930, 1880, 1120, '2A1250', '180A36', '4A2A7A', 73, 46, 12); woodland(c, l, r, 690, 1100, ('1C0C3E', '120728'), 73, 240, 46, 100, .45); minitower(c, lx, 700, 330, rgb('0E0626')); star(c, lx, ly - 24, 62, ICE)
    # the sea of fire
    for x, y, s_, k in ((700, 1190, 470, 1), (900, 1210, 560, 2), (1120, 1200, 430, 3), (1330, 1220, 520, 4), (1560, 1200, 430, 5), (1760, 1220, 560, 6), (1930, 1200, 460, 7), (560, 1210, 520, 8), (60, 1180, 520, 9)): flame(c, x, y, s_, t + k * .37, 1, k)
    for i in range(70): R = random.Random(i); x, y, q = R.uniform(0, W), R.uniform(120, 860), R.uniform(3, 9); glow(c, x, y, q * 4, rgb('FF9A3E'), .5); c.arc(x, y, q, 0, 2 * math.pi); fillc(c, 'FFE08A')
    # him, lit by the fire from below and by the one light from the right
    x, y, r_ = 505, 560, 318; bust(c, x, y, r_, t, mood='scared', look=(.85, -.12), halo=False, tilt=-.05, hands=((-1.05, 3.4), (1.05, 3.4)), pack=True)
    c.save(); c.arc(x, y, r_ * .94, 0, 2 * math.pi); c.clip(); g = cairo.RadialGradient(x + r_ * 1.35, y + r_ * .05, 0, x + r_ * 1.35, y + r_ * .05, r_ * 1.45); g.add_color_stop_rgba(0, *ICE, .95); g.add_color_stop_rgba(.55, *ICE, .42); g.add_color_stop_rgba(1, *ICE, 0); c.set_source(g); c.paint(); g = cairo.LinearGradient(0, y + r_, 0, y + r_ * .10); g.add_color_stop_rgba(0, 1, .42, .10, .50); g.add_color_stop_rgba(1, 1, .42, .10, 0); c.set_source(g); c.paint(); c.restore()
    c.new_path(); c.arc(x, y, r_ * .90, -.10, .62); c.set_source_rgba(.88, .97, 1, .95); c.set_line_width(17); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for sg in (-1, 1):      # the same light twice, small, in his eyes
        ex, ey = x + (sg * .36 + .155) * r_, y + r_ * .035; glow(c, ex, ey, 44, ICE, .42)
        for a, l in ((0, 40), (math.pi / 2, 34)):
            for q in (-1, 1): dx, dy = math.cos(a) * q, math.sin(a) * q; poly(c, [(ex - dy * 7, ey + dx * 7), (ex + dx * l, ey + dy * l), (ex + dy * 7, ey - dx * 7)]); c.set_source_rgb(1, 1, 1); c.fill()
        c.arc(ex, ey, 11, 0, 2 * math.pi); fillc(c, (1, 1, 1))
    c.save(); c.translate(x, y); c.rotate(-.05); cap(c, r_, r_ * .115); c.restore()
    w1, w2 = tw('1', 330), tw('LEFT', 250); x0 = 1392 - (w1 + 56 + w2) / 2; text(c, '1', x0 + w1 / 2, 296, 330, rgb('8FE0FF'), stroke=46); text(c, 'LEFT', x0 + w1 + 56 + w2 / 2, 292, 262, PAPER, stroke=42); vignette(c, .10)
if __name__ == '__main__':
    import cv2, numpy as np, os
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); im = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-L2.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 94])
    small = np.hstack([cv2.resize(im, (336, 188), interpolation=cv2.INTER_AREA), cv2.copyMakeBorder(cv2.resize(im, (168, 94), interpolation=cv2.INTER_AREA), 0, 94, 0, 168, cv2.BORDER_CONSTANT, value=(24, 24, 24))]); cv2.imwrite('out/_thumb-L2-small.jpg', small, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(os.path.getsize('out/thumb-L2.jpg') // 1000, 'kB')
