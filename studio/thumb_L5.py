"""python3 thumb_L5.py  -> out/thumb-L5.jpg (1280x720). The only light in the whole desert is a phone booth, and it rings. For whom?"""
from L5_c import *
def draw(c, t=2.0):
    g = cairo.RadialGradient(640, 470, 60, 640, 470, 1500)
    for p, q in ((0, 'FFF3B0'), (.12, 'FFD055'), (.23, 'F08A3A'), (.36, '7A3A9E'), (.52, '2A2A8A'), (.72, '141A5E'), (1, '070A34')): g.add_color_stop_rgb(p, *rgb(q))
    c.set_source(g); c.paint(); R = random.Random(4)
    for i in range(130): x, y = R.uniform(0, W), R.uniform(0, 560); r = R.uniform(1.5, 4.5); (c.new_path(), c.arc(x, y, r, 0, 2 * math.pi), fillc(c, (1, 1, 1), .8)) if math.hypot(x - 640, y - 470) > 620 else None
    c.save(); c.translate(640, 440); [(c.rotate(math.pi / 9), poly(c, [(0, 0), (2100, -130), (2100, 130)]), fillc(c, SUN_L, .07)) for _ in range(18)]; c.restore()
    c.new_path(); c.move_to(-20, 800); c.curve_to(400, 730, 1200, 760, 1940, 820); c.line_to(1940, 1100); c.line_to(-20, 1100); c.close_path(); fillc(c, '2A1450'); c.save(); c.translate(640, 860); c.scale(1, .2); glow(c, 0, 0, 1100, rgb('FFD36A'), .95); c.restore()
    [(poly(c, P), fillc(c, '0E0E40')) for P in ([(-20, 790), (-20, 620), (150, 620), (180, 690), (210, 770)], [(1500, 800), (1560, 640), (1940, 640), (1940, 830)])]
    with light_('found5', .95): booth5(c, 620, 1010, 960, t, 1, None, ring=1.0, things='d')
    for r in (360, 450, 540): [(c.new_path(), c.arc(610, 400, r, a - .26, a + .26), c.set_source_rgb(*INK), c.set_line_width(40), c.stroke_preserve(), c.set_source_rgb(*PAPER), c.set_line_width(21), c.stroke()) for a in (math.pi,)]
    glow(c, 1390, 400, 620, rgb('8A5AE0'), .45)
    with light_('day5'): bust(c, 1400, 400, 292, t, hands=((-1.05, 1.02), (1.05, 1.02)) if False else ((-1.0, 3.1), (1.0, 3.1)), mood='shock', look=(-1, .05))
    grad(c, 0, 720, 0, H, ((0, (.04, .02, .14), 0), (.55, (.04, .02, .14), .72), (1, (.04, .02, .14), .92))); c.paint()
    s1, s2 = 250, 330; w1, w2 = tw("IT'S FOR", s1), tw('YOU', s2); x1 = (W - w1 - w2 - 70) / 2; x2 = x1 + w1 + 70
    [(c.rectangle(x + 40, 850, w - 80, 130), fillc(c, INK)) for x, w in ((x1, w1), (x2, w2))]; text(c, "IT'S FOR", x1, 1000, s1, PAPER, stroke=50, align='l'); text(c, 'YOU', x2, 1012, s2, rgb('FFD02E'), stroke=62, align='l'); vignette(c, .12)
if __name__ == '__main__':
    import cv2, numpy as np, os
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); im = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-L5.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 94])
    small = np.hstack([cv2.resize(im, (336, 188), interpolation=cv2.INTER_AREA), cv2.copyMakeBorder(cv2.resize(im, (168, 94), interpolation=cv2.INTER_AREA), 0, 94, 0, 168, cv2.BORDER_CONSTANT, value=(24, 24, 24))]); cv2.imwrite('out/_thumb-L5-small.jpg', small, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(os.path.getsize('out/thumb-L5.jpg') // 1000, 'kB')
