"""Set pieces for Night 9: a street of identical houses that loses its power, a front door seen from the side with both people in view, the same door from inside, a peephole, a cat called Waffles, a man in a bathrobe (as a shape and in colour), a living room in the dark and by lamplight, a wall of photos, a drawer of cat toys, a street map, a police car."""
from assets import *

def lgrad(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for p, col, a in stops: g.add_color_stop_rgba(p, *(rgb(col) if isinstance(col, str) else col), a)
    c.set_source(g)
def soft(c, x, y, a, b, col, al, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(a, b); g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); q = rgb(col) if isinstance(col, str) else col
    for p, k in ((0, 1), (.45, .55), (1, 0)): g.add_color_stop_rgba(p, *q, al * k)
    c.set_source(g); c.arc(0, 0, 1, 0, 2 * math.pi); c.fill(); c.restore()
def box(c, x, y, w, h, r, col, lw=14, ink=INK): rr(c, x, y, w, h, r); fill_stroke(c, rgb(col) if isinstance(col, str) else col, lw, ink)
def shake(t, t0, a=14, d=7, f=48): return a * math.exp(-(t - t0) * d) * math.cos((t - t0) * f) if t >= t0 else 0.0
def flakes(c, t, amt=1.0, wind=1.0, a=1.0, near=True): snow(c, t, wind, .9, a, (0, 1, 2) if near else (0, 1), 1.0 / max(.4, amt) if amt < 1 else 1.0)
NAVY = (.045, .055, .16)

# ---------- the cat ----------
CAT, CAT_D, CAT_L, CEYE = rgb('F09A45'), rgb('C66B2C'), rgb('FFE9CC'), rgb('B6F06A')
def _c(col, k, tint=(.05, .05, .15)): q = rgb(col) if isinstance(col, str) else col; return mix(mix(tint, q, .16), q, k)
def cat_head(c, x, y, r, look=(0, 0), mouth=0.0, blink=0.0, tilt=0.0, lit=1.0, eyes=0.0, ear=0.0, slit=.35, flat=0.0, smug=0.0, tag=None, hat=None):
    """Face on. eyes: how much they shine in the dark; slit: width of the pupil; flat: ears back; smug: eyelids half down."""
    q = lambda v: _c(v, lit); ink = mix((.02, .02, .06), INK, lit); lw = .085; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 1):
        c.save(); c.translate(k * .60, -.60); c.rotate(k * (.12 + .9 * flat) + .10 * ear * k); poly(c, [(-.34, .30), (k * .06, -.52), (.34, .30)]); fs(q(CAT)); poly(c, [(-.17, .20), (k * .04, -.24), (.17, .20)]); fillc(c, q('F6B7A6')); c.restore()
    head_ = lambda: (c.new_path(), c.move_to(0, -.80), c.curve_to(.52, -.82, .98, -.48, 1.0, .06), c.curve_to(1.02, .58, .58, .86, 0, .86), c.curve_to(-.58, .86, -1.02, .58, -1.0, .06), c.curve_to(-.98, -.48, -.52, -.82, 0, -.80), c.close_path())
    head_(); fs(q(CAT)); c.save(); head_(); c.clip(); [line(c, [(dx, -.90), (dx * .8, -.46 + abs(dx) * .3)], .13, q(CAT_D)) for dx in (-.26, 0, .26)]; [line(c, [(k * 1.05, yy), (k * .72, yy + .04)], .10, q(CAT_D)) for k in (-1, 1) for yy in (.04, .26, .48)]; oval(c, 0, .50, .46, .36); fillc(c, q(CAT_L)); c.restore()
    for k in (-1, 1):
        ex, ey = k * .42, -.02
        if eyes > .02: glow(c, ex, ey, .62, CEYE, .7 * eyes)
        if blink > .5: c.new_path(); c.arc(ex, ey - .06, .20, .35, 2.8); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); continue
        oval(c, ex, ey, .235, .215); fs(mix(_c(CEYE, lit), rgb('E6FFA8'), eyes), .9); oval(c, ex + look[0] * .07, ey + look[1] * .06, .21 * slit, .185); fillc(c, ink); c.arc(ex + look[0] * .07 + .05, ey + look[1] * .06 - .08, .045, 0, 2 * math.pi); fillc(c, (1, 1, 1))
        if smug > .05: c.save(); c.rectangle(ex - .3, ey - .32, .6, .20 + .16 * smug); c.clip(); oval(c, ex, ey, .25, .23); fillc(c, q(CAT)); c.restore(); line(c, [(ex - .24, ey - .12 + .16 * smug - .02), (ex + .24, ey - .12 + .16 * smug - .02)], lw * .9, ink)
    poly(c, [(-.09, .24), (.09, .24), (0, .35)]); fs(q('E8788A'), .5)
    if mouth > .05: c.new_path(); c.move_to(-.20, .40); c.curve_to(-.16, .46 + .5 * mouth, .16, .46 + .5 * mouth, .20, .40); c.close_path(); fs(q('5A1C2C'), .6); oval(c, 0, .44 + .30 * mouth, .10, .06 * mouth + .02); fillc(c, q('F08E98'))
    [(c.new_path(), c.move_to(0, .35), c.curve_to(0, .46, k * .10, .50, k * .22, .42), c.set_source_rgb(*ink), c.set_line_width(lw * .6), c.stroke()) for k in (-1, 1)]
    for k in (-1, 1):
        for i in range(3): c.new_path(); c.move_to(k * .40, .38 + .07 * i); c.line_to(k * 1.22, .28 + .16 * i); c.set_source_rgba(1, 1, 1, .20 + .65 * lit); c.set_line_width(.026); c.stroke()
    if hat: hat(c)
    c.restore()
def collar(c, x, y, w, s, lit=1.0, name=None, sw=0.0):
    """Teal collar with a round gold tag. name: letters on the tag."""
    c.new_path(); c.move_to(x - w, y - s * .10); c.curve_to(x - w * .5, y + s * .28, x + w * .5, y + s * .28, x + w, y - s * .10); c.set_line_cap(cairo.LINE_CAP_ROUND); ink = mix((.02, .02, .06), INK, lit); c.set_source_rgb(*ink); c.set_line_width(s * .34); c.stroke_preserve(); c.set_source_rgb(*_c(TEAL, lit)); c.set_line_width(s * .20); c.stroke(); c.save(); c.translate(x, y + s * .20); c.rotate(sw); c.arc(0, s * .24, s * .25, 0, 2 * math.pi); fill_stroke(c, _c(SUN, lit), s * .08, ink); c.restore()
def cat_sit(c, x, y, s, t=0, lit=1.0, wag=1.0, seed=0, lean=0.0, **face):
    """Sitting, facing us. x,y: ground; s: height to the top of the skull."""
    q = lambda v: _c(v, lit); ink = mix((.02, .02, .06), INK, lit); lw = .030; c.save(); c.translate(x, y); c.rotate(lean); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); soft(c, 0, 0, .44, .07, (0, 0, .04), .5); sw = math.sin(t * 1.9 + seed) * wag
    c.new_path(); c.move_to(.20, -.06); c.curve_to(.46, -.02, .58, -.16, .52 + .05 * sw, -.36); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, col in ((.130, ink), (.076, q(CAT))): c.set_source_rgb(*col); c.set_line_width(w); c.stroke_preserve()
    c.new_path(); line(c, [(.525 + .045 * sw, -.31), (.52 + .05 * sw, -.36)], .076, q(CAT_D))
    c.new_path(); c.move_to(-.13, -.56); c.curve_to(-.28, -.42, -.34, -.12, -.24, -.01); c.line_to(.24, -.01); c.curve_to(.34, -.12, .28, -.42, .13, -.56); c.close_path(); fill_stroke(c, q(CAT), lw, ink); [line(c, [(k * .27, yy), (k * .18, yy + .02)], .034, q(CAT_D)) for k in (-1, 1) for yy in (-.30, -.20, -.11)]; oval(c, 0, -.28, .13, .19); fillc(c, q(CAT_L))
    for k in (-1, 1): line(c, [(k * .075, -.24), (k * .07, -.05)], .12, ink); line(c, [(k * .075, -.24), (k * .07, -.05)], .076, q(CAT)); oval(c, k * .07, -.028, .075, .036); fill_stroke(c, q(CAT_L), lw * .8, ink)
    c.restore(); collar(c, x, y - s * .50, s * .15, s * .17, lit, sw=.12 * sw); cat_head(c, x, y - s * .74, s * .275, lit=lit, **face)
