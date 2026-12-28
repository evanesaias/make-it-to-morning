"""Set pieces for Night 41 (a whiteout): a world without a line in it (`white41`, five lights, from flat to dawn), a cabin that is always the same size (`cabin41`), a mitten that is a tent as long as nobody stands next to it (`tent41` lying, `mitten41` in the hand), him from behind (`back41`), in the hole he dug (`nest41` from behind, `hole41` cut open), the same place when the sun comes up and the field sinks (`vista41`, k: how far the cloud has gone down), from above (`above41`), from the side (`gap41`), a footprint at the edge (`edge41`)."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake, snowpine, bare_hand
from assets_cave import soundword
from assets_sea import pill
from assets_tide import away29, him29, print29, top29
from assets_sink import lamp37
from assets_ash import darkarm39
from assets_camp import bubble as think41
from runstory import bow, carrier, heropack, RIB

_c41 = {}
def once41(key, w, h, fn, alpha=True):
    if key not in _c41: s, c = surface(w, h, alpha); fn(c); _c41[key] = s
    return _c41[key]
def put41(c, s, x, y, a=1.0): c.save(); c.set_source_surface(s, x, y); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint() if a > .998 else c.paint_with_alpha(a); c.restore()
TOD41 = {      # top, middle, bottom, what is drawn on it (footprints), mist, light on things
 'flat':  ('F8FAFD', 'F2F6FB', 'E8EFF7', 'BCCADD', 'FFFFFF', 1.0),
 'late':  ('E2EAF4', 'D7E1EE', 'C9D6E8', '98ACCA', 'F6F9FD', .97),
 'dusk':  ('93A9D0', '849BC8', '748CBC', '5870A4', 'B4C5E4', .84),
 'night': ('2B3E70', '34487F', '3F5590', '243563', '6880BA', .70),
 'dawn':  ('F7E3DC', 'FBE8DA', 'E9DCEC', 'A9A4D2', 'FFF6EC', 1.0),
}
CABX, CABY, CABS = 668, 700, 104      # where the cabin is in every single picture, and how wide
def P41(m='flat', m2=None, k=0.0): A, B_ = TOD41[m], TOD41[m2 or m]; return [mix(rgb(a), rgb(b), k) for a, b in zip(A[:5], B_[:5])] + [lerp(A[5], B_[5], k)]
def _mist41(c):
    R = random.Random(41); [soft(c, R.uniform(0, 1600), R.uniform(0, 2600), R.uniform(260, 640), R.uniform(80, 220), (1, 1, 1), R.uniform(.35, .8)) for _ in range(34)]
def _shade41(c):
    R = random.Random(14); [soft(c, R.uniform(0, 1600), R.uniform(0, 2600), R.uniform(300, 640), R.uniform(90, 240), (.55, .66, .82), R.uniform(.10, .26)) for _ in range(22)]
def white41(c, t, m='flat', m2=None, k=0.0, mist=1.0, dust=1.0, wind=0.0):
    """Nothing, with light in it. No line, no shadow."""
    P = P41(m, m2, k); c.rectangle(-700, -700, W + 1400, H + 1400); lgrad(c, 0, 0, 0, H, ((0, P[0]), (.45, P[1]), (1, P[2]))); c.fill()
    dx = -260 + 90 * math.sin(t * .11) - wind * 60 * math.sin(t * .4); put41(c, once41('shade', 1600, 2600, _shade41), dx * .7, -300 + 60 * math.sin(t * .09), .55 * mist * P[5]); put41(c, once41('mist', 1600, 2600, _mist41), dx, -340 + 80 * math.cos(t * .07), (.34 if P[5] > .9 else .10) * mist)
    if dust > .02:
        R = random.Random(4); col = mix(P[3], P[4], .25) if P[5] > .9 else P[4]
        for i in range(26): x, y, v, q = R.uniform(0, W), R.uniform(0, H), R.uniform(8, 26), R.uniform(2.0, 4.6); X, Y = (x + (v * .6 + wind * 520) * t + 14 * math.sin(t * .8 + i)) % (W + 80) - 40, (y + v * t) % (H + 80) - 40; c.new_path(); c.arc(X, Y, q, 0, 7); fillc(c, col, .55 * dust)
    return P
def wind41(c, t, a=1.0, n=9, col='B7C7DE', seed=3, y0=420, y1=1200, dy=-120, sp=2300):
    """Lines of wind, away from us and a little upward."""
    R = random.Random(seed)
    for i in range(n): L_ = R.uniform(200, 420); y = R.uniform(y0, y1); x = (R.uniform(0, 2000) + sp * R.uniform(.7, 1.1) * t) % 2000 - 460; c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .35, y + dy * .30 - 26, x + L_ * .6, y + dy * .55 + 26, x + L_, y + dy); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(R.uniform(5, 10)); c.set_source_rgba(*rgb(col), .75 * a); c.stroke()

# ---------------- the cabin ----------------
def cabin41(c, x=CABX, y=CABY, s=CABS, t=0.0, lit=1.0, smoke=1.0, ask=0.0, P=None, k=1.0, melt=1.0, gl=1.0):
    """x, y: the middle of its floor; s: how wide. lit: the window. ask: its smoke is a question mark. melt: its foot fades into the white. k: how dark the day is on it (1: bright)."""
    P = P or P41(); q = lambda v: mt(v, k); ink = mink(k)
    if smoke > .02:
        if ask > .02:
            Q = [(.30, -1.02), (.30, -1.20), (.42, -1.36), (.62, -1.50), (.66, -1.72), (.50, -1.92), (.22, -1.94), (.06, -1.78)]; n = max(1, int(len(Q) * 5 * ask)); pts = []
            for i in range(len(Q) - 1):
                for j in range(5): u = j / 5; pts.append((lerp(Q[i][0], Q[i + 1][0], u), lerp(Q[i][1], Q[i + 1][1], u)))
            for i, (px, py) in enumerate(pts[:n]):
                if 3 < i < 8: continue
                w = .05 * math.sin(t * 2.2 + i * .5); r = s * (.075 + .002 * i); X, Y = x + s * (px + w * .3), y + s * (py + .02 * math.cos(t * 2 + i)); c.new_path(); c.arc(X, Y, r * 1.32, 0, 7); fillc(c, mix(P[3], rgb('6E7FA6'), .55), .9)
            for i, (px, py) in enumerate(pts[:n]):
                if 3 < i < 8: continue
                w = .05 * math.sin(t * 2.2 + i * .5); r = s * (.075 + .002 * i); X, Y = x + s * (px + w * .3), y + s * (py + .02 * math.cos(t * 2 + i)); c.new_path(); c.arc(X, Y, r, 0, 7); fillc(c, mix(P[4], (1, 1, 1), .5))
        else:
            for i in range(6): u = (t * .22 + i / 6) % 1; X, Y = x + s * (.27 + .16 * u + .10 * math.sin(u * 5 + t * .6) * u), y - s * (.98 + 1.05 * u); c.new_path(); c.arc(X, Y, s * (.055 + .16 * u), 0, 7); fillc(c, mix(P[3], rgb('8FA0C0'), .35), .55 * smoke * (1 - u) * min(1, u * 8))
    if lit > .02 and gl > .02: glow(c, x - s * .14, y - s * .24, s * 1.5, SUN, .55 * lit * gl); glow(c, x - s * .14, y - s * .24, s * .6, SUN_L, .8 * lit * gl)
    c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .052
    rr(c, .20, -.98, .15, .40, .02); fill_stroke(c, q('8E8FA8'), lw, ink); rr(c, .17, -1.02, .21, .08, .03); fill_stroke(c, q('F6F9FF'), lw * .8, ink)
    c.rectangle(-.42, -.44, .84, .46); fill_stroke(c, q('9A5F3E'), lw, ink); poly(c, [(-.46, -.42), (0, -.80), (.46, -.42)]); fill_stroke(c, q('85502F'), lw, ink); [line(c, [(-.39, -.11 - .11 * i), (.39, -.11 - .11 * i)], .018, q('6E4028')) for i in range(3)]
    rr(c, -.31, -.36, .33, .25, .02); fill_stroke(c, mix(q('46557F'), rgb('FFD65A'), lit), lw * .9, ink); rr(c, -.31, -.36, .33, .25, .02); (c.save(), c.clip(), glow(c, -.14, -.22, .22, (1, 1, .85), .9 * lit), c.restore()); c.new_path(); line(c, [(-.145, -.35), (-.145, -.12)], .028, ink); line(c, [(-.30, -.235), (.01, -.235)], .028, ink)
    rr(c, .12, -.35, .20, .37, .03); fill_stroke(c, q('5E3A2A'), lw * .9, ink); c.new_path(); c.arc(.27, -.16, .02, 0, 7); fillc(c, q('F2C24A'))
    path(c, ('M', -.62, -.33), ('C', -.60, -.42, -.52, -.46, -.46, -.50), ('L', -.02, -.92), ('C', .02, -.95, .06, -.94, .10, -.90), ('L', .52, -.48), ('C', .60, -.44, .66, -.36, .60, -.31), ('C', .54, -.27, .48, -.32, .44, -.37), ('L', .02, -.74), ('L', -.42, -.36), ('C', -.48, -.29, -.58, -.26, -.62, -.33), 'Z'); fill_stroke(c, mix(q('FBFDFF'), P[2], .10), lw, ink)
    c.restore()
    if melt > .02: soft(c, x, y + s * .05, s * .72, s * .15, P[1], melt); soft(c, x, y + s * .08, s * .62, s * .12, P[1], melt); oval(c, x - s * .30, y + s * .02, s * .24, s * .08); fillc(c, P[1], melt); oval(c, x + s * .30, y + s * .03, s * .26, s * .08); fillc(c, P[1], melt); oval(c, x, y + s * .05, s * .30, s * .07); fillc(c, P[1], melt)

# ---------------- the mitten ----------------
ORA, ORA_D, ORA_L = rgb('FF6A2E'), rgb('DB4A1E'), rgb('FF9A5C')
def tent41(c, x, y, s, t=0.0, lit=1.0, flap=0.0, hop=0.0, P=None):
    """An orange dome in the snow with a dark door, and a cord to a peg. x, y: the middle of its floor; s: how wide. Whether it is a tent or a mitten depends on what stands next to it."""
    P = P or P41(); q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y - hop); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .040; b = .012 * math.sin(t * 5) * (1 + flap)
    line(c, [(-.40, -.40), (-.80, -.03)], .034, ink); line(c, [(-.40, -.40), (-.80, -.03)], .016, q('FFD24A')); rr(c, -.84, -.09, .085, .13, .03); fill_stroke(c, q('FFD24A'), lw * .8, ink)      # the cord with its toggle, or the line with its peg
    path(c, ('M', .30, .02), ('C', .34, -.30, .46, -.50, .62, -.48), ('C', .80, -.46, .84, -.20, .82, .02), 'Z'); fill_stroke(c, mix(q(ORA), q(ORA_D), .55), lw, ink); path(c, ('M', .62, -.47), ('C', .70, -.34, .72, -.18, .71, .0)); c.set_source_rgba(*ink, .45); c.set_line_width(.018); c.stroke()
    path(c, ('M', -.52, .02), ('C', -.54, -.40, -.36, -.76 + b, 0, -.78 + b), ('C', .36, -.76 + b, .54, -.40, .52, .02), 'Z'); c.set_source_rgb(*q(ORA)); c.fill_preserve(); c.save(); c.clip(); path(c, ('M', .10, -.9), ('C', .40, -.6, .44, -.3, .36, .1), ('L', .7, .1), ('L', .7, -.9), 'Z'); fillc(c, q(ORA_D), .55); path(c, ('M', -.40, -.10), ('C', -.38, -.42, -.22, -.62, -.04, -.68)); c.set_source_rgba(*q(ORA_L), .95); c.set_line_width(.05); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
    path(c, ('M', -.52, .02), ('C', -.54, -.40, -.36, -.76 + b, 0, -.78 + b), ('C', .36, -.76 + b, .54, -.40, .52, .02), 'Z'); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    for m in (-1, 1): path(c, ('M', 0, -.77 + b), ('C', m * .17, -.62, m * .30, -.42, m * .35, .0)); c.set_source_rgba(*ink, .50); c.set_line_width(.020); c.stroke()
    path(c, ('M', -.27, .04), ('C', -.29, -.28, -.16, -.46, 0, -.46), ('C', .16, -.46, .29, -.28, .27, .04), 'Z'); fill_stroke(c, q('FBFCFF'), lw * .9, ink)
    path(c, ('M', -.165, .04), ('C', -.175, -.20, -.10, -.335, 0, -.335), ('C', .10, -.335, .175, -.20, .165, .04), 'Z'); fill_stroke(c, q('3A1A22'), lw * .7, ink); [(c.new_path(), c.arc(m * v, w_, .040, 0, 7), fillc(c, q('FFFFFF'), .9)) for m in (-1, 1) for v, w_ in ((.222, -.10), (.205, -.24), (.13, -.375))]
    for X, Y, a, h in ((-.44, .045, .20, .055), (.0, .06, .26, .05), (.40, .05, .24, .06), (.72, .045, .15, .045)): oval(c, X, Y, a, h); fillc(c, P[1])
    c.restore()
def mitten41(c, x, y, s, rot=0.0, lit=1.0, limp=0.0, cord=1.0, t=0.0):
    """The same thing in somebody's hand. x, y: the middle of the cuff; s: from the cuff to the tip. rot 0: the tip is up."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .050; b = limp * .10
    if cord: path(c, ('M', -.24, .12), ('C', -.44, .30, -.30 + .05 * math.sin(t * 4), .50, -.46 + .06 * math.sin(t * 4), .62)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*ink); c.set_line_width(.045); c.stroke_preserve(); c.set_source_rgb(*q('FFD24A')); c.set_line_width(.020); c.stroke(); rr(c, -.50 + .06 * math.sin(t * 4), .58, .09, .14, .03); fill_stroke(c, q('FFD24A'), lw * .7, ink)
    path(c, ('M', .20, -.10), ('C', .40, -.12, .58, -.34, .56, -.50), ('C', .54, -.64, .36, -.62, .26, -.44), 'Z'); fill_stroke(c, mix(q(ORA), q(ORA_D), .55), lw, ink)
    path(c, ('M', -.30, .02), ('C', -.36, -.30, -.40 - b, -.70, -.22 - b, -.92), ('C', -.08 - b, -1.06, .16 - b, -1.04, .26 - b * .5, -.86), ('C', .38, -.62, .32, -.30, .30, .02), 'Z'); fill_stroke(c, q(ORA), lw, ink)
    for m in (-1, 1): path(c, ('M', -.02 - b, -1.0), ('C', m * .08, -.7, m * .14, -.4, m * .13, -.06)); c.set_source_rgba(*ink, .45); c.set_line_width(.022); c.stroke()
    rr(c, -.36, -.08, .72, .24, .11); fill_stroke(c, q('FBFCFF'), lw, ink); [line(c, [(-.24 + .12 * i, -.02), (-.24 + .12 * i, .08)], .022, q('C3CFE4')) for i in range(5)]; c.restore()
