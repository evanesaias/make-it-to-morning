"""Downhill From Here from inside (Long 13): `lobby13` (stairs, desk, forty keys that tremble with her heart, the flap board, a lamp made of skis, the automatic glass door with the snow behind it, `gdoor13`), `hall13` (a hallway like a tunnel, seven lamps, any of them on), `room13` (room twelve with its panel that says EMPTY and a heap of pillows),
`cellar13` (the basement and a door with a warm line under it), `den13` (the boiler room without a boiler, and who lives there), `kitchen13` (flour), the hotel's voice in a white box with a ring of light, `voice13`, and snow that is inside, `heap13`. Every room takes `ins`: how much snow lies in it. Use after `import widescreen`."""
import sys
from bearfolk import *
WALLU, WAIN, WAIND, CARP, DESK = 'EFDDB9', 'B87848', '8A5534', 'C8423E', 'A9683E'
def heap13(c, x0, x1, y, h0, h1, tod_col=('F3F7FF', 'C3D3F2'), seed=1, ink=.0, depth=700, step=26, bumps=1.0):
    """Snow on a floor from x0 to x1: h0 high at the left, h1 at the right, over the line y."""
    if max(h0, h1) < 1: return lambda x: y
    R = random.Random(seed); ph = [R.uniform(0, 6.3) for _ in range(3)]
    def Y(x): u = clamp((x - x0) / (x1 - x0)); h = lerp(h0, h1, ease(u)); return y - h - bumps * min(16, h * .22) * (.6 * math.sin(x / 120 + ph[0]) + .4 * math.sin(x / 47 + ph[1]))
    P = [(x, Y(x)) for x in range(int(x0), int(x1) + step, step)]; c.new_path(); c.move_to(x0, y + depth); [c.line_to(*p) for p in P]; c.line_to(P[-1][0], y + depth); c.close_path(); g = cairo.LinearGradient(0, y - max(h0, h1), 0, y + 200); g.add_color_stop_rgb(0, *Q(tod_col[0])); g.add_color_stop_rgb(1, *Q(tod_col[1])); c.set_source(g); c.fill(); line(c, P, 7, inkk(), .85 if ink == 0 else ink); return Y
def voice13(c, x, y, s, on=0.0, t=0.0, sock=0.0, lw=.05, talk=0.0):
    """The hotel's brand new computer: a white box like a pebble with a ring of light. sock: 0..1 a sock is pulled over it."""
    with At(c, x, y, s):
        oval(c, 0, .03, .46, .07); fillc(c, (0, 0, .05), .25); sv(c, 'M-.40 0 C-.48 -.42 -.40 -.92 0 -.94 C.40 -.92 .48 -.42 .40 0 C.22 .06 -.22 .06 -.40 0 Z'); fs(c, 'F6F8FF', lw); curve(c, 'M-.25 -.62 C-.22 -.76 -.14 -.82 -.04 -.84', .05, 'FFFFFF')
        a = on * (.65 + .35 * talk); disc(c, 0, -.42, .235); c.set_source_rgb(*mix(Q('AEB8D4'), rgb('5FE3F5'), a)); c.set_line_width(.075); c.stroke(); (glow(c, 0, -.42, .85, rgb('5FE3F5'), .65 * a) if a > .05 else None); [(disc(c, .10 * math.cos(q), -.42 + .10 * math.sin(q), .020), fl8(c, '8A93B4')) for q in (0, 1.57, 3.14, 4.71)]; [(oval(c, k * .08, -.42 - .01, .022, .030 + .04 * talk), fillc(c, rgb('5FE3F5'), a)) for k in (-1, 1)] if a > .3 else None
        if sock > .01:
            yb = lerp(-1.6, .02, ease(sock)); c.save(); c.translate(0, yb); sv(c, 'M-.46 0 C-.52 -.44 -.44 -1.0 -.06 -1.08 C.20 -1.36 .62 -1.44 .78 -1.20 C.90 -.98 .60 -.86 .46 -.66 C.50 -.42 .50 -.20 .46 0 C.24 .08 -.24 .08 -.46 0 Z'); fs(c, 'E8503E', lw); c.save(); sv(c, 'M-.46 0 C-.52 -.44 -.44 -1.0 -.06 -1.08 C.20 -1.36 .62 -1.44 .78 -1.20 C.90 -.98 .60 -.86 .46 -.66 C.50 -.42 .50 -.20 .46 0 C.24 .08 -.24 .08 -.46 0 Z'); c.clip(); [(c.rectangle(-.7, -.34 - .30 * i, 1.6, .12), fl8(c, 'FFF6E6')) for i in range(3)]; c.restore(); rr(c, -.50, -.13, 1.0, .17, .06); fs(c, 'FFF6E6', lw * .8); sv(c, 'M.40 -1.38 C.62 -1.46 .84 -1.30 .80 -1.12 C.68 -1.10 .50 -1.20 .40 -1.38 Z'); fl8(c, 'FFC23D'); c.restore()
def keyrack13(c, x, y, w, t=0.0, beat=0.0):
    """Forty keys on forty hooks. They swing a little when something beats below."""
    h = w * .62; rr(c, x, y, w, h, 12); fs(c, WAIND, 9); rr(c, x + 12, y + 12, w - 24, h - 24, 8); fl8(c, 'D9B27C')
    for r in range(5):
        for q in range(8):
            kx, ky = x + w * (.085 + .1185 * q), y + h * (.10 + .175 * r); a = beat * .55 * math.sin(t * 34 + q * 1.3 + r) + .02 * math.sin(t * 1.3 + q); disc(c, kx, ky, 4); fillc(c, inkk()); c.save(); c.translate(kx, ky); c.rotate(a); line(c, [(0, 0), (0, h * .06)], 4, Q('F2C14E')); rr(c, -w * .026, h * .055, w * .052, h * .075, 4); fs(c, ('E8503E', '2E8C7E', '3F6FC0', 'FFC23D', '9A6FD0')[r], 4); c.restore()
def skilamp13(c, x, y, s, on=1.0, sway=0.0, n=8):
    """A round lamp made of old skis."""
    c.save(); c.translate(x, y); c.rotate(sway); line(c, [(0, -400), (0, 0)], 9, inkk())
    for i in range(n): a = i / n * 2 * math.pi + .2; dx, dy = math.cos(a) * s, math.sin(a) * s * .22; col = ('E8503E', '2E8C7E', 'FFC23D', '3F6FC0')[i % 4]; line(c, [(-dx * .9, -dy * .9), (dx, dy)], 17, inkk()); line(c, [(-dx * .9, -dy * .9), (dx, dy)], 8, Q(col))
    oval(c, 0, 0, s * .78, s * .17); c.set_source_rgb(*inkk()); c.set_line_width(12); c.stroke(); oval(c, 0, 0, s * .78, s * .17); c.set_source_rgb(*Q(WAIN)); c.set_line_width(5); c.stroke()
    for i in range(6):
        a = i / 6 * 2 * math.pi; px, py = math.cos(a) * s * .78, math.sin(a) * s * .17 - 6
        if on > .05: glow(c, px, py - 12, s * .62, rgb('FFD27A'), .42 * on)
        rr(c, px - 9, py - 8, 18, 14, 3); fs(c, WAIND, 5); disc(c, px, py - 18, 12); fill_stroke(c, mix(Q('8A8E9E'), rgb('FFF3C4'), on), 5, inkk())
    c.restore()
