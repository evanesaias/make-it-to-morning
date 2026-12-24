"""Set pieces for nights at a campsite: tent from inside and outside, sleeping bag, bear, cub, food locker, notebook, horse."""
from assets import *

TENT, TENT_D, TENT_L = rgb('F08A34'), rgb('B4532A'), rgb('FFC56B')
BEAR, BEAR_D, BEAR_L, MUZ = rgb('7C4B31'), rgb('57301F'), rgb('9E6A45'), rgb('D3A878')
BAG, BAG_D, BAG_L = rgb('3F62C8'), rgb('2C4697'), rgb('6C8DEB')
_camp = {}

# ---------- bear ----------
def bear_head(c, x, y, r, look=(0, 0), mouth=0.0, ear=0.0, blink=0.0, tilt=0.0, lit=1.0, eyes=0.0, cub=False, flat=None, brow=0.0, nose_=0.0, soft=0.0, smile=1.0):
    """Bear face to face. mouth: 0 shut .. 1 wide open; ear: twitch; eyes: how much they shine in the dark; brow: + worried, - cross; nose_: sniffing; cub: big eyes, small muzzle; flat: one colour for a shadow; soft: happy eyes; smile: 1 friendly, 0 not giving anything away."""
    ink = flat or mix((.02, .02, .05), INK, lit); q = lambda col: flat or mix((.05, .05, .11), rgb(col) if isinstance(col, str) else col, .18 + .82 * lit); lw = .085; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink)
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); F, FD, FL = (BEAR, BEAR_D, BEAR_L) if not cub else (rgb('8E5A3A'), rgb('653A26'), rgb('B37D54'))
    er = .31 if not cub else .37
    for k in (-1, 1):
        ex, ey = k * (.70 if not cub else .68), -.66 + .05 * math.sin(ear * 6 + k); c.arc(ex, ey, er, 0, 2 * math.pi); fs(q(F)); c.arc(ex, ey + .03, er * .56, 0, 2 * math.pi); fillc(c, q(MUZ if not flat else F))
    def skull(): c.new_path(); c.move_to(0, -.90); c.curve_to(.52, -.92, .92, -.60, .99, -.12); c.curve_to(1.10, .10, 1.12, .34, .96, .46); c.curve_to(.84, .74, .46, .94, 0, .95); c.curve_to(-.46, .94, -.84, .74, -.96, .46); c.curve_to(-1.12, .34, -1.10, .10, -.99, -.12); c.curve_to(-.92, -.60, -.52, -.92, 0, -.90); c.close_path()
    skull(); fs(q(F))
    if not flat:
        c.save(); skull(); c.clip(); oval(c, 0, -.98, .60, .34); fillc(c, q(FD), .45); [(oval(c, k * 1.02, .26, .30, .52, k * .2), fillc(c, q(FD), .45)) for k in (-1, 1)]; [(oval(c, k * .40, -.36, .20, .10, k * .25), fillc(c, q(FL), .75)) for k in (-1, 1)]; c.restore()
        for k in (-1, 1): [line(c, [(k * (.93 - .06 * i), .40 + .13 * i), (k * (.80 - .06 * i), .36 + .13 * i)], .035, q(FD), .9) for i in range(3)]
    m = mouth; my = .42 if not cub else .40; mw = .47 if not cub else .40; mh = .36 if not cub else .30
    if m > .04:     # open jaw under the muzzle
        c.new_path(); c.move_to(-.34, my + .10); c.curve_to(-.36, my + .30 + .72 * m, .36, my + .30 + .72 * m, .34, my + .10); c.close_path(); fs(q(MUZ)); c.new_path(); c.move_to(-.25, my + .12); c.curve_to(-.27, my + .24 + .60 * m, .27, my + .24 + .60 * m, .25, my + .12); c.close_path(); fs(flat or q('5A1C2C'), .7)
        if not flat:
            oval(c, 0, my + .20 + .34 * m, .15, .12 * m); fillc(c, q('EE8D93'))
            for k in (-1, 1): poly(c, [(k * .22, my + .14), (k * .12, my + .14), (k * .165, my + .14 + (.20 if not cub else .10) * min(1, m * 1.6))]); fs((1, 1, .94), .35)
    oval(c, 0, my, mw, mh); fs(q(MUZ), .85); nx, ny = .02 * math.sin(nose_ * 9) + look[0] * .03, my - mh * .52 - .02 * abs(math.sin(nose_ * 9))
    if not flat:
        if m <= .04: c.new_path(); c.move_to(nx, ny + .12); c.line_to(nx * .5, my + .10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*ink); c.set_line_width(.055); c.stroke(); [(c.new_path(), c.arc(k * .10, my + .08, .10, math.pi * (.05 if k > 0 else .0), math.pi * (1.0 if k > 0 else .95)), c.stroke()) for k in (-1, 1)] if smile > .5 else [(c.new_path(), c.move_to(0, my + .10), c.curve_to(k * .06, my + .15, k * .15, my + .15, k * .23, my + .20), c.stroke()) for k in (-1, 1)]
        for k in (-1, 1): [(c.arc(k * (.24 + .08 * (i % 2)), my + .02 + .09 * i, .018, 0, 2 * math.pi), fillc(c, ink)) for i in range(3)]
    s_ = 1 if not cub else .86; c.new_path(); c.move_to(nx - .20 * s_, ny - .06); c.curve_to(nx - .14 * s_, ny - .17, nx + .14 * s_, ny - .17, nx + .20 * s_, ny - .06); c.curve_to(nx + .20 * s_, ny + .06, nx + .07, ny + .13, nx, ny + .14); c.curve_to(nx - .07, ny + .13, nx - .20 * s_, ny + .06, nx - .20 * s_, ny - .06); c.close_path(); fillc(c, flat or mix((.02, .02, .05), rgb('1F1A2C'), lit))
    if not flat: oval(c, nx - .05, ny - .07, .07, .032); fillc(c, (1, 1, 1), .65 * lit)
    if not flat:
        for k in (-1, 1):
            er_ = .092 if not cub else .135; px, py = k * (.36 if not cub else .37) + look[0] * .055, -.08 + look[1] * .05
            if eyes > .02: glow(c, px, py, .42, rgb('FFB84A'), .85 * eyes)
            if blink > .5 or soft > .5: c.new_path(); c.arc(px, py + (.05 if soft > .5 else -.05), er_ * 1.25, *((math.pi * 1.12, math.pi * 1.88) if soft > .5 else (math.pi * .12, math.pi * .88))); c.set_source_rgb(*ink); c.set_line_width(.058); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            else:
                oval(c, px, py, er_, er_ * 1.18); fillc(c, mix(ink, rgb('FFD27A'), .9 * eyes)); oval(c, px + er_ * .32, py - er_ * .42, er_ * .36, er_ * .38); fillc(c, (1, 1, 1)); oval(c, px - er_ * .30, py + er_ * .45, er_ * .18, er_ * .18); fillc(c, (1, 1, 1), .7)
            if abs(brow) > .02 or not cub: b = brow; line(c, [(px - k * .13, py - .24 - .07 * b), (px + k * .13, py - .24 + .07 * b)], .058, q(FD))
    c.restore()

