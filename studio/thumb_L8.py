"""python3 thumb_L8.py  -> out/thumb-L8.jpg (1280x720). Two ends of the world like a playing card: he stands in the dark, she hangs upside down in bright day, and says good morning."""
from L8_d import *
OC['thumbn'] = dict(sky=('01030F', '030A2A', '07174C', '0E2F78', '1A56A8', '2F86CE'), snow=('5C90D0', '3A66AC', '20407E', '0E2350'), k=1.0, tint='0A1236', st=1, sea=('5C90D0',), crest='FFFFFF')
OC['thumbd'] = dict(sky=('FF9A1E', 'FFB62E', 'FFCE44', 'FFE068', 'FFEE96', 'FFF8C8'), snow=('FFFFFF', 'FFF4CC', 'FFE08A', 'FFC24E'), k=1.0, tint='8A4A20', st=0, sea=('FFFFFF',), crest='FFFFFF')
def draw(c, t=2.0):
    yl, tilt = 560, -.045
    c.save(); c.translate(960, yl); c.rotate(tilt); c.translate(-960, -yl)
    c.save(); c.rectangle(-300, -400, W + 600, yl + 400); c.clip(); sky8(c, 'thumbn', yl - 10, t, turn=.5); aurora8(c, t, yl + 120, .62); glow(c, 560, 380, 900, rgb('6AB4FF'), .38)
    with light_('thumbn', 1.0): rbust8(c, 470, 296, 192, t, hands=((-1.35, 2.6), (1.62, .95)), bends=(1, 1), hood=1, frost=.55, mood='shock', look=(.8, .5)); mic8(c, 470 + 1.62 * 192, 296 + .95 * 192 - 62, 168, .30, None, 1)
    c.restore()
    c.save(); c.translate(960, yl); c.rotate(math.pi); c.translate(-960, -yl); c.rectangle(-300, -400, W + 600, yl + 400); c.clip(); sky8(c, 'thumbd', yl, t, (1500, yl - 90, 170)); sun8(c, 1500, yl - 90, 150)
    with light_('nday8', 1.0): jbust8(c, 560, 300, 176, t, hands=((-1.2, 2.7), (1.55, 1.05)), bends=(1, 1), mood='laugh', look=(0, 0), talk=.8, phones=1); mic8(c, 560 + 1.55 * 176, 300 + 1.05 * 176 - 58, 156, .30, None, 1)
    c.restore()
    c.rectangle(-300, yl - 17, W + 600, 34); g = cairo.LinearGradient(0, yl - 17, 0, yl + 17); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, 'FFFFFF'), (.32, 'DCEBFF'), (.34, '3A2A5E'), (.5, 'FF6438'), (.66, '3A2A5E'), (.68, 'FFF1C0'), (1, 'FFFFFF'))]; c.set_source(g); c.fill(); [line(c, [(-300, yl + s * 17), (W + 300, yl + s * 17)], 11, INK) for s in (-1, 1)]
    c.restore()
    c.save(); c.translate(1384, 262); c.rotate(-.045); text(c, 'GOOD', 0, -40, 214, PAPER, stroke=46); text(c, 'MORNING?', 0, 166, 192, SUN, stroke=46); c.restore(); vignette(c, .06)
if __name__ == '__main__':
    import cv2, numpy as np, os
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); im = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-L8.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 94])
    small = np.hstack([cv2.resize(im, (336, 188), interpolation=cv2.INTER_AREA), cv2.copyMakeBorder(cv2.resize(im, (168, 94), interpolation=cv2.INTER_AREA), 0, 94, 0, 168, cv2.BORDER_CONSTANT, value=(24, 24, 24))]); cv2.imwrite('out/_thumb-L8-small.jpg', small, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(os.path.getsize('out/thumb-L8.jpg') // 1000, 'kB')