def boot41(c, x, y, s, lit=1.0, leg=2.6, snow=1.0):
    """His boot, from very near, from the side, toe to the right. x, y: the ground under the heel; s: its length."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .036
    rr(c, .06, -leg, .44, leg - .52, .05); fill_stroke(c, q('3A3F70'), lw, ink); path(c, ('M', .03, -.10), ('L', .05, -.66), ('C', .06, -.72, .50, -.74, .53, -.66), ('L', .56, -.46), ('C', .62, -.36, .92, -.36, .98, -.20), ('L', 1.0, -.10), 'Z'); fill_stroke(c, q(EMBER), lw, ink); path(c, ('M', .60, -.36), ('C', .74, -.32, .92, -.32, .98, -.18), ('L', .99, -.11), ('L', .70, -.11), ('C', .74, -.22, .66, -.30, .60, -.36), 'Z'); fillc(c, q(mix(EMBER, INK, .22)))
    rr(c, .02, -.76, .54, .14, .06); fill_stroke(c, q('FBFCFF'), lw, ink); [line(c, [(.40 + .055 * i, -.56 + .075 * i), (.57 + .045 * i, -.50 + .055 * i)], .034, q('FFD24A')) for i in range(3)]; path(c, ('M', .0, -.11), ('L', 1.01, -.11), ('C', 1.05, -.06, 1.03, .0, .98, .01), *[('L', .98 - .096 * i - (.05 if i % 2 else 0), .01 if i % 2 == 0 else -.03) for i in range(1, 11)], ('L', .0, .01), 'Z'); fill_stroke(c, q('2B2F5C'), lw, ink); c.restore()
    if snow > .02:
        for i, (dx, r) in enumerate(((-.06, .10), (.16, .07), (.42, .06), (.72, .07), (1.02, .11))): c.new_path(); c.arc(x + dx * s, y + s * .03, r * s, math.pi, 2 * math.pi); fillc(c, 'FFFFFF' if lit > .9 else mt('FFFFFF', lit), snow)

# ---------------- him ----------------
def tracks41(c, x, y, s, P, ph=0.0, n=9, a=1.0, hz=700, bend=0.0):
    """His own footprints, behind him, up to where he stands. x, y: his feet; s: his height."""
    K = (y - hz) * 4.0
    for i in range(n):
        d = 4.0 - .30 - .42 * (i + ph % 1); m = 1 if (i + int(ph)) % 2 else -1
        if d < 1.0: break
        z = 4.0 / d; Y = hz + K / d; X = x + m * s * .075 * z + bend * (z - 1) * s; w = s * .034 * z
        oval(c, X, Y - w * .8, w, w * .62); fillc(c, P[3], .55 * a); oval(c, X, Y + w * .75, w * .82, w * .36); fillc(c, P[3], .55 * a)
def pole41(c, x, y, s, lit=1.0, rot=0.0, rib=0.0, t=0.0, wind=.5, deep=0.0):
    """His ski pole in the snow. x, y: where it goes in; s: its length."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); line(c, [(0, 0), (0, -s)], s * .046, ink); line(c, [(0, 0), (0, -s)], s * .020, mt('E9EEF8', lit)); oval(c, 0, -s * .10, s * .065, s * .018); fill_stroke(c, mt('5A6AA0', lit), s * .014, ink); rr(c, -s * .032, -s * 1.02, s * .064, s * .17, s * .025); fill_stroke(c, mt('2B2F5C', lit), s * .014, ink); path(c, ('M', s * .01, -s * .99), ('C', s * .10, -s * .95, s * .10, -s * .82, s * .02, -s * .84)); c.set_source_rgb(*ink); c.set_line_width(s * .016); c.stroke(); (bow(c, 0, -s * .70, s * .24 * rib, t, wind, lit) if rib > .05 else None); c.restore()
