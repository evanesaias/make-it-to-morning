"""Set pieces for Night 8: a wolf pack (sitting, howling, trotting, face to face, from above, yawning), an A-frame cabin with a round loft window, the clearing in the dark and in his own moonlight, the loft, the outhouse outside and inside, a trail camera."""
from assets import *

def lgrad(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for p, col, a in stops: g.add_color_stop_rgba(p, *(rgb(col) if isinstance(col, str) else col), a)
    c.set_source(g)
def soft(c, x, y, a, b, col, al, rot=0.0):
    """A soft spot of light or shadow."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(a, b); g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); q = rgb(col) if isinstance(col, str) else col
    for p, k in ((0, 1), (.45, .55), (1, 0)): g.add_color_stop_rgba(p, *q, al * k)
    c.set_source(g); c.arc(0, 0, 1, 0, 2 * math.pi); c.fill(); c.restore()
def plank_box(c, x, y, w, h, r, col, lw=14, ink=INK): rr(c, x, y, w, h, r); fill_stroke(c, col, lw, ink)
def shake(t, t0, a=14, d=7, f=48): return a * math.exp(-(t - t0) * d) * math.cos((t - t0) * f) if t >= t0 else 0.0

# ---------- the pack ----------
COATS = {   # back, shade, pale parts
 'grey': ('8791B4', '4F587F', 'E6EBF8'), 'dark': ('565E80', '343A58', 'B4BCD6'), 'sand': ('C0A78E', '7D6757', 'F5E9D8'), 'white': ('C9D2EA', '8A94B8', 'FFFFFF'), 'brown': ('94786C', '574540', 'E8D8CB')}
AMBER = rgb('FFC93D')
def _tone(coat, lit, tint=(.05, .07, .20)):
    """Colours of a coat for how much light falls on it. Unlit fur keeps a little blue, so the shape still reads on dark snow."""
    A, D, P = (rgb(q) for q in COATS[coat]); f = lambda q: mix(mix(tint, q, .20), q, lit); return f(A), f(D), f(P), mix((.02, .02, .07), INK, lit)
def _jag(c, pts, d=.05):
    """A furry edge: little points along the line pts."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L_ = math.hypot(x1 - x0, y1 - y0) + 1e-6; nx, ny = (y1 - y0) / L_, -(x1 - x0) / L_; c.line_to(x0 + (x1 - x0) * .62 + nx * d, y0 + (y1 - y0) * .62 + ny * d); c.line_to(x1, y1)
def wolf_side_head(c, x, y, r, up=0.0, mouth=0.0, coat='grey', lit=1.0, blink=0.0, ear=0.0, eyes=0.0, look=0.0, tilt=0.0, big_ears=1.0):
    """Head in profile, facing right. up: 0 level, 1 nose to the sky; mouth: how far it is open."""
    A, D, P, ink = _tone(coat, lit); lw = .15; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink); c.save(); c.translate(x, y); c.rotate(-up * 1.16 + tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    back = .55 * ear + .55 * up
    def an_ear(ex, ey, k, col):
        c.save(); c.translate(ex, ey); c.rotate(-back * k); c.scale(big_ears, big_ears); c.new_path(); c.move_to(-.36, .22); c.curve_to(-.35, -.18, -.20, -.52, .0, -.68); c.curve_to(.20, -.50, .36, -.18, .36, .20); c.close_path(); fs(col, .9); c.new_path(); c.move_to(-.15, .10); c.curve_to(-.14, -.12, -.05, -.32, .02, -.42); c.curve_to(.12, -.30, .20, -.10, .20, .08); c.close_path(); fillc(c, mix(P, rgb('D98A8A'), .35 * lit)); c.restore()
    an_ear(.26, -.78, .8, D)
    m = .62 * mouth; jaw = lambda: (c.new_path(), c.move_to(.30, .30), c.curve_to(.80, .44 + m * .5, 1.20, .44 + m * .95, 1.52, .36 + m * 1.02), c.curve_to(1.62, .44 + m * 1.02, 1.50, .66 + m * .95, 1.24, .74 + m * .80), c.curve_to(.90, .84 + m * .5, .50, .92, .16, .84), c.close_path())      # lower jaw
    jaw(); fs(P)
    if mouth > .06: c.new_path(); c.move_to(.62, .34); c.curve_to(.92, .30, 1.30, .26, 1.60, .28); c.line_to(1.44, .40 + m * .98); c.curve_to(1.16, .44 + m * .85, .84, .46 + m * .42, .62, .34); c.close_path(); fs(mix((.02, .02, .05), rgb('5A1C2C'), .3 + .7 * lit), .7); oval(c, 1.12, .36 + m * .62, .26, .07 + .06 * mouth, .32 * mouth); fillc(c, mix((.05, .03, .08), rgb('E98C8C'), .25 + .75 * lit))
    c.new_path(); c.move_to(-.96, .20); c.curve_to(-1.02, -.50, -.62, -.98, -.02, -1.0); c.curve_to(.36, -1.0, .62, -.80, .78, -.54); c.curve_to(1.00, -.40, 1.36, -.40, 1.72, -.32); c.curve_to(1.98, -.24, 1.98, .22, 1.72, .32); c.curve_to(1.30, .42, .96, .42, .66, .42)
    c.curve_to(.56, .70, .30, .92, .02, .98); _jag(c, [(.02, .98), (-.30, 1.00), (-.58, .84), (-.80, .58), (-.96, .20)], .13); c.close_path(); fs(A)
    c.save(); c.new_path(); c.move_to(1.80, -.02); c.curve_to(1.40, -.08, 1.02, -.04, .80, .06); c.curve_to(.56, .14, .44, .10, .30, .02); c.curve_to(.10, .10, -.06, .30, -.18, .52); _jag(c, [(-.18, .52), (-.02, .84), (.30, .78)], .10); c.curve_to(.56, .66, .60, .50, .66, .40); c.curve_to(1.00, .38, 1.34, .36, 1.76, .27); c.curve_to(1.94, .20, 1.94, .04, 1.80, -.02); c.close_path(); fillc(c, P); c.restore()
    oval(c, 1.80, -.18, .20, .17, .1); fs(mix((.02, .02, .05), rgb('1A1B2E'), .5 + .5 * lit), .5); oval(c, 1.76, -.24, .07, .035); fillc(c, (1, 1, 1), .25 + .5 * lit)
    an_ear(-.30, -.80, 1.0, A)
    if blink > .5: c.new_path(); c.arc(.50, -.36, .20, math.pi * .12, math.pi * .92); c.set_source_rgb(*ink); c.set_line_width(lw * .85); c.stroke()
    else:
        if eyes > .02: glow(c, .50, -.24, .95, AMBER, .75 * eyes)
        c.new_path(); c.move_to(.24, -.26); c.curve_to(.34, -.50, .60, -.50, .76, -.26); c.curve_to(.62, -.10, .38, -.08, .24, -.26); c.close_path(); fillc(c, mix(mix(ink, AMBER, .35 + .65 * lit), rgb('FFE68A'), eyes)); c.set_source_rgb(*ink); c.set_line_width(lw * .6); c.stroke(); c.arc(.54 + .06 * look, -.29, .105, 0, 2 * math.pi); fillc(c, ink); c.arc(.575 + .06 * look, -.335, .04, 0, 2 * math.pi); fillc(c, (1, 1, 1))
        line(c, [(.22, -.50), (.62, -.62)], lw * .55, mix(P, A, .2))
    c.restore()
def wolf_tail(c, x, y, s, rot, coat, lit, k=1.0):
    A, D, P, ink = _tone(coat, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.new_path(); c.move_to(0, -.055); c.curve_to(-.12, -.13, -.30, -.15, -.47, -.05); c.curve_to(-.36, .07, -.14, .10, 0, .055); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, A, .026, ink); c.new_path(); c.move_to(-.30, -.10); c.curve_to(-.38, -.11, -.44, -.08, -.47, -.05); c.curve_to(-.42, .01, -.36, .035, -.29, .055); c.line_to(-.33, .0); c.line_to(-.27, -.03); c.close_path(); fillc(c, D); c.restore()
def wolf_sit(c, x, y, s, t=0, howl=0.0, face=1, coat='grey', lit=1.0, eyes=0.0, blink=None, mouth=None, up=None, tilt=0.0, ear=0.0, look=0.0, snowy=0.0, wag=0.0, big=1.0, seed=0):
    """Sitting, seen from the side. x,y: ground under the front paws; s: height to the top of the head. howl: 0..1, nose goes up and the mouth opens. snowy: snow that settled on it."""
    A, D, P, ink = _tone(coat, lit); lw = .026; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink); up = howl if up is None else up; mouth = howl * (.80 + .12 * math.sin(t * 17 + seed)) if mouth is None else mouth; blink = (1 if howl > .4 else 0) if blink is None else blink; br = .010 * math.sin(t * 2.3 + seed); c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    soft(c, -.12, .0, .52, .07, (.0, .0, .05), .55); wolf_tail(c, -.36, -.075, 1.0, -.10 + .30 * wag * math.sin(t * 9 + seed), coat, lit)
    nx, ny = lerp(.105, .06, up), lerp(-.80, -.80, up) + br           # where the head sits
    for dx, col in ((.135, mix(A, D, .55)),): line(c, [(dx, -.42), (dx + .02, -.05)], .125, ink); line(c, [(dx, -.42), (dx + .02, -.05)], .075, col); oval(c, dx + .050, -.030, .072, .036); fs(col, .8)
    c.new_path(); c.move_to(nx - .10, ny + .02); c.curve_to(nx - .20, ny + .14, -.27, -.48, -.37, -.26); c.curve_to(-.44, -.12, -.40, -.01, -.26, -.01); c.line_to(.10, -.01); c.curve_to(.17, -.12, .205, -.26, .222, -.40); c.curve_to(.25, -.52, .22, -.62, nx + .095, ny + .04); c.close_path(); fs(mix(A, D, .10))
    c.new_path(); c.move_to(-.02, -.42); c.curve_to(-.12, -.34, -.10, -.08, .04, -.03); c.line_to(-.24, -.02); c.curve_to(-.36, -.06, -.34, -.32, -.20, -.38); c.close_path(); fillc(c, mix(A, D, .28)); oval(c, .015, -.034, .105, .038); fs(P, .8)
    c.new_path(); c.arc(-.155, -.185, .155, math.pi * 1.12, math.pi * 2.18); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    line(c, [(.075, -.42), (.095, -.05)], .140, ink); line(c, [(.075, -.42), (.095, -.05)], .088, A); oval(c, .125, -.032, .080, .040); fs(P, .8); [line(c, [(.115 + .036 * i, -.040), (.118 + .036 * i, -.012)], lw * .55, ink) for i in (0, 1)]
    c.new_path(); c.move_to(nx - .02, ny + .10); c.curve_to(.06, -.62, .02, -.50, .055, -.40); _jag(c, [(.055, -.40), (.100, -.315), (.150, -.375), (.195, -.34), (.232, -.44)], .022); c.curve_to(.262, -.56, .22, -.66, nx + .10, ny + .08); c.close_path(); fs(P, .8)
    c.new_path(); c.move_to(nx - .115, ny + .02); _jag(c, [(nx - .115, ny + .02), (nx - .165, ny + .11), (nx - .165, ny + .20), (nx - .10, ny + .26), (nx - .02, ny + .235), (nx + .06, ny + .25)], .026); c.line_to(nx + .10, ny + .10); c.close_path(); fillc(c, mix(A, D, .16))
    if snowy > .02: c.set_source_rgb(*mix((.35, .42, .75), (1, 1, 1), .35 + .65 * lit)); sk = .055 * snowy; (c.new_path(), c.move_to(-.352, -.30), c.curve_to(-.275 - sk, -.47 - sk * .5, -.215 - sk, -.57 - sk, nx - .165, ny + .115 + br), c.curve_to(-.20, -.555, -.255, -.44, -.352, -.30), c.close_path(), fill_stroke(c, mix((.35, .42, .75), (1, 1, 1), .35 + .65 * lit), lw * .55, ink))
    wolf_side_head(c, nx, ny, .125, up, mouth, coat, lit, blink, ear, eyes, look, tilt, big)
    if snowy > .02 and up < .3: c.new_path(); c.move_to(nx - .10, ny - .095); c.curve_to(nx - .07, ny - .095 - .10 * snowy, nx + .04, ny - .11 - .08 * snowy, nx + .085, ny - .085); c.curve_to(nx + .03, ny - .07, nx - .05, ny - .075, nx - .10, ny - .095); c.close_path(); fs(mix((.35, .42, .75), (1, 1, 1), .35 + .65 * lit), .7)
    c.restore()