def claws(c, x, y, w, n, h, ink, col=PAPER, down=True):
    for i in range(n): xx = x + (i - (n - 1) / 2) * w; poly(c, [(xx - w * .26, y), (xx + w * .26, y), (xx, y + (h if down else -h))]); fill_stroke(c, col, w * .16, ink)
def bear_stand(c, x, y, s, t=0, arms=0.0, flat=None, lit=1.0, lean=0.0, head_=None, breathe=1.0, wide=1.0):
    """Bear up on its back legs, facing us. x,y: ground; s: height. arms: 0 hanging .. 1 lifted in front."""
    ink = flat or mix((.02, .02, .05), INK, lit); q = lambda col: flat or mix((.05, .05, .11), rgb(col) if isinstance(col, str) else col, .18 + .82 * lit); lw = .016; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink); br = .006 * math.sin(t * 1.9) * breathe
    c.save(); c.translate(x, y); c.rotate(lean); c.scale(s * wide, s)
    for k in (-1, 1):
        oval(c, k * .125, -.125, .088, .105); fs(q(mix(BEAR, BEAR_D, .35))); oval(c, k * .145, -.022, .098, .036); fs(q(BEAR))
        if not flat: claws(c, k * .150, -.014, .032, 4, .030, ink)
    c.new_path(); c.move_to(0, -.80 - br); c.curve_to(.13, -.80 - br, .185, -.72, .205, -.60); c.curve_to(.235, -.46, .275, -.34, .235, -.20); c.curve_to(.205, -.09, .10, -.065, 0, -.065); c.curve_to(-.10, -.065, -.205, -.09, -.235, -.20); c.curve_to(-.275, -.34, -.235, -.46, -.205, -.60); c.curve_to(-.185, -.72, -.13, -.80 - br, 0, -.80 - br); c.close_path(); fs(q(BEAR))
    if not flat:
        oval(c, 0, -.29, .150, .185); fillc(c, q(BEAR_L), .60)
        c.new_path(); c.move_to(-.105, -.655); c.curve_to(-.075, -.575, .075, -.575, .105, -.655); c.curve_to(.070, -.535, -.070, -.535, -.105, -.655); c.close_path(); fs(q('F3DDB8'), .55)     # the pale moon on her chest
    for k in (-1, 1):
        sh = (k * .175, -.655 - br); el = (k * lerp(.262, .285, arms), lerp(-.49, -.50, arms)); hd = (k * lerp(.232, .165, arms), lerp(-.335, -.545, arms)); line(c, [sh, el, hd], .118, ink); line(c, [sh, el, hd], .090, q(mix(BEAR, BEAR_D, .16))); oval(c, hd[0], hd[1] + .008, .055, .050); fs(q(mix(BEAR, BEAR_D, .16)))
        if not flat: claws(c, hd[0], hd[1] + .038, .022, 4, .036, ink)
    c.restore(); hx, hy = x + math.sin(lean) * s * .86, y - math.cos(lean) * s * (.855 + br); bear_head(c, hx, hy, s * .150, flat=flat, lit=lit, **(head_ or {}))
