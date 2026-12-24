"""Set pieces for Night 14: a moose from the front and from the side (ears, hump, tongue, watch, antlers that come off and can carry a card each), the deep winter trail in five kinds of light, seen along it and across it,
the man from 1991, the next hiker, a notice board, a jail for antler thieves, hooves."""
from assets import *
from assets_ice import lgrad, soft
from assets_sea import pill, cross_, tick_, shake

COOL = (.07, .07, .20)
def mt(col, k, tint=COOL):
    """A colour in less light. 1 = daylight, 0 = almost night."""
    q = rgb(col) if isinstance(col, str) else col; return mix(mix(tint, q, .16), q, clamp(k))
def mink(k): return mix((.03, .03, .09), INK, clamp(k))
def path(c, *q):
    """('M', x, y) ('L', x, y) ('C', x1, y1, x2, y2, x, y) 'Z'. Shorter than writing every call."""
    c.new_path()
    for p in q:
        if p == 'Z': c.close_path()
        elif p[0] == 'M': c.move_to(*p[1:])
        elif p[0] == 'L': c.line_to(*p[1:])
        else: c.curve_to(*p[1:])
def flip_x(q, k): return q if k > 0 else [p if p == 'Z' else (p[0],) + tuple(-v if i % 2 == 0 else v for i, v in enumerate(p[1:])) for p in q]

# ---------------- the moose ----------------
FUR14, FURD, FURL, MUZ, LEGC, ANT, ANTD, ANTL = '7A4C35', '54321F', '9C6A48', 'B98C6C', 'CDB59A', 'EDC98F', 'C08A54', 'FFE8BE'
ANTLER = [('M', -.02, .07), ('C', .12, .12, .27, .09, .36, .00), ('C', .37, .08, .38, .16, .41, .22), ('C', .47, .17, .48, .07, .50, -.01), ('C', .54, .06, .57, .12, .62, .16), ('C', .66, .08, .65, -.02, .66, -.10),
          ('C', .80, -.10, .94, -.12, 1.06, -.18), ('C', 1.16, -.16, 1.26, -.18, 1.34, -.24), ('C', 1.28, -.32, 1.20, -.34, 1.12, -.35), ('C', 1.22, -.39, 1.32, -.44, 1.39, -.52), ('C', 1.31, -.57, 1.20, -.56, 1.11, -.54), ('C', 1.19, -.62, 1.27, -.70, 1.30, -.80), ('C', 1.20, -.81, 1.10, -.76, 1.02, -.70),
          ('C', 1.05, -.80, 1.08, -.90, 1.07, -1.00), ('C', .96, -.98, .88, -.88, .83, -.79), ('C', .82, -.89, .81, -.98, .76, -1.05), ('C', .67, -1.00, .63, -.89, .62, -.78), ('C', .57, -.84, .52, -.90, .45, -.94), ('C', .40, -.85, .41, -.74, .44, -.64), ('C', .34, -.52, .24, -.34, .17, -.20), ('C', .12, -.13, .06, -.09, -.02, -.07), 'Z']
def antler(c, side, s, lit=1.0, lab=None, lab_a=1.0, sheen=0.0, col=ANT, badge=None, good=0.0, bad=0.0, stub=True):
    """One antler, its foot at 0,0. side: 1 grows to the right, -1 to the left. lab: words on the flat part. badge: letter on the outer edge. good, bad: 0..1 how the answer lands."""
    lw = .034; ink = mink(lit); c.save(); c.scale(s, s); Q = flip_x(ANTLER, side)
    path(c, *Q); c.set_line_join(cairo.LINE_JOIN_ROUND); lgrad(c, 0, -1.0, 0, .15, ((0, mt(mix(rgb(ANTL), rgb(col), .4), lit), 1), (.55, mt(col, lit), 1), (1, mt(ANTD, lit), 1))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    c.save(); path(c, *Q); c.clip()
    path(c, *flip_x([('M', .02, .06), ('C', .30, .10, .42, -.06, .62, -.14), ('C', .84, -.20, 1.02, -.24, 1.20, -.24), ('L', 1.2, .4), ('L', 0, .4), 'Z'], side)); fillc(c, mt(ANTD, lit), .55)
    for a, b, d in (((.30, -.12), (.62, -.40), (.80, -.86)), ((.42, -.10), (.80, -.32), (1.12, -.68)), ((.52, -.10), (.88, -.24), (1.20, -.46)), ((.22, -.18), (.46, -.44), (.56, -.78))): c.new_path(); c.move_to(side * a[0], a[1]); c.curve_to(side * b[0], b[1], side * b[0], b[1], side * d[0], d[1]); c.set_source_rgba(*mt(ANTD, lit), .55 if lab is None else .22); c.set_line_width(.022); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if sheen > .01: x = side * lerp(-.1, 1.5, sheen); lgrad(c, x - .16, 0, x + .16, .06, ((0, (1, 1, 1), 0), (.5, (1, 1, 1), .85 * math.sin(math.pi * clamp(sheen))), (1, (1, 1, 1), 0))); c.paint()
    if bad > .01: c.set_source_rgba(.10, .10, .22, .60 * bad); c.paint()
    c.restore()
    if stub: oval(c, side * -.01, .0, .070, .105); fill_stroke(c, mt(ANTD, lit), lw, ink)
    if lab:
        n = len(lab); sz = .22 if max(tw(q, 100) for q in lab) < 190 else .185
        for i, q in enumerate(lab): text(c, q, side * .76, -.42 + (i - (n - 1) / 2) * sz * 1.02 + sz * .36, sz, mink(1) if bad < .5 else mt('8E8AA0', .9))
    if badge:
        bx, by = side * 1.05, -1.02; c.arc(bx, by, .155, 0, 2 * math.pi); fill_stroke(c, EMBER if badge == 'A' else TEAL, .036, INK); text(c, badge, bx, by + .070, .20, PAPER)
    if bad > .01: cross_(c, side * .74, -.44, .30 * out_back(bad, 2), 1.0) if False else _ex(c, side * .74, -.44, .27 * max(.01, out_back(bad, 2)))
    if good > .01: _ok(c, side * .30, -.98, .17 * max(.01, out_back(good, 2.4)))
    c.restore()
def _ex(c, x, y, s):
    for w, col in ((.115, INK), (.066, rgb('F0283C'))): line(c, [(x - s, y - s), (x + s, y + s)], w, col); line(c, [(x + s, y - s), (x - s, y + s)], w, col)
def _ok(c, x, y, s): c.new_path(); c.arc(x, y, s, 0, 2 * math.pi); fill_stroke(c, rgb('39C46D'), s * .22, INK); c.set_line_join(cairo.LINE_JOIN_ROUND); line(c, [(x - s * .46, y + s * .02), (x - s * .10, y + s * .38), (x + s * .50, y - s * .36)], s * .30, PAPER)

def moose_head(c, x, y, r, look=(0, 0), ears=0.0, lick=0.0, blink=0.0, lids=.30, brow=0.0, mouth=0.0, tilt=0.0, ant=(1, 1), lit=1.0, asize=2.25, lab=(None, None), badge=(None, None), good=(0, 0), bad=(0, 0), sheen=(0, 0), bell=1.0, sway=0.0, wide=0.0, tash=1.0, him=0.0, nod=0.0, stubs=True, chew=0.0, steam=0.0, t=0.0, spark=0.0, arot=0.0):
    """Face to face. r: half the width between the ears. ears: 0 out, 1 laid back. lick: 0..1 the tongue goes over the nose. lids: how sleepy. brow: 1 worried, -1 angry. ant: size of each antler, 0 = gone (it leaves a pale spot). him: 1 = the hero as a moose (cap, no moustache)."""
    F, D, Lt, Mz = mt(FUR14, lit), mt(FURD, lit), mt(FURL, lit), mt(MUZ, lit); ink = mink(lit); lw = .085; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink)
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if bell > .01:      # the flap under the chin
        w = .16 * sway; path(c, ('M', -.30, 1.60), ('C', -.34, 2.10, -.26 + w, 2.60, -.05 + w, 2.98), ('C', .02 + w, 3.06, .10 + w, 2.94, .10 + w, 2.84), ('C', .20 + w, 2.50, .34, 2.10, .30, 1.60), 'Z'); fs(D); line(c, [(-.02 + .5 * w, 2.0), (.0 + w, 2.62)], .05, ink, .5)
    for i, k in enumerate((-1, 1)):
        if ant[i] > .01: c.save(); c.translate(k * .44, -.74); c.rotate(k * arot); antler(c, k, asize * ant[i], lit, lab[i], sheen=sheen[i], badge=badge[i], good=good[i], bad=bad[i]); c.restore()
    for k in (-1, 1):      # ears
        c.save(); c.translate(k * lerp(.74, .70, ears), lerp(-.56, -.60, ears)); c.rotate(k * lerp(1.02, 2.02, ears) + .04 * math.sin(t * 5 + k) * (1 - ears)); c.scale(1, lerp(1, .92, ears)); path(c, ('M', -.20, .10), ('C', -.34, -.26, -.24, -.70, .02, -.98), ('C', .24, -.70, .32, -.28, .20, .10), 'Z'); fs(F); path(c, ('M', -.08, .02), ('C', -.16, -.26, -.10, -.54, .02, -.74), ('C', .13, -.52, .17, -.26, .10, .02), 'Z'); fillc(c, mt('D9A58A', lit) if ears < .6 else D); c.restore()
    skull = [('M', 0, -.98), ('C', .42, -.98, .74, -.80, .80, -.46), ('C', .86, -.10, .74, .20, .62, .46), ('C', .56, .72, .66, .90, .78, 1.12), ('C', .92, 1.42, .74, 1.86, .30, 1.92), ('C', .10, 1.95, -.10, 1.95, -.30, 1.92), ('C', -.74, 1.86, -.92, 1.42, -.78, 1.12), ('C', -.66, .90, -.56, .72, -.62, .46), ('C', -.74, .20, -.86, -.10, -.80, -.46), ('C', -.74, -.80, -.42, -.98, 0, -.98), 'Z']
    if mouth > .03 or chew: m = max(mouth, .0); dx = .10 * math.sin(chew); path(c, ('M', -.46 + dx, 1.62), ('C', -.44 + dx, 1.98 + .40 * m, -.20 + dx, 2.12 + .46 * m, dx, 2.12 + .46 * m), ('C', .20 + dx, 2.12 + .46 * m, .44 + dx, 1.98 + .40 * m, .46 + dx, 1.62), 'Z'); fs(mix(Mz, D, .35))
    if mouth > .10: oval(c, 0, 1.90 + .16 * mouth, .26, .16 * mouth + .04); fillc(c, mt('5A1C2C', lit))
    path(c, *skull); fs(F); c.save(); path(c, *skull); c.clip()
    path(c, ('M', -.30, -1.1), ('C', -.20, -.4, -.26, .4, -.34, 1.0), ('L', .34, 1.0), ('C', .26, .4, .20, -.4, .30, -1.1), 'Z'); fillc(c, D, .42)
    path(c, ('M', -1.1, 1.02), ('C', -.6, .84, -.3, .98, 0, .98), ('C', .3, .98, .6, .84, 1.1, 1.02), ('L', 1.1, 2.2), ('L', -1.1, 2.2), 'Z'); fillc(c, Mz)
    for k in (-1, 1): soft(c, k * .74, .0, .34, .7, D, .55); soft(c, k * .30, -.62, .30, .16, Lt, .5)
    c.restore(); path(c, *skull); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    for k in (-1, 1):      # nostrils
        c.save(); c.translate(k * .36, 1.24); c.rotate(k * .45); oval(c, 0, 0, .125, .185); fillc(c, mix(ink, D, .25)); c.restore()
    if tash > .02:      # it has a moustache. So does somebody else
        for k in (-1, 1): path(c, *flip_x([('M', 0, 1.44), ('C', .16, 1.36, .40, 1.40, .60, 1.52), ('C', .72, 1.60, .80, 1.74, .84, 1.90), ('C', .66, 1.90, .44, 1.80, .30, 1.72), ('C', .18, 1.68, .08, 1.68, 0, 1.66), 'Z'], k)); fillc(c, mt('3A2216', lit), tash); c.set_source_rgba(*ink, tash); c.set_line_width(lw * .55); c.stroke()
    elif mouth < .1: c.new_path(); c.move_to(-.30, 1.68); [c.line_to(-.30 + .6 * i / 6, 1.68 + (-.07 if i % 2 else .02)) for i in range(1, 7)]; c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    for i, k in enumerate((-1, 1)):      # eyes
        ex, ey = k * .50, -.10; bw = brow
        if blink > .5: c.new_path(); c.arc(ex, ey - .04, .15, .12 * math.pi, .88 * math.pi); c.set_source_rgb(*ink); c.set_line_width(lw * .9); c.stroke()
        else:
            h = 1 + .45 * wide; q = .165 * h; oval(c, ex, ey, .150 * h, q); fill_stroke(c, mt('FFFFFF', max(lit, .55)) if wide > .2 or him else mt('F2E6D8', max(lit, .5)), lw * .62, ink); px, py = ex + look[0] * .055 * h, ey + .01 + look[1] * .06 * h; c.new_path(); c.arc(px, py, .092 - .018 * wide, 0, 2 * math.pi); fillc(c, mix((.02, .02, .05), INK, .5)); c.new_path(); c.arc(px + .032, py - .036, .030 + .016 * spark, 0, 2 * math.pi); fillc(c, (1, 1, 1))
            if lids > .02 and wide < .2: c.save(); oval(c, ex, ey, .150 * h + .03, q + .03); c.clip(); c.rectangle(ex - .3, ey - .3, .6, .3 - q + 2 * q * lids); fillc(c, F); c.restore(); line(c, [(ex - .15, ey - q + 2 * q * lids), (ex + .15, ey - q + 2 * q * lids)], lw * .62, ink)
        by = ey - .30 - .10 * wide - .02 * abs(bw); line(c, [(ex - k * .20, by - .12 * bw + (.10 if bw < 0 else 0) * 0), (ex + k * .19, by + .10 * bw)], .13 if not him else .075, mt('3A2216', lit) if not him else ink)
    if lick > .01:      # the tongue comes out at the left, goes up over the nose and down on the right
        u = clamp(lick); a = lerp(2.7, .44, u); reach = .52 * math.sin(math.pi * u) ** .55 + .08; bx, by = lerp(-.20, .20, u), 1.60; tx, ty = bx + math.cos(a) * reach * 1.25, by - math.sin(a) * reach * 1.35; mx, my = (bx + tx) / 2 + .10 * math.sin(a), (by + ty) / 2 + .02
        for w, col in ((.36, ink), (.25, mt('F0788C', lit))): c.new_path(); c.move_to(bx, by); c.curve_to(mx, my, mx, my, tx, ty); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
        c.new_path(); c.move_to(bx, by); c.curve_to(mx, my, mx, my, tx, ty); c.set_source_rgba(*mt('C24E66', lit), .8); c.set_line_width(.035); c.stroke()
    if him:      # his cap, on a much bigger head
        c.save(); c.translate(0, -.32); c.scale(.80, .74); cap(c, 1.0, .115); c.restore()
    if steam > .01:
        for k in (-1, 1):
            for i in range(5):
                v = (t * .75 + i / 5) % 1; puff(c, k * (.40 + .75 * v), 1.34 + .55 * v - .30 * v * v, .08 + .26 * v, (.90, .94, 1), .42 * steam * (1 - v) * min(1, v * 6))
    c.restore()