def plant13(c, x, y, s, col='3E9A6A'):
    for i, a in enumerate((-1.1, -.6, -.2, .25, .65, 1.1)): sv(c, f'M{x} {y - s * .30} C{x + math.sin(a) * s * .2} {y - s * .7} {x + math.sin(a) * s * .5} {y - s * (.95 - abs(a) * .2)} {x + math.sin(a) * s * .75} {y - s * (.95 - abs(a) * .35)} C{x + math.sin(a) * s * .55} {y - s * .6} {x + math.sin(a) * s * .3} {y - s * .4} {x} {y - s * .30} Z'); fs(c, col, 6)
    poly(c, [(x - s * .22, y - s * .34), (x + s * .22, y - s * .34), (x + s * .16, y), (x - s * .16, y)]); fs(c, 'C98A5A', 7)
def bell13(c, x, y, s, press=0.0, ring=0.0):
    with At(c, x, y, s): rr(c, -.52, -.12, 1.04, .13, .04); fs(c, '35406E', .07); sv(c, 'M-.44 -.12 C-.44 -.52 -.20 -.66 0 -.66 C.20 -.66 .44 -.52 .44 -.12 Z'); fs(c, 'F2C14E', .07); curve(c, 'M-.28 -.24 C-.27 -.42 -.16 -.52 -.06 -.55', .06, 'FFF3C4'); line(c, [(0, -.66), (0, -.76 + .08 * press)], .10, inkk()); oval(c, 0, -.80 + .09 * press, .13, .07); fs(c, 'E9B23C', .06)
def cuckoo13(c, x, y, s, t=0.0, minute=0, out=0.0, hand=False):
    """A cuckoo clock like a small chalet. out: 0..1 the bird."""
    with At(c, x, y, s):
        sw = .35 * math.sin(t * math.pi * 1.6); line(c, [(0, .30), (.62 * math.sin(sw) * .5, .30 + .62)], .05, inkk()); disc(c, .31 * math.sin(sw), .92, .09); fs(c, 'F2C14E', .05); [(line(c, [(k * .20, .3), (k * .20, .82 + .1 * k)], .025, inkk()), oval(c, k * .20, .88 + .1 * k, .06, .12), fs(c, '7C4A2C', .04)) for k in (-1, 1)]
        rr(c, -.42, -.34, .84, .70, .04); fs(c, WAIN, .055); poly(c, [(-.60, -.28), (0, -.82), (.60, -.28), (.50, -.20), (0, -.66), (-.50, -.20)]); fs(c, ROOF, .055); disc(c, 0, .06, .24); fs(c, 'FFF6E6', .05); a, b = minute / 60 * 2 * math.pi, minute / 720 * 2 * math.pi; line(c, [(0, .06), (.17 * math.sin(a), .06 - .17 * math.cos(a))], .04, inkk()); line(c, [(0, .06), (.11 * math.sin(b), .06 - .11 * math.cos(b))], .05, inkk())
        rr(c, -.11, -.46, .22, .22, .03); fs(c, '2A1A20' if out > .05 else 'E8503E', .04)
        if out > .05: line(c, [(0, -.35), (.30 * out, -.33)], .05, inkk()); disc(c, .30 * out, -.36, .10); fs(c, 'FFC23D', .04); poly(c, [(.30 * out + .08, -.40), (.30 * out + .22, -.37), (.30 * out + .08, -.33)]); fs(c, 'E8503E', .03); disc(c, .30 * out + .03, -.39, .018); fillc(c, inkk())
# ---------------- the automatic door ----------------
def snowface13(c, x, y, w, h, t, ft, light=.5, hole=0.0, sky=None, dents=1.0, px=75.0):
    """What stands behind the glass: every night has laid its own layer. ft: how high; px: pixels per foot."""
    top = y + h - ft * px; c.save(); c.rectangle(x, y, w, h); c.clip(); tod = sky or 'storm13'; g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *skyc(tod, 1)); g.add_color_stop_rgb(1, *skyc(tod, 3)); c.set_source(g); c.paint()
    if ft * px < h + 200:
        R = random.Random(3); [(disc(c, x + (R.uniform(0, w) - t * 160 * R.uniform(.5, 1.2)) % w, y + (R.uniform(0, h) + t * 210 * R.uniform(.6, 1.2)) % h, R.uniform(2, 5)), fillc(c, (1, 1, 1), .8)) for _ in range(46)] if ft < 9 else None
        P = [(x + q, max(y - 60, top) - 9 * math.sin(q / 50) - 6 * math.sin(q / 21)) for q in range(-10, int(w) + 20, 12)]; c.new_path(); c.move_to(x - 10, y + h + 10); [c.line_to(*p) for p in P]; c.line_to(x + w + 10, y + h + 10); c.close_path(); g = cairo.LinearGradient(0, max(y, top), 0, y + h); g.add_color_stop_rgb(0, *Q(mix(rgb('B9CCF2'), rgb('F4F8FF'), light))); g.add_color_stop_rgb(1, *Q(mix(rgb('5E78B8'), rgb('A9BEE8'), light))); c.set_source(g); c.fill()
        for i, f in enumerate((1.2, 2.4, 3.3, 4.6, 5.5, 6.5, 7.4, 8.2)):      # the layers
            if f < ft - .3: yy = y + h - f * px; c.new_path(); c.move_to(x - 10, yy); [c.line_to(x + q, yy + 5 * math.sin(q / (40 + 9 * i) + i * 2)) for q in range(0, int(w) + 20, 14)]; c.set_source_rgba(*Q('4A62A6' if i % 2 else 'FFFFFF'), .34); c.set_line_width(5 + 3 * (i % 3)); c.stroke()
        R = random.Random(8); [(disc(c, x + R.uniform(0, w), max(y, top) + R.uniform(14, h), R.uniform(1.5, 3.6)), fillc(c, (1, 1, 1), R.uniform(.25, .7))) for _ in range(70)]
    if hole > .02:      # the tunnel he has dug: up and out
        cx, cy = x + w * .52, y + h * .50; rx, ry = w * .40 * hole, h * .47 * hole; oval(c, cx, cy, rx * 1.10, ry * 1.06); fillc(c, Q('8FA6DA'))
        for i in range(5): k = 1 - i * .17; oval(c, cx + w * .02 * i, cy - h * .045 * i, rx * k, ry * k); fillc(c, mix(Q('A9BEE8'), rgb('FFF0C8') if sky in ('sun13', 'blue13', 'april13') else Q('DDE6FA'), i / 4))
        oval(c, cx + w * .09, cy - h * .20, rx * .30, ry * .26); fillc(c, 'FFFBE6' if sky in ('sun13', 'blue13') else skyc(tod, 2))
    c.restore()