def wolf_trot(c, x, y, s, ph=0.0, face=1, coat='grey', lit=1.0, eyes=0.0, stride=.15, tail=0.0, head_up=0.0, look_back=0.0, big=1.0, blink=0.0):
    """Walking or trotting, seen from the side. x,y: ground under its middle; s: nose to tail root."""
    A, D, P, ink = _tone(coat, lit); lw = .024; bob = .014 * math.sin(ph * 2); c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); soft(c, 0, .01, .56, .055, (0, 0, .05), .5); c.translate(0, bob); wolf_tail(c, -.36, -.47, .86, -.42 - .3 * tail + .12 * math.sin(ph), coat, lit)
    def leg(hx, hy, p, far, bend):
        a = ph + p; fx, fy = hx + stride * math.cos(a), -bob - .02 - .065 * max(0, math.sin(a)); k = joint(hx, hy, fx, fy, .200, .190, bend); col = mix(A, D, .60 if far else .05); line(c, [(hx, hy), k, (fx, fy)], .098, ink); line(c, [(hx, hy), k, (fx, fy)], .058, col); oval(c, fx + .026, fy + .004, .056, .028); fill_stroke(c, mix(P, D, .35 if far else 0), lw * .8, ink)
    leg(.24, -.36, math.pi, True, 1); leg(-.29, -.38, 0, True, -1); leg(-.31, -.37, math.pi * 1.05, False, -1); leg(.27, -.36, .1, False, 1)
    c.new_path(); c.move_to(.36, -.62); _jag(c, [(.36, -.62), (.22, -.62), (.08, -.575), (-.10, -.56), (-.26, -.565)], .020); c.curve_to(-.40, -.55, -.45, -.42, -.40, -.32); c.curve_to(-.30, -.28, -.16, -.38, .02, -.30); _jag(c, [(.02, -.30), (.16, -.255), (.30, -.27)], -.020); c.curve_to(.42, -.32, .48, -.44, .46, -.56); c.close_path(); fill_stroke(c, A, lw, ink)
    c.new_path(); c.move_to(.44, -.42); c.curve_to(.38, -.30, .26, -.26, .14, -.275); c.curve_to(.02, -.32, -.10, -.35, -.18, -.335); c.curve_to(-.04, -.40, .18, -.36, .30, -.44); c.close_path(); fillc(c, P, .9); c.new_path(); c.move_to(-.34, -.55); c.curve_to(-.10, -.55, .16, -.60, .32, -.60); c.curve_to(.20, -.50, -.10, -.48, -.30, -.49); c.close_path(); fillc(c, D, .75)
    c.new_path(); c.arc(-.29, -.42, .115, -.9, 1.1); c.set_source_rgb(*ink); c.set_line_width(lw * .7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if look_back > .5: (c.save(), c.translate(.40, -.71), c.scale(-1, 1), wolf_side_head(c, 0, 0, .135, .02, 0, coat, lit, blink, 0, eyes, big_ears=big), c.restore())
    else: wolf_side_head(c, .44, -.68, .135, head_up, 0, coat, lit, blink, .15, eyes, big_ears=big)
    c.restore()
def wolf_face(c, x, y, r, look=(0, 0), mouth=0.0, ear=0.0, blink=0.0, tilt=0.0, coat='grey', lit=1.0, eyes=0.0, spark=0.0, brow=0.0, yawn=0.0, big=1.0, smile=0.0, wide=0.0, tongue=0.0, frown=0.0):
    """Face to face. ear: 0 up, 1 folded; yawn: 0..1; spark: stars in the eyes; brow: 1 worried, -1 stern."""
    A, D, P, ink = _tone(coat, lit); lw = .082; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink); m = max(mouth, yawn); blink = 1 if yawn > .35 else blink; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 1):
        c.save(); c.translate(k * lerp(.56, .78, ear), lerp(-.66, -.42, ear)); c.rotate(k * lerp(.16, .95, ear)); c.scale(big, big); c.new_path(); c.move_to(-.32, .28); c.curve_to(-.34, -.06, -.19, -.44, 0, -.62); c.curve_to(.19, -.44, .34, -.06, .32, .28); c.close_path(); fs(D); c.new_path(); c.move_to(-.17, .22); c.curve_to(-.18, -.04, -.10, -.26, 0, -.37); c.curve_to(.10, -.26, .18, -.04, .17, .22); c.close_path(); fillc(c, mix(P, rgb('E09A98'), .45 * lit)); c.restore()
    def skull():
        c.new_path(); c.move_to(0, -.84); c.curve_to(.40, -.86, .72, -.62, .82, -.24); _jag(c, [(.82, -.24), (.98, .06), (1.06, .30)], .05); _jag(c, [(1.06, .30), (.90, .50), (.76, .66), (.58, .82)], .07); c.curve_to(.36, .98, .18, 1.02, 0, 1.02); c.curve_to(-.18, 1.02, -.36, .98, -.58, .82); _jag(c, [(-.58, .82), (-.76, .66), (-.90, .50), (-1.06, .30)], .07); _jag(c, [(-1.06, .30), (-.98, .06), (-.82, -.24)], .05); c.curve_to(-.72, -.62, -.40, -.86, 0, -.84); c.close_path()
    skull(); fs(A); c.save(); skull(); c.clip(); c.new_path(); c.move_to(-.16, -.90); c.line_to(.16, -.90); c.line_to(.11, -.02); c.line_to(-.11, -.02); c.close_path(); fillc(c, D, .8)
    for k in (-1, 1):
        c.new_path(); c.move_to(k * .10, .10); c.curve_to(k * .20, -.04, k * .30, .10, k * .44, .14); c.curve_to(k * .64, .16, k * .80, .02, k * .90, .10); c.line_to(k * 1.2, .5); c.line_to(k * .6, 1.2); c.line_to(0, 1.2); c.line_to(0, .10); c.close_path(); fillc(c, P); oval(c, k * .36, -.43 - .05 * brow, .15, .075, k * (.30 - .5 * brow)); fillc(c, P)
    c.restore(); jy = .46 * m
    if m > .04:
        c.new_path(); c.move_to(-.30, .52); c.curve_to(-.34, .70 + jy * 1.3, -.20, .86 + jy * 1.5, 0, .86 + jy * 1.5); c.curve_to(.20, .86 + jy * 1.5, .34, .70 + jy * 1.3, .30, .52); c.close_path(); fs(P, .9); c.new_path(); c.move_to(-.22, .54); c.curve_to(-.24, .62 + jy * 1.2, -.13, .75 + jy * 1.3, 0, .75 + jy * 1.3); c.curve_to(.13, .75 + jy * 1.3, .24, .62 + jy * 1.2, .22, .54); c.close_path(); fs(mix((.03, .02, .06), rgb('5A1C2C'), .3 + .7 * lit), .5); oval(c, 0, .62 + jy * 1.05, .13, .07 + .10 * m); fillc(c, mix((.06, .03, .08), rgb('F08E98'), .3 + .7 * lit))
        for k in (-1, 1): poly(c, [(k * .19, .555), (k * .10, .555), (k * .145, .555 + .17 * m)]); fs((1, 1, .95) if lit > .5 else P, .35)
    for k in (-1, 1): c.new_path(); c.move_to(0, .28); c.curve_to(k * .20, .22, k * .36, .36, k * .33, .50); c.curve_to(k * .30, .64, k * .10, .66, 0, .56); c.close_path(); fillc(c, P)
    c.new_path(); c.move_to(-.19, .20); c.curve_to(-.12, .11, .12, .11, .19, .20); c.curve_to(.20, .32, .08, .42, 0, .43); c.curve_to(-.08, .42, -.20, .32, -.19, .20); c.close_path(); fs(mix((.02, .02, .05), rgb('23243C'), .5 + .5 * lit), .5); oval(c, -.06, .20, .07, .03); fillc(c, (1, 1, 1), .25 + .5 * lit)
    c.set_source_rgb(*ink); c.set_line_width(lw * .62); c.move_to(0, .43); c.line_to(0, .55); c.stroke()
    if m < .3: [(c.new_path(), c.move_to(0, .55), c.curve_to(k * .10, .64 + .05 * smile - .06 * frown, k * .24, .63 + .02 * smile - .02 * frown, k * .34, .52 - .07 * smile + .10 * frown), c.set_source_rgb(*ink), c.set_line_width(lw * .62), c.stroke()) for k in (-1, 1)]
    if tongue > .05: c.new_path(); c.move_to(-.02, .60); c.curve_to(.0, .60 + .30 * tongue, .20, .60 + .30 * tongue, .19, .57); c.close_path(); fs(rgb('F08E98'), .5)
    for k in (-1, 1):
        ex, ey = k * .385, -.16
        if eyes > .02: glow(c, ex, ey, .44, AMBER, .85 * eyes)
        if blink > .5: c.new_path(); c.arc(ex, ey - .05, .17, math.pi * .12, math.pi * .88); c.set_source_rgb(*ink); c.set_line_width(lw * .9); c.stroke(); continue
        h = 1 + .35 * wide; c.save(); c.translate(ex, ey); c.scale(k, 1); lid = lambda: (c.new_path(), c.move_to(-.21, .08), c.curve_to(-.14, -.15 * h, .08, -.20 * h, .22, -.07), c.curve_to(.17, .10 * h, -.06, .16 * h, -.21, .08), c.close_path()); lid(); c.set_source_rgb(*ink); c.set_line_width(lw * 1.6); c.stroke(); lid(); fillc(c, mix(mix(ink, AMBER, .40 + .60 * lit), rgb('FFE993'), eyes)); c.save(); lid(); c.clip(); px, py = .0 + k * look[0] * .075, -.02 + look[1] * .06; q = .088 + .035 * spark; c.arc(px, py, q, 0, 2 * math.pi); fillc(c, ink); c.arc(px + .035 * k, py - .04, .034 + .012 * spark, 0, 2 * math.pi); fillc(c, (1, 1, 1))
        if spark > .1: c.arc(px - .04 * k, py + .035, .022 * spark, 0, 2 * math.pi); fillc(c, (1, 1, 1))
        c.restore(); c.restore()
    c.restore()