def watch14(c, x, y, s, rot=0.0, lab='12:00', lit=1.0, on=1.0):
    """A digital watch from 1991. s: width of the case."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ink = mink(lit)
    for k in (-1, 1): rr(c, -.32, (.30 if k > 0 else -.62), .64, .32, .10); fill_stroke(c, mt('2B2F4C', lit), .06, ink); line(c, [(-.18, k * .53), (.18, k * .53)], .03, mt('4A5078', lit))
    rr(c, -.54, -.44, 1.08, .88, .13); fill_stroke(c, mt('3A3F66', lit), .065, ink); [(c.new_path(), c.rectangle(k * .55 - (.0 if k > 0 else .07), yy, .07, .14), fill_stroke(c, mt('8E97B4', lit), .03, ink)) for k in (-1, 1) for yy in (-.26, .10)]
    rr(c, -.43, -.32, .86, .56, .06); fill_stroke(c, mt('B7D7A8', max(lit, .62 + .38 * on)), .045, ink); text(c, 'WATER RESIST', 0, .375, .085, mt('E8C04A', lit))
    if on > .4: text(c, lab, 0, .075, .285, rgb('1E2A24'))
    c.restore()
def moose_front(c, x, y, s, t=0.0, lit=1.0, watch=True, step=0.0, lift=0.0, hump=0.0, dark=0.0, him=0.0, hy=0.0, wlab='12:00', wlit=0.0, rim=0.0, legs=True, r=.128, breathe=1.0, body=None, **face):
    """Standing across your way. x, y: the ground between its feet; s: height of the hump. lift: 0..1 raises the leg with the watch. him: the hero after sunrise (cap, jacket, pack). hump: 0..1 the hair on it stands up."""
    F, D, Lt, Lg = mt(body or FUR14, lit), mt(FURD, lit), mt(FURL, lit), mt(LEGC, lit); ink = mink(lit); lw = .0125; br = .006 * math.sin(t * 2.1) * breathe; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if legs: soft(c, 0, .005, .46, .055, (0, 0, .05), .50)
    def leg(hx, fx, w, col, far, up=0.0):
        k = (lerp(hx * .5 + fx * .5, .262, up), lerp(-.27, -.425, up)); f = (lerp(fx, -.045, up), lerp(-.03, -.405, up))
        line(c, [(hx, -.52), k, f], w + 2 * lw, ink); line(c, [(hx, -.52), k], w, col); line(c, [k, f], w * .84, mix(col, Lg, .15 if far else .62)); hw = .058 if not far else .050; c.save(); c.translate(*f); c.rotate(math.pi / 2 * .96 * up)
        path(c, ('M', -hw * .62, -.036), ('L', hw * .62, -.036), ('L', hw, .036), ('L', -hw, .036), 'Z'); fs(mt('2C1C18', lit)); line(c, [(0, -.02), (0, .034)], lw * .8, mt('6B4A3A', lit)); c.restore(); return k, f
    if legs: [leg(k * .150, k * .172, .058, D, True) for k in (-1, 1)]
    hr = 1 + .10 * hump
    path(c, ('M', 0, -1.0 * hr - br), ('C', .13, -1.0 * hr - br, .215, -.92, .238, -.76), ('C', .262, -.60, .235, -.46, .15, -.405), ('C', .08, -.37, -.08, -.37, -.15, -.405), ('C', -.235, -.46, -.262, -.60, -.238, -.76), ('C', -.215, -.92, -.13, -1.0 * hr - br, 0, -1.0 * hr - br), 'Z'); fs(F)
    if hump > .02:
        yb = lambda q: -1.0 * hr - br + .30 * q * q * 1.9; m = 9; c.new_path(); c.move_to(-.155, yb(-.155) + .01)
        for i in range(m): q0, q1 = -.155 + .31 * i / m, -.155 + .31 * (i + 1) / m; qm = (q0 + q1) / 2; c.line_to(qm * 1.18, yb(qm) - (.050 + .050 * math.cos(qm * 9)) * hump * (1 + .1 * math.sin(i * 2.3 + t * 21))); c.line_to(q1, yb(q1) + .01)
        c.line_to(0, -.9); c.close_path(); fs(mt('4A2E20', lit), .9); path(c, ('M', -.17, yb(-.17) + .03), ('C', -.10, -1.0 * hr - br + .010, .10, -1.0 * hr - br + .010, .17, yb(.17) + .03), ('L', 0, -.7), 'Z'); fillc(c, F)
    if him > .02:      # what is left of him: the jacket and the pack
        path(c, ('M', -.236, -.78), ('C', -.262, -.60, -.235, -.46, -.15, -.405), ('C', -.08, -.37, .08, -.37, .15, -.405), ('C', .235, -.46, .262, -.60, .236, -.78), ('C', .10, -.70, -.10, -.70, -.236, -.78), 'Z'); fs(mt(TEAL, lit)); [(line(c, [(k * .125, -.765), (k * .135, -.42)], .050, ink), line(c, [(k * .125, -.765), (k * .135, -.42)], .028, mt(SUN, lit))) for k in (-1, 1)]
    else: path(c, ('M', -.10, -.70), ('C', -.13, -.58, -.10, -.47, 0, -.43), ('C', .10, -.47, .13, -.58, .10, -.70), 'Z'); fillc(c, D, .55); [line(c, [(q * .036, -.52), (q * .040, -.455 - .012 * abs(q))], .012, D) for q in (-2, -1, 0, 1, 2)]
    if legs:
        leg(-.098, -.108 - .02 * step, .070, F, False)
        k, f = leg(.098, .108 + .02 * step, .070, F, False, lift); up_ = lift > .5
        if watch: wx, wy = lerp(k[0], f[0], .52), lerp(k[1], f[1], .52); watch14(c, wx, wy, .088, math.atan2(f[1] - k[1], f[0] - k[0]) - math.pi, wlab, max(lit, wlit), 1)
    c.restore(); moose_head(c, x, y - s * (.845 + hy + br), s * r, lit=lit, t=t, him=him, **face)

def moose_side(c, x, y, s, ph=0.0, t=0.0, gallop=0.0, face=1, lit=1.0, hackles=0.0, ears=0.0, head_down=0.0, brow=0.0, blink=0.0, lick=0.0, ant=1.0, watch=True, stride=.16, tilt=0.0, look=0.0, steam=0.0, wide=0.0, asize=.50, wlit=0.0, scrape=0.0, tag=False):
    """From the side, facing right. x, y: the ground under its middle; s: chest to tail. gallop 0..1; hackles: the hair on the hump; head_down: 0 up, 1 ready to charge."""
    F, D, Lt, Lg, Mz = mt(FUR14, lit), mt(FURD, lit), mt(FURL, lit), mt(LEGC, lit), mt(MUZ, lit); ink = mink(lit); lw = .017; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink)
    bob = gallop * .035 * math.sin(ph * 2); pit = gallop * .07 * math.sin(ph + .6); c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); soft(c, 0, .01, .62, .05, (0, 0, .05), .45); c.translate(0, bob - .07); c.rotate(pit + tilt)
    def leg(hx, hy, p, far, bend, w8=False):
        a = ph + p; st = lerp(0, stride + .12, gallop); fx, fy = hx + st * math.cos(a) + (.02 if bend < 0 else 0), .07 - bob - .035 - gallop * .16 * max(0, math.sin(a)); fx, fy = (fx + .13 * scrape * math.sin(t * 11), fy - .075 * scrape * max(0, math.cos(t * 11))) if w8 else (fx, fy); k = joint(hx, hy, fx, fy, .300, .315, bend); col = D if far else F
        line(c, [(hx, hy), k, (fx, fy)], .072 + 2 * lw, ink); line(c, [(hx, hy), k], .080, col); line(c, [k, (fx, fy)], .056, mix(col, Lg, .15 if far else .62)); path(c, ('M', fx - .035, fy - .030), ('L', fx + .035, fy - .030), ('L', fx + .068, fy + .035), ('L', fx - .045, fy + .035), 'Z'); fs(mt('2C1C18', lit), .9)
        if w8 and watch: watch14(c, lerp(k[0], fx, .5), lerp(k[1], fy, .5), .080, math.atan2(fy - k[1], fx - k[0]) - math.pi, '12:00', max(lit, wlit), 1)
    leg(.235, -.52, math.pi * .85, True, -1); leg(-.30, -.52, .5, True, 1)
    # the body: high at the shoulders, low at the back
    path(c, ('M', .36, -.92), ('C', .26, -1.10, .10, -1.12, -.02, -.99), ('C', -.14, -.90, -.28, -.90, -.40, -.84), ('C', -.50, -.78, -.48, -.60, -.43, -.50), ('C', -.34, -.44, -.18, -.52, -.02, -.47), ('C', .12, -.40, .26, -.42, .34, -.52), ('C', .42, -.62, .42, -.80, .36, -.92), 'Z'); fs(F)
    c.save(); path(c, ('M', .36, -.92), ('C', .26, -1.10, .10, -1.12, -.02, -.99), ('C', -.14, -.90, -.28, -.90, -.40, -.84), ('C', -.50, -.78, -.48, -.60, -.43, -.50), ('C', -.34, -.44, -.18, -.52, -.02, -.47), ('C', .12, -.40, .26, -.42, .34, -.52), ('C', .42, -.62, .42, -.80, .36, -.92), 'Z'); c.clip(); soft(c, .02, -.46, .52, .16, D, .8); soft(c, .14, -1.02, .24, .12, Lt, .7); c.restore()
    path(c, ('M', -.44, -.80), ('C', -.50, -.78, -.52, -.70, -.49, -.65), ('C', -.46, -.68, -.45, -.72, -.43, -.74), 'Z'); fs(D, .8)
    if hackles > .02:      # one jagged crest along the curve of the hump
        B = lambda u: tuple((1 - u) ** 3 * p0 + 3 * (1 - u) ** 2 * u * p1 + 3 * (1 - u) * u * u * p2 + u ** 3 * p3 for p0, p1, p2, p3 in ((.36, .26, .10, -.02), (-.92, -1.10, -1.12, -.99))); m = 11; pts = [B(0)]
        for i in range(m): u0, u1 = i / m, (i + 1) / m; bx, by = B((u0 + u1) / 2); L_ = (.05 + .125 * math.sin(math.pi * clamp((u0 + u1) / 2 * .9 + .1)) ** .8) * hackles * (1 + .10 * math.sin(i * 2.4 + t * 23)); pts += [(bx - .045 * hackles, by - L_), B(u1)]
        c.new_path(); [c.line_to(px, py + (.012 if j % 2 == 0 else 0)) for j, (px, py) in enumerate(pts)]; c.line_to(.10, -.90); c.close_path(); fill_stroke(c, mt('4A2E20', lit), lw * .85, ink); path(c, ('M', .36, -.90), ('C', .26, -1.07, .10, -1.09, -.02, -.965), ('L', .1, -.7), 'Z'); fillc(c, F)
    leg(-.33, -.52, 0, False, 1); leg(.255, -.50, math.pi, False, -1, True)
    # neck and head
    nx, ny = lerp(.62, .66, head_down), lerp(-1.04, -.76, head_down); ra = lerp(.36, .86, head_down) + tilt * .3
    path(c, ('M', .16, -1.03), ('C', .34, -1.10, .46, ny - .10, nx - .10, ny - .10), ('L', nx + .02, ny + .12), ('C', .52, ny + .26, .46, -.70, .36, -.58), ('C', .22, -.66, .14, -.90, .16, -1.03), 'Z'); fillc(c, F); c.set_source_rgb(*ink); c.set_line_width(lw); c.new_path(); c.move_to(.20, -1.045); c.curve_to(.36, -1.10, .46, ny - .10, nx - .10, ny - .10); c.stroke(); c.new_path(); c.move_to(nx + .02, ny + .12); c.curve_to(.52, ny + .26, .46, -.70, .37, -.60); c.stroke(); w = .03 * math.sin(t * 6 + ph)
    path(c, ('M', nx - .04, ny + .10), ('C', nx - .06, ny + .22, nx - .02 + w, ny + .32, nx + w, ny + .36), ('C', nx + .04 + w, ny + .30, nx + .06, ny + .20, nx + .06, ny + .12), 'Z'); fs(D, .8)
    c.save(); c.translate(nx, ny); c.rotate(ra)
    if ant > .01:
        for sd, k, dx, dy, tl in ((-1, .80, -.03, -.085, .10), (1, .96, .0, -.080, -.62)): c.save(); c.translate(dx, dy); c.rotate(-ra + tl * (1 if sd > 0 else 1)); antler(c, sd, asize * k * ant, lit * (.82 if sd < 0 else 1)); hook_ = c.user_to_device(sd * asize * k * .62, asize * k * .10); c.restore()
    path(c, ('M', -.12, -.02), ('C', -.12, -.12, -.02, -.15, .07, -.11), ('C', .18, -.08, .30, -.09, .37, -.08), ('C', .47, -.06, .50, .02, .47, .09), ('C', .44, .16, .34, .16, .27, .13), ('C', .16, .10, .06, .14, -.02, .12), ('C', -.09, .10, -.12, .06, -.12, -.02), 'Z'); fs(F)
    c.save(); path(c, ('M', -.12, -.02), ('C', -.12, -.12, -.02, -.15, .07, -.11), ('C', .18, -.08, .30, -.09, .37, -.08), ('C', .47, -.06, .50, .02, .47, .09), ('C', .44, .16, .34, .16, .27, .13), ('C', .16, .10, .06, .14, -.02, .12), ('C', -.09, .10, -.12, .06, -.12, -.02), 'Z'); c.clip(); path(c, ('M', .27, -.2), ('C', .24, -.02, .25, .08, .22, .3), ('L', .7, .3), ('L', .7, -.2), 'Z'); fillc(c, Mz); c.restore()
    oval(c, .43, -.005, .022, .032, .3); fillc(c, mix(ink, D, .2)); path(c, ('M', .455, .055), ('C', .38, .035, .30, .06, .22, .125), ('C', .29, .145, .36, .125, .44, .110), 'Z'); fillc(c, mt('3A2216', lit)); c.set_source_rgb(*ink); c.set_line_width(lw * .5); c.stroke()
    if lick > .02: u = clamp(lick); c.new_path(); c.move_to(.42, .10); c.curve_to(.52, .10, .55, .02, lerp(.52, .47, u), lerp(.08, -.07, u)); c.set_source_rgb(*ink); c.set_line_width(.055); c.stroke_preserve(); c.set_source_rgb(*mt('F0788C', lit)); c.set_line_width(.036); c.stroke()
    ex, ey = .065, -.045
    if blink > .5: line(c, [(ex - .025, ey), (ex + .025, ey + .004)], lw * .9, ink)
    else: h = 1 + .4 * wide; oval(c, ex, ey, .030 * h, .032 * h); fill_stroke(c, mt('F2E6D8', max(lit, .5)), lw * .6, ink); c.new_path(); c.arc(ex + .010 + .008 * look, ey + .002, .017, 0, 2 * math.pi); fillc(c, INK)
    line(c, [(ex - .042, ey - .052 - .014 * brow), (ex + .040, ey - .052 + .022 * -brow)], .026, mt('3A2216', lit))
    c.save(); c.translate(-.075, -.075); c.rotate(lerp(-.35, -1.35, ears) + .04 * math.sin(t * 7)); path(c, ('M', -.035, .03), ('C', -.07, -.05, -.05, -.13, .0, -.18), ('C', .045, -.12, .06, -.05, .035, .03), 'Z'); fs(D); c.restore(); c.restore()
    if steam > .02:
        fx, fy = nx + math.cos(ra) * .47, ny + math.sin(ra) * .47
        for i in range(6): v = (t * 1.1 + i / 6) % 1; puff(c, fx + .30 * v, fy - .02 + .05 * v, .022 + .085 * v, (.90, .94, 1), .45 * steam * (1 - v))
    c.restore()
    if ant > .01: tx, ty = c.device_to_user(*hook_); (tag14(c, tx, ty, s * .13, t, lit) if tag else None)

# ---------------- the man from 1991 ----------------
SK91, SK91D, HAIR91, PINK91, AQUA91, LEM91 = 'EDB890', 'D08E68', '3A2216', 'FF4FA0', '22C7C9', 'FFE24A'
def guy_head(c, x, y, r, look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, happy=0.0, squint=0.0, t=0.0, lids=.30, wide=0.0, lit=1.0):
    """Long face, sleepy eyes, thick brows and a big moustache: we have seen that face all night."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); lw = .115; q = lambda col: mt(col, lit); ink = mink(lit); fs = lambda col, k=1.0: fill_stroke(c, q(col), lw * k, ink); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); lx, ly = look[0] * .11, look[1] * .09
    path(c, ('M', -.86, -.50), ('C', -1.16, .10, -1.20, .80, -1.10, 1.32), ('C', -.80, 1.50, -.60, 1.36, -.52, 1.10), ('L', .52, 1.10), ('C', .60, 1.36, .80, 1.50, 1.10, 1.32), ('C', 1.20, .80, 1.16, .10, .86, -.50), 'Z'); fs(HAIR91)      # the mullet
    face_ = [('M', 0, -1.02), ('C', .56, -1.02, .84, -.66, .82, -.14), ('C', .81, .30, .76, .72, .56, 1.00), ('C', .40, 1.22, .18, 1.28, 0, 1.28), ('C', -.18, 1.28, -.40, 1.22, -.56, 1.00), ('C', -.76, .72, -.81, .30, -.82, -.14), ('C', -.84, -.66, -.56, -1.02, 0, -1.02), 'Z']
    for k in (-1, 1): oval(c, k * .86, .16, .15, .22); fs(SK91)
    path(c, *face_); fs(SK91); [(oval(c, k * .52 + lx * .5, .42, .15, .10), fillc(c, q('F0785A'), .45)) for k in (-1, 1)]
    my = .86 + ly
    if talk > .08 or happy > .5: m = max(talk, .55 * happy); path(c, ('M', -.30 + lx, my - .02), ('C', -.24 + lx, my + .20 + .24 * m, .24 + lx, my + .20 + .24 * m, .30 + lx, my - .02), 'Z'); fs('5A1C2C', .7); path(c, ('M', -.25 + lx, my), ('L', .25 + lx, my), ('L', .22 + lx, my + .085), ('L', -.22 + lx, my + .085), 'Z'); fillc(c, q('FFFFFF'))
    oval(c, lx * 1.5, .36 + ly, .17, .20); fs('E8A47C', .8)
    for k in (-1, 1): path(c, *flip_x([('M', 0 + lx * k, .60 + ly), ('C', .16 + lx * k, .52 + ly, .34 + lx * k, .56 + ly, .48 + lx * k, .68 + ly), ('C', .56 + lx * k, .78 + ly, .60 + lx * k, .92 + ly, .60 + lx * k, 1.04 + ly), ('C', .46 + lx * k, 1.00 + ly, .34 + lx * k, .92 + ly, .22 + lx * k, .86 + ly), ('C', .14 + lx * k, .82 + ly, .06 + lx * k, .82 + ly, 0 + lx * k, .82 + ly), 'Z'], k)); fs(HAIR91, .55)
    for k in (-1, 1):
        ex, ey = k * .35 + lx, -.02 + ly
        if blink > .5 or squint > .5: c.new_path(); c.arc(ex, ey + (.05 if squint > .5 else -.03), .13, (1.12 if squint > .5 else .12) * math.pi, (1.88 if squint > .5 else .88) * math.pi); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
        else:
            h = 1 + .4 * wide; oval(c, ex, ey, .145 * h, .165 * h); fill_stroke(c, q('FFFFFF'), lw * .55, ink); c.new_path(); c.arc(ex + lx * .4, ey + ly * .5 + .01, .080, 0, 2 * math.pi); fillc(c, INK); c.new_path(); c.arc(ex + lx * .4 + .03, ey + ly * .5 - .025, .028, 0, 2 * math.pi); fillc(c, (1, 1, 1))
            if lids > .02 and wide < .2: c.save(); oval(c, ex, ey, .165, .185); c.clip(); c.rectangle(ex - .3, ey - .3, .6, .3 - .165 + .33 * lids); fillc(c, q(SK91)); c.restore(); line(c, [(ex - .14, ey - .165 + .33 * lids), (ex + .14, ey - .165 + .33 * lids)], lw * .55, ink)
        line(c, [(ex - .19, ey - .29 - .06 * wide), (ex + .19, ey - .29 - .06 * wide - .02 * happy)], .125, q(HAIR91))
    path(c, ('M', -.86, -.40), ('C', -.92, -.96, -.56, -1.34, 0, -1.34), ('C', .56, -1.34, .92, -.96, .86, -.40), ('C', .60, -.62, .30, -.70, 0, -.70), ('C', -.30, -.70, -.60, -.62, -.86, -.40), 'Z'); fs(HAIR91); [path(c, ('M', dx - .16, -1.18), ('C', dx - .10, -1.50, dx + .02, -1.56, dx + .12, -1.50), ('C', dx + .06, -1.40, dx + .10, -1.30, dx + .16, -1.20), 'Z') or fs(HAIR91, .8) for dx in (-.42, -.10, .24)]
    path(c, ('M', -.88, -.66), ('C', -.50, -.88, .50, -.88, .88, -.66), ('L', .87, -.40), ('C', .50, -.62, -.50, -.62, -.87, -.40), 'Z'); fs(PINK91, .8); [line(c, [(dx, -.80 + .1 * abs(dx) ** 1.5), (dx + .10, -.62 + .1 * abs(dx) ** 1.5)], .045, q(LEM91)) for dx in (-.56, -.28, 0, .28, .50)]
    c.restore()