def back41(c, x, y, s, ph=0.0, t=0.0, lit=1.0, pole=True, bare=0.0, rib=0.0):
    """Him from behind, with his pole. bare: the left hand has no mitten."""
    b_ = .012 * s * abs(math.sin(ph)); a = math.sin(ph)
    if pole: X, Y = x + s * .142, y - s * .305 + a * .05 * s; X2, Y2 = X + s * (.030 - .03 * a), y - s * .03 * max(0, a); line(c, [(X - s * .004, Y - s * .055), (X2, Y2)], s * .030, mink(lit)); line(c, [(X - s * .004, Y - s * .055), (X2, Y2)], s * .013, mt('E9EEF8', lit)); oval(c, X2 - s * .002, Y2 - s * .035, s * .030, s * .010); fill_stroke(c, mt('5A6AA0', lit), s * .009, mink(lit))
    away29(c, x, y, s, ph, t, lit=lit)
    if pole and rib > .05: bow(c, lerp(X, X2, .26), lerp(Y, Y2, .26), s * .115 * rib, t, .35, lit)
    if bare > .5: X, Y = x - s * .135, y - s * .55 - b_ + s * .245 - a * .05 * s; c.new_path(); c.arc(X, Y, s * .044, 0, 7); fill_stroke(c, mt('D5DEFA', lit), s * .020, mink(lit)); [line(c, [(X + s * (-.022 + .018 * i), Y + s * .02), (X + s * (-.026 + .020 * i), Y + s * .058)], s * .017, mt('C2CDF4', lit)) for i in range(3)]
def run41(ph): return ((.20 * math.sin(ph), -.15 * max(0, math.cos(ph))), (-.20 * math.sin(ph), -.15 * max(0, -math.cos(ph)))), ((-.20 * math.sin(ph), .06), (.20 * math.sin(ph), .06))
def walk41(ph): return ((.13 * math.sin(ph), -.05 * max(0, math.cos(ph))), (-.13 * math.sin(ph), -.05 * max(0, -math.cos(ph)))), ((-.11 * math.sin(ph) - .02, .17), (.11 * math.sin(ph) + .02, .17))
def block41(c, x, y, w, h, P, rot=0.0, lit=1.0): c.save(); c.translate(x, y); c.rotate(rot); rr(c, -w / 2, -h, w, h, min(w, h) * .16); fill_stroke(c, mix(P[0], (1, 1, 1), .35 if lit > .8 else .10), 9, mix(P[3], INK, .45)); rr(c, -w / 2 + 8, -h * .42, w - 16, h * .36, 8); fillc(c, P[3], .35); c.restore()
def nest41(c, x, y, r, t, P, lit=1.0, tilt=0.0, up=0.0, wall=True, pack=True):
    """From behind: he sits in the hole he dug, one sees his cap and his shoulders. x, y: the front rim; r: his head."""
    ink = mink(lit); D = mix(P[3], INK, .30)
    if wall: [block41(c, x - r * 3.1 + r * 1.18 * i + (r * .5 if j else 0), y + r * .10 - r * .82 * j - r * .16 * i, r * 1.16, r * .84, P, -.05 + .03 * i, lit) for j in (0, 1) for i in range(2 - j)]
    oval(c, x, y, r * 2.5, r * .72); fill_stroke(c, mix(P[1], (1, 1, 1), .4), 9, mix(P[3], INK, .35)); oval(c, x, y + r * .06, r * 2.12, r * .56); fillc(c, D)
    if pack: rr(c, x + r * .92, y - r * .86, r * .98, r * 1.15, r * .26); fill_stroke(c, mt(SUN, lit), r * .115, ink); rr(c, x + r * 1.08, y - r * .18, r * .66, r * .36, r * .10); fill_stroke(c, mt(mix(SUN, INK, .15), lit), r * .09, ink); bow(c, x + r * 1.42, y - r * .50, r * .50, t, .3, lit)
    yh = y - r * (1.35 + up); path(c, ('M', x - r * 1.20, y + r * .34), ('C', x - r * 1.22, yh + r * 1.3, x - r * .8, yh + r * .92, x, yh + r * .88), ('C', x + r * .8, yh + r * .92, x + r * 1.22, yh + r * 1.3, x + r * 1.20, y + r * .34), 'Z'); fill_stroke(c, mt(TEAL, lit), r * .115, ink); head(c, x, yh, r, face=False, halo=False, tilt=tilt)
    path(c, ('M', x - r * 2.62, y - r * .02), ('C', x - r * 2.0, y + r * .62, x + r * 2.0, y + r * .62, x + r * 2.62, y - r * .02), ('C', x + r * 2.9, y + r * .55, x + r * 2.0, y + r * 1.02, x, y + r * 1.02), ('C', x - r * 2.0, y + r * 1.02, x - r * 2.9, y + r * .55, x - r * 2.62, y - r * .02), 'Z'); c.set_source_rgb(*mix(P[1], (1, 1, 1), .30 if lit > .8 else .08)); c.fill(); path(c, ('M', x - r * 2.50, y + r * .02), ('C', x - r * 1.9, y + r * .60, x + r * 1.9, y + r * .60, x + r * 2.50, y + r * .02)); c.set_source_rgb(*mix(P[3], INK, .35)); c.set_line_width(9); c.stroke(); soft(c, x, y + r * 1.0, r * 2.9, r * .34, P[1], 1)
def hole41(c, t, P, lit=1.0, y=1010, n=3):
    """The same hole, cut open, with n snow blocks against the wind. The floor is at 1196."""
    ink = mink(lit); S1, S2 = mix(P[2], (1, 1, 1), .35 if lit > .8 else .10), mix(P[3], P[2], .35); edge = mix(P[3], INK, .55); yb = 1190
    path(c, ('M', -300, y), ('L', 316, y), ('L', 332, yb - 40), ('C', 336, yb, 350, yb + 6, 390, yb + 6), ('L', 760, yb + 6), ('C', 800, yb + 6, 806, yb - 20, 812, yb - 60), ('L', 830, y + 4), ('L', 1400, y + 4), ('L', 1400, 2300), ('L', -300, 2300), 'Z'); lgrad(c, 0, y, 0, 1700, ((0, S1), (.25, mix(S1, S2, .5)), (1, S2))); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*edge); c.set_line_width(13); c.stroke()
    R = random.Random(8); [line(c, [(x_, y_), (x_ + R.uniform(40, 120), y_ + R.uniform(-5, 5))], 6, S2, .8) for x_, y_ in [(R.uniform(-60, 1080), R.uniform(y + 60, 1640)) for _ in range(46)] if not (290 < x_ < 850 and y_ < yb + 40)]
    [block41(c, 246, y - 88 * j, 136 - 6 * j, 88, P, .02 * (-1) ** j, lit) for j in range(n)]
    return y, yb

