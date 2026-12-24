"""Episode 2: Your elevator stops between floors on Christmas Eve. Do not step out."""
import sys
from assets import *

PLAN = [('hook', 0, .10), ('call', .05, .10), ('disp', .20, .18), ('title', .08, .34), ('q1', .08, 1.5), ('a1', 0, .20), ('mid', .10, 1.75), ('q2', .05, 1.45), ('a2', 0, .45),
        ('wait', .05, .50), ('mech', .10, .15), ('man', .10, .55), ('voice', .1, .45), ('end', .1, 1.75)]
L, TOTAL = timeline('ep02', PLAN)
CH = caption_chunks(L)
hook, call, disp, title, q1, a1, mid, q2, a2, wait, mech, man, voi, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['words'][0][0] == 'DO': ch['col'] = EMBER
M0, M1 = 1388, 1878   # 11:08 PM to sunrise at 7:18 AM. The mechanic comes at 5:31, almost two hours early: the clock itself is the clue.
minute = clock([(0, 1388), (title.t0, 1391), (q1.t0 - .05, 1391), (q1.t0 + .4, 1412), (mid.t0 - .35, 1424), (mid.t0 + .05, 1530), (q2.t0 - .35, 1537), (q2.t0 + .1, 1620), (wait.t0 + .2, 1627), (mech.t0 - .05, 1771), (TOTAL, 1773)])

# ---------------- set pieces ----------------
WALL, WALL_L, WALL_D = rgb('3A4682'), rgb('6E7DB8'), rgb('1E2452')
DX, DY, DW, SILL = 236, 396, 608, 1196      # the doorway seen from inside
BULB = [rgb(q) for q in ('FF4D5E', 'FFC23D', '4DB8FF', '5CF08A', 'FF7AD0')]
def blink(t, per=1.5, duty=.55): return ease(ramp((t % per), 0, .05)) * (1 - ease(ramp((t % per), per * duty, per * duty + .07)))

def shape_man(c, x, y, h, col, tilt=0.0):
    """Somebody standing in the dark: ball cap, arms too long. x,y between the feet; h total height."""
    r = h * .072; hy = y - h + r * 1.4; c.set_source_rgb(*col); c.new_path(); c.move_to(x - r * .42, hy + r * .6); c.line_to(x + r * .42, hy + r * .6); c.curve_to(x + r * .6, hy + r * 1.35, x + r * 2.05, hy + r * 1.35, x + r * 2.15, hy + r * 2.4)
    c.curve_to(x + r * 2.35, hy + r * 4.6, x + r * 2.25, hy + r * 6.4, x + r * 2.05, hy + r * 8.1); c.curve_to(x + r * 2.0, hy + r * 8.7, x + r * 1.55, hy + r * 8.6, x + r * 1.6, hy + r * 8.0); c.curve_to(x + r * 1.75, hy + r * 6.2, x + r * 1.6, hy + r * 4.6, x + r * 1.42, hy + r * 3.6)
    c.curve_to(x + r * 1.5, hy + r * 6, x + r * 1.35, hy + r * 9, x + r * 1.25, y); c.line_to(x + r * .3, y); c.line_to(x, hy + r * 7.4); c.line_to(x - r * .3, y); c.line_to(x - r * 1.25, y); c.curve_to(x - r * 1.35, hy + r * 9, x - r * 1.5, hy + r * 6, x - r * 1.42, hy + r * 3.6)
    c.curve_to(x - r * 1.6, hy + r * 4.6, x - r * 1.75, hy + r * 6.2, x - r * 1.6, hy + r * 8.0); c.curve_to(x - r * 1.55, hy + r * 8.6, x - r * 2.0, hy + r * 8.7, x - r * 2.05, hy + r * 8.1); c.curve_to(x - r * 2.25, hy + r * 6.4, x - r * 2.35, hy + r * 4.6, x - r * 2.15, hy + r * 2.4); c.curve_to(x - r * 2.05, hy + r * 1.35, x - r * .6, hy + r * 1.35, x - r * .42, hy + r * .6); c.close_path(); c.fill()
    c.save(); c.translate(x, hy); c.rotate(tilt); c.scale(.9, 1.12); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); c.fill()
    c.save(); c.translate(x, hy); c.rotate(tilt); c.new_path(); c.move_to(-r * 1.02, -r * .30); c.curve_to(-r * 1.02, -r * 1.42, r * 1.02, -r * 1.42, r * 1.02, -r * .30); c.curve_to(r * 1.5, -r * .16, r * 1.35, r * .04, r * .95, -r * .04); c.curve_to(r * .5, -r * .2, -r * .5, -r * .2, -r * .95, -r * .04); c.curve_to(-r * 1.35, r * .04, -r * 1.5, -r * .16, -r * 1.02, -r * .30); c.close_path(); c.restore(); c.fill()

def hall(c, x0, y0, x1, y1, t, on=0.0, fig=None, tree=True, exit_=1.0, beam=0.0):
    """The dark hallway in one-point perspective inside a box. fig: 0 far .. 1 right at the doors, seen only while the tree is lit."""
    w, h = x1 - x0, y1 - y0; cx, cy = x0 + w * .5, y0 + h * .40; fw, fh = w * .17, h * .17; fx0, fx1, fy0, fy1 = cx - fw, cx + fw, cy - fh, cy + fh * 1.25
    c.save(); c.rectangle(x0, y0, w, h); c.clip()
    c.rectangle(x0, y0, w, h); fillc(c, '0B1030')
    poly(c, [(x0, y0), (x1, y0), (fx1, fy0), (fx0, fy0)]); fillc(c, '101640'); poly(c, [(x0, y1), (x1, y1), (fx1, fy1), (fx0, fy1)]); fillc(c, '191A44')
    poly(c, [(lerp(x0, x1, .22), y1), (lerp(x0, x1, .78), y1), (lerp(fx0, fx1, .78), fy1), (lerp(fx0, fx1, .22), fy1)]); fillc(c, '3A1F4E')
    for q in (.30, .70): line(c, [(lerp(x0, x1, q), y1), (lerp(fx0, fx1, q), fy1)], w * .008, SUN, .28)
    poly(c, [(x0, y0), (fx0, fy0), (fx0, fy1), (x0, y1)]); fillc(c, '1A2256'); poly(c, [(x1, y0), (fx1, fy0), (fx1, fy1), (x1, y1)]); fillc(c, '161D4C')
    for s, (nx, ex) in enumerate(((x0, fx0), (x1, fx1))):     # doors and lamps along both walls
        for a, b in ((.10, .36), (.52, .66), (.76, .86)):
            P = lambda d, v: (lerp(nx, ex, d), lerp(lerp(y0, y1, v), lerp(fy0, fy1, v), d))
            poly(c, [P(a, .26), P(b, .26), P(b, 1), P(a, 1)]); fillc(c, '0D1236'); c.set_source_rgba(.45, .52, .85, .35); c.set_line_width(w * .006); c.stroke()
            k = P(b if s == 0 else a, .64); c.arc(lerp(P(a, .64)[0], P(b, .64)[0], .84), lerp(P(a, .64)[1], P(b, .64)[1], .84), w * .008 * (1.2 - a), 0, 2 * math.pi); fillc(c, 'C9A45A', .8)
    c.rectangle(fx0, fy0, fw * 2, fy1 - fy0); fillc(c, '141A48'); rr(c, cx - fw * .5, fy0 + fh * .55, fw, fy1 - fy0 - fh * .55, 4); fillc(c, '080B26')
    if exit_ > 0:
        ey = fy0 + fh * .24; glow(c, cx, ey, w * .30, rgb('FF3344'), .55 * exit_); rr(c, cx - fw * .42, ey - fh * .15, fw * .84, fh * .30, 4); fillc(c, mix(rgb('5A1020'), rgb('FF3344'), exit_)); text(c, 'EXIT', cx, ey + fh * .085, fh * .235, PAPER)
    if on > .02 and tree:
        for i, (px, py) in enumerate(((-.3, .5), (.36, .42), (.1, .8), (-.12, .86), (.3, .7))): glow(c, cx + px * w, y0 + py * h, w * .46, BULB[i], .20 * on)
    if tree: tx, ty, ts = cx + w * .205, lerp(fy1, y1, .20), h * .47; xtree(c, tx, ty, ts, on, t, dark=.55 * (1 - on))
    if tree and on > .02: c.save(); c.translate(tx, ty + ts * .03); c.scale(1, .16); glow(c, 0, 0, ts * .7, SUN, .5 * on); c.restore()
    c.set_source_rgba(.01, .012, .05, .50 * (1 - on) * (1 - beam)); c.rectangle(x0, y0, w, h); c.fill()
    if fig is not None and on > .3:
        z = fig; fh_ = lerp(h * .28, h * 1.45, z ** 1.5); fy = lerp(fy1 + h * .015, y1 + h * .70, z ** 1.5); shape_man(c, lerp(cx - w * .09, cx - w * .05, z), fy, fh_, rgb('03040C'), .10 * z)
    c.restore()

def bolt(c, x, y, r): c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, WALL_L, r * .35); line(c, [(x - r * .5, y - r * .3), (x + r * .5, y + r * .3)], r * .28, INK)