def arm91(c, a, h, r, bend, lit=1.0, watch=False, wlab='12:00', col=AQUA91, open_=1.0):
    q = lambda v: mt(v, lit); ink = mink(lit); e = joint(*a, *h, r * 1.25, r * 1.2, bend); line(c, [a, e, h], r * .62, ink); line(c, [a, e, h], r * .41, q(col)); line(c, [(lerp(a[0], e[0], .55), lerp(a[1], e[1], .55)), e], r * .41, q(LEM91)); d = math.atan2(h[1] - e[1], h[0] - e[0]); c.save(); c.translate(*h); c.rotate(d); rr(c, -r * .30, -r * .27, r * .18, r * .54, r * .06); fill_stroke(c, q(PINK91), r * .08, ink)
    for a_ in ((-.55, -.18, .18, .55) if open_ > .5 else ()): line(c, [(r * .22, 0), (r * .22 + math.cos(a_) * r * .40, math.sin(a_) * r * .42)], r * .22, ink); line(c, [(r * .22, 0), (r * .22 + math.cos(a_) * r * .40, math.sin(a_) * r * .42)], r * .11, q(SK91))
    line(c, [(r * .10, -r * .10), (r * .16, -r * .42)], r * .22, ink); line(c, [(r * .10, -r * .10), (r * .16, -r * .42)], r * .11, q(SK91)); c.new_path(); c.arc(r * .16, 0, r * .245, 0, 2 * math.pi); fill_stroke(c, q(SK91), r * .09, ink)
    c.restore()
    if watch: c.save(); c.translate(lerp(e[0], h[0], .70), lerp(e[1], h[1], .70)); watch14(c, 0, 0, r * .56, d - math.pi if math.cos(d) < 0 else d, wlab, lit, 1); c.restore()