def bear_sit(c, x, y, s, t=0, flat=None, lit=1.0, cheek=False, head_=None, dx=0.0):
    """Bear sitting like a person, soles towards us. x,y: ground; s: height. cheek: head resting on one paw."""
    ink = flat or mix((.02, .02, .05), INK, lit); q = lambda col: flat or mix((.05, .05, .11), rgb(col) if isinstance(col, str) else col, .18 + .82 * lit); lw = .020; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink); br = .008 * math.sin(t * 1.7); c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(0, -.74 - br); c.curve_to(.17, -.74 - br, .25, -.62, .29, -.44); c.curve_to(.36, -.26, .36, -.08, .26, -.02); c.line_to(-.26, -.02); c.curve_to(-.36, -.08, -.36, -.26, -.29, -.44); c.curve_to(-.25, -.62, -.17, -.74 - br, 0, -.74 - br); c.close_path(); fs(q(BEAR))
    if not flat: oval(c, 0, -.27, .19, .20); fillc(c, q(BEAR_L), .60); c.new_path(); c.move_to(-.135, -.565); c.curve_to(-.095, -.465, .095, -.465, .135, -.565); c.curve_to(.09, -.415, -.09, -.415, -.135, -.565); c.close_path(); fs(q('F3DDB8'), .55)
    for k in (-1, 1):
        line(c, [(k * .20, -.13), (k * .33, -.10)], .20, ink); line(c, [(k * .20, -.13), (k * .33, -.10)], .16, q(mix(BEAR, BEAR_D, .20))); oval(c, k * .36, -.115, .105, .125, k * .12); fs(q(mix(BEAR, BEAR_D, .10)))
        if not flat: oval(c, k * .365, -.085, .062, .060); fillc(c, q(MUZ)); [(oval(c, k * .365 + d * .052, -.182, .022, .024), fillc(c, q(MUZ))) for d in (-1, 0, 1)]
    for k in (-1, 1):
        sh = (k * .22, -.60 - br)
        if cheek and k > 0: el, hd = (.315, -.38), (.185, -.665)
        else: el, hd = (k * .335, -.42), (k * .20, -.255)
        line(c, [sh, el, hd], .150, ink); line(c, [sh, el, hd], .114, q(mix(BEAR, BEAR_D, .14))); oval(c, hd[0], hd[1], .070, .064); fs(q(mix(BEAR, BEAR_D, .14)))
        if not flat and not (cheek and k > 0): claws(c, hd[0], hd[1] + .045, .028, 4, .040, ink)
    c.restore(); hd = dict(tilt=.10 if cheek else 0); hd.update(head_ or {}); bear_head(c, x + dx * s, y - s * (.83 + br), s * .205, flat=flat, lit=lit, **hd)
def bear_side(c, x, y, s, ph=0.0, gallop=1.0, lit=1.0, num=None, mouth=.3):
    """Bear running, facing right. x,y: ground under its middle; s: nose to tail."""
    q = lambda v: mix((.05, .05, .11), rgb(v) if isinstance(v, str) else v, .18 + .82 * lit); ink = INK; c.save(); c.translate(x, y); c.scale(s, s); lw = .024; bob = .035 * math.sin(ph * 2) * gallop; c.translate(0, bob); st = .045 * math.sin(ph)
    def leg(hx, hy, p, far, bend):
        a = ph + p; fx = hx + .19 * math.cos(a); fy = -bob - .13 * max(0, math.sin(a)); k = joint(hx, hy, fx, fy, .20, .19, bend); v = q(mix(BEAR, BEAR_D, .75 if far else .10)); line(c, [(hx, hy), k, (fx, fy)], .150, ink); line(c, [(hx, hy), k, (fx, fy)], .108, v); rr(c, fx - .055, fy - .055, .150, .078, .036); fill_stroke(c, v, lw, ink); claws(c, fx + .085, fy + .005, .022, 3, .026, ink) if not far else None
    leg(.25, -.32, math.pi * .25, True, 1); leg(-.30, -.32, math.pi * .1, True, -1); c.arc(-.47, -.50, .045, 0, 2 * math.pi); fill_stroke(c, q(BEAR_D), lw, ink)
    c.new_path(); c.move_to(.40, -.60); c.curve_to(.30, -.70 - st, .14, -.71 - st, .02, -.62 - st); c.curve_to(-.14, -.64, -.32, -.66, -.44, -.54); c.curve_to(-.54, -.42, -.50, -.22, -.36, -.17); c.curve_to(-.16, -.15, .10, -.12, .26, -.17); c.curve_to(.40, -.22, .48, -.34, .47, -.44); c.close_path(); fill_stroke(c, q(BEAR), lw, ink)
    leg(-.28, -.31, math.pi * 1.15, False, -1); leg(.27, -.31, math.pi * 1.30, False, 1)
    if num: c.arc(-.06, -.42, .125, 0, 2 * math.pi); fill_stroke(c, PAPER, lw * .8, ink); text(c, num, -.06, -.355, .19, INK)
    c.save(); c.translate(.47, -.60); c.rotate(.05 + .05 * math.sin(ph)); [(c.arc(dx, -.135, .058, 0, 2 * math.pi), fill_stroke(c, q(BEAR if dx > -.05 else BEAR_D), lw, ink)) for dx in (.03, -.075)]; oval(c, 0, 0, .165, .150); fill_stroke(c, q(BEAR), lw, ink)
    if mouth > .05: oval(c, .165, .095, .080, .040 + .02 * mouth, .15); fill_stroke(c, q('8A2F3E'), lw * .9, ink)
    oval(c, .165, .040, .105, .070, .06); fill_stroke(c, q(MUZ), lw, ink); oval(c, .250, .012, .034, .028); fillc(c, INK); c.arc(.055, -.040, .021, 0, 2 * math.pi); fillc(c, INK); c.arc(.062, -.048, .008, 0, 2 * math.pi); fillc(c, (1, 1, 1)); c.restore(); c.restore()

def cub_sit(c, x, y, s, t=0, lit=1.0, wave=0.0, head_=None):
    """Bear cub sitting. x,y: ground; s: height."""
    q = lambda v: mix((.05, .05, .11), rgb(v) if isinstance(v, str) else v, .18 + .82 * lit); F, FD, FL = rgb('8E5A3A'), rgb('653A26'), rgb('B37D54'); lw = .028; fs = lambda col, k=1.0: fill_stroke(c, q(col), lw * k); c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(0, -.60); c.curve_to(.18, -.58, .27, -.38, .27, -.18); c.curve_to(.27, -.03, .16, 0, 0, 0); c.curve_to(-.16, 0, -.27, -.03, -.27, -.18); c.curve_to(-.27, -.38, -.18, -.58, 0, -.60); c.close_path(); fs(F); oval(c, 0, -.18, .165, .150); fillc(c, q(FL), .65)
    c.new_path(); c.move_to(-.105, -.395); c.curve_to(-.07, -.315, .07, -.315, .105, -.395); c.curve_to(.07, -.265, -.07, -.265, -.105, -.395); c.close_path(); fs('F3DDB8', .5)
    for k in (-1, 1):
        oval(c, k * .225, -.065, .100, .090); fs(F); oval(c, k * .235, -.052, .055, .046); fillc(c, q(MUZ)); [(oval(c, k * .235 + d * .044, -.118, .018, .019), fillc(c, q(MUZ))) for d in (-1, 0, 1)]
        sh = (k * .19, -.43); w = wave if k > 0 else 0; hd = (k * lerp(.17, .395 + .02 * math.sin(t * 9), w), lerp(-.17, -.66, w)); el = (k * lerp(.275, .335, w), lerp(-.29, -.44, w)); line(c, [sh, el, hd], .125, INK); line(c, [sh, el, hd], .085, q(mix(F, FD, .15))); oval(c, hd[0], hd[1], .055, .050); fs(mix(F, FD, .15))
    c.restore(); bear_head(c, x, y - s * .74, s * .285, cub=True, lit=lit, **(head_ or {}))