def grille(c, x, y, r, led=0.0, amt=0.0, t=0.0):
    """Round intercom speaker with a light ring that wakes up when the voice talks."""
    G = rgb('8DF59A')
    if led > .02:
        glow(c, x, y, r * (2.5 + .6 * amt), G, (.35 + .35 * amt) * led)
        for i in range(3): v = (t * 1.3 + i / 3) % 1; c.arc(x, y, r * (1.1 + 1.25 * v), 0, 2 * math.pi); c.set_source_rgba(*G, .55 * (1 - v) * led * (.25 + amt)); c.set_line_width(r * .07); c.stroke()
    c.arc(x, y, r * 1.12, 0, 2 * math.pi); fill_stroke(c, mix(rgb('55608F'), G, .85 * led), r * .10); c.arc(x, y, r * .95, 0, 2 * math.pi); fill_stroke(c, rgb('252B58'), r * .08)
    for i in range(-4, 5):
        for j in range(-4, 5):
            px, py = i * r * .19 + (j % 2) * r * .095, j * r * .17
            if math.hypot(px, py) < r * .80: c.arc(x + px, y + py, r * .052 * (1 + .5 * amt), 0, 2 * math.pi); fillc(c, mix(INK, G, .75 * led * (.3 + .7 * amt)))

def plate(c, t, led=0.0, amt=0.0, press=0.0, cx=CX, cy=900, s=1.0, tilt=0.0, btn=True, label=True):
    """The call panel, big: speaker, call button, floor buttons."""
    c.save(); c.translate(cx, cy); c.rotate(tilt); c.scale(s, s)
    rr(c, -330 + 12, -560 + 16, 660, 1120, 60); c.set_source_rgba(0, 0, 0, .35); c.fill(); rr(c, -330, -560, 660, 1120, 60)
    g = cairo.LinearGradient(-330, -560, 330, 560); g.add_color_stop_rgb(0, *rgb('93A0D2')); g.add_color_stop_rgb(.45, *rgb('6472B0')); g.add_color_stop_rgb(1, *rgb('46528E')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(22); c.stroke()
    for bx in (-282, 282):
        for by in (-512, 512): bolt(c, bx, by, 20)
    grille(c, 0, -270, 190, led, amt, t)
    if label: text(c, 'EMERGENCY CALL', 0, 30, 50, PAPER, stroke=8, track=2)
    if not btn:  # close-up: an engraved notice instead of the buttons
        rr(c, -262, 270, 524, 190, 20); fill_stroke(c, rgb('C93A3A'), 12); text(c, 'IF THE CAR STOPS', 0, 338, 46, PAPER); text(c, 'STAY INSIDE', 0, 420, 78, PAPER); c.restore(); return
    p = press; c.arc(0, 190, 128, 0, 2 * math.pi); fill_stroke(c, rgb('2A3064'), 18); c.arc(0, 190 + 8 * p, 100 - 4 * p, 0, 2 * math.pi); fill_stroke(c, mix(rgb('C93A3A'), rgb('FF6438'), p), 14)
    if led > .02 or p > .1: glow(c, 0, 190, 260, EMBER, .45 * max(led, p))
    c.save(); c.translate(0, 186 + 8 * p); c.new_path(); c.move_to(-46, 30); c.curve_to(-30, 14, -34, -10, -32, -20); c.curve_to(-28, -56, 28, -56, 32, -20); c.curve_to(34, -10, 30, 14, 46, 30); c.close_path(); fillc(c, PAPER); c.arc(0, 40, 13, 0, math.pi); c.fill(); c.arc(0, -52, 8, 0, 2 * math.pi); c.fill(); c.restore()
    for i, n in enumerate(('9', '10', '11')): bx = -190 + i * 190; c.arc(bx, 430, 58, 0, 2 * math.pi); fill_stroke(c, rgb('DCE2F8'), 12); text(c, n, bx, 452, 62, INK)
    c.restore()

def led_sign(c, x, y, s, lit=1.0, col=rgb('FFB02E'), w=230):
    rr(c, x - w / 2, y - 34, w, 68, 14); fill_stroke(c, rgb('0B0D22'), 9); glow(c, x, y, w * .7, col, .28 * lit); text(c, s, x, y + 21, 56, mix(rgb('3A2A20'), col, lit))

def inside(c, t, gap=1.0, on=0.0, fig=None, led=0.0, amt=0.0, lamp=1.0, sign='--', beam=0.0, tree=True, exit_=1.0, visitor=None):
    """Inside the car, looking at the doors. The car hangs above floor 9, so the hallway fills the lower half of the doorway."""
    k = .45 + .55 * lamp; q = lambda col: mix((.03, .035, .12), col, k)
    c.set_source_rgb(*q(WALL_D)); c.paint()
    poly(c, [(0, 0), (W, 0), (930, 306), (150, 306)]); fillc(c, q(rgb('2B3468'))); poly(c, [(300, 60), (780, 60), (720, 250), (360, 250)]); fillc(c, mix(q(rgb('55608F')), (1, 1, .94), .85 * lamp))
    for s in (0, 1):
        X = lambda v: v if s == 0 else W - v
        poly(c, [(X(0), 0), (X(150), 306), (X(150), SILL), (X(0), 1500)]); g = cairo.LinearGradient(X(0), 0, X(150), 0); g.add_color_stop_rgb(0, *q(rgb('232A5C'))); g.add_color_stop_rgb(1, *q(rgb('36417C'))); c.set_source(g); c.fill()
        line(c, [(X(-20), 1120), (X(150), 985)], 40, INK); line(c, [(X(-20), 1118), (X(150), 983)], 20, q(WALL_L))
    c.rectangle(150, 306, 780, SILL - 306); fillc(c, q(WALL)); c.set_source_rgba(*INK, .9); c.set_line_width(10); c.move_to(150, 306); c.line_to(150, SILL); c.move_to(930, 306); c.line_to(930, SILL); c.stroke()
    # floor
    poly(c, [(150, SILL), (930, SILL), (W + 130, H), (-130, H)]); g = cairo.LinearGradient(0, SILL, 0, H); g.add_color_stop_rgb(0, *q(rgb('4A5493'))); g.add_color_stop_rgb(1, *q(rgb('20264F'))); c.set_source(g); c.fill()
    for i in range(-6, 7): line(c, [(CX + i * 62, SILL), (CX + i * 128, H)], 3, INK, .30)
    for i in range(6): yy = SILL + 22 + i * i * 26; line(c, [(0, yy), (W, yy)], 3, INK, .28)
    # what is outside
    c.save(); c.rectangle(DX, DY, DW, SILL - DY); c.clip(); c.rectangle(DX, DY, DW, 330); fillc(c, q(rgb('4C4F6E')))
    for r in range(8):
        for j in range(-1, 6): c.rectangle(DX + j * 128 + (r % 2) * 64, DY - 8 + r * 42, 124, 38); fillc(c, mix(q(rgb('5C5F80')), q(rgb('484B6A')), ((r * 7 + j * 3) % 5) / 5))
    text(c, '9', CX - 34, DY + 210, 190, mix(q(rgb('5C5F80')), q(SUN), .55)); c.save(); c.translate(CX + 74, DY + 150); poly(c, [(-34, -36), (34, -36), (0, 40)]); fillc(c, mix(q(rgb('5C5F80')), q(SUN), .55)); c.restore()
    c.rectangle(DX, DY + 316, DW, 34); fill_stroke(c, q(rgb('7F8BBF')), 10)
    hall(c, DX, DY + 350, DX + DW, SILL - 40, t, on, fig, tree, exit_, beam)
    if visitor: visitor(c)
    c.rectangle(DX, SILL - 46, DW, 46); fillc(c, '020208'); line(c, [(DX, SILL - 44), (DX + DW, SILL - 44)], 6, rgb('C9A45A'), .8)
    g = cairo.LinearGradient(0, DY, 0, DY + 330); g.add_color_stop_rgba(0, 0, 0, .05, .55); g.add_color_stop_rgba(1, 0, 0, .05, 0); c.set_source(g); c.paint(); c.restore()
    # door panels
    for s in (-1, 1):
        off = gap * DW * .5 * .94; x0 = DX if s < 0 else CX; c.save(); c.rectangle(DX, DY, DW, SILL - DY); c.clip(); c.rectangle(x0 + s * off, DY, DW / 2, SILL - DY); g = cairo.LinearGradient(x0 + s * off, 0, x0 + s * off + DW / 2, 0)
        for p, col in ((0, '7E8BC4'), (.5, '5E6BA8'), (1, '7582BC')): g.add_color_stop_rgb(p, *q(rgb(col)))
        c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.restore()
    c.rectangle(DX, DY, DW, SILL - DY); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*q(rgb('8996CC'))); c.set_line_width(9); c.stroke(); rr(c, DX - 20, SILL - 6, DW + 40, 24, 8); fill_stroke(c, q(rgb('C9A45A')), 8)
    led_sign(c, CX, 348, sign, lamp if sign == '--' else 1.0)
    # call panel on the wall
    rr(c, 858, 640, 60, 250, 14); fill_stroke(c, q(rgb('8C99CE')), 8); grille(c, 888, 696, 21, led, amt, t); c.arc(888, 770, 15, 0, 2 * math.pi); fill_stroke(c, EMBER, 5)
    for i in range(3): c.arc(888, 812 + i * 26, 8, 0, 2 * math.pi); fill_stroke(c, PAPER, 4)
    if on > .02:
        for i, (px, py) in enumerate(((260, 1300), (560, 1380), (820, 1310))): c.save(); c.translate(px, py); c.scale(1, .3); glow(c, 0, 0, 330, BULB[(i + int(t * 2)) % 5], .30 * on); c.restore()