def gdoor13(c, x, y, w, h, t, ft=13.0, op=0.0, lit=0.0, red=1.0, sky='storm13', hole=0.0, light=.5, face=None, sign=True, wall=1.0):
    """The front door from inside. (x, y): upper left corner; op: 0..1 the panes slide apart; red 1: the sensor has seen nobody, 0: green. wall: 0 the snow has come in, 1 it stands like a wall with the door printed on it."""
    if face: face(c)
    else: snowface13(c, x, y, w, h, t, ft, light, hole, sky)
    if op > .05 and wall > .02 and ft > 6 and hole < .05:      # the print of the door in the snow
        a = wall * ease(op * 1.4); c.save(); c.rectangle(x, y, w, h); c.clip()
        for k in (0, 1): xx = x + k * w / 2; rr(c, xx + 14, y + 14, w / 2 - 28, h - 28, 8); c.set_source_rgba(*Q('4A62A6'), .55 * a); c.set_line_width(12); c.stroke(); rr(c, xx + 19, y + 19, w / 2 - 28, h - 28, 8); c.set_source_rgba(1, 1, 1, .55 * a); c.set_line_width(5); c.stroke()
        text(c, 'EMOCLEW', x + w / 2, y + h * .42, w * .11, Q('6E86C4')) if a > .4 else None; c.restore()
    c.save(); c.rectangle(x, y, w, h); c.clip()
    for k in (-1, 1):
        xx = x + (0 if k < 0 else w / 2) + k * w * .5 * .95 * op; rr(c, xx, y, w / 2, h, 4); c.set_source_rgba(.75, .90, 1, .13 + .10 * lit); c.fill(); poly(c, [(xx + w * .06, y + h * .05), (xx + w * .17, y + h * .05), (xx + w * .07, y + h * .52), (xx - w * .04, y + h * .52)]); c.set_source_rgba(1, 1, 1, .16); c.fill(); rr(c, xx + 9, y + 6, w / 2 - 18, h - 12, 6); c.set_source_rgb(*inkk()); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*Q('B9C4DC')); c.set_line_width(12); c.stroke()
    c.restore()
    if sign and op < .3: rr(c, x + w * .30, y + h * .37, w * .40, h * .085, 10); fs(c, 'FFF6E6', 7); text(c, 'WELCOME', x + w * .5, y + h * .428, w * .078, INK)
    rr(c, x - 30, y - 50, w + 60, 54, 8); fs(c, WAIND, 10); [(rr(c, x - 34 if k < 0 else x + w, y - 6, 34, h + 12, 6), fs(c, WAIND, 10)) for k in (-1, 1)]
    rr(c, x + w / 2 - 74, y - 58, 148, 40, 14); fs(c, 'F6F8FF', 8); disc(c, x + w / 2, y - 38, 9); fillc(c, mix(rgb('4BE07A'), rgb('FF4A4A'), red)); glow(c, x + w / 2, y - 38, 60, mix(rgb('4BE07A'), rgb('FF4A4A'), red), .55); [(disc(c, x + w / 2 + q, y - 38, 5), fillc(c, INK)) for q in (-34, 34)]
# ---------------- the lobby ----------------
LB = (0, -180, 2640, 1260); DOORX, DOORY, DOORW, DOORH = 1930, 250, 520, 600; BOARDX, BOARDY, BOARDW = 1235, 372, 560
def _lobbyback(c):
    """What never moves."""
    g = cairo.LinearGradient(0, -180, 0, 560); g.add_color_stop_rgb(0, *mix(Q(WALLU), INK, .22)); g.add_color_stop_rgb(1, *Q(WALLU)); c.set_source(g); c.rectangle(-40, -240, 2760, 840); c.fill()
    for r in range(-3, 9):
        for q in range(34): x, y = q * 80 + 40 * (r % 2), 30 + r * 66; [line(c, [(x - 9 * math.cos(a), y - 9 * math.sin(a)), (x + 9 * math.cos(a), y + 9 * math.sin(a))], 2.6, Q('D6BD8E'), .8) for a in (0, 1.05, 2.1)]
    c.rectangle(-40, 560, 2760, 292); fl8(c, WAIN); [line(c, [(x, 584), (x, 832)], 4, inkk(), .20) for x in range(0, 2700, 58)]; c.rectangle(-40, 552, 2760, 24); fs(c, WAIND, 6); c.rectangle(-40, 830, 2760, 22); fs(c, WAIND, 6)
    g = cairo.LinearGradient(0, 850, 0, 1080); g.add_color_stop_rgb(0, *Q('9A6038')); g.add_color_stop_rgb(1, *Q('C08450')); c.set_source(g); c.rectangle(-40, 852, 2760, 460); c.fill(); [line(c, [(-40, y), (2720, y)], 4, inkk(), .18) for y in (886, 934, 1000, 1090, 1200)]; [line(c, [(1300 + (x - 1300) * 1.0, 852), (1300 + (x - 1300) * 1.98, 1280)], 4, inkk(), .15) for x in range(-300, 2900, 130)]
    poly(c, [(1180, 878), (2420, 878), (2560, 1010), (1090, 1010)]); fs(c, CARP, 9); poly(c, [(1212, 890), (2404, 890), (2520, 996), (1136, 996)]); c.set_source_rgba(*Q('FFD98A'), .8); c.set_line_width(5); c.stroke()
    # stairs up, and the arch under them
    rr(c, -60, 402, 260, 26, 6); fs(c, WAIND, 8); c.rectangle(-60, 428, 230, 430); fl8(c, mix(Q(WAIN), INK, .25))
    n = 11
    for i in range(n): x, y = 640 - 44 * i, 852 - 39 * i; c.rectangle(x - 48, y - 39, 50, 39 + 852 - y); fs(c, WAIN, 6); rr(c, x - 54, y - 46, 62, 14, 5); fs(c, CARP, 6)
    for i in range(0, n, 1): x, y = 618 - 44 * i, 806 - 39 * i; line(c, [(x, y), (x, y - 118)], 13, inkk()); line(c, [(x, y), (x, y - 118)], 6, Q('E8C79A'))
    line(c, [(650, 700), (150, 256)], 27, inkk()); line(c, [(650, 700), (150, 256)], 14, Q(WAIND)); rr(c, 632, 660, 36, 196, 8); fs(c, WAIND, 8); disc(c, 650, 648, 24); fs(c, 'F2C14E', 8)
    sv(c, 'M70 854 L70 640 C70 560 300 560 300 640 L300 854 Z'); fill_stroke(c, mix((.02, .02, .06), Q('2A2038'), .5), 11, inkk()); [(c.rectangle(84 + 9 * i, 800 + 18 * i - 0, 206 - 14 * i, 12), fl8(c, WAIND, .5 - .1 * i)) for i in range(3)]; rr(c, 92, 516, 186, 50, 10); fs(c, '35406E', 7); text(c, 'BASEMENT', 185, 552, 34, Q('FFF6E6'))
    # the way to the rooms
    sv(c, 'M1590 854 L1590 330 C1590 262 1800 262 1800 330 L1800 854 Z'); fill_stroke(c, mix((.02, .02, .06), Q('2A2038'), .7), 12, inkk()); rr(c, 1612, 212, 166, 46, 10); fs(c, '35406E', 7); text(c, 'ROOMS', 1695, 246, 34, Q('FFF6E6'))
