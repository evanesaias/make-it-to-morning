"""The thumbnail of GL04: python3 gl04_thumb.py out/gl04-thumb.jpg"""
import sys; dst = sys.argv[1]; sys.argv = ['x']
from gl04_base import *
LIT = dict(IN, sun=(-.30, .50, .85), sunc=(.78, .70, .58), ambs=(.58, .56, .64), ambg=(.42, .38, .44), low=rgb('5A78D8'), high=rgb('2A3C94'))
def pic_():
    K.clear(); put('box', T(0, 1.5, -2.2) @ S(16, 8, .1), rgb('4FB6E8')); put('box', T(0, -.05, 0) @ S(16, .1, 8), rgb('3A8FC8'))
    bear(T(-1.02, -.10, -.25) @ RY(.30) @ S(1.08), 1.0, cap=1, eye=.62, hands=((.52, 1.30, .42), (-.5, .82, .16)), look_=(.3, 0)); randy(T(.98, -.45, -1.0), 1.9, amp=.9, s=1.12)
    you(T(-.08, .02, .35) @ S(1.12), 1.0, mouth='grit', eye=1.3, brow=1.0, by=8, sweat=True, hands=((.26, 1.12, .30), (-.24, 1.12, .30)), look_=(-.5, 0))
    return K.shoot((.42, 1.62, 3.05), (.46, 1.50, 0), 42, LIT)
a = pic_().copy(); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND)
c.translate(1560, 700); c.rotate(-.05); c.set_source_rgb(1, 1, .96); c.rectangle(-330, -215, 660, 470); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke(); ctext(c, 'NO', 0, 0, 215, RED); ctext(c, 'WEIRDOS', 0, 168, 138, RED); c.set_source_rgb(*RED); c.set_line_width(18); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-280, 205); c.curve_to(-100, 188, 100, 220, 280, 198); c.stroke(); s.flush(); q = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4); al = 255 - q[:, :, 3:].astype(np.uint16); a = np.minimum(255, a.astype(np.uint16) * al // 255 + q[:, :, 2::-1]).astype(np.uint8)
cv2.imwrite(dst, cv2.cvtColor(cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR), [1, 92])
