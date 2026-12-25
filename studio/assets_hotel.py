"""Set pieces for Night 23: a golden hotel elevator with a half-moon dial and doors that carry a sunrise (it can hold anything: a suitcase, waffles, a puppy, somebody's mom), a smoky hallway seen along it and across it, a stairwell with a big number on every landing,
the hotel cut open with the car next to the stairs, a night stand with a clock radio, two exit doors (one ice cold, one warm), the front of the hotel at night and at sunrise, and the same elevator between two pine trees."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake
from assets_sea import pill
from assets_fire import smoke19, wisps19, flames19, sparks19, flick19

BR23, BRD23, BRL23 = 'E8B452', '9C6A28', 'FFE6A6'
FL23 = {      # every floor has its own wallpaper
 9: dict(wall='8E3049', wall2='7A2640', trim='E2B25A', rug='C4553F', rug2='8A3040', motif='fan'),
 8: dict(wall='2C7680', wall2='246670', trim='F0D9A0', rug='23525E', rug2='3E93A0', motif='leaf'),
 7: dict(wall='D79A3C', wall2='C98A30', trim='FFF0D0', rug='A5502E', rug2='D77B3A', motif='grid'),
 5: dict(wall='B4568E', wall2='A2497E', trim='FFE0EE', rug='6A3A7E', rug2='8E55A4', motif='paw'),
 4: dict(wall='7E9A62', wall2='6F8A54', trim='F6EBCB', rug='A8604A', rug2='C98060', motif='flower'),
 2: dict(wall='3A4474', wall2='323B68', trim='8A93C4', rug='2A2F5A', rug2='3A4072', motif='fan'),
}
def sm23(t, sp, ph=0.0): return math.sin(t * sp + ph)

# ---------------- small things ----------------
def note23(c, x, y, s, a=1.0, two=False, rot=0.0, col=BRL23):
    """A music note."""
    c.save(); c.translate(x, y); c.rotate(rot); c.push_group()
    for w, q in ((s * .16, INK), (0, rgb(col))):
        for dx in ((0,) if not two else (-.26, .26)): oval(c, dx * s, 0, s * .17 + w / 2, s * .13 + w / 2, -.3); fillc(c, q); line(c, [(dx * s + s * .15, 0), (dx * s + s * .15, -s * .62)], s * .07 + w, q)
        if two: line(c, [(-.26 * s + s * .15, -s * .62), (.26 * s + s * .15, -s * .72)], s * .12 + w, q)
        else: c.new_path(); c.move_to(s * .15, -s * .62); c.curve_to(s * .22, -s * .44, s * .44, -s * .44, s * .36, -s * .18); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*q); c.set_line_width(s * .08 + w); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
def notes23(c, x, y, s, t, a=1.0, n=4, seed=1, way=0.0, tall=1.0, wide=1.0):
    """Elevator music: notes that climb out of the light."""
    for i in range(n): u = (t * .33 + i / n + seed * .13) % 1; note23(c, x + way * s * 3 * u + wide * s * (.9 * math.sin(i * 2.4 + seed) + .5 * math.sin(u * 7 + i)), y - tall * s * 4.6 * u, s * (.75 + .25 * (i % 2)), a * math.sin(math.pi * u) ** .7, i % 2 == 1, .25 * math.sin(t * 2.2 + i))
def key23(c, x, y, s, rot=0.0, num='909', lit=1.0):
    """An old hotel key with a tag nobody can lose. x, y: the ring between them."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ink = mink(lit); lw = .055
    line(c, [(0, -.08), (0, -.95)], .20, ink); line(c, [(0, -.08), (0, -.95)], .09, mt(BR23, lit)); [(line(c, [(0, -.95 + .16 * i), (.24, -.95 + .16 * i)], .19, ink), line(c, [(0, -.95 + .16 * i), (.24, -.95 + .16 * i)], .085, mt(BR23, lit))) for i in (0, 1)]; c.new_path(); c.arc(0, .04, .19, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(.20); c.stroke_preserve(); c.set_source_rgb(*mt(BR23, lit)); c.set_line_width(.09); c.stroke()
    path(c, ('M', 0, .20), ('L', .30, .42), ('L', .30, 1.12), ('C', .30, 1.22, .24, 1.26, .16, 1.26), ('L', -.16, 1.26), ('C', -.24, 1.26, -.30, 1.22, -.30, 1.12), ('L', -.30, .42), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('C8354A', lit), lw * 1.4, ink); text(c, num, 0, .78, .29, mt(PAPER, lit)); text(c, 'PLEASE', 0, .965, .145, mt('FFE08A', lit)); text(c, 'RETURN', 0, 1.115, .135, mt('FFE08A', lit)); c.restore()
def suitcase23(c, x, y, s, lit=1.0, cushion=True):
    """His suitcase, on a velvet cushion or on its own two wheels. x, y: under it; s: width."""
    c.save(); c.translate(x, y); c.scale(s, s); ink = mink(lit); lw = .030
    if not cushion: c.translate(0, .10); [(c.new_path(), c.arc(k * .34, -.16, .06, 0, 2 * math.pi), fill_stroke(c, mt("23264A", lit), lw, ink)) for k in (-1, 1)]
    else: path(c, ('M', -.62, -.02), ('C', -.74, -.10, -.70, -.22, -.58, -.20), ('L', .58, -.20), ('C', .70, -.22, .74, -.10, .62, -.02), ('C', .40, .02, -.40, .02, -.62, -.02), 'Z'); fill_stroke(c, mt('C8354A', lit), lw, ink); [(c.new_path(), c.arc(k * .66, -.11, .05, 0, 2 * math.pi), fill_stroke(c, mt(BR23, lit), lw * .8, ink)) for k in (-1, 1)]
    c.new_path(); c.move_to(-.16, -.92); c.curve_to(-.16, -1.08, .16, -1.08, .16, -.92); c.set_source_rgb(*ink); c.set_line_width(.12); c.stroke_preserve(); c.set_source_rgb(*mt('7A4632', lit)); c.set_line_width(.055); c.stroke(); rrect_(c, -.50, -.92, 1.0, .74, .10, mt(TEAL, lit), lw * 1.2, ink); [(c.rectangle(k * .30 - .05, -.905, .10, .71), fill_stroke(c, mt('7A4632', lit), lw * .7, ink), rrect_(c, k * .30 - .065, -.62, .13, .11, .02, mt(BR23, lit), lw * .6, ink)) for k in (-1, 1)]
    c.save(); c.translate(0, -.48); c.new_path(); c.arc(0, 0, .15, 0, 2 * math.pi); fill_stroke(c, mt(EMBER, lit), lw * .7, ink); c.new_path(); c.arc(0, .04, .07, math.pi, 2 * math.pi); c.close_path(); fillc(c, SUN_L); [line(c, [(math.sin(a) * .09, .04 - math.cos(a) * .09), (math.sin(a) * .125, .04 - math.cos(a) * .125)], .018, SUN_L) for a in (-1, -.5, 0, .5, 1)]; c.restore()
    for dx, dy, r, w, q in ((-.40, -.32, .2, 'NAP', 'FFD24A'), (.40, -.34, -.25, 'ZZZ', 'F29BB0')): c.save(); c.translate(dx, dy); c.rotate(r); rrect_(c, -.09, -.05, .18, .10, .02, mt(q, lit), lw * .5, ink); text(c, w, 0, .028, .075, ink); c.restore()
    c.restore()
def waffles23(c, x, y, s, t=0.0, lit=1.0, lid=1.0, trolley=True, bite=0.0):
    """A stack of waffles on a silver trolley. x, y: floor; s: width of the plate. lid: how far the dome is lifted."""
    c.save(); c.translate(x, y); c.scale(s, s); ink = mink(lit); lw = .028; top = 0
    if trolley:
        for k in (-1, 1): line(c, [(k * .56, -.08), (k * .56, -.86)], .085, ink); line(c, [(k * .56, -.08), (k * .56, -.86)], .035, mt('C9D0EE', lit)); c.new_path(); c.arc(k * .56, -.06, .065, 0, 2 * math.pi); fill_stroke(c, mt('5A6188', lit), lw, ink)
        path(c, ('M', -.70, -.86), ('L', .70, -.86), ('L', .66, -.42), ('C', .50, -.36, .40, -.50, .24, -.42), ('C', .08, -.36, -.08, -.50, -.24, -.42), ('C', -.40, -.36, -.52, -.50, -.66, -.42), 'Z'); fill_stroke(c, mt('FFF6E9', lit), lw, ink); top = -.86
    oval(c, 0, top - .03, .58, .065); fill_stroke(c, mt('DCE3F6', lit), lw, ink)
    for i in range(4):
        yy = top - .10 - .125 * i; a = .44 - .015 * i; dx = .02 * (-1) ** i; rr(c, dx - a, yy - .075, 2 * a, .135, .06); lgrad(c, 0, yy - .08, 0, yy + .07, ((0, mt('F6C064', lit), 1), (1, mt('C9803A', lit), 1))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); [line(c, [(dx - a + .10 + .125 * j, yy - .05), (dx - a + .10 + .125 * j, yy + .035)], .030, mt('9C5A28', lit), .75) for j in range(7)]
    yy = top - .56; oval(c, 0, yy, .43, .10); fill_stroke(c, mt('F6C064', lit), lw, ink); c.save(); oval(c, 0, yy, .42, .092); c.clip(); [line(c, [(-.46 + .13 * j, yy - .12), (-.38 + .13 * j, yy + .12)], .022, mt('A8642C', lit)) for j in range(8)]; [line(c, [(-.5, yy - .05 + .05 * j), (.5, yy - .05 + .05 * j)], .018, mt('A8642C', lit)) for j in range(3)]; c.restore()
    path(c, ('M', -.30, yy - .02), ('C', -.10, yy - .10, .20, yy - .08, .34, yy), ('C', .40, yy + .10, .37, yy + .26, .33, yy + .30), ('C', .28, yy + .32, .28, yy + .14, .22, yy + .10), ('C', .14, yy + .08, .14, yy + .20 + .03 * sm23(t, 1.4), .08, yy + .20 + .03 * sm23(t, 1.4)), ('C', .02, yy + .20, .04, yy + .08, -.06, yy + .08), ('C', -.18, yy + .09, -.28, yy + .06, -.30, yy - .02), 'Z'); fill_stroke(c, mt('8A3E1E', lit), lw * .8, ink); oval(c, .0, yy - .045, .12, .035); fillc(c, (1, 1, 1), .35); rrect_(c, -.09, yy - .125, .17, .10, .025, mt('FFE98A', lit), lw * .8, ink)
    for dx in (-.42, .47): path(c, ('M', dx, top - .02), ('C', dx - .10, top - .06, dx - .08, top - .16, dx, top - .15), ('C', dx + .08, top - .16, dx + .10, top - .06, dx, top - .02), 'Z'); fill_stroke(c, mt('E5484F', lit), lw * .8, ink); line(c, [(dx - .03, top - .155), (dx + .03, top - .165)], .035, mt('4FAE5A', lit))
    for i in range(3): X = -.20 + .20 * i; u = (t * .6 + i * .31) % 1; c.new_path(); [c.line_to(X + .035 * math.sin(j * .8 - t * 4 + i), yy - .16 - .035 * j) for j in range(10)]; c.set_source_rgba(1, 1, 1, .55 * lit); c.set_line_width(.028); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if lid > .02: c.save(); c.translate(.40 * lid, yy - .20 - .22 * lid); c.rotate(.55 * lid); path(c, ('M', -.50, .02), ('C', -.48, -.44, .48, -.44, .50, .02), 'Z'); lgrad(c, -.5, 0, .5, 0, ((0, mt('9AA4CC', lit), 1), (.35, mt('F4F7FF', lit), 1), (1, mt('8A93BC', lit), 1))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); c.new_path(); c.arc(0, -.37, .055, 0, 2 * math.pi); fill_stroke(c, mt(BR23, lit), lw * .8, ink); c.restore()
    c.restore()
def pup23(c, x, y, s, t=0.0, tilt=0.0, lit=1.0, blink=0.0, tongue=1.0, big=1.0, sad=0.0):
    """A puppy in a bellhop's cap. It knows exactly what it is doing. x, y: floor; s: height."""
    F, D, C_ = mt('F2C07A', lit), mt('C98A48', lit), mt('FFF3DC', lit); ink = mink(lit); lw = .032; c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); w = .30 * math.sin(t * 15)
    line(c, [(.20, -.10), (.36, -.20), (.42 + .10 * w, -.36)], .115, ink); line(c, [(.20, -.10), (.36, -.20), (.42 + .10 * w, -.36)], .060, F)
    path(c, ('M', -.25, 0), ('C', -.36, -.20, -.24, -.44, 0, -.44), ('C', .24, -.44, .36, -.20, .25, 0), 'Z'); fill_stroke(c, F, lw, ink); oval(c, 0, -.17, .14, .16); fillc(c, C_); [(oval(c, k * .13, -.025, .095, .055), fill_stroke(c, C_, lw, ink)) for k in (-1, 1)]
    c.translate(0, -.40); c.rotate(tilt); c.translate(0, .40); path(c, ('M', 0, -1.0), ('C', .30, -1.0, .40, -.78, .37, -.60), ('C', .35, -.42, .18, -.33, 0, -.33), ('C', -.18, -.33, -.35, -.42, -.37, -.60), ('C', -.40, -.78, -.30, -1.0, 0, -1.0), 'Z'); fill_stroke(c, F, lw, ink)
    for k in (-1, 1): path(c, ('M', k * .20, -.96), ('C', k * .46, -1.02, k * .58, -.72, k * .48, -.44), ('C', k * .38, -.42, k * .28, -.66, k * .20, -.96), 'Z'); fill_stroke(c, D, lw, ink)
    oval(c, 0, -.49, .19, .135); fillc(c, C_); oval(c, 0, -.565, .066, .048); fillc(c, ink); oval(c, -.02, -.58, .018, .012); fillc(c, (1, 1, 1), .7)
    for k in (-1, 1):
        ex, ey = k * .155, -.685
        if blink > .5: c.new_path(); c.arc(ex, ey - .01, .06, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*ink); c.set_line_width(.028); c.stroke()
        else: oval(c, ex, ey, .078 * big, .092 * big); fillc(c, ink); oval(c, ex + .026 * big, ey - .036 * big, .032 * big, .034 * big); fillc(c, (1, 1, 1)); oval(c, ex - .026 * big, ey + .034 * big, .016 * big, .016 * big); fillc(c, (1, 1, 1), .9)
        line(c, [(k * .10, -.815 - .02 * sad), (k * .20, -.80 + .03 * sad)], .024, D)
    line(c, [(0, -.52), (0, -.455)], .022, ink); [(c.new_path(), c.arc(k * .06, -.455, .06, .05 * math.pi, .95 * math.pi), c.set_source_rgb(*ink), c.set_line_width(.024), c.stroke()) for k in (-1, 1)]
    if tongue > .1: path(c, ('M', -.045, -.405), ('C', -.055, -.29, .055, -.29, .045, -.405), 'Z'); fill_stroke(c, mt('FF7A94', lit), .020, ink)
    # bow and cap
    for k in (-1, 1): path(c, ('M', 0, -.325), ('C', k * .10, -.42, k * .22, -.40, k * .20, -.32), ('C', k * .22, -.25, k * .10, -.24, 0, -.325), 'Z'); fill_stroke(c, mt('C8354A', lit), lw * .8, ink)
    c.new_path(); c.arc(0, -.325, .040, 0, 2 * math.pi); fill_stroke(c, mt('E5484F', lit), lw * .7, ink); c.save(); c.translate(.05, -.985); c.rotate(.14); rrect_(c, -.17, -.19, .34, .20, .04, mt('C8354A', lit), lw, ink); line(c, [(-.165, -.045), (.165, -.045)], .040, mt(BR23, lit)); line(c, [(-.165, -.125), (.165, -.125)], .018, mt(BR23, lit)); c.new_path(); c.arc(0, -.205, .030, 0, 2 * math.pi); fill_stroke(c, mt(BR23, lit), lw * .6, ink); c.restore(); c.restore()
