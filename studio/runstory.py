"""The running story (story.md) in pictures: the light that somebody carries, the red ribbon he ties where one has to stop, and the ribbon on our hero's yellow pack. Every episode from Night 26 on takes these from here, so that the light, the walk and the ribbon always look the same.
What one may see of him before L6: a light at the height of his head, a coat, legs. Never a face, never a cap, and never closer than this."""
from assets import *
RIB = rgb('F0283C')
def carrier(c, x, y, s, t, walk=1.0, face=1, a=1.0, lift=1.0, bend=0.0, reach=None, col=rgb('FFF3C9'), dark=(.03, .04, .10), chalk=None, light=1.0, legs=True):
    """Somebody with a light, far away. x, y: the ground under him; s: his height; walk: 0 stands; bend: 0 to 1 he bends down; reach: a point his free hand goes to. chalk: a function (points, width) that draws the lines (hand drawn when the film says that he is made up)."""
    p = t * 4.4 * walk; w = max(2.0, s * .020); ln = chalk or (lambda P, ww: line(c, P, ww, col, .85 * a)); hip = (x - face * s * .10 * bend, y - s * (.46 - .06 * bend)); sh = (x + face * s * (.03 + .20 * bend), y - s * (.80 - .22 * bend)); hd = (sh[0] + face * s * .05, sh[1] - s * .12); st = .14 * (1 if walk else 0)
    F = [(x + face * s * st * math.cos(p), y - s * .05 * max(0, math.sin(p)) * bool(walk)), (x - face * s * st * math.cos(p), y - s * .05 * max(0, -math.sin(p)) * bool(walk))] if walk else [(x - s * .07, y), (x + s * .08, y)]
    if legs:
        for f in F: k = joint(*hip, *f, s * .235, s * .235, -face); line(c, [hip, k, f], s * .07, dark, a); ln([hip, k, f], w)
    coat = [(sh[0] - s * .085, sh[1]), (sh[0] + s * .085, sh[1]), (hip[0] + s * .15, hip[1] + s * .15), (hip[0] - s * .15, hip[1] + s * .15)]; poly(c, coat); fillc(c, dark, a); ln(coat + coat[:1], w)
    L_ = (hd[0] + face * s * .10, hd[1] - s * .02 * lift + s * .012 * math.sin(p * 2)); e = joint(*sh, *L_, s * .13, s * .13, face); line(c, [sh, e, L_], s * .05, dark, a); ln([sh, e, L_], w)
    if reach: e2 = joint(*sh, *reach, s * .17, s * .17, -face); line(c, [sh, e2, reach], s * .05, dark, a); ln([sh, e2, reach], w)
    else: h = (sh[0] - face * s * .10 + face * s * .06 * math.cos(p), sh[1] + s * .30); ln([sh, (sh[0] - face * s * .09, sh[1] + s * .16), h], w)
    f = light * a * (.90 + .10 * noise(t * 1.7)); glow(c, *L_, s * 1.5, SUN, .55 * f); glow(c, *L_, s * .62, SUN_L, .95 * f); c.new_path(); c.arc(*L_, s * .115, 0, 2 * math.pi); c.set_source_rgba(1, .97, .82, f); c.fill(); return L_
def bow(c, x, y, s, t=0.0, wind=.5, lit=1.0, ink=INK, tails=1.0):
    """A red ribbon, tied. x, y: the knot; s: how wide the bow is."""
    q = mix((.03, .04, .10), RIB, .25 + .75 * lit); lw = max(1.5, s * .07)
    for k, L_, ph in ((-1, .95, 0), (1, .80, 1.3)):
        if tails: b = s * .10 * math.sin(t * 5 * wind + ph) * (.3 + wind); P = [(x, y), (x + k * s * .16 + b * .5, y + s * L_ * .5), (x + k * s * .24 + b, y + s * L_ * tails)]; c.new_path(); c.move_to(x - s * .07, y); c.curve_to(P[1][0] - s * .10, P[1][1], P[2][0] - s * .12, P[2][1] - s * .1, P[2][0] - s * .10, P[2][1]); c.line_to(P[2][0], P[2][1] - s * .10); c.line_to(P[2][0] + s * .11, P[2][1] + s * .02); c.curve_to(P[2][0] + s * .10, P[2][1] - s * .2, P[1][0] + s * .10, P[1][1], x + s * .07, y); c.close_path(); fill_stroke(c, mix(q, INK, .10), lw, ink)
    for k in (-1, 1): c.new_path(); c.move_to(x, y); c.curve_to(x + k * s * .15, y - s * .42, x + k * s * .62, y - s * .36, x + k * s * .52, y - s * .02); c.curve_to(x + k * s * .50, y + s * .20, x + k * s * .18, y + s * .16, x, y); c.close_path(); fill_stroke(c, q, lw, ink)
    c.new_path(); c.arc(x, y, s * .13, 0, 2 * math.pi); fill_stroke(c, mix(q, (1, 1, 1), .15), lw, ink)
def heropack(c, x, y, s, t=0.0, ribbon=1.0, facing=1, lit=1.0, **k):
    """Our hero with the ribbon on his yellow pack (from Night 26 on)."""
    r = hero(c, x, y, s, facing=facing, **k); sh = r['shoulder']; (bow(c, sh[0] - facing * s * .185, sh[1] + s * .02, s * .105, t, .6, lit) if ribbon > .5 else None); return r