def wolf_front(c, x, y, s, t=0, coat='grey', lit=1.0, snowy=0.0, seed=0, **face):
    """Sitting and facing us. x,y: ground; s: height to the top of the skull."""
    A, D, P, ink = _tone(coat, lit); lw = .026; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink); br = .008 * math.sin(t * 2.2 + seed); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); soft(c, 0, .0, .46, .07, (0, 0, .05), .55); wolf_tail(c, .22, -.05, .78, math.pi - .05, coat, lit)
    for k in (-1, 1): oval(c, k * .215, -.12, .135, .135); fs(mix(A, D, .3)); oval(c, k * .20, -.032, .098, .038); fs(P, .8)
    c.new_path(); c.move_to(-.17, -.66); c.curve_to(-.30, -.50, -.30, -.18, -.17, -.05); c.line_to(.17, -.05); c.curve_to(.30, -.18, .30, -.50, .17, -.66); c.close_path(); fs(A)
    for k in (-1, 1): line(c, [(k * .085, -.36), (k * .080, -.05)], .145, ink); line(c, [(k * .085, -.36), (k * .080, -.05)], .096, A); oval(c, k * .080, -.030, .082, .040); fs(P, .8); [line(c, [(k * .080 + d, -.040), (k * .080 + d, -.010)], lw * .5, ink) for d in (-.025, .025)]
    c.new_path(); c.move_to(-.20, -.62); c.curve_to(-.26, -.48, -.20, -.40, -.17, -.36); _jag(c, [(-.17, -.36), (-.10, -.27), (-.04, -.33), (0, -.23), (.04, -.33), (.10, -.27), (.17, -.36)], .018); c.curve_to(.20, -.40, .26, -.48, .20, -.62); c.close_path(); fs(P, .8); c.restore()
    wolf_face(c, x, y - s * (.765 - br), s * .238, coat=coat, lit=lit, **face)
    if snowy > .02: c.save(); c.translate(x, y - s * (.765 - br)); c.rotate(face.get('tilt', 0)); q = s * .238; c.new_path(); c.move_to(-q * .60, -q * .62); c.curve_to(-q * .44, -q * (.80 + .52 * snowy), q * .44, -q * (.80 + .52 * snowy), q * .60, -q * .62); c.curve_to(q * .30, -q * .72, -q * .30, -q * .72, -q * .60, -q * .62); c.close_path(); fill_stroke(c, mix((.40, .48, .80), (1, 1, 1), .35 + .65 * lit), q * .07, ink); c.restore()