def mom23(c, x, y, s, t=0.0, arms=1.0, smile=0.0, tilt=0.0, rim=1.0, eyes=0.0):
    """Curlers, a robe, open arms. The light is behind her, so nobody can see her face. x, y: floor; s: height."""
    c.save(); c.translate(x, y); c.scale(s, s); D = rgb('241326'); lw = .020; R_ = mix(rgb('FFB45A'), rgb(BRL23), .4)
    def body(q, w):
        for k in (-1, 1):
            a, e, h = (k * .13, -.62), (k * lerp(.24, .33, arms), lerp(-.42, -.60, arms) + .01 * sm23(t, 2)), (k * lerp(.20, .52, arms), lerp(-.26, -.74, arms) + .015 * sm23(t, 2, k)); line(c, [a, e, h], .105 + w, q); c.new_path(); c.arc(*h, .052 + w / 2, 0, 2 * math.pi); fillc(c, q); line(c, [(k * .10, -.06), (k * .13, -.012)], .07 + w, q)
        path(c, ('M', -.25 - w / 2, -.04 + w / 2), ('C', -.24 - w / 2, -.30, -.19 - w / 2, -.62, -.08, -.70 - w / 2), ('L', .08, -.70 - w / 2), ('C', .19 + w / 2, -.62, .24 + w / 2, -.30, .25 + w / 2, -.04 + w / 2), 'Z'); fillc(c, q)
        c.save(); c.translate(0, -.80); c.rotate(tilt); c.new_path(); c.arc(0, 0, .150 + w / 2, 0, 2 * math.pi); fillc(c, q)
        for dx, dy, an in ((-.11, -.12, -.6), (0, -.165, 0), (.11, -.12, .6), (-.165, -.01, -1.4), (.165, -.01, 1.4)): c.save(); c.translate(dx, dy); c.rotate(an); rr(c, -.062 - w / 2, -.040 - w / 2, .124 + w, .080 + w, .035); fillc(c, q); c.restore()
        c.restore()
    glow(c, 0, -.62, .95, rgb('FFC46A'), .55 * rim); body(R_, .034 * rim); body(D, 0)
    c.save(); c.translate(0, -.80); c.rotate(tilt)
    if smile > .02: c.new_path(); c.arc(0, .0, .085, math.pi * (.5 - .38 * smile), math.pi * (.5 + .38 * smile)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, .96, .86, min(1, smile * 1.5)); c.set_line_width(.020); c.stroke()
    if eyes > .02: [(oval(c, k * .055, -.03, .016, .016), fillc(c, (1, .96, .86), eyes)) for k in (-1, 1)]
    c.restore(); c.restore()

# ---------------- the elevator ----------------
def dial23(c, x, y, r, num=9.0, lit=1.0, on=1.0):
    """Half a clock with nine floors on it. num: where the hand points."""
    ink = mink(lit); lw = r * .07; c.new_path(); c.arc(x, y, r * 1.12, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, mt(BR23, lit), lw, ink); c.new_path(); c.arc(x, y - r * .03, r * .94, math.pi, 2 * math.pi); c.close_path(); lgrad(c, 0, y - r, 0, y, ((0, mt('FFF3DC', lit * (.6 + .4 * on)), 1), (1, mt('FFD98A', lit * (.6 + .4 * on)), 1))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .7); c.stroke()
    for i in range(1, 10): a = math.pi + math.pi * (i - .5) / 9; hot = abs(num - i) < .35; text(c, str(i), x + math.cos(a) * r * .73, y - r * .03 + math.sin(a) * r * .73 + r * .085, r * (.27 if hot else .22), rgb('C8354A') if hot else mt('5A3A2A', lit))
    a = math.pi + math.pi * (num - .5) / 9; line(c, [(x, y - r * .05), (x + math.cos(a) * r * .50, y - r * .05 + math.sin(a) * r * .50)], lw * 1.1, ink); c.new_path(); c.arc(x, y - r * .05, r * .10, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, rgb('C8354A'), lw * .5, ink)
def leaf23(c, x0, y, w, h, side, lit=1.0):
    """One door: half of a sunrise in brass."""
    ink = mink(lit); lgrad(c, x0, 0, x0 + w, 0, ((0, mt('C98F3A', lit), 1), (.45, mt('F2C86A', lit), 1), (1, mt('B87E30', lit), 1))); c.rectangle(x0, y - h, w, h); c.fill(); c.save(); c.rectangle(x0, y - h, w, h); c.clip(); cx, cy = (x0 + w if side < 0 else x0), y - h * .34
    for i in range(9): a = -math.pi / 2 + side * (i + .5) * math.pi / 18; line(c, [(cx + math.cos(a) * w * .55, cy + math.sin(a) * w * .55), (cx + math.cos(a) * w * 2.3, cy + math.sin(a) * w * 2.3)], w * (.055 if i % 2 else .10), mt(BRD23, lit), .85)
    c.new_path(); c.arc(cx, cy, w * .42, 0, 2 * math.pi); fill_stroke(c, mt(BRL23, lit), w * .045, mt(BRD23, lit)); c.rectangle(x0, cy, w, h); lgrad(c, x0, 0, x0 + w, 0, ((0, mt('C98F3A', lit), 1), (.45, mt('F2C86A', lit), 1), (1, mt('B87E30', lit), 1))); c.fill(); [line(c, [(x0, cy + h * .05 * j), (x0 + w, cy + h * .05 * j)], w * .035, mt(BRD23, lit), .85) for j in (0, 1, 2)]; c.restore(); c.rectangle(x0, y - h, w, h); c.set_source_rgb(*ink); c.set_line_width(max(5, w * .05)); c.stroke()
