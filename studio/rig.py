"""Shared drawing kit for the channel: palette, the hero character, small helpers.
Everything is original vector art drawn with cairo, so any size or pose is free to render."""
import math
import cairocffi as cairo

def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

INK = rgb('161832')
PAPER = rgb('FFF6E9')
SHADE = rgb('E3D6E0')
EMBER = rgb('FF6438')
EMBER_D = rgb('D9431F')
SUN = rgb('FFC23D')
SUN_L = rgb('FFE08A')
TEAL = rgb('2BB5A8')
NIGHT = rgb('1A1B4B')
DUSK = rgb('5B2E86')
ROSE = rgb('F2578A')

def mix(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))

def rr(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()

def glow(c, x, y, r, col, a=1.0, inner=0.0):
    g = cairo.RadialGradient(x, y, r * inner, x, y, r)
    g.add_color_stop_rgba(0, *col, a)
    g.add_color_stop_rgba(0.45, *col, a * 0.35)
    g.add_color_stop_rgba(1, *col, 0)
    c.set_source(g)
    c.arc(x, y, r, 0, 2 * math.pi)
    c.fill()

def fill_stroke(c, col, lw, ink=INK):
    c.set_source_rgb(*col)
    c.fill_preserve()
    c.set_source_rgb(*ink)
    c.set_line_width(lw)
    c.stroke()

MOON, MOON_S, CRATER = rgb('E4E9FF'), rgb('B7C1F1'), rgb('BAC4F3')
GOLD, GOLD_S = rgb('FFE394'), rgb('FFBE52')
SUNNY = [0.0]   # 0 = moon, 1 = he made it to morning

def cap(c, r, lw, face=True, col=EMBER):
    """Orange ball cap with a sunrise on the front, brim to one side."""
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(-r * 1.02, -r * .34); c.curve_to(-r * 1.08, -r * 1.00, -r * .62, -r * 1.34, 0, -r * 1.34); c.curve_to(r * .62, -r * 1.34, r * 1.08, -r * 1.00, r * 1.02, -r * .34)
    c.curve_to(r * .55, -r * .60, -r * .55, -r * .60, -r * 1.02, -r * .34); c.close_path(); fill_stroke(c, col, lw)
    c.save(); c.move_to(-r * 1.02, -r * .34); c.curve_to(-r * 1.08, -r * 1.00, -r * .62, -r * 1.34, 0, -r * 1.34); c.curve_to(r * .62, -r * 1.34, r * 1.08, -r * 1.00, r * 1.02, -r * .34); c.curve_to(r * .55, -r * .60, -r * .55, -r * .60, -r * 1.02, -r * .34); c.close_path(); c.clip()
    c.set_source_rgba(1, 1, 1, .20); c.save(); c.translate(-r * .46, -r * 1.02); c.rotate(-.5); c.scale(1, .45); c.arc(0, 0, r * .30, 0, 2 * math.pi); c.restore(); c.fill()
    c.set_source_rgb(*mix(col, INK, .30)); c.set_line_width(lw * .5)
    for k in (-1, 1): c.move_to(0, -r * 1.34); c.curve_to(k * r * .30, -r * 1.22, k * r * .52, -r * .90, k * r * .54, -r * .40); c.stroke()
    c.restore()
    c.arc(0, -r * 1.36, r * .085, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, mix(col, INK, .25), lw * .6)
    if face:
        # sunrise badge
        c.save(); c.translate(-r * .06, -r * .70); c.set_source_rgb(*SUN_L); c.arc(0, 0, r * .165, math.pi, 2 * math.pi); c.close_path(); c.fill()
        c.set_line_width(r * .052)
        for a in (-1.0, -.5, 0, .5, 1.0): c.move_to(math.sin(a) * r * .225, -math.cos(a) * r * .225); c.line_to(math.sin(a) * r * .30, -math.cos(a) * r * .30); c.stroke()
        c.move_to(-r * .26, r * .035); c.line_to(r * .26, r * .035); c.stroke(); c.restore()
        # brim
        c.move_to(r * .16, -r * .53); c.curve_to(r * .60, -r * .66, r * 1.30, -r * .66, r * 1.62, -r * .40); c.curve_to(r * 1.70, -r * .30, r * 1.58, -r * .22, r * 1.44, -r * .23); c.curve_to(r * 1.05, -r * .28, r * .60, -r * .32, r * .30, -r * .33); c.curve_to(r * .14, -r * .34, r * .06, -r * .46, r * .16, -r * .53); c.close_path(); fill_stroke(c, mix(col, INK, .14), lw)
        c.set_source_rgb(*mix(col, INK, .42)); c.set_line_width(lw * .42); c.move_to(r * .42, -r * .47); c.curve_to(r * .80, -r * .53, r * 1.20, -r * .51, r * 1.46, -r * .36); c.stroke()
    else:  # from behind: the strap
        c.arc(0, -r * .47, r * .26, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, mix(MOON, INK, .10), lw * .7); rr(c, -r * .34, -r * .52, r * .68, r * .13, r * .05); fill_stroke(c, mix(col, INK, .25), lw * .6)

def head(c, x, y, r, mood='calm', look=(0, 0), tilt=0.0, blink=0.0, talk=0.0, lw=None, shade=True, face=True, spark=None, sun=None, halo=True, **_):
    """The hero: a small moon for a head. It warms to gold when the sun comes up.
    mood: calm, tired, woozy, scared, smug, cold, happy, laugh (talk opens the mouth further), shock, sad, cross."""
    k = SUNNY[0] if sun is None else sun
    lw = lw or r * 0.115; skin = mix(MOON, GOLD, k); dark = mix(MOON_S, GOLD_S, k)
    c.save(); c.translate(x, y); c.rotate(tilt)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if halo: glow(c, 0, 0, r * (1.9 + .5 * k), mix(rgb('A9B6FF'), SUN, k), .34 + .22 * k, .42)
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgb(*skin); c.fill()
    c.save(); c.arc(0, 0, r, 0, 2 * math.pi); c.clip()
    if shade:
        c.arc(-r * .24, -r * .18, r * 1.06, 0, 2 * math.pi); c.rectangle(r * 2, -r * 2, -r * 4, r * 4); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgb(*dark); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    for cx, cy, q in ((-.80, -.14, .15), (.80, -.12, .12), (.90, .22, .09), (-.66, .70, .15), (.52, .78, .13), (-.26, .90, .08), (.80, .52, .07)) if face else ((-.35, -.45, .24), (.42, -.18, .20), (-.12, .34, .16), (.10, -.80, .13), (-.74, .12, .12), (.62, .48, .13)):
        a = 1 - .12 * k
        c.arc(cx * r, cy * r, q * r, 0, 2 * math.pi); c.set_source_rgba(*mix(CRATER, rgb('FFC25E'), k), a); c.fill()
        c.arc(cx * r, cy * r, q * r * .82, math.pi * .05, math.pi * .85); c.set_source_rgba(1, 1, 1, .55 * a); c.set_line_width(q * r * .22); c.stroke()
    c.restore()
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    cap(c, r, lw, face)
    if not face: c.restore(); return
    lx, ly = look[0] * r * .13, look[1] * r * .10
    ex, ey, rx, ry = r * .36, r * .06, r * .115, r * .175
    def oval(px, py, a, b): c.save(); c.translate(px, py); c.scale(a, b); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    for s in (-1, 1):  # cheeks
        oval(s * r * .62 + lx * .6, r * .40 + ly * .5, r * .13, r * .085); c.set_source_rgba(*mix(rgb('F29BC0'), EMBER, k * .5), .55 if mood != 'cold' else .9); c.fill()
    wide = mood in ('scared', 'shock')
    for s in (-1, 1):
        px, py = s * ex + lx, ey + ly; c.set_source_rgb(*INK)
        if blink > .6 or mood in ('happy', 'laugh'):
            c.set_line_width(lw * .85)
            if mood in ('happy', 'laugh'): c.arc(px, py + r * .06, rx * 1.25, math.pi * 1.1, math.pi * 1.9)
            else: c.move_to(px - rx * 1.1, py + r * .03); c.line_to(px + rx * 1.1, py + r * .03)
            c.stroke()
        elif wide:
            oval(px, py, r * .215, r * .255); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw * .6); c.stroke()
            q = .088 if not spark else .125; oval(px + lx * .6, py + ly * .8, r * q, r * q * 1.15); c.fill()
            if spark:
                for w, col in ((.056, SUN), (.026, (1, 1, .92))): oval(px + lx * .6 + r * .035, py + ly * .8 - r * .035, r * w * spark, r * w * spark); c.set_source_rgb(*col); c.fill()
                c.set_source_rgb(*INK)
        else:
            oval(px, py, rx, ry); c.fill(); oval(px + rx * .32, py - ry * .42, rx * .34, rx * .36); c.set_source_rgb(1, 1, 1); c.fill(); c.set_source_rgb(*INK)
        if mood in ('tired', 'woozy'):
            c.save(); c.rectangle(px - rx * 1.6, py - ry * 1.4, rx * 3.2, ry * 1.38); c.set_source_rgb(*skin); c.fill(); c.restore()
            c.set_source_rgb(*INK); c.set_line_width(lw * .75); c.move_to(px - rx * 1.45, py - ry * .06); c.line_to(px + rx * 1.45, py - ry * .06); c.stroke()
            c.set_source_rgb(*mix(rgb('8C7BD0'), EMBER, k * .6)); c.set_line_width(lw * .5); c.arc(px, py + ry * .62, rx * 1.2, math.pi * .2, math.pi * .8); c.stroke(); c.set_source_rgb(*INK)
        if mood in ('scared', 'cold', 'sad', 'shock'):
            c.set_line_width(lw * .7); d = .36 if wide else .27; c.move_to(px - s * r * .16, py - r * (d + .07)); c.line_to(px + s * r * .15, py - r * (d - .06)); c.stroke()
        if mood == 'cross': c.set_line_width(lw * 1.0); c.move_to(px - s * r * .20, py - r * .17); c.line_to(px + s * r * .20, py - r * .35); c.stroke()
        if mood == 'smug':
            c.set_line_width(lw * .7); c.move_to(px - s * r * .15, py - r * .27); c.line_to(px + s * r * .15, py - r * .36); c.stroke()
    my = r * .50 + ly; c.set_source_rgb(*INK); c.set_line_width(lw * .78)
    if mood == 'laugh':      # wide open, with the upper teeth
        o = r * (.17 + .20 * min(1, talk)); w = r * .27; c.new_path(); c.move_to(lx - w, my - r * .10); c.curve_to(lx - w * .84, my + o, lx + w * .84, my + o, lx + w, my - r * .10); c.close_path(); c.set_source_rgb(*rgb('5A1C2C')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw * .6); c.stroke(); c.move_to(lx - w * .82, my - r * .072); c.line_to(lx + w * .82, my - r * .072); c.line_to(lx + w * .68, my + r * .005); c.line_to(lx - w * .68, my + r * .005); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill()
    elif talk > .08:
        oval(lx, my, r * .14, r * (.04 + .12 * min(1, talk))); c.set_source_rgb(*mix(INK, EMBER, .25)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw * .5); c.stroke()
    elif mood in ('scared', 'cold'):
        w = r * .24; c.move_to(lx - w, my)
        for i in range(1, 7): c.line_to(lx - w + 2 * w * i / 6, my + (r * .07 if i % 2 else -r * .02))
        c.stroke()
    elif mood == 'shock': oval(lx, my + r * .04, r * .10, r * .14); c.fill()
    elif mood in ('sad', 'cross'): c.arc(lx, my + r * .18, r * .18, math.pi * 1.2, math.pi * 1.8); c.stroke()
    elif mood == 'woozy': c.move_to(lx - r * .2, my + r * .05); c.curve_to(lx - r * .08, my - r * .04, lx + r * .06, my + r * .14, lx + r * .2, my + r * .04); c.stroke()
    elif mood in ('smug', 'tired'): c.move_to(lx - r * .17, my + r * .02); c.curve_to(lx, my + r * .10, lx + r * .15, my + r * .05, lx + r * .24, my - r * .08); c.stroke()
    else: c.arc(lx, my - r * .12, r * .18, math.pi * .2, math.pi * .8); c.stroke()
    c.restore()