def guy91(c, x, y, r, t=0.0, hands=None, bends=(1, -1), lit=1.0, watch=1, wlab='12:00', open_=(1, 1), lean=0.0, front=(True, True), **face):
    """Waist up. hands: from the head, in r."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = r * .115; H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in (hands or ((-1.2, 3.6), (1.2, 3.6)))]; sx, sy = x - lean * r * .6, y + r * 1.34; a = ((sx - r * .98, sy + r * .55), (sx + r * .98, sy + r * .55)); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k in (-1, 1): rrect_(c, sx + k * r * .86 - r * .10, sy - r * .30, r * .20, r * 5.2, r * .06, q('B9C0D6'), lw * .7, ink)      # the frame of an old backpack
    rrect_(c, sx - r * .92, sy - r * .10, r * 1.84, r * 3.4, r * .24, q('C2553B'), lw, ink)
    for i in (0, 1):
        if H_[i] and not front[i]: arm91(c, a[i], H_[i], r, bends[i], lit, watch == i, wlab, open_=open_[i])
    P = [('M', sx - r * 1.28, sy + r * 7), ('C', sx - r * 1.34, sy + r * 1.0, sx - r * 1.14, sy - r * .02, sx, sy - r * .20), ('C', sx + r * 1.14, sy - r * .02, sx + r * 1.34, sy + r * 1.0, sx + r * 1.28, sy + r * 7), 'Z']; path(c, *P); fill_stroke(c, q(AQUA91), lw, ink); c.save(); path(c, *P); c.clip()
    poly(c, [(sx - r * 2, sy - r), (sx + r * 2, sy - r), (sx + r * 2, sy + r * .30), (sx, sy + r * 1.35), (sx - r * 2, sy + r * .30)]); fillc(c, q(PINK91)); poly(c, [(sx - r * 2, sy + r * .30), (sx, sy + r * 1.35), (sx + r * 2, sy + r * .30), (sx + r * 2, sy + r * .66), (sx, sy + r * 1.71), (sx - r * 2, sy + r * .66)]); fillc(c, q(LEM91)); c.set_source_rgb(*ink); c.set_line_width(lw * .6); [(c.new_path(), c.move_to(sx - r * 2, sy + r * d), c.line_to(sx, sy + r * (d + 1.05)), c.line_to(sx + r * 2, sy + r * d), c.stroke()) for d in (.30, .66)]; R = random.Random(91)
    for i in range(16): u, v = sx + r * R.uniform(-1.2, 1.2), sy + r * R.uniform(1.9, 5.5); k = i % 3; c.save(); c.translate(u, v); c.rotate(R.uniform(0, 3)); (line(c, [(-r * .13, 0), (-r * .04, -r * .12), (r * .05, 0), (r * .14, -r * .12)], r * .055, q(PINK91)) if k == 0 else (poly(c, [(0, -r * .11), (r * .10, r * .08), (-r * .10, r * .08)]), fillc(c, q(LEM91))) if k == 1 else (c.new_path(), c.arc(0, 0, r * .07, 0, 2 * math.pi), c.set_source_rgb(*q('5B3FD0')), c.set_line_width(r * .05), c.stroke())); c.restore()
    c.restore(); line(c, [(sx, sy + r * .1), (sx, sy + r * 7)], lw * .8, ink); [(line(c, [(sx + k * r * .62, sy), (sx + k * r * .70, sy + r * 3)], r * .27, ink), line(c, [(sx + k * r * .62, sy), (sx + k * r * .70, sy + r * 3)], r * .14, q('5A3A34'))) for k in (-1, 1)]
    line(c, [(lerp(sx, x, .2), sy - r * .05), (x, y + r * .95)], r * .74, ink); line(c, [(lerp(sx, x, .2), sy - r * .05), (x, y + r * .95)], r * .54, q(SK91D)); path(c, ('M', sx - r * .62, sy - r * .02), ('C', sx - r * .50, sy - r * .46, sx + r * .50, sy - r * .46, sx + r * .62, sy - r * .02), ('C', sx + r * .3, sy + r * .26, sx - r * .3, sy + r * .26, sx - r * .62, sy - r * .02), 'Z'); fill_stroke(c, q(LEM91), lw * .8, ink)
    guy_head(c, x, y, r, t=t, lit=lit, **face)
    for i in (0, 1):
        if H_[i] and front[i]: arm91(c, a[i], H_[i], r, bends[i], lit, watch == i, wlab, open_=open_[i])
def rrect_(c, x, y, w, h, r, col, lw=12, ink=INK): rr(c, x, y, w, h, r); fill_stroke(c, col, lw, ink)

# ---------------- the winter trail: a trench between two walls of snow ----------------
T14 = {
 'dusk':  dict(sky=('1B1A50', '65378C', 'DB5F8B', 'FFB47C'), mt=('7E5298', 'FF9C88', '59407F'), tr=('6A4A90', '40306F', '251C4C'), top=('D7B4DE', '7C68B4'), wall=('8672BC', '453A84'), fl=('E6C9E4', '7D6CB4'), cap='F3DDF2', star=.35),
 'night': dict(sky=('060A24', '0F1C4C', '21407F', '4468A8'), mt=('39538F', 'A9C0F2', '253A70'), tr=('2C447F', '1B2E60', '0F1A40'), top=('B4C8F6', '5369B4'), wall=('6278C0', '2C3C80'), fl=('C6D7FC', '5C73C0'), cap='DDE8FF', star=1.0),
 'late':  dict(sky=('030A1E', '06203C', '0F4452', '2A7A72'), mt=('2A5A6C', '8FD8C8', '17404F'), tr=('1F5058', '123840', '09222C'), top=('9CCFD0', '3F7488'), wall=('4E8696', '1E4A5E'), fl=('B0DEDC', '47808F'), cap='CFF0EA', star=1.0),
 'dawn':  dict(sky=('5063BC', 'CB7DB2', 'FFA680', 'FFE9AE'), mt=('B57EA8', 'FFD9B8', '96659A'), tr=('B577A0', '80548C', '4D3868'), top=('FFF3E4', 'CFAEDA'), wall=('DDB4D2', '9C86C6'), fl=('FFF8EC', 'DCC2E2'), cap='FFFFFF', star=0.0),
}
_tr14 = {}
def snowtree(c, x, y, s, col, sn, seed=0, load=1.0):
    """A fir that has been snowed on for a month."""
    pine(c, x, y, s, col, seed); R = random.Random(seed + 5)
    for i in range(1, 7):
        w = s * (.030 + .185 * (i / 7) ** .9) * R.uniform(.82, 1.05); yy = y - s + s * .86 * i / 7 - s * .012
        for k in (-1, 1): ww = w * R.uniform(.7, 1.0); c.new_path(); c.move_to(x + k * ww * 1.02, yy + s * .012); c.curve_to(x + k * ww * .80, yy - s * .040 * load, x + k * ww * .35, yy - s * .080 * load, x, yy - s * .110); c.line_to(x, yy - s * .060); c.curve_to(x + k * ww * .32, yy - s * .036, x + k * ww * .72, yy - s * .002, x + k * ww * 1.02, yy + s * .012); c.close_path(); fillc(c, sn, .92)
    c.new_path(); c.move_to(x, y - s * 1.02); c.curve_to(x + s * .03, y - s * .96, x + s * .035, y - s * .90, x + s * .012, y - s * .88); c.line_to(x - s * .012, y - s * .88); c.curve_to(x - s * .035, y - s * .90, x - s * .03, y - s * .96, x, y - s * 1.02); fillc(c, sn, .95)
def _sky14(c, P, w, hz, seed=3, moon_=None):
    n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz + 20, w, 2300); Q = random.Random(seed)
    for _ in range(int(300 * P['star'])): c.new_path(); c.arc(Q.uniform(0, w), Q.uniform(0, hz - 120), Q.uniform(.9, 2.9), 0, 2 * math.pi); fillc(c, (1, 1, .97), Q.uniform(.25, 1))
    for _ in range(int(12 * P['star'])): x, y, r = Q.uniform(0, w), Q.uniform(40, hz - 330), Q.uniform(7, 13); glow(c, x, y, r * 2.4, (.85, .92, 1), .5); line(c, [(x - r, y), (x + r, y)], 2, (1, 1, 1), .9); line(c, [(x, y - r), (x, y + r)], 2, (1, 1, 1), .9)
def _peaks14(c, P, w, hz, seed=5, amp=1.0):
    """The big jagged mountains behind the trail."""
    A, S, D = (rgb(q) for q in P['mt']); R = random.Random(seed); pk = [(w * u, hz - h_ * amp, q) for u, h_, q in ((.06, 230, 260), (.24, 330, 300), (.40, 270, 220), (.56, 430, 330), (.70, 300, 240), (.86, 380, 300), (1.0, 250, 260))]
    for x, y, q in pk:
        h_ = hz - y; Lp = [(x - q * u, hz - h_ * (1 - u) ** 1.05 + R.uniform(-14, 14) * (0 < u < 1)) for u in [i / 7 for i in range(7, -1, -1)]]; Rp = [(x + q * u, hz - h_ * (1 - u) ** 1.05 + R.uniform(-14, 14) * (0 < u < 1)) for u in [i / 7 for i in range(1, 8)]]
        poly(c, Lp + Rp + [(x + q, hz + 60), (x - q, hz + 60)]); fillc(c, A); z = [(x, y)] + [(x + (.10 if i % 2 else -.07) * q * (.4 + i * .18), lerp(y, hz + 40, i / 5)) for i in range(1, 6)]; poly(c, z + [(x + q, hz + 60)] + Rp[::-1]); fillc(c, D, .75)
        sn = [(x, y)] + Lp[::-1][1:5]; tip = [(lerp(a[0], x, .1) + R.uniform(-6, 30), a[1] + h_ * R.uniform(.02, .15)) for a in sn[::-1]]; poly(c, sn + tip); fillc(c, S, .85)
def trail14(tod='dusk', w=1400, h=2300, hz=1040, seed=8, sky=True):
    """Along the trail. The trench runs away from us to (700, 1050); blit at (-160, -150). Same shapes in every light."""
    key = (tod, sky)
    if key in _tr14: return _tr14[key]
    P = T14[tod]; s, c = surface(w, h, not sky); R = random.Random(seed); vx, vy = 700, hz + 14; cap_ = rgb(P['cap'])
    if sky: _sky14(c, P, w, hz)
    _peaks14(c, P, w, hz + 6)
    for i in range(50): x = i * w / 48 + R.uniform(-12, 12); pine(c, x, hz + 26, R.uniform(100, 190) * (.72 + .6 * abs(x - vx) / 700), mix(rgb(P['tr'][0]), rgb(P['sky'][-1]), R.uniform(0, .25)), i)
    # the snow beside the trail
    c.new_path(); c.move_to(-10, h); [c.line_to(x, hz + 18 + 8 * math.sin(x / 130) + 5 * math.sin(x / 53)) for x in range(-10, w + 31, 20)]; c.line_to(w + 20, h); c.close_path(); lgrad(c, 0, hz, 0, hz + 700, ((0, P['top'][0], 1), (1, P['top'][1], 1))); c.fill()
    for k in (-1, 1):
        for i in range(9): u = (i + .5) / 9; x = vx + k * (120 + 640 * u ** 1.1 + R.uniform(-30, 30)); snowtree(c, x, hz + 30 + 190 * u ** 1.3, (190 + 560 * u ** 1.15) * R.uniform(.9, 1.1), mix(rgb(P['tr'][1]), rgb(P['tr'][0]), 1 - u), mix(cap_, rgb(P['top'][1]), .25), 40 + i + 20 * (k > 0))
    # both walls, then the floor of the trench
    top_ = lambda k, u: (vx + k * (10 + 640 * u ** 1.05), vy + 6 + 560 * u ** 1.25 + 10 * math.sin(u * 23 + k) * u); base_ = lambda k, u: (vx + k * (7 + 500 * u), vy + 8 + 1250 * u)
    for k in (-1, 1):
        W_ = [top_(k, i / 40) for i in range(47)] + [base_(k, i / 20) for i in range(23, -1, -1)]; poly(c, W_); x1 = vx + k * 700; lgrad(c, vx, 0, x1, 0, ((0, mix(rgb(P['wall'][0]), rgb(P['top'][0]), .35), 1), (.45, P['wall'][0], 1), (1, P['wall'][1], 1))); c.fill(); c.save(); poly(c, W_); c.clip()
        for j in range(7): v = (j + 1) / 8; Q = [(lerp(top_(k, i / 20)[0], base_(k, i / 20)[0], v), lerp(top_(k, i / 20)[1], base_(k, i / 20)[1], v) + 5 * math.sin(i * 1.7 + j)) for i in range(1, 25)]; line(c, Q, 3 + 3 * v, mix(rgb(P['wall'][1]), rgb(P['wall'][0]), .35), .45)
        c.restore(); edge = [top_(k, i / 40) for i in range(47)]
        for i in range(46): a, b = edge[i], edge[i + 1]; u = i / 40; oval(c, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 9 + 30 * u + 6 * math.sin(i * 1.9), 5 + 24 * u + 5 * math.sin(i * 2.7)); fillc(c, mix(cap_, rgb(P['top'][0]), .35))
    F_ = [base_(-1, i / 20) for i in range(24)] + [base_(1, i / 20) for i in range(23, -1, -1)]; poly(c, F_); lgrad(c, 0, vy, 0, h, ((0, P['fl'][0], 1), (.35, mix(rgb(P['fl'][0]), rgb(P['fl'][1]), .30), 1), (1, P['fl'][1], 1))); c.fill(); c.save(); poly(c, F_); c.clip()
    for i in range(60): v = R.random() ** 1.5; y = vy + 30 + 1200 * v; q = 6 + 470 * v; L_ = 20 + 150 * v; x = vx + R.uniform(-q, q); c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - 5 - 7 * v, x + L_ * .7, y - 4, x + L_, y + 4); c.set_source_rgba(1, 1, 1, .10 + .14 * R.random()); c.set_line_width(2 + 9 * v); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for i in range(34): v = R.random() ** 1.4; y = vy + 40 + 1200 * v; q = 330 * v; oval(c, vx + R.uniform(-q, q), y, 5 + 26 * v, 2 + 9 * v); fillc(c, P['wall'][0], .28)
    c.restore()
    for k in (-1, 1):
        for i in range(2): x = vx + k * (650 + 70 * i); snowtree(c, x, hz + 420 + 190 * i, R.uniform(900, 1060), mix(rgb(P['tr'][2]), rgb(P['tr'][1]), .2), mix(cap_, rgb(P['tr'][1]), .42), 90 + i + 5 * (k > 0))
    _tr14[key] = s; return s
def on_trail(c, tod='dusk', tod2=None, k=0.0, x=-160, y=-150):
    """The trail, painted past its own edges. tod2, k: fades into another light."""
    for q, a in ((tod, 1.0), (tod2, k)):
        if q and a > .004: c.set_source_surface(trail14(q), x, y); p = c.get_source(); p.set_filter(cairo.FILTER_BILINEAR); p.set_extend(cairo.EXTEND_PAD); c.paint() if a >= .996 else c.paint_with_alpha(a)
_ac14 = {}
def across14(tod='dusk', w=2400, h=2300, gy=1400, seed=4):
    """Across the trail: the ground is at y = gy on the picture, a wall of snow behind it, the wood behind that. 2400 wide, so the camera can run along it. Blit at (-dx, -150)."""
    if tod in _ac14: return _ac14[tod]
    P = T14[tod]; s, c = surface(w, h); R = random.Random(seed); hz = 1010; cap_ = rgb(P['cap']); _sky14(c, P, w, hz, 9); _peaks14(c, P, w, hz + 6, 7, .9); c.save(); c.translate(0, 0); c.restore()
    for i in range(84): x = i * w / 82 + R.uniform(-12, 12); pine(c, x, hz + 40, R.uniform(150, 270), mix(rgb(P['tr'][0]), rgb(P['sky'][-1]), R.uniform(0, .25)), i)
    c.rectangle(0, hz + 22, w, h); lgrad(c, 0, hz, 0, gy, ((0, P['top'][0], 1), (1, P['top'][1], 1))); c.fill()
    for i in range(24): x = i * w / 23 + R.uniform(-30, 30); snowtree(c, x, hz + 60 + R.uniform(0, 60), R.uniform(420, 640), mix(rgb(P['tr'][1]), rgb(P['tr'][0]), R.uniform(0, .4)), mix(cap_, rgb(P['top'][1]), .25), 30 + i)
    yt = lambda x: gy - 190 + 16 * math.sin(x / 170) + 9 * math.sin(x / 63); c.new_path(); c.move_to(-10, gy + 20); [c.line_to(x, yt(x)) for x in range(-10, w + 31, 16)]; c.line_to(w + 20, gy + 20); c.close_path(); lgrad(c, 0, gy - 200, 0, gy + 10, ((0, P['wall'][0], 1), (1, P['wall'][1], 1))); c.fill()
    for j in range(4): line(c, [(x, yt(x) + 40 + 40 * j + 5 * math.sin(x / 40 + j)) for x in range(-10, w + 31, 30)], 4, mix(rgb(P['wall'][1]), rgb(P['wall'][0]), .4), .5)
    for x in range(-10, w + 31, 34): oval(c, x, yt(x), 40 + 10 * math.sin(x), 22 + 7 * math.sin(x * 1.7)); fillc(c, mix(cap_, rgb(P['top'][0]), .30))
    c.rectangle(0, gy, w, h); lgrad(c, 0, gy, 0, h, ((0, P['fl'][0], 1), (.22, mix(rgb(P['fl'][0]), rgb(P['fl'][1]), .35), 1), (1, P['fl'][1], 1))); c.fill()
    for i in range(90): v = R.random(); y = gy + 14 + (h - gy) * v; L_ = R.uniform(80, 300) * (.6 + v); x = R.uniform(-80, w); c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - 8 - 9 * v, x + L_ * .7, y - 6, x + L_, y + 5); c.set_source_rgba(1, 1, 1, .10 + .16 * R.random()); c.set_line_width(3 + 10 * v); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    _ac14[tod] = s; return s
def cross_view(c, tod='dusk', dx=500, tod2=None, k=0.0, dy=0):
    for q, a in ((tod, 1.0), (tod2, k)):
        if q and a > .004: c.set_source_surface(across14(q), -dx, -150 + dy); p = c.get_source(); p.set_filter(cairo.FILTER_BILINEAR); p.set_extend(cairo.EXTEND_PAD); c.paint() if a >= .996 else c.paint_with_alpha(a)

# ---------------- people and things ----------------
def tag14(c, x, y, s, t=0.0, lit=1.0, flip=0.0, word='FREE'):
    """A cardboard tag on a string. It has been on that antler since 1991."""
    a = .16 * math.sin(t * 2.6) + flip; c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); ink = mink(lit); line(c, [(0, 0), (.02, .34)], .035, mt('F4EAD8', lit)); path(c, ('M', .02, .28), ('L', .20, .42), ('L', .20, 1.02), ('L', -.16, 1.02), ('L', -.16, .42), 'Z'); c.save(); c.scale(1.55, 1); path(c, ('M', .0, .28), ('L', .26, .44), ('L', .26, .98), ('L', -.26, .98), ('L', -.26, .44), 'Z'); c.restore(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('F2D7A6', lit), .06, ink); c.new_path(); c.arc(0, .43, .035, 0, 2 * math.pi); fillc(c, ink); text(c, word, 0, .82, .30, mt('D9341F', max(lit, .6))); c.restore()
def tag_at(x, y, r, side, asize): return x + side * (.44 + .63 * asize) * r, y + (-.74 + .13 * asize) * r      # the hook where the tag hangs, for moose_head at x, y
def from_behind(c, x, y, r, t=0.0, kind='him', lit=1.0, tilt=0.0, hands=None, bends=(1, -1), pack=True, ants=0.0, talk=0.0, sh=0.0):
    """Somebody who stands in front of us and looks the other way. kind: him or her (the next one)."""
    ink = mink(lit); lw = r * .115; q = lambda v: mt(v, lit); jac = q(TEAL if kind == 'him' else 'E8475F'); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in (hands or (None, None))]
    path(c, ('M', x - r * 1.30, y + r * 9), ('C', x - r * 1.36, y + r * 1.9, x - r * 1.12, y + r * 1.14, x, y + r * 1.0), ('C', x + r * 1.12, y + r * 1.14, x + r * 1.36, y + r * 1.9, x + r * 1.30, y + r * 9), 'Z'); fill_stroke(c, jac, lw, ink)
    if kind == 'her': [(c.new_path(), c.move_to(x - r * 1.26, y + r * (1.9 + .62 * i)), c.curve_to(x - r * .5, y + r * (2.02 + .62 * i), x + r * .5, y + r * (2.02 + .62 * i), x + r * 1.26, y + r * (1.9 + .62 * i)), c.set_source_rgba(*ink, .5), c.set_line_width(lw * .6), c.stroke()) for i in range(6)]
    if pack:
        pc, pd = (q(SUN), q(mix(SUN, INK, .16))) if kind == 'him' else (q('3F7FE0'), q('2E5CB0')); rrect_(c, x - r * .86, y + r * 1.32, r * 1.72, r * 2.5, r * .42, pc, lw, ink); rrect_(c, x - r * .62, y + r * 2.55, r * 1.24, r * .92, r * .22, pd, lw * .8, ink); rrect_(c, x - r * .30, y + r * 1.16, r * .60, r * .26, r * .12, pd, lw * .7, ink); line(c, [(x - r * .40, y + r * 2.84), (x + r * .40, y + r * 2.84)], lw * .5, ink)
        if kind == 'her': rrect_(c, x - r * .92, y + r * 3.62, r * 1.84, r * .52, r * .26, q('8DE0C2'), lw * .8, ink); [line(c, [(x + d * r, y + r * 3.66), (x + d * r, y + r * 4.10)], lw * .6, ink) for d in (-.5, .5)]
    rr(c, x - r * .60, y + r * .80, r * 1.20, r * .44, r * .2); fill_stroke(c, mix(jac, ink, .22), lw * .9, ink)
    if kind == 'him':
        if ants > .01: [(c.save(), c.translate(x + k * r * .62, y - r * 1.02), antler(c, k, r * 2.0 * ants, lit), c.restore()) for k in (-1, 1)]
        c.push_group(); head(c, x, y, r, face=False, halo=False, tilt=tilt); g = c.pop_group(); c.set_source(g); c.paint(); c.set_source_rgba(*COOL, .55 * (1 - lit)); c.mask(g)
    else:
        c.save(); c.translate(x, y); c.rotate(tilt + .03 * math.sin(t * 13) * talk); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); h = q('A8502E'); sw = .05 * math.sin(t * 2.4)
        for k in (-1, 1):
            for i in range(4): oval(c, k * (.84 + .05 * i) + sw * i * .3, .52 + .33 * i, .22 - .012 * i, .225, k * .25); fill_stroke(c, h, .10, ink)
            rrect_(c, k * 1.0 - .11 + sw, 1.70, .24, .16, .05, q('8DE0C2'), .08, ink); path(c, ('M', k * 1.0 - .10 + sw, 1.86), ('L', k * 1.0 + .14 + sw, 1.86), ('L', k * 1.06 + .02 + sw, 2.14), 'Z'); fill_stroke(c, h, .09, ink)
        c.new_path(); c.arc(0, 0, 1.0, 0, 2 * math.pi); fill_stroke(c, h, .115, ink); line(c, [(0, -.98), (.02, -.3), (0, .96)], .05, ink, .55); [(c.new_path(), c.move_to(k * .10, -.9), c.curve_to(k * .55, -.5, k * .72, .1, k * .70, .66), c.set_source_rgba(*ink, .25), c.set_line_width(.05), c.stroke()) for k in (-1, 1)]
        path(c, ('M', -1.02, -.36), ('C', -.5, -.16, .5, -.16, 1.02, -.36), ('L', 1.00, .10), ('C', .5, .30, -.5, .30, -1.00, .10), 'Z'); fill_stroke(c, q('8DE0C2'), .10, ink); [line(c, [(d - .11, .00 + .1 - .16 * abs(d)), (d, -.10 + .1 - .16 * abs(d)), (d + .11, .00 + .1 - .16 * abs(d))], .05, q('FFFFFF')) for d in (-.66, -.33, 0, .33, .66)]
        [(oval(c, k * 1.02, -.10, .17, .26), fill_stroke(c, q('8DE0C2'), .10, ink)) for k in (-1, 1)]; c.restore()
    for i in (0, 1):
        if H_[i]: sleeve(c, (x + (-1, 1)[i] * r * .98, y + r * 1.85), H_[i], r, bends[i], jac, q(EMBER) if kind == 'him' else q('8DE0C2'))
def crowned(c, x, y, r, t=0.0, lit=1.0, k=1.0, tilt=0.0, size=2.0, tag=1.0, sheen=0.0):
    """The antlers on his cap, with the tag. Draw it after him; x, y: middle of his head."""
    if k <= .01: return
    c.save(); c.translate(x, y); c.rotate(tilt)
    for s_ in (-1, 1): c.save(); c.translate(s_ * r * .60, -r * 1.02); c.rotate(s_ * .5 * (1 - k)); antler(c, s_, r * size * k, lit, sheen=sheen); c.restore()
    if tag: tag14(c, r * (.60 + .63 * size * k), r * (-1.02 + .13 * size * k), r * .92, t, lit)
    c.restore()
def hoof_arm(c, a, h, r, bend=1, lit=1.0, col=TEAL):
    """His sleeve, and what comes out of it now."""
    ink = mink(lit); e = joint(*a, *h, r * 1.15, r * 1.1, bend); line(c, [a, e, h], r * .60, ink); line(c, [a, e, h], r * .40, mt(col, lit)); d = math.atan2(h[1] - e[1], h[0] - e[0]); c.save(); c.translate(*h); c.rotate(d + math.pi / 2); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rr(c, -.30, -.06, .60, .24, .08); fill_stroke(c, mt(FUR14, lit), .09, ink); [line(c, [(-.24 + .12 * i, .10), (-.26 + .12 * i, .27)], .07, mt(FURD, lit)) for i in range(5)]
    path(c, ('M', -.27, -.04), ('L', .27, -.04), ('C', .34, -.24, .38, -.40, .36, -.60), ('L', .05, -.64), ('L', .0, -.40), ('L', -.05, -.64), ('L', -.36, -.60), ('C', -.38, -.40, -.34, -.24, -.27, -.04), 'Z'); fill_stroke(c, mt('3A2622', lit), .09, ink); line(c, [(-.20, -.18), (-.24, -.50)], .05, mt('7A5648', lit)); c.restore()
def moose_top(c, x, y, s, rot=0.0, t=0.0, lit=1.0, look=0.0, ph=0.0, worry=0.0):
    """From straight above, nose towards rot. s: nose to tail."""
    F, D, Lt, Mz = mt(FUR14, lit), mt(FURD, lit), mt(FURL, lit), mt(MUZ, lit); ink = mink(lit); lw = .020; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); soft(c, -.05, .05, .60, .26, (0, 0, .05), .40)
    for k in (-1, 1):
        for bx, p in ((.12, 0), (-.34, math.pi)): fx = bx + .11 * math.sin(ph + p + (0 if k > 0 else math.pi)); line(c, [(bx, k * .12), (fx, k * .19)], .085, ink); line(c, [(bx, k * .12), (fx, k * .19)], .050, D); oval(c, fx + .02, k * .20, .040, .030); fillc(c, ink)
    oval(c, -.12, 0, .37, .165); fill_stroke(c, F, lw, ink); oval(c, .04, 0, .15, .105); fillc(c, D, .8); oval(c, -.20, 0, .20, .05); fillc(c, D, .5); line(c, [(-.49, 0), (-.54, .02 * math.sin(ph))], .05, ink)
    c.save(); c.translate(.27, 0); c.rotate(look)
    for k in (-1, 1): c.save(); c.translate(.02, k * .045); c.rotate(math.pi / 2 * k + (-.0)); c.scale(1, k); antler(c, 1, .30, lit); c.restore()
    for k in (-1, 1): path(c, ('M', -.02, k * .05), ('C', -.06, k * .12, -.07, k * .16, -.05, k * .19), ('C', -.01, k * .16, .03, k * .10, .03, k * .06), 'Z'); fill_stroke(c, D, lw * .8, ink)
    path(c, ('M', -.06, -.075), ('C', .02, -.095, .10, -.06, .16, -.06), ('C', .24, -.075, .28, -.04, .28, 0), ('C', .28, .04, .24, .075, .16, .06), ('C', .10, .06, .02, .095, -.06, .075), ('C', -.10, .04, -.10, -.04, -.06, -.075), 'Z'); fill_stroke(c, F, lw, ink); oval(c, .215, 0, .060, .056); fillc(c, Mz); [(oval(c, .245, k * .026, .012, .010), fillc(c, ink)) for k in (-1, 1)]; [(oval(c, .055, k * .058, .022 + .010 * worry, .020 + .010 * worry), fill_stroke(c, (1, 1, 1), lw * .5, ink), c.new_path(), c.arc(.055 - .010 * worry, k * .060, .010, 0, 2 * math.pi), fillc(c, ink)) for k in (-1, 1)]; c.restore(); c.restore()
def trunk_top(c, x, y, r, lit=1.0):
    """A big tree from above, sawn through by the draughtsman so that we can see."""
    ink = mink(lit); R = random.Random(3); P = [(x + r * (1 + .05 * math.sin(a * 7) + .03 * math.sin(a * 13 + 1)) * math.cos(a), y + r * (1 + .05 * math.sin(a * 7) + .03 * math.sin(a * 13 + 1)) * math.sin(a)) for a in [i * 2 * math.pi / 80 for i in range(80)]]; poly(c, P); fill_stroke(c, mt('6A4632', lit), r * .10, ink); c.new_path(); c.arc(x, y, r * .82, 0, 2 * math.pi); fillc(c, mt('E2B988', lit)); [(c.new_path(), c.arc(x + r * .05, y - r * .03, r * q, 0, 2 * math.pi), c.set_source_rgba(*mt('A8744A', lit), .8), c.set_line_width(r * .030), c.stroke()) for q in (.14, .27, .39, .50, .60, .70)]; line(c, [(x + r * .1, y), (x + r * .72, y - r * .22)], r * .035, mt('A8744A', lit))
def trunk14(c, x, y, w, h, lit=1.0, seed=2):
    """A tree that is thick enough to hide behind. x: middle, y: ground."""
    ink = mink(lit); path(c, ('M', x - w * .80, y + 6), ('C', x - w * .56, y - h * .05, x - w * .50, y - h * .12, x - w * .50, y - h * .22), ('L', x - w * .46, y - h), ('L', x + w * .46, y - h), ('L', x + w * .50, y - h * .22), ('C', x + w * .50, y - h * .12, x + w * .56, y - h * .05, x + w * .80, y + 6), 'Z'); lgrad(c, x - w * .5, 0, x + w * .5, 0, ((0, mt('8A5E42', lit), 1), (.5, mt('6E4732', lit), 1), (1, mt('4A2E22', lit), 1))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(w * .055); c.stroke(); R = random.Random(seed)
    for i in range(26): u = R.uniform(-.40, .40); yy = y - h * R.uniform(.03, .96); L_ = h * R.uniform(.03, .09); line(c, [(x + u * w, yy), (x + u * w * 1.03 + R.uniform(-6, 6), yy - L_)], w * R.uniform(.018, .040), mt('3E271C', lit), .8)
    for i in range(3): yy = y - h * (.30 + .23 * i); oval(c, x + w * (.12, -.20, .16)[i], yy, w * .10, w * .15); fill_stroke(c, mt('3E271C', lit), w * .02, ink)
def poster14(c, x, y, w, h, kind, k=1.0, on=0.0, lit=1.0):
    """BEAR: do not run. LION: do not run. MOOSE: run."""
    from assets_camp import bear_head
    c.save(); c.translate(x, y); c.rotate({'bear': -.035, 'lion': .03, 'moose': -.02}[kind]); z = 1 + .10 * on; c.scale(z, z); c.translate(-x, -y); rr(c, x - w / 2 + 8, y - h / 2 + 14, w, h, 16); fillc(c, (0, 0, 0), .30); good = kind == 'moose'; rrect_(c, x - w / 2, y - h / 2, w, h, 16, mt(PAPER, lit), 11, INK); c.rectangle(x - w / 2 + 6, y - h / 2 + 6, w - 12, h * .60); fillc(c, mt('BFE8C8' if good else 'FFD0C4', lit))
    if kind == 'bear': bear_head(c, x, y - h * .19, w * .27, lit=lit)
    elif kind == 'lion': lion_head(c, x, y - h * .18, w * .26, lit=lit, eyes=0)
    else: moose_head(c, x, y - h * .25, w * .150, asize=1.75, lit=lit, bell=0)
    text(c, 'RUN' if good else "DON'T RUN", x, y + h * (.365 if good else .33), w * (.34 if good else .190), mt('1E9E57' if good else 'E0352B', lit)); c.new_path(); c.arc(x, y - h / 2 + 4, 10, 0, 2 * math.pi); fill_stroke(c, EMBER, 6); c.restore()
def noticeboard(c, t, on=(0, 0, 0), lit=.9):
    """At the start of the trail. He should have read it."""
    ink = INK; [rrect_(c, xx, 330, 54, 1700, 8, mt('7A5238', lit), 14, ink) for xx in (66, 960)]; path(c, ('M', 10, 372), ('L', 540, 236), ('L', 1070, 372), ('L', 1070, 424), ('L', 540, 292), ('L', 10, 424), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('9A6A48', lit), 14, ink); c.new_path(); c.move_to(4, 366); c.curve_to(200, 270, 440, 196, 540, 196); c.curve_to(640, 196, 880, 270, 1076, 366); c.line_to(1070, 384); c.line_to(540, 246); c.line_to(10, 384); c.close_path(); fill_stroke(c, mt('F4F8FF', lit), 10, ink)
    rrect_(c, 84, 440, 912, 880, 18, mt('A9764E', lit), 16, ink); [line(c, [(92, 440 + 146 * i), (988, 440 + 146 * i)], 6, mt('7A5238', lit), .7) for i in range(1, 6)]
    for i, (kd, x, y, w, h) in enumerate((('bear', 312, 688, 372, 420), ('lion', 768, 688, 372, 420), ('moose', 540, 1110, 420, 384))): poster14(c, x, y, w, h, kd, 1, on[i], lit)
def leaflet(c, x, y, s, rot=0.0, mark=0.0, lit=1.0):
    """What the park hands out at the entrance."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -300, -400, 600, 800, 18); fill_stroke(c, mt('FFF8E8', lit), 14, INK); c.save(); rr(c, -293, -393, 586, 786, 14); c.clip(); c.rectangle(-300, -400, 600, 214); fillc(c, mt('3E6A4A', lit)); c.restore(); text(c, 'MOOSE ON', 0, -300, 100, mt(PAPER, lit)); text(c, 'THE TRAIL?', 0, -212, 92, mt(SUN, lit)); moose_head(c, 0, -76, 40, asize=1.7, lit=lit, bell=0)
    text(c, 'STAY 25 YARDS AWAY', 0, 112, 54, INK); line(c, [(-230, 150), (230, 150)], 5, INK, .3)
    if mark > .01: c.rectangle(-222, 196, 444 * mark, 138); fillc(c, SUN, .85)
    text(c, 'AND WAIT', 0, 302, 112, EMBER_D); c.restore()
