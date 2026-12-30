"""The thumbnail of GL03: python3 gl03_thumb.py out/gl03-thumb.jpg"""
import sys; dst = sys.argv[1]; sys.argv = ['x']
from gl03_base import *
from gl03_a import NIGHT
LIT = dict(NIGHT, sun=(-.25, .55, .85), sunc=(.80, .74, .70), ambs=(.52, .54, .66), ambg=(.34, .34, .46), low=rgb('5A78D8'), high=rgb('2A3C94'))
def pic_():
    K.clear(); room(rgb('5C7BE0'), rgb('D8B080'), -3.0); sofa_(T(.15, -.10, -1.5) @ S(1.12)); toys(-3, 3, -.7, 1.2, 60, 4)
    snooze(1.0, lay((-.25, .72, -1.15), (1, .06, 0), (0, .25, .97), .52) @ S(1.25)); zzz(T(1.25, .70, -.75) @ S(1.5), 2.2)
    G = lay((-.42, 2.05, -.75), (.97, -.10, .22), (.10, -.42, .90), .92) @ S(1.35); h = ((.36, .98, .50), (-.44, 1.25, .30)); you(G, 1.0, hands=h, feet=((.16, .10, -.12), (-.14, .02, .06)), nod=-.10, eye=1.3, brow=1.0, by=6, mouth='grit', sweat=True, look_=(0, .3)); put('cyl', along((-.42, 2.2, -.8), (-.42, 4.2, -.9), .035), mix(ROBE, INK, .2)); put('cyl', G @ T(0, .90, 0) @ S(.262, .075, .212), mix(ROBE, INK, .22)); spat(G @ T(*h[0]) @ RX(.4) @ RZ(-.9), 0, 1.5)
    return K.shoot((1.25, 1.62, 1.95), (1.02, 1.55, -1.0), 44, LIT)
a = pic_().copy(); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND)
c.translate(1478, 0); c.rotate(-.04); ctext(c, 'OVER A', 0, 300, 165, WHITE, stroke=50); ctext(c, 'SPATULA', 0, 480, 182, rgb('FFD23F'), stroke=60); s.flush(); q = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4); al = 255 - q[:, :, 3:].astype(np.uint16); a = np.minimum(255, a.astype(np.uint16) * al // 255 + q[:, :, 2::-1]).astype(np.uint8)
cv2.imwrite(dst, cv2.cvtColor(cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR), [1, 92])