def cat_walk(c, x, y, s, ph=0.0, face=1, lit=1.0, eyes=0.0, tail=1.0, head_up=0.0, mouth=0.0):
    """Side view, walking. x,y: ground under the middle; s: nose to rump."""
    q = lambda v: _c(v, lit); ink = mix((.02, .02, .06), INK, lit); lw = .028; c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); soft(c, 0, 0, .5, .05, (0, 0, .04), .5); sw = .05 * math.sin(ph * .7)
    c.new_path(); c.move_to(-.36, -.38); c.curve_to(-.52, -.46, -.50, -.74 * tail, -.44 + sw, -.92 * tail)
    for w, col in ((.115, ink), (.064, q(CAT))): c.set_source_rgb(*col); c.set_line_width(w); c.stroke_preserve()
    c.new_path()
    def leg(hx, p, far): a = ph + p; fx, fy = hx + .10 * math.cos(a), -.02 - .05 * max(0, math.sin(a)); col = q(mix(CAT, CAT_D, .5 if far else 0)); line(c, [(hx, -.28), (fx, fy)], .110, ink); line(c, [(hx, -.28), (fx, fy)], .062, col); oval(c, fx + .02, fy, .048, .026); fill_stroke(c, q(CAT_L), lw * .7, ink)
    leg(.20, math.pi, True); leg(-.26, 0, True); leg(-.28, math.pi, False); leg(.24, 0, False)
    c.new_path(); c.move_to(.32, -.50); c.curve_to(.10, -.48, -.12, -.52, -.30, -.50); c.curve_to(-.44, -.48, -.46, -.26, -.34, -.22); c.curve_to(-.10, -.20, .10, -.20, .28, -.24); c.curve_to(.40, -.30, .42, -.44, .32, -.50); c.close_path(); fill_stroke(c, q(CAT), lw, ink); [line(c, [(xx, -.495), (xx - .02, -.38)], .045, q(CAT_D)) for xx in (-.24, -.12, 0, .12)]
    c.restore(); cat_head(c, x + face * s * .42, y - s * (.60 + .06 * head_up), s * .20, look=(face * 1.0, -.3 * head_up), lit=lit, eyes=eyes, mouth=mouth); collar(c, x + face * s * .37, y - s * .44, s * .075, s * .10, lit)

# ---------- the man ----------
ROBE, ROBE_D, SKIN, HAIR = rgb('7CC59A'), rgb('3F8A68'), rgb('E3A682'), rgb('C9CDDD')
def duck(c, x, y, s, k=1.0): oval(c, x, y, s, s * .62); fillc(c, _c('FFD84D', k)); c.arc(x + s * .75, y - s * .62, s * .46, 0, 2 * math.pi); fillc(c, _c('FFD84D', k)); poly(c, [(x + s * 1.1, y - s * .70), (x + s * 1.62, y - s * .54), (x + s * 1.1, y - s * .40)]); fillc(c, _c('FF7A3A', k)); c.arc(x + s * .84, y - s * .72, s * .09, 0, 2 * math.pi); fillc(c, INK)
def man_head(c, x, y, r, flat=None, mood='happy', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, ice=0.0, lit=1.0, glasses=True, hair_up=0.0, glint=0.0):
    """Bald on top, a wild tuft over each ear. As a flat shape the tufts look like horns."""
    q = (lambda v: flat) if flat else (lambda v: _c(v, lit)); ink = flat or mix((.02, .02, .06), INK, lit); lw = r * .115; fs = lambda col_, k=1.0: fill_stroke(c, col_, lw * k, ink); c.save(); c.translate(x, y); c.rotate(tilt); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 1):
        c.new_path(); P = [(.62, .32), (1.10, .30), (1.02, .02), (1.42 + .05 * hair_up, -.16), (1.16, -.34), (1.50 + .06 * hair_up, -.74 - .30 * hair_up), (1.02, -.62), (1.12 + .06 * hair_up, -1.12 - .42 * hair_up), (.66, -.74)]; c.move_to(k * r * P[0][0], r * P[0][1])
        for (a, b), (a2, b2) in zip(P, P[1:]): c.curve_to(k * r * (a + .10), r * (b - .02), k * r * (a2 + .02), r * (b2 + .16), k * r * a2, r * b2)
        c.close_path(); fs(q(mix(HAIR, (.75, .90, 1), ice)))
    c.new_path(); c.move_to(-r * .92, -r * .10); c.curve_to(-r * .96, -r * 1.12, r * .96, -r * 1.12, r * .92, -r * .10); c.curve_to(r * .96, r * .72, r * .52, r * 1.06, 0, r * 1.06); c.curve_to(-r * .52, r * 1.06, -r * .96, r * .72, -r * .92, -r * .10); c.close_path(); fs(q(mix(SKIN, rgb('9CC8F0'), .55 * ice)))
    if flat:
        if glint > .02: [(c.arc(k * r * .34, -r * .08, r * .25, 0, 2 * math.pi), fillc(c, (.80, .88, 1), .85 * glint)) for k in (-1, 1)]      # light on his glasses
        c.restore(); return
    for k in (-1, 1): oval(c, k * r * .56, r * .34, r * .16, r * .10); fillc(c, q('F08A7A'), .6)
    R = random.Random(3); [(c.arc(a * r, b * r, r * .022, 0, 2 * math.pi), fillc(c, q('8A7A78'), .8)) for a, b in [(R.uniform(-.62, .62), R.uniform(.46, .94)) for _ in range(34)] if a * a + b * b < .92 and not (abs(a) < .24 and b < .66)]      # stubble
    lx, ly = look[0] * r * .10, look[1] * r * .08
    for k in (-1, 1):
        ex, ey = k * r * .34, -r * .08
        if blink > .5 or mood == 'happy': c.new_path(); c.arc(ex, ey + r * .06, r * .13, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
        else: c.arc(ex + lx, ey + ly, r * (.105 if mood != 'shock' else .085), 0, 2 * math.pi); fillc(c, ink)
        if glasses: c.arc(ex, ey, r * .27, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .22); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .62); c.stroke()
        c.set_source_rgb(*q(HAIR)); by = -.44 if mood != 'mad' else -.34; line(c, [(k * r * .52, -r * .46), (k * r * .16, r * by)], lw * 1.5, ink); line(c, [(k * r * .52, -r * .46), (k * r * .16, r * by)], lw * .75, q(HAIR))
    if glasses: line(c, [(-r * .07, -r * .10), (r * .07, -r * .10)], lw * .62, ink)
    oval(c, lx * .8, r * .22, r * .21, r * .17); fs(q(mix(SKIN, rgb('E9776A'), .35)), .7); my = r * .58
    if talk > .08 or mood == 'shock': oval(c, 0, my, r * .15, r * (.06 + .14 * max(talk, .6 if mood == 'shock' else 0))); fs(q('5A1C2C'), .6)
    elif mood == 'mad': c.new_path(); c.arc(0, my + r * .16, r * .20, math.pi * 1.2, math.pi * 1.8); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    else: c.new_path(); c.arc(0, my - r * .18, r * .28, math.pi * .15, math.pi * .85); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    if ice > .3: [(poly(c, [(xx * r, r * .80), (xx * r + r * .10, r * .80), (xx * r + r * .05, r * (1.12 + .14 * (i % 2)))]), fillc(c, 'E3F3FF')) for i, xx in enumerate((-.34, -.16, .04, .22))]
    c.restore()