def jail14(c, t, fn, lit=.8):
    """Six months of this. fn(c) draws who is inside."""
    lgrad(c, 0, 0, 0, H, ((0, mt('5A6488', lit), 1), (1, mt('2C3352', lit), 1))); c.rectangle(-60, -60, W + 120, H + 120); c.fill()
    for j in range(16):
        for i in range(8): rr(c, -80 + 170 * i + (85 if j % 2 else 0), 20 + 122 * j, 160, 112, 10); fillc(c, mt('6C779E' if (i * 7 + j * 3) % 5 else '7A86AE', lit), .55)
    rrect_(c, 326, 300, 428, 210, 14, mt('0E1636', lit), 16, INK); [c.new_path() or c.arc(360 + 60 * i, 350 + 40 * (i * 3 % 4), 3.5, 0, 2 * math.pi) or fillc(c, (1, 1, 1), .8) for i in range(7)]; [line(c, [(xx, 304), (xx, 506)], 18, mt('9AA4C6', lit)) for xx in (432, 540, 648)]
    fn(c)
    for i in range(6): xx = 90 + 180 * i; line(c, [(xx, -40), (xx, H + 40)], 64, INK); line(c, [(xx, -40), (xx, H + 40)], 40, mt('A9B3D2', lit)); line(c, [(xx - 9, -40), (xx - 9, H + 40)], 8, (1, 1, 1), .45)
    for yy in (600, 1500): line(c, [(-40, yy), (W + 40, yy)], 60, INK); line(c, [(-40, yy), (W + 40, yy)], 36, mt('A9B3D2', lit))