# ---------------- the sign at the bottom, this morning ----------------
def _trail41(c):
    c.rectangle(0, 0, 1700, 2300); lgrad(c, 0, 200, 0, 1200, ((0, '3E8FE0'), (.55, 'A6D6F8'), (1, 'EAF6FD'))); c.fill()
    for X, Y, q in ((300, 560, 1.0), (1180, 470, 1.3), (1500, 700, .8)): [(c.new_path(), c.arc(X + dx * q, Y + dy * q, r * q, 0, 7), fillc(c, 'FFFFFF', .92)) for dx, dy, r in ((-90, 10, 46), (-30, -16, 66), (48, -6, 58), (104, 16, 40))]
    M = [(-40, 1330), (180, 1090), (330, 960), (520, 800), (640, 690), (720, 640), (830, 640), (930, 720), (1060, 860), (1240, 1000), (1420, 1130), (1760, 1330)]; poly(c, M); lgrad(c, 0, 640, 0, 1330, ((0, 'FFFFFF'), (.6, 'DCE9F8'), (1, 'B9CFEA'))); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*rgb('5E7FB4')); c.set_line_width(10); c.stroke()
    [(poly(c, P_), fillc(c, '9DB8DE', .8)) for P_ in ([(720, 645), (690, 760), (740, 830), (700, 940), (640, 1040), (560, 1110), (600, 960), (640, 820)], [(830, 645), (880, 760), (850, 860), (940, 980), (1010, 1100), (900, 1040), (820, 900), (810, 760)], [(330, 965), (350, 1060), (300, 1160), (230, 1200), (270, 1080)])]
    P_ = [(1080, 1330), (960, 1230), (1010, 1130), (880, 1060), (900, 960), (800, 900), (790, 800), (770, 700)]; [line(c, [(lerp(a[0], b[0], u), lerp(a[1], b[1], u)), (lerp(a[0], b[0], u + .5), lerp(a[1], b[1], u + .5))], 8, rgb('E8475F')) for a, b in zip(P_, P_[1:]) for u in (0,)]; line(c, [(770, 640), (770, 560)], 9, INK); poly(c, [(770, 562), (836, 584), (770, 606)]); fill_stroke(c, EMBER, 7)
    path(c, ('M', -40, 1330), ('C', 300, 1270, 700, 1300, 900, 1310), ('C', 1200, 1320, 1500, 1290, 1760, 1310), ('L', 1760, 2300), ('L', -40, 2300), 'Z'); lgrad(c, 0, 1290, 0, 2300, ((0, 'FFFFFF'), (.35, 'EDF5FD'), (1, 'C6DAF2'))); c.fill()
    for X, Y, s_, sd in ((120, 1400, 560, 1), (330, 1360, 380, 2), (1330, 1380, 430, 3), (1530, 1430, 640, 4), (1190, 1345, 290, 5), (30, 1520, 700, 6)): snowpine(c, X, Y, s_, rgb('2F7A62'), rgb('FFFFFF'), sd)