# ---------- tent ----------
def tent_in(c, t, lit=.75, shadow=None, lamp=0.0, dawn=0.0, frost_=0.0, zip_=0.0, window=None, flap=True, sway=0.0, moonx=760):
    """Inside the tent, looking at the door. lit: light from outside on the door wall; shadow(c): what stands out there; lamp: our own light; dawn: 0 moonlight .. 1 sunrise; zip_: how far the zipper pull has moved; window(c): drawn behind the open window."""
    k = clamp(.16 + .62 * lit + .34 * lamp); col = lambda a: mix(rgb('1B0F22'), mix(a, rgb('FFE2A0'), .30 * dawn + .12 * lamp), k); c.set_source_rgb(*mix(col(TENT_D), INK, .35 - .15 * lamp)); c.paint()
    sw = 6 * math.sin(t * 1.3) * (1 + sway); A = (540, 318)
    for i, (x, y) in enumerate(((-260, 500), (-260, 1000), (1340, 500), (1340, 1000))): line(c, [(A[0] + (60 if x > 0 else -60), 330 + 0 * i), (x, y)], 8, INK, .35)
    def wall(): c.new_path(); c.move_to(6, 1262); c.curve_to(60, 860, 300, 470, A[0], A[1]); c.curve_to(780, 470, 1020, 860, 1074, 1262); c.close_path()
    wall(); g = cairo.RadialGradient(moonx, 640, 60, 560, 820, 760); g.add_color_stop_rgb(0, *col(mix(TENT_L, (1, 1, 1), .25 * dawn + .10))); g.add_color_stop_rgb(.55, *col(TENT)); g.add_color_stop_rgb(1, *col(TENT_D)); c.set_source(g); c.fill()
    if shadow: c.save(); wall(); c.clip(); shadow(c); c.restore()
    if lamp > .02: c.save(); wall(); c.clip(); glow(c, 540, 700, 760, rgb('FFD98A'), .50 * lamp); c.restore()
    c.save(); wall(); c.clip()
    for q in (-1, 1): line(c, [(540 + q * 24, 330), (540 + q * 300, 760), (540 + q * 420, 1270)], 7, INK, .30)
    c.restore(); wall(); c.set_source_rgb(*INK); c.set_line_width(26); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgb(*mix(rgb('55608F'), rgb('C9D0EE'), k * .8)); c.set_line_width(10); c.stroke()
    # door: an arch of zipper
    def door(): c.new_path(); c.move_to(262, 1258); c.curve_to(270, 900, 400, 640, 540, 628); c.curve_to(680, 640, 810, 900, 818, 1258)
    door(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*INK, .85); c.set_line_width(20); c.stroke(); door(); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_source_rgb(*mix(rgb('8E97C4'), PAPER, k * .7)); c.set_line_width(9); c.set_dash([9, 9]); c.stroke(); c.set_dash([])
    if window:
        c.save(); rr(c, 372, 742, 336, 268, 70); c.clip(); window(c); [line(c, [(372 + i * 21, 742), (372 + i * 21, 1010)], 2.4, INK, .34) for i in range(17)]; [line(c, [(372, 742 + i * 21), (708, 742 + i * 21)], 2.4, INK, .34) for i in range(13)]; c.restore(); rr(c, 372, 742, 336, 268, 70); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*col(TENT_L)); c.set_line_width(9); c.stroke(); rr(c, 352, 704, 376, 52, 26); fill_stroke(c, col(TENT), 14)
    elif flap: rr(c, 372, 742, 336, 268, 70); c.set_source_rgba(*INK, .30); c.set_line_width(7); c.set_dash([18, 14]); c.stroke(); c.set_dash([])
    u = zip_; P = [(262, 1258), (270, 900), (400, 640), (540, 628)]; v = clamp(1 - u); bez = lambda q: tuple((1 - q) ** 3 * P[0][i] + 3 * (1 - q) ** 2 * q * P[1][i] + 3 * (1 - q) * q * q * P[2][i] + q ** 3 * P[3][i] for i in (0, 1)); zx, zy = bez(.10 + .84 * u); c.save(); c.translate(zx, zy); c.rotate(.18 * math.sin(t * 3)); rr(c, -17, -14, 34, 34, 9); fill_stroke(c, rgb('C9D0EE'), 9); rr(c, -9, 18, 18, 58, 9); fill_stroke(c, SUN, 9); c.restore()
    # floor
    c.new_path(); c.move_to(-20, 1262); c.line_to(W + 20, 1262); c.line_to(W + 20, H + 20); c.line_to(-20, H + 20); c.close_path(); g = cairo.LinearGradient(0, 1262, 0, H); g.add_color_stop_rgb(0, *mix(rgb('10122C'), rgb('5A6398'), k * .75)); g.add_color_stop_rgb(1, *mix(rgb('0A0B1E'), rgb('3A3F70'), k * .75)); c.set_source(g); c.fill(); line(c, [(-20, 1262), (W + 20, 1262)], 18, INK)
    if frost_ > .02: frost(c, 0, 300, W, 960, frost_)