def back_wall(c, t, lamp=1.0, on=0.0, led=0.0, amt=0.0, panel=True):
    """Looking at the hero from the doors: rail, wall panels, party flyer, call panel at the right."""
    k = .40 + .60 * lamp; q = lambda col: mix((.03, .035, .12), col, k); vgrad(c, [(0, q(rgb('232A5C'))), (.25, q(rgb('3E4A88'))), (.72, q(rgb('343F78'))), (1, q(rgb('1B2150')))])
    for x in (20, 370, 710, 1060): line(c, [(x, 300), (x, 1520)], 10, INK, .55); line(c, [(x + 9, 300), (x + 9, 1520)], 4, q(WALL_L), .5)
    poly(c, [(-60, 1520), (W + 60, 1520), (W + 60, H + 500), (-60, H + 500)]); g = cairo.LinearGradient(0, 1520, 0, H); g.add_color_stop_rgb(0, *q(rgb('2A3164'))); g.add_color_stop_rgb(1, *q(rgb('4C5896'))); c.set_source(g); c.fill(); c.rectangle(-60, 1500, W + 120, 26); fillc(c, INK)
    for i in range(-7, 8): line(c, [(CX + i * 110, 1526), (CX + i * 290, H + 500)], 3, INK, .25)
    line(c, [(-40, 1080), (W + 40, 1080)], 56, INK); line(c, [(-40, 1076), (W + 40, 1076)], 32, q(rgb('9AA7DA'))); line(c, [(-40, 1068), (W + 40, 1068)], 7, (1, 1, 1), .35 * k)
    c.save(); c.translate(176, 700); c.rotate(-.05); rr(c, -112, -150, 224, 300, 10); fill_stroke(c, q(PAPER), 9); text(c, 'OFFICE', 0, -84, 42, q(rgb('C9283C'))); text(c, 'PARTY', 0, -36, 48, q(rgb('C9283C'))); xtree(c, 0, 92, 116, 0, t); text(c, 'DEC 24', 0, 132, 32, q(INK)); c.restore()
    if panel:
        rr(c, 830, 520, 176, 400, 26); fill_stroke(c, q(rgb('8C99CE')), 13); grille(c, 918, 620, 62, led, amt, t); c.arc(918, 750, 34, 0, 2 * math.pi); fill_stroke(c, EMBER, 9)
        for i in range(3): c.arc(868 + i * 50, 852, 17, 0, 2 * math.pi); fill_stroke(c, PAPER, 7)
    glow(c, CX, 180, 900, (1, 1, .92), .22 * lamp)
    if on > .02:
        for i in range(4): glow(c, (140, 420, 700, 980)[i], 1420 - 90 * (i % 2), 620, BULB[(i + int(t * 2)) % 5], .30 * on)