def parksign(c, x, y, s, lit=1.0, snowy=1.0):
    """The brown board every park has."""
    c.save(); c.translate(x, y); c.scale(s, s); [rrect_(c, xx, -.1, .16, 1.6, .02, mt('7A5238', lit), .045, INK) for xx in (-.92, .76)]; path(c, ('M', -1.12, -.98), ('L', 1.12, -.98), ('L', 1.18, .34), ('L', -1.18, .34), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('6E4630', lit), .05, INK); rr(c, -1.06, -.90, 2.12, 1.16, .05); c.set_source_rgb(*mt('F2E2BE', lit)); c.set_line_width(.022); c.stroke(); text(c, 'NATIONAL PARK', 0, -.62, .265, mt('F2E2BE', lit)); text(c, 'LEAVE ANTLERS', 0, -.24, .265, mt(SUN, lit)); text(c, 'WHERE THEY FALL', 0, .06, .235, mt(SUN, lit))
    if snowy: path(c, ('M', -1.16, -.96), ('C', -1.18, -1.14, -.9, -1.20, -.5, -1.16), ('C', -.1, -1.24, .4, -1.20, .7, -1.17), ('C', 1.0, -1.20, 1.18, -1.12, 1.16, -.96), ('C', .9, -.92, .6, -.99, .2, -.94), ('C', -.2, -.98, -.7, -.90, -1.16, -.96), 'Z'); fill_stroke(c, mt('F4F8FF', lit), .035, INK)
    c.restore()