def lobby13(c, t, tod='dim13', cam=(1300, 540, 1.0), cells=None, k=None, lamp=1.0, ft=13.0, op=0.0, red=1.0, beat=0.0, voice=0.0, talk_=0.0, sock=0.0, actors=None, front=None, dark=0.0, holes=(), ins=0.0, sky='storm13', hole=0.0, light=.35, wall=1.0, minute=0, cuckoo=0.0, boardlit=1.0, sway=0.0, hallight=0.0, hot=None, desk=True, clear=0.0, over=None, shovel=True, wclock=True):
    """The whole lobby. cam: the point of the room in the middle of the picture, and the zoom. ins: 0..1 snow inside; clear: he has shovelled the way to the door free."""
    with light13(tod, k=k):
        with Look(c, *cam, box=LB):
            s = once(('lobby13', tod, k), 2760, 1520, lambda q: (q.translate(40, 220), _lobbyback(q)), False); c.set_source_surface(s, -40, -220); c.paint()
            if hallight > .02: sv(c, 'M1596 854 L1596 332 C1596 268 1794 268 1794 332 L1794 854 Z'); g = cairo.LinearGradient(0, 300, 0, 854); g.add_color_stop_rgba(0, 1, .80, .45, .85 * hallight); g.add_color_stop_rgba(1, .9, .5, .3, .45 * hallight); c.set_source(g); c.fill()
            (cuckoo13(c, 712, 300, 150, t, minute, cuckoo) if wclock else None); keyrack13(c, 792, 330, 130 * 1.35, t, beat)
            h = board13(c, BOARDX, BOARDY, BOARDW, cells or words13(('',) * 4), lit=boardlit, hot=hot) if cells else 0
            # behind the glass
            gdoor13(c, DOORX, DOORY, DOORW, DOORH, t, ft, op, lamp, red, sky, hole, light, wall=wall)
            plant13(c, 1868, 862, 150); [line(c, [(2520 + 34 * i, 850), (2532 + 34 * i, 380 - 14 * i)], 24, inkk()) or line(c, [(2520 + 34 * i, 850), (2532 + 34 * i, 380 - 14 * i)], 12, Q(q)) for i, q in enumerate(('E8503E', '3F6FC0', 'FFC23D'))]
            if shovel: line(c, [(2486, 470), (2494, 740)], 18, inkk()); line(c, [(2486, 470), (2494, 740)], 8, Q('D9A866')); sv(c, 'M2460 724 L2528 724 L2534 822 C2520 850 2470 850 2456 822 Z'); fs(c, '3F6FC0', 9)
            if desk:
                rr(c, 830, 664, 720, 200, 10); fs(c, DESK, 11); [(rr(c, 856 + 172 * i, 692, 150, 142, 8), c.set_source_rgba(*inkk(), .35), c.set_line_width(6), c.stroke()) for i in range(4)]; line(c, [(1130, 804), (1250, 706)], 15, inkk()); line(c, [(1130, 804), (1250, 706)], 7, Q('E8503E')); line(c, [(1250, 804), (1130, 706)], 15, inkk()); line(c, [(1250, 804), (1130, 706)], 7, Q('2E8C7E')); rr(c, 806, 632, 768, 40, 12); fs(c, 'C98A56', 10); bell13(c, 936, 634, 62); voice13(c, 1470, 636, 92, max(voice, .25), t, sock, talk=talk_)
            skilamp13(c, 1690, 96, 250, lamp, sway + .010 * math.sin(t * .9) + .025 * beat)
            if ins > .01: heap13(c, -40, 2700, 900 + 40 * (1 - ins), 118 * ins, (330 - 250 * clear) * ins ** .7, seed=4)
            if actors: actors(c)
        if dark > .02 or holes: night(c, dark, holes)
        if over: over(c)
    if front: front(c)
def chair13(c, x, y, s, face=1, col='E8503E'):
    """A big soft armchair, seen from the side."""
    with At(c, x, y, s, 0, face): rr(c, -.40, -.98, .24, .86, .10); fs(c, col, .035); rr(c, -.34, -.46, .74, .34, .08); fs(c, col, .035); rr(c, -.30, -.64, .66, .17, .08); fs(c, mix(rgb(col), (1, 1, 1), .12), .035); [line(c, [(q, -.12), (q, 0)], .07, inkk()) for q in (-.28, .32)]
def chairarm13(c, x, y, s, face=1, col='E8503E'):
    with At(c, x, y, s, 0, face): rr(c, -.34, -.70, .72, .15, .07); fs(c, col, .035); rr(c, .22, -.62, .14, .32, .04); fs(c, col, .035)