FH = 760
def shaft(c, t, cy, y9=1290, hero_=None, on=0.0, lamp=1.0, top=None, roof=None, gapmark=0.0, tree=True, car=True):
    """Side cutaway. cy: bottom of the car; y9: slab of floor 9 (world px). Hallways open on the right."""
    c.set_source_rgb(*rgb('0A0D28')); c.paint(); c.rectangle(290, -3000, 470, 9000); fillc(c, '161B42')
    lo, hi = int((y9 - H - 900) // FH) - 1, 14
    for n in range(-14, 16):
        y = y9 + (9 - n) * FH
        if y < -900 or y > H + 1100: continue
        # hallway to the right
        c.rectangle(800, y - 470, 400, 470); lit = on if n == 9 else 0; fillc(c, mix(rgb('10163E'), rgb('3B2A5E'), .5 * lit)); c.rectangle(800, y - 470, 400, 26); fillc(c, '0A0E2A')
        for dx in (930,): rr(c, dx + 60, y - 330, 130, 330, 6); fillc(c, '0B0F2C')
        if n == 9 and tree: xtree(c, 958, y - 2, 330, on, t, dark=.5 * (1 - on))
        c.rectangle(-60, y, 1300, 62); fill_stroke(c, rgb('3B437C'), 12)
        c.rectangle(290, y - 8, 470, 78); fillc(c, '161B42')       # the shaft cuts through the slab
        c.rectangle(752, y - FH + 62, 48, FH - 470 - 62); fill_stroke(c, rgb('49528F'), 10)
        c.rectangle(230, y - FH + 62, 60, FH - 62); fill_stroke(c, rgb('49528F'), 10); c.rectangle(-60, y - FH + 62, 290, FH - 62); fillc(c, '12173C')
        if 0 < n < 14: text(c, str(n), 128, y - 230, 150, mix(rgb('12173C'), SUN, .55))
    for x in (318, 732): line(c, [(x, -900), (x, H + 900)], 12, rgb('39427C')); line(c, [(x + 3, -900), (x + 3, H + 900)], 3, rgb('8C99CE'), .6)
    if car:
        yt = cy - 480
        for x in (500, 525, 550): line(c, [(x, -900), (x, yt)], 7, rgb('A9B4DE'))
        g = cairo.LinearGradient(0, yt, 0, cy); g.add_color_stop_rgb(0, *mix(rgb('2A3166'), rgb('F4F0D0'), .75 * lamp)); g.add_color_stop_rgb(1, *mix(rgb('20264F'), rgb('B9A98C'), .6 * lamp)); rr(c, 344, yt, 362, 480, 16); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(22); c.stroke()
        line(c, [(356, cy - 200), (690, cy - 200)], 16, INK); line(c, [(356, cy - 201), (690, cy - 201)], 7, rgb('9AA7DA'))
        if hero_: c.save(); rr(c, 344, yt, 362, 480, 16); c.clip(); hero_(c); c.restore()
        rr(c, 326, cy - 16, 398, 40, 10); fill_stroke(c, rgb('6E7DB8'), 14); rr(c, 326, yt - 26, 398, 40, 10); fill_stroke(c, rgb('6E7DB8'), 14); rr(c, 470, yt - 70, 110, 48, 10); fill_stroke(c, rgb('C9A45A'), 12)
        rr(c, 692, yt + 40, 26, 420, 6); c.set_source_rgba(.03, .03, .1, 1); c.fill(); dy0, dy1 = max(yt + 40, y9 - 444), min(cy - 16, y9)
        if dy1 > dy0: c.rectangle(694, dy0, 24, dy1 - dy0); fillc(c, mix(rgb('3B2A5E'), rgb('F4F0D0'), .3))
        if roof: roof(c, yt - 26)
    if gapmark > 0:
        a = .55 + .45 * math.sin(t * 12); c.rectangle(742, cy + 24, 70, y9 - cy - 24); c.set_source_rgba(1, .2, .25, .75 * gapmark * a); c.fill()

def snowfall(c, t, a=.9): snow(c, t, .25, .8, a, (0, 1))

# ---------------- shots: f(c, t, u, d) ----------------
def s_stop(c, t, u, d):
    ts = hook.at(2); k = t - ts; cy = 1100 - 560 * max(0, ts - t) if t < ts else 1100 - 16 * math.exp(-k * 7) * math.cos(k * 32); sh = 18 * math.exp(-max(0, k) * 5) * (k > 0)
    lamp = 1.0 if k < 0 else (.35 if int(k * 24) % 3 == 0 and k < .5 else .9)
    with Cam(c, 1.22 + .14 * ease((t - ts) / 1.0), 600, 1010, sh * noise(t * 9), sh * noise(t * 8, 2)):
        shaft(c, t, cy, hero_=lambda c: hero(c, 510, cy - 18 - 40 * math.exp(-abs(k - .12) * 14) * (k > 0), 300, mood='shock' if k > 0 else 'calm', look=(.7, .1), hands=((-.24, -.02), (.24, -.04)) if k > 0 else None, lean=-.06), on=blink(t, 1.3, .7), lamp=lamp)
        if 0 < k < .7:
            R = random.Random(4)
            for i in range(26):
                s = -1 if i % 2 else 1; v = k * R.uniform(1, 2.4); a = R.uniform(-1.3, .5); x = (318 if s < 0 else 732) - s * 300 * v * math.cos(a) * .5; y = cy - 440 + (i % 3) * 200 + 420 * v * math.sin(a) + 500 * v * v; line(c, [(x, y), (x + s * 10, y - 16)], 6, SUN_L, max(0, 1 - k / .7))
    vignette(c, .55)

def from_behind(c, x, y, r, tilt=0.0, breathe=0.0):
    y += 6 * math.sin(breathe * 2.4); c.move_to(x - r * 1.7, H + 40); c.curve_to(x - r * 1.6, y + r * 1.25, x - r * .9, y + r * .95, x, y + r * .92); c.curve_to(x + r * .9, y + r * .95, x + r * 1.6, y + r * 1.25, x + r * 1.7, H + 40); c.close_path(); fill_stroke(c, mix(TEAL, INK, .25), r * .11)
    rr(c, x - r * .72, y + r * 1.02, r * 1.44, r * 1.9, r * .3); fill_stroke(c, mix(SUN, INK, .14), r * .11); head(c, x, y, r, face=False, tilt=tilt, lw=r * .11, halo=False)

def s_open(c, t, u, d):
    g = out_cubic((t - hook.at(6) + .08) / .55); on = blink(u + .05, .95, .62) * (g > .1)
    with Cam(c, 1.0 + .16 * ease(u / d), CX, 900, 5 * (1 - g) * noise(t * 11) * (u < .5)):
        inside(c, t, gap=g, on=on, lamp=.75); from_behind(c, 470, 1610, 190, .03, t)
    vignette(c, .55)

def colorlight(c, t, on):
    for i, (x, y) in enumerate(((40, 700), (1040, 800), (120, 1500), (960, 1500))): glow(c, x, y, 760, BULB[(i + int(t * 2.2)) % 5], .42 * on)

def s_eyes(c, t, u, d):
    c.set_source_rgb(*rgb('151A44')); c.paint(); on = blink(t, .9)
    with Cam(c, 1.0 + .14 * ease(u / d), CX, 860, 4 * noise(t * 5), 3 * noise(t * 4, 1)):
        for x in (150, 930): line(c, [(x, 0), (x, H)], 14, INK, .6)
        colorlight(c, t, on); bust(c, CX, 900, 400, t, shiver=.5, mood='scared', look=(.1, .15), spark=1.0 + .15 * noise(t * 2), hands=((-3, 6), (3, 6)), front=(False, False))
        c.save(); c.arc(CX, 900, 392, 0, 2 * math.pi); c.clip(); glow(c, CX - 330, 960, 460, BULB[int(t * 2.2) % 5], .38 * on); glow(c, CX + 330, 960, 460, BULB[(2 + int(t * 2.2)) % 5], .38 * on); c.restore()
    vignette(c, .72)

def s_tower(c, t, u, d):
    with Cam(c, 1.0 + .24 * ease(u / d), 560, 1010):
        vgrad(c, [(0, '0A0C2B'), (.45, '232A74'), (.8, '5A56B4'), (1, '7C74C8')]); R = random.Random(6)
        for _ in range(110): c.arc(R.uniform(0, W), R.uniform(0, 900), R.uniform(1, 2.6), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, R.uniform(.2, .8)); c.fill()
        moon(c, 176, 450, 58)
        for i in range(13):
            x = -60 + i * 96; h = R.uniform(300, 760); c.rectangle(x, 1620 - h, 104, h + 40); fillc(c, mix(rgb('1C2160'), rgb('3A3C8C'), R.random() * .6))
            for _ in range(7): c.rectangle(x + R.uniform(8, 80), 1620 - R.uniform(40, h - 20), 12, 16); fillc(c, SUN_L, .30)
        c.rectangle(318, 600, 470, 1060); fill_stroke(c, rgb('232A62'), 20); c.rectangle(300, 572, 506, 44); fill_stroke(c, rgb('343E80'), 16); snowheap_line(c, 296, 572, 514)
        for r in range(11):
            for q in range(5):
                x, y = 350 + q * 86, 660 + r * 84
                if (r, q) == (4, 2): continue
                rr(c, x, y, 60, 54, 6); fillc(c, mix(rgb('10143C'), rgb('2B3474'), ((r * 5 + q * 3) % 7) / 9))
        x, y = 350 + 2 * 86, 660 + 4 * 84; glow(c, x + 30, y + 27, 300, SUN_L, .75); rr(c, x - 4, y - 4, 68, 62, 6); fill_stroke(c, SUN_L, 7); c.save(); rr(c, x, y, 60, 54, 5); c.clip(); head(c, x + 30, y + 42, 17, mood='scared', halo=False, lw=3); c.restore()
        xtree(c, 550, 576, 230, .55 + .45 * blink(t, 1.2), t)
        g = cairo.LinearGradient(0, 1600, 0, H); g.add_color_stop_rgb(0, *rgb('8D8FD8')); g.add_color_stop_rgb(1, *rgb('4A4FA6')); c.set_source(g); c.move_to(-60, 1640); c.curve_to(300, 1600, 760, 1600, 1140, 1650); c.line_to(1140, H + 60); c.line_to(-60, H + 60); c.close_path(); c.fill()
        car(c, 880, 1760, 330, lights=0, cover=1.0, bury=.35, t=t, antenna=False, shade=.12, ground=rgb('8286CE')); snowfall(c, t)
    vignette(c, .5)
def snowheap_line(c, x, y, w):
    c.move_to(x, y + 4); c.curve_to(x + w * .05, y - 34, x + w * .2, y - 22, x + w * .35, y - 28); c.curve_to(x + w * .55, y - 42, x + w * .7, y - 18, x + w * .85, y - 26); c.curve_to(x + w * .98, y - 26, x + w, y - 6, x + w, y + 4); c.close_path(); fill_stroke(c, rgb('EDF1FF'), 10)

def mitten(c, x, y, s, rot, point=True):
    """Big orange mitten with a pointing thumb-side finger, sleeve going off frame."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -112, 236, 224, 900, 60); fill_stroke(c, TEAL, 24); rr(c, -132, 176, 264, 104, 42); fill_stroke(c, PAPER, 20)
    if point: rr(c, -46, -40, 92, 220, 46); fill_stroke(c, EMBER, 22)
    c.save(); c.translate(0, 120); c.scale(1.12, 1); c.arc(0, 0, 118, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 24)
    if point: rr(c, -32, -20, 64, 150, 32); fillc(c, EMBER)
    c.save(); c.translate(-106, 78); c.rotate(-.5); rr(c, -38, -74, 76, 150, 38); c.restore(); fill_stroke(c, EMBER, 22); c.restore()

def s_button(c, t, u, d):
    tp = call.at(9) + .02; p = ease((t - tp) / .10) * (1 - ease((t - tp - .32) / .2)); led = ease((t - tp - .25) / .15); q = ease((t - tp + .45) / .42)
    c.set_source_rgb(*WALL); c.paint()
    for x in (60, 1020): line(c, [(x, 0), (x, H)], 12, INK, .5)
    with Cam(c, punch(u) * 1.06, CX, 1000, 5 * p * noise(t * 20)):
        plate(c, t, led=led, amt=.2 * led, press=p, cy=840); mitten(c, lerp(900, 596, q) - 4 * p, lerp(1720, 1100, q) + 6 * p, .92, -.22)
    vignette(c, .5)

def s_speaker(c, t, u, d):
    c.set_source_rgb(*mix(WALL, INK, .35)); c.paint(); a = talk_amt(disp, t)
    with Cam(c, 1.0 + .10 * ease(u / d), CX, 760): plate(c, t, led=1.0, amt=a, cy=1040, s=1.30, btn=False)
    vignette(c, .6)

def s_look(c, t, u, d):
    """She can see him. There is no camera anywhere."""
    lx = math.sin(u * 5.2); on = blink(t)
    with Cam(c, 1.0 + .04 * u / d, CX, 900):
        back_wall(c, t, .85, on, 1.0, talk_amt(disp, t)); p = bust(c, 500, 1010, 190, t, mood='scared', look=(1.1 * lx, -.9), tilt=.07 * lx, hands=((-1.0, 3.2), (1.0, 3.2)))
        if u < 1.25:
            for (x, y, a) in ((130, 400, .12), (950, 400, .42)):
                k = out_back((u - a) / .22, 1.8)
                if u > a: text(c, '?', x, y + 60, 150 * max(.05, k), SUN, stroke=14)
    vignette(c, .5)

def s_sunrise(c, t, u, d):
    """Help at sunrise, 7:18. Not before."""
    n = t > disp.at(14) - .05; k = ease(u / 1.3); c.save()
    with Cam(c, 1.02 + (.03 * out_back((t - disp.at(14)) / .2, 3) if n else 0), CX, 860, 8 * noise(t * 14) * max(0, 1 - (t - disp.at(14)) * 4) * n):
        vgrad(c, [(0, mix(rgb('0D0F34'), rgb('2C2C74'), k)), (.45, mix(rgb('1D2264'), rgb('B4508F'), k)), (.72, mix(rgb('3B3F96'), rgb('FF9660'), k)), (1, mix(rgb('4B4FA6'), rgb('FFD88A'), k))]); sy = lerp(1330, 1000, k)
        glow(c, CX, sy, 640, SUN, .85 * k)
        for i in range(12): a = i * math.pi / 6 + t * .25; line(c, [(CX + math.cos(a) * 190, sy + math.sin(a) * 190), (CX + math.cos(a) * 250, sy + math.sin(a) * 250)], 24, SUN, k)
        c.arc(CX, sy, 150, 0, 2 * math.pi); fillc(c, SUN_L); R = random.Random(9)
        for i in range(12): x = -40 + i * 100; h = R.uniform(120, 430); c.rectangle(x, 1290 - h, 108, 1000); fillc(c, mix(rgb('1A1C54'), rgb('3A2A6E'), R.random()))
        c.rectangle(-50, 1280, W + 100, 700); fillc(c, '1A1C54')
    c.restore(); q = out_back((t - disp.at(11) + .15) / .28, 1.6)
    if t > disp.at(11) - .15:
        with Cam(c, max(.02, q), CX, 560, rot=-.02):
            rr(c, CX - 400, 420, 800, 270, 44); fill_stroke(c, rgb('0B0D22'), 22, rgb('8C99CE')); A = rgb('FF4D4D') if n else rgb('FFB02E'); glow(c, CX, 560, 420, A, .3)
            if n:
                if int((t - disp.at(14)) * 9) % 2 == 0 or t > disp.at(14) + .45: text(c, 'NOT BEFORE', CX, 598, 124, A)
            else: text(c, 'SUNRISE', CX, 510, 62, mix(A, INK, .25), track=6); text(c, '7:18 AM', CX, 642, 140, A)
    vignette(c, .45)

def s_title(c, t, u, d):
    with Cam(c, 1.0 + .05 * u / d, CX, 900): inside(c, t, gap=.0, lamp=.55); glow(c, CX, 1010, 760, SUN, .30 * ease(u / .4))
    title_words(c, u, 800); gy = 1640; wk = t * 7
    def fig(c):
        f = [(-.13 * math.cos(wk), -.05 * max(0, math.sin(wk))), (.13 * math.cos(wk), -.05 * max(0, -math.sin(wk)))]; p = hero(c, CX - 30 + 40 * u, gy, 400, feet=f, hands=((-.16, .18), (.26, .10)), lean=.06, mood='tired', look=(.8, 0)); lantern(c, p['shoulder'][0] + .26 * 400, p['shoulder'][1] + .10 * 400 + 40, 74)
    glow(c, CX + 95, gy - 150, 330, SUN, .75); sticker(c, (300, 1180, 820, 1700), fig, w=6); vignette(c, .5)

def ceiling(c, t, rattle=0.0, dust=0.0):
    c.set_source_rgb(*rgb('2B3468')); c.paint(); VP = (CX, 700)
    for (x0, y0, x1, y1) in ((-200, -300, 160, 330), (1280, -300, 920, 330)): line(c, [(x0, y0), (x1, y1)], 12, INK, .6)
    poly(c, [(-60, -60), (W + 60, -60), (W + 60, H), (-60, H)]); g = cairo.RadialGradient(CX, 700, 100, CX, 700, 1200); g.add_color_stop_rgb(0, *rgb('5C6AA8')); g.add_color_stop_rgb(1, *rgb('232A5C')); c.set_source(g); c.fill()
    for x in (110, 970): line(c, [(x, -40), (x, 1300)], 9, INK, .55)
    for y in (330, 1080): line(c, [(-40, y), (W + 40, y)], 9, INK, .55)
    for x in (30, 1050): rr(c, x - 46, 420, 92, 560, 40); fill_stroke(c, mix(rgb('8C99CE'), (1, 1, .92), .75), 14); glow(c, x, 700, 460, (1, 1, .9), .35)
    r = rattle; ox, oy = 7 * r * noise(t * 17), 7 * r * noise(t * 15, 3)
    rr(c, 262, 422, 556, 556, 34); fillc(c, INK); glow(c, CX, 700, 380, rgb('05060F'), .9)
    with Cam(c, 1.0, CX, 700, ox, oy, .012 * r * noise(t * 13, 5)):
        rr(c, 280, 440, 520, 520, 30); g = cairo.LinearGradient(280, 440, 800, 960); g.add_color_stop_rgb(0, *rgb('8E9BD0')); g.add_color_stop_rgb(1, *rgb('5563A4')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke()
        rr(c, 330, 490, 420, 420, 20); c.set_source_rgba(*INK, .35); c.set_line_width(8); c.stroke()
        for x in (322, 758):
            for y in (482, 918): bolt(c, x, y, 19)
        rr(c, 440, 656, 200, 78, 30); fill_stroke(c, SUN, 16); text(c, 'HATCH', CX, 716, 50, INK)
    if dust > 0:
        R = random.Random(3)
        for i in range(34): v = (dust * .9 + R.random()) % 1; x = R.uniform(280, 800); puff(c, x + 20 * math.sin(i + t), 960 + 620 * v * v, R.uniform(3, 9), (.86, .88, 1), .8 * (1 - v) * min(1, dust * 3))

def s_hatch(c, t, u, d, still=False):
    th = q1.at(4); r = 0 if still else max(0, 1 - abs(t - th - .25) * 2.6); dst = 0 if still else max(0, t - th)
    with Cam(c, (1.0 if still else punch(u)) * 1.02, CX, 900): ceiling(c, t, r, dst); bust(c, CX, 1690, 215, t, mood='scared', look=(0, -1.5), hands=((-1.2, 3.2), (1.2, 3.2)))
    vignette(c, .5)

def ic_climb(c, x, y, s):
    rr(c, x - 84, y - 112, 168, 44, 10); fill_stroke(c, rgb('5563A4'), 12); rr(c, x - 50, y - 104, 100, 30, 6); fillc(c, INK)
    for sx in (-40, 40): line(c, [(x + sx, y - 92), (x + sx, y + 116)], 24, INK); line(c, [(x + sx, y - 92), (x + sx, y + 116)], 11, SUN)
    for i in range(4): yy = y - 46 + i * 44; line(c, [(x - 40, yy), (x + 40, yy)], 22, INK); line(c, [(x - 40, yy), (x + 40, yy)], 10, SUN)
def ic_shut(c, x, y, s):
    rr(c, x - 104, y - 104, 208, 208, 22); fill_stroke(c, rgb('8E9BD0'), 13)
    for a in (-78, 78):
        for b in (-78, 78): bolt(c, x + a, y + b, 11)
    c.arc(x, y - 14, 34, math.pi, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(30); c.stroke(); c.arc(x, y - 14, 34, math.pi, 2 * math.pi); c.set_source_rgb(*rgb('E8ECF5')); c.set_line_width(12); c.stroke(); rr(c, x - 54, y - 14, 108, 82, 18); fill_stroke(c, SUN, 12); c.arc(x, y + 20, 12, 0, 2 * math.pi); fillc(c, INK); rr(c, x - 5, y + 22, 10, 24, 4); fillc(c, INK)

def s_choice1(c, t, u, d):
    s_hatch(c, t, 5, 5, True); t0 = q1.at(8) - .06
    choice(c, t - t0, q1.at(11) - q1.at(8), a1.t0 - t0, 1, ((('CLIMB', 'OUT'), ic_climb), (('LEAVE IT', 'SHUT'), ic_shut)), timer=(q1.t1 + .02 - t0, a1.t0 - t0))

def s_movie(c, t, u, d):
    """The movie version: hero pose on the car roof, letterbox, clapper."""
    with Cam(c, 1.02 + .06 * u / d, CX, 900):
        vgrad(c, [(0, '14406A'), (.5, '1E6E8E'), (1, 'FF8A3C')]); glow(c, CX, 700, 760, rgb('FFD07A'), .55)
        for i in range(16): a = i * math.pi / 8 + .1; poly(c, [(CX, 760), (CX + 1700 * math.cos(a), 760 + 1700 * math.sin(a)), (CX + 1700 * math.cos(a + .14), 760 + 1700 * math.sin(a + .14))]); fillc(c, (1, .9, .6), .10)
        for x in (590, 622, 654): line(c, [(x, -60), (x, 1240)], 12, INK); line(c, [(x, -60), (x, 1240)], 5, rgb('C6D0F2'))
        rr(c, 170, 1230, 760, 420, 26); fill_stroke(c, rgb('6E7DB8'), 26); rr(c, 380, 1204, 340, 44, 12); fill_stroke(c, SUN, 18)
        hero(c, 470, 1210, 640, feet=((-.17, 0), (.15, -.0)), hands=((-.24, .13), (.235, -.17)), lean=-.05, mood='smug', look=(.7, -.2))
    for y in (0, 1640): c.rectangle(0, y, W, 290 if y == 0 else 300); fillc(c, '05060F')
    for y in (292, 1586):
        for i in range(-1, 12): rr(c, i * 100 + (u * 260) % 100, y + 8, 54, 38, 9); fillc(c, PAPER, .9)
    k = ease((u - .10) / .12); c.save(); c.translate(700, 560); c.rotate(.06); rr(c, 0, 0, 300, 190, 14); fill_stroke(c, rgb('1C1E3C'), 12); text(c, 'TAKE 9', 150, 124, 74, PAPER); c.save(); c.rotate(-.42 * (1 - k)); rr(c, 0, -52, 300, 48, 8); fill_stroke(c, PAPER, 10); c.save(); rr(c, 4, -48, 292, 40, 6); c.clip()
    for i in range(6): poly(c, [(i * 60 - 14, -52), (i * 60 + 16, -52), (i * 60 - 8, 0), (i * 60 - 38, 0)]); fillc(c, INK)
    c.restore(); c.restore(); c.restore(); R = random.Random(int(t * 14))
    for _ in range(3): x = R.uniform(0, W); line(c, [(x, 300), (x + R.uniform(-8, 8), 1630)], 2.5, (1, 1, 1), .35)
    vignette(c, .35)

def s_roof(c, t, u, d):
    tm = a1.at(11); k = max(0, t - tm); go = 1 - math.exp(-k * 3.2); cy = 1600 - 250 * go - (8 * math.exp(-k * 6) * math.cos(k * 40) if k else 0); sh = 16 * (k > 0) * math.exp(-k * 1.2)
    with Cam(c, 1.10 + .05 * u / d, 525, 760, sh * noise(t * 10), sh * noise(t * 9, 2)):
        def roof(c, y): hero(c, 640, y, 330, crouch=.10 + .75 * go, feet=((-.13, 0), (.12, 0)), hands=((-.24, -.05 - .10 * go), (.20, -.10 - .10 * go)), mood='shock' if k > 0 else 'calm', look=(.1, -1), facing=1)
        shaft(c, t, cy, y9=1790, on=0, lamp=.8, roof=roof, tree=True); c.rectangle(290, 330, 470, 90); fill_stroke(c, rgb('C9A45A'), 18); c.save(); c.rectangle(290, 330, 470, 90); c.clip()
        for i in range(-2, 9): poly(c, [(290 + i * 70, 430), (325 + i * 70, 430), (395 + i * 70, 320), (360 + i * 70, 320)]); fillc(c, INK)
        c.restore()
        if k > 0:
            for i in range(8): x = 300 + (i * 137) % 460; v = (t * 3 + i * .37) % 1; line(c, [(x, 1500 - 900 * v), (x, 1620 - 900 * v)], 9, PAPER, .5 * (1 - v))
            for x in (430, 620):
                q = 24 * math.sin(t * 16); c.save(); c.translate(x, 1240 + q - 200 * go); poly(c, [(-52, 30), (0, -46), (52, 30), (20, 30), (20, 96), (-20, 96), (-20, 30)]); fill_stroke(c, EMBER, 13); c.restore()
    wash(c, (.9, .1, .15), .22 * (k > 0) * (.5 + .5 * math.sin(t * 20))); vignette(c, .55)

def pov(c, t, on, fig, z=1.0, sway=0.0, tree=True, exit_=1.0, beam=0.0):
    """Out through the doors: the whole hallway."""
    c.set_source_rgb(*rgb('070A20')); c.paint()
    with Cam(c, z, CX, 800, 10 * math.sin(t * .9) * sway, 6 * math.sin(t * 1.3) * sway): hall(c, -40, 120, W + 40, 1960, t, on, fig, tree, exit_, beam)
    for s in (0, 1):
        x = -20 if s == 0 else W - 92; c.rectangle(x, -20, 112, H + 40); g = cairo.LinearGradient(x, 0, x + 112, 0); g.add_color_stop_rgb(0, *mix(rgb('5E6BA8'), INK, .45)); g.add_color_stop_rgb(1, *mix(rgb('7E8BC4'), INK, .45)); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke()

TP = 1.0   # the tree blinks once a second in the hallway shots
def s_hall1(c, t, u, d): pov(c, t, blink(u + .02, TP, .60), None, 1.0 + .10 * u / d, 1); vignette(c, .55)

def s_peek(c, t, u, d):
    on = blink(u, .8); k = ease((u - .45) / .3); c.set_source_rgb(*rgb('1A2050')); c.paint()
    with Cam(c, 1.0 + .06 * u / d, CX, 900):
        back_wall(c, t, .35, on, panel=False); colorlight(c, t, on)
        bust(c, CX, 960, 300, t, shiver=.7, mood='scared', look=(.2, .2), hands=((-.38, .12 + .16 * k), (.40, .10 + .55 * k)), bends=(-1, 1)); c.save(); c.arc(CX, 960, 294, 0, 2 * math.pi); c.clip(); glow(c, CX, 1200, 420, BULB[int(t * 2.2) % 5], .30 * on); c.restore()
    vignette(c, .6)

def s_hall2(c, t, u, d):
    """Watch the tree. Lit: he is by it. Dark. Lit: he is closer. Dark. Lit: nobody."""
    n = int((u + .02) / TP); fig = (.06, .44, None, None)[min(3, n)]; pov(c, t, blink(u + .02, TP, .62), fig, 1.06 + .05 * u / d, .6); vignette(c, .6)

def drops(c, x, y, r, t):
    for i, (dx, dy) in enumerate(((-.86, -.05), (.92, -.12), (-.98, .30), (.80, .34))):
        v = (t * .8 + i * .27) % 1; c.save(); c.translate(x + dx * r, y + dy * r + v * r * .5); s = r * .11; c.new_path(); c.move_to(0, -s * 1.7); c.curve_to(s * .4, -s * .7, s, -s * .3, s, s * .2); c.arc(0, s * .2, s, 0, math.pi); c.curve_to(-s, -s * .3, -s * .4, -s * .7, 0, -s * 1.7); c.close_path(); fill_stroke(c, rgb('8FD6FF'), s * .28); c.restore()

def s_thin(c, t, u, d, still=False):
    br = math.sin(t * 7)
    with Cam(c, (1.0 if still else punch(u)) * 1.04, CX, 950):
        back_wall(c, t, .42, 0, .0); wash(c, (.55, .16, .12), .13); bust(c, 500, 1040 - 7 * br, 205 + 3 * br, t, hands=((-.18, 1.42), (1.0, 3.2)), mood='woozy', talk=.45 + .35 * br, look=(0, .2), tilt=.05 * math.sin(t * 1.7)); drops(c, 500, 1040, 205, t)
    vignette(c, .66, (.05, .02, .05))

def ic_force(c, x, y, s):
    c.rectangle(x - 112, y - 104, 224, 208); fillc(c, INK); rr(c, x - 118, y - 110, 236, 220, 14); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
    for k in (-1, 1):
        c.rectangle(x + (k * 24 if k > 0 else -108), y - 100, 84, 200); fill_stroke(c, rgb('8E9BD0'), 9); c.save(); c.translate(x + k * 72, y); c.scale(k, 1); poly(c, [(-34, -17), (6, -17), (6, -42), (52, 0), (6, 42), (6, 17), (-34, 17)]); fill_stroke(c, EMBER, 11); c.restore()
def ic_breath(c, x, y, s):
    for i, (yy, L, r) in enumerate(((-52, 96, 27), (0, 132, 34), (54, 80, 24))):
        for w, col in ((36, INK), (18, rgb('58B4FF'))):
            c.new_path(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(w); c.set_source_rgb(*col); c.move_to(x - 96, y + yy); c.line_to(x - 96 + L, y + yy)
            c.arc(x - 96 + L, y + yy + (-r if i < 2 else r), r, math.pi / 2 if i < 2 else -math.pi / 2, math.pi * 1.9 if i < 2 else math.pi * 1.1) if i < 2 else c.arc(x - 96 + L, y + yy + r, r, -math.pi / 2, math.pi * .75)
            c.stroke()

def s_choice2(c, t, u, d):
    s_thin(c, t, 5, 5, True); t0 = q2.at(5) - .06
    choice(c, t - t0, q2.at(9) - q2.at(5), a2.t0 - t0, 1, ((('FORCE', 'THE DOORS'), ic_force), (('SIT AND', 'BREATHE'), ic_breath)), timer=(q2.t1 + .02 - t0, a2.t0 - t0))

def s_breathe(c, t, u, d):
    k = ease(u / .5); br = .5 + .5 * math.sin(t * 2.6)
    with Cam(c, punch(u) * (1.0 + .05 * u / d), CX, 1200, 0, -265):
        back_wall(c, t, .75, 0, .5)
        for vy, sg in ((640, 1), (1440, -1)):
            for vx in (420, 660): rr(c, vx - 96, vy - 34, 192, 68, 14); fill_stroke(c, rgb('2A3164'), 11); [line(c, [(vx - 70, vy - 16 + i * 16), (vx + 70, vy - 16 + i * 16)], 7, rgb('8C99CE')) for i in range(3)]
            for i in range(10):
                v = (t * .55 + i / 10) % 1; x0 = 420 + 240 * (i % 2); s_ = 1 if i % 2 else -1; x = x0 + s_ * 150 * math.sin(v * 2.6); y = vy + sg * (40 + 350 * v); a = k * math.sin(v * math.pi)
                line(c, [(x - s_ * 16, y - sg * 46), (x + s_ * 4, y - sg * 20), (x, y + sg * 14)], 15, rgb('7FD4FF'), .85 * a)
        glow(c, CX, 1330, 560, rgb('8FD6FF'), .34 * k); sit(c, CX, 1600, 600, t, cross=True, mood='calm', blink=1, tilt=.02 * math.sin(t * 1.3), lift=8 * br); breath(c, CX - 40, 1240, 170, t, 1.9, .45 * k)
    vignette(c, .5)

def ornament(c, x, y, r, rot=0.0, col=rgb('F0283C')):
    c.save(); c.translate(x, y); c.rotate(rot); glow(c, 0, 0, r * 2.2, col, .35); rr(c, -r * .26, -r * 1.26, r * .52, r * .36, r * .08); fill_stroke(c, SUN, r * .13); c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, col, r * .15)
    c.save(); c.arc(0, 0, r * .92, 0, 2 * math.pi); c.clip(); c.rectangle(-r, -r * .14, 2 * r, r * .30); fillc(c, PAPER); c.restore(); c.save(); c.translate(-r * .36, -r * .46); c.rotate(-.6); c.scale(1, .5); c.arc(0, 0, r * .24, 0, 2 * math.pi); c.restore(); fillc(c, (1, 1, 1), .75); c.restore()

def s_gap(c, t, u, d):
    """An ornament rolls across the car floor and over the edge."""
    k = ramp(u, 0, d); on = blink(t, 1.3); edge = 560; x = lerp(190, edge + 90, ease(min(1, k * 1.5)) ** 1.1); f = max(0, k - .62) / .38; y = 860 + 900 * f * f
    c.set_source_rgb(*rgb('0A0D28')); c.paint()
    with Cam(c, punch(u, .04) * 1.04, 560, 960):
        c.save(); c.rectangle(720, -40, 420, 1340); c.clip(); c.set_source_rgb(*mix(rgb('10163E'), rgb('3B2A5E'), .6 * on)); c.paint(); xtree(c, 930, 1210, 620, on, t, dark=.5 * (1 - on)); c.restore()
        c.rectangle(720, 1210, 420, 120); fill_stroke(c, rgb('3B437C'), 18); c.rectangle(720, 1330, 60, 700); fill_stroke(c, rgb('49528F'), 16); c.rectangle(780, 1330, 400, 700); fillc(c, '12173C'); text(c, '8', 930, 1700, 220, mix(rgb('12173C'), SUN, .5))
        g = cairo.LinearGradient(0, 900, 0, H); g.add_color_stop_rgb(0, *rgb('1B2150')); g.add_color_stop_rgb(.5, *rgb('080A20')); g.add_color_stop_rgb(1, 0, 0, .02); c.rectangle(-40, 1080, 760, 900); c.set_source(g); c.fill()
        c.rectangle(-60, 330, 640, 610); g = cairo.LinearGradient(0, 330, 0, 940); g.add_color_stop_rgb(0, *rgb('F4F0D0')); g.add_color_stop_rgb(1, *rgb('B9A98C')); c.set_source(g); c.fill(); line(c, [(-40, 610), (580, 610)], 40, INK); line(c, [(-40, 608), (580, 608)], 20, rgb('9AA7DA'))
        line(c, [(-80, 838), (30, 876)], 74, INK); line(c, [(-80, 838), (30, 876)], 50, rgb('3A3F70')); rr(c, 10, 806, 92, 130, 34); fill_stroke(c, EMBER, 16)
        rr(c, -60, 936, 680, 92, 12); fill_stroke(c, rgb('6E7DB8'), 22); rr(c, -60, 1028, 640, 66, 10); fill_stroke(c, rgb('46528E'), 18); rr(c, 560, 926, 70, 34, 8); fill_stroke(c, rgb('C9A45A'), 12)
        a = .5 + .5 * math.sin(t * 10); rr(c, 640, 1040, 70, 156, 20); c.set_source_rgba(1, .25, .28, .35 + .4 * a); c.set_line_width(12); c.stroke()
        for q in range(4 if f > 0 else 0): puff(c, x - 6 + 2 * q, y - 60 - 46 * q, 20 - 4 * q, (1, 1, 1), .22)
        ornament(c, x, y, 74, x / 74)
    vignette(c, .5)

def s_fall(c, t, u, d):
    """Follow it down the shaft until there is no light left."""
    k = ramp(u, 0, d); off = 340 + 5200 * k ** 1.7; y9 = 1290 - off
    c.save(); shaft(c, t, y9 - 190, y9=y9, on=.6, lamp=.8, tree=True, car=y9 > -400); c.restore(); q = ease(k * 1.15); wash(c, (.0, .0, .03), .66 * q * q)
    for i in range(9): x = 330 + (i * 97) % 390; v = (t * 4 + i * .31) % 1; line(c, [(x, H * (1 - v)), (x, H * (1 - v) + 190)], 6, (.7, .8, 1), .35 * min(1, k * 3) * (1 - .6 * q))
    ornament(c, 530 + 26 * math.sin(t * 5), 860 + 60 * k, 74 * (1 - .62 * q), t * 6); vignette(c, .6)

def dots(c, x, y, s, t, col=PAPER):
    c.save(); c.translate(x, y); rr(c, -92 * s, -50 * s, 184 * s, 100 * s, 46 * s); fill_stroke(c, col, 11 * s)
    for i in range(3): c.arc((-46 + i * 46) * s, 8 * s * math.sin(t * 7 - i * .9), 12 * s, 0, 2 * math.pi); fillc(c, INK)
    c.restore()

def s_wait(c, t, u, d):
    a = .5 + .5 * abs(math.sin(t * 6.3)); on = blink(t)
    with Cam(c, 1.04 + .05 * ease(u / d), CX, 1250, 0, -265):
        back_wall(c, t, .62, on * .7, 1.0, a * (int(t * 1.4) % 2 == 0)); sit(c, 440, 1630, 660, t, hug=1, rock=.6, mood='tired', look=(.9, -.5), tilt=.04)
        if int(t * 1.4) % 2 == 0: dots(c, 690, 640, .95, t, rgb('C9FBCF'))
        else: dots(c, 720, 1010, .95, t)
    vignette(c, .55)

def s_friend(c, t, u, d):
    a = .35 + .65 * abs(math.sin(t * 7)); c.set_source_rgb(*WALL); c.paint()
    with Cam(c, 1.0 + .07 * ease(u / d), 600, 850):
        plate(c, t, led=1.0, amt=a, cx=800, cy=1010, s=1.0); wash(c, (.10, .30, .16), .10); bust(c, 300, 1010, 215, t, mood='happy', tilt=.16 + .03 * math.sin(t * 2), look=(.8, 0), hands=((-1, 3.4), (1, 3.4)))
        for i in range(3): v = (t * .5 + i / 3) % 1; text(c, 'z' if i % 2 else 'Z', 130 - 30 * v, 720 - 260 * v, 60 + 40 * v, PAPER, stroke=8) if u > d * 5 else None
    vignette(c, .55)

def torch(c, x, y, r, a):
    glow(c, x, y, r * 5, (1, .96, .8), .75 * a); glow(c, x, y, r * 1.8, (1, 1, .95), a); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()

def s_beam(c, t, u, d):
    """The tree is dead. A flashlight comes down the hall."""
    k = ease(u / d); x, y, r = lerp(470, 560, k) + 40 * math.sin(t * 5), lerp(770, 860, k) + 14 * abs(math.sin(t * 5)), lerp(12, 64, k)
    pov(c, t, 0, None, 1.05, .4, exit_=.0 if int(t * 13) % 4 == 0 else .5); torch(c, x, y, r, 1); vignette(c, .55)

SKIN = rgb('CDBFC2')
def mechanic(c, x, y, r, t=0, talk=0.0, look=(0, 0), hand=None, eyes=1.0, lit=0.0, tilt=0.0):
    """The man who comes too early. Friendly smile, eyes that never blink, a name patch with no name."""
    lw = r * .11; suit = rgb('34406E'); c.save()
    c.move_to(x - r * 1.75, y + r * 9); c.curve_to(x - r * 1.8, y + r * 2.0, x - r * 1.3, y + r * 1.45, x - r * .2, y + r * 1.18); c.line_to(x + r * .2, y + r * 1.18); c.curve_to(x + r * 1.3, y + r * 1.45, x + r * 1.8, y + r * 2.0, x + r * 1.75, y + r * 9); c.close_path(); fill_stroke(c, suit, lw)
    line(c, [(x, y + r * 1.5), (x, y + r * 9)], lw * .8, INK); [poly(c, [(x, y + r * 1.62), (x + k * r * .62, y + r * 1.22), (x + k * r * .78, y + r * 1.62), (x + k * r * .26, y + r * 2.1)]) or fill_stroke(c, mix(suit, (1, 1, 1), .16), lw * .7) for k in (-1, 1)]
    rr(c, x + r * .45, y + r * 2.25, r * .80, r * .42, r * .08); fill_stroke(c, PAPER, lw * .6)
    c.save(); c.translate(x, y); c.rotate(tilt); rr(c, -r * .30, r * .75, r * .60, r * .62, r * .14); fill_stroke(c, mix(SKIN, INK, .18), lw)
    for k in (-1, 1): oval(c, k * r * .88, r * .12, r * .17, r * .26); fill_stroke(c, SKIN, lw * .8)
    c.new_path(); c.move_to(-r * .86, -r * .5); c.line_to(-r * .86, r * .25); c.curve_to(-r * .84, r * .95, -r * .40, r * 1.24, 0, r * 1.24); c.curve_to(r * .40, r * 1.24, r * .84, r * .95, r * .86, r * .25); c.line_to(r * .86, -r * .5); c.close_path(); fill_stroke(c, SKIN, lw)
    c.save(); c.new_path(); c.rectangle(-r * .80, -r * .5, r * 1.60, r * .86); c.set_source_rgba(*INK, .50 * (1 - lit)); c.fill(); c.restore()
    lx, ly = look[0] * r * .06, look[1] * r * .05
    for k in (-1, 1): oval(c, k * r * .36, -r * .02, r * .17, r * .17 * max(.1, eyes)); fillc(c, PAPER); c.set_source_rgb(*INK); c.set_line_width(lw * .55); c.stroke(); oval(c, k * r * .36, -r * .02, r * .17, r * .17); fillc(c, PAPER); c.arc(k * r * .36 + lx, -r * .02 + ly, r * .055, 0, 2 * math.pi); fillc(c, INK)
    c.new_path(); c.move_to(-r * .04, r * .10); c.curve_to(-r * .16, r * .34, -r * .18, r * .44, 0, r * .44); c.set_source_rgb(*INK); c.set_line_width(lw * .6); c.stroke()
    m = .16 + .22 * talk; c.new_path(); c.move_to(-r * .50, r * .62); c.curve_to(-r * .24, r * .72, r * .24, r * .72, r * .50, r * .62); c.curve_to(r * .40, r * (.66 + m * 1.7), -r * .40, r * (.66 + m * 1.7), -r * .50, r * .62); c.close_path(); fill_stroke(c, rgb('2A1024'), lw * .7)
    c.save(); c.new_path(); c.move_to(-r * .50, r * .62); c.curve_to(-r * .24, r * .72, r * .24, r * .72, r * .50, r * .62); c.curve_to(r * .40, r * (.66 + m * 1.7), -r * .40, r * (.66 + m * 1.7), -r * .50, r * .62); c.close_path(); c.clip(); c.rectangle(-r * .6, r * .6, r * 1.2, r * .235); fillc(c, PAPER); [line(c, [(i * r * .115, r * .6), (i * r * .115, r * .83)], lw * .28, INK, .6) for i in range(-4, 5)]; c.restore()
    c.new_path(); c.move_to(-r * .98, -r * .36); c.curve_to(-r * 1.02, -r * 1.10, -r * .55, -r * 1.36, 0, -r * 1.36); c.curve_to(r * .55, -r * 1.36, r * 1.02, -r * 1.10, r * .98, -r * .36); c.close_path(); fill_stroke(c, rgb('6E2A3A'), lw)
    c.new_path(); c.move_to(-r * 1.20, -r * .30); c.curve_to(-r * .7, -r * .62, r * .7, -r * .62, r * 1.20, -r * .30); c.curve_to(r * .7, -r * .10, -r * .7, -r * .10, -r * 1.20, -r * .30); c.close_path(); fill_stroke(c, rgb('4E1C2A'), lw); rr(c, -r * .30, -r * 1.06, r * .60, r * .36, r * .08); fill_stroke(c, mix(PAPER, INK, .12), lw * .6); c.restore(); c.restore()
    if hand: open_hand(c, *hand)
def open_hand(c, x, y, s, sx, sy):
    """A gloved hand held out to us, palm up. sx,sy: his shoulder; the arm widens towards the viewer."""
    G = rgb('7A5A46'); D = mix(G, INK, .35); a = math.atan2(y - sy, x - sx); wx, wy = x - math.cos(a) * 96 * s, y - math.sin(a) * 96 * s; n = (-math.sin(a), math.cos(a))
    for g, col in ((20 * s, INK), (0, rgb('3E4B7E'))):
        w0, w1 = 46 * s + g, 84 * s + g; poly(c, [(sx + n[0] * w0, sy + n[1] * w0), (wx + n[0] * w1, wy + n[1] * w1), (wx - n[0] * w1, wy - n[1] * w1), (sx - n[0] * w0, sy - n[1] * w0)]); fillc(c, col)
    c.save(); c.translate(x, y); c.rotate(a - math.pi / 2); c.scale(s, s); rr(c, -100, -136, 200, 66, 24); fill_stroke(c, rgb('55649C'), 18)
    F = ((-.50, 176), (-.17, 206), (.15, 204), (.47, 172)); base = lambda i: (-66 + i * 44, 40); tip = lambda i, q, d: (base(i)[0] + math.sin(q) * d * .8, 40 + math.cos(q) * d * .8)
    for i, (q, d) in enumerate(F): line(c, [base(i), tip(i, q, d)], 74, INK)
    line(c, [(-62, -20), (-138, 14), (-160, 78)], 76, INK); rr(c, -106, -84, 212, 176, 74); fill_stroke(c, G, 18); line(c, [(-62, -20), (-138, 14), (-160, 78)], 42, G)
    for i, (q, d) in enumerate(F): line(c, [base(i), tip(i, q, d)], 40, G); m = tip(i, q, d * .52); line(c, [(m[0] - 13, m[1]), (m[0] + 13, m[1])], 5, D)
    rr(c, -70, -56, 140, 112, 50); fillc(c, mix(G, (1, 1, 1), .16)); line(c, [(-58, 14), (-10, 28), (54, 8)], 6, D); line(c, [(-52, -22), (4, -10), (58, -26)], 6, D); c.restore()

def s_mech(c, t, u, d):
    k = ease((t - mech.at(3) + .1) / .55)
    def vis(c): glow(c, CX, 960, 420, (1, .95, .8), .35); mechanic(c, 520, 900, 104, t, look=(0, .5), lit=.3)
    with Cam(c, 1.14 + .10 * ease(u / d), 540, 960, 0, -70):
        inside(c, t, gap=1, on=0, lamp=.5, led=.0, visitor=vis, tree=False, exit_=.35); hx, hy = lerp(650, 756, k), lerp(1010, 1074, k)
        if k > .01: open_hand(c, hx, hy, lerp(.34, .80, k), 634, 1010)
        from_behind(c, 300, 1650, 175, -.04, t)
    vignette(c, .55)

def s_mface(c, t, u, d):
    c.set_source_rgb(*rgb('0B1030')); c.paint()
    with Cam(c, 1.0 + .16 * ease(u / d), CX, 860):
        hall(c, -200, -100, W + 200, 1900, t, 0, None, False, 0); glow(c, CX, 1500, 900, (1, .95, .8), .40); mechanic(c, CX, 820, 290, t, talk=talk_amt(man, t), look=(0, .1), lit=.25, tilt=.03 * math.sin(t * 2))
    vignette(c, .6)

def s_wires(c, t, u, d):
    """Behind the call panel: nothing is connected."""
    k = ease(u / d); c.set_source_rgb(*rgb('0D1030')); c.paint(); sw = 5 * math.sin(t * 2.2)
    with Cam(c, 1.02 + .12 * k, CX, 860):
        rr(c, 90, 330, 900, 1180, 40); fill_stroke(c, rgb('1A1F48'), 26)
        for i in range(6): line(c, [(110, 470 + i * 190), (970, 470 + i * 190)], 5, INK, .5)
        c.save(); c.translate(CX, 640); c.arc(0, 0, 250, 0, 2 * math.pi); fill_stroke(c, rgb('46528E'), 24); c.arc(0, 0, 176, 0, 2 * math.pi); fill_stroke(c, rgb('6E7DB8'), 18); c.arc(0, 0, 86, 0, 2 * math.pi); fill_stroke(c, rgb('2A3064'), 16)
        for a in (.8, 2.3, 3.9, 5.5): bolt(c, math.cos(a) * 214, math.sin(a) * 214, 19)
        for x in (-46, 46): rr(c, x - 20, 100, 40, 74, 8); fill_stroke(c, rgb('C9A45A'), 11)
        c.restore()
        for s, col in ((-1, rgb('F0283C')), (1, SUN)):           # stubs on the speaker, and the loose ends hanging a long way off
            x = CX + s * 46; line(c, [(x, 808), (x + s * 6, 870)], 34, INK); line(c, [(x, 808), (x + s * 6, 866)], 18, col); [line(c, [(x + s * 6, 870), (x + s * 6 + q * 9, 902)], 5, rgb('FFB46A')) for q in (-1, 0, 1)]
            X = CX + s * 150; pts = lambda w, q: (c.new_path(), c.set_line_cap(cairo.LINE_CAP_ROUND), c.move_to(X + s * 330, 1500), c.curve_to(X + s * 210, 1400, X + s * 60 + sw, 1330, X + sw * s, 1120), c.set_line_width(w), c.set_source_rgb(*q), c.stroke()); pts(36, INK); pts(19, col)
            for q in (-1, 0, 1): line(c, [(X + sw * s, 1120), (X + sw * s + q * 12, 1084)], 6, rgb('FFB46A'))
        for (ax, ay, sx, sy) in ((104, 344, 1, 1), (976, 344, -1, 1)):     # cobwebs in the corners
            for a in (.12, .45, .78, 1.12, 1.45): line(c, [(ax, ay), (ax + sx * 300 * math.cos(a), ay + sy * 300 * math.sin(a))], 4, (.85, .88, 1), .6)
            for r in (90, 160, 230, 290):
                P = [(ax + sx * r * math.cos(a), ay + sy * r * math.sin(a)) for a in (.12, .45, .78, 1.12, 1.45)]; c.new_path(); c.move_to(*P[0])
                for (x0, y0), (x1, y1) in zip(P, P[1:]): c.curve_to(lerp(x0, x1, .3) - sx * r * .06, lerp(y0, y1, .3) - sy * r * .06, lerp(x0, x1, .7) - sx * r * .06, lerp(y0, y1, .7) - sy * r * .06, x1, y1)
                c.set_source_rgba(.85, .88, 1, .55); c.set_line_width(3.5); c.stroke()
        R = random.Random(8); [puff(c, R.uniform(100, 980), 400 + (R.uniform(0, 1100) + t * 26) % 1100, R.uniform(2, 6), (1, .95, .8), .5) for _ in range(40)]
        bx = lerp(200, 700, k); g = cairo.RadialGradient(bx, 900, 120, bx, 900, 820); g.add_color_stop_rgba(0, 0, 0, .04, 0); g.add_color_stop_rgba(1, 0, 0, .04, .82); c.set_source(g); c.paint()
    vignette(c, .5)

def s_alive(c, t, u, d):
    k = ease((t - voi.t0 + .22) / .12); a = talk_amt(voi, t); fl = k * (1 if u > .3 or int(t * 26) % 2 else .3); c.set_source_rgb(*mix(rgb('12163C'), rgb('0E3A2A'), .5 * fl)); c.paint()
    with Cam(c, 1.02 + .10 * ease(u / d), CX, 820, 4 * a * noise(t * 16)): plate(c, t, led=fl, amt=a, cy=1200, s=1.12, btn=False, label=False); wash(c, (.01, .02, .07), .42 * (1 - fl))
    vignette(c, .72)

def s_final(c, t, u, d):
    tt = end.t0 - .02
    def vis(c): glow(c, CX, 960, 420, (1, .95, .8), .35); mechanic(c, 520, 900, 104, t, look=(0, .5), lit=.3)
    with Cam(c, 1.16 + .06 * ease(u / d), 540, 980, 0, -70): inside(c, t, gap=1, on=0, lamp=.45, led=1.0, amt=.3 + .3 * math.sin(t * 9), visitor=vis, tree=False, exit_=.35); open_hand(c, 756, 1074 + 5 * math.sin(t * 2), .80, 634, 1010); from_behind(c, 330, 1640, 175, .10 * math.sin(t * 3.4), t)
    vignette(c, .55); t0 = end.at(1) - .05
    if t > t0: choice(c, t - t0, .22, 99, 1, ((('GO WITH', 'HIM'), ic_him), (('LISTEN', 'TO HER'), ic_her)), timer=(end.t1 + .05 - t0, TOTAL - .12 - t0))
    if t > TOTAL - .12: c.set_source_rgb(.01, .01, .03); c.paint()
def ic_him(c, x, y, s):
    c.save(); c.rectangle(x - 200, y - 172, 400, 316); c.clip(); mechanic(c, x, y - 4, 82, 0, look=(0, 0), lit=.35); c.restore()
def ic_her(c, x, y, s): grille(c, x, y, 88, 1.0, .7, ic_her.t)

SHOTS = [(0, s_stop), (hook.at(5) - .10, s_open), (hook.at(9) - .06, s_eyes), (call.t0 - .05, s_tower), (call.at(8) - .52, s_button), (disp.t0 - .08, s_speaker), (disp.at(4) - .10, s_look), (disp.at(8) - .06, s_sunrise), (title.t0 - .06, s_title),
         (q1.t0 - .05, s_hatch), (q1.at(8) - .06, s_choice1), (a1.at(3) - .06, s_movie), (a1.at(7) - .06, s_roof), (mid.t0 - .06, s_hall1), (mid.at(8) - .06, s_peek), (mid.at(13) - .06, s_hall2), (q2.t0 - .05, s_thin), (q2.at(5) - .06, s_choice2),
         (a2.t0 + .62, s_breathe), (a2.at(7) - .05, s_gap), (a2.at(12) - .05, s_fall), (wait.t0 - .06, s_wait), (wait.at(8) - .06, s_friend), (mech.t0 - .10, s_beam), (mech.at(1) - .06, s_mech), (man.t0 - .06, s_mface), (man.at(4) - .08, s_wires), (voi.t0 - .42, s_alive), (end.t0 - .10, s_final)]
STARTS = [a for a, _ in SHOTS] + [TOTAL]

def draw(c, t):
    SUNNY[0] = 0.0      # his head never turns gold tonight: it is not morning yet
    ic_her.t = t; i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i])
    if f is not s_title and t < TOTAL - .12:
        k = ease(ramp(t, voi.at(2) - .10, voi.at(2) + .22)) * (1 - ease(ramp(t, end.t0 - .25, end.t0 + .05))); pl = math.exp(-((t - disp.at(13)) * 3) ** 2) + k * (.5 + .5 * math.sin(t * 16))
        with Cam(c, 1 + .12 * k, CX, 214, 0, 214 * k): night_clock(c, minute(t), M0, M1, 1.0, pl)
    draw_caption(c, CH, t, hide=('title',))

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