def plaster(c, x, y, s, ang):
    c.save(); c.translate(x, y); c.rotate(ang)
    rr(c, -s, -s * 0.36, 2 * s, s * 0.72, s * 0.34)
    fill_stroke(c, rgb('FFB98A'), s * 0.13)
    rr(c, -s * 0.34, -s * 0.36, s * 0.68, s * 0.72, s * 0.05)
    c.set_source_rgb(*rgb('FFDCC2')); c.fill()
    c.restore()

def joint(ax, ay, bx, by, l1, l2, bend):
    """Two-bone reach: where the knee or elbow goes."""
    dx, dy = bx - ax, by - ay
    d = max(1e-6, math.hypot(dx, dy))
    dd = min(d, (l1 + l2) * 0.999)
    a = math.acos(max(-1, min(1, (l1 * l1 + dd * dd - l2 * l2) / (2 * l1 * dd))))
    t = math.atan2(dy, dx) + bend * a
    return ax + math.cos(t) * l1, ay + math.sin(t) * l1

def limb(c, pts, w, col=INK):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_source_rgb(*col); c.set_line_width(w)
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.stroke()

def hero(c, x, y, s, feet=None, hands=None, lean=0.0, crouch=0.0, facing=1, pack=True, limb_w=None, **face):
    """Full body, x/y is the ground point between the feet, s is total height in px."""
    r = s * 0.185; w = limb_w or s * 0.050; face.setdefault('halo', False)
    hip = (x - lean * s * 0.10, y - s * (0.32 - crouch * 0.16))
    sh = (hip[0] + math.sin(lean) * s * 0.24, hip[1] - math.cos(lean) * s * 0.24)
    hd = (sh[0] + math.sin(lean) * r * 1.1, sh[1] - r * 1.0)
    feet = feet or ((-0.08, 0), (0.08, 0)); hands = hands or ((-0.15, 0.19), (0.15, 0.19))
    def arm(h):
        h = (sh[0] + h[0] * s, sh[1] + h[1] * s); a = (sh[0], sh[1] + s * .045); e = joint(*a, *h, s * .13, s * .13, facing)
        limb(c, [a, e, h], w * 1.75); limb(c, [a, e, h], w * .98, TEAL); c.arc(*h, w * .80, 0, 2 * math.pi); fill_stroke(c, EMBER, w * .42)
    arm(hands[0])
    if pack:
        c.save(); c.translate(sh[0] - facing * s * .115, sh[1] + s * .1); c.rotate(lean); rr(c, -s * .085, -s * .095, s * .17, s * .23, s * .05); fill_stroke(c, SUN, w * .5); rr(c, -s * .06, s * .03, s * .12, s * .07, s * .02); fill_stroke(c, mix(SUN, INK, .15), w * .36); c.restore()
    for (fx, fy) in feet:
        f = (x + fx * s, y + fy * s - s * .02); k = joint(*hip, *f, s * .165, s * .165, -facing); limb(c, [hip, k, f], w * 1.15)
        c.save(); c.translate(f[0] + facing * s * .018, f[1]); rr(c, -s * .045, -s * .032, s * .10, s * .055, s * .024); fill_stroke(c, EMBER, w * .42); c.restore()
    limb(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)], s * .185); limb(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)], s * .142, TEAL)
    arm(hands[1]); head(c, hd[0], hd[1], r, **face)
    return dict(head=hd, shoulder=sh, hip=hip, r=r)