# ---------------- the hallway ----------------
def hall13(c, t, lamps=(0,) * 7, amb=.16, cam=(960, 540, 1.0), doors=0.0, ins=0.0, actors=None, front=None, endsnow=True, handle=0.0, tod='dark13', path=False, prints=None, dn=(12, 14, 10, 16, 8, 18)):
    """A straight hallway, seen from its near end. lamps[0] is the one farthest away. amb: how much one sees without any lamp. actors(c, P): P(x, y, z) -> (x, y, scale)."""
    F, YC = 1000.0, 1.40
    def P(X, Y, Z): return 960 + F * X / Z, 500 - F * (Y - YC) / Z, F / Z
    Zs = [1.15 + 1.45 * i for i in range(9)]; n = len(Zs) - 1; Lz = [Zs[7 - i] + .72 for i in range(7)]      # lamp i hangs at Lz[i]
    def b(z): return clamp(amb + sum(q * .95 * math.exp(-((z - lz) / 1.05) ** 2) for q, lz in zip(lamps, Lz)))
    with light13('warm13', k=1.0):
        with Look(c, *cam, box=(0, 0, 1920, 1080)):
            c.set_source_rgb(.02, .02, .07); c.paint(); cold = rgb('1B2458')
            def shade(col, v): return mix(mix(rgb('080A20'), mix(rgb(col), cold, .62), min(1, amb * 3.2)), rgb(col), clamp((v - amb) / (1 - amb))) if amb < 1 else rgb(col)
            for i in range(n - 1, -1, -1):
                z0, z1 = Zs[i], Zs[i + 1]; vm = b((z0 + z1) / 2)
                for (Xa, Ya), (Xb, Yb), col in (((-1.35, 0), (1.35, 0), 'B9764A'), ((-1.35, 2.62), (1.35, 2.62), 'F2E4C6'), ((-1.35, 0), (-1.35, 2.62), 'E9D3A8'), ((1.35, 0), (1.35, 2.62), 'E9D3A8')):
                    p = [P(Xa, Ya, z0)[:2], P(Xb, Yb, z0)[:2], P(Xb, Yb, z1)[:2], P(Xa, Ya, z1)[:2]]; poly(c, p); g = cairo.LinearGradient(p[0][0], p[0][1], p[3][0], p[3][1]); g.add_color_stop_rgb(0, *shade(col, b(z0))); g.add_color_stop_rgb(.5, *shade(col, vm)); g.add_color_stop_rgb(1, *shade(col, b(z1))); c.set_source(g); c.fill_preserve(); c.set_line_width(1.2); c.stroke()
                p = [P(-.62, .004, z0)[:2], P(.62, .004, z0)[:2], P(.62, .004, z1)[:2], P(-.62, .004, z1)[:2]]; poly(c, p); g = cairo.LinearGradient(0, p[0][1], 0, p[2][1]); g.add_color_stop_rgb(0, *shade('C8423E', b(z0))); g.add_color_stop_rgb(1, *shade('C8423E', b(z1))); c.set_source(g); c.fill()
                for sx in (-1, 1):      # wainscot, a door, its number
                    p = [P(sx * 1.35, .02, z0)[:2], P(sx * 1.35, .92, z0)[:2], P(sx * 1.35, .92, z1)[:2], P(sx * 1.35, .02, z1)[:2]]; poly(c, p); g = cairo.LinearGradient(p[0][0], 0, p[3][0], 0); g.add_color_stop_rgb(0, *shade(WAIN, b(z0))); g.add_color_stop_rgb(1, *shade(WAIN, b(z1))); c.set_source(g); c.fill(); line(c, [p[1], p[2]], max(2, 9 / z0), shade(WAIND, vm))
                    d0, d1 = z0 + .30, z0 + 1.15; k = shade('9A4A3E' if sx < 0 else '9A4A3E', vm); p = [P(sx * 1.33, 0, d0)[:2], P(sx * 1.33, 2.02, d0)[:2], P(sx * 1.33, 2.02, d1)[:2], P(sx * 1.33, 0, d1)[:2]]; poly(c, p); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, k, 13 / z0, shade('161832', vm)); hx, hy, hs = P(sx * 1.30, 1.0, d0 + .13 if sx < 0 else d0 + .13); disc(c, hx, hy, .035 * hs); fillc(c, shade('F2C14E', vm)); nx, ny, ns = P(sx * 1.33, 1.62, (d0 + d1) / 2); num = dn[(i * 2 + (sx > 0)) % len(dn)] + 12 * (i // 3)
                    if i < 4: c.save(); c.translate(nx, ny); c.scale(.55, 1); rr(c, -.15 * ns, -.12 * ns, .30 * ns, .22 * ns, .04 * ns); fillc(c, shade('F2C14E', vm)); text(c, str(num), 0, .06 * ns, .19 * ns, shade('161832', vm)); c.restore()
            # the end: a window full of snow
            a, e = P(-.55, .5, Zs[-1])[:2], P(.55, 2.0, Zs[-1])[:2]; q = [P(-1.35, 0, Zs[-1])[:2], P(1.35, 2.62, Zs[-1])[:2]]; c.rectangle(q[0][0], q[1][1], q[1][0] - q[0][0], q[0][1] - q[1][1]); fillc(c, shade('E9D3A8', b(Zs[-1]))); rr(c, a[0], e[1], e[0] - a[0], a[1] - e[1], 4); fill_stroke(c, mix(rgb('3C528E'), rgb('A9BEE8'), .4), 5, shade('161832', .6)); line(c, [(960, e[1]), (960, a[1])], 4, shade('161832', .6))
            for i in range(7):      # the lamps
                x, y, s_ = P(0, 2.58, Lz[i]); v = lamps[i]; line(c, [(x, y - .04 * s_), (x, y + .08 * s_)], .02 * s_, shade('161832', .5)); oval(c, x, y + .13 * s_, .17 * s_, .075 * s_); fill_stroke(c, mix(shade('8A8E9E', amb), rgb('FFF3C4'), v), .022 * s_, shade('161832', .5 + v))
                if v > .03: glow(c, x, y + .14 * s_, 1.15 * s_, rgb('FFD07A'), .55 * v)
            if ins > .01:
                for i in range(n - 1, -1, -1): z = Zs[i] + .4; h = .62 * ins * (.85 + .15 * math.sin(i * 2.1)); pts = [P(-1.35 + 2.7 * j / 20, h * (1 + .22 * math.cos(j / 20 * 2 * math.pi)) + .03 * math.sin(j * 1.7 + i), z)[:2] for j in range(21)]; c.new_path(); c.move_to(pts[0][0], 1200); [c.line_to(*q) for q in pts]; c.line_to(pts[-1][0], 1200); c.close_path(); v = b(z); g = cairo.LinearGradient(0, pts[10][1], 0, pts[10][1] + 260 / z); g.add_color_stop_rgb(0, *mix(rgb('8FA4DA'), rgb('FFF8EC'), clamp(v + .25))); g.add_color_stop_rgb(1, *mix(rgb('4A62A8'), rgb('D9C6CC'), clamp(v + .05))); c.set_source(g); c.fill()
            if actors: actors(c, P)
    if front: front(c)
# ---------------- room twelve ----------------
def panel13(c, x, y, s, state='EMPTY', t=0.0, wave=0.0, frost=0.0):
    """The panel on the wall: a bed, nobody in it, the heat is off."""
    with At(c, x, y, s):
        rr(c, -.62, -.62, 1.24, 1.24, .20); fs(c, 'F6F8FF', .05); rr(c, -.50, -.50, 1.0, 1.0, .12); fill_stroke(c, rgb('16203E'), .03, inkk()); col = rgb('5FE3F5'); glow(c, 0, 0, .9, col, .22)
        text(c, 'ROOM 12', 0, -.28, .17, col); rr(c, -.34, -.02, .09, .22, .02); fillc(c, col); rr(c, -.30, .08, .64, .09, .03); fillc(c, col); line(c, [(.33, .1), (.33, .2)], .05, col); rr(c, -.22, -.01, .17, .08, .03); fillc(c, col)
        if state == 'EMPTY': b = .55 + .45 * (math.sin(t * 5) > -.3); text(c, 'EMPTY', 0, .41, .20, mix(rgb('16203E'), rgb('FF6A5A'), b))
        else: disc(c, .06, -.02, .10); fillc(c, 'FFC23D'); text(c, state, 0, .41, .20, rgb('7CF0A0'))
def room13(c, t, tod='dim13', cam=(960, 540, 1.0), k=None, n=0, gone=None, who=None, at=None, lamp=1.0, cold=0.0, actors=None, front=None, state='EMPTY', doorlight=0.0, handle=0.0, beat=0.0, dark=0.0, holes=(), shadow=0.0, glass=True, mattress=True, pancakes=0, snowwin=1.0, door=0.0):
    """Room twelve. n: how many pillows lie on the bed (of forty); who(c): somebody between them."""
    with light13(tod, k=k):
        with Look(c, *cam, box=(-120, -40, 2060, 1100)):
            def back(c):
                g = cairo.LinearGradient(0, 0, 0, 820); g.add_color_stop_rgb(0, *mix(Q('B9CFC4'), INK, .18)); g.add_color_stop_rgb(1, *Q('C9DDD0')); c.set_source(g); c.rectangle(-160, -80, 2300, 960); c.fill(); [line(c, [(x, -60), (x, 820)], 10, Q('AFC8BC'), .8) for x in range(-100, 2100, 84)]; c.rectangle(-160, 820, 2300, 400); fl8(c, 'A66E44'); [line(c, [(-160, y), (2140, y)], 4, inkk(), .18) for y in (868, 934, 1020)]; c.rectangle(-160, 800, 2300, 24); fs(c, WAIND, 6)
                line(c, [(560, 170), (880, 420)], 26, inkk()); line(c, [(560, 170), (880, 420)], 14, Q('E8503E')); line(c, [(880, 170), (560, 420)], 26, inkk()); line(c, [(880, 170), (560, 420)], 14, Q('2E8C7E'))
                oval(c, 760, 960, 720, 66); fl8(c, 'C8423E'); oval(c, 760, 960, 660, 54); c.set_source_rgba(*Q('FFD98A'), .7); c.set_line_width(6); c.stroke()
            s = once(('room13', tod, k), 2300, 1200, lambda q: (q.translate(160, 80), back(q)), False); c.set_source_surface(s, -160, -80); c.paint()
            # window, full of snow
            rr(c, 60, 210, 250, 300, 8); fl8(c, mix(rgb('7C92CE'), rgb('E4ECFB'), .5 * snowwin)); [line(c, [(66, 250 + 52 * i), (150, 244 + 52 * i), (304, 254 + 52 * i)], 6, Q('FFFFFF' if i % 2 else '5E78B8'), .4) for i in range(5)]; rr(c, 60, 210, 250, 300, 8); c.set_source_rgb(*inkk()); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*Q(WAIN)); c.set_line_width(12); c.stroke(); line(c, [(185, 214), (185, 506)], 15, inkk()); line(c, [(185, 214), (185, 506)], 6, Q(WAIN)); rr(c, 30, 512, 310, 26, 6); fs(c, WAIN, 8)
            # the door
            rr(c, 1690, 262, 270, 566, 8); fs(c, WAIND, 11); rr(c, 1712, 284, 226, 540, 4); fs(c, '9A4A3E', 9); [(rr(c, 1740, y, 170, 200, 6), c.set_source_rgba(*inkk(), .35), c.set_line_width(6), c.stroke()) for y in (316, 560)]; text(c, '12', 1825, 456, 92, Q('F2C14E')); c.save(); c.translate(1738, 560); disc(c, 0, 0, 16); fs(c, 'F2C14E', 6); c.rotate(.95 * handle); rr(c, -6, -10, 74, 20, 9); fs(c, 'F2C14E', 6); c.restore()
            if doorlight > .02: g = cairo.LinearGradient(0, 822, 0, 960); g.add_color_stop_rgba(0, 1, .80, .42, .95 * doorlight); g.add_color_stop_rgba(1, 1, .75, .4, 0); poly(c, [(1716, 820), (1934, 820), (2010, 970), (1590, 970)]); c.set_source(g); c.fill(); c.rectangle(1714, 812, 222, 12); fillc(c, 'FFE2A0', doorlight); glow(c, 1825, 820, 200, rgb('FFC860'), .5 * doorlight)
            if shadow > .02: x = 1825 + 40 * (1 - shadow); [(oval(c, x + q, 822, 40, 12), fillc(c, (.03, .02, .08), .95 * shadow), poly(c, [(x + q - 38, 822), (x + q + 38, 822), (x + q + 66, 962), (x + q - 74, 962)]), fillc(c, (.03, .02, .08), .72 * shadow)) for q in (-46, 50)]
            panel13(c, 1500, 430, 190, state, t)
            # night stand
            rr(c, 1186, 610, 170, 216, 8); fs(c, WAIN, 9); rr(c, 1204, 660, 134, 62, 6); c.set_source_rgba(*inkk(), .4); c.set_line_width(6); c.stroke(); disc(c, 1271, 691, 8); fl8(c, 'F2C14E'); rr(c, 1172, 594, 198, 26, 8); fs(c, 'C98A56', 8); line(c, [(1310, 594), (1310, 520)], 14, inkk()); poly(c, [(1262, 520), (1358, 520), (1334, 436), (1286, 436)]); fill_stroke(c, mix(Q('E9D3A8'), rgb('FFE9A8'), lamp), 9, inkk()); (glow(c, 1310, 480, 420, rgb('FFD07A'), .50 * lamp) if lamp > .02 else None)
            if glass:
                rr(c, 1200, 536, 52, 60, 6); c.set_source_rgba(.80, .92, 1, .30); c.fill(); r = beat; c.rectangle(1204, 556, 44, 38); fillc(c, rgb('7FC4F0'), .75); [(oval(c, 1226, 556, 20 * q, 4 * q), c.set_source_rgba(1, 1, 1, .9 * r), c.set_line_width(2.5), c.stroke()) for q in (.4 + .4 * (1 - r), .7 + .3 * (1 - r))] if r > .05 else None; rr(c, 1200, 536, 52, 60, 6); c.set_source_rgb(*inkk()); c.set_line_width(6); c.stroke()
            # bed
            rr(c, 300, 430, 46, 420, 14); fs(c, WAIND, 10); rr(c, 1086, 590, 40, 262, 12); fs(c, WAIND, 10); rr(c, 320, 716, 790, 84, 12); fs(c, WAIN, 10); rr(c, 334, 650, 766, 88, 26); fs(c, 'FFFDF6', 10); [curve(c, f'M{400 + 130 * i} 668 C{420 + 130 * i} 690 {470 + 130 * i} 700 {500 + 130 * i} 690', 4, 'B9C3E4', .9) for i in range(5)]
            if who and n == 0: who(c)
            if n: pile13(c, 716, 640, n, .98, 158, gone, who, at)
            if pancakes: [(oval(c, 1230, 592 - 14 * i, 46, 13), fs(c, 'E0A050', 6)) for i in range(pancakes)]
            if cold > .02:      # frost creeps in from the corners
                g = cairo.RadialGradient(900, 560, 480, 900, 560, 1300); g.add_color_stop_rgba(0, .85, .94, 1, 0); g.add_color_stop_rgba(1, .85, .94, 1, .55 * cold); c.set_source(g); c.paint(); R = random.Random(5); [line(c, [(x, y), (x + math.cos(a) * q, y + math.sin(a) * q)], 3, (1, 1, 1), .5 * cold) for x, y in ((-60, -30), (1980, -30), (-60, 1040), (1980, 1040)) for a, q in ((R.uniform(0, 6.28), R.uniform(80, 420)) for _ in range(16))]
            if actors: actors(c)
        if dark > .02 or holes: night(c, dark, holes)
    if front: front(c)