def hanging_lantern(c, x, y, s, lit=1.0, t=0.0):
    a = .10 * math.sin(t * 1.9); c.save(); c.translate(x, y); c.rotate(a); line(c, [(0, -260), (0, -s * .75)], 9, INK)
    if lit > .02: glow(c, 0, 0, s * 4.2, SUN, .62 * lit); glow(c, 0, 0, s * 1.5, SUN_L, .8 * lit)
    c.restore(); lantern(c, x + math.sin(-a) * 0, y, s, lit)
def bag_top(c, t, lump=0.0, k=.7, x=CX, y=1560, breathe=0.0):
    """His sleeping bag stretching away from us towards the door, seen over his shoulder. lump: something at the far end."""
    q = lambda v: mix(rgb('0E1026'), v, k); b = 10 * math.sin(breathe); far = 1318; h = 58 * lump + b * lump
    c.new_path(); c.move_to(x - 330, H + 30); c.curve_to(x - 300, 1640, x - 236, 1470, x - 196, 1390); c.curve_to(x - 178, far - h * .5, x - 90, far - 18 - h, x, far - 22 - h); c.curve_to(x + 90, far - 18 - h, x + 178, far - h * .5, x + 196, 1390); c.curve_to(x + 236, 1470, x + 300, 1640, x + 330, H + 30); c.close_path(); fill_stroke(c, q(BAG), 20)
    for i in range(4): yy = 1420 + i * 112 + i * i * 8; w_ = 205 + i * 34; c.new_path(); c.move_to(x - w_, yy + 16); c.curve_to(x - w_ * .4, yy - 14, x + w_ * .4, yy - 14, x + w_, yy + 16); c.set_source_rgba(*q(BAG_D), .95); c.set_line_width(13); c.stroke()
    line(c, [(x + 150, 1400), (x + 236, H)], 9, q(PAPER), .7)

def camp(tod='night', w=1300, h=H, hz=1010, seed=12):
    """High meadow in spring: peaks with snow on them, a few pines, flowers. Cached."""
    key = ('camp', tod, hz)
    if key in _camp: return _camp[key]
    P = dict(night=dict(sky=['0B0A2A', '241B5C', '4C3C92', '7C5BB0'], pk='3A3278', sn='A9A6E6', far='2A2460', near='151338', g=('3C4A8E', '141736')), dusk=dict(sky=['2A2468', '6A3C8C', 'D0668A', 'FFB07A'], pk='5B3C80', sn='F4B8B4', far='4A2F70', near='241A48', g=('6E5A94', '2A2050')), dawn=dict(sky=['5A6FC8', 'C98FC0', 'FFB487', 'FFE2A6'], pk='8A6AA8', sn='FFEAD8', far='76589A', near='3F3266', g=('B7B06A', '5E6A4E')))[tod]
    s, c = surface(w, h); R = random.Random(seed); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz, w, h)
    if tod != 'dawn':
        for _ in range(70): v = R.random(); glow(c, lerp(-100, w + 100, v) + R.uniform(-90, 90), lerp(640, 60, v) + R.uniform(-90, 90), R.uniform(60, 170), rgb('B9A6FF'), .055 if tod == 'night' else .02)
        for _ in range(230 if tod == 'night' else 60): c.arc(R.uniform(0, w), R.uniform(0, hz - 260), R.uniform(1, 3.1), 0, 2 * math.pi); fillc(c, (1, 1, 1), R.uniform(.25, .95))
    for px, py, pw in ((180, 560, 420), (620, 470, 520), (1060, 590, 430)):
        poly(c, [(px - pw, hz + 20), (px - pw * .42, py + 190), (px, py), (px + pw * .30, py + 150), (px + pw * .52, py + 110), (px + pw, hz + 20)]); fillc(c, P['pk']); poly(c, [(px - pw * .22, py + 108), (px, py), (px + pw * .19, py + 96), (px + pw * .08, py + 78), (px, py + 128), (px - pw * .10, py + 82)]); fillc(c, P['sn'], .85)
    for i in range(46): x = i * w / 45 + R.uniform(-14, 14); pine(c, x, hz + 18, R.uniform(90, 190), mix(rgb(P['far']), rgb(P['pk']), R.uniform(0, .5)), i)
    g = cairo.LinearGradient(0, hz, 0, h); g.add_color_stop_rgb(0, *rgb(P['g'][0])); g.add_color_stop_rgb(1, *rgb(P['g'][1])); c.new_path(); c.move_to(-10, h + 10); [c.line_to(x, hz + 6 + 12 * math.sin(x / 190)) for x in range(-10, w + 31, 20)]; c.line_to(w + 20, h + 10); c.close_path(); c.set_source(g); c.fill()
    for i in range(320):
        v = R.random() ** 1.2; y = hz + 26 + (h - hz) * v; x = R.uniform(0, w); k = 8 + 30 * v; line(c, [(x - k * .4, y - k), (x, y), (x + k * .35, y - k * 1.1)], 2 + 3.4 * v, mix(rgb(P['g'][0]), rgb(P['g'][1]), clamp(v * .7 + R.uniform(.05, .35))), .9)
        if i % 5 == 0: c.arc(x - k * .4, y - k - 4, 3 + 5 * v, 0, 2 * math.pi); fillc(c, (rgb('F7E08A'), rgb('E9B6F0'), rgb('F4F2FF'))[i % 3], .9)
    for x, q in ((30, 700), (150, 560), (1180, 760), (1290, 600)): pine(c, x, hz + 180, q, mix(rgb(P['near']), rgb(P['far']), .25), int(x))
    _camp[key] = s; return s
