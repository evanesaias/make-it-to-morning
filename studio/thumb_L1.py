"""python3 thumb_L1.py  -> out/thumb-L1.jpg (1280x720). From outside the cabin: he holds the guest book against the window."""
from L1_base import *
def words(c, x, y, size, rows=(("DON'T", 0, 3), ('WALK', 26, 8), ('OUT', 130, 5)), lead=.98, cols=('F01F2E', '14103A', '14103A'), fat=.125):
    import random
    for j, (s, dx, seed) in enumerate(rows):
        R = random.Random(seed); xx = x + dx; yy = y + size * lead * j; c.select_font_face('Patrick Hand', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        for ch in s:
            k = size * R.uniform(.94, 1.14); c.set_font_size(k); w = c.text_extents(ch)[4]; c.save(); c.translate(xx + w / 2, yy + R.uniform(-.05, .05) * size); c.rotate(R.uniform(-.13, .13)); c.new_path(); c.move_to(-w / 2, 0); c.text_path(ch)
            c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*rgb(cols[j])); c.set_line_width(size * fat); c.stroke_preserve(); c.fill(); c.restore(); xx += w * 1.10 + size * .035
def draw(c, t=1.0):
    # the warm room behind the glass
    vgrad(c, [(0, 'C4401C'), (.45, 'FF8A1E'), (1, 'D9481F')]); glow(c, 530, 470, 820, rgb('FFE14A'), 1.0); glow(c, 530, 470, 520, rgb('FFF08A'), .8)
    for y in range(-20, 1100, 118): line(c, [(0, y), (W, y)], 9, rgb('8A2A12'), .30)
    # him, cap turned away from the page
    c.save(); c.translate(530, 0); c.scale(-1, 1); bust(c, 0, 500, 300, t, hands=((-.9, 3.2), (.2, 3.2)), front=(False, False), mood='scared', look=(-.62, .08), tilt=.04, halo=False); c.restore()
    # the open page, pressed to the glass
    c.save(); c.translate(1352, 486); c.rotate(.012); rr(c, -482, -440, 964, 960, 34); c.set_source_rgba(*INK, .35); c.fill(); rr(c, -492, -456, 964, 960, 34); fill_stroke(c, rgb('2F7F78'), 22)
    rr(c, -458, -428, 900, 920, 16); grad(c, -458, 0, 442, 0, ((0, rgb('F0DDB0')), (.08, rgb('FFFBEC')), (1, rgb('FFFFFF')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    [line(c, [(-438, -318 + i * 90), (422, -318 + i * 90)], 4, rgb('9DB4DC'), .55) for i in range(9)]
    words(c, -388, -150, 292); c.restore()
    for x, y, r in ((888, 800, -.25), (1822, 690, .30)): c.save(); c.translate(x, y); c.rotate(r); [(rr(c, -86, -62 + 44 * i, 150, 50, 25), fill_stroke(c, rgb('F0562F'), 15)) for i in range(3)]; c.restore()
    # window frame, frost, icicles, snow: night outside, so everything out here is blue
    fr = rgb('2B2178'); [(c.rectangle(*q), fill_stroke(c, fr, 14)) for q in ((-30, -30, 92, 1140), (1862, -30, 92, 1140), (-30, -30, 1980, 76))]
    for x, y, r, a in ((62, 46, 260, .85), (1880, 40, 130, .85)): glow(c, x, y, r, rgb('9CC8FF'), a * .8)
    for x, h in ((96, 190), (214, 96), (330, 62), (862, 74), (1000, 52), (1760, 60), (1846, 170)):
        w = max(18, h * .27); poly(c, [(x - w, 34), (x + w, 34), (x + w * .1, 40 + h)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('7FC0FF'), 10); line(c, [(x - w * .35, 52), (x - w * .05, 40 + h * .6)], 6, (1, 1, 1), .85)
    c.new_path(); c.move_to(-40, 60); c.line_to(-40, -40); c.line_to(1960, -40); c.line_to(1960, 66); c.curve_to(1700, 22, 1500, 62, 1240, 36); c.curve_to(980, 14, 760, 66, 500, 42); c.curve_to(300, 24, 120, 82, -40, 60); c.close_path(); grad(c, 0, -20, 0, 70, ((0, rgb('4F8BFF')), (1, rgb('D3E6FF')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
    c.new_path(); c.move_to(-40, 730); c.curve_to(110, 750, 190, 930, 430, 966); c.curve_to(760, 1010, 900, 962, 1120, 984); c.curve_to(1400, 1012, 1590, 985, 1720, 930); c.curve_to(1820, 885, 1870, 770, 1960, 750); c.line_to(1960, 1120); c.line_to(-40, 1120); c.close_path(); grad(c, 0, 740, 0, 1080, ((0, rgb('EAF4FF')), (.45, rgb('8FBEFF')), (1, rgb('2F6BFF')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(15); c.stroke()
    [line(c, [(x, y), (x + w, y + 5)], 12, (1, 1, 1), .55) for x, y, w in ((150, 1020, 150), (640, 1046, 210), (1240, 1044, 170))]
    for x, y, r in ((150, 330, 11), (118, 560, 8), (214, 690, 12), (262, 220, 8), (866, 180, 10), (880, 420, 8), (838, 620, 11), (1880, 330, 10), (1890, 560, 8), (60, 420, 9), (300, 150, 7), (800, 120, 8), (1886, 180, 9), (700, 990, 9), (1010, 1030, 8), (1500, 1040, 10), (420, 1010, 8)): c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .95); c.fill()
    vignette(c, .08)
if __name__ == '__main__':
    s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3].copy(); im = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite('out/thumb-L1.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 94])
    small = np.vstack([np.hstack([cv2.resize(im, (336, 188), interpolation=cv2.INTER_AREA), cv2.copyMakeBorder(cv2.resize(im, (168, 94), interpolation=cv2.INTER_AREA), 0, 94, 0, 168, cv2.BORDER_CONSTANT, value=(24, 24, 24))])]); cv2.imwrite('out/_thumb-L1-small.jpg', small, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(os.path.getsize('out/thumb-L1.jpg') // 1000, 'kB')