# ---------------- the basement ----------------
def note13(c, x, y, s, rot=-.05, lines_=('BOILER', 'REMOVED', 'IN OCTOBER'), sign='Barb', big=True):
    with At(c, x, y, s, rot): c.save(); c.translate(.03, .04); rr(c, -.5, -.55, 1.0, 1.1, .03); fillc(c, (0, 0, .05), .3); c.restore(); rr(c, -.5, -.55, 1.0, 1.1, .03); fs(c, 'FFF3B8', .022); rr(c, -.16, -.62, .32, .13, .02); c.set_source_rgba(.75, .85, .95, .75); c.fill(); [text(c, q, 0, -.22 + .25 * i, .215 if i < 2 else .185, Q('2A2F55'), font='Patrick Hand', bold=True) for i, q in enumerate(lines_)]; text(c, sign, .26, .46, .19, Q('C8423E'), font='Patrick Hand', bold=True)
def hanger13(c, x, y, s, rot=0.0, k=1.0, words=('DO NOT', 'DISTURB')):
    """The sign that every hotel has."""
    if k < .02: return
    with At(c, x, y, s * k, rot): c.save(); c.translate(.03, .04); rr(c, -.30, 0, .60, 1.36, .10); fillc(c, (0, 0, .05), .3); c.restore(); rr(c, -.30, 0, .60, 1.36, .10); fs(c, 'E8503E', .035); disc(c, 0, .20, .135); fill_stroke(c, mix(Q('4A5A4A'), INK, .3), .035, inkk()); text(c, words[0], 0, .60, .155, Q('FFF6E6')); text(c, words[1], 0, .77, .135, Q('FFF6E6')); text(c, 'z', -.10, 1.04, .22, Q('FFC23D')); text(c, 'z', .02, 1.12, .18, Q('FFC23D')); text(c, 'z', .12, 1.20, .14, Q('FFC23D'))