def wolf_top(c, x, y, s, rot=0.0, coat='grey', lit=1.0, t=0):
    """From straight above, nose towards rot. s: length."""
    A, D, P, ink = _tone(coat, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); soft(c, -.05, .06, .56, .30, (0, 0, .05), .45); lw = .030; f = lambda col, k=1: fill_stroke(c, col, lw * k, ink); c.save(); c.translate(-.40, 0); c.rotate(.35 * math.sin(t * 2)); oval(c, -.16, 0, .19, .070); f(A); oval(c, -.28, 0, .07, .050); fillc(c, D); c.restore(); oval(c, -.12, 0, .33, .175); f(A); oval(c, -.14, 0, .25, .075); fillc(c, D, .8); oval(c, .20, 0, .165, .145); f(A); [(poly(c, [(.12, k * .07), (.04, k * .165), (.19, k * .135)]), f(D, .8)) for k in (-1, 1)]; oval(c, .37, 0, .10, .060); f(P, .9); oval(c, .455, 0, .030, .030); fillc(c, ink); c.restore()

def awoo(c, x, y, size, u, dur, n=5, rot=0.0, col=PAPER, amp=1.0, flip=1, a=1.0, word=None):
    """A howl you can see: letters that swell and rise along a wave."""
    w = word or ('A' + 'W' + 'O' * n); k = clamp(u / .14); fade = 1 - ease(ramp(u, dur - .25, dur)); xx = 0.0
    if u <= 0 or fade <= .01: return
    if a * fade < .995: c.push_group()
    c.save(); c.translate(x, y); c.rotate(rot); W_ = [tw(ch, size) * .96 for ch in w]; tot = sum(W_); xx = 0 if flip > 0 else -tot
    for i, ch in enumerate(w):
        q = out_back((u - .045 * i) / .16, 2.0); zz = (1 + .42 * i / len(w)) if flip > 0 else (1 + .42 * (len(w) - i) / len(w)); dy = -amp * size * .22 * math.sin(i * .9 - u * 11) - amp * size * .10 * (i if flip > 0 else len(w) - i)
        if q > .02: c.save(); c.translate(xx + W_[i] / 2, dy); c.scale(max(.02, q) * zz, max(.02, q) * zz); text(c, ch, 0, size * .34, size, col, stroke=size * .13); c.restore()
        xx += W_[i] * (zz * .98)
    c.restore()
    if a * fade < .995: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(clamp(a * fade))

# ---------- the clearing: once in the dark, once by the light of his face ----------
SKY8 = {
 'dark': dict(sky=['06061E', '10113C', '272768', '43398A'], far='201F58', mid='17174A', near='0D0D32', sn=('3F4690', '20225C'), rim=.0, star=1.0),
 'lit':  dict(sky=['080A28', '16205A', '30488E', '5470B4'], far='2F447F', mid='21326B', near='111A44', sn=('C9DDFF', '5D7DC6'), rim=1.0, star=.8),
 'dawn': dict(sky=['3B3B8C', 'C25A93', 'FF9A68', 'FFE0A0'], far='B0648A', mid='7A4478', near='3E2A5C', sn=('FFE7D2', 'C39ACB'), rim=.6, star=0.0)}
_clr = {}
def tree8(c, x, y, s, col, snow_=None, seed=0):
    pine(c, x, y, s, col, seed)
    if snow_:
        R = random.Random(seed + 7); c.set_source_rgba(*snow_, .85); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(s * .014)
        for i in range(1, 7): w = s * (.030 + .165 * (i / 7) ** .9) * R.uniform(.7, 1); yy = y - s + s * .86 * i / 7; c.move_to(x - w, yy); c.curve_to(x - w * .4, yy - s * .022, x - w * .2, yy - s * .05, x - s * .01, yy - s * .09); c.stroke()
def clearing(kind='dark', w=1400, h=2300, hz=1010, seed=21, sky=True):
    """A round clearing with forest behind it. Same trees in every light, so the two can be faded into each other. Draw at x = -160."""
    key = (kind, w, h, hz, sky)
    if key in _clr: return _clr[key]
    P = SKY8[kind]; s, c = surface(w, h, not sky); R = random.Random(seed); n = len(P['sky'])
    if sky: vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz + 30, w, h)
    Q = random.Random(4)
    if P['star'] and sky:
        c.save(); c.translate(w * .46, 330); c.rotate(-.52)         # the Milky Way
        for _ in range(46): soft(c, Q.uniform(-900, 900), Q.gauss(0, 58), Q.uniform(90, 230), Q.uniform(34, 84), (('8F7BE8', 'E48BD0', '7FB4FF')[Q.randrange(3)]), .10 * P['star'])
        for _ in range(520): c.arc(Q.uniform(-950, 950), Q.gauss(0, 74), Q.uniform(.7, 1.9), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, Q.uniform(.25, .9) * P['star']); c.fill()
        c.restore()
        for _ in range(260): c.arc(Q.uniform(0, w), Q.uniform(0, hz - 90), Q.uniform(.9, 2.8), 0, 2 * math.pi); c.set_source_rgba(1, 1, .96, Q.uniform(.25, 1) * P['star']); c.fill()
        for _ in range(16): x, y, r = Q.uniform(0, w), Q.uniform(40, hz - 260), Q.uniform(7, 13); glow(c, x, y, r * 2.4, (.85, .90, 1), .5); line(c, [(x - r, y), (x + r, y)], 2, (1, 1, 1), .9); line(c, [(x, y - r), (x, y + r)], 2, (1, 1, 1), .9)
    sn = rgb(P['sn'][0]) if P['rim'] else None
    for i in range(58): x = i * w / 56 + R.uniform(-12, 12); tree8(c, x, hz + 18, R.uniform(120, 230), mix(rgb(P['far']), rgb(P['sky'][-1]), R.uniform(0, .20)), None, i)
    for i in range(30): x = R.uniform(-20, w + 20); d = abs(x - w / 2) / (w / 2); tree8(c, x, hz + 34 + 34 * d, R.uniform(230, 360) * (.62 + .62 * d), mix(rgb(P['mid']), rgb(P['far']), R.uniform(0, .4)), sn if P['rim'] else None, 60 + i)
    g = cairo.LinearGradient(0, hz, 0, h); g.add_color_stop_rgb(0, *rgb(P['sn'][0])); g.add_color_stop_rgb(1, *rgb(P['sn'][1])); c.set_source(g); c.new_path(); c.move_to(-10, h + 10)
    for x in range(-10, w + 31, 20): c.line_to(x, hz + 22 + 11 * math.sin(x / 150) + 6 * math.sin(x / 61))
    c.line_to(w + 20, h + 10); c.close_path(); c.fill()
    for i in range(30): v = R.random(); y = hz + 60 + (h - hz) * v; L_ = R.uniform(160, 420) * (.6 + v); x = R.uniform(-100, w); c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - 16 - 12 * v, x + L_ * .7, y - 12, x + L_, y + 6); c.set_source_rgba(1, 1, 1, .05 + .10 * P['rim']); c.set_line_width(5 + 13 * v); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for _ in range(150): v = R.random(); c.arc(R.uniform(0, w), hz + 50 + (h - hz) * v, R.uniform(1, 2.4 + 2 * v), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, R.uniform(.15, .55) * (.45 + .55 * P['rim'])); c.fill()
    for sd in (0, 1):
        for i in range(3): x = R.uniform(-90, 90) if sd == 0 else R.uniform(w - 90, w + 90); tree8(c, x, hz + 150 + 120 * i, R.uniform(760, 980), mix(rgb(P['near']), rgb(P['mid']), .30 - .10 * i), mix(sn, rgb(P['mid']), .35) if P['rim'] else None, 200 + sd * 10 + i)
    _clr[key] = s; return s
def scene8(c, k=0.0, x=-160, y=-150):
    """The clearing with his light on it: k 0 = dark, 1 = he is at the window."""
    blit(c, clearing('dark'), x, y)
    if k > .004: blit(c, clearing('lit'), x, y, min(1, k))