def man(c, x, y, s, flat=None, t=0, arm=None, arml=None, lit=1.0, facing=0, snowy=0.0, shiver=0.0, head_scale=1.0, hug=0.0, step=None, lean=0.0, **face):
    """Standing, robe and slippers. x,y: ground; s: height. arm, arml: hands as offsets from the shoulders in units of s. flat: one colour, a shape in the dark."""
    x += shiver * s * .008 * math.sin(t * 57); q = (lambda v: flat) if flat else (lambda v: _c(v, lit)); ink = flat or mix((.02, .02, .06), INK, lit); lw = s * .020; r = s * .115 * head_scale; sh = y - s * .74; hy = sh - r * .72; hx = x + s * .02 * facing + lean * s * .10
    for k in (-1, 1):
        dy = 0 if step is None else -s * .03 * max(0, math.sin(step + (0 if k > 0 else math.pi))); line(c, [(x + k * s * .075, y - s * .14), (x + k * s * .085, y - s * .03 + dy)], s * .085, ink); line(c, [(x + k * s * .075, y - s * .14), (x + k * s * .085, y - s * .03 + dy)], s * .050, q('9FB6E8')); fx = x + k * s * .095 + facing * s * .02; oval(c, fx, y - s * .018 + dy, s * .075, s * .036); fill_stroke(c, q('F7E9F2'), lw * .8, ink); [(oval(c, fx + dx * s, y - s * .072 + dy, s * .015, s * .040, dx * 6), fill_stroke(c, q('F7E9F2'), lw * .7, ink)) for dx in (-.026, .018)]      # bunny slippers
    def arm_(a, h, front=True):
        e = joint(*a, *h, s * .155, s * .155, 1 if a[0] > x else -1); line(c, [a, e, h], s * .115, ink); line(c, [a, e, h], s * .078, q(ROBE)); c.arc(*h, s * .042, 0, 2 * math.pi); fill_stroke(c, q(SKIN), lw * .8, ink); d = math.atan2(h[1] - e[1], h[0] - e[0]); w = (h[0] - math.cos(d) * s * .045, h[1] - math.sin(d) * s * .045); line(c, [(w[0] - math.sin(d) * s * .036, w[1] + math.cos(d) * s * .036), (w[0] + math.sin(d) * s * .036, w[1] - math.cos(d) * s * .036)], s * .030, q(ROBE_D))
    A, Bp = (x + s * .125, sh + s * .045), (x - s * .125, sh + s * .045)
    if hug > .5: arm, arml = (-.10, .17), (.10, .21)
    if arml is None: arml = (-.05, .30)
    if arm is None: arm = (.05, .30)
    c.new_path(); c.move_to(x - s * .10, sh - s * .01); c.curve_to(x - s * .22, sh + s * .02, x - s * .19, y - s * .34, x - s * .215, y - s * .115); c.curve_to(x - s * .08, y - s * .085, x + s * .08, y - s * .085, x + s * .215, y - s * .115); c.curve_to(x + s * .19, y - s * .34, x + s * .22, sh + s * .02, x + s * .10, sh - s * .01); c.close_path(); fill_stroke(c, q(ROBE), lw, ink)
    if not flat:
        c.save(); c.new_path(); c.move_to(x - s * .10, sh); c.curve_to(x - s * .22, sh + s * .02, x - s * .19, y - s * .34, x - s * .205, y - s * .12); c.line_to(x + s * .205, y - s * .12); c.curve_to(x + s * .19, y - s * .34, x + s * .22, sh + s * .02, x + s * .10, sh); c.close_path(); c.clip(); [duck(c, x + a * s, sh + b * s, s * .026, lit) for a, b in ((-.13, .12), (.12, .17), (-.12, .29), (.13, .36), (-.14, .45), (.09, .50), (-.03, .54))]; c.restore()
        poly(c, [(x - s * .055, sh - s * .005), (x + s * .055, sh - s * .005), (x + s * .004, sh + s * .22)]); fill_stroke(c, q('9FB6E8'), lw * .7, ink); line(c, [(x - s * .065, sh), (x + s * .004, sh + s * .235)], s * .034, q(ROBE_D)); line(c, [(x + s * .065, sh), (x + s * .004, sh + s * .235)], s * .034, q(ROBE_D)); line(c, [(x - s * .185, sh + s * .245), (x + s * .185, sh + s * .245)], s * .048, ink); line(c, [(x - s * .185, sh + s * .245), (x + s * .185, sh + s * .245)], s * .026, q(ROBE_D)); line(c, [(x + s * .01, sh + s * .25), (x - s * .02, sh + s * .40)], s * .030, q(ROBE_D)); line(c, [(x + s * .01, sh + s * .25), (x + s * .04, sh + s * .38)], s * .030, q(ROBE_D))
    man_head(c, hx, hy, r, flat, lit=lit, **face)
    if snowy > .02: w = r * 1.0; c.new_path(); c.move_to(hx - w * .80, hy - r * .66); c.curve_to(hx - w * .6, hy - r * (1.02 + .5 * snowy), hx + w * .6, hy - r * (1.02 + .5 * snowy), hx + w * .80, hy - r * .66); c.curve_to(hx + w * .4, hy - r * .92, hx - w * .4, hy - r * .92, hx - w * .80, hy - r * .66); c.close_path(); fill_stroke(c, mix((.45, .55, .85), (1, 1, 1), lit) if not flat else mix(flat, (.6, .7, 1), .5), lw * .6, ink)
    arm_(Bp, (Bp[0] + arml[0] * s, Bp[1] + arml[1] * s)); arm_(A, (A[0] + arm[0] * s, A[1] + arm[1] * s)); return hx, hy, r
def officer(c, x, y, s, t=0, lit=1.0, torch=0.0, look=(0, 0), talk=0.0, face=1, arm=None):
    """A police officer, friendly, in a winter coat."""
    q = lambda v: _c(v, lit); ink = mix((.02, .02, .06), INK, lit); lw = s * .020; r = s * .105; sh = y - s * .72; hx, hy = x, sh - r * .86
    for k in (-1, 1): line(c, [(x + k * s * .06, y - s * .32), (x + k * s * .07, y - s * .04)], s * .105, ink); line(c, [(x + k * s * .06, y - s * .32), (x + k * s * .07, y - s * .04)], s * .066, q('27305E')); oval(c, x + k * s * .085, y - s * .022, s * .070, s * .034); fill_stroke(c, q('20223C'), lw * .8, ink)
    rr(c, x - s * .155, sh - s * .02, s * .31, s * .43, s * .10); fill_stroke(c, q('2F4C9A'), lw, ink); line(c, [(x, sh), (x, sh + s * .39)], lw * .7, ink); line(c, [(x - s * .15, sh + s * .30), (x + s * .15, sh + s * .30)], s * .040, q('20223C')); c.save(); c.translate(x + s * .085, sh + s * .09); c.new_path(); [c.line_to(math.cos(-math.pi / 2 + i * math.pi / 5) * s * (.034 if i % 2 == 0 else .016), math.sin(-math.pi / 2 + i * math.pi / 5) * s * (.034 if i % 2 == 0 else .016)) for i in range(10)]; c.close_path(); fillc(c, q(SUN)); c.restore()
    c.arc(hx, hy, r, 0, 2 * math.pi); fill_stroke(c, q('9C6248'), lw, ink); [(c.arc(hx + k * r * .36 + look[0] * r * .1, hy + r * .10 + look[1] * r * .08, r * .10, 0, 2 * math.pi), fillc(c, ink)) for k in (-1, 1)]
    if talk > .08: oval(c, hx, hy + r * .52, r * .16, r * .06 + r * .14 * talk); fillc(c, q('5A1C2C'))
    else: c.new_path(); c.arc(hx, hy + r * .34, r * .26, math.pi * .2, math.pi * .8); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    c.new_path(); c.move_to(hx - r * 1.06, hy - r * .26); c.curve_to(hx - r * 1.25, hy - r * 1.10, hx - r * .6, hy - r * 1.42, hx, hy - r * 1.36); c.curve_to(hx + r * .6, hy - r * 1.42, hx + r * 1.25, hy - r * 1.10, hx + r * 1.06, hy - r * .26); c.close_path(); fill_stroke(c, q('2F4C9A'), lw, ink); c.new_path(); c.move_to(hx - r * 1.12, hy - r * .30); c.curve_to(hx - r * .5, hy - r * .06, hx + r * .5, hy - r * .06, hx + r * 1.12, hy - r * .30); c.curve_to(hx + r * .6, hy - r * .50, hx - r * .6, hy - r * .50, hx - r * 1.12, hy - r * .30); c.close_path(); fill_stroke(c, q('20223C'), lw * .9, ink); c.arc(hx, hy - r * .82, r * .20, 0, 2 * math.pi); fill_stroke(c, q(SUN), lw * .6, ink)
    a = (x + face * s * .13, sh + s * .06); h = (a[0] + (arm or (face * .20, .10))[0] * s, a[1] + (arm or (face * .20, .10))[1] * s); e = joint(*a, *h, s * .14, s * .14, face); line(c, [a, e, h], s * .105, ink); line(c, [a, e, h], s * .068, q('2F4C9A')); c.arc(*h, s * .040, 0, 2 * math.pi); fill_stroke(c, q('20223C'), lw * .8, ink); return h

# ---------- the street ----------
_st = {}
def street_bg(tod='night', w=1400, h=2300, hz=1010):
    """Sky, far roofs and snow. Draw at x = -160."""
    if tod in _st: return _st[tod]
    P = dict(night=(['0A0E26', '18224E', '2E3E78', '4A5C98'], '1B2450', ('5E70AE', '283566')), dark=(['04060F', '090E22', '121B3A', '1C2A52'], '0B1026', ('2C3A6E', '10172F')), dawn=(['4B5AA8', 'D77F9E', 'FFB27A', 'FFE4AE'], 'B0799E', ('FFF0E2', 'C7ADD6')))[tod]; s, c = surface(w, h); vgrad(c, [(i / 3, q) for i, q in enumerate(P[0])], 0, hz + 40, w, h); R = random.Random(4)
    for i in range(12): x = i * 130 - 60 + R.uniform(-20, 20); a, b = R.uniform(100, 150), R.uniform(150, 260); poly(c, [(x - a, hz + 30), (x - a, hz - b * .55), (x, hz - b), (x + a, hz - b * .55), (x + a, hz + 30)]); fillc(c, mix(rgb(P[1]), rgb(P[0][-1]), R.uniform(.05, .35)))
    g = cairo.LinearGradient(0, hz, 0, h); g.add_color_stop_rgb(0, *rgb(P[2][0])); g.add_color_stop_rgb(1, *rgb(P[2][1])); c.rectangle(0, hz + 20, w, h); c.set_source(g); c.fill()
    for i in range(26): v = R.random(); y = hz + 60 + (h - hz) * v; L_ = R.uniform(160, 420) * (.6 + v); x = R.uniform(-100, w); c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - 16, x + L_ * .7, y - 12, x + L_, y + 6); c.set_source_rgba(1, 1, 1, .10 if tod != 'dark' else .05); c.set_line_width(5 + 13 * v); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    _st[tod] = s; return s