CB = (-60, -40, 2300, 1120); CDX, CDY, CDW, CDH = 1300, 270, 330, 590
def cellar13(c, t, cam=(1100, 540, 1.0), k=.46, glow_=1.0, note=True, open_=0.0, sign=0.0, ins=0.0, actors=None, front=None, dark=0.0, holes=(), light=0.0, dust=0.0, inside=None, drip=True, beat=0.0, tod='cell13', handle=0.0, behind=None, over=None):
    """The basement: stairs down on the left, pipes, and the door. glow_: the warm line round it. open_: 0..1 how far it stands open. light: a lamp somebody holds near the door."""
    with light13(tod, k=k):
        with Look(c, *cam, box=CB):
            def back(c):
                c.rectangle(-100, -80, 2500, 960); fl8(c, '8A7F92'); R = random.Random(3)
                for r in range(15):
                    for q in range(21): x, y = -100 + q * 122 + 61 * (r % 2), -70 + r * 64; rr(c, x + 4, y + 4, 114, 56, 8); fl8(c, mix(rgb('A096A8'), rgb('6E6478'), R.random()))
                c.rectangle(-100, 860, 2500, 400); fl8(c, '6A6072'); [line(c, [(-100, y), (2400, y)], 4, inkk(), .25) for y in (900, 966)]; c.rectangle(-100, 850, 2500, 14); fl8(c, '4A4256')
                [(line(c, [(-100, y), (2400, y)], w + 9, inkk()), line(c, [(-100, y), (2400, y)], w, Q(q)), line(c, [(-100, y - w * .25), (2400, y - w * .25)], w * .18, (1, 1, 1), .25)) for y, w, q in ((70, 30, 'B9763E'), (128, 22, '7A8AA8'))]; [(rr(c, x, 46, 34, 104, 6), fs(c, '5A6488', 7)) for x in (240, 900, 1740)]
                for i in range(12): x, y = 20 + 52 * i, 330 + 44 * i; c.rectangle(-100, y, x + 112, 48); fs(c, '7C7288', 7)
                line(c, [(-60, 96), (700, 720)], 24, inkk()); line(c, [(-60, 96), (700, 720)], 11, Q('B9763E')); [line(c, [(120 + 145 * i, 246 + 119 * i), (120 + 145 * i, 420 + 119 * i)], 13, inkk()) for i in range(4)]
                [(rr(c, 830 + 96 * i, 700 - 40 * (i % 2), 84, 160 + 40 * (i % 2), 6), fs(c, ('A9683E', 'B9834E', '8A5534')[i % 3], 8), text(c, ('SKIS', 'LOST', 'MUGS', 'LOST')[i], 872 + 96 * i, 790 - 20 * (i % 2), 25, Q('FFF3D8'))) for i in range(4)]
            s = once(('cellar13', k, tod), 2500, 1300, lambda q: (q.translate(100, 80), back(q)), False); c.set_source_surface(s, -100, -80); c.paint(); x, y, w, h = CDX, CDY, CDW, CDH
            if behind: behind(c)
            rr(c, x - 34, y - 34, w + 68, h + 40, 10); fs(c, '4A4256', 11); c.rectangle(x, y, w, h + 2); fillc(c, mix(rgb('FF8A3C'), rgb('3A1420'), .35 if open_ > .02 else .0))
            if inside and open_ > .02: c.save(); c.rectangle(x, y, w, h); c.clip(); inside(c); c.restore()
            if glow_ > .02 and open_ < .98: glow(c, x + w / 2, y + h, 420, rgb('FF9A4A'), .50 * glow_); c.rectangle(x - 2, y - 4, w + 4, h + 8); c.set_source_rgba(1, .62, .25, .95 * glow_); c.set_line_width(12); c.stroke()
            ww = w * (1 - .80 * open_); sk = 60 * open_; poly(c, [(x + w - ww, y - sk * .6), (x + w, y), (x + w, y + h), (x + w - ww, y + h + sk * .8)]) if open_ > .01 else rr(c, x + 5, y + 5, w - 10, h - 8, 8); fs(c, '3E7A6A', 12); c.save(); c.translate(x + w - ww, 0); c.scale(ww / w, 1)
            [(rr(c, 34, y + q, w - 70, 230, 10), c.set_source_rgba(*inkk(), .45), c.set_line_width(7), c.stroke()) for q in (36, 316)]; [(disc(c, a, y + q, 7), fl8(c, '9FD0C0')) for a in (20, w - 18) for q in (20, 150, 290, 430, h - 26)]
            rr(c, 58, y + 64, w - 116, 62, 8); fs(c, 'F2C14E', 7); text(c, 'BOILER ROOM', w / 2, y + 106, 31, inkk()); c.save(); c.translate(48, y + 336); disc(c, 0, 0, 21); fs(c, 'C9D2E4', 7); c.rotate(.6 * handle); rr(c, -8, -12, 104, 24, 11); fs(c, 'C9D2E4', 7); c.restore()
            if note: note13(c, w * .60, y + 236, 172)
            if sign > .02: hanger13(c, 92, y + 336, 220, .05 * math.sin(t * 2.0) * math.exp(-(t % 60) * .0), sign)
            c.restore()
            if drip:
                for i, px in enumerate((560, 1180, 1900)): u = (t * .55 + i * .37) % 1; (disc(c, px, 150 + 700 * u * u, 6), fillc(c, rgb('A9D8F0'), .9)) if u < .95 else (oval(c, px, 862, 22, 5), c.set_source_rgba(.7, .88, 1, .6), c.set_line_width(3), c.stroke())
            if ins > .01: heap13(c, -100, 2400, 880, 330 * ins, 150 * ins, seed=7)
            if actors: actors(c)
            if dust > .02: R = random.Random(4); [(disc(c, R.uniform(-40, 2280), (R.uniform(0, 1100) + t * 40 * R.uniform(.3, 1)) % 1100, R.uniform(3, 11)), fillc(c, (.85, .90, 1), .55 * dust * R.random())) for _ in range(120)]; [soft(c, R.uniform(0, 700), R.uniform(250, 900), R.uniform(160, 380), R.uniform(80, 200), (.85, .90, 1), .30 * dust) for _ in range(9)]
        if dark > .02 or holes: night(c, dark, holes)
        if over: over(c)
    if front: front(c)
# ---------------- the boiler room ----------------
DX, DY, DS = 1010, 880, 560                  # where she lies, and how big
def den13(c, t, cam=(960, 540, 1.0), k=.80, heat=1.0, beat=0.0, cubs=3, mask=1.0, hums=0.0, robe=True, boiler=0.0, bear=True, actors=None, front=None, dark=0.0, holes=(), tod='den13', nums=None, pops=(1, 1, 1), chute=0.0, nest=1.0, over=None, yawn=0.0, roll=0.0, movers=None, breath=None):
    """boiler: 1 the old boiler is still there. chute: 0..1 the hatch of the old coal chute is open, one sees outside. nest: how many of the forty pillows are here (0..1)."""
    with light13(tod, k=k):
        with Look(c, *cam, box=(-160, -60, 2080, 1140)):
            def back(c):
                c.rectangle(-220, -120, 2500, 1000); fl8(c, '8A4A48'); R = random.Random(5)
                for r in range(16):
                    for q in range(23): x, y = -220 + q * 112 + 56 * (r % 2), -110 + r * 62; rr(c, x + 4, y + 4, 104, 54, 7); fl8(c, mix(rgb('B0665A'), rgb('7E4246'), R.random()))
                c.rectangle(-220, 850, 2500, 400); fl8(c, '6E4648'); [line(c, [(-220, y), (2280, y)], 4, inkk(), .22) for y in (896, 960, 1040)]; c.rectangle(-220, 840, 2500, 14); fl8(c, '4A2E38')
                rr(c, 640, 150, 620, 700, 200); fl8(c, '6A383E', .55); rr(c, 640, 150, 620, 700, 200); c.set_source_rgba(*inkk(), .28); c.set_dash([22, 18]); c.set_line_width(7); c.stroke(); c.set_dash([])      # where the boiler stood
                [(line(c, [(a, -60), (a, b)], 44, inkk()), line(c, [(a, -60), (a, b)], 28, Q('B9763E')), oval(c, a, b, 24, 9), fs(c, '3A2430', 7)) for a, b in ((820, 120), (1090, 90))]
            s = once(('den13', k, tod), 2500, 1360, lambda q: (q.translate(220, 120), back(q)), False); c.set_source_surface(s, -220, -120); c.paint()
            # the coal chute, up on the left
            poly(c, [(120, 210), (380, 210), (420, 470), (80, 470)]); fs(c, '4A4256', 10); poly(c, [(146, 232), (354, 232), (384, 446), (116, 446)]); fillc(c, mix(rgb('8FA6DA'), rgb('DDE8FB'), .4 + .4 * chute)); (heap13(c, 116, 384, 446, 80, 30, seed=2, depth=2) if chute < .5 else None); [line(c, [(150 + 24 * i, 470), (142 + 24 * i, 530)], 5, Q('3A2430'), .8) for i in range(4)]
            # the heater on the wall
            rr(c, 1500, 360, 330, 200, 16); fs(c, 'F6F8FF', 10); [(rr(c, 1526, 386 + 42 * i, 278, 22, 10), fillc(c, mix(Q('6A5A66'), rgb('FF7A2E'), heat * (.8 + .2 * math.sin(t * 3 + i))))) for i in range(4)]; (glow(c, 1665, 460, 760, rgb('FF8A3C'), .42 * heat) if heat > .03 else None); disc(c, 1800, 575, 8); fillc(c, '4BE07A')
            if boiler > .02: a = boiler; c.save(); c.translate(950, 850); c.scale(1, 1); rr(c, -250, -640, 500, 640, 150); fs(c, '6E7A9C', 13); rr(c, -160, -300, 320, 190, 26); fs(c, '3A3450', 10); [line(c, [(-120 + 60 * i, -280), (-120 + 60 * i, -130)], 14, Q('FF8A3C')) for i in range(5)]; [(disc(c, q, -470, 52), fs(c, 'FFF6E6', 9), line(c, [(q, -470), (q + 26 * math.sin(t * 2 + q), -496)], 7, inkk())) for q in (-80, 80)]; c.restore()
            if movers: movers(c)
            if nest > .02:      # her nest of pillows
                R = random.Random(12); P_ = [(R.gauss(0, 1), R.random(), R.uniform(-.5, .5)) for _ in range(26)]
                for i, (a, b, r) in enumerate(sorted(P_, key=lambda q: q[1])):
                    if i / 26 < nest: pillow13(c, DX + max(-1.35, min(1.35, a * .85)) * DS, DY - 20 - 60 * (1 - b) + 70 * b, 200, r)
            if bear: bear13(c, DX, DY, DS, t, beat, mask, cubs, hums, robe, pop_=pops, nums=nums, yawn=yawn, roll=roll, breath=breath)
            if nest > .5: [pillow13(c, DX + a * DS, DY + 62 + b, 190, r) for a, b, r in ((-1.18, 0, .3), (-.42, 26, -.12), (.10, 34, .08), (.66, 22, -.2), (1.16, 0, -.4))]; slippers13(c, DX - 1.52 * DS, DY + 40, 150)
            if actors: actors(c)
        if dark > .02 or holes: night(c, dark, holes)
        if over: over(c)
    if front: front(c)