def trail41(c, t, dx=0.0): put41(c, once41('trail', 1700, 2300, _trail41, False), -310 + dx, -190)
def sign41(c, x, y, s, u0=9.0, u1=9.0, u2=9.0, t=0.0, lit=1.0, blink=0.0, look=(0, 0), eyes=False):
    """CAN'T SEE? STOP. WAIT. x, y: the ground; s: how wide. u0, u1, u2: seconds since each line was said."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .022
    for m in (-1, 1): rr(c, m * .34 - .035, -1.02, .07, 1.04, .02); fill_stroke(c, q('8E5C3C'), lw, ink)
    rr(c, -.50, -1.06, 1.0, .72, .05); fill_stroke(c, q('2E6E58'), lw * 1.15, ink); rr(c, -.465, -1.025, .93, .65, .035); c.set_source_rgb(*q('F4F0E0')); c.set_line_width(.012); c.stroke()
    k = out_back(min(1, u0 / .20), 1.7) if u0 > 0 else 0; (c.save(), c.translate(0, -.885), c.scale(max(.01, k), max(.01, k)), text(c, "CAN'T SEE?", 0, .045, .155, q('F7F3E4')), c.restore()) if k > .02 else None
    for v, w_, xx, bg, fg in ((u1, 'STOP.', -.235, 'E8323C', 'FFFFFF'), (u2, 'WAIT.', .235, 'FFC93C', '1B1E3E')):
        k = out_back(min(1, v / .20), 1.9) if v > 0 else 0
        if k > .02: c.save(); c.translate(xx, -.585); c.scale(k, k); rr(c, -.205, -.155, .41, .31, .05); fill_stroke(c, q(bg), lw, ink); text(c, w_, 0, .048, .134, q(fg)); c.restore()
    for m in (-1, 1):
        if eyes: ex, ey = m * .20, -.95; oval(c, ex, ey, .085, .085 * (1 - .92 * blink)); fill_stroke(c, (1, 1, 1), .016, ink); (oval(c, ex + .035 * look[0], ey + .035 * look[1], .040, .046), fillc(c, ink)) if blink < .5 else None
        else: c.new_path(); c.arc(m * .43, -.985, .016, 0, 7); fill_stroke(c, q('C9D2E8'), .008, ink)
    path(c, ('M', -.54, -1.045), ('C', -.52, -1.12, -.40, -1.13, -.30, -1.12), ('C', -.12, -1.17, .06, -1.12, .20, -1.13), ('C', .36, -1.16, .52, -1.12, .54, -1.045), ('C', .44, -1.02, .30, -1.05, .16, -1.035), ('C', .0, -1.01, -.12, -1.05, -.28, -1.03), ('C', -.40, -1.01, -.50, -1.02, -.54, -1.045), 'Z'); fill_stroke(c, q('FCFDFF'), lw * .9, ink); c.restore()
def soup41(c, x, y, s, t, k=1.0):
    """What he sees when he sees a light: a stove, a bowl of soup."""
    c.save(); c.translate(x, y); c.scale(s * k, s * k); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .045
    line(c, [(-.52, -.60), (-.52, -1.02)], .17, INK); line(c, [(-.52, -.60), (-.52, -1.02)], .09, rgb('4A5078')); rr(c, -.86, -.66, .68, .68, .20); fill_stroke(c, rgb('5A618E'), lw); glow(c, -.52, -.30, .50, EMBER, .7); rr(c, -.74, -.48, .44, .34, .08); fill_stroke(c, rgb('FF8A3C'), lw * .9)
    for i in range(3): h = .20 + .05 * math.sin(t * 9 + i * 2); X = -.64 + .12 * i; path(c, ('M', X - .05, -.16), ('C', X - .07, -.16 - h * .5, X, -.16 - h * .6, X, -.16 - h), ('C', X + .02, -.16 - h * .6, X + .08, -.16 - h * .4, X + .05, -.16), 'Z'); fillc(c, ('FFD65A', 'FFF0A0', 'FFC23D')[i])
    [line(c, [(X, .02), (X - .03, .12)], .06, INK) for X in (-.74, -.30)]
    for i in range(3): u = (t * .5 + i / 3) % 1; X = .22 + .18 * i + .05 * math.sin(u * 7 + i); path(c, ('M', X, -.34 - .30 * u), ('C', X + .08, -.42 - .30 * u, X - .08, -.50 - .30 * u, X, -.58 - .30 * u)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(.62, .70, .84, .9 * (1 - u) * min(1, u * 5)); c.set_line_width(.045); c.stroke()
    path(c, ('M', .0, -.26), ('C', .04, .10, .20, .12, .40, .12), ('C', .60, .12, .76, .10, .80, -.26), 'Z'); fill_stroke(c, TEAL, lw); oval(c, .40, -.26, .40, .085); fill_stroke(c, rgb('FFB65A'), lw); [(oval(c, X, Y, .05, .025), fillc(c, col)) for X, Y, col in ((.24, -.26, 'E8475F'), (.42, -.23, '4FB36A'), (.56, -.27, 'E8475F'))]; line(c, [(.62, -.28), (.90, -.56)], .075, INK); line(c, [(.62, -.28), (.90, -.56)], .032, rgb('D8DEEE')); c.restore()

# ---------------- his eyes ----------------
def eyes41(c, t, lid=0.0, look=(0, 0), lit=1.0, on=1.0, big=1.0, sun=0.0):
    """From so near that one sees what he sees."""
    sk = mt(mix(MOON, GOLD, sun), lit); ink = mink(lit); c.rectangle(-300, -300, W + 600, H + 600); fillc(c, sk)
    for X, Y, r in ((70, 1290, 120), (980, 1330, 90), (560, 1560, 140), (1040, 700, 60)): c.new_path(); c.arc(X, Y, r, 0, 7); fillc(c, mt(mix(CRATER, rgb('FFC25E'), sun), lit)); c.new_path(); c.arc(X, Y, r * .84, .15, 2.7); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(r * .16); c.stroke()
    for m in (-1, 1): oval(c, 540 + m * 390, 1270, 120, 66); fillc(c, mt('F29BC0', lit), .5)
    for m in (-1, 1):
        x, y = 540 + m * 262, 880; rx, ry = 214 * big, 262 * big; oval(c, x, y, rx, ry); c.set_source_rgb(*mt('FFFFFF', lit)); c.fill_preserve(); c.save(); c.clip(); px, py = x + look[0] * 60, y + look[1] * 60; oval(c, px, py, 150, 176); fillc(c, INK)
        c.save(); oval(c, px, py, 146, 172); c.clip(); g = cairo.LinearGradient(0, py - 176, 0, py + 176); g.add_color_stop_rgb(0, *mix(INK, rgb('9DB4DC'), .10)); g.add_color_stop_rgb(1, *mix(INK, rgb('9DB4DC'), .55)); c.set_source(g); c.paint(); cabin41(c, px, py + 62, 176, t, lit=on, P=P41('dusk'), k=.9, melt=.0, smoke=.7); c.restore(); oval(c, px + 54, py - 92, 26, 34); fillc(c, (1, 1, 1), .92)
        h = lerp(-ry - 40, ry + 30, lid); c.rectangle(x - rx - 30, y - ry - 60, 2 * rx + 60, h + ry + 60); fillc(c, mix(sk, INK, .06)); line(c, [(x - rx - 40, y + h), (x + rx + 40, y + h)], 22, ink); c.restore(); oval(c, x, y, rx, ry); c.set_source_rgb(*ink); c.set_line_width(26); c.stroke()
        line(c, [(x - m * 150, y - 372 + 26 * (1 - lid)), (x + m * 140, y - 330)], 34, ink)
    path(c, ('M', -300, -300), ('L', 1400, -300), ('L', 1400, 300), ('C', 900, 400, 180, 400, -300, 300), 'Z'); fill_stroke(c, mt(EMBER, lit), 28, ink); path(c, ('M', -300, 330), ('C', 180, 440, 900, 440, 1400, 330)); c.set_source_rgba(*ink, .16); c.set_line_width(46); c.stroke()

# ---------------- the first sun ----------------
SN = ('FFF6EE', 'F3E6EC', 'D3CCEA')      # snow in the first sun: lit, in between, shadow
def _dawnsky41(c):
    c.rectangle(0, 0, 1900, 1100); lgrad(c, 0, 150, 0, 930, ((0, '6FA6E6'), (.45, 'B9D3F2'), (.78, 'FFE0C6'), (1, 'FFC99C'))); c.fill(); R = random.Random(12)
    for i in range(9): X, Y, L_ = R.uniform(0, 1900), R.uniform(250, 720), R.uniform(160, 420); oval(c, X, Y, L_, R.uniform(7, 15)); fillc(c, 'FFF0E0', .55)
    for col, b, a_, sd in (('B9A6D6', 905, 62, 3), ('9C8FCB', 930, 46, 8)):
        RR = random.Random(sd); x = -40; P_ = [(-40, 1100)]
        while x < 1960: P_.append((x, b - RR.uniform(.1, 1) * a_)); x += RR.uniform(40, 110)
        poly(c, P_ + [(1960, 1100)]); fillc(c, col)
def dawnsky41(c, t, dx=0.0, dy=0.0, sun=(90, 610), a=1.0):
    put41(c, once41('dsky', 1900, 1100, _dawnsky41, False), -410 + dx, -230 + dy); (sun_(c, sun[0], sun[1], 52, t, a), rays(c, sun[0], sun[1], t, .10 * a, 16, SUN_L, 1500)) if sun else None
def billow41(c, y, x0, x1, r, col, edge, seed=1, t=0.0, a=1.0, sp=6.0, lw=0.0, deep=700, fade=False):
    """One bank of cloud: a scalloped top at y, filled down to y + deep."""
    R = random.Random(seed); x = x0 - 2 * r + ((sp * t) % (2 * r)) - 2 * r; P_ = []; c.new_path(); c.move_to(x, y + deep); c.line_to(x, y)
    i = 0
    while x < x1 + 3 * r: w = r * (1.0 + .7 * math.sin(i * 2.3 + seed) ** 2); h = w * .34 * (1 + .12 * math.sin(t * .7 + i)); c.curve_to(x + w * .08, y - h, x + w * .92, y - h, x + w, y - 4 * math.sin(i)); x += w; i += 1
    c.line_to(x, y + deep); c.close_path(); g = cairo.LinearGradient(0, y - r * .3, 0, y + (deep if fade else r * 1.3)); g.add_color_stop_rgba(0, *rgb(col), a); g.add_color_stop_rgba(1, *rgb(edge), 0 if fade else a); c.set_source(g); (c.fill_preserve(), c.set_source_rgba(*rgb('8F86C4'), .55 * a), c.set_line_width(lw), c.stroke()) if lw else c.fill()
def nextpeak41(c, x=CABX, y=CABY, s=1.0, a=1.0, down=900, ink=True, deep=0.0, edge=960):
    """The mountain the cabin stands on. x, y: the floor of the cabin."""
    M = [(-78, 6), (74, 6), (112, 34), (150, 46), (196, 110), (262, 150), (330, 262), (430, 330), (520, 470), (660, 600), (760, down), (-760, down), (-640, 610), (-520, 500), (-430, 350), (-340, 292), (-262, 170), (-180, 122), (-128, 48)]
    c.save(); c.translate(x, y); c.scale(s, s); poly(c, M); g = cairo.LinearGradient(-420, 0, 420, 0); [g.add_color_stop_rgba(p_, *rgb(q), a) for p_, q in ((0, 'FFE6D2'), (.48, 'FFF3EA'), (.56, 'C9BCE4'), (1, '9E95D0'))]; c.set_source(g); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*rgb('4C4C86'), a); c.set_line_width(8); (c.stroke() if ink else c.new_path())
    for P_ in ([(-96, 70), (-60, 120), (-88, 190), (-150, 250), (-210, 262), (-170, 180)], [(20, 60), (56, 130), (30, 220), (76, 330), (18, 300), (-14, 190)], [(150, 110), (190, 190), (168, 270), (236, 370), (150, 330), (122, 210)], [(-250, 300), (-220, 390), (-290, 480), (-380, 510), (-320, 400)], [(300, 330), (360, 440), (340, 540), (430, 640), (310, 600), (270, 450)], [(-60, 360), (-20, 470), (-70, 580), (-160, 640), (-120, 490)]): poly(c, P_); fillc(c, '6E6CA8', .85 * a)
    if deep > .01: poly(c, M); g = cairo.LinearGradient(0, 40, 0, (edge - y) / s + 60); g.add_color_stop_rgba(0, *rgb('454E9A'), 0); g.add_color_stop_rgba(1, *rgb('454E9A'), .86 * deep); c.set_source(g); c.fill()      # the valley is still in the shadow
    c.restore()
def vista41(c, t, k, cab=1.0, lit=1.0, smoke=1.0, prints=0.0, line_=1.0, near=True, edge=960, sky=True, foot=(500, CABX - 14)):
    """The same place in the first sun, looking where he was going. k 0: a field, all the way to the cabin. k 1: the cloud has gone down, and one sees what was under it. edge: where his own snow ends. prints: bare feet on the top of the cloud."""
    if sky: dawnsky41(c, t)
    hz = 706; F0, F1 = mix(rgb(SN[0]), rgb(SN[1]), .35), mix(rgb(SN[0]), rgb(SN[1]), .75); e = ease(ramp(k, 0, .30)); dp = ease(ramp(k, .25, 1)); sp = edge - hz; h2 = lambda q: '%02X%02X%02X' % tuple(int(255 * clamp(v)) for v in q)
    c.rectangle(-500, hz, W + 1000, 900); lgrad(c, 0, hz, 0, edge + 40, ((0, mix(rgb('FFE9D6'), rgb('FFF1E4'), .5)), (.22, mix(F1, rgb('E3D6EE'), e)), (.60, mix(F1, rgb('8C8FCB'), dp)), (1, mix(F1, rgb('454E9A'), dp)))); c.fill()
    if k > .01: [billow41(c, hz + 6 + 13 * i, -300, W + 300, 40 + 16 * i, 'FFF4E8', 'DCCDEA', i + 3, t, .8 * e, 3 + i, 0, 90, True) for i in range(3)]
    yb = lerp(hz + 8, edge + 90, k)
    if k > .01: c.save(); c.rectangle(-500, 0, W + 1000, yb + 30); c.clip(); nextpeak41(c, deep=dp, edge=edge); c.restore()
    if cab: cabin41(c, t=t, lit=lit, smoke=smoke, P=P41('dawn'), melt=1.0 - e, gl=.7)
    if k > .01:
        g = cairo.LinearGradient(0, yb - 70, 0, yb + 30); m_ = mix((1, .95, .92), rgb('B9B4E2'), dp); g.add_color_stop_rgba(0, *m_, 0); g.add_color_stop_rgba(1, *m_, .85 * e); c.set_source(g); c.rectangle(-500, yb - 70, W + 1000, 100); c.fill()
        for i in range(6): billow41(c, yb + 8 + 30 * i + 7 * i * i, -300, W + 300, 84 + 34 * i, h2(mix(rgb(('FFF6EE', 'FDEFE9', 'F6E6EA', 'F1E2EC', 'EBDCEC', 'E4D6EC')[i]), rgb('A6A6DC'), dp * .62)), h2(mix(rgb(('E3D2EA', 'D9C8E8', 'CDBEE4', 'C6B8E2', 'BFB2E0', 'B7ABDE')[i]), rgb('7A7CC0'), dp * .62)), 11 + i, t, e, 8 + 5 * i, 0)
    if prints > .01:
        for i in range(15): u = i / 14; q = u ** .62; Y = lerp(edge + 30, yb + 10, q); d = 1 + 7.5 * q ** 1.6; X = lerp(foot[0], foot[1], q) + (-1) ** i * 46 / d; s_ = 150 / d; oval(c, X, Y, s_ * .34, s_ * .17); fillc(c, '8472C4', .66 * prints); [(oval(c, X + s_ * (-.25 + .125 * j), Y - s_ * (.215 + .035 * math.sin(j * .8)), s_ * .056, s_ * .040), fillc(c, '8472C4', .66 * prints)) for j in range(5)]
    if near: nearsnow41(c, t, edge, e * line_)
def nearsnow41(c, t, y=884, e=1.0, ripples=1.0, dip=0.0):
    """The snow he stands on, with its edge."""
    path(c, ('M', -400, y - 10), ('C', -60, y - 30, 160, y + 18, 380, y + 4), ('C', 600, y - 14, 760, y + 26, 940, y + 6), ('C', 1160, y - 16, 1300, y + 10, 1500, y), ('L', 1500, 2500), ('L', -400, 2500), 'Z')
    g = cairo.LinearGradient(0, y - 20, 0, 1920); A = mix(mix(rgb(SN[0]), rgb(SN[1]), .35), mix(rgb(SN[0]), rgb(SN[1]), .62), .5); [g.add_color_stop_rgba(p_, *q, a_) for p_, q, a_ in ((0, mix(A, rgb('FFFDFA'), e), clamp(e * 1.4)), (.10, mix(A, rgb('FFF6EE'), e), clamp(e * 1.4 + .3)), (.35, rgb('F8ECEE'), 1), (1, rgb('CBC6EA'), 1))]; c.set_source(g); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*rgb('4C4C86'), e); c.set_line_width(11); (c.stroke() if e > .02 else c.new_path())
    if ripples > .02:
        R = random.Random(6)
        for i in range(34): u = R.random(); Y = y + 40 + 900 * u ** 1.3; X = R.uniform(-160, W + 40); L_ = (90 + 260 * u) * R.uniform(.6, 1.2); path(c, ('M', X, Y), ('C', X + L_ * .25, Y - 9 - 9 * u, X + L_ * .7, Y - 8 - 8 * u, X + L_, Y + 3), ('C', X + L_ * .7, Y + 5 + 9 * u, X + L_ * .3, Y + 7 + 9 * u, X, Y), 'Z'); fillc(c, 'A9A2DA', .40 * ripples)

def above41(c, t, k=0.0, steps=0.0, him=(540, 1190), rot=math.pi, sw=0.0, z=1.9, hole=1.0, pole=1.0, rib=1.0, sink=1.0, far=0.0, him_=True):
    """From straight above. k 0: white, his track and nothing else. k 1: the same place in the sun, with the edge that was there all the time. steps: how many of the eleven one sees."""
    A = [mix(rgb(a), rgb(b), k) for a, b in (('F8FAFD', 'FFF9F2'), ('E8EFF7', 'EFE4F0'))]; c.rectangle(-600, -600, W + 1200, H + 1200); lgrad(c, 0, 300, 0, 1920, ((0, A[0]), (1, A[1]))); c.fill(); ye = lambda x: 560 + 30 * math.sin(x / 150 + .6) + 12 * math.sin(x / 47)
    put41(c, once41('shade', 1600, 2600, _shade41), -260, -300, .5 * (1 - k)) if k < .99 else None
    if k > .01:
        R = random.Random(16)
        for i in range(44): X, Y, L_ = R.uniform(-60, W), R.uniform(640, 1880), R.uniform(70, 210); path(c, ('M', X, Y), ('C', X + L_ * .3, Y - 13, X + L_ * .7, Y - 11, X + L_, Y + 4), ('C', X + L_ * .7, Y + 10, X + L_ * .3, Y + 12, X, Y), 'Z'); fillc(c, 'B3A9DE', .36 * k)
        E_ = [(x, ye(x)) for x in range(-600, W + 640, 18)]; poly(c, E_ + [(W + 640, -700), (-600, -700)]); g = cairo.LinearGradient(0, -100, 0, 640); [g.add_color_stop_rgba(p_, *rgb(q), k) for p_, q in ((0, '8FA2E0'), (.55, '5B68B8'), (1, '333D86'))]; c.set_source(g); c.fill(); c.save(); poly(c, E_ + [(W + 640, -700), (-600, -700)]); c.clip()
        for i in range(16): X, Y, r = R.uniform(-100, W + 100), R.uniform(-60, 470), R.uniform(50, 130); X = (X + t * 14 + 200) % (W + 400) - 200; [soft(c, X + dx * r, Y + dy * r, r * q, r * q * .72, (.86, .87, .98), .50 * k * sink) for dx, dy, q in ((0, 0, 1), (.8, .1, .8), (-.7, .2, .7))]
        poly(c, E_ + [(x, y - 54 - 16 * math.sin(x / 31)) for x, y in reversed(E_)]); fillc(c, '2B3374', .55 * k); c.restore()
        line(c, E_, 40, rgb('FFFFFF'), .9 * k); line(c, [(x, y - 16) for x, y in E_], 11, rgb('3C4488'), k); [line(c, [(x, ye(x) + 118 + 9 * math.sin(x / 29)), (x + 34, ye(x + 34) + 118 + 9 * math.sin((x + 34) / 29))], 6, rgb('9C92D4'), .8 * k) for x in range(-40, W + 40, 62)]
    col = mix(rgb('BCCADD'), rgb('9C93D2'), k); hx, hy = him
    for i in range(16): y = hy + 90 + 58 * i + far; m = (-1) ** i; x = hx + m * 26 + 90 * math.sin(i * .30) * (i / 15) ** 1.2; oval(c, x, y, 15, 22, .10 * m); fillc(c, col, .85); oval(c, x, y + 27, 12, 10); fillc(c, col, .85)
    if hole > .02: oval(c, hx, hy, 150 * hole, 128 * hole); fill_stroke(c, mix(A[0], (1, 1, 1), .5), 8, mix(col, INK, .25)); oval(c, hx, hy + 5, 126 * hole, 104 * hole); fillc(c, mix(col, INK, .18))
    for i in range(min(11, int(steps + .999))):
        u = clamp(steps - i); y = hy - 176 - 54 * i; m = (-1) ** i; x = hx + m * 30; q = out_back(u, 1.8); off = y < ye(x)
        c.save(); c.translate(x, y); c.scale(max(.05, q), max(.05, q)); c.set_dash([10, 8]); oval(c, 0, -10, 17, 23); c.set_source_rgb(*(rgb('FFFFFF') if off else rgb('E8323C'))); c.set_line_width(6.5); c.stroke(); oval(c, 0, 22, 13, 11); c.stroke(); c.set_dash([]); text(c, str(i + 1), m * 78, 16, 48, SUN if i < 10 else rgb('FF5A4A'), stroke=9); c.restore()
    if pole > .02: line(c, [(hx + 74, hy - 128), (hx + 74 + 150 * k, hy - 96)], 12, mix(col, rgb('7C74C0'), .6), .6 * k); c.new_path(); c.arc(hx + 74, hy - 128, 13, 0, 7); fill_stroke(c, rgb('2B2F5C'), 6); (bow(c, hx + 74, hy - 128, 62 * rib, t, .4) if rib > .05 else None)
    if him_: top29(c, hx, hy, rot, t, z, sw)

def gap41(c, t, k, cab=1.0, lit=1.0):
    """The two mountains from the side, with the cloud between them. k 0: it reaches exactly up to his feet. k 1: it is gone."""
    dawnsky41(c, t, sun=(70, 560)); Y0 = 906; yb = lerp(Y0 + 2, 1780, k); e = ease(ramp(k, 0, .12))
    c.rectangle(-300, 700, W + 600, 1600); lgrad(c, 0, 700, 0, 1920, ((0, 'E9D9EC'), (.35, 'A9A8DC'), (1, '4A539E'))); c.fill(); nextpeak41(c, 800, 900, .92, 1.0, 1300, True, .9, 1700)
    if cab: cabin41(c, 800, 902, CABS, t, lit, 1.0, P=P41('dawn'), melt=0, gl=.7)
    M = [('M', -200, Y0 + 2), ('L', 330, Y0 - 2), ('C', 400, Y0 - 8, 440, Y0 - 2, 470, Y0 + 22), ('C', 484, Y0 + 40, 470, Y0 + 58, 446, Y0 + 58), ('C', 410, Y0 + 56, 376, Y0 + 66, 352, Y0 + 104), ('L', 336, Y0 + 220), ('L', 356, Y0 + 330), ('L', 310, Y0 + 470), ('L', 326, Y0 + 640), ('L', 268, Y0 + 800), ('L', 280, 2300), ('L', -200, 2300), 'Z']
    path(c, *M); lgrad(c, 0, Y0, 0, 1900, ((0, '8E8AC4'), (.4, '6A6BB0'), (1, '3C4490'))); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    for P_ in ([(-200, 1090), (60, 1060), (190, 1120), (300, 1090), (250, 1180), (90, 1160), (-200, 1220)], [(-200, 1330), (120, 1290), (270, 1360), (200, 1420), (40, 1390), (-200, 1450)], [(330, 1060), (344, 1180), (280, 1230), (300, 1130)], [(-200, 1580), (90, 1540), (230, 1600), (120, 1660), (-200, 1700)]): poly(c, P_); fillc(c, 'F3E9F4', .85)
    path(c, ('M', -200, Y0 + 2), ('L', 330, Y0 - 2), ('C', 400, Y0 - 8, 440, Y0 - 2, 470, Y0 + 22), ('C', 484, Y0 + 40, 470, Y0 + 58, 446, Y0 + 58), ('C', 380, Y0 + 50, 330, Y0 + 62, 240, Y0 + 58), ('C', 120, Y0 + 52, 40, Y0 + 72, -200, Y0 + 60), 'Z'); lgrad(c, 0, Y0 - 6, 0, Y0 + 66, ((0, 'FFFCF8'), (1, 'E2D6EE'))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    if e > .02: [billow41(c, yb + 12 + 58 * i, 300, W + 300, 90 + 22 * i, ('FFF8F1', 'FDF0EA', 'F8E9EC', 'F2E2EC', 'EBDAEB', 'E2D0E8')[i], ('EEDDEB', 'E3D2EA', 'D8C8E8', 'CDBEE4', 'C2B4E0', 'B6AADC')[i], 21 + i, t, 1.0, 7 + 4 * i, 5 if i == 0 else 0) for i in range(6)]
    if e < 1: g = cairo.LinearGradient(0, Y0, 0, Y0 + 700); g.add_color_stop_rgba(0, *rgb('FFFAF5'), 1 - e); g.add_color_stop_rgba(1, *rgb('E3D2EA'), 1 - e); c.set_source(g); c.rectangle(-300, Y0 - 15, W + 700, 1400); c.fill()      # a field, as far as anybody can tell

def edge41(c, t):
    """Where his snow ends, from above and a little from behind."""
    c.rectangle(-300, -300, W + 600, 1500); lgrad(c, 0, 200, 0, 900, ((0, '9DB6EA'), (.45, '6F7FC9'), (1, '353F8A'))); c.fill()
    R = random.Random(5); [([soft(c, (X + t * 16 + 200) % (W + 400) - 200 + dx * r, Y + dy * r, r * q, r * q * .6, (.90, .90, .99), .55) for dx, dy, q in ((0, 0, 1), (.8, .1, .8), (-.7, .2, .7))]) for X, Y, r in [(R.uniform(-100, W + 100), R.uniform(330, 800), R.uniform(70, 170)) for _ in range(11)]]
    ye = lambda x: 800 + 30 * math.sin(x / 170 + 1.0) + 10 * math.sin(x / 53); E_ = [(x, ye(x)) for x in range(-300, W + 340, 18)]
    poly(c, [(x, y + 40) for x, y in E_] + [(x, y - 40 - 12 * math.sin(x / 31)) for x, y in reversed(E_)]); fillc(c, '252D6C', .5)
    poly(c, E_ + [(W + 340, 2400), (-300, 2400)]); lgrad(c, 0, 780, 0, 1920, ((0, 'FFFCF8'), (.3, 'FBF0EF'), (1, 'D2CBEC'))); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke(); line(c, [(x, y + 26) for x, y in E_], 14, rgb('E6DAF0'), .9)
    for i in range(16): X, Y, L_ = R.uniform(-60, W), R.uniform(950, 1880), R.uniform(90, 240); path(c, ('M', X, Y), ('C', X + L_ * .3, Y - 13, X + L_ * .7, Y - 11, X + L_, Y + 4), ('C', X + L_ * .7, Y + 10, X + L_ * .3, Y + 12, X, Y), 'Z'); fillc(c, 'B3A9DE', .40)
def barefoot41(c, x, y, s, rot=0.0, a=1.0, col='7C6CBE', side=1):
    """One bare footprint, from above, toes up the picture. s: its length."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * side, s); path(c, ('M', -.02, .50), ('C', -.17, .50, -.18, .30, -.13, .14), ('C', -.09, .0, -.19, -.08, -.19, -.20), ('C', -.18, -.33, .17, -.33, .19, -.17), ('C', .21, -.02, .10, .08, .12, .26), ('C', .14, .42, .10, .50, -.02, .50), 'Z'); fillc(c, col, a)
    [(oval(c, dx, dy, r, r * 1.18), fillc(c, col, a)) for dx, dy, r in ((-.145, -.405, .062), (-.040, -.440, .046), (.045, -.430, .041), (.118, -.395, .036), (.180, -.340, .031))]; path(c, ('M', -.02, .50), ('C', .10, .50, .14, .42, .12, .26)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, .8 * a); c.set_line_width(.022); c.stroke(); c.restore()