def lift23(c, x, y, w, t=0.0, open_=1.0, num=9.0, inside=None, lit=1.0, lamp=1.0, call=1.0, spill=1.0, notes=0.0, dial=True, frame='7A3A4A', panel=True):
    """The elevator. x, y: the floor in the middle of its door; w: width of the opening. inside(c): drawn in its light, 0,0 on its floor, 1 = the width of the opening."""
    h = w * 1.5; ink = mink(lit); lw = max(6, w * .030); o = clamp(open_)
    if o * lamp * spill > .02:
        glow(c, x, y - h * .5, w * 1.7, rgb('FFB95A'), .50 * o * lamp * spill); lgrad(c, 0, y, 0, y + w * 1.15, ((0, 'FFD07A', .62 * lamp * spill), (.5, 'FFB95A', .26 * lamp * spill), (1, 'FFB95A', 0))); poly(c, [(x - w * .5 * o, y), (x + w * .5 * o, y), (x + w * 1.15 * o, y + w * 1.15), (x - w * 1.15 * o, y + w * 1.15)]); c.fill()
    rrect_(c, x - w * .70, y - h - w * .20, w * 1.40, h + w * .20, w * .03, mt(frame, lit), lw, ink); [rrect_(c, x + k * w * .60 - w * .045, y - h - w * .14, w * .09, h + w * .14, w * .02, mt(BR23, lit), lw * .7, ink) for k in (-1, 1)]; rrect_(c, x - w * .56, y - h - w * .155, w * 1.12, w * .11, w * .02, mt(BR23, lit), lw * .7, ink)
    if dial: dial23(c, x, y - h - w * .20, w * .36, num, lit, lamp)
    c.rectangle(x - w / 2, y - h, w, h); fillc(c, mt('1C0F1C', lit))
    if o > .01:
        c.save(); c.rectangle(x - w * .5 * o, y - h, w * o, h); c.clip(); L_ = clamp(.16 + .84 * lamp); q = lambda v: mt(v, L_)
        lgrad(c, 0, y - h, 0, y, ((0, q('F6C878'), 1), (.55, q('D18E4C'), 1), (1, q('A9603A'), 1))); c.rectangle(x - w / 2, y - h, w, h); c.fill()
        for k in (-1, 1): poly(c, [(x + k * w * .5, y - h), (x + k * w * .36, y - h + w * .10), (x + k * w * .36, y - w * .14), (x + k * w * .5, y)]); fillc(c, q('B8703E'))
        [rrect_(c, x - w * .33 + w * .225 * i, y - h * .93 + w * .07, w * .205, h * .52, w * .015, q('C27E44'), lw * .45, q('7A4632')) for i in range(3)]; line(c, [(x - w * .36, y - h * .33), (x + w * .36, y - h * .33)], w * .038, q('7A4632')); line(c, [(x - w * .36, y - h * .335), (x + w * .36, y - h * .335)], w * .020, q(BRL23)); [rrect_(c, x - w * .33 + w * .225 * i, y - h * .28, w * .205, h * .17, w * .015, q('B06C3A'), lw * .45, q('7A4632')) for i in range(3)]
        poly(c, [(x - w * .36, y - w * .14), (x + w * .36, y - w * .14), (x + w * .5, y), (x - w * .5, y)]); fillc(c, q('B83246')); [line(c, [(x + dx * w * .36, y - w * .14), (x + dx * w * .5, y)], lw * .5, q('E8B452'), .8) for dx in (-.86, .86)]
        oval(c, x, y - h + w * .06, w * .20, w * .045); fillc(c, mix(q('8A5A3A'), (1, .97, .86), lamp)); (soft(c, x, y - h + w * .10, w * .48, w * .42, (1, .93, .70), .85 * lamp)) if lamp > .02 else None
        if inside: c.save(); c.translate(x, y - w * .055); c.scale(w, w); inside(c); c.restore()
        c.restore()
    c.save(); c.rectangle(x - w / 2, y - h, w, h); c.clip()
    if o < .995: leaf23(c, x - w / 2 - w / 2 * o, y, w / 2, h, -1, lit); leaf23(c, x + w / 2 * o, y, w / 2, h, 1, lit)
    c.restore(); c.rectangle(x - w / 2, y - h, w, h); c.set_source_rgb(*ink); c.set_line_width(lw * 1.15); c.stroke()
    if panel:
        px, py = x + w * .86, y - h * .47; rrect_(c, px - w * .075, py - w * .15, w * .15, w * .30, w * .03, mt(BR23, lit), lw * .7, ink)
        for k in (-1, 1): on = call if k > 0 else 0; c.new_path(); c.arc(px, py + k * w * .068, w * .048, 0, 2 * math.pi); fill_stroke(c, mix(mt('F4E6C8', lit), rgb('FF7A2E'), on), lw * .5, ink); poly(c, [(px - w * .022, py + k * w * .068 - k * w * .012), (px + w * .022, py + k * w * .068 - k * w * .012), (px, py + k * w * .068 + k * w * .022)]); fillc(c, ink); (glow(c, px, py + k * w * .068, w * .15, rgb('FF9A3D'), .7 * on) if on > .02 else None)
    if notes > .02: notes23(c, x, y - h * .55, w * .22, t, notes * o, 4, 1, 0, .9, 1.7)