def carrot(c, x, y, s, rot=0.0, lit=1.0, droop=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); [line(c, [(.0, -.42), (dx, -.78 + .1 * abs(dx))], .09, mt('4FAE5A', lit)) for dx in (-.16, 0, .16)]; path(c, ('M', -.20, -.40), ('C', -.10, -.52, .10, -.52, .20, -.40), ('C', .18, .10, .10 + .3 * droop, .42, .04 + .5 * droop, .72), ('C', -.06 + .3 * droop, .42, -.18, .10, -.20, -.40), 'Z'); fill_stroke(c, mt('FF8A3C', lit), .06, mink(lit)); [line(c, [(-.14 + .03 * i, -.22 + .2 * i), (.0, -.20 + .2 * i)], .035, mt('C95A1E', lit)) for i in range(4)]; c.restore()
def burst14(c, x, y, r, a=1.0, n=12, col=SUN_L, rot=0.0):
    for i in range(n): b = rot + i * 2 * math.pi / n; poly(c, [(x + math.cos(b - .07) * r * .55, y + math.sin(b - .07) * r * .55), (x + math.cos(b) * r, y + math.sin(b) * r), (x + math.cos(b + .07) * r * .55, y + math.sin(b + .07) * r * .55)]); fillc(c, col, a)
def snowpuff(c, x, y, u, s=1.0, seed=3, n=12, lit=1.0):
    """Something heavy lands in soft snow. u: seconds since."""
    if not 0 < u < .9: return
    R = random.Random(seed)
    for i in range(n): a = -math.pi * (i + .5) / n; v = R.uniform(.6, 1.2); d = 210 * s * v * out_cubic(u / .7); puff(c, x + math.cos(a) * d, y + math.sin(a) * d * .55 + 180 * s * u * u, (16 + 34 * u) * s * R.uniform(.7, 1.3), mt((1, 1, 1), max(.6, lit)), .85 * (1 - u / .9))