def bootup41(c, x, y, s, rot=0.0, lit=1.0):
    """One of his own boots from above, toe up the picture."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); path(c, ('M', -.17, .50), ('C', -.22, .20, -.23, -.12, -.19, -.34), ('C', -.15, -.56, .15, -.56, .19, -.34), ('C', .23, -.12, .22, .20, .17, .50), 'Z'); fill_stroke(c, mt(EMBER, lit), .055, mink(lit)); path(c, ('M', -.16, -.30), ('C', -.10, -.42, .10, -.42, .16, -.30)); c.set_source_rgba(*mink(lit), .5); c.set_line_width(.026); c.stroke(); [line(c, [(-.085, -.16 + .10 * i), (.085, -.12 + .10 * i)], .036, rgb('FFD24A')) for i in range(3)]; rr(c, -.19, .24, .38, 3.4, .06); fill_stroke(c, mt('3A3F70', lit), .055, mink(lit)); rr(c, -.21, .16, .42, .16, .07); fill_stroke(c, mt('FBFCFF', lit), .045, mink(lit)); c.restore()
def eyeline41(c, t, far=1.0, near=1.0, u0=9.0, u1=9.0, P=None):
    """Big and far away, or small and close: the eye cannot tell. far, near: how much of each one sees."""
    P = P or P41(); x0, y0 = 172, 860; col = rgb('6E7FA6'); s = .232
    for m in (-1, 1): line(c, [(x0 + 60, y0 + m * 14), (1200, y0 + m * (14 + s * 968))], 7, col, .9)
    if far > .02:
        q = out_back(far, 1.5); c.save(); c.translate(884, y0 + 168); c.scale(q, q); c.push_group(); tent41(c, 0, 0, 424, t, P=P); c.pop_group_to_source(); c.paint_with_alpha(.42); c.restore()
    if near > .02: q = out_back(near, 2.0); c.save(); c.translate(404, y0 + 56); c.scale(q, q); tent41(c, 0, 0, 142, t, P=P); c.restore()
def flake41(c, x, y, r, rot=0.0, a=1.0):
    """The only snowflake there is."""
    for w, col in ((r * .34, rgb('7F97C4')), (r * .15, (1, 1, 1))):
        for i in range(6): q = rot + i * math.pi / 3; X, Y = x + r * math.cos(q), y + r * math.sin(q); line(c, [(x, y), (X, Y)], w, col, a); [line(c, [(x + r * .58 * math.cos(q), y + r * .58 * math.sin(q)), (x + r * .86 * math.cos(q + m * .34), y + r * .86 * math.sin(q + m * .34))], w, col, a) for m in (-1, 1)]
def ring41(c, x, y, u, s, col=(1, .95, .80), a=1.0):
    """What the top of a cloud does when somebody steps on it."""
    for i in range(2):
        v = u - i * .16
        if 0 < v < .8: oval(c, x, y, s * (.2 + 1.5 * v), s * (.05 + .34 * v)); c.set_source_rgba(*col, a * .75 * (1 - v / .8)); c.set_line_width(max(1.5, s * .05 * (1 - v))); c.stroke()
def panel41(c, x, y, w, h, fn, tag='', rot=0.0, k=1.0):
    """A picture on a wall: fn draws the world, and the frame shows the part of it that lies behind the frame."""
    if k <= .02: return
    q = out_back(min(1, k), 1.3); c.save(); c.translate(x + w / 2, y + h / 2); c.scale(q, q); c.rotate(rot); c.translate(-x - w / 2, -y - h / 2); rr(c, x - 16, y - 8, w + 40, h + 40, 30); c.set_source_rgba(0, 0, 0, .28); c.fill(); rr(c, x - 18, y - 18, w + 36, h + 36, 30); fill_stroke(c, PAPER, 11); c.save(); rr(c, x, y, w, h, 16); c.clip(); fn(c); c.restore(); rr(c, x, y, w, h, 16); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); (pill(c, tag, x + 122, y + 52, 50, 1, INK, PAPER) if tag else None); c.restore()
def over41(c, t, k=1.0, tear=0.0, him=(330, 1500)):
    """From above: his snow, the edge, and the top of the cloud, with bare feet on it, all the way to the next mountain. tear: how far the cloud has come apart."""
    c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, 1150, ((0, '6F7FCB'), (.6, '4C58A8'), (1, '39428E'))); c.fill()
    R = random.Random(31); B = [(R.uniform(-80, W + 80), 330 + 62 * (i // 7) + R.uniform(-26, 26), R.uniform(120, 190)) for i in range(98)]
    g = cairo.LinearGradient(0, 170, 0, 420); g.add_color_stop_rgba(0, .99, .95, .95, 0); g.add_color_stop_rgba(1, .99, .95, .95, max(0, 1 - 1.5 * tear)); c.set_source(g); c.rectangle(-300, 150, W + 600, 1100); c.fill()
    for sh in (1, 0):
        for i, (x, y, r) in enumerate(B): d = abs(x - 590) / 540; v = 1 - tear * (.55 + .6 * d) * (1 if i % 3 else .7); r2 = r * max(.0, v); (soft(c, x + (x - 560) * .10 * tear + 6 * math.sin(t * .6 + i), y + (26 if sh else 0), r2, r2 * .78, rgb('A79EDA') if sh else (1, .975, .95), .85 if sh else .95) if r2 > 6 else None)
    # the next mountain, from above
    X, Y = 640, 470; A_ = [(-250, 40), (-160, -30), (-120, -120), (-20, -90), (70, -150), (120, -60), (250, -40), (180, 40), (210, 130), (90, 100), (20, 170), (-60, 90), (-170, 130)]; poly(c, [(X + x * 1.0, Y + y * 1.0) for x, y in A_]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('FFF6EE'), 10, rgb('4C4C86'))
    for a_, b_, d_ in (((0, 0), (120, -60), (250, -40)), ((0, 0), (210, 130), (90, 100)), ((0, 0), (-60, 90), (20, 170)), ((0, 0), (180, 40), (210, 130)), ((0, 0), (70, -150), (120, -60)), ((0, 0), (-170, 130), (-60, 90))): poly(c, [(X + p, Y + q_) for p, q_ in (a_, b_, d_)]); fillc(c, 'A9A2D8', .75)
    cabin41(c, X, Y + 26, 128, t, 1.0, 1.0, P=P41('dawn'), melt=0, gl=.8)
    for i in range(13):
        u = i / 12; x, y = lerp(560, 628, u) + 40 * math.sin(u * 3.1) + (-1) ** i * 30, lerp(1030, 640, u); a_ = k * (1 - tear * .55 * (i % 3 == 1)); barefoot41(c, x, y, lerp(92, 58, u), .10 * (-1) ** i + .10, a_, '7566B8', (-1) ** i)
    ye = lambda x: 1120 + 30 * math.sin(x / 150 + 2.0) + 12 * math.sin(x / 47); E_ = [(x, ye(x)) for x in range(-300, W + 340, 18)]; poly(c, E_ + [(W + 340, 2400), (-300, 2400)]); lgrad(c, 0, 1080, 0, 1920, ((0, 'FFFCF8'), (.4, 'F8EEF0'), (1, 'D6CFEE'))); c.fill_preserve(); c.set_source_rgb(*rgb('3C4488')); c.set_line_width(12); c.stroke(); line(c, [(x, y + 22) for x, y in E_], 12, (1, 1, 1), .95)
    for i in range(16): X_, Y_, L_ = R.uniform(-60, W), R.uniform(1230, 1880), R.uniform(80, 210); path(c, ('M', X_, Y_), ('C', X_ + L_ * .3, Y_ - 13, X_ + L_ * .7, Y_ - 11, X_ + L_, Y_ + 4), ('C', X_ + L_ * .7, Y_ + 10, X_ + L_ * .3, Y_ + 12, X_, Y_), 'Z'); fillc(c, 'B3A9DE', .40)
    [barefoot41(c, 540 + (-1) ** i * 32 + 14 * i, 1190 + 66 * i, 92, .10 * (-1) ** i, .95 * k, '8E80CC', (-1) ** i) for i in range(4)]
def snowcap41(c, x, y, r, lit=1.0):
    """The snow of a few hours on his cap. x, y, r: his head."""
    path(c, ('M', x - r * .70, y - r * .98), ('C', x - r * .66, y - r * 1.44, x - r * .28, y - r * 1.60, x + r * .02, y - r * 1.58), ('C', x + r * .34, y - r * 1.56, x + r * .64, y - r * 1.40, x + r * .70, y - r * .98), ('C', x + r * .56, y - r * .90, x + r * .46, y - r * 1.06, x + r * .32, y - r * 1.02), ('C', x + r * .18, y - r * .97, x + r * .06, y - r * 1.10, x - r * .10, y - r * 1.05), ('C', x - r * .28, y - r * .98, x - r * .40, y - r * 1.12, x - r * .52, y - r * 1.02), ('C', x - r * .60, y - r * .96, x - r * .66, y - r * .94, x - r * .70, y - r * .98), 'Z'); fill_stroke(c, mt('FBFDFF', lit), r * .10, mink(lit))