def rowhouse(c, x, y, s, t=0, on=1.0, dawn=0.0, num='16', plate=0.0, door=0.0, who=None, inside=None, upstairs=None, porch=None, seed=0):
    """One of many. x,y: ground at the middle; s: width. on: lights; plate: 0 number under snow, 1 clear; door: 0..1 open; who(c, x, y, w, h) draws in the big window; inside(c) in the open door."""
    L_ = clamp(.13 + .24 * on + .87 * dawn); q = lambda v: mix(NAVY, rgb(v) if isinstance(v, str) else v, L_); ink = mix((.015, .02, .06), INK, clamp(.3 + on * .5 + dawn)); lw = .014; wn = mix(mix(rgb('0E1534'), rgb('FFCB6B'), on), rgb('A9C4E8'), .75 * dawn); sn = mix(mix(rgb('5263A6'), rgb('C9D6FF'), .5 * on), rgb('FFF7EF'), dawn); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rr(c, .20, -1.50, .11, .34, .01); fill_stroke(c, q('A35A4E'), lw, ink); rr(c, .185, -1.53, .14, .045, .01); fill_stroke(c, sn, lw, ink)
    poly(c, [(-.42, 0), (-.42, -1.04), (0, -1.46), (.42, -1.04), (.42, 0)]); fill_stroke(c, q('E9C46A'), lw, ink); [line(c, [(-.415, -.08 - .075 * i), (.415, -.08 - .075 * i)], .005, ink, .35) for i in range(13)]
    for k in (-1, 1): poly(c, [(0, -1.60), (k * .54, -1.055), (k * .47, -.985), (0, -1.455)]); fill_stroke(c, sn, lw, ink)
    c.arc(0, -1.18, .068, 0, 2 * math.pi); fill_stroke(c, wn, lw * 1.2, ink); line(c, [(-.066, -1.18), (.066, -1.18)], .009, ink); line(c, [(0, -1.246), (0, -1.114)], .009, ink)
    def window(wx, wy, w_, h_, glow_=True):
        if on > .02 and glow_: glow(c, wx, wy, .30, SUN, .34 * on)
        rr(c, wx - w_ / 2 - .022, wy - h_ / 2 - .022, w_ + .044, h_ + .044, .01); fill_stroke(c, q('FBF3E3'), lw, ink); c.rectangle(wx - w_ / 2, wy - h_ / 2, w_, h_); fillc(c, wn)
    def bars(wx, wy, w_, h_): c.rectangle(wx - w_ / 2, wy - h_ / 2, w_, h_); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke(); line(c, [(wx, wy - h_ / 2), (wx, wy + h_ / 2)], .010, ink); line(c, [(wx - w_ / 2, wy), (wx + w_ / 2, wy)], .010, ink); rr(c, wx - w_ / 2 - .035, wy + h_ / 2 + .012, w_ + .07, .030, .012); fill_stroke(c, sn, lw * .8, ink)
    for wx in (-.20, .20): window(wx, -.80, .17, .21); bars(wx, -.80, .17, .21)
    window(.19, -.36, .30, .30)
    if who: c.save(); c.rectangle(.04, -.51, .30, .30); c.clip(); c.scale(1 / s, 1 / s); who(c, .19 * s, -.36 * s, .30 * s, .30 * s); c.restore(); c.rectangle(.04, -.51, .30, .30); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke(); rr(c, .005, -.198, .37, .030, .012); fill_stroke(c, sn, lw * .8, ink)
    else: bars(.19, -.36, .30, .30)
    rr(c, -.335, -.545, .25, .545, .012); fill_stroke(c, q('FBF3E3'), lw, ink); c.rectangle(-.310, -.52, .20, .52); fill_stroke(c, mix((.02, .025, .07), rgb('FFCB6B'), .9 * on * door), lw * .8, ink)
    if inside: c.save(); c.rectangle(-.303, -.513, .186, .513); c.clip(); c.scale(1 / s, 1 / s); inside(c); c.restore()
    if door < .98:
        w_ = .20 * math.cos(door * 1.3); sk = .045 * math.sin(door * 1.3); poly(c, [(-.310, -.52), (-.310 + w_, -.52 - sk), (-.310 + w_, sk), (-.310, 0)]); fill_stroke(c, q('2E5FA8'), lw, ink)
        if door < .5: rr(c, -.272, -.46, .124 * math.cos(door * 1.3), .20, .05); fill_stroke(c, mix(wn, (1, 1, 1), .18 * dawn), lw * .8, ink); c.arc(-.135, -.23, .010, 0, 2 * math.pi); fill_stroke(c, q(SUN), lw * .4, ink)
    # number plate and porch lamp
    rr(c, -.100, -.705, .200, .140, .014); fill_stroke(c, q('FBF3E3'), lw * .9, ink)
    if plate > .02: c.save(); c.rectangle(-.10, -.705, .200, .140); c.clip(); text(c, num, .0, -.590, .128, mix(NAVY, INK, L_)); c.restore()
    if plate < .98: d = .11 * plate; c.new_path(); c.move_to(-.088, -.600 + d * 6); c.curve_to(-.128, -.700 + d * 6, -.10, -.742 + d * 6, .0, -.738 + d * 6); c.curve_to(.10, -.742 + d * 6, .128, -.700 + d * 6, .086, -.612 + d * 6); c.curve_to(.06, -.580 + d * 6, .04, -.612 + d * 6, .015, -.590 + d * 6); c.curve_to(-.02, -.572 + d * 6, -.05, -.612 + d * 6, -.088, -.600 + d * 6); c.close_path(); fill_stroke(c, sn, lw * .8, ink)
    line(c, [(-.385, -.44), (-.365, -.44)], .012, ink); rr(c, -.400, -.45, .034, .062, .008); fill_stroke(c, mix(q('8A8FB0'), rgb('FFF0B0'), on), lw * .7, ink)
    if on > .02: glow(c, -.383, -.42, .17, SUN_L, .6 * on)
    rr(c, -.36, -.028, .30, .045, .012); fill_stroke(c, sn, lw, ink)
    if porch: c.scale(1 / s, 1 / s); porch(c)
    c.restore()
def lamp_post(c, x, y, s, on=1.0, dawn=0.0):
    ink = mix((.015, .02, .06), INK, clamp(.3 + on + dawn)); q = mix(NAVY, rgb('5A6188'), .3 + .4 * on + .3 * dawn); line(c, [(x, y), (x, y - s)], s * .040, ink); line(c, [(x, y), (x, y - s)], s * .020, q); c.new_path(); c.move_to(x, y - s); c.curve_to(x, y - s * 1.10, x + s * .10, y - s * 1.12, x + s * .18, y - s * 1.10); c.set_source_rgb(*ink); c.set_line_width(s * .036); c.stroke()
    if on > .02: lx, ly = x + s * .20, y - s * 1.08; lgrad(c, lx, ly, lx, y, ((0, 'FFE3A0', .50 * on), (1, 'FFE3A0', 0))); poly(c, [(lx - s * .04, ly), (lx + s * .04, ly), (lx + s * .34, y), (lx - s * .34, y)]); c.fill(); glow(c, lx, ly, s * .42, SUN_L, .9 * on)
    rr(c, x + s * .13, y - s * 1.125, s * .14, s * .055, s * .02); fill_stroke(c, mix(q, rgb('FFF3C0'), on), s * .014, ink)
def police_car(c, x, y, s, t=0, flash=1.0):
    """The kit's car in black and white, with a light bar."""
    car(c, x, y, s, 0, 0, .25, 0, 0, None, t, None, rgb('F4F2FA'), False, False); k = s / 1000; c.save(); c.translate(x - s / 2, y); c.scale(k, k); c.rectangle(372, -300, 250, 180); fillc(c, '232B52'); c.rectangle(372, -300, 250, 180); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); text(c, 'POLICE', 497, -186, 74, PAPER); b = math.sin(t * 13) > 0
    for i, col in enumerate((rgb('FF3B4E'), rgb('4B8CFF'))): on = (b if i == 0 else not b) * flash; xx = 300 + 100 * i; rr(c, xx, -536, 96, 48, 14); fill_stroke(c, mix(mix(col, INK, .45), col, on), 11); glow(c, xx + 48, -512, 330, col, .75 * on)
    c.restore()