# ---------- the cabin ----------
WOODY, WOODY_D = rgb('7A4B40'), rgb('4C2D33')
def aframe(c, x, y, s, t=0, k=0.0, him=None, warm=0.0, dawn=0.0, smoke_=1.0, door=0.0, curtain_=0.0):
    """A-frame cabin from the front. x,y: middle of its foot; s: height. k: his light; him(c, wx, wy, r) draws inside the round window; warm: lamp on inside. Returns the window (x, y, r)."""
    L_ = clamp(.20 + .22 * dawn * 2 + .16 * k); q = lambda v: mix((.035, .03, .12), rgb(v) if isinstance(v, str) else v, clamp(L_ + .55 * dawn)); ink = mix((.02, .02, .07), INK, clamp(k + dawn)); c.save(); c.translate(x, y); c.scale(s, s); lw = .016; c.set_line_join(cairo.LINE_JOIN_ROUND); sn = mix(mix(rgb('4A52A0'), rgb('E3EEFF'), k), rgb('FFF1E4'), dawn)
    if smoke_ > .02:
        for i in range(6): v = (t * .16 + i / 6) % 1; puff(c, .215 + .05 * math.sin(v * 7 + i) + .10 * v, -.93 - .34 * v, .018 + .045 * v, mix((.55, .58, .82), (1, .92, .9), dawn), .30 * (1 - v) * smoke_)
    rr(c, .190, -.90, .050, .30, .01); fill_stroke(c, q('8A8FB0'), lw * .8, ink); rr(c, .175, -.925, .080, .035, .01); fill_stroke(c, q('A9AECB'), lw * .7, ink)
    poly(c, [(0, -1.0), (.60, 0), (-.60, 0)]); fill_stroke(c, q(WOODY), lw, ink); c.save(); poly(c, [(0, -1.0), (.60, 0), (-.60, 0)]); c.clip(); [line(c, [(i * .072, -1.0), (i * .072, 0)], .006, ink, .6) for i in range(-9, 10)]; lgrad(c, 0, -1, 0, 0, ((0, (0, 0, .05), .30), (1, (0, 0, .05), 0))); c.paint(); c.restore()
    # ground floor: door and two small windows
    rr(c, -.105, -.335, .21, .335, .02); fill_stroke(c, q('B8503C'), lw, ink)
    if door > .02: rr(c, -.090, -.32, .18, .32, .01); fillc(c, mix(rgb('FFC566'), rgb('2B1530'), .15), door); poly(c, [(-.105, -.335), (-.105 - .10 * door, -.35), (-.105 - .10 * door, .015), (-.105, 0)]); fill_stroke(c, q('B8503C'), lw, ink)
    else: [line(c, [(v, -.32), (v, -.01)], .006, ink, .6) for v in (-.05, 0, .05)]; c.arc(.072, -.16, .013, 0, 2 * math.pi); fill_stroke(c, q(SUN), lw * .5, ink)
    for k_ in (-1, 1): rr(c, k_ * .265 - .068, -.285, .136, .136, .012); fill_stroke(c, mix(q('20235A'), rgb('FFB84D'), warm), lw, ink); line(c, [(k_ * .265, -.28), (k_ * .265, -.155)], .010, ink); line(c, [(k_ * .265 - .06, -.217), (k_ * .265 + .06, -.217)], .010, ink); rr(c, k_ * .265 - .080, -.147, .160, .022, .008); fill_stroke(c, sn, lw * .6, ink)
    # roof boards with snow
    for k_ in (-1, 1):
        P = [(0, -1.10), (k_ * .70, .035), (k_ * .60, .035), (0, -.945)]; poly(c, P); fill_stroke(c, q(WOODY_D), lw, ink); c.new_path(); c.move_to(k_ * -.012, -1.135); c.line_to(k_ * .725, .02)
        for j in range(9): u = 1 - (j + 1) / 9; u0 = 1 - j / 9; ax, ay = k_ * lerp(.005, .665, u), lerp(-1.045, .02, u); bx, by = k_ * lerp(.005, .665, u0), lerp(-1.045, .02, u0); d = .018 + .014 * ((j * 7) % 3); c.curve_to(bx - k_ * .01, by + d - .02, (ax + bx) / 2 + k_ * .012 , (ay + by) / 2 + d, ax, ay)
        c.close_path(); fill_stroke(c, sn, lw, ink)
    # the round window
    wx, wy, r = 0, -.560, .128; c.arc(wx, wy, r + .022, 0, 2 * math.pi); fill_stroke(c, q('E8C9A0'), lw, ink); c.arc(wx, wy, r, 0, 2 * math.pi); fillc(c, mix(mix((.03, .03, .10), rgb('FFB84D'), .75 * warm), rgb('FFDFA8'), .35 * dawn))
    c.restore(); WX, WY, R_ = x + wx * s, y + wy * s, r * s
    c.save(); c.arc(WX, WY, R_, 0, 2 * math.pi); c.clip()
    if him: him(c, WX, WY, R_)
    if curtain_ > .02:
        for k_ in (-1, 1): a = lerp(R_ * 1.1, 0, curtain_); c.new_path(); c.move_to(WX + k_ * R_ * 1.2, WY - R_ * 1.2); c.line_to(WX + k_ * a, WY - R_ * 1.2); c.curve_to(WX + k_ * a, WY, WX + k_ * a, WY + R_ * .4, WX + k_ * a, WY + R_ * 1.2); c.line_to(WX + k_ * R_ * 1.2, WY + R_ * 1.2); c.close_path(); fillc(c, q('C9463C')); [line(c, [(WX + k_ * lerp(a, R_ * 1.1, v), WY - R_), (WX + k_ * lerp(a, R_ * 1.1, v), WY + R_)], s * .005, ink, .5) for v in (.3, .6)]
    c.restore(); c.arc(WX, WY, R_, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(s * lw * 1.1); c.stroke(); return WX, WY, R_
def moonface(c, x, y, r, k=1.0, **face):
    """His head, as bright as a full moon."""
    face.setdefault('halo', False); glow(c, x, y, r * 2.7, rgb('DDE6FF'), .55 * k, .30); head(c, x, y, r, **face); c.arc(x, y, r, 0, 2 * math.pi)
    if SUNNY[0] < .5: c.save(); c.clip(); soft(c, x - r * .25, y + r * .10, r * 1.1, r * 1.0, (1, 1, 1), .20 * k); c.restore()
    else: c.new_path()
def plain_moon(c, x, y, r, a=1.0):
    """What a night camera makes of his head: no face, no cap, just a full moon."""
    if a <= .01: return
    c.save(); c.translate(x, y); c.scale(r, r); c.new_path(); c.move_to(-1.12, -.30); c.curve_to(-1.18, -1.50, 1.18, -1.50, 1.12, -.40); c.line_to(1.75, -.36); c.line_to(1.6, -.14); c.line_to(.4, -.24); c.close_path(); fillc(c, (.05, .04, .14), .86 * a); c.restore()
    glow(c, x, y, r * 2.5, (.90, .94, 1), .75 * a, .34); c.arc(x, y, r * 1.03, 0, 2 * math.pi); fillc(c, 'F7F9FF', a)
    for dx, dy, q in ((-.36, -.30, .24), (.40, -.06, .19), (-.10, .38, .17), (.12, -.62, .13), (-.70, .16, .12), (.58, .46, .13), (.02, -.06, .08)): c.arc(x + dx * r, y + dy * r, q * r, 0, 2 * math.pi); fillc(c, 'CBD3EE', a); c.arc(x + dx * r, y + dy * r, q * r * .82, .2, 2.7); c.set_source_rgba(1, 1, 1, .7 * a); c.set_line_width(q * r * .2); c.stroke()
def grey_film(c, a=1.0):
    """Night vision: takes the colour out of everything drawn so far (inside the clip)."""
    if a > .01: c.save(); c.set_operator(cairo.OPERATOR_HSL_SATURATION); c.set_source_rgba(.5, .5, .5, a); c.paint(); c.set_operator(cairo.OPERATOR_OVER); c.set_source_rgba(.55, .78, .80, .10 * a); c.paint(); c.restore()
def beams(c, x, y, r, k, t=0, y1=H, n=5, col=rgb('CFE0FF'), spread=.62):
    """Moonlight falling out of the window."""
    if k <= .01: return
    glow(c, x, y, r * 6.5, col, .34 * k, .12)
    for i in range(n): a = math.pi / 2 + (i - (n - 1) / 2) * spread / n * 1.7 + .02 * math.sin(t * 1.3 + i); L_ = 1500; w = .075; lgrad(c, x, y, x + math.cos(a) * L_, y + math.sin(a) * L_, ((0, col, .26 * k), (.55, col, .10 * k), (1, col, 0))); poly(c, [(x + math.cos(a - 1.5) * r * .4, y), (x + math.cos(a + 1.5) * r * .4, y), (x + math.cos(a + w) * L_, y + math.sin(a + w) * L_), (x + math.cos(a - w) * L_, y + math.sin(a - w) * L_)]); c.fill()
def cast(c, x, y, s, lx, k):
    """The long shadow of a wolf, away from the light at lx."""
    if k > .01: d = (x - lx) * .0011; soft(c, x + d * s * .55, y + s * .17, s * .30, s * .24, (.05, .08, .28), .50 * k, d * .9)

# ---------- the loft ----------
def quilt8(c, x, y, w, h, k=1.0):
    COL = [rgb(q) for q in ('D9503F', 'F3B34C', '3E8E86', 'F3E4C8', '5C5AA8')]; c.save(); rr(c, x, y, w, h, 40); c.clip(); n = max(3, int(w / 120)); q = w / n
    for j in range(int(h / q) + 1):
        for i in range(n):
            a = COL[(i * 2 + j * 3) % 5]; b = COL[(i + j * 2 + 1) % 5]; c.rectangle(x + i * q, y + j * q, q + 1, q + 1); fillc(c, mix((.05, .03, .12), a, k)); poly(c, [(x + i * q + q / 2, y + j * q + q * .14), (x + i * q + q * .86, y + j * q + q / 2), (x + i * q + q / 2, y + j * q + q * .86), (x + i * q + q * .14, y + j * q + q / 2)]); fillc(c, mix((.05, .03, .12), b, k))
    c.restore(); rr(c, x, y, w, h, 40); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
LWX, LWY, LWR = 540, 590, 252      # the round window from inside
def loft(c, t, lamp=1.0, open_=1.0, out=None, k=0.0, cold=0.0, dawn=0.0):
    """Under the roof, looking at the round window. lamp: the lantern on the hook; open_: curtains apart; out(c) draws what is outside; k: his own light on the glass."""
    W1, W2 = rgb('8A4A38'), rgb('43203A'); f = clamp(.24 + .76 * lamp + .5 * dawn); g = cairo.RadialGradient(860, 640, 60, 700, 800, 1200); g.add_color_stop_rgb(0, *mix((.09, .07, .22), W1, f)); g.add_color_stop_rgb(1, *mix((.05, .04, .16), W2, f)); c.set_source(g); c.paint()
    for i in range(-9, 10): line(c, [(CX + i * 92, -60), (CX + i * 92, H + 60)], 7, INK, .40)
    R = random.Random(6)
    for _ in range(26): xx, yy = CX + R.randrange(-7, 7) * 92 + 46, R.uniform(0, 1500); oval(c, xx + R.uniform(-14, 14), yy, 8, 13); c.set_source_rgba(*INK, .30); c.fill()
    for sd in (-1, 1): poly(c, [(CX + sd * 330, -60), (CX + sd * 830, 1010), (CX + sd * 1100, 1010), (CX + sd * 1100, -60)]); fill_stroke(c, mix((.05, .04, .16), rgb('5E2F33'), f), 20); [line(c, [(CX + sd * (330 + 90 * j), -60), (CX + sd * (830 + 90 * j), 1010)], 8, INK, .40) for j in range(1, 5)]; line(c, [(CX + sd * 330, -60), (CX + sd * 850, 1050)], 74, INK); line(c, [(CX + sd * 330, -60), (CX + sd * 850, 1050)], 44, mix((.07, .05, .18), rgb('A9683F'), f))
    x, y, r = LWX, LWY, LWR; c.arc(x, y, r + 46, 0, 2 * math.pi); fill_stroke(c, mix((.08, .06, .2), rgb('C98B52'), f), 20); c.arc(x, y, r, 0, 2 * math.pi); c.save(); c.clip(); c.set_source_rgb(.03, .03, .12); c.paint(); (out or (lambda c: blit(c, clearing('dark'), -160, -330)))(c)
    c.arc(x, y, r, 0, 2 * math.pi); lgrad(c, x - r, y - r, x + r, y + r, ((0, (1, 1, 1), .16), (.35, (1, 1, 1), .02), (.55, (1, 1, 1), .10), (.75, (1, 1, 1), 0))); c.fill(); c.restore(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke()
    if k > .01: glow(c, x, y, 620, rgb('CFE0FF'), .30 * k)
    for sd in (-1, 1):          # curtains on a rod
        a = lerp(6, r + 8, open_); wv = 9 * math.sin(t * 2 + sd); c.new_path(); c.move_to(x + sd * (r + 132), y - r - 66); c.line_to(x + sd * a, y - r - 66); c.curve_to(x + sd * (a + wv), y - 60, x + sd * (a - wv + 24 * open_), y + 120, x + sd * (a + 14 * open_), y + r + 86); c.line_to(x + sd * (r + 128), y + r + 86); c.close_path(); fill_stroke(c, mix((.08, .04, .14), rgb('E2A33B'), f), 18)
        for v in (.25, .5, .75): xx = x + sd * lerp(a, r + 130, v); line(c, [(xx, y - r - 50), (xx + sd * 5, y + r + 72)], 8, INK, .35)
    line(c, [(x - r - 170, y - r - 74), (x + r + 170, y - r - 74)], 40, INK); line(c, [(x - r - 170, y - r - 74), (x + r + 170, y - r - 74)], 18, mix((.1, .08, .2), rgb('D9A066'), f)); [(c.arc(x + sd * (r + 180), y - r - 74, 26, 0, 2 * math.pi), fill_stroke(c, mix((.1, .08, .2), SUN, f), 14)) for sd in (-1, 1)]
    c.rectangle(-60, 1330, W + 120, H); c.set_source_rgb(*mix((.04, .03, .12), rgb('54272F'), f)); c.fill(); line(c, [(-60, 1330), (W + 60, 1330)], 18, INK); [line(c, [(-60, 1330 + 90 * i + 14 * i * i), (W + 60, 1330 + 90 * i + 14 * i * i)], 7, INK, .4) for i in range(1, 6)]
    if dawn > .01: wash(c, (1, .70, .40), .16 * dawn)
def lamp8(c, x, y, s, t, lit=1.0):
    """The lantern on its hook."""
    sw = .05 * math.sin(t * 1.6); line(c, [(x, y - s * 1.5), (x, y - s * .72)], 10, INK); c.save(); c.translate(x, y - s * .72); c.rotate(sw); c.translate(-x, -(y - s * .72))
    if lit > .02: glow(c, x, y, s * 4.6, rgb('FFB347'), .55 * lit * (.92 + .08 * noise(t * 2)))
    lantern(c, x, y, s, lit); c.restore()

# ---------- the outhouse ----------
def crescent(c, x, y, r, rot=-.35):
    """The path of a moon-shaped hole."""
    c.save(); c.translate(x, y); c.rotate(rot); c.new_path(); c.arc(0, 0, r, math.pi * .32, math.pi * 1.68); c.arc_negative(r * .62, 0, r * .885, math.pi * 1.44, math.pi * .56); c.close_path(); c.restore()
def outhouse(c, x, y, s, t=0, k=0.0, him=None, dawn=0.0, open_=0.0, inside=None, lean=0.0):
    """x,y: middle of its foot; s: height. k: how much his light comes out of the moon hole; him(c, hx, hy, r) draws behind the hole. Returns the hole (x, y, r)."""
    f = clamp(.20 + .20 * k + .72 * dawn); q = lambda v: mix((.04, .035, .13), rgb(v) if isinstance(v, str) else v, f); ink = mix((.02, .02, .07), INK, clamp(k + dawn)); sn = mix(mix(rgb('4A52A0'), rgb('E3EEFF'), k), rgb('FFF1E4'), dawn); c.save(); c.translate(x, y); c.rotate(lean); c.scale(s, s); lw = .020; c.set_line_join(cairo.LINE_JOIN_ROUND)
    soft(c, 0, .0, .42, .05, (0, 0, .05), .6); poly(c, [(-.27, -.80), (.27, -.86), (.27, 0), (-.27, 0)]); fill_stroke(c, q('8C5A44'), lw, ink); [line(c, [(v, -.80 - (v + .27) * .11), (v, -.01)], .008, ink, .6) for v in (-.21, .21)]
    rr(c, -.165, -.725, .33, .705, .015); fill_stroke(c, q('5B3530'), lw, ink)
    if inside: c.save(); rr(c, -.155, -.715, .31, .69, .01); c.clip(); c.scale(1 / s, 1 / s); inside(c); c.restore()
    hx, hy, r = -.004, -.555, .088
    if open_ < .98:         # the door, hinged on the left
        wd = .33 * math.cos(open_ * 1.35); sk = .05 * math.sin(open_ * 1.35); c.save(); poly(c, [(-.165, -.725), (-.165 + wd, -.725 - sk), (-.165 + wd, -.02 + sk), (-.165, -.02)]); fill_stroke(c, q('A8694A'), lw, ink); [line(c, [(-.165 + wd * v, -.71 - sk * v), (-.165 + wd * v, -.03 + sk * v)], .008, ink, .6) for v in (.25, .5, .75)]; [line(c, [(-.150, yy), (-.180 + wd, yy)], .034, ink) or line(c, [(-.150, yy), (-.180 + wd, yy)], .018, q('8A5038')) for yy in (-.66, -.12)]; c.restore()
        c.arc(-.165 + wd * .88, -.36, .017, 0, 2 * math.pi); fill_stroke(c, q(SUN), lw * .5, ink)
        if open_ < .1:
            crescent(c, hx, hy, r); fillc(c, (.02, .02, .06))
            if him: c.save(); c.scale(1, 1); crescent(c, hx, hy, r); c.clip(); c.scale(1 / s, 1 / s); him(c, hx * s, hy * s, r * s); c.restore()
            crescent(c, hx, hy, r); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    poly(c, [(-.35, -.835), (.35, -.925), (.35, -.875), (-.35, -.775)]); fill_stroke(c, q('4A2C30'), lw, ink); c.new_path(); c.move_to(-.37, -.825); c.curve_to(-.38, -.92, -.30, -.955, -.18, -.955); c.curve_to(-.02, -1.0, .16, -1.02, .28, -1.0); c.curve_to(.38, -.99, .39, -.94, .365, -.905); c.curve_to(.28, -.885, .22, -.86, .12, -.875); c.curve_to(.0, -.84, -.12, -.85, -.20, -.825); c.curve_to(-.28, -.80, -.33, -.80, -.37, -.825); c.close_path(); fill_stroke(c, sn, lw, ink)
    c.new_path(); c.move_to(-.44, .03); c.curve_to(-.36, -.06, -.26, -.07, -.17, -.02); c.line_to(.17, -.02); c.curve_to(.27, -.07, .37, -.05, .44, .03); c.close_path(); fillc(c, sn); c.restore(); return x + hx * s, y + hy * s, r * s
def inside_out(c, t, lit=.35, hole=None, k=0.0, homely=0.0, dawn=0.0, hx=540, hy=590, r=150):
    """Inside the outhouse, looking at the door. hole(c): what is seen through the moon; homely: he has moved in."""
    f = clamp(lit + .5 * dawn); g = cairo.RadialGradient(hx, hy, 40, hx, hy + 200, 1300); g.add_color_stop_rgb(0, *mix((.10, .09, .26), rgb('A8694A'), f)); g.add_color_stop_rgb(1, *mix((.04, .035, .13), rgb('4A2A30'), f)); c.set_source(g); c.paint(); W3 = rgb('8C5A44')
    for x0 in (-60, 980): c.rectangle(x0, -60, 160, H + 120); c.set_source_rgb(*mix((.05, .04, .15), W3, f * .8)); c.fill()
    for i in range(1, 7): line(c, [(100 + i * 126, -60), (100 + i * 126, H + 60)], 9, INK, .55)
    for i in (-1, 0, 1, 2): line(c, [(20 + i * 6, -60), (20 + i * 6, -60)], 1, INK)
    line(c, [(100, -60), (100, H + 60)], 26, INK); line(c, [(980, -60), (980, H + 60)], 26, INK)
    for yy in (300, 1330): rr(c, 118, yy, 844, 96, 10); fill_stroke(c, mix((.06, .05, .17), rgb('8A5038'), f), 18); [(c.arc(xx, yy + 48, 10, 0, 2 * math.pi), fillc(c, INK, .8)) for xx in (170, 540, 910)]
    c.arc(900, 900, 24, 0, 2 * math.pi); fill_stroke(c, mix((.1, .1, .2), SUN, f), 12); rr(c, 820, 940, 150, 34, 10); fill_stroke(c, mix((.1, .1, .2), rgb('A9AECB'), f), 12)      # knob and bolt
    crescent(c, hx, hy, r); c.save(); c.clip(); c.set_source_rgb(.04, .05, .18); c.paint()
    if hole: hole(c)
    c.restore(); crescent(c, hx, hy, r); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke()
    if k > .01: glow(c, hx, hy, 520, rgb('BFD2FF'), .34 * k)
def paper_roll(c, x, y, s, rot=0.0, tail=0.0, t=0):
    """Toilet paper, sometimes with a long flying end."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if tail > .02:
        P = [(-.34 - .42 * i * tail, -.05 + .10 * i * tail + .13 * math.sin(t * 8 - i * .9) * min(1, i / 3)) for i in range(9)]; top = [(a, b - .17) for a, b in P]; bot = [(a, b + .17) for a, b in P]; poly(c, top + bot[::-1]); fill_stroke(c, PAPER, .07); [line(c, [top[i], bot[i]], .03, rgb('B9B4CC')) for i in range(1, 8)]
    rr(c, -.42, -.36, .84, .72, .12); fill_stroke(c, PAPER, .08); oval(c, .38, 0, .15, .36); fill_stroke(c, PAPER, .08); oval(c, .39, 0, .06, .14); fill_stroke(c, rgb('B98A5E'), .06); c.restore()

# ---------- pictures ----------
def painting(c, x, y, w, h, t=0, k=1.0):
    """The picture everybody knows: one wolf, one hill, one huge moon."""
    rr(c, x - w / 2 - 44, y - h / 2 - 44, w + 88, h + 88, 26); fill_stroke(c, rgb('D9A441'), 20); rr(c, x - w / 2 - 20, y - h / 2 - 20, w + 40, h + 40, 14); fill_stroke(c, rgb('A8742B'), 12); c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip(); c.translate(x - w / 2, y - h / 2)
    lgrad(c, 0, 0, 0, h, ((0, '141B52', 1), (.6, '3B4BA0', 1), (1, '7D86D6', 1))); c.paint(); R = random.Random(3); [(c.arc(R.uniform(0, w), R.uniform(0, h * .6), R.uniform(1.5, 3.5), 0, 2 * math.pi), fillc(c, (1, 1, 1), R.uniform(.4, .9))) for _ in range(50)]
    mx, my, mr = w * .56, h * .42, w * .29; glow(c, mx, my, mr * 1.9, rgb('F5F0D0'), .55); c.arc(mx, my, mr, 0, 2 * math.pi); fillc(c, 'F7F3DC'); [(c.arc(mx + a * mr, my + b * mr, q * mr, 0, 2 * math.pi), fillc(c, 'DDD6B8')) for a, b, q in ((-.35, -.25, .20), (.30, .20, .26), (.25, -.48, .12), (-.28, .42, .14))]
    [pine(c, i * w / 9, h * 1.0, h * (.24 + .10 * ((i * 5) % 3)), rgb('10153F'), i) for i in range(10)]; c.new_path(); c.move_to(-10, h * .86); c.curve_to(w * .25, h * .66, w * .5, h * .70, w * .72, h * .80); c.curve_to(w * .85, h * .88, w, h * .90, w + 10, h * .90); c.line_to(w + 10, h + 10); c.line_to(-10, h + 10); c.close_path(); fillc(c, '0B0F33'); wolf_sit(c, w * .44, h * .735, h * .36, t, 1.0, 1, 'dark', .0, mouth=.75); c.restore(); c.rectangle(x - w / 2, y - h / 2, w, h); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
def rubber(c, s, x, y, size, u, col=rgb('F0283C'), rot=-.13):
    """A rubber stamp that slams down."""
    if u <= 0: return
    z = 1 + 1.9 * (1 - ease(ramp(u, 0, .12))); w = tw(s, size) + size * .7; c.push_group(); c.save(); c.translate(x, y); c.rotate(rot); c.scale(z, z); rr(c, -w / 2, -size * .66, w, size * 1.32, size * .18); c.set_source_rgb(*INK); c.set_line_width(size * .26); c.stroke_preserve(); c.set_source_rgb(*col); c.set_line_width(size * .13); c.stroke(); text(c, s, 0, size * .355, size, col, stroke=size * .075); c.restore(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(clamp(u / .05))
def elk(c, x, y, s, col='9A6B4E'):
    """A small elk for a thought bubble, facing right."""
    q = rgb(col); d = mix(q, INK, .45); c.save(); c.translate(x, y); c.scale(s, s); [line(c, [(a, -.05), (a + b, .42)], w, k) for a, b in ((-.26, -.02), (-.14, .02), (.16, -.02), (.26, .03)) for w, k in ((.12, INK), (.06, d))]; oval(c, 0, -.10, .40, .22); fill_stroke(c, q, .045); line(c, [(.30, -.16), (.42, -.44)], .24, INK); line(c, [(.30, -.16), (.42, -.44)], .16, d); oval(c, .52, -.52, .18, .10, .25); fill_stroke(c, q, .04); c.arc(.50, -.55, .022, 0, 2 * math.pi); fillc(c, INK); c.arc(-.40, -.16, .06, 0, 2 * math.pi); fill_stroke(c, PAPER, .03)
    for w, k in ((.07, INK), (.035, rgb('E9D3A8'))): [line(c, P, w, k) for P in ([(.42, -.60), (.26, -.84), (.34, -1.06)], [(.31, -.78), (.12, -.92)], [(.29, -.92), (.16, -1.06)], [(.48, -.60), (.56, -.86), (.74, -1.02)], [(.55, -.80), (.74, -.80)])]
    c.restore()
def trailcam(c, x, y, s, screen, info=('10:26 PM', '14 F'), rot=0.0, on=1.0):
    """A trail camera with its lid open: the little screen on top, camouflage below. screen(c, w, h) draws the photo."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = 18; R = random.Random(8); body = lambda: rr(c, -400, -470, 800, 1040, 70); body(); fill_stroke(c, rgb('5E6B45'), lw); c.save(); body(); c.clip()
    for _ in range(46): oval(c, R.uniform(-420, 420), R.uniform(-480, 580), R.uniform(40, 120), R.uniform(22, 60), R.uniform(0, 3)); fillc(c, ('3E4A32', '7C8757', '4A3C30', '8F8A66')[R.randrange(4)], .85)
    c.restore(); body(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke(); rr(c, -344, -414, 688, 690, 30); fill_stroke(c, INK, 10); w, h = 640, 640; c.save(); rr(c, -320, -390, w, h, 16); c.clip(); c.translate(-320, -390); c.set_source_rgb(.02, .02, .06); c.paint()
    if on > .02: screen(c, w, h)
    strip(c, 0, h - 84, w, 84, info); c.restore(); rr(c, -320, -390, w, h, 16); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    for i, lab in enumerate(('<', '>')): xx = (-190, 190)[i]; rr(c, xx - 100, 330, 200, 130, 40); fill_stroke(c, rgb('2C3350'), 14); text(c, lab, xx, 428, 96, PAPER)
    c.arc(0, 395, 44, 0, 2 * math.pi); fill_stroke(c, EMBER, 14); c.restore()
def strip(c, x, y, w, h, info=('10:26 PM', '14 F'), a=1.0):
    """The line a trail camera prints under every photo: time, cold, and the phase of the moon."""
    c.rectangle(x, y, w, h); c.set_source_rgba(.02, .02, .06, .92 * a); c.fill(); sz = h * .50; text(c, info[0], x + h * .35, y + h * .68, sz, PAPER, align='l'); text(c, info[1], x + w * .52, y + h * .68, sz, rgb('9CC8FF'), align='c'); mx = x + w - h * .62; c.arc(mx, y + h / 2, h * .27, 0, 2 * math.pi); c.set_source_rgb(*rgb('5A628A')); c.set_line_width(h * .055); c.stroke(); text(c, 'NO MOON', mx - h * .45, y + h * .67, sz * .86, rgb('8E97C4'), align='r')

def awoo_fall(c, x, y, size, u, n=5, rot=0.0, col=PAPER, ground=1200, flip=1, seed=2):
    """The same letters when the light goes out: they lose their hold and drop into the snow."""
    w = 'AW' + 'O' * n; R = random.Random(seed); xx = 0.0; W_ = [tw(ch, size) * .96 for ch in w]; tot = sum(W_) * 1.2; ca, sa = math.cos(rot), math.sin(rot)
    if flip < 0: xx = -tot
    for i, ch in enumerate(w):
        z = 1 + .42 * (i if flip > 0 else len(w) - i) / len(w); lx, ly = xx + W_[i] / 2, -size * .10 * (i if flip > 0 else len(w) - i); px, py = x + lx * ca - ly * sa, y + lx * sa + ly * ca; d = .02 * i + R.uniform(0, .06); v = max(0, u - d); yy = min(ground + R.uniform(-14, 26), py + 1900 * v * v); a = rot + R.uniform(-2.4, 2.4) * min(1, v * 3); al = 1 - ease(ramp(u, .75, 1.05))
        if al > .02: c.save(); c.translate(px, yy); c.rotate(a); c.scale(z, z); c.push_group(); text(c, ch, 0, size * .34, size, col, stroke=size * .13); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(al); c.restore()
        xx += W_[i] * z * .98
_air8 = {}
AX, AY = 540, 1130        # the cabin from above
def aerial8(c, t, z=1.0, rot=0.0, k=1.0, pack=True):
    """The clearing from high up: a roof, a ring of wolves, a path to a very small roof."""
    if 'a' not in _air8:
        S = 2700; s, q = surface(S, S); o = S / 2; g = cairo.RadialGradient(o, o, 60, o, o, S * .55); g.add_color_stop_rgb(0, *rgb('8FA6E6')); g.add_color_stop_rgb(.30, *rgb('5C6DBE')); g.add_color_stop_rgb(1, *rgb('232763')); q.set_source(g); q.paint(); R = random.Random(5)
        for _ in range(70): soft(q, R.uniform(0, S), R.uniform(0, S), R.uniform(120, 380), R.uniform(40, 120), (1, 1, 1), R.uniform(.03, .11), R.uniform(0, 3))
        P = [(o + 60, o + 170), (o + 150, o + 330), (o + 110, o + 480), (o + 250, o + 600)]
        for i in range(34): u = i / 33 * 3; j = min(2, int(u)); f = u - j; xx, yy = lerp(P[j][0], P[j + 1][0], ease(f)), lerp(P[j][1], P[j + 1][1], f); oval(q, xx + (12 if i % 2 else -12), yy, 9, 14, .3); fillc(q, '2B3374', .75)
        def tree(x, y, r):
            soft(q, x + r * .22, y + r * .26, r * 1.25, r * 1.2, (.03, .03, .16), .55)
            for m, col in ((1.0, '171A4C'), (.74, '222768'), (.48, '333A86'), (.20, '5B69BE')):
                q.new_path(); n = 11
                for i in range(n * 2): a = i * math.pi / n + m * 2; rr_ = r * m * (1 if i % 2 == 0 else .72); q.line_to(x + rr_ * math.cos(a), y + rr_ * math.sin(a))
                q.close_path(); fillc(q, col)
        T = []
        for _ in range(900):
            a, d = R.uniform(0, 2 * math.pi), R.uniform(640, 1500); x, y, r = o + d * math.cos(a), o + d * math.sin(a), R.uniform(58, 112)
            if all(math.hypot(x - a_, y - b_) > (r + c_) * .70 for a_, b_, c_ in T) and math.hypot(x - o - 250, y - o - 640) > 190: T.append((x, y, r))
        [tree(*q_) for q_ in sorted(T, key=lambda q_: q_[1])]
        soft(q, o + 36, o + 44, 230, 260, (.02, .02, .12), .6)       # cabin roof, seen from above: two white slopes and a ridge
        for sd, col in ((-1, 'EAF1FF'), (1, 'B9C6F0')): poly(q, [(o, o - 170), (o + sd * 128, o - 170), (o + sd * 128, o + 150), (o, o + 150)]); q.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(q, rgb(col), 13)
        line(q, [(o, o - 180), (o, o + 160)], 20, INK); line(q, [(o, o - 176), (o, o + 156)], 8, rgb('FFFFFF')); rr(q, o + 62, o - 116, 40, 40, 8); fill_stroke(q, rgb('5A6188'), 10)
        soft(q, o + 262, o + 646, 70, 70, (.02, .02, .12), .6); rr(q, o + 206, o + 590, 88, 88, 12); fill_stroke(q, rgb('EAF1FF'), 11); _air8['a'] = s
    c.save(); c.translate(AX, AY); c.rotate(rot); c.scale(z, z); blit(c, _air8['a'], -1350, -1350)
    if k > .02:
        for i in range(5): a = math.pi / 2 + (i - 2) * .22; lgrad(c, 0, 150, math.cos(a) * 620, 150 + math.sin(a) * 620, ((0, 'E6EEFF', .55 * k), (1, 'E6EEFF', 0))); poly(c, [(-14, 150), (14, 150), (math.cos(a - .09) * 620, 150 + math.sin(a - .09) * 620), (math.cos(a + .09) * 620, 150 + math.sin(a + .09) * 620)]); c.fill()
        glow(c, 0, 158, 120, (.92, .95, 1), .9 * k)
    if pack:
        for i, (a, co, sz) in enumerate(((.45, 'grey', 118), (1.35, 'white', 82), (2.45, 'brown', 118), (3.5, 'dark', 122), (4.55, 'sand', 114), (5.55, 'grey', 116))): a += .05 * math.sin(t * .9 + i); d = 340 + 10 * math.sin(t + i * 2); wolf_top(c, d * math.cos(a), d * math.sin(a), sz, a + math.pi, co, .85, t + i)
    c.restore()