def lantern(c, x, y, s, lit=1.0):
    c.save(); c.translate(x, y)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgb(*INK); c.set_line_width(s * 0.09)
    c.arc(0, -s * 0.52, s * 0.24, math.pi, 2 * math.pi); c.stroke()
    rr(c, -s * 0.27, -s * 0.42, s * 0.54, s * 0.76, s * 0.12)
    fill_stroke(c, mix(rgb('55608F'), SUN_L, lit), s * 0.09)
    c.save(); c.translate(0, s * 0.03); c.scale(0.7, 1); c.arc(0, 0, s * 0.19, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*mix(rgb('55608F'), EMBER, lit)); c.fill()
    rr(c, -s * 0.33, s * 0.28, s * 0.66, s * 0.17, s * 0.06); fill_stroke(c, TEAL, s * 0.08)
    rr(c, -s * 0.25, -s * 0.53, s * 0.5, s * 0.15, s * 0.06); fill_stroke(c, TEAL, s * 0.08)
    c.restore()

def text(c, s, x, y, size, col=PAPER, font='Lilita One', stroke=0, stroke_col=INK, align='c', track=0, source=None, bold=False):
    """Centered/left/right text with an optional thick outline behind it. y is the baseline."""
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    adv = [c.text_extents(ch)[4] for ch in s]
    if track:
        w = sum(adv) + track * (len(s) - 1)
    else:
        w = c.text_extents(s)[4]
    x0 = x - (w / 2 if align == 'c' else w if align == 'r' else 0)
    c.new_path()
    if track:
        cx = x0
        for ch, a in zip(s, adv):
            c.move_to(cx, y); c.text_path(ch); cx += a + track
    else:
        c.move_to(x0, y); c.text_path(s)
    if stroke:
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_source_rgb(*stroke_col); c.set_line_width(stroke * 2); c.stroke_preserve()
    if source is not None:
        c.set_source(source)
    else:
        c.set_source_rgb(*col)
    c.fill()
    return w