# ---------- the door from the side: outside on the left, inside on the right ----------
DGY = 1222          # floor line
_dc = {}
def doorcut(c, t, knock=0.0, out=None, in_=None, lit=.0, dawn=0.0, amt=1.0, back=False):
    """knock: how hard the door is being hit right now (-1..1)."""
    key = ('cut', round(lit, 2), round(dawn, 2), back)
    if key not in _dc:
        s, q = surface(W + 200, H + 200); q.translate(100, 100); lgrad(q, 0, -100, 0, DGY, ((0, '070B1E', 1), (.6, '14204A', 1), (1, '2B3C74', 1))); q.rectangle(-100, -100, 640, H + 200); q.fill(); R = random.Random(2)
        for i in range(5): x0 = -120 + i * 150; h_ = 260 + 70 * ((i * 3) % 4); poly(q, [(x0, DGY), (x0, DGY - h_), (x0 + 75, DGY - h_ - 90), (x0 + 150, DGY - h_), (x0 + 150, DGY)]); fillc(q, mix(rgb('0C1432'), rgb('1C2A58'), .3 * (i % 3)))
        lgrad(q, 0, DGY, 0, H, ((0, '6F82C4', 1), (1, '1B2450', 1))); q.new_path(); q.move_to(-100, H + 100); q.line_to(-100, DGY - 40); q.curve_to(80, DGY - 70, 200, DGY + 6, 300, DGY + 2); q.line_to(540, DGY); q.line_to(540, H + 100); q.close_path(); q.fill(); W1 = _c('3F7F6C', .30 + .7 * lit, (.03, .05, .08)); W2 = _c('2C5F55', .30 + .7 * lit, (.03, .05, .08)); q.rectangle(540, -100, 700, DGY + 100); q.set_source_rgb(*W1); q.fill()
        for i in range(9): q.rectangle(590 + i * 84, -100, 42, DGY + 100); fillc(q, W2)
        for i in range(8):
            for j in range(13): x0, y0 = 611 + i * 84, 60 + j * 92 + 46 * (i % 2); oval(q, x0, y0, 9, 17, .5); fillc(q, mix(W1, (1, 1, 1), .10))
        q.rectangle(540, DGY - 150, 700, 150); q.set_source_rgb(*_c('E7DCC8', .26 + .7 * lit)); q.fill(); line(q, [(540, DGY - 150), (1240, DGY - 150)], 16, INK); [line(q, [(620 + i * 90, DGY - 140), (620 + i * 90, DGY)], 7, INK, .4) for i in range(7)]
        q.rectangle(540, DGY, 700, H); q.set_source_rgb(*_c('9A6240', .24 + .7 * lit)); q.fill(); line(q, [(540, DGY), (1240, DGY)], 16, INK); [line(q, [(560, DGY + 60 + 84 * i), (1240, DGY + 60 + 84 * i)], 7, INK, .4) for i in range(8)]
        q.rectangle(540, -100, 700, 390); q.set_source_rgb(*_c('CFC6D8', .14 + .5 * lit)); q.fill(); line(q, [(540, 290), (1240, 290)], 18, INK)
        # wall above the door, porch roof with icicles, porch floor
        q.rectangle(478, -100, 124, 640); q.set_source_rgb(*_c('E9C46A', .22 + .6 * lit + .3 * dawn)); q.fill(); line(q, [(478, -100), (478, 540)], 16, INK); line(q, [(602, -100), (602, 540)], 16, INK); line(q, [(470, 540), (610, 540)], 16, INK); poly(q, [(486, 420), (150, 486), (150, 526), (486, 486)]); q.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(q, _c('4A5C98', .5 + .4 * lit), 15); q.new_path(); q.move_to(486, 402); q.curve_to(380, 372, 220, 420, 128, 470); q.curve_to(120, 500, 150, 496, 170, 492); q.line_to(486, 428); q.close_path(); fill_stroke(q, rgb('A9B8EA'), 13)
        for i in range(8): x0 = 172 + i * 40; L_ = 34 + 26 * ((i * 5) % 4); poly(q, [(x0 - 9, 522 - (x0 - 150) * .118), (x0 + 9, 520 - (x0 - 150) * .118), (x0, 522 - (x0 - 150) * .118 + L_)]); fill_stroke(q, rgb('BFD6FF'), 6)
        rr(q, 60, DGY - 6, 424, 60, 12); fill_stroke(q, rgb('8FA0DA'), 15); _dc[key] = s
    blit(c, _dc[key], -100, -100); c.save(); c.rectangle(-200, -200, 678, H + 400); c.clip(); flakes(c, t, 1, 1.5, .8 * amt, near=False)
    if out: out(c)
    c.restore(); c.save(); c.rectangle(-200, -200, 678, H + 400); c.clip(); snow(c, t, 1.6, .9, .7 * amt, (2,)); c.restore()
    if in_: in_(c)
    d = 11 * knock; poly(c, [(520 + d * .3, 548), (560 + d * .3, 548), (560 + d, DGY - 4), (520 + d, DGY - 4)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, _c('2E5FA8', .42 + .5 * lit), 15); c.arc(582 + d, 900, 20, 0, 2 * math.pi); fill_stroke(c, _c(SUN, .5 + .5 * lit), 11); c.arc(500 + d, 900, 20, 0, 2 * math.pi); fill_stroke(c, _c(SUN, .4 + .5 * lit), 11)
    if abs(knock) > .15: [line(c, [(478 - 16 - 34 * abs(knock) * j, 790 + sd * (26 + 34 * j)), (478 - 44 - 60 * abs(knock) * j, 790 + sd * (40 + 52 * j))], 11, PAPER, min(1, abs(knock) * 1.6)) for sd in (-1, 1) for j in (1, 2)]

# ---------- the same door from inside ----------
def hallway(c, t, lit=0.0, dawn=0.0):
    key = ('hall', round(lit, 2), round(dawn, 2))
    if key not in _dc:
        s, q = surface(W + 200, H + 200); q.translate(100, 100); W1 = _c('3F7F6C', .30 + .7 * lit, (.03, .05, .08)); W2 = _c('2C5F55', .30 + .7 * lit, (.03, .05, .08)); q.set_source_rgb(*W1); q.paint()
        for i in range(-2, 15): q.rectangle(i * 96, -100, 48, H + 200); fillc(q, W2)
        for i in range(-1, 14):
            for j in range(16): oval(q, 24 + i * 96, j * 100 + 50 * (i % 2), 10, 19, .5); fillc(q, mix(W1, (1, 1, 1), .10))
        q.rectangle(-100, 1230, W + 200, 900); q.set_source_rgb(*_c('9A6240', .24 + .7 * lit)); q.fill(); line(q, [(-100, 1230), (W + 100, 1230)], 18, INK); [line(q, [(-100, 1310 + 100 * i), (W + 100, 1310 + 100 * i)], 8, INK, .4) for i in range(7)]; _dc[key] = s
    blit(c, _dc[key], -100, -100)
def front_door(c, t, lit=0.0, knock=0.0, shape=None, chain=1.0, bolt=1.0, light_=.55, x=540, y=1230, panels=True, keys_=True, glassh=None):
    """Door with a frosted window. shape(c) draws what stands behind the glass; chain and bolt: 0 open, 1 on."""
    q = lambda v: _c(v, .34 + .66 * lit); d = 8 * knock; box(c, x - 268, y - 940, 536, 950, 10, q('E7DCC8'), 18); c.save(); c.translate(d, 0); box(c, x - 226, y - 900, 452, 896, 8, q('2E5FA8'), 18)
    gx, gy, gw, gh = x - 150, y - 836, 300, 420; rr(c, gx - 22, gy - 22, gw + 44, gh + 44, 40); fill_stroke(c, q('244C88'), 14); c.save(); rr(c, gx, gy, gw, gh, 28); c.clip(); lgrad(c, 0, gy, 0, gy + gh, ((0, mix(rgb('22315F'), rgb('7E95D8'), light_), 1), (1, mix(rgb('2C3E74'), rgb('A9BCEB'), light_), 1))); c.paint(); flakes(c, t, 1, 1.4, .5, near=False)
    if shape: shape(c)
    R = random.Random(5); [soft(c, gx + R.uniform(0, gw), gy + R.uniform(0, gh), R.uniform(20, 60), R.uniform(12, 40), (1, 1, 1), .10) for _ in range(16)]; [line(c, [(gx + i * 25, gy - 10), (gx + i * 25, gy + gh + 10)], 3, (1, 1, 1), .10) for i in range(1, 12)]; c.restore(); rr(c, gx, gy, gw, gh, 28); c.set_source_rgb(*INK); c.set_line_width(15); c.stroke()
    if panels: [(rr(c, x - 160 + 170 * i, y - 350, 150, 280, 14), fill_stroke(c, q('244C88'), 12)) for i in (0, 1)]; rr(c, x - 78, y - 392, 156, 26, 8); fill_stroke(c, q('C9A24A'), 10)
    c.arc(x + 178, y - 390, 32, 0, 2 * math.pi); fill_stroke(c, q(SUN), 15); rr(c, x + 146, y - 520, 64, 64, 14); fill_stroke(c, q('C9CFE6'), 13); c.save(); c.translate(x + 178, y - 488); c.rotate(math.pi / 2 * (1 - bolt)); rr(c, -9, -26, 18, 52, 8); fill_stroke(c, q('5A6188'), 9); c.restore(); c.restore()
    rr(c, x + 232, y - 640, 66, 34, 8); fill_stroke(c, q('C9CFE6'), 11)          # chain plate on the frame
    cx0, cy0 = x + 176 + d, y - 610; box(c, cx0 - 40, cy0 - 14, 80, 28, 8, q('C9CFE6'), 11); P = [(lerp(cx0, x + 262, i / 8), lerp(cy0, y - 623, i / 8) + (34 + 9 * abs(knock)) * 4 * (i / 8) * (1 - i / 8)) for i in range(9)] if chain > .5 else [(x + 262 + 5 * math.sin(t * 5 + i * .5), y - 623 + i * 20) for i in range(9)]
    for i in range(8): (ax, ay), (bx, by) = P[i], P[i + 1]; line(c, [(ax, ay), (bx, by)], 17, INK); line(c, [(ax, ay), (bx, by)], 8, q('E8ECFF'))
def coats(c, lit=0.0, x=110, y=430):
    """Coat hooks: a coat three sizes too big, a leash for a cat, and a ring of keys."""
    q = lambda v: _c(v, .34 + .66 * lit); box(c, x - 150, y - 30, 250, 44, 10, q('9A6240'), 14); [(c.arc(x + dx, y + 24, 13, 0, 2 * math.pi), fill_stroke(c, q(SUN), 9)) for dx in (-90, 40)]; c.new_path(); c.move_to(x - 170, y + 60); c.curve_to(x - 130, y + 10, x - 50, y + 10, x - 10, y + 60); c.line_to(x + 30, y + 620); c.line_to(x - 220, y + 620); c.close_path(); fill_stroke(c, q('7A4F8E'), 17); line(c, [(x - 92, y + 40), (x - 96, y + 610)], 9, INK); [(c.arc(x - 70, y + 170 + 120 * i, 13, 0, 2 * math.pi), fill_stroke(c, q(PAPER), 8)) for i in range(3)]
def catkeys(c, x, y, s, lit=0.0, sw=0.0):
    """House keys on a hook, with a cat for a key ring."""
    q = lambda v: _c(v, .40 + .60 * lit); c.save(); c.translate(x, y); c.arc(0, 0, s * .12, 0, 2 * math.pi); fill_stroke(c, q(SUN), s * .07); c.rotate(sw); c.arc(0, s * .34, s * .24, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(s * .13); c.stroke_preserve(); c.set_source_rgb(*q('E8ECFF')); c.set_line_width(s * .06); c.stroke()
    for a in (-.35, .30): c.save(); c.translate(0, s * .56); c.rotate(a); c.arc(0, s * .12, s * .15, 0, 2 * math.pi); fill_stroke(c, q('C9A24A'), s * .06); line(c, [(0, s * .24), (0, s * .80)], s * .16, INK); line(c, [(0, s * .24), (0, s * .80)], s * .08, q('C9A24A')); line(c, [(0, s * .62), (s * .13, s * .62)], s * .09, q('C9A24A')); c.restore()
    cat_head(c, s * .02, s * .78, s * .24, lit=.40 + .60 * lit); c.restore()
def peephole(c, t, scene, z=1.0):
    """Everything black but a round, bulging view."""
    r = 452 * z; c.set_source_rgb(.012, .014, .04); c.paint(); c.save(); c.arc(CX, 720, r, 0, 2 * math.pi); c.clip(); lgrad(c, 0, 260, 0, 1180, ((0, '0A1230', 1), (.6, '2C3E78', 1), (1, '6072B4', 1))); c.paint()
    for i in range(7): c.new_path(); c.arc(CX, 720 - 1500, 1500 + 130 + 62 * i + 9 * i * i, .9, 2.24); c.set_source_rgba(.04, .06, .20, .55); c.set_line_width(9); c.stroke()
    for sd in (-1, 1): c.new_path(); c.arc(CX - sd * 900, 720, 900 + 330, -.5 if sd > 0 else math.pi - .5, .5 if sd > 0 else math.pi + .5); c.set_source_rgb(*rgb('1B2654')); c.set_line_width(56); c.stroke()
    scene(c); snow(c, t, 1.4, .9, .9, (0, 1)); g = cairo.RadialGradient(CX, 720, r * .55, CX, 720, r); g.add_color_stop_rgba(0, .01, .01, .04, 0); g.add_color_stop_rgba(1, .01, .01, .04, .86); c.set_source(g); c.paint(); soft(c, CX - r * .42, 720 - r * .55, r * .30, r * .13, (1, 1, 1), .20, -.6); c.restore(); c.arc(CX, 720, r, 0, 2 * math.pi); c.set_source_rgb(*rgb('C9A24A')); c.set_line_width(26); c.stroke(); c.arc(CX, 720, r + 16, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()

# ---------- the living room ----------
def table_lamp(c, x, y, s, on=0.0, t=0.0, lit=0.0, chain_=0.0):
    """x,y: foot of the lamp; s: height."""
    k = clamp(.36 + .64 * max(on, lit)); q = lambda v: _c(v, k)
    if on > .02: glow(c, x, y - s * .70, s * 2.6, rgb('FFC65C'), .62 * on)
    c.new_path(); c.move_to(x - s * .05, y - s * .46); c.curve_to(x - s * .22, y - s * .34, x - s * .20, y - s * .10, x - s * .12, y); c.line_to(x + s * .12, y); c.curve_to(x + s * .20, y - s * .10, x + s * .22, y - s * .34, x + s * .05, y - s * .46); c.close_path(); fill_stroke(c, q('3E8E9A'), s * .035); line(c, [(x, y - s * .60), (x, y - s * .46)], s * .07, INK); poly(c, [(x - s * .17, y - s * 1.0), (x + s * .17, y - s * 1.0), (x + s * .32, y - s * .56), (x - s * .32, y - s * .56)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(q('F0DDB0'), rgb('FFF0B8'), on), s * .035)
    [line(c, [(x + a * s * .17, y - s * .99), (x + a * s * .32, y - s * .57)], s * .012, INK, .35) for a in (-.5, 0, .5)]; cy = y - s * .30 + s * .06 * chain_; line(c, [(x + s * .14, y - s * .56), (x + s * .14, cy)], s * .020, INK); c.arc(x + s * .14, cy, s * .026, 0, 2 * math.pi); fill_stroke(c, q(SUN), s * .014)
FR = ((-60, 250, 250, 200, 'xmas'), (232, 214, 210, 256, 'boat'), (486, 250, 262, 196, 'bday'), (792, 210, 220, 268, 'house'), (40, 516, 210, 170, 'bow'), (296, 520, 236, 176, 'beach'), (580, 500, 190, 214, 'head'), (818, 528, 230, 176, 'nap'))
def living(c, t, k=0.0, dawn=0.0, frames=True, own=False, him=None, cat=None, lampx=950, lamp_on=None, win=True):
    """Couch, lamp, window, a wall of frames. k: light in the room; own: the same room next door, with his things."""
    f = clamp(.17 + .83 * k + .35 * dawn); q = lambda v, a=1.0: _c(v, f * a, (.035, .045, .13)); g = cairo.RadialGradient(lampx, 900, 60, lampx - 200, 900, 1300); g.add_color_stop_rgb(0, *q('7FB0A0' if not own else 'B08FC0')); g.add_color_stop_rgb(1, *q('3F7F6C' if not own else '70528C', .8)); c.set_source(g); c.paint()
    for i in range(-4, 17): c.rectangle(i * 100, -100, 50, 1330); fillc(c, (0, .02, .05), .10)
    if frames and not own: [photo(c, x, y, w, h, kind, t, f) for x, y, w, h, kind in FR]
    if own:
        box(c, 330, 236, 420, 300, 14, q('E7DCC8'), 18); c.save(); c.rectangle(352, 258, 376, 256); c.clip(); lgrad(c, 0, 258, 0, 514, ((0, q('5B2E86'), 1), (.7, q('FF9660'), 1), (1, q('FFD88A'), 1))); c.paint(); c.arc(540, 500, 80, math.pi, 2 * math.pi); fillc(c, q('FFF1B8')); [line(c, [(540 + math.cos(a) * 104, 500 + math.sin(a) * 104), (540 + math.cos(a) * 146, 500 + math.sin(a) * 146)], 13, q('FFF1B8')) for a in [-math.pi * i / 8 for i in range(1, 8)]]; c.restore()
        box(c, 230, 600, 620, 34, 10, q('9A6240'), 14); [(c.save(), c.translate(330 + 210 * i, 740), cap(c, 74, 9, True, _c(EMBER, clamp(f * 1.1), (.05, .03, .10))), c.restore()) for i in range(3)]
    c.rectangle(-400, 1230, W + 800, 900); c.set_source_rgb(*q('9A6240', .8)); c.fill(); line(c, [(-400, 1230), (W + 400, 1230)], 18, INK); [line(c, [(-400, 1330 + 110 * i), (W + 400, 1330 + 110 * i)], 8, INK, .35) for i in range(6)]
    # couch
    CO = ('D8694F' if not own else '4F78D8'); box(c, 40, 800, 780, 330, 90, q(CO, .92), 22); [(rr(c, 84 + 350 * i, 836, 342, 250, 50), fill_stroke(c, q(CO), 14)) for i in (0, 1)]
    c.save(); c.rectangle(-200, -200, W + 400, 1380); c.clip(); him(c) if him else None; cat(c) if cat else None; c.restore()
    box(c, 70, 1060, 720, 170, 50, q(CO), 22); line(c, [(430, 1070), (430, 1190)], 11, INK); [(box(c, x0, 930, 130, 320, 60, q(CO, .95), 22)) for x0 in (-20, 750)]; [(box(c, x0, 1240, 50, 50, 10, q('5A3A2E'), 14)) for x0 in (30, 790)]
    box(c, lampx - 110, 1010, 230, 34, 10, q('9A6240'), 16); [line(c, [(lampx + dx, 1050), (lampx + dx * 1.1, 1270)], 28, INK) or line(c, [(lampx + dx, 1050), (lampx + dx * 1.1, 1270)], 12, q('9A6240')) for dx in (-76, 86)]; table_lamp(c, lampx, 1008, 330, k if lamp_on is None else lamp_on, t, f)
def photo(c, x, y, w, h, kind, t=0, lit=1.0, big=False):
    """One framed picture. In the dark only the glass shows."""
    q = lambda v: _c(v, lit, (.035, .045, .13)); fw = 20 if not big else 40; COL = dict(xmas='B8863C', boat='5A3A2E', bday='E7DCC8', house='2E5FA8', bow='C9A24A', beach='E7DCC8', head='5A3A2E', nap='B8863C'); box(c, x - fw, y - fw, w + 2 * fw, h + 2 * fw, 8, q(COL[kind]), 13 if not big else 22); c.save(); c.rectangle(x, y, w, h); c.clip(); v = clamp((lit - .30) / .5)
    if v > .01:
        c.save(); s = min(w, h * 1.1); cx, by = x + w / 2, y + h
        def bg(a, b): lgrad(c, 0, y, 0, y + h, ((0, a, 1), (1, b, 1))); c.paint()
        def jumper(px, col, st, r): c.new_path(); c.move_to(px - r * 1.5, by + 20); c.curve_to(px - r * 1.5, by - r * 1.0, px - r * .7, by - r * 1.35, px, by - r * 1.35); c.curve_to(px + r * .7, by - r * 1.35, px + r * 1.5, by - r * 1.0, px + r * 1.5, by + 20); c.close_path(); fill_stroke(c, rgb(col), r * .11); [line(c, [(px - r * 1.3 + i * r * .37, by - r * (.55 if i % 2 else .30)), (px - r * 1.3 + (i + 1) * r * .37, by - r * (.30 if i % 2 else .55))], r * .10, rgb(st)) for i in range(7)] if st else None
        r = s * .20
        if kind == 'xmas': bg('2A6B52', '123A34'); xtree(c, x + w * .16, by, h * .85, 1, 0); jumper(cx + s * .10, 'D8364A', 'FFF6E9', r); man_head(c, cx + s * .10, by - r * 2.1, r, mood='happy'); cat_sit(c, x + w * .80, by + 4, s * .56, 0, lit=1, wag=0, smug=.4); poly(c, [(x + w * .68, by - s * .24), (x + w * .92, by - s * .24), (x + w * .90, by - s * .06), (x + w * .70, by - s * .06)]); fill_stroke(c, rgb('D8364A'), s * .018)
        elif kind == 'boat': bg('9FD3F0', '3C86B8'); c.arc(x + w * .8, y + h * .18, s * .10, 0, 2 * math.pi); fillc(c, 'FFF1B8'); jumper(cx - s * .08, 'F6C23A', None, r); man_head(c, cx - s * .08, by - r * 2.2, r, mood='happy'); cat_head(c, x + w * .78, by - s * .26, s * .15, smug=.3); poly(c, [(x - 10, by - s * .20), (x + w + 10, by - s * .20), (x + w * .9, by + 30), (x + w * .1, by + 30)]); fill_stroke(c, rgb('9A6240'), s * .022); line(c, [(cx + s * .16, by - s * .24), (cx + s * .30, y + h * .20)], s * .022, INK); oval(c, cx + s * .30, y + h * .32, s * .05, s * .028, .4); fill_stroke(c, rgb('8FD0FF'), s * .012)
        elif kind == 'bday': bg('F2A7B8', 'C96A92'); [(c.arc(x + w * a, y + h * b, s * .07, 0, 2 * math.pi), fill_stroke(c, rgb(col), s * .012)) for a, b, col in ((.10, .20, '5CF08A'), (.24, .12, 'FFC23D'), (.90, .18, '6C8DEB'))]; jumper(cx - s * .12, '3FA7A0', None, r); man_head(c, cx - s * .12, by - r * 2.15, r, mood='happy'); poly(c, [(cx - s * .12 - r * .5, by - r * 2.95), (cx - s * .12 + r * .5, by - r * 2.95), (cx - s * .12, by - r * 4.0)]); fill_stroke(c, SUN, s * .016); cat_head(c, x + w * .76, by - s * .26, s * .19, tilt=.08); poly(c, [(x + w * .76 - s * .07, by - s * .42), (x + w * .76 + s * .07, by - s * .42), (x + w * .76, by - s * .62)]); fill_stroke(c, EMBER, s * .014)
        elif kind == 'house': bg('BFE0F5', 'EAF6FF'); rowhouse(c, cx - w * .02, by - h * .10, w * 1.18, 0, 0, 1.0, '16', 1.0); c.rectangle(x, by - h * .10, w, h * .2); fillc(c, '7CC47F'); man(c, x + w * .66, by - 2, h * .56, mood='happy', arm=(.12, -.10)); cat_sit(c, x + w * .28, by - 2, h * .26, 0, wag=0)
        elif kind == 'bow': bg('8D549F', '4A2C60'); cat_sit(c, cx, by + s * .30, s * 1.05, 0, wag=0, smug=.7); [poly(c, [(cx, by - s * .24), (cx + k * s * .13, by - s * .32), (cx + k * s * .13, by - s * .15)]) or fill_stroke(c, EMBER, s * .014) for k in (-1, 1)]
        elif kind == 'beach': bg('7FD0F0', 'F6DFA0'); jumper(cx - s * .14, 'FF7A5A', 'FFE08A', r); man_head(c, cx - s * .14, by - r * 2.1, r, mood='happy', glasses=False); [oval(c, cx - s * .14 + k * r * .34, by - r * 2.16, r * .27, r * .20) or fillc(c, INK) for k in (-1, 1)]; line(c, [(cx - s * .14 - r * .5, by - r * 2.2), (cx - s * .14 + r * .5, by - r * 2.2)], r * .10, INK); cat_head(c, x + w * .76, by - s * .24, s * .19); [oval(c, x + w * .76 + k * s * .08, by - s * .245, s * .055, s * .042) or fillc(c, INK) for k in (-1, 1)]; line(c, [(x + w * .76 - s * .1, by - s * .25), (x + w * .76 + s * .1, by - s * .25)], s * .018, INK)
        elif kind == 'head': bg('FFD27A', 'F09A45'); jumper(cx, '35427E', None, r * 1.05); man_head(c, cx, by - r * 2.0, r * 1.05, mood='happy', look=(0, -1)); cat_head(c, cx, by - r * 3.62, r * .95, smug=1.0)
        else: bg('4F78D8', '27356F'); c.new_path(); c.move_to(x - 10, by + 10); c.curve_to(x + w * .2, by - h * .5, x + w * .8, by - h * .5, x + w + 10, by + 10); c.close_path(); fill_stroke(c, rgb('C98BD6'), s * .02); man_head(c, x + w * .34, by - h * .50, r, tilt=-.5, blink=1, mood='calm'); cat_head(c, x + w * .72, by - h * .48, s * .19, blink=1, tilt=.3)
        c.restore()
    c.set_source_rgba(.02, .03, .10, .92 * (1 - v)); c.paint(); poly(c, [(x + w * .10, y), (x + w * .34, y), (x + w * .06, y + h), (x - w * .18, y + h)]); fillc(c, (1, 1, 1), .10); c.restore(); c.rectangle(x, y, w, h); c.set_source_rgb(*INK); c.set_line_width(8 if not big else 14); c.stroke()

# ---------- small things ----------
def mitt(c, x, y, s, rot=0.0, flip=1, col=TEAL):
    c.save(); c.translate(x, y); c.scale(flip, 1); c.rotate(rot); c.scale(s, s); rr(c, -130, 180, 260, 1500, 60); fill_stroke(c, col, 22); rr(c, -110, 118, 220, 92, 40); fill_stroke(c, PAPER, 20); c.save(); c.scale(.82, 1); c.arc(0, 0, 150, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 22); c.save(); c.translate(-108, -30); c.rotate(-.55); rr(c, -42, -92, 84, 150, 42); c.restore(); fill_stroke(c, EMBER, 20); c.restore()
def candle8(c, x, y, s, t, f=1.0, tall=1.0):
    """x,y: foot; f: flame."""
    rr(c, x - s * .30, y - s * .10, s * .60, s * .13, s * .05); fill_stroke(c, rgb('C9A24A'), s * .035); rr(c, x - s * .13, y - s * .74, s * .26, s * .66, s * .05); fill_stroke(c, PAPER, s * .035); line(c, [(x, y - s * .74), (x, y - s * .82)], s * .03, INK)
    if f > .02:
        h = s * .42 * tall * (1 + .08 * noise(t * 2)); w = s * .13 * (1 + .5 * (tall - 1) * .5); fy = y - s * .80; glow(c, x, fy - h * .5, s * 1.9 * (.6 + .4 * tall), rgb('FFB347'), .7 * f)
        for k, col in ((1, EMBER), (.66, SUN), (.34, rgb('FFF6D8'))): c.new_path(); c.move_to(x, fy + h * .04); c.curve_to(x - w * 1.5 * k, fy - h * .18 * k, x - w * .8 * k, fy - h * .62 * k, x + w * .3 * math.sin(t * 9), fy - h * k); c.curve_to(x + w * .9 * k, fy - h * .60 * k, x + w * 1.5 * k, fy - h * .18 * k, x, fy + h * .04); c.close_path(); fillc(c, col, f)
def toy_mouse(c, x, y, s, rot=0.0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.new_path(); c.move_to(-.5, .06); c.curve_to(-.8, .10, -.9, -.2, -1.1, -.06); c.set_source_rgb(*INK); c.set_line_width(.07); c.stroke(); c.new_path(); c.move_to(.62, .08); c.curve_to(.3, -.42, -.5, -.42, -.52, .10); c.curve_to(-.5, .34, .4, .34, .62, .08); c.close_path(); fill_stroke(c, rgb('AEB6D6'), .07); c.arc(.10, -.22, .16, 0, 2 * math.pi); fill_stroke(c, rgb('F6B7A6'), .06); c.arc(.36, -.02, .045, 0, 2 * math.pi); fillc(c, INK); c.arc(.62, .08, .06, 0, 2 * math.pi); fillc(c, rgb('E8788A')); c.restore()
def yarn(c, x, y, r, col='F2578A'): c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, rgb(col), r * .11); c.save(); c.arc(x, y, r * .95, 0, 2 * math.pi); c.clip(); [(c.new_path(), c.arc(x + a * r, y + b * r, r * q, 0, 2 * math.pi), c.set_source_rgba(*mix(rgb(col), INK, .35), .8), c.set_line_width(r * .07), c.stroke()) for a, b in ((-.9, -.3), (.8, .7)) for q in (.5, .8, 1.1, 1.4)]; c.restore()
def drawer(c, t, op=1.0, y=760, stir=0.0):
    """A drawer pulled towards us, seen from above. op: how far out."""
    c.set_source_rgb(*_c('2C5F55', .42, (.03, .05, .08))); c.paint(); soft(c, 540, 760, 700, 560, rgb('BFD0FF'), .30); top = y - 330; box(c, -40, top - 190, W + 80, 190, 10, _c('9A6240', .62), 20); h = lerp(60, 640, op); box(c, 130, top, 820, h, 18, _c('B9784C', .66), 22); c.save(); rr(c, 172, top + 6, 736, max(1, h - 60), 10); c.clip(); c.set_source_rgb(*_c('5A3A2E', .50)); c.paint()
    if h > 90:
        o = top - (640 - h) * .4; w_ = 7 * math.sin(t * 24) * stir; yarn(c, 300 + w_, o + 160, 84); yarn(c, 770 - w_, o + 420, 70, '4FA3FF'); toy_mouse(c, 560 + w_, o + 130, 130, -.3); toy_mouse(c, 300 - w_, o + 420, 118, .5); c.save(); c.translate(720 + w_, o + 210); c.rotate(.7); line(c, [(-150, 0), (130, 0)], 22, INK); line(c, [(-150, 0), (130, 0)], 10, rgb('C9A24A')); [oval(c, 170 + dx, dy, 62, 20, dy * .012) or fill_stroke(c, rgb(col), 9) for dx, dy, col in ((0, -30, 'F2578A'), (14, 0, 'FFC23D'), (0, 30, '3FA7A0'))]; c.restore()
        c.save(); c.translate(500 - w_, o + 300); c.rotate(-.12); rr(c, -96, -66, 192, 132, 22); fill_stroke(c, rgb('4FA3FF'), 14); rr(c, -96, -34, 192, 68, 4); fill_stroke(c, PAPER, 10); text(c, 'TUNA', 0, 22, 62, INK); c.restore(); c.arc(640 + w_, o + 480, 46, 0, 2 * math.pi); fill_stroke(c, SUN, 13); [line(c, [(640 + w_ - 46, o + 480), (640 + w_ + 46, o + 480)], 9, INK)]; c.arc(640 + w_, o + 498, 9, 0, 2 * math.pi); fillc(c, INK); c.save(); c.translate(430 + w_, o + 500); c.rotate(.3); oval(c, 0, 0, 66, 36); fill_stroke(c, rgb('FF8A5A'), 11); poly(c, [(-56, 0), (-104, -34), (-104, 34)]); fill_stroke(c, rgb('FF8A5A'), 11); c.arc(34, -8, 6, 0, 2 * math.pi); fillc(c, INK); c.restore()
    c.restore(); rr(c, 130, top + h - 60, 820, 150, 20); fill_stroke(c, _c('B9784C', .74), 22); rr(c, 440, top + h - 6, 200, 44, 20); fill_stroke(c, _c('C9A24A', .8), 14)
def maple_map(c, t, pin=0.0, car_=0.0, z=1.0):
    """What the dispatcher sees: a street, four roofs, one pin on number 14."""
    c.set_source_rgb(*rgb('10243A')); c.paint(); [line(c, [(i * 90, -60), (i * 90, H + 60)], 3, rgb('2B5A78'), .5) for i in range(13)]; [line(c, [(-60, i * 90), (W + 60, i * 90)], 3, rgb('2B5A78'), .5) for i in range(23)]; c.save(); c.translate(CX, 760); c.scale(z, z); c.translate(-CX, -760); c.rectangle(-200, 900, W + 400, 170); fillc(c, '3E6C8C'); [line(c, [(-160 + i * 130, 985), (-90 + i * 130, 985)], 12, rgb('DCEBFF'), .8) for i in range(12)]; text(c, 'MAPLE STREET', 720, 1144, 62, rgb('9CC8FF'))
    for i, nm in enumerate(('12', '14', '16', '18')): x = 130 + i * 273; hot = i == 1 and pin > .5; box(c, x - 104, 560, 208, 230, 16, rgb('2F7F9A') if not hot else SUN, 13, rgb('BFE6FF') if not hot else PAPER); line(c, [(x, 560), (x, 790)], 9, rgb('BFE6FF') if not hot else PAPER); text(c, nm, x, 870, 78, PAPER if not hot else SUN); line(c, [(x, 790), (x, 900)], 5, rgb('BFE6FF'), .0)
    if pin > .01: px, py = 403, lerp(200, 560, out_back(pin, 1.8)); [(c.arc(403, 676, 70 + 150 * v, 0, 2 * math.pi), c.set_source_rgba(*EMBER, .7 * (1 - v)), c.set_line_width(12), c.stroke()) for v in ((t * .9) % 1, (t * .9 + .5) % 1) if pin > .9]; c.new_path(); c.move_to(px, py + 118); c.curve_to(px - 20, py + 60, px - 82, py + 30, px - 82, py - 30); c.arc(px, py - 30, 82, math.pi, 2 * math.pi); c.curve_to(px + 82, py + 30, px + 20, py + 60, px, py + 118); c.close_path(); fill_stroke(c, EMBER, 16); c.arc(px, py - 30, 32, 0, 2 * math.pi); fill_stroke(c, PAPER, 11)
    if car_ > .01:
        x = lerp(1240, 640, car_); b = math.sin(t * 13) > 0; glow(c, x, 985, 170, rgb('FF3B4E') if b else rgb('4B8CFF'), .75); rr(c, x - 78, 944, 156, 82, 28); fill_stroke(c, PAPER, 13); rr(c, x - 34, 954, 60, 62, 12); fill_stroke(c, rgb('232B52'), 9); rr(c, x - 12, 944, 18, 82, 6); fillc(c, rgb('FF3B4E') if b else rgb('4B8CFF'))
    c.restore()