def tent_out(c, x, y, s, t=0, glow_=0.0, shade=.35, inside=None, open_=0.0, dark=rgb('141338'), light=TENT_L):
    """The tent from outside, door towards us. x,y: ground at the middle of the door; s: width. glow_: lantern light inside; inside(c): shadow on the door wall."""
    k = s / 1000; q = lambda v: mix(mix(v, dark, shade), mix(v, light, .55), glow_); c.save(); c.translate(x, y); c.scale(k, k); lw = 17
    if glow_ > .02: glow(c, 0, -330, 980, SUN, .55 * glow_)
    line(c, [(-430, -30), (-640, 26)], 8, INK); line(c, [(620, -60), (800, 14)], 8, INK); poly(c, [(-650, 6), (-628, 40), (-664, 40)]); fillc(c, INK); poly(c, [(790, -8), (812, 30), (778, 30)]); fillc(c, INK)
    poly(c, [(0, -690), (400, -640), (640, -40), (440, 0)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q(TENT_D), lw); line(c, [(205, -662), (548, -14)], 8, INK, .5)
    def wall(): c.new_path(); c.move_to(-470, 0); c.curve_to(-380, -260, -180, -560, 0, -700); c.curve_to(150, -560, 350, -260, 450, 0); c.close_path()
    wall(); g = cairo.RadialGradient(0, -260, 40, 0, -240, 560); g.add_color_stop_rgb(0, *mix(q(TENT), rgb('FFE7A8'), .80 * glow_)); g.add_color_stop_rgb(1, *q(TENT)); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    if inside: c.save(); wall(); c.clip(); inside(c); c.restore(); wall(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    if open_ > .02: c.new_path(); c.move_to(-150 * open_ - 20, 0); c.curve_to(-120 * open_, -240, -50, -420, 0, -470); c.curve_to(60, -420, 130 * open_, -240, 160 * open_ + 20, 0); c.close_path(); fill_stroke(c, mix(rgb('0B0A22'), rgb('FFC56B'), .55 * glow_), 13); poly(c, [(0, -470), (-150 * open_ - 20, 0), (-150 * open_ - 90, 0), (-70, -330)]); fill_stroke(c, q(TENT_L), 12)
    else: c.new_path(); c.move_to(-190, 0); c.curve_to(-170, -260, -70, -440, 0, -460); c.curve_to(70, -440, 170, -260, 190, 0); c.set_source_rgba(*INK, .8); c.set_line_width(12); c.stroke()
    c.restore()

# ---------- camp things ----------
def foodbox(c, x, y, s, open_=0.0, things=True, brush=False, t=0):
    """Steel bear-proof food locker. x,y: ground at the middle; s: width. open_: 1 lid door open."""
    k = s / 1000; c.save(); c.translate(x, y); c.scale(k, k); lw = 20; ST, ST2 = rgb('5E8A6E'), rgb('3E6450')
    for sx in (-1, 1): box_(c, sx * 370 - 45, -90, 90, 96, 12, ST2, lw)
    box_(c, -500, -700, 1000, 620, 36, ST, lw); box_(c, -430, -630, 860, 480, 24, rgb('1B2A2E'), lw)
    if things:
        c.save(); c.rectangle(-420, -620, 840, 462); c.clip(); line(c, [(-430, -372), (430, -372)], 22, ST2)
        box_(c, -390, -350, 210, 200, 26, rgb('D8364A'), 14); text(c, 'BEANS', -285, -230, 54, PAPER); box_(c, -150, -320, 160, 170, 14, SUN, 14); text(c, 'CORN', -70, -215, 48, INK); c.save(); c.translate(150, -180); c.rotate(-.1); rr(c, -110, -60, 250, 86, 43); fill_stroke(c, rgb('C4553F'), 14); [line(c, [(-70 + i * 60, -46), (-46 + i * 60, 14)], 11, rgb('8A2F2E')) for i in range(4)]; c.restore(); c.arc(340, -205, 58, 0, 2 * math.pi); fill_stroke(c, rgb('E8485A'), 14); line(c, [(340, -262), (352, -290)], 12, INK)
        box_(c, -380, -560, 300, 168, 20, rgb('6C8DEB'), 14); text(c, 'BREAD', -230, -455, 64, PAPER); box_(c, 160, -580, 130, 188, 26, rgb('F4E2C6'), 14); text(c, 'PB', 225, -470, 62, rgb('8A4B3A'))
        if brush: toothpaste(c, -10, -420, 250, .1); toothbrush(c, 380, -400, 230, -1.45)
        c.restore()
    q = 1 - open_
    if q > .01:     # the door slides across like a shutter being swung shut
        w_ = 1000 * q; box_(c, 500 - w_, -700, w_, 620, 36 * q, mix(ST, (1, 1, 1), .10), lw)
        if q > .72:
            z = (q - .72) / .28; c.save(); c.translate(500 - w_ / 2, -400); c.scale(q, 1); c.arc(0, -40, 150, 0, 2 * math.pi); fill_stroke(c, PAPER, 18); bear_head(c, 0, -30, 88, flat=INK); [line(c, [(-104, 64), (104, -144)], ww, cc) for ww, cc in ((40, PAPER), (24, rgb('F0283C')))]; c.restore(); box_(c, 500 - w_ + 60, -190, 210, 66, 20, rgb('C9D0EE'), 14)
    c.restore()
def box_(c, x, y, w, h, r, col, lw): rr(c, x, y, w, h, r); fill_stroke(c, col, lw)
def toothpaste(c, x, y, s, rot=0.0, blob=0.0):
    """Tube of toothpaste, cap to the right. s: length."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s / 1000, s / 1000); lw = 30; poly(c, [(-480, -190), (-420, -190), (320, -150), (320, 150), (-420, 190), (-480, 190)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, PAPER, lw); poly(c, [(-300, -178), (120, -156), (120, 156), (-300, 178)]); fillc(c, TEAL); rr(c, -500, -206, 60, 412, 14); fill_stroke(c, rgb('C9D0EE'), lw); rr(c, 320, -96, 150, 192, 26); fill_stroke(c, rgb('F0283C'), lw); [line(c, [(356 + i * 36, -70), (356 + i * 36, 70)], 12, INK, .5) for i in range(3)]; text(c, 'MINTY', -92, 52, 150, PAPER)
    if blob > .02: c.new_path(); c.move_to(480, -40); c.curve_to(560 + 90 * blob, -90, 610 + 120 * blob, 0, 560 + 90 * blob, 60); c.curve_to(530, 90, 490, 70, 480, 40); c.close_path(); fill_stroke(c, rgb('BFF3E2'), 22)
    c.restore()
def toothbrush(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s / 1000, s / 1000); rr(c, -500, -42, 1000, 84, 42); fill_stroke(c, rgb('F0283C'), 34); rr(c, 230, -150, 240, 120, 18); fill_stroke(c, PAPER, 30); [line(c, [(270 + i * 54, -140), (270 + i * 54, -46)], 13, rgb('9FC4E8')) for i in range(4)]; c.restore()

def notebook(c, t, x, y, w, rows, title=('WHAT DOES', 'IT WANT?'), tk=1.0, rot=-.03):
    """Page from his notebook. rows: (label, icon fn(c, x, y, s) or None, appear 0..1, cross 0..1, ring 0..1)."""
    h = w * 1.28; c.save(); c.translate(x, y); c.rotate(rot); rr(c, -w / 2 + 14, -h / 2 + 18, w, h, 30); c.set_source_rgba(0, 0, 0, .35); c.fill(); rr(c, -w / 2, -h / 2, w, h, 30); fill_stroke(c, rgb('FFF8E4'), 17)
    c.save(); rr(c, -w / 2 + 8, -h / 2 + 8, w - 16, h - 16, 24); c.clip(); [line(c, [(-w / 2, -h / 2 + w * (.40 + .105 * i)), (w / 2, -h / 2 + w * (.40 + .105 * i))], 4, rgb('A9C4E8'), .8) for i in range(9)]; line(c, [(-w * .37, -h / 2), (-w * .37, h / 2)], 5, rgb('F29BA5'), .9); c.restore()
    for i in range(9): xx = -w * .42 + i * w * .105; c.arc(xx, -h / 2 + 34, 13, 0, 2 * math.pi); fillc(c, INK); line(c, [(xx, -h / 2 + 34), (xx - 5, -h / 2 - 30)], 13, INK); line(c, [(xx, -h / 2 + 32), (xx - 5, -h / 2 - 28)], 5, rgb('C9D0EE'))
    if tk > .02: [text(c, q, w * .03, -h / 2 + w * (.215 + .125 * i), w * .118, INK) for i, q in enumerate(title)]
    for i, (lab, icon, ap, cr, ring) in enumerate(rows):
        if ap <= .01: continue
        yy = -h / 2 + w * (.565 + (.245 if len(rows) < 4 else .188) * i); z = out_back(ap, 1.5); c.save(); c.translate(-w * .08, yy); c.scale(max(.02, z), max(.02, z)); text(c, f'{i + 1}.', -w * .335, w * .035, w * .105, EMBER, align='l'); text(c, lab, -w * .235, w * .035, w * .098, INK, align='l'); c.restore()
        if icon: c.save(); c.translate(w * .345, yy); c.scale(max(.02, z), max(.02, z)); icon(c, 0, 0, w * .20); c.restore()
        if cr > .01: R = random.Random(i + 3); P = [(-w * .30 + w * .52 * cr * j / 8, yy + w * .004 + R.uniform(-.018, .018) * w) for j in range(9)]; line(c, P, w * .030, rgb('F0283C'))
        if ring > .01: c.new_path(); c.save(); c.translate(-w * .02, yy); c.scale(1, .30); c.arc(0, 0, w * .435, -2.6, -2.6 + 6.7 * ring); c.restore(); c.set_source_rgb(*rgb('F0283C')); c.set_line_width(w * .024); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()

def horse_side(c, x, y, s, ph=0.0, num=None):
    """Racehorse at a gallop, facing right. x,y: ground; s: nose to tail."""
    C, CD, MN = rgb('B4683E'), rgb('8A4A2C'), rgb('3A2030'); c.save(); c.translate(x, y); c.scale(s, s); lw = .020; bob = .030 * math.sin(ph * 2 + .6); c.translate(0, bob)
    def leg(hx, hy, p, far, bend):
        a = ph + p; fx = hx + .21 * math.cos(a); fy = -bob - .15 * max(0, math.sin(a)); k = joint(hx, hy, fx, fy, .22, .23, bend); v = CD if far else C; line(c, [(hx, hy), k, (fx, fy)], .078, INK); line(c, [(hx, hy), k, (fx, fy)], .046, v); rr(c, fx - .030, fy - .035, .072, .050, .012); fill_stroke(c, MN, lw * .8)
    leg(.20, -.40, .5, True, 1); leg(-.28, -.40, .2, True, -1)
    c.new_path(); c.move_to(-.36, -.56); c.curve_to(-.52, -.60, -.62, -.50 + .03 * math.sin(ph), -.70, -.40 + .05 * math.sin(ph)); c.curve_to(-.62, -.42, -.52, -.42, -.40, -.46); c.close_path(); fill_stroke(c, MN, lw)
    c.new_path(); c.move_to(.24, -.62); c.curve_to(.10, -.55, -.14, -.58, -.30, -.62); c.curve_to(-.44, -.62, -.46, -.42, -.36, -.34); c.curve_to(-.16, -.33, .06, -.28, .22, -.32); c.curve_to(.34, -.38, .34, -.52, .24, -.62); c.close_path(); fill_stroke(c, C, lw)
    c.new_path(); c.move_to(.02, -.575); c.curve_to(.14, -.66, .20, -.88, .40, -1.00); c.curve_to(.30, -.78, .30, -.66, .16, -.52); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, MN, lw)
    c.new_path(); c.move_to(.10, -.565); c.curve_to(.20, -.66, .25, -.84, .38, -.94); c.line_to(.52, -.82); c.curve_to(.42, -.72, .40, -.52, .29, -.42); c.curve_to(.22, -.38, .10, -.44, .10, -.565); c.close_path(); fillc(c, C); c.new_path(); c.move_to(.10, -.565); c.curve_to(.20, -.66, .25, -.84, .38, -.94); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke(); c.new_path(); c.move_to(.52, -.82); c.curve_to(.42, -.72, .40, -.52, .30, -.42); c.stroke()
    c.save(); c.translate(.46, -.90); c.rotate(.52); poly(c, [(-.07, -.07), (-.045, -.17), (-.005, -.07)]); fill_stroke(c, C, lw); rr(c, -.09, -.075, .30, .145, .065); fill_stroke(c, C, lw); rr(c, .12, -.062, .095, .12, .05); fill_stroke(c, mix(C, PAPER, .45), lw * .9); c.arc(.165, -.018, .010, 0, 2 * math.pi); fillc(c, INK); c.arc(.0, -.020, .017, 0, 2 * math.pi); fillc(c, INK); c.restore()
    leg(-.26, -.40, 1.2 + math.pi, False, -1); leg(.20, -.40, 1.5 + math.pi, False, 1)
    if num: c.arc(-.06, -.46, .105, 0, 2 * math.pi); fill_stroke(c, PAPER, lw * .9); text(c, num, -.06, -.405, .16, INK)
    c.restore()
def hopper(c, x, y, s, t=0, num=None, **face):
    """Him trying to run inside his sleeping bag. x,y: ground; s: height."""
    h = abs(math.sin(t)); y0 = y - s * .16 * h; r = s * .19; sq = 1 - .06 * (1 - h); c.save(); c.translate(x, y0); c.rotate(.10 * math.cos(t)); c.scale(1 / sq, sq)
    c.new_path(); c.move_to(-s * .15, -s * .62); c.curve_to(-s * .21, -s * .40, -s * .20, -s * .12, -s * .13, 0); c.line_to(s * .13, 0); c.curve_to(s * .20, -s * .12, s * .21, -s * .40, s * .15, -s * .62); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, BAG, s * .026)
    for i in range(3): yy = -s * (.12 + .15 * i); c.new_path(); c.move_to(-s * .175, yy); c.curve_to(-s * .06, yy + s * .025, s * .06, yy + s * .025, s * .175, yy); c.set_source_rgb(*BAG_D); c.set_line_width(s * .016); c.stroke()
    if num: c.arc(0, -s * .30, s * .085, 0, 2 * math.pi); fill_stroke(c, PAPER, s * .018); text(c, num, 0, -s * .255, s * .13, INK)
    rr(c, -s * .17, -s * .665, s * .34, s * .075, s * .036); fill_stroke(c, BAG_L, s * .022); face.setdefault('halo', False); head(c, 0, -s * .62 - r * .92, r, **face); [(c.arc(k * s * .10, -s * .615, s * .040, 0, 2 * math.pi), fill_stroke(c, EMBER, s * .018)) for k in (-1, 1)]; c.restore()
def burrito(c, x, y, s, t=0):
    """What he looks like to a hungry bear."""
    c.save(); c.translate(x, y); c.rotate(-.35); c.scale(s, s); rr(c, -.42, -.17, .74, .36, .16); fill_stroke(c, rgb('F0D9A8'), .030); [(oval(c, dx, dy, .030, .018, .4), fillc(c, rgb('B98A52'), .8)) for dx, dy in ((-.24, -.06), (-.10, .07), (.04, -.05), (-.30, .08), (.12, .08))]; c.new_path(); c.move_to(-.42, -.06); c.curve_to(-.30, -.02, -.20, .10, -.22, .19); c.set_source_rgb(*rgb('B98A52')); c.set_line_width(.022); c.stroke()
    rr(c, -.44, -.19, .34, .40, .06); fill_stroke(c, rgb('C9D0EE'), .028); c.save(); c.translate(.38, .01); c.rotate(.9); [(oval(c, .10 * math.cos(a), -.02 + .13 * math.sin(a), .09, .05, a), fill_stroke(c, rgb('5CB85C'), .018)) for a in (2.4, 3.1, 3.9, .1, .8)]; head(c, 0, 0, .165, mood='shock', halo=False, sun=0); c.restore(); c.restore()
def bubble(c, x, y, w, h, tail, r=46, col=PAPER, lw=13, think=False):
    """Speech bubble centred on x,y with its tail pointing at tail."""
    if think: [(c.arc(lerp(x, tail[0], v), lerp(y + h * .4, tail[1], v), q, 0, 2 * math.pi), fill_stroke(c, col, lw * .8)) for v, q in ((.50, 30), (.76, 20), (.96, 12))]
    else: a = math.atan2(tail[1] - y, tail[0] - x); bx, by = x + math.cos(a) * min(w, h) * .30, y + math.sin(a) * min(w, h) * .30; n = (-math.sin(a) * 34, math.cos(a) * 34); poly(c, [(bx + n[0], by + n[1]), tail, (bx - n[0], by - n[1])]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, col, lw)
    rr(c, x - w / 2, y - h / 2, w, h, r); fill_stroke(c, col, lw)
    if not think: poly(c, [(bx + n[0] * .72, by + n[1] * .72), (lerp(bx, tail[0], .55), lerp(by, tail[1], .55)), (bx - n[0] * .72, by - n[1] * .72)]); fillc(c, col)