# ---------------- the kitchen ----------------
def kitchen13(c, t, tod='warm13', cam=(960, 540, 1.0), k=None, stack=0, flour=0.0, prints=0.0, actors=None, front=None, dark=0.0, puff_=0.0):
    """A big steel kitchen. stack: pancakes on the plate; flour: 0..1 on the floor; prints: how many footprints are in it already."""
    with light13(tod, k=k):
        with Look(c, *cam, box=(-60, -40, 1980, 1120)):
            def back(c):
                c.rectangle(-100, -80, 2200, 860); fl8(c, 'DCE6EA'); [(line(c, [(x, -60), (x, 700)], 4, Q('B4C4D0'), .9)) for x in range(-100, 2100, 76)]; [line(c, [(-100, y), (2100, y)], 4, Q('B4C4D0'), .9) for y in range(-60, 700, 76)]; c.rectangle(-100, 700, 2200, 500); fl8(c, '5E6A8A'); [line(c, [(960 + (x - 960) * .8, 700), (960 + (x - 960) * 1.7, 1130)], 4, inkk(), .25) for x in range(-600, 2600, 150)]; [line(c, [(-100, y), (2100, y)], 4, inkk(), .25) for y in (752, 830, 940)]
                rr(c, 60, 90, 1800, 22, 6); fs(c, '8A96B4', 8)
                for i, x in enumerate((180, 360, 560, 1240, 1440, 1660)): line(c, [(x, 100), (x, 160)], 7, inkk()); (disc(c, x, 220, 58 + 8 * (i % 3)), fs(c, ('C98A56', '8A96B4', 'B9C4DC')[i % 3], 9)) if i % 2 == 0 else (rr(c, x - 66, 160, 132, 92, 18), fs(c, ('8A96B4', 'C98A56')[i % 2], 9), line(c, [(x + 66, 190), (x + 150, 186)], 20, inkk()))
                rr(c, 40, 470, 760, 260, 10); fs(c, 'B9C4DC', 11); rr(c, 1120, 470, 760, 260, 10); fs(c, 'B9C4DC', 11); [(rr(c, a, 510, 210, 190, 8), c.set_source_rgba(*inkk(), .35), c.set_line_width(7), c.stroke()) for a in (70, 310, 550, 1150, 1390, 1630)]; rr(c, 20, 444, 800, 36, 8); fs(c, 'E3EAF6', 9); rr(c, 1100, 444, 800, 36, 8); fs(c, 'E3EAF6', 9)
            s = once(('kitchen13', tod, k), 2200, 1260, lambda q: (q.translate(100, 80), back(q)), False); c.set_source_surface(s, -100, -80); c.paint()
            if flour > .02: R = random.Random(6); sv(c, f'M{960 - 700 * flour} 850 C{960 - 500 * flour} 770 {960 - 100} 760 {960 + 260 * flour} 776 C{960 + 700 * flour} 790 {960 + 820 * flour} 860 {960 + 640 * flour} 930 C{960 + 400 * flour} 1010 {960 - 300 * flour} 1030 {960 - 620 * flour} 970 C{960 - 800 * flour} 930 {960 - 800 * flour} 880 {960 - 700 * flour} 850 Z'); fl8(c, 'FFFDF4'); [(oval(c, R.uniform(100, 1820), R.uniform(740, 1050), R.uniform(6, 22), R.uniform(3, 8)), fl8(c, 'FFFDF4')) for _ in range(int(60 * flour))]; rr(c, 1500, 700, 150, 180, 16); fs(c, 'F2E6CC', 9); text(c, 'FLOUR', 1575, 800, 40, Q('8A5534')); sv(c, 'M1500 850 C1450 850 1420 880 1400 900 L1520 890 Z'); fl8(c, 'FFFDF4')
            if stack: rr(c, 500, 430, 190, 18, 8); fs(c, 'FFFFFF', 7); [(oval(c, 595 + 5 * math.sin(i * 2.3), 424 - 9.4 * i, 82, 15), fs(c, 'E0A050' if i % 2 else 'EBB566', 5)) for i in range(stack)]
            if prints:
                for i, (x, y, r, sd) in enumerate(((420, 940, 1.35, 1), (560, 850, 1.30, -1), (740, 930, 1.45, 1), (890, 836, 1.38, -1), (1080, 916, 1.42, 1), (1230, 826, 1.35, -1), (1400, 902, 1.40, 1))):
                    if i < prints: c.save(); c.translate(x, y); c.scale(1, .55); print13(c, 0, 0, 176, r, sd, col=mix(Q('5E6A8A'), Q('FFFDF4'), .25)); c.restore()
            if actors: actors(c)
            if puff_ > .02: R = random.Random(3); [(disc(c, 960 + 500 * R.uniform(-1, 1) * (1.3 - .3 * puff_), 500 + 260 * R.uniform(-1, 1), R.uniform(60, 190)), fillc(c, (1, 1, .97), .40 * puff_)) for _ in range(16)]
        if dark > .02: night(c, dark, ())
    if front: front(c)
if __name__ == '__main__':
    from L13_base import cells13
    def draw(c, t):
        i = int(t); u = 1.0; cl = words13(('NIGHT 3       ', 'SNOW     13 FT', 'LIFTS        0', 'GUESTS       4'))
        if i == 0: lobby13(c, u, 'warm13', (960, 540, 1), cl)
        elif i == 1: lobby13(c, u, 'dark13', (1700, 540, 1), cl, lamp=0, actors=lambda c: (chair13(c, 1660, 900, 330), hero(c, 1680, 890, 330, halo=False, pack=False), chairarm13(c, 1660, 900, 330)))
        elif i == 2: hall13(c, u, (0, 0, 1, 1, 1, 0, 0))
        elif i == 3: room13(c, u, 'dim13', n=40, who=lambda c: head(c, 700, 470, 70, 'tired'), at=30)
        elif i == 4: cellar13(c, u, actors=lambda c: hero(c, 1080, 880, 330, halo=False, pack=False))
        elif i == 5: den13(c, u, hums=1)
        elif i == 6: kitchen13(c, u, stack=40, flour=1, prints=7)
        elif i == 7: lobby13(c, u, 'hush13', (1500, 540, 1), cl, lamp=0, ins=1.0, op=1, ft=20, sock=1, wall=0)
        elif i == 8: hall13(c, u, amb=.55, ins=1.0)
        elif i == 9: lobby13(c, u, 'gold13', (1740, 540, 1), cl, lamp=0, ins=.9, hole=1, sky='sun13', ft=20, sock=1, clear=.6)
        elif i == 10: cellar13(c, u, open_=.55, note=True, glow_=1, dust=.6)
        elif i == 11: cellar13(c, u, sign=1.0, note=False, ins=1.0, k=.62, tod='hush13')
    stills(draw, range(12), 'out/inninside.jpg', 4, .5)