# ---------------- the hallway ----------------
def motif23(c, kind, x, y, s, col, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if kind == 'fan': [(c.new_path(), c.arc(0, .3, r, math.pi, 2 * math.pi), c.set_source_rgba(*col, a), c.set_line_width(.07), c.stroke()) for r in (.18, .34, .50)]
    elif kind == 'leaf': [(c.save(), c.rotate(q), path(c, ('M', 0, .1), ('C', .12, -.10, .10, -.34, 0, -.50), ('C', -.10, -.34, -.12, -.10, 0, .1), 'Z'), fillc(c, col, a), c.restore()) for q in (-.9, -.3, .3, .9)]
    elif kind == 'grid': [(line(c, [(-.4, -.4 + .27 * i), (.4, -.4 + .27 * i)], .05, col, a), line(c, [(-.4 + .27 * i, -.4), (-.4 + .27 * i, .4)], .05, col, a)) for i in range(4)]
    elif kind == 'paw': oval(c, 0, .12, .20, .16); fillc(c, col, a); [(oval(c, -.27 + .18 * i, -.12 - .10 * (i in (1, 2)), .075, .095), fillc(c, col, a)) for i in range(4)]
    else: [(oval(c, .20 * math.cos(q * 1.2566), .20 * math.sin(q * 1.2566), .13, .13), fillc(c, col, a)) for q in range(5)]; oval(c, 0, 0, .10, .10); fillc(c, SUN_L, a)
    c.restore()
HVX, HVY = 540, 830                               # where the hallway runs to
def hk(side, k, f): return HVX + side * 290 * k, HVY + 236 * k - 600 * k * f      # a point on a side wall: k 1 = at the far end, 2.1 = next to us; f: 0 floor, 1 ceiling
def hall23(c, t, fl=9, lit=.82, smoke=None, fire=0.0, lift=None, lamps=1.0, warm=1.0):
    """Down the hallway. The elevator stands at the end of it: lift = keywords for lift23."""
    P = FL23[fl]; ink = mink(lit); q = lambda v: mt(v, lit); c.set_source_rgb(*q(P['wall2'])); c.paint()
    A = lambda s, k0, k1, f0, f1: [hk(s, k0, f0), hk(s, k1, f0), hk(s, k1, f1), hk(s, k0, f1)]
    poly(c, [hk(-1, 2.6, 1), hk(1, 2.6, 1), hk(1, 1, 1), hk(-1, 1, 1)]); fill_stroke(c, q('5A3A46' if fl == 9 else mix(rgb(P['wall2']), INK, .3)), 10, ink)
    poly(c, [hk(-1, 1, 0), hk(1, 1, 0), hk(1, 5, 0), hk(-1, 5, 0)]); fill_stroke(c, q(P['rug2']), 10, ink); poly(c, [(HVX - 190, HVY + 236), (HVX + 190, HVY + 236), (HVX + 190 * 5, HVY + 236 * 5), (HVX - 190 * 5, HVY + 236 * 5)]); fillc(c, q(P['rug'])); [line(c, [(HVX + s * 176, HVY + 236), (HVX + s * 176 * 5, HVY + 236 * 5)], 9, q(P['trim']), .8) for s in (-1, 1)]
    k = 1.12
    while k < 4.6: [motif23(c, P['motif'], HVX + dx * 118 * k, HVY + 236 * k + 10 * k, 60 * k, q(P['trim']), .40) for dx in (-1, 0, 1)]; k *= 1.24
    for s in (-1, 1):
        poly(c, A(s, 1, 3.2, 0, 1)); fill_stroke(c, q(P['wall'] if s < 0 else P['wall2']), 10, ink)
        for i in range(12): kk = 1.05 * 1.10 ** i; [motif23(c, P['motif'], *hk(s, kk, f), 34 * kk, q(P['trim']), .17) for f in (.42, .60, .78)]
        poly(c, A(s, 1, 3.2, 0, .27)); fill_stroke(c, q(mix(rgb(P['wall2']), INK, .28)), 8, ink); [line(c, [hk(s, 1, f), hk(s, 3.2, f)], w, q(P['trim'])) for f, w in ((.27, 11), (.94, 13), (.035, 11))]
        for k0, k1 in ((1.12, 1.36), (1.66, 2.10)):
            poly(c, A(s, k0, k1, 0, .74)); fill_stroke(c, q(P['trim']), 9, ink); d = (k1 - k0) * .10; poly(c, A(s, k0 + d, k1 - d, 0, .71)); fill_stroke(c, q('6A3A34'), 8, ink); m = lerp(k0, k1, .5); [(poly(c, A(s, lerp(k0, k1, .26), lerp(k0, k1, .74), f0, f1)), fill_stroke(c, q('7E4A3E'), 5, ink)) for f0, f1 in ((.08, .32), (.38, .64))]; x, y = hk(s, lerp(k0, k1, .82), .36); c.new_path(); c.arc(x, y, 9 * m, 0, 2 * math.pi); fill_stroke(c, q(BR23), 5, ink)
        for kk in (1.50,):
            x, y = hk(s, kk, .64); (glow(c, x, y, 170, rgb('FFC46A'), .55 * lamps) if lamps > .02 else None); path(c, ('M', x - 20, y + 16), ('L', x - 30, y - 26), ('L', x + 30, y - 26), ('L', x + 20, y + 16), 'Z'); fill_stroke(c, mix(q('8A6A5A'), rgb('FFE9B0'), lamps), 7, ink); line(c, [(x, y + 16), (x, y + 38)], 9, q(BR23))
    poly(c, [hk(-1, 1, 0), hk(1, 1, 0), hk(1, 1, 1), hk(-1, 1, 1)]); fill_stroke(c, q(mix(rgb(P['wall']), INK, .12)), 10, ink); [motif23(c, P['motif'], HVX + dx * 66, HVY - 330 + 74 * j, 40, q(P['trim']), .15) for dx in range(-4, 5) for j in range(8)]
    if fire > .02:       # behind the second door on the left
        x, y = hk(-1, 1.88, .02); glow(c, x - 40, y - 200, 520, rgb('FF7A2E'), .55 * fire * flick19(t)); poly(c, A(-1, 1.70, 2.06, 0, .71)); lgrad(c, 0, y - 420, 0, y, ((0, 'FF6438', fire), (1, 'FFC23D', fire))); c.fill(); c.save(); poly(c, A(-1, 1.70, 2.06, 0, .71)); c.clip(); flames19(c, x - 110, x + 110, y + 40, 420, t, 3, 4, fire); c.restore(); poly(c, A(-1, 1.70, 2.06, 0, .71)); c.set_source_rgb(*ink); c.set_line_width(8); c.stroke()
    if lift is not None: lift23(c, HVX, HVY + 236, **{**dict(w=300, t=t, num=float(fl), lit=max(lit, .85)), **lift})
    if smoke is not None: smoke19(c, t, smoke, warm * .9, 60)
def side23(c, t, X, fl=9, lit=.82, count=0.0, smoke=430, n=7, lift=None, stair=0.0):
    """Across the hallway: doors every 340, his own at 300, the stairs behind the sixth, the elevator after that. X: camera, world x at the left edge. count: how many doors have been counted."""
    P = FL23[fl]; ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(-X, 0); x0, x1 = X - 80, X + W + 80; c.rectangle(x0, -100, x1 - x0, 1400); fillc(c, q(P['wall']))
    for i in range(int(x0 // 86), int(x1 // 86) + 2): [motif23(c, P['motif'], i * 86, 330 + 92 * j + (46 if i % 2 else 0), 56, q(P['trim']), .20) for j in range(7)]
    c.rectangle(x0, 950, x1 - x0, 230); fillc(c, q(mix(rgb(P['wall2']), INK, .25))); [line(c, [(x0, y), (x1, y)], w, q(P['trim'])) for y, w in ((950, 14), (1172, 14))]; line(c, [(x0, 942), (x1, 942)], 5, ink)
    c.rectangle(x0, 1180, x1 - x0, 900); fillc(c, q(P['rug2'])); c.rectangle(x0, 1216, x1 - x0, 900); fillc(c, q(P['rug'])); line(c, [(x0, 1216), (x1, 1216)], 9, q(P['trim'])); line(c, [(x0, 1180), (x1, 1180)], 11, ink); [motif23(c, P['motif'], i * 150, 1330 + 150 * j + (75 if i % 2 else 0), 110, q(P['trim']), .35) for i in range(int(x0 // 150), int(x1 // 150) + 2) for j in range(4)]
    for i in range(n):
        x = 300 + 340 * i
        if x < x0 - 200 or x > x1 + 200: continue
        rrect_(c, x - 116, 560, 232, 620, 6, q(P['trim']), 11, ink); rrect_(c, x - 96, 580, 192, 600, 4, q('6A3A34'), 9, ink); [rrect_(c, x - 66, y, 132, h, 4, q('7E4A3E'), 6, ink) for y, h in ((610, 210), (900, 220))]; c.new_path(); c.arc(x + 74, 870, 13, 0, 2 * math.pi); fill_stroke(c, q(BR23), 7, ink); rrect_(c, x - 42, 840, 84, 42, 6, q(BR23), 6, ink); text(c, str(909 + i), x, 873, 32, ink); xx = x + 170; glow(c, xx, 700, 150, rgb('FFC46A'), .45); path(c, ('M', xx - 20, 722), ('L', xx - 30, 676), ('L', xx + 30, 676), ('L', xx + 20, 722), 'Z'); fill_stroke(c, rgb('FFE9B0'), 7, ink)
        if i and count >= i: k = out_back(clamp((count - i) / .35), 2); c.new_path(); c.arc(x, 500, 52 * k, 0, 2 * math.pi); fill_stroke(c, SUN, 12, INK); text(c, str(i), x, 500 + 26 * k, 74 * max(.05, k), INK)
    x = 300 + 340 * n
    if x < x1 + 200: rrect_(c, x - 130, 540, 260, 640, 6, q('8A93B8'), 11, ink); rrect_(c, x - 106, 564, 212, 616, 4, q('5E8290'), 9, ink); rrect_(c, x - 34, 640, 68, 190, 6, mix(q('26405A'), rgb('CFF4EE'), .55), 8, ink); rrect_(c, x - 80, 880, 160, 34, 12, q('C9D0EE'), 8, ink); glow(c, x, 486, 170, rgb('5CF08A'), .5); rrect_(c, x - 104, 446, 208, 80, 12, rgb('1E7A4A'), 10, INK); text(c, 'STAIRS', x, 503, 54, PAPER)
    if lift is not None and 3100 < x1 + 500: lift23(c, 3130, 1180, **{**dict(w=330, t=t, num=float(fl), lit=max(lit, .85)), **lift})
    c.restore()
    if smoke is not None: smoke19(c, t, smoke, .5, 100)

# ---------------- the stairs ----------------
def stair23(c, t, num=8, lit=.80, door=0.0, light=0.0, him=None, up=None, notes=0.0, exit_=True, col='4F7C88'):
    """One landing. The flight above comes down from the left to the door on the right, the next one goes back down to the left. light: what falls through the window of the door; him(c, p, k): called with the place function; up(c): others on the stairs."""
    ink = mink(lit); q = lambda v: mt(v, lit); lgrad(c, 0, 280, 0, 1400, ((0, q(mix(rgb(col), (1, 1, 1), .10)), 1), (1, q(mix(rgb(col), INK, .25)), 1))); c.paint(); [(rr(c, -60 + 190 * i - (95 if j % 2 else 0) + 6, 96 + 92 * j, 178, 80, 6), fillc(c, q(mix(rgb(col), (1, 1, 1), .16)), .28)) for j in range(20) for i in range(7) if (i * 7 + j * 3) % 5 < 2]
    text(c, str(num), 316, 760, 430, q('FFD24A'), stroke=0); c.save(); c.rectangle(0, 300, 640, 480); c.clip(); [line(c, [(150 + 70 * i, 300), (80 + 70 * i, 800)], 5, q(col), .55) for i in range(7)]; c.restore()
    line(c, [(760, 330), (1000, 330)], 34, ink); line(c, [(760, 330), (1000, 330)], 18, mix(q('8AA0A8'), rgb('F4FFF8'), lit)); glow(c, 880, 350, 420, rgb('DFFFF4'), .35 * lit)
    x, y = 850, 1180; rrect_(c, x - 150, y - 640, 300, 640, 6, q('8A93B8'), 13, ink); rrect_(c, x - 124, y - 614, 248, 614, 4, q('3E6472') if door < .02 else q('151A34'), 11, ink); rrect_(c, x - 46, y - 540, 92, 250, 8, mix(q('26405A'), rgb('FFD07A'), light), 10, ink); [line(c, [(x - 46 + 23 * i, y - 540), (x - 46 + 23 * i, y - 290)], 3, ink, .4) for i in range(1, 4)]; [line(c, [(x - 46, y - 540 + 31 * i), (x + 46, y - 540 + 31 * i)], 3, ink, .4) for i in range(1, 8)]; rrect_(c, x - 96, y - 232, 192, 40, 14, q('C9D0EE'), 9, ink)
    if light > .02: glow(c, x, y - 415, 330, rgb('FFC46A'), .75 * light); poly(c, [(x - 46, y - 540), (x + 46, y - 540), (x - 210, y + 30), (x - 560, y + 30)]); lgrad(c, x, y - 540, x - 400, y, ((0, 'FFD07A', .40 * light), (1, 'FFD07A', .04 * light))); c.fill()
    if exit_: rrect_(c, x - 92, y - 742, 184, 70, 12, rgb('1E7A4A'), 9, INK); text(c, 'EXIT', x, y - 690, 52, PAPER)
    flight23(c, -120, 560, 690, 1180, lit); c.rectangle(560, 1180, 700, 60); fill_stroke(c, q('8FA8B0'), 11, ink)
    if notes > .02: notes23(c, x - 40, y - 380, 60, t, notes, 4, 2, -.5, .9)
    if up: up(c)
    if him: him(c)
    flight23(c, 700, 1240, -120, 1880, lit, front=True)
def flight23(c, x0, y0, x1, y1, lit=.8, front=False, n=11, rail=True):
    """A flight of stairs from x0, y0 down to x1, y1."""
    ink = mink(lit); q = lambda v: mt(v, lit); dx, dy = (x1 - x0) / n, (y1 - y0) / n; P = [(x0, y0)]
    for i in range(n): P += [(x0 + dx * (i + 1), y0 + dy * i), (x0 + dx * (i + 1), y0 + dy * (i + 1))]
    poly(c, P + [(x1, y1 + 60), (x0, y0 + 60 + abs(dy))]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('9DB4BA' if not front else 'B4C8CC'), 11, ink); [line(c, [(x0 + dx * i, y0 + dy * i), (x0 + dx * (i + 1), y0 + dy * i)], 13, q('E3EEF0')) for i in range(n)]
    if rail:
        h = 170; [line(c, [(x0 + dx * (i + .5), y0 + dy * i), (x0 + dx * (i + .5), y0 + dy * (i + .5) - h)], 8, ink) for i in range(0, n, 2)]; line(c, [(x0, y0 - h), (x1, y1 - h)], 24, ink); line(c, [(x0, y0 - h), (x1, y1 - h)], 11, q('E5484F'))
def onstair23(p, step_=True):
    """A place on the upper flight of stair23: p 0 at the top, 1 on the landing."""
    p = clamp(p); x = lerp(-120, 690, p); i = math.floor(p * 11 + 1e-6); return x, lerp(560, 1180, i / 11 if step_ and p < 1 else p)

# ---------------- the hotel, cut open: stairs on the left, shaft on the right. World: floor f stands on 1500 - 170 f ----------------
def fy23(f): return 1500 - 170 * f
def section23(c, t, car=9.0, fire=9, him=None, lit=.75, dark=0.0, doors=0.0, inside=None, glow_=1.0, floors=(0, 10), shaftlit=.2):
    """him: (floor, how far down the flight 0..1) or None."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.set_source_rgb(*rgb('0E1130')); c.paint(); a, b = floors; top, bot = fy23(b) - 60, fy23(a) + 40
    c.rectangle(110, top, 860, bot - top); fill_stroke(c, q('4A3550'), 16, ink); c.rectangle(660, top, 210, bot - top); fill_stroke(c, mix(rgb('0C0D22'), rgb('3A2A40'), shaftlit), 12, ink); [line(c, [(765 + k * 34, top), (765 + k * 34, fy23(car) - 150)], 6, mix(ink, rgb('8A93BC'), .5)) for k in (-1, 0, 1)]
    for f in range(a, b):
        y = fy23(f); P = FL23.get(f, FL23[2]); c.rectangle(130, y - 156, 330, 156); fillc(c, q('4F7C88')); c.rectangle(460, y - 156, 200, 156); fillc(c, q(P['wall'])); [motif23(c, P['motif'], 490 + 50 * i, y - 120 + 44 * j, 34, q(P['trim']), .25) for i in range(4) for j in range(3)]; c.rectangle(870, y - 156, 90, 156); fillc(c, q(P['wall2'])); c.rectangle(110, y, 552, 16); fill_stroke(c, q('C9B4C4'), 7, ink); c.rectangle(868, y, 102, 16); fill_stroke(c, q('C9B4C4'), 7, ink); (text(c, str(f), 560, y - 44, 92, q('FFE9B0')) if f != fire else None)
        if f == fire: c.save(); c.rectangle(460, y - 156, 200, 156); c.clip(); glow(c, 560, y - 20, 260, rgb('FF7A2E'), .8); flames19(c, 450, 670, y + 10, 150, t, 5, 3); c.restore(); c.save(); c.rectangle(870, y - 156, 90, 156); c.clip(); flames19(c, 860, 980, y + 10, 130, t, 3, 6); c.restore(); text(c, str(f), 560, y - 44, 92, q('FFF6D8'), stroke=9)
        if f > a:      # two half flights down to the floor below
            for k, (xa, ya, xb, yb) in enumerate(((430, y, 170, y + 85), (170, y + 85, 430, y + 170))): line(c, [(xa, ya), (xb, yb)], 22, ink); line(c, [(xa, ya), (xb, yb)], 11, q('B4C8CC')); line(c, [(xa, ya - 46), (xb, yb - 46)], 5, q('E5484F'))
    y = fy23(car)
    if glow_ > .02: glow(c, 765, y - 75, 260, rgb('FFB95A'), .75 * glow_)
    rrect_(c, 682, y - 150, 166, 150, 8, mix(q('8A6A4A'), rgb('FFCF7E'), glow_), 11, ink); c.save(); c.translate(765, y - 6); c.scale(150, 150); (inside(c) if inside else None); c.restore(); rrect_(c, 690, y - 162, 150, 16, 4, q(BR23), 7, ink)
    if doors < .98: w = 75 * (1 - doors); [(c.rectangle(690 if k < 0 else 840 - w, y - 142, w, 138), fill_stroke(c, q(BR23), 6, ink)) for k in (-1, 1)]
    if dark > .02: c.push_group(); c.set_source_rgba(.02, .02, .08, dark); c.paint(); c.set_operator(cairo.OPERATOR_DEST_OUT); soft(c, 765, y - 75, 210, 200, (0, 0, 0), .95 * glow_); c.set_operator(cairo.OPERATOR_OVER); g = c.pop_group(); c.set_source(g); c.paint()
def onsect23(f, p):
    """A place on the stairs of section23, p of the way from floor f to the one below."""
    y = fy23(f); return (lerp(430, 170, p * 2), y + 85 * p * 2, -1) if p < .5 else (lerp(170, 430, p * 2 - 1), y + 85 + 85 * (p * 2 - 1), 1)

# ---------------- out of the building ----------------
def exitdoor23(c, x, y, w, t, letter, cold=0.0, warm=0.0, lit=.85, open_=0.0, outside=None, k=1.0, good=0.0, bad=0.0):
    """One of the last two doors. cold: frost on it; warm: light under it, and a smell of waffles."""
    h = w * 1.95; ink = mink(lit); q = lambda v: mt(v, lit); lw = w * .035
    if warm > .02: glow(c, x, y, w * 1.3, rgb('FF9A3D'), .60 * warm); poly(c, [(x - w * .44, y), (x + w * .44, y), (x + w * .8, y + w * 1.0), (x - w * .8, y + w * 1.0)]); lgrad(c, 0, y, 0, y + w, ((0, 'FFB95A', .70 * warm), (1, 'FFB95A', 0))); c.fill()
    if cold > .02: soft(c, x, y + 10, w * .8, w * .20, rgb('BFEBFF'), .55 * cold)
    rrect_(c, x - w * .56, y - h - w * .07, w * 1.12, h + w * .07, w * .02, q('8A93B8'), lw, ink); c.rectangle(x - w * .48, y - h, w * .96, h); fillc(c, '0E1230')
    if open_ > .02 and outside: c.save(); c.rectangle(x - w * .48, y - h, w * .96, h); c.clip(); outside(c); c.restore()
    a = open_ * 1.35; wd = w * .96 * math.cos(a); sk = w * .16 * math.sin(a); C = mix(q('5E8290'), rgb('9CCBE6'), .55 * cold); C = mix(C, rgb('C9744A'), .45 * warm); P = [(x - w * .48, y - h), (x - w * .48 + wd, y - h - sk), (x - w * .48 + wd, y + sk), (x - w * .48, y)]; poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, C, lw * .9, ink)
    if open_ < .3:
        rrect_(c, x - w * .36, y - h * .46, w * .72, w * .11, w * .04, q('C9D0EE'), lw * .7, ink)
        if warm > .02: c.rectangle(x - w * .46, y - w * .035, w * .92, w * .035); fillc(c, mix(rgb('FFB95A'), (1, 1, .8), .4 + .3 * math.sin(t * 6)), warm)
        if cold > .02:
            c.save(); c.rectangle(x - w * .47, y - h * .995, w * .94, h * .985); c.clip(); R = random.Random(4)
            for cx, cy in ((x - w * .48, y - h), (x + w * .48, y - h), (x - w * .48, y), (x + w * .48, y)):
                g = cairo.RadialGradient(cx, cy, 0, cx, cy, w * .62); g.add_color_stop_rgba(0, 1, 1, 1, .92 * cold); g.add_color_stop_rgba(.55, .85, .95, 1, .45 * cold); g.add_color_stop_rgba(1, .8, .93, 1, 0); c.set_source(g); c.paint(); sx, sy = (1 if cx < x else -1), (1 if cy < y - h / 2 else -1)
                for _ in range(7):
                    an = R.uniform(.1, 1.45); L_ = R.uniform(.25, .55) * w; ex, ey = cx + sx * math.cos(an) * L_, cy + sy * math.sin(an) * L_; line(c, [(cx, cy), (ex, ey)], w * .014, (1, 1, 1), .8 * cold)
                    for v in (.45, .7): px, py = lerp(cx, ex, v), lerp(cy, ey, v); [line(c, [(px, py), (px + math.cos(math.atan2(ey - cy, ex - cx) + g_ * .8) * L_ * .18, py + math.sin(math.atan2(ey - cy, ex - cx) + g_ * .8) * L_ * .18)], w * .010, (1, 1, 1), .8 * cold) for g_ in (-1, 1)]
            c.restore(); [poly(c, [(x - w * .52 + w * .13 * i, y - h - w * .02), (x - w * .43 + w * .13 * i, y - h - w * .02), (x - w * .475 + w * .13 * i, y - h + w * (.10 + .07 * (i * 5 % 3)))]) or fill_stroke(c, rgb('DDF3FF'), lw * .45, ink) for i in range(8)]
    rrect_(c, x - w * .30, y - h - w * .36, w * .60, w * .24, w * .04, rgb('1E7A4A'), lw * .8, INK); text(c, 'EXIT', x, y - h - w * .17, w * .19, PAPER)
    if k > .03 and open_ < .1:
        r = w * .24 * k; yy = y - h * .72; c.new_path(); c.arc(x, yy, r, 0, 2 * math.pi); fill_stroke(c, EMBER if letter == 'A' else TEAL, lw * 1.3, INK); text(c, letter, x, yy + r * .42, r * 1.25, PAPER)
def hotel23(c, x, y, s, t, tod='night', fire=1.0, burnt=0.0, lit=None, lobby=1.0, sign=1.0, smoke=1.0):
    """The hotel from the street: nine floors. x, y: ground in the middle; s: width."""
    lit = lit if lit is not None else (.62 if tod == 'night' else 1.0); ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s); lw = .012; fh = .165; H9 = .30 + 9 * fh
    rrect_(c, -.5, -H9, 1.0, H9, .01, q('B5654E'), lw, ink); [line(c, [(-.5, -.30 - fh * i), (.5, -.30 - fh * i)], .010, ink, .45) for i in range(1, 9)]; rrect_(c, -.54, -H9 - .06, 1.08, .075, .01, q('E8D3B0'), lw, ink); rrect_(c, -.30, -H9 - .17, .60, .11, .01, q('9C5342'), lw, ink)
    for f in range(9):
        for i in range(5):
            wx, wy = -.38 + .19 * i, -.30 - fh * f - .145; hot = f == 8
            if hot and fire > .02: glow(c, wx, wy + .05, .16, rgb('FF7A2E'), .65 * fire * flick19(t, i))
            on = ((f * 5 + i * 3) % 4 == 0); rrect_(c, wx - .058, wy - .008, .116, .122, .004, q('F6E6CC'), lw * .8, ink); c.rectangle(wx - .046, wy + .004, .092, .098)
            if hot and fire > .02: lgrad(c, 0, wy, 0, wy + .10, ((0, 'FF6438', 1), (1, 'FFD24A', 1))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .6); c.stroke()
            else: fill_stroke(c, q('1C1626') if hot and burnt else (mix(q('2A3468'), rgb('FFCB6B'), .85) if on and tod == 'night' else (q('2A3468') if tod == 'night' else rgb('9CC4E8'))), lw * .6, ink)
            line(c, [(wx, wy + .004), (wx, wy + .102)], .006, ink); (soft(c, wx, wy - .03, .07, .07, rgb('120C14'), .75 * burnt) if hot and burnt else None)
    if smoke > .02:
        for i in range(14): v = (t * .16 + i / 14) % 1; R = random.Random(i); xx = -.34 + .17 * (i % 5) + .22 * v * (1 + .4 * (i % 3)); r = (.05 + .17 * v); c.new_path(); c.arc(xx, -H9 + .06 - .62 * v, r, 0, 2 * math.pi); fillc(c, rgb('3A3448' if tod == 'night' else 'B9A9B8'), smoke * (.60 if tod == 'night' else .42) * (1 - v) * min(1, v * 8))
    # the lobby
    rrect_(c, -.5, -.30, 1.0, .30, .004, q('8E4A3E'), lw, ink); (glow(c, 0, -.12, .5, rgb('FFC46A'), .55 * lobby) if tod == 'night' else None); rrect_(c, -.21, -.235, .42, .235, .006, mix(q('3A2A40'), rgb('FFD78A'), .85 * lobby), lw, ink); [line(c, [(-.21 + .105 * i, -.235), (-.21 + .105 * i, 0)], .009, ink) for i in range(1, 4)]; path(c, ('M', -.27, -.235), ('L', .27, -.235), ('L', .33, -.175), ('L', -.33, -.175), 'Z'); fill_stroke(c, q('C8354A'), lw, ink); [poly(c, [(-.27 + .108 * i, -.235), (-.216 + .108 * i, -.235), (-.264 + .132 * i, -.175), (-.33 + .132 * i, -.175)]) or fillc(c, q('FFF0D8')) for i in range(5)]
    [rrect_(c, k * .36 - .075, -.215, .15, .13, .006, mix(q('2A3468'), rgb('FFCB6B'), .7 * lobby if tod == 'night' else .1), lw * .8, ink) for k in (-1, 1)]
    # the sign
    rrect_(c, .53, -H9 + .10, .15, .86, .02, q('2A2440'), lw, ink)
    for i, ch in enumerate('HOTEL'): on = sign * (1 if not (ch == 'T' and math.sin(t * 9) > .7) else .3); (glow(c, .605, -H9 + .22 + .155 * i, .16, rgb('FF5A7A'), .65 * on) if tod == 'night' else None); text(c, ch, .605, -H9 + .265 + .155 * i, .135, mix(q('7A4A5A'), rgb('FFD0DA'), on))
    c.restore()

# ---------------- the rest of the night ----------------
def him23(c, x, y, s, key=1.0, swing=0.0, nose=False, **k):
    """The hero without his pack (he left his things in the room), with the room key hanging from his pocket."""
    k.setdefault('pack', False); f = k.get('facing', 1); P = hero(c, x, y, s, **k); hx, hy = P['hip']
    if key > .02: c.save(); c.translate(hx + f * s * .070, hy - s * .035); c.rotate(swing); c.scale(s, s); line(c, [(0, 0), (0, .045)], .020, INK); rrect_(c, -.036, .035, .072, .105, .014, rgb('C8354A'), .013); [line(c, [(-.016, yy), (.016, yy)], .010, PAPER) for yy in (.075, .105)]; c.restore()
    if nose: hd, r, w = P['head'], P['r'], s * .050; h = (hd[0] + f * r * .22, hd[1] + r * .36); a = (P['shoulder'][0], P['shoulder'][1] + s * .045); e = joint(*a, *h, s * .13, s * .13, -f); limb(c, [a, e, h], w * 1.75); limb(c, [a, e, h], w * .98, TEAL); c.new_path(); c.arc(*h, w * .95, 0, 2 * math.pi); fill_stroke(c, EMBER, w * .42)
    return P
def crawl23(c, x, y, s, t, v=8.0, look=(1, 0), key=1.0, **face):
    """On hands and knees, to the right. x, y: the floor under his middle; s: as tall as he stands."""
    r = s * .185; w = s * .050; b = .012 * s * math.sin(t * v * 2); hip, sh = (x - s * .17, y - s * .27 + b), (x + s * .13, y - s * .30 - b); a = math.sin(t * v)
    def leg(k, col=None): kn = (hip[0] + s * (.05 + .055 * k), y - s * .025); ft = (kn[0] - s * .17, y - s * (.02 + .03 * max(0, k))); limb(c, [hip, kn, ft], w * 1.5); c.save(); c.translate(ft[0] - s * .01, ft[1]); c.rotate(.9); rr(c, -s * .035, -s * .045, s * .07, s * .085, s * .024); fill_stroke(c, EMBER, w * .42); c.restore()
    def arm(k): h = (sh[0] + s * (.06 + .07 * k), y - s * (.025 + .03 * max(0, -k))); e = joint(sh[0], sh[1] + s * .02, *h, s * .145, s * .145, 1); limb(c, [(sh[0], sh[1] + s * .02), e, h], w * 1.75); limb(c, [(sh[0], sh[1] + s * .02), e, h], w * .98, TEAL); c.arc(*h, w * .80, 0, 2 * math.pi); fill_stroke(c, EMBER, w * .42)
    leg(-a); arm(a); limb(c, [hip, sh], s * .185); limb(c, [hip, sh], s * .142, TEAL)
    if key > .02: c.save(); c.translate(hip[0] + s * .02, hip[1] + s * .04); c.rotate(.3 * math.sin(t * v)); c.scale(s, s); line(c, [(0, 0), (0, .045)], .020, INK); rrect_(c, -.036, .035, .072, .105, .014, rgb('C8354A'), .013); [line(c, [(-.016, yy), (.016, yy)], .010, PAPER) for yy in (.075, .105)]; c.restore()
    leg(a); arm(-a); head(c, sh[0] + s * .12, sh[1] - s * .11, r, look=look, halo=False, **face)
def runner23(c, x, y0, w0, y1, w1, k, lit=1.0, t=0.0):
    """A red carpet that unrolls itself, from y0 (width w0) to y1 (width w1)."""
    if k <= .02: return
    ink = mink(lit); y, w = lerp(y0, y1, k), lerp(w0, w1, k); poly(c, [(x - w0 / 2, y0), (x + w0 / 2, y0), (x + w / 2, y), (x - w / 2, y)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('C22F48', lit), 9, ink); [line(c, [(x + s_ * w0 * .42, y0), (x + s_ * w * .42, y)], 7, mt('E8B452', lit)) for s_ in (-1, 1)]
    up = 1 if y1 > y0 else -1; r = w * lerp(.17, .05, k); yy = y - up * r * .1; rrect_(c, x - w * .54, yy - r, w * 1.08, 2 * r, r, mt('A8243C', lit), 9, ink); [(c.new_path(), c.arc(x + s_ * w * .54, yy, r * .5, 0, 2 * math.pi), c.set_source_rgb(*mt('E8B452', lit)), c.set_line_width(5), c.stroke()) for s_ in (-1, 1)]
def radio23(c, x, y, s, tm='2:14', t=0.0, lit=1.0, rot=0.0):
    """A clock radio on short legs. x, y: under it; s: width."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); [rrect_(c, k * .34 - .05, -.05, .10, .06, .01, q('23264A'), .016, ink) for k in (-1, 1)]; rrect_(c, -.5, -.52, 1.0, .48, .09, q('3E4A8E'), .024, ink); rr(c, -.46, -.49, .92, .10, .05); fillc(c, (1, 1, 1), .16)
    glow(c, -.10, -.27, .60, rgb('FF5A3D'), .45); rrect_(c, -.43, -.42, .66, .29, .04, '170A12' if 0 else rgb('170A12'), .018, ink); text(c, tm, -.10, -.185, .25, rgb('FF6A4A')); [line(c, [(.30, -.40 + .055 * i), (.43, -.40 + .055 * i)], .022, ink) for i in range(5)]; rrect_(c, -.22, -.575, .30, .055, .02, q('E8B452'), .016, ink); c.restore()
def bedside23(c, t, lit=.80, tm='2:14', key=None, shaking=0.0, smoke=None, lamp=0.0, letter=True):
    """The table next to his bed. key: (x, y, size, rotation) or None."""
    P = FL23[9]; ink = mink(lit); q = lambda v: mt(v, lit); c.set_source_rgb(*q(P['wall'])); c.paint(); [motif23(c, P['motif'], i * 150 - 20, 330 + 150 * j + (75 if i % 2 else 0), 96, q(P['trim']), .22) for i in range(9) for j in range(6)]
    rrect_(c, -160, 560, 330, 1300, 60, q('6A3A34'), 14, ink); rrect_(c, -160, 860, 420, 900, 70, q('E9E2F4'), 14, ink); rrect_(c, -200, 1060, 440, 900, 50, q('8F9BE0'), 14, ink)      # his bed
    line(c, [(970, 1010), (970, 760)], 34, ink); line(c, [(970, 1010), (970, 760)], 16, q(BR23)); oval(c, 970, 1000, 90, 22); fill_stroke(c, q(BR23), 11, ink); path(c, ('M', 840, 780), ('L', 900, 560), ('L', 1040, 560), ('L', 1100, 780), 'Z'); fill_stroke(c, mix(q('C9B6D8'), rgb('FFE9B0'), lamp), 13, ink)
    rrect_(c, 250, 1004, 900, 74, 14, q('9A5A40'), 13, ink); rrect_(c, 296, 1078, 820, 800, 8, q('7E4632'), 13, ink); rrect_(c, 356, 1124, 700, 210, 12, q('8E5038'), 11, ink); c.new_path(); c.arc(706, 1230, 30, 0, 2 * math.pi); fill_stroke(c, q(BR23), 10, ink)
    radio23(c, 520 + 5 * sm23(t, 71) * shaking, 1002, 400, tm, t, max(lit, .9), .014 * sm23(t, 63) * shaking)
    if key: key23(c, *key[:3], key[3], '909', max(lit, .95))
    if smoke is not None: smoke19(c, t, smoke, .5, 900)
def inlift23(c, t, open_=1.0, outside=None, num='9', press=0.0, lamp=1.0, lit=1.0, runner=0.0):
    """Inside the car, looking out through the door (x 190..890, y 400..1240). outside(c): the floor it stopped at."""
    L_ = lit * (.30 + .70 * lamp); ink = mink(L_); q = lambda v: mt(v, L_); x0, x1, y0, y1 = 190, 890, 400, 1240; o = clamp(open_)
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip(); c.set_source_rgb(*rgb('1C0F1C')); c.paint()
    if o > .01 and outside: c.save(); w = (x1 - x0) / 2 * o; c.rectangle(540 - w, y0, 2 * w, y1 - y0); c.clip(); outside(c); c.restore()
    if o < .995: w = (x1 - x0) / 2; leaf23(c, x0 - w * o, y1, w, y1 - y0, -1, L_); leaf23(c, 540 + w * o, y1, w, y1 - y0, 1, L_)
    c.restore(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_rgb(*ink); c.set_line_width(16); c.stroke()
    [(poly(c, [(540 + k * 1300, -60), (540 + k * 640, -60), (540 + k * 350, y0), (540 + k * 350, y1), (540 + k * 900, 1990), (540 + k * 1300, 1990)]), fill_stroke(c, q('B0703E'), 13, ink)) for k in (-1, 1)]; poly(c, [(-100, -60), (1180, -60), (x1, y0), (x0, y0)]); fill_stroke(c, q('C98A4C'), 13, ink); poly(c, [(x0, y1), (x1, y1), (1440, 1990), (-360, 1990)]); fill_stroke(c, q('B83246'), 13, ink); [line(c, [(540 + k * 300, y1), (540 + k * 800, 1990)], 12, q('E8B452')) for k in (-1, 1)]
    line(c, [(x0, y1), (x1, y1)], 24, ink); line(c, [(x0, y1), (x1, y1)], 12, q(BR23)); [line(c, [(540 + k * 354, y0 + 10), (540 + k * 354, y1 - 8)], 26, q(BR23)) for k in (-1, 1)]; [line(c, [(540 + k * 372, 850), (540 + k * 540, 880)], 26, ink) or line(c, [(540 + k * 372, 850), (540 + k * 540, 880)], 13, q(BR23)) for k in (-1,)]
    rrect_(c, 390, 300, 300, 84, 14, rgb('1A0E1A'), 11, ink); text(c, num, 540, 364, 74, rgb('FF8A3D')); poly(c, [(610, 330), (654, 330), (632, 356)]); fillc(c, rgb('FF8A3D') if math.sin(t * 9) > 0 else rgb('6A3A2A'))
    rrect_(c, 914, 560, 146, 460, 18, q(BR23), 12, ink)      # the buttons
    for i in range(9): bx, by = 952 + 70 * (i % 2), 980 - 82 * (i // 2); on = (i == 0) * press; c.new_path(); c.arc(bx, by, 28, 0, 2 * math.pi); fill_stroke(c, mix(q('F4E6C8'), rgb('FF8A3D'), on), 8, ink); text(c, str(i + 1), bx, by + 14, 38, ink); (glow(c, bx, by, 90, rgb('FF9A3D'), .8 * on) if on > .02 else None)
    if lamp > .02: glow(c, 540, 60, 900, rgb('FFE0A0'), .40 * lamp); oval(c, 540, 130, 150, 34); fillc(c, mix(q('FFE9B0'), (1, 1, .9), lamp))
def dummy23(c, x, y, s, lit=1.0, back=False, hat=0.0, soot=0.0, t=0.0):
    """A crash test dummy. Somebody has to show what happens. x, y: floor; s: height; hat: how far it has flown off."""
    q = lambda v: mix(mt(v, lit), rgb('2A1C22'), .5 * soot); ink = mink(lit); c.save(); c.translate(x, y); c.scale(s, s); Y_ = q('F2C14E'); lw = .022
    def mark(cx, cy, r): [(c.new_path(), c.move_to(cx, cy), c.arc(cx, cy, r, a * math.pi / 2, (a + 1) * math.pi / 2), c.close_path(), fillc(c, ink if a % 2 else q('FFF6E9'))) for a in range(4)]; c.new_path(); c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    for k in (-1, 1): line(c, [(k * .07, -.36), (k * .08, -.03)], .105, ink); line(c, [(k * .07, -.36), (k * .08, -.03)], .062, Y_); c.new_path(); c.arc(k * .075, -.20, .036, 0, 2 * math.pi); fill_stroke(c, q('5A6188'), lw * .7, ink); rrect_(c, k * .085 - .055, -.045, .11, .05, .02, q('5A6188'), lw * .8, ink); line(c, [(k * .13, -.60), (k * .19, -.44), (k * .17, -.30)], .092, ink); line(c, [(k * .13, -.60), (k * .19, -.44), (k * .17, -.30)], .052, Y_)
    rrect_(c, -.135, -.66, .27, .33, .07, Y_, lw * 1.2, ink); mark(0, -.52, .062); line(c, [(0, -.70), (0, -.64)], .07, ink); c.new_path(); c.arc(0, -.82, .145, 0, 2 * math.pi); fill_stroke(c, Y_, lw * 1.2, ink); mark(0 if back else -.0, -.90 if not back else -.82, .042 if not back else .070)
    if not back: [(oval(c, k * .055, -.80, .018, .026), fillc(c, ink)) for k in (-1, 1)]; line(c, [(-.045, -.735), (.045, -.735)], .016, ink)
    c.save(); c.translate(.10 * hat, -.945 - .30 * hat); c.rotate(.9 * hat); rrect_(c, -.19, -.022, .38, .040, .018, q('7A4A5A'), lw * .8, ink); rrect_(c, -.105, -.155, .21, .140, .03, q('7A4A5A'), lw * .8, ink); line(c, [(-.10, -.045), (.10, -.045)], .030, q('E8B452')); c.restore(); c.restore()
def warmwave23(c, P, t, a=1.0, w=30, col='FFD27A', head_=True):
    """The smell of waffles, on its way. P: the points it goes through."""
    n = 64; Q = []
    for i in range(n + 1): u = i / n * (len(P) - 1); j = min(len(P) - 2, int(u)); f = u - j; f = f * f * (3 - 2 * f); x, y = lerp(P[j][0], P[j + 1][0], f), lerp(P[j][1], P[j + 1][1], f); a_ = math.sin(math.pi * i / n) ** .5; Q.append((x + 15 * a_ * math.sin(i * .36 - t * 7), y + 9 * a_ * math.sin(i * .36 - t * 7 + 1)))
    for k, (ww, al) in enumerate(((w * 2.2, .20), (w, .55), (w * .4, .9))): line(c, Q, ww, mix(rgb(col), (1, 1, 1), .3 * k), a * al)
    if head_: x, y = Q[-1]; c.save(); c.translate(x, y); line(c, [(0, 0), (-w * .9, -w * 1.1)], w * .8, mix(rgb(col), (1, 1, 1), .4), a); line(c, [(0, 0), (-w * 1.1, w * .7)], w * .8, mix(rgb(col), (1, 1, 1), .4), a); c.restore()
def mop23(c, x, y, s, t=0.0, lit=1.0, wave=1.0):
    """What was really in there: a mop, a robe on a hanger, five curlers, two rubber gloves and a paper plate. x, y: floor; s: height."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = .020; c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.rotate(.025 * sm23(t, 5))
    path(c, ('M', -.16, 0), ('L', -.13, -.16), ('L', .13, -.16), ('L', .16, 0), 'Z'); fill_stroke(c, q('5E8290'), lw, ink); line(c, [(0, -.12), (0, -.90)], .052, ink); line(c, [(0, -.12), (0, -.90)], .024, q('C98A48'))
    for k in (-1, 1):
        hx, hy = k * (.47 + .02 * sm23(t, 9, k) * wave), -.70 + .05 * sm23(t, 9, k) * wave; line(c, [(k * .10, -.66), (k * .30, -.58), (hx, hy)], .110, ink); line(c, [(k * .10, -.66), (k * .30, -.58), (hx, hy)], .070, q('F29BB0')); c.save(); c.translate(hx, hy); c.rotate(k * .5); rrect_(c, -.045, -.075, .09, .11, .03, q('FFD24A'), lw * .8, ink); [line(c, [(-.036 + .024 * i, -.07), (-.050 + .034 * i, -.135)], .040, ink) for i in range(4)]; [line(c, [(-.036 + .024 * i, -.07), (-.050 + .034 * i, -.135)], .020, q('FFD24A')) for i in range(4)]; c.restore()
    path(c, ('M', -.25, -.10), ('C', -.24, -.32, -.18, -.58, -.12, -.69), ('L', .12, -.69), ('C', .18, -.58, .24, -.32, .25, -.10), 'Z'); fill_stroke(c, q('F29BB0'), lw * 1.2, ink); path(c, ('M', -.06, -.69), ('L', 0, -.52), ('L', .06, -.69), 'Z'); fill_stroke(c, q('FFF6E9'), lw * .7, ink); line(c, [(-.19, -.40), (.19, -.40)], .058, ink); line(c, [(-.19, -.40), (.19, -.40)], .034, q('E5484F')); [(oval(c, a, b, .022, .022), fillc(c, q('FFF6E9'))) for a, b in ((-.12, -.28), (.10, -.22), (-.05, -.18), (.15, -.32), (-.09, -.50), (.11, -.50))]
    c.save(); c.translate(0, -.82); c.rotate(.06 * sm23(t, 4)); [line(c, [(-.02 + .03 * i, -.12), (-.18 + .045 * i, -.02 + .05 * (i % 2)), (-.20 + .050 * i, .10 + .03 * (i % 3))], .046, ink) for i in range(9)]; [line(c, [(-.02 + .03 * i, -.12), (-.18 + .045 * i, -.02 + .05 * (i % 2)), (-.20 + .050 * i, .10 + .03 * (i % 3))], .024, q('E9E2D4')) for i in range(9)]
    c.new_path(); c.arc(0, .0, .135, 0, 2 * math.pi); fill_stroke(c, q('FFF9EE'), lw, ink); c.new_path(); c.arc(0, 0, .105, 0, 2 * math.pi); c.set_source_rgba(*ink, .22); c.set_line_width(.010); c.stroke(); M_ = q('3A55C8'); [(c.new_path(), c.arc(k * .048, -.022, .020, 0, 2 * math.pi), fillc(c, M_)) for k in (-1, 1)]; c.new_path(); c.arc(.004, .008, .062, .12 * math.pi, .92 * math.pi); c.set_source_rgb(*M_); c.set_line_width(.018); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for dx, dy, an in ((-.11, -.12, -.6), (0, -.165, 0), (.11, -.12, .6), (-.165, -.01, -1.4), (.165, -.01, 1.4)): c.save(); c.translate(dx, dy); c.rotate(an); rrect_(c, -.062, -.040, .124, .080, .035, q('FF7AB0'), lw * .8, ink); [line(c, [(-.03 + .03 * i, -.03), (-.03 + .03 * i, .03)], .010, ink, .6) for i in range(3)]; c.restore()
    c.restore(); c.restore()
def momback23(c, x, y, s, t=0.0, lit=1.0):
    """The real one, from behind, on her way down. She has the hotel towels. x, y: floor; s: height."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = .020; p = t * 9; b = .012 * abs(math.sin(p)); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k in (-1, 1): yy = -.03 * max(0, math.sin(p) * k); line(c, [(k * .085, -.16), (k * .085, -.04 + yy)], .085, ink); line(c, [(k * .085, -.16), (k * .085, -.04 + yy)], .050, q('E8B493')); rrect_(c, k * .085 - .065, -.055 + yy, .13, .062, .028, q('FF7AB0'), lw, ink)
    c.translate(0, -b); path(c, ('M', -.25, -.13), ('C', -.25, -.34, -.20, -.60, -.13, -.70), ('L', .13, -.70), ('C', .20, -.60, .25, -.34, .25, -.13), 'Z'); fill_stroke(c, q('5BB6E8'), lw * 1.2, ink); [(oval(c, a, bb, .024, .024), fillc(c, q('FFF6E9'))) for a, bb in ((-.13, -.28), (.09, -.22), (-.03, -.36), (.15, -.38), (-.12, -.50), (.06, -.55), (-.02, -.20))]; line(c, [(-.205, -.43), (.205, -.43)], .060, ink); line(c, [(-.205, -.43), (.205, -.43)], .036, q('3E8CC4'))
    sw = .06 * math.sin(p); line(c, [(.15, -.62), (.29, -.50), (.27 + sw, -.36)], .105, ink); line(c, [(.15, -.62), (.29, -.50), (.27 + sw, -.36)], .066, q('5BB6E8')); c.new_path(); c.arc(.27 + sw, -.34, .040, 0, 2 * math.pi); fill_stroke(c, q('E8B493'), lw * .8, ink); c.new_path(); c.arc(.27 + sw, -.26, .070, math.pi, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(.026); c.stroke(); rrect_(c, .16 + sw, -.26, .22, .17, .03, q('8A4B3A'), lw, ink); rrect_(c, .25 + sw, -.265, .04, .05, .01, q(BR23), lw * .7, ink)
    [rrect_(c, -.43, -.47 + .062 * i, .25, .060, .024, q('FFF9EE'), lw * .8, ink) for i in range(3)]; line(c, [(-.15, -.62), (-.31, -.50), (-.24, -.30)], .105, ink); line(c, [(-.15, -.62), (-.31, -.50), (-.24, -.30)], .066, q('5BB6E8'))
    c.save(); c.translate(0, -.82); c.rotate(.05 * math.sin(p)); c.new_path(); c.arc(0, 0, .150, 0, 2 * math.pi); fill_stroke(c, q('8A5A3C'), lw * 1.1, ink)
    for dx, dy, an in ((-.11, -.12, -.6), (0, -.165, 0), (.11, -.12, .6), (-.165, .01, -1.5), (.165, .01, 1.5), (-.062, -.070, 0), (.062, -.070, 0), (-.108, .012, 0), (0, .012, 0), (.108, .012, 0), (-.062, .092, 0), (.062, .092, 0)): c.save(); c.translate(dx, dy); c.rotate(an); rrect_(c, -.053, -.036, .106, .072, .034, q('FF7AB0'), lw * .7, ink); [line(c, [(-.026 + .026 * i, -.026), (-.026 + .026 * i, .026)], .008, ink, .6) for i in range(3)]; c.restore()
    c.restore(); c.restore()
def dz23(v): z = 1 + 1.9 * v; return 262 + 1150 / z, 660 / z, z      # looking down a flight: height on the picture, half its width and how small things are. v: 0 next to us, 1 on the landing
def downstairs23(c, t, num=6, lit=.82, lanes=0.0, left=None, him=None, n=13):
    """A flight of stairs from its top. left(c), him(c): drawn on it; lanes: arrows for who walks where."""
    ink = mink(lit); q = lambda v: mt(v, lit); col = '4F7C88'; Y1, W1, _ = dz23(1); c.set_source_rgb(*q(mix(rgb(col), (1, 1, 1), .10))); c.paint()
    for k in (-1, 1):
        poly(c, [(540 + k * W1, -40), (540 + k * W1, Y1), (540 + k * 1060, 1412 + 520), (540 + k * 1060, -40)]); fill_stroke(c, q(mix(rgb(col), INK, .10 if k < 0 else .22)), 12, ink)
        for j in range(9): a, b = 130 + j * 58, -560 + j * 262; line(c, [(540 + k * W1, a), (540 + k * 1060, b)], 4, q(mix(rgb(col), (1, 1, 1), .22)), .45)
    text(c, str(num), 540, 560, 270, q('FFD24A')); line(c, [(400, 640), (680, 640)], 0.1, ink); glow(c, 540, 300, 420, rgb('DFFFF4'), .30 * lit); line(c, [(450, 318), (630, 318)], 30, ink); line(c, [(450, 318), (630, 318)], 15, mix(q('8AA0A8'), rgb('F4FFF8'), lit))
    for i in range(n, -3, -1):
        ya, wa, _ = dz23(i / n); yb, wb, _ = dz23((i + 1) / n) if i < n else (Y1 - 26, W1, 1); poly(c, [(540 - wa, ya), (540 + wa, ya), (540 + wb, yb), (540 - wb, yb)]); fill_stroke(c, q('B4C8CC' if i % 2 else 'A6BCC2'), 7, ink); g = (ya - yb) * .20; line(c, [(540 - wb * .97, yb + g), (540 + wb * .97, yb + g)], max(3, g * .9), q('FFD24A'), .85)
    if lanes > .02:
        for k, cl, v0, v1 in ((1, '39C46D', .02, .62), (-1, 'FF6438', .62, .02)):
            P = lambda v, u: (540 + k * dz23(v)[1] * u, dz23(v)[0]); m = lerp(v0, v1, .72); z = clamp(lanes); m = lerp(v0, m, z); e = lerp(v0, v1, z); c.new_path(); [c.line_to(*p) for p in (P(v0, .38), P(m, .38), P(m, .20), P(e, .50), P(m, .80), P(m, .62), P(v0, .62))]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*rgb(cl), .80); c.fill_preserve(); c.set_source_rgba(*INK, .9); c.set_line_width(9); c.stroke()
    for k in (-1, 1): a, b = (540 + k * W1, Y1 - 150), (540 + k * 900, 1010 if k < 0 else 1010); line(c, [a, b], 30, ink); line(c, [a, b], 14, q('E5484F'))
    if left: left(c)
    if him: him(c)
_city = {}
def city23(tod='night', w=1500, h=2300, hz=1180, seed=23):
    if tod in _city: return _city[tod]
    s, c = surface(w, h); R = random.Random(seed); N = tod == 'night'; vgrad(c, [(i / 3, q) for i, q in enumerate(('0E1138', '22245F', '4A3F86', '7A5A9A') if N else ('5F74D0', 'C98AC0', 'FFA98A', 'FFE3A6'))], 0, hz, w, h)
    if N: [(c.new_path(), c.arc(R.uniform(0, w), R.uniform(0, 760), R.uniform(1, 2.8), 0, 2 * math.pi), fillc(c, (1, 1, 1), R.uniform(.25, .9))) for _ in range(120)]
    for lay, (cl, h0, h1) in enumerate(((('2E2C6C', 'E7A0A8')[not N], 420, 800), (('23235A', 'B884AE')[not N], 220, 560))):
        x = -30
        while x < w:
            bw, bh = R.uniform(90, 190), R.uniform(h0, h1); c.rectangle(x, hz - bh, bw, bh + 10); fillc(c, cl); (c.rectangle(x + bw * .4, hz - bh - 40, 14, 44), fillc(c, cl)) if R.random() < .4 else None
            for i in range(int(bw // 34)):
                for j in range(int(bh // 48)): (c.rectangle(x + 14 + 34 * i, hz - bh + 20 + 48 * j, 14, 22), fillc(c, 'FFD27A' if N else 'FFF3D6', .8 if N else .45)) if R.random() < (.16 if N else .3) else None
            x += bw + R.uniform(-6, 26)
    c.rectangle(0, hz, w, h); fillc(c, '6E78B8' if N else 'E8CFDC'); c.rectangle(0, hz + 150, w, h); fillc(c, '2C3168' if N else '9A8DB0'); line(c, [(0, hz + 150), (w, hz + 150)], 22, rgb('8D97D6' if N else 'FFF4EC')); line(c, [(0, hz), (w, hz)], 10, INK)
    for i in range(26): x = R.uniform(0, w); oval(c, x, hz + 150 + R.uniform(-8, 10), R.uniform(60, 150), R.uniform(16, 34)); fillc(c, 'C9D3F6' if N else 'FFF8F4')      # what is left of the snow
    for i in range(12): line(c, [(i * 190 - 60, hz + 420), (i * 190 + 30, hz + 420)], 16, rgb('5A62A8' if N else 'C9BCD0'))
    _city[tod] = s; return s
def ground23(c, tod='night', dx=-210, dy=0): c.set_source_rgb(*rgb('0E1138' if tod == 'night' else '5F74D0')); c.paint(); blit(c, city23(tod), dx, dy)
GUEST23 = (dict(robe='7FA8E8', skin='E8B493', hair='5A3A2A'), dict(robe='FFF4EC', skin='C98A62', hair='FFFFFF'), dict(robe='6CC06A', skin='F0C4A0', hair='E8A24A'), dict(robe='F2A65A', skin='9A6244', hair='2A2024'))
def guest23(c, x, y, s, kind=0, t=0.0, lit=1.0, look=(0, 0), mood='calm'):
    """The other guests, as they were: 0 pajamas, a nightcap and a pillow; 1 a towel, a green face and cucumber; 2 a small dinosaur with a teddy; 3 a shower cap and a rubber duck. x, y: ground; s: height."""
    G = GUEST23[kind]; q = lambda v: mt(v, lit); ink = mink(lit); lw = .022; b = .006 * sm23(t, 3, kind); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); R_ = q(G['robe']); S_ = q(G['skin'])
    for k in (-1, 1): line(c, [(k * .075, -.22), (k * .08, -.03)], .082, ink); line(c, [(k * .075, -.22), (k * .08, -.03)], .046, S_ if kind != 0 else R_); rrect_(c, k * .08 - .060, -.050, .12, .055, .025, q(('E5484F', 'FF9EC4', '4FA24E', '5BB6E8')[kind]), lw * .9, ink)
    c.translate(0, b); path(c, ('M', -.21, -.16), ('C', -.20, -.36, -.17, -.56, -.11, -.64), ('L', .11, -.64), ('C', .17, -.56, .20, -.36, .21, -.16), 'Z'); fill_stroke(c, R_, lw * 1.2, ink)
    if kind == 0: c.save(); path(c, ('M', -.21, -.16), ('C', -.20, -.36, -.17, -.56, -.11, -.64), ('L', .11, -.64), ('C', .17, -.56, .20, -.36, .21, -.16), 'Z'); c.clip(); [line(c, [(-.18 + .072 * i, -.68), (-.20 + .080 * i, -.14)], .020, q('FFF6E9')) for i in range(6)]; c.restore()
    elif kind != 2: line(c, [(-.18, -.38), (.18, -.38)], .052, ink); line(c, [(-.18, -.38), (.18, -.38)], .030, q('D9C6D8' if kind == 1 else 'C97A32')); path(c, ('M', -.05, -.64), ('L', 0, -.48), ('L', .05, -.64), 'Z'); fill_stroke(c, S_, lw * .7, ink)
    else: oval(c, 0, -.36, .105, .17); fillc(c, q('C9F0B8')); [line(c, [(-.07, -.46 + .07 * i), (.07, -.46 + .07 * i)], .012, q('8FCF86')) for i in range(4)]
    H_ = {0: ((-.15, -.36), (.15, -.36)), 1: ((-.05, -.42), (.06, -.44)), 2: ((-.12, -.34), (.06, -.32)), 3: ((-.20, -.30), (.17, -.46))}[kind]
    if kind == 0: rrect_(c, -.17, -.52, .34, .22, .07, q('FFF9F2'), lw, ink)
    if kind == 2: c.save(); c.translate(0, -.30); [(c.new_path(), c.arc(k * .055, -.105, .028, 0, 2 * math.pi), fill_stroke(c, q('B5774A'), lw * .7, ink)) for k in (-1, 1)]; oval(c, 0, .02, .065, .075); fill_stroke(c, q('B5774A'), lw * .8, ink); c.new_path(); c.arc(0, -.065, .062, 0, 2 * math.pi); fill_stroke(c, q('B5774A'), lw * .8, ink); [(oval(c, k * .024, -.075, .010, .012), fillc(c, ink)) for k in (-1, 1)]; oval(c, 0, -.045, .022, .016); fillc(c, q('F3D2A8')); c.restore()
    if kind == 3: c.save(); c.translate(.19, -.50); path(c, ('M', -.08, .02), ('C', -.10, -.05, -.02, -.05, 0, -.03), ('C', -.03, -.12, .08, -.13, .08, -.05), ('C', .10, .03, .02, .06, -.08, .02), 'Z'); fill_stroke(c, q('FFD83A'), lw * .8, ink); poly(c, [(.08, -.06), (.125, -.045), (.08, -.03)]); fill_stroke(c, q('FF8A2E'), lw * .6, ink); oval(c, .045, -.075, .009, .011); fillc(c, ink); c.restore()
    for k, h in zip((-1, 1), H_): line(c, [(k * .12, -.58), (k * .215, -.45), h], .092, ink); line(c, [(k * .12, -.58), (k * .215, -.45), h], .056, R_); c.new_path(); c.arc(*h, .036, 0, 2 * math.pi); fill_stroke(c, S_, lw * .8, ink)
    c.translate(0, -.78); lx, ly = look[0] * .022, look[1] * .016
    if kind == 2: c.new_path(); c.arc(0, -.02, .175, 0, 2 * math.pi); fill_stroke(c, R_, lw * 1.1, ink); [poly(c, [(-.035 + .001, -.20 - .0), (0, -.27), (.035, -.20)]) or fill_stroke(c, q('F2C14E'), lw * .7, ink)]; [(oval(c, k * .085, -.165, .034, .036), fill_stroke(c, q('FFF6E9'), lw * .7, ink), oval(c, k * .085, -.165, .013, .015), fillc(c, ink)) for k in (-1, 1)]
    c.new_path(); c.arc(0, 0, .140, 0, 2 * math.pi); fill_stroke(c, q('9AD08A') if kind == 1 else S_, lw * 1.1, ink)
    if kind == 1: [(oval(c, k * .055 + lx, -.015, .040, .040), fill_stroke(c, q('D8F2B4'), lw * .7, ink), oval(c, k * .055 + lx, -.015, .022, .022), fillc(c, q('B2DC88'))) for k in (-1, 1)]; path(c, ('M', -.150, -.045), ('C', -.21, -.20, -.10, -.32, .04, -.30), ('C', .20, -.28, .19, -.12, .150, -.045), ('C', .05, -.10, -.05, -.10, -.150, -.045), 'Z'); fill_stroke(c, q('FFFFFF'), lw, ink); line(c, [(-.10, -.10), (.02, -.24)], .012, ink, .5); line(c, [(.02, -.10), (.10, -.22)], .012, ink, .5)
    else:
        for k in (-1, 1): oval(c, k * .052 + lx, .005 + ly, .017, .024); fillc(c, ink)
    if kind == 0: path(c, ('M', -.140, -.035), ('C', -.12, -.17, .08, -.20, .140, -.035), 'Z'); path(c, ('M', -.145, -.030), ('C', -.13, -.20, .02, -.24, .12, -.20), ('C', .20, -.17, .24, -.06, .225, .02), ('C', .19, -.05, .17, -.07, .145, -.030), 'Z'); fill_stroke(c, q('E5484F'), lw, ink); line(c, [(-.140, -.035), (.140, -.035)], .050, ink); line(c, [(-.140, -.035), (.140, -.035)], .030, q('FFF6E9')); c.new_path(); c.arc(.225, .035, .030, 0, 2 * math.pi); fill_stroke(c, q('FFF6E9'), lw * .8, ink); path(c, ('M', -.06, .055), ('C', -.03, .030, .03, .030, .06, .055), ('C', .03, .075, -.03, .075, -.06, .055), 'Z'); fillc(c, q('5A3A2A'))
    if kind == 3: path(c, ('M', -.150, -.030), ('C', -.20, -.24, .20, -.24, .150, -.030), 'Z'); fill_stroke(c, q('8FD8F0'), lw, ink); [(c.new_path(), c.arc(-.12 + .06 * i, -.035, .022, 0, 2 * math.pi), fill_stroke(c, q('DDF6FF'), lw * .6, ink)) for i in range(5)]; [(oval(c, a, b, .014, .014), fillc(c, q('FFFFFF'))) for a, b in ((-.06, -.12), (.03, -.15), (.09, -.10))]
    if mood == 'shock': oval(c, lx, .070, .024, .032); fillc(c, ink)
    else: c.new_path(); c.arc(lx, .045, .036, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*ink); c.set_line_width(.016); c.stroke()
    c.restore()
def campfire23(c, x, y, s, t, k=1.0):
    """x, y: ground; s: width."""
    glow(c, x, y - s * .3, s * 2.2, rgb('FF9A3D'), .50 * k * flick19(t)); oval(c, x, y + s * .02, s * .62, s * .15); fillc(c, '1A1626', .7); [(oval(c, x + math.cos(a) * s * .54, y + s * .02 + math.sin(a) * s * .13, s * .10, s * .075), fill_stroke(c, rgb('6E74A8'), s * .035)) for a in (3.6, 4.2, 4.9, 5.6)]
    c.save(); c.rectangle(x - s, y - s * 2, 2 * s, s * 2.04); c.clip(); flames19(c, x - s * .34, x + s * .34, y + s * .02, s * .95, t, 4, 3, k); c.restore(); [(line(c, [(x - a * s, y + s * .06), (x + b * s, y - s * .08)], s * .17, INK), line(c, [(x - a * s, y + s * .06), (x + b * s, y - s * .08)], s * .10, rgb('8A4B3A'))) for a, b in ((.40, .30), (-.40, -.30))]; [(oval(c, x + math.cos(a) * s * .56, y + s * .05 + math.sin(a) * s * .14, s * .11, s * .085), fill_stroke(c, rgb('8088BC'), s * .035)) for a in (.35, .95, 1.6, 2.2, 2.8)]
