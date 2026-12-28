"""Set pieces for Night 39 (it snows in July): one front yard, seen from the street (`yard39`) and from the living room window (`out39`: car, mailbox, flamingo, and a place next to the flamingo), in five kinds of light (`TOD39`: dusk, ash, late, rain, day), with ash on everything (0 to 1); ash that falls (`ashfall39`); somebody big who is not there, except where the ash lies on him (`big39` from the front, `face39` at the window glass, `hand39`: a wrist and a ribbon, `toes39` when he is watered), a ribbon that hangs in the air (`air39`), a volcano ninety miles away, a flake under a magnifying glass, a mint green radio, a wet towel under a door, a street where everybody is at the window, a newspaper, a living room with a front door."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake
from assets_cave import soundword
from assets_sea import pill
from assets_poles import folk26, face26
from assets_river import bird28
from runstory import bow, carrier, heropack, RIB

_c39 = {}
def once39(key, w, h, fn, alpha=False):
    if key not in _c39: s, c = surface(w, h, alpha); fn(c); _c39[key] = s
    return _c39[key]
def put39(c, s, x, y, a=1.0): c.save(); c.set_source_surface(s, x, y); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint() if a > .998 else c.paint_with_alpha(a); c.restore()
ASH = rgb('B4B0B6'); ASH_L = rgb('DEDBDF'); ASH_D = rgb('77727E')
TOD39 = {
 'dusk': dict(sky=('2E2766', '8E4B8C', 'EE7F62', 'FFC98E'), hill='6E4A86', lawn=('5E9A54', '2F5E3E'), road='6A5F86', walk='C7A9B4', lit=.90, lamp=.35, house='F3D9A2'),
 'ash':  dict(sky=('16151F', '26242F', '3B3638', '574A3E'), hill='2A2831', lawn=('3E5A44', '1C2E28'), road='2C2A36', walk='5A5560', lit=.52, lamp=1.0, house='A89A86'),
 'late': dict(sky=('131219', '201E28', '312D33', '4A4038'), hill='26242C', lawn=('36503E', '192924'), road='282631', walk='524E58', lit=.48, lamp=1.0, house='9C907E'),
 'rain': dict(sky=('4E5A86', '8C86A8', 'E0A898', 'FFDCA8'), hill='7E7A9C', lawn=('6C9A66', '3F6A50'), road='5E5F7E', walk='A9A2B4', lit=.88, lamp=0.0, house='EBD3A4'),
 'day':  dict(sky=('4FA2E8', '9AD2F6', 'E2F4FC', 'FFF6DE'), hill='86B892', lawn=('86CC66', '4E9E52'), road='8D8AA4', walk='E4DCD8', lit=1.0, lamp=0.0, house='FBE2A8'),
}
def P39(tod): return TOD39[tod] if isinstance(tod, str) else tod
def ashc(P, k=1.0): return mix(mt(ASH, P['lit'] + .16), mt(ASH_L, P['lit'] + .20), k)

# ---------------- ash in the air ----------------
def _flakes(seed, n, r0, r1, S=900):
    s, c = surface(S, S, True); R = random.Random(seed)
    for _ in range(n):
        x, y, r = R.uniform(0, S), R.uniform(0, S), R.uniform(r0, r1); a = R.uniform(.45, .95); v = R.uniform(.72, 1.0); k = R.randint(5, 7); ph = R.uniform(0, 6); P = [(r * R.uniform(.65, 1.15) * math.cos(ph + i * 6.283 / k), r * R.uniform(.55, 1.0) * math.sin(ph + i * 6.283 / k)) for i in range(k)]
        for ox in (-S, 0, S):
            for oy in (-S, 0, S):
                if -20 < x + ox < S + 20 and -20 < y + oy < S + 20: poly(c, [(x + ox + p, y + oy + q) for p, q in P]); c.set_source_rgba(v, v * .985, v, a); c.fill()
    return s
def ashfall39(c, t, a=1.0, P=None, layers=(0, 1, 2), wind=0.0, box=None):
    """It comes straight down, slowly, and it does not melt."""
    if a <= .01: return
    lit = clamp((P or TOD39['ash'])['lit'] + .30); c.save(); (c.rectangle(*box), c.clip()) if box else None
    for i in layers:
        key = ('fl', i); _c39[key] = _c39.get(key) or _flakes(31 + i, (330, 150, 34)[i], (1.6, 3.2, 6.5)[i], (3.2, 6.0, 11.0)[i]); sp = (62, 112, 205)[i]; dx = (30 + 26 * i) * math.sin(t * (.33 + .12 * i) + i) + wind * t * sp; p = cairo.SurfacePattern(_c39[key]); p.set_extend(cairo.EXTEND_REPEAT); p.set_filter(cairo.FILTER_BILINEAR); m = cairo.Matrix(); m.translate(-dx % 900, -(t * sp) % 900); p.set_matrix(m); c.set_source(p); c.paint_with_alpha(a * (.85, .92, .62)[i] * lit)
    c.restore()
def cap39(c, P_, w, k, P, seed=1, ink=True, drip=0.0):
    """A cushion of ash on a line of points (from left to right). w: how thick at k = 1."""
    if k <= .02: return
    R = random.Random(seed); n = len(P_); h = w * k; T_ = []
    for i, (x, y) in enumerate(P_): u = i / max(1, n - 1); e = math.sin(math.pi * clamp(u * .90 + .05)) ** .45; T_.append((x, y - h * e * R.uniform(.82, 1.10)))
    B_ = [(x, y + h * .16) for x, y in P_]; c.new_path(); c.move_to(*B_[0]); [c.line_to(*p) for p in smooth39(T_)]; [c.line_to(*p) for p in B_[::-1]]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); lgrad(c, 0, min(y for _, y in T_), 0, max(y for _, y in B_), ((0, ashc(P, 1)), (1, ashc(P, 0)))); c.fill_preserve() if ink else c.fill()
    if ink: c.set_source_rgb(*mink(P['lit'] + .1)); c.set_line_width(max(3, w * .20)); c.stroke()
def smooth39(P_, n=5):
    if len(P_) < 3: return P_
    Q = [P_[0]] + list(P_) + [P_[-1]]; out = []
    for a, b, d, e in zip(Q, Q[1:], Q[2:], Q[3:]):
        for i in range(n): u = i / n; out.append(tuple(.5 * (2 * b[j] + (d[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * d[j] - e[j]) * u * u + (3 * b[j] - a[j] - 3 * d[j] + e[j]) * u ** 3) for j in (0, 1)))
    return out + [tuple(P_[-1])]
def rain39(c, t, a=1.0, seed=5):
    R = random.Random(seed); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(110): x, sp, L_ = R.uniform(-60, W + 60), R.uniform(1500, 2300), R.uniform(40, 90); y = (R.random() * 2100 + t * sp) % 2100 - 90; c.move_to(x, y); c.line_to(x - L_ * .10, y + L_); c.set_source_rgba(.86, .93, 1, a * R.uniform(.25, .60)); c.set_line_width(R.uniform(2.4, 4.6)); c.stroke()

# ---------------- things in the yard ----------------
def flamingo39(c, x, y, s, P, ash=0.0, t=0.0, look=0.0):
    """Plastic, pink, and not amused. x, y: where its legs go into the lawn."""
    lit = P['lit']; ink = mink(lit); q = lambda v: mt(v, lit); lw = .030; c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k in (-.05, .07): line(c, [(k, 0), (k * .8, -.46)], .034, ink); line(c, [(k, 0), (k * .8, -.46)], .014, q('9A98A8'))
    path(c, ('M', -.34, -.50), ('C', -.30, -.72, -.02, -.78, .16, -.66), ('C', .30, -.58, .28, -.42, .12, -.38), ('C', -.08, -.34, -.22, -.38, -.34, -.50), 'Z'); fill_stroke(c, q('FF7FA8'), lw, ink); path(c, ('M', -.42, -.52), ('C', -.24, -.66, -.02, -.62, .06, -.52), ('C', -.08, -.44, -.26, -.42, -.42, -.52), 'Z'); fill_stroke(c, q('F2588C'), lw * .8, ink)
    N = [(.16, -.60), (.34, -.72), (.30, -.86), (.17, -.95), (.18, -1.07)]; S = smooth39(N, 6); line(c, S, .125, ink); line(c, S, .068, q('FF7FA8')); c.new_path(); c.arc(.23, -1.10, .082, 0, 7); fill_stroke(c, q('FF7FA8'), lw, ink); path(c, ('M', .29, -1.14), ('C', .40, -1.13, .44, -1.05, .40, -.97), ('C', .36, -1.02, .32, -1.05, .28, -1.06), 'Z'); fill_stroke(c, q('F6EBDC'), lw * .8, ink); path(c, ('M', .425, -1.04), ('L', .40, -.97), ('L', .365, -1.03), 'Z'); fillc(c, ink); oval(c, .235, -1.115, .026, .026); fillc(c, ink); line(c, [(.195, -1.155), (.265, -1.145)], .018, ink); c.restore()
    cap39(c, [(x + s * u, y + s * v) for u, v in ((-.36, -.53), (-.24, -.64), (-.08, -.70), (.06, -.70), (.16, -.665))], s * .11, ash, P, 3); cap39(c, [(x + s * u, y + s * v) for u, v in ((.150, -1.13), (.19, -1.18), (.25, -1.185), (.31, -1.14))], s * .085, ash, P, 5)
def mailbox39(c, x, y, s, P, ash=0.0, num='39'):
    lit = P['lit']; ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .032; rr(c, x - s * .055, y - s * .62, s * .11, s * .64, 3); fill_stroke(c, q('8A5F46'), lw, ink); path(c, ('M', x - s * .36, y - s * .60), ('L', x - s * .36, y - s * .82), ('C', x - s * .36, y - s * 1.02, x + s * .36, y - s * 1.02, x + s * .36, y - s * .82), ('L', x + s * .36, y - s * .60), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('E2483E'), lw, ink); text(c, num, x - s * .06, y - s * .67, s * .22, q(PAPER)); line(c, [(x + s * .27, y - s * .72), (x + s * .27, y - s * 1.12), (x + s * .40, y - s * 1.12)], s * .075, ink); line(c, [(x + s * .27, y - s * .72), (x + s * .27, y - s * 1.12), (x + s * .40, y - s * 1.12)], s * .034, q(SUN))
    cap39(c, [(x + s * u, y + s * v) for u, v in ((-.37, -.83), (-.28, -.915), (-.12, -.955), (.06, -.957), (.22, -.93), (.35, -.85))], s * .17, ash, P, 7)
def car39(c, x, y, s, P, ash=0.0, face=1):
    c.save(); c.translate(x, y); c.scale(face, 1); car(c, 0, 0, s, lights=0, cover=0, shade=1 - clamp(P['lit'] + .05), antenna=False, body=TEAL); c.restore(); k = s / 1000; X = lambda u: x + face * (u - 500) * k; Y = lambda v: y + v * k
    for A, w, sd in (([(150, -470), (240, -480), (340, -482), (440, -483), (530, -478)], 74, 2), ([(706, -330), (780, -322), (860, -306), (935, -272)], 52, 4), ([(60, -300), (90, -308), (126, -318)], 30, 6)): Q = [(X(u), Y(v)) for u, v in A]; cap39(c, Q if face > 0 else Q[::-1], w * k, ash, P, sd)
def lamp39(c, x, y, h, P, on=1.0, ash=0.0, arm=-1):
    """A street lamp; what falls through its light is easy to see."""
    lit = P['lit']; ink = mink(lit); lx, ly = x + arm * h * .20, y - h * .955; line(c, [(x, y), (x, y - h * .93), (x + arm * h * .05, y - h), (lx, y - h)], h * .040, ink); line(c, [(x, y), (x, y - h * .93), (x + arm * h * .05, y - h), (lx, y - h)], h * .018, mt('8A8CA8', lit)); rr(c, lx - h * .065, y - h * 1.02, h * .13, h * .05, h * .02); fill_stroke(c, mt('8A8CA8', lit), h * .013, ink)
    if on > .02: poly(c, [(lx - h * .05, ly), (lx + h * .05, ly), (lx + h * .34, y + h * .04), (lx - h * .34, y + h * .04)]); lgrad(c, 0, ly, 0, y, ((0, 'FFD28A', .46 * on), (1, 'FFB45A', .05 * on))); c.fill(); glow(c, lx, ly + 4, h * .24, rgb('FFD28A'), .85 * on); soft(c, lx, y + h * .03, h * .36, h * .05, rgb('FFC878'), .35 * on)
    cap39(c, [(lx - h * .07, y - h * 1.02), (lx, y - h * 1.03), (lx + h * .07, y - h * 1.02)], h * .035, ash, P, 8)
def pinetree39(c, x, y, s, P, ash=0.0, seed=1):
    col = mt('2F6B4F', P['lit'] * .9); pine(c, x, y, s, col, seed)
    if ash > .05: c.save(); R = random.Random(seed); [line(c, [(x - w, yy), (x, yy - s * .035), (x + w, yy)], s * .020 * ash, ashc(P, .3), .85) for i in range(1, 7) for w, yy in [(s * (.02 + .20 * (i / 7) ** .9), y - s + s * .86 * i / 7)]]; c.restore()

# ---------------- the yard from the living room window ----------------
BIG39 = (1010, 1186)      # where he stands in that picture
def _sky39(c, P, w, h): S = P['sky']; c.rectangle(0, 0, w, h); lgrad(c, 0, 0, 0, h, [(i / 3, q) for i, q in enumerate(S)]); c.fill()
def little39(c, x, y, s, P, col, roof, on=1.0, ash=0.0, who=None, t=0.0, door='7A5A8C', num=None):
    """A house on the other side of the street."""
    lit = P['lit']; ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .018; c.set_line_join(cairo.LINE_JOIN_ROUND); c.rectangle(x - s * .5, y - s * .46, s, s * .46); fill_stroke(c, q(col), lw, ink); poly(c, [(x - s * .60, y - s * .44), (x - s * .40, y - s * .76), (x + s * .40, y - s * .76), (x + s * .60, y - s * .44)]); fill_stroke(c, q(roof), lw, ink); rr(c, x + s * .22, y - s * .86, s * .10, s * .16, 2); fill_stroke(c, q('9A5A4A'), lw, ink); rr(c, x - s * .07, y - s * .30, s * .15, s * .30, 3); fill_stroke(c, q(door), lw, ink)
    for k, wx in ((0, -.31), (1, .30)):
        X, Y, a, b = x + s * wx, y - s * .24, s * .125, s * .10; rr(c, X - a, Y - b, 2 * a, 2 * b, 4); fill_stroke(c, mix(q('5A6A9A'), rgb('FFD27A'), on), lw, ink)
        if who and who[k] is not None: c.save(); rr(c, X - a, Y - b, 2 * a, 2 * b, 4); c.clip(); who[k](c, X, Y, s); c.restore(); rr(c, X - a, Y - b, 2 * a, 2 * b, 4); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
        else: line(c, [(X, Y - b), (X, Y + b)], lw * .7, ink)
    cap39(c, [(x - s * .41, y - s * .755), (x - s * .2, y - s * .765), (x, y - s * .765), (x + s * .2, y - s * .765), (x + s * .41, y - s * .755)], s * .055, ash, P, int(x) % 9); line(c, [(x - s * .585, y - s * .46), (x - s * .42, y - s * .735)], s * .022 * ash, ashc(P, .4)) if ash > .05 else None; line(c, [(x + s * .585, y - s * .46), (x + s * .42, y - s * .735)], s * .022 * ash, ashc(P, .4)) if ash > .05 else None
def grass39(c, P, ash, x0, x1, y0, y1, seed=3, n=150):
    R = random.Random(seed); g0, g1 = [mt(q, 1.0) for q in P['lawn']]
    for i in range(n):
        v = R.random() ** 1.3; x, y = R.uniform(x0, x1), lerp(y0 + 14, y1, v); h = 9 + 34 * v
        if R.random() > ash * .82: line(c, [(x - h * .3, y - h), (x, y), (x + h * .3, y - h * .9)], 2.5 + 3.5 * v, mix(mix(g0, (1, 1, 1), .10), ashc(P, .4), ash * .75), .85)
def spot39(c, x, y, s, P, ash=0.0, a=1.0):
    """The bare place: a very large foot."""
    for k in (-1, 1):
        c.save(); c.translate(x + k * s * .15, y); c.scale(s * k, s * .34); path(c, ('M', -.05, .14), ('C', -.14, .10, -.12, -.20, -.02, -.24), ('C', .06, -.28, .20, -.26, .22, -.10), ('C', .24, .06, .20, .22, .10, .24), ('C', .04, .24, -.0, .18, -.05, .14), 'Z'); fillc(c, mt('8A6A48', P['lit']), a * (1 - .35 * ash)); [(oval(c, -.055 + .062 * i, .25 + .035 * math.sin(i * .9 + .4), .034 - .003 * i, .075 - .006 * i), fillc(c, mt('8A6A48', P['lit']), a * (1 - .35 * ash))) for i in range(5)]; c.restore()
def out39(c, t, tod='ash', ash=0.6, px=470, fall=1.0, big=None, front=None, lamp=None, bird=None, spots=1.0, rain=0.0, flam=True, back=None):
    """What he sees from his window. px: how far the camera has gone to the right (creature: 470, flamingo: 20, mailbox: -540, car: -1130). big(c), front(c): drawn in the world, him and what stands in front of him."""
    P = P39(tod); key = ('out', tod if isinstance(tod, str) else id(tod), round(ash * 10)); A = round(ash * 10) / 10
    def bg(c_):
        c_.translate(1700, 0); c_.save(); c_.translate(-1700, 0); _sky39(c_, P, 3700, 860); c_.restore(); R = random.Random(9); c_.new_path(); c_.move_to(-1720, 900); [c_.line_to(x, 770 - 60 * math.sin(x / 330 + 1) - 26 * math.sin(x / 120)) for x in range(-1720, 2010, 30)]; c_.line_to(2020, 900); c_.close_path(); fillc(c_, mix(rgb(P['hill']), ashc(P, 0), .25 * A)); [pinetree39(c_, x, 866, R.uniform(190, 330), P, A, i) for i, x in enumerate(range(-1690, 2000, 118))]; [pine(c_, 742 + 60 * i, 892, (520, 640, 560, 690, 600, 710, 580, 660, 540, 600)[i], mix(mt('2F6B4F', P['lit'] * (.62 + .10 * (i % 2))), rgb(P['sky'][2]), .10), 40 + i) for i in range(10)]
        for i, (x, s_, col, rf) in enumerate(((-1330, 420, '9FC4D8', '5A5F8A'), (-700, 400, 'E8B8A0', '7A4E5A'), (-90, 430, 'B9D6A8', '4E6A72'), (500, 400, 'E6D3A0', '6E5A86'), (1580, 430, 'C9B4DC', '5A4E72'))): little39(c_, x, 884, s_, P, col, rf, 1.0 if P['lit'] < .8 else .25, A)
        c_.rectangle(-1720, 880, 3760, 90); c_.set_source_rgb(*mix(rgb(P['road']), ashc(P, .1), .85 * A)); c_.fill(); line(c_, [(-1720, 880), (2020, 880)], 6, mink(P['lit']), .5); c_.rectangle(-1720, 966, 3760, 34); c_.set_source_rgb(*mix(rgb(P['walk']), ashc(P, .5), .8 * A)); c_.fill(); line(c_, [(-1720, 968), (2020, 968)], 5, mink(P['lit']), .45); c_.rectangle(-1720, 998, 3760, 1000); g0, g1 = P['lawn']; lgrad(c_, 0, 998, 0, 1900, ((0, mix(rgb(g0), ashc(P, .55), .86 * A)), (1, mix(rgb(g1), ashc(P, 0), .80 * A)))); c_.fill(); line(c_, [(-1720, 1000), (2020, 1000)], 5, mink(P['lit']), .5)
        poly(c_, [(-1240, 998), (-420, 998), (-300, 1990), (-1500, 1990)]); lgrad(c_, 0, 998, 0, 1900, ((0, mix(mt('B9B2C4', P['lit']), ashc(P, .6), .8 * A)), (1, mix(mt('9A93A8', P['lit']), ashc(P, .1), .8 * A)))); c_.fill(); grass39(c_, P, A, -240, 1990, 1004, 1880, 3, 330)
    c.rectangle(-300, -400, W + 600, 404); fillc(c, P['sky'][0])
    put39(c, once39(key, 3700, 2000, bg), -1700 - px, 0); c.save(); c.translate(-px, 0)
    if back: back(c)
    lamp39(c, 372, 984, 560, P, P['lamp'] if lamp is None else lamp, ash); car39(c, -800, 1130, 700, P, ash, 1); mailbox39(c, 0, 1044, 250, P, ash); bx, by = BIG39
    if spots > .02: (soft(c, bx, by - 4, 300, 56, mix(rgb(P['lawn'][1]), (0, 0, 0), .25), .85 * min(1, ash * 1.6)) if ash > .05 else None); spot39(c, bx, by, 460, P, 0, spots)
    if big: big(c)
    if bird: bird28(c, bird[0], bird[1], bird[2], t, P['lit'] + .1, bird[3] if len(bird) > 3 else 1, blink=1.0 if t % 2.3 < .1 else 0)
    if flam: flamingo39(c, 610, 1196, 330, P, ash, t)
    if front: front(c)
    c.restore(); ashfall39(c, t, fall, P); (rain39(c, t, rain) if rain > .02 else None)

# ---------------- somebody who is not there ----------------
SH39 = [(0, -1.0), (.062, -.978), (.092, -.925), (.104, -.86), (.118, -.80), (.185, -.762), (.275, -.738), (.335, -.690), (.366, -.60), (.388, -.47), (.398, -.36), (.404, -.255), (.392, -.165), (.352, -.118), (.312, -.150), (.298, -.24), (.290, -.36), (.262, -.48), (.232, -.52), (.236, -.40), (.226, -.28), (.214, -.16), (.196, -.075), (.236, -.052), (.262, -.018), (.250, 0), (.060, 0), (.052, -.050), (.050, -.16), (.024, -.262), (0, -.272)]      # the right half of him, from the top of his head to between his legs
def body39(): return SH39 + [(-x, y) for x, y in SH39[-2:0:-1]]
def fur39(P_, amp, seed=1, step_=.030):
    """The outline with tufts."""
    R = random.Random(seed); S = smooth39(P_ + P_[:1], 4); out = []; d = 0
    for a, b in zip(S, S[1:]):
        L_ = math.dist(a, b); d += L_
        if d > step_: nx, ny = (b[1] - a[1]) / max(1e-6, L_), -(b[0] - a[0]) / max(1e-6, L_); q = amp * R.uniform(.5, 1.2); out += [a, ((a[0] + b[0]) / 2 + nx * q, (a[1] + b[1]) / 2 + ny * q + q * .7)]; d = 0
    return out
def big39(c, x, y, s, t, P, k=1.0, dust=0.0, head_=None, tilt=0.0, blink=0.0, lean=0.0, arm=0.0, a=1.0, mouth=0.0):
    """Ten feet of nobody, from the front. x, y: the lawn between his feet; s: his height. k: how much ash has settled: .15 a line of shoulders, .35 the shoulders, head_ (or k > .5) the head, 1 everything. dust: how much of the fine ash hangs in his fur. arm: his left hand comes up (0 to 1)."""
    hd = clamp(k * 2.4 - 1.0) if head_ is None else head_; q = mix(ashc(P, .9), rgb('FFF3DC'), .10); dk = ashc(P, 0); c.save(); c.translate(x, y); c.scale(s, s); c.rotate(lean); br = .004 * math.sin(t * 1.5); c.translate(0, br); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if dust > .01:
        key = ('fur', 1); F = _c39.get(key) or fur39(body39(), .016); _c39[key] = F; poly(c, F); lgrad(c, 0, -1, 0, 0, ((0, mix(q, dk, .2), .34 * dust * a), (.6, dk, .20 * dust * a), (1, dk, .26 * dust * a))); c.fill(); R = random.Random(4); c.save(); poly(c, F); c.clip()
        for i in range(230): u, v = R.uniform(-.42, .42), R.uniform(-1.0, 0); L_ = R.uniform(.018, .040); line(c, [(u, v), (u + .010 * (1 if u > 0 else -1), v + L_)], .0058, mix(q, dk, R.random()), .60 * dust * a)
        c.restore(); poly(c, F); c.set_source_rgba(*q, .30 * dust * a); c.set_line_width(.008); c.stroke()
    def ledge(P_, w, kk, seed):      # ash on something one cannot see
        if kk <= .02: return
        R = random.Random(seed); S = smooth39(P_, 5); n = len(S); h = w * min(1, kk); top = [(px, py - h * math.sin(math.pi * clamp(.06 + .88 * i / (n - 1))) ** .5 * R.uniform(.80, 1.12)) for i, (px, py) in enumerate(S)]; g = clamp(kk * 1.6); i0, i1 = int(n * .5 * (1 - g)), n - int(n * .5 * (1 - g)); S, top = S[i0:i1], top[i0:i1]
        if len(S) < 3: return
        c.new_path(); c.move_to(*S[0]); [c.line_to(*p) for p in top]; [c.line_to(px, py + h * .22) for px, py in S[::-1]]; c.close_path(); c.set_source_rgba(*dk, a); c.set_line_width(.012); c.stroke_preserve(); c.set_source_rgba(*q, a); c.fill()
        for j in range(3): v = (t * .5 + j * .37 + seed * .13) % 1; m = S[int((n and len(S) - 1) * ((seed * .31 + j * .41) % 1))]; oval(c, m[0] + .006 * math.sin(v * 9), m[1] + .02 + .20 * v * v, .0048, .0048); fillc(c, q, .8 * a * (1 - v))
    for m in (-1, 1): L_ = [(m * .110, -.800), (m * .185, -.766), (m * .262, -.744), (m * .328, -.700), (m * .356, -.640)]; ledge(L_ if m > 0 else L_[::-1], .046, k * 1.6, 3 + m)
    if k > .45:
        w = clamp((k - .45) / .4)
        for m in (-1, 1):
            if not (m > 0 and arm > .02): L_ = [(m * .300, -.150), (m * .350, -.172), (m * .398, -.158)]; ledge(L_ if m > 0 else L_[::-1], .024, w, 7 + m)
            L_ = [(m * .066, -.044), (m * .12, -.062), (m * .19, -.058), (m * .250, -.026)]; ledge(L_ if m > 0 else L_[::-1], .030, w, 9 + m)
        for i, (px, py, L_) in enumerate(((-.13, -.62, .05), (.07, -.60, .06), (-.03, -.53, .05), (.15, -.50, .04), (-.12, -.44, .05), (.05, -.38, .06), (-.33, -.52, .03), (.35, -.44, .03), (-.13, -.22, .04), (.14, -.20, .04))): ledge([(px - L_ * .5, py), (px, py + .010), (px + L_ * .5, py - .002)], .013, w, 20 + i)
    if arm > .02:      # his hand, on its way up
        S0, H0 = (.330, -.690), (lerp(.36, .165, ease(arm)), lerp(-.16, -.560, ease(arm))); e = joint(*S0, *H0, .30, .30, 1); (line(c, [S0, e, H0], .085, dk, .22 * a * dust), line(c, [S0, e, H0], .060, q, .16 * a * dust)) if dust > .01 else None; ledge([(H0[0] - .055, H0[1] + .010), (H0[0] - .02, H0[1] - .024), (H0[0] + .02, H0[1] - .026), (H0[0] + .06, H0[1] + .004)], .020, 1, 31); ledge([(lerp(H0[0], e[0], .3), lerp(H0[1], e[1], .3) - .030), (lerp(H0[0], e[0], .6), lerp(H0[1], e[1], .6) - .032), (e[0], e[1] - .034)], .016, 1, 33)
        hand = H0
    else: hand = (.352, -.16)
    c.save(); c.translate(0, -.86); c.rotate(tilt); c.translate(0, .86)
    if hd > .02:
        ledge([(-.092, -.905), (-.070, -.965), (0, -.998), (.070, -.965), (.092, -.905)], .040, hd, 12)
        if hd > .6:
            w = clamp((hd - .6) / .4); ledge([(-.066, -.872), (-.034, -.886), (-.006, -.876)], .013, w, 14); ledge([(.006, -.876), (.034, -.886), (.066, -.872)], .013, w, 15); ledge([(-.018, -.838), (0, -.848), (.018, -.838)], .010, w, 16); ledge([(-.040, -.800 + .012 * mouth), (0, -.794 + .020 * mouth), (.040, -.800 + .012 * mouth)], .011, w, 17)
            for m in (-1, 1):      # his eyelids
                yy = -.862 + .010 * blink; ledge([(m * .034 - .018, yy + .004), (m * .034, yy - .003), (m * .034 + .018, yy + .004)], .0075, w, 18)
                if blink < .5: oval(c, m * .034, -.852, .0115, .0085); fillc(c, mix(dk, (0, 0, 0), .72), .85 * w * a)
    c.restore(); c.restore(); co, si = math.cos(lean), math.sin(lean); return lambda u, v: (x + s * (u * co - v * si), y + s * (u * si + v * co) + s * br * co), hand
def air39(c, x, y, s, t, rot=0.0, wind=.35, lit=1.0, ring=True):
    """The ribbon around a wrist that one cannot see. x, y: the wrist; s: how wide the bow is."""
    c.save(); c.translate(x, y); c.rotate(rot); ink = mink(lit); q = mt(RIB, lit)
    if ring:
        for back in (1, 0): c.save(); c.scale(1, .36); c.new_path(); c.arc(0, 0, s * .60, math.pi if back else 0, 2 * math.pi if back else math.pi); c.restore(); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_source_rgb(*ink); c.set_line_width(s * .26); c.stroke_preserve(); c.set_source_rgb(*mix(q, ink, .30 if back else 0)); c.set_line_width(s * .15); c.stroke()
    bow(c, 0, s * .20, s, t, wind, lit, ink); c.restore()
def face39(c, t, x, y, s, P, k=1.0, blink=0.0, look=0.0, fog=0.0):
    """His face, right at the glass: only what the ash lies on. s: from ear to ear."""
    q = mix(ashc(P, .95), rgb('FFF3DC'), .08); dk = ashc(P, 0); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); R = random.Random(5); F = [(-.60, .95), (-.62, .50), (-.56, .10), (-.50, -.30), (-.34, -.66), (0, -.82), (.34, -.66), (.50, -.30), (.56, .10), (.62, .50), (.60, .95)]; key = ('ff', 1); G = _c39.get(key) or fur39(F, .045, 3, .06); _c39[key] = G; poly(c, G); lgrad(c, 0, -.8, 0, .95, ((0, q, .40 * k), (.5, dk, .30 * k), (1, dk, .10 * k))); c.fill(); c.save(); poly(c, G); c.clip()
    for i in range(190): u, v = R.uniform(-.62, .62), R.uniform(-.8, .95); L_ = R.uniform(.05, .12); line(c, [(u, v), (u * 1.05, v + L_)], .014, mix(q, dk, R.random()), .55 * k)
    c.restore(); poly(c, G, False); c.set_source_rgba(*q, .40 * k); c.set_line_width(.016); c.stroke()
    def ledge(P_, w, seed): Rr = random.Random(seed); S = smooth39(P_, 6); n = len(S); top = [(px, py - w * math.sin(math.pi * clamp(.05 + .9 * i / (n - 1))) ** .5 * Rr.uniform(.75, 1.15)) for i, (px, py) in enumerate(S)]; c.new_path(); c.move_to(*S[0]); [c.line_to(*p) for p in top]; [c.line_to(px, py + w * .25) for px, py in S[::-1]]; c.close_path(); c.set_source_rgba(*dk, k); c.set_line_width(.030); c.stroke_preserve(); c.set_source_rgba(*q, k); c.fill()
    ledge([(-.36, -.64), (-.18, -.76), (0, -.82), (.18, -.76), (.36, -.64)], .13, 1); ledge([(-.42, -.26), (-.24, -.36), (-.05, -.28)], .075, 2); ledge([(.05, -.28), (.24, -.36), (.42, -.26)], .075, 3)
    for m in (-1, 1):
        yy = lerp(-.12, -.015, blink)
        if blink < .6: oval(c, m * .235 + .02 * look, -.055, .118, .092); fillc(c, mix(dk, (0, 0, 0), .80), .92 * k); oval(c, m * .235 + .055 * look + .02, -.075, .024, .024); fillc(c, (1, 1, 1), .55 * k)
        ledge([(m * .235 - .13, yy + .03), (m * .235, yy - .03), (m * .235 + .13, yy + .03)], .045, 5 + m)
    ledge([(-.11, .21), (-.05, .13), (.05, .13), (.11, .21)], .055, 8); ledge([(-.20, .46), (-.07, .43), (.07, .43), (.20, .46)], .050, 9); [ledge([(px - .06, py), (px, py + .02), (px + .06, py)], .035, 10 + i) for i, (px, py) in enumerate(((-.42, .22), (.43, .20), (-.36, .60), (.35, .62), (0, .70), (-.18, .82), (.20, .84)))]
    for i in range(7): v = (t * .7 + i * .29) % 1; oval(c, -.36 + .12 * i, lerp(-.24, .9, v * v), .012, .012); fillc(c, q, .8 * k * (1 - v))
    c.restore()
    if fog > .02: soft(c, x + s * .02, y + s * .40, s * .52 * fog, s * .34 * fog, (.90, .94, 1), .62 * fog); soft(c, x - s * .10, y + s * .34, s * .30 * fog, s * .22 * fog, (1, 1, 1), .45 * fog)
def toes39(c, x, y, s, wet, wig, t):
    """Two very large feet from the front, as far as the water has found them. x, y: between them, on the ground. wet: 0 to 2, the left one first."""
    for k in (-1, 1):
        w = clamp(wet if k < 0 else wet - 1)
        if w <= .02: continue
        c.save(); c.translate(x + k * s * .72, y); c.scale(s * k, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); col = rgb('E4F8FF'); B_ = (('M', -.34, -1.30), ('C', -.36, -.90, -.60, -.60, -.62, -.24), ('L', .60, -.24), ('C', .56, -.60, .34, -.90, .34, -1.30)); path(c, *B_); lgrad(c, 0, -1.3, 0, 0, ((0, (.62, .87, 1), .10 * w), (.6, (.62, .87, 1), .42 * w), (1, (.62, .87, 1), .55 * w))); c.fill(); path(c, *B_[:3]); lgrad(c, 0, -1.3, 0, 0, ((0, (.9, .97, 1), .15 * w), (.5, (.9, .97, 1), .95 * w))); c.set_line_width(.055); c.stroke(); path(c, ('M', .60, -.24), *B_[3:]); lgrad(c, 0, -1.3, 0, 0, ((0, (.9, .97, 1), .15 * w), (.5, (.9, .97, 1), .95 * w))); c.stroke()
        for i in (4, 3, 2, 1, 0): px = -.46 + .245 * i + (.03 if i else -.03); r = (.235, .165, .150, .135, .120)[i]; yy = -.13 - .012 * i - .13 * max(0, math.sin(wig * 8 + i * 1.1)) * (wig > 0); oval(c, px, yy, r, r * 1.06); c.set_source_rgba(.62, .87, 1, .60 * w); c.fill_preserve(); c.set_source_rgba(*col, .98 * w); c.set_line_width(.050); c.stroke(); path(c, ('M', px - r * .45, yy - r * .25), ('C', px - r * .3, yy - r * .72, px + r * .3, yy - r * .72, px + r * .45, yy - r * .25)); c.set_source_rgba(*col, .8 * w); c.set_line_width(.030); c.stroke()
        for i in range(5): v = (t * .9 + i * .23) % 1; px = -.45 + .23 * i; oval(c, px, lerp(-1.0, -.3, v), .022, .045); fillc(c, (1, 1, 1), .9 * w * math.sin(math.pi * v))
        c.restore()

# ---------------- the house, from the street ----------------
def home39(c, x, y, s, t, P, ash=0.0, glow_=0.0, door=0.0, inwin=None, indoor=None, num='39'):
    """His house. x, y: the lawn at the foot of the porch steps; s: 1 is 940 wide. door: 0 shut, 1 open. inwin(c): what one sees in the big window (0, 0 is its middle); indoor(c): in the doorway (0, 0: the middle of the sill)."""
    lit = P['lit']; ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rrect_(c, -470, -120, 940, 122, 6, q('A08E90'), 10, ink); c.rectangle(-440, -470, 880, 360); fill_stroke(c, q(P['house']), 11, ink); [line(c, [(-434, -455 + 30 * i), (434, -455 + 30 * i)], 3.5, ink, .22) for i in range(12)]
    rr(c, 236, -690, 92, 150, 6); fill_stroke(c, q('A85A48'), 10, ink); poly(c, [(-520, -455), (-330, -650), (330, -650), (520, -455)]); fill_stroke(c, q('6A4E7A'), 12, ink); [line(c, [(-500 + 24 * i + 30 * j, -472 - 44 * i), (-470 + 24 * i + 30 * j, -472 - 44 * i)], 4, ink, .30) for i in range(4) for j in range(0, 31 - 2 * i, 2)]
    X, Y, a, b = -190, -286, 190, 118; rr(c, X - a - 16, Y - b - 16, 2 * a + 32, 2 * b + 32, 8); fill_stroke(c, q('FFF6E9'), 10, ink); c.rectangle(X - a, Y - b, 2 * a, 2 * b); fillc(c, mix(q('4A5A8E'), rgb('FFD27A'), glow_)); c.save(); c.rectangle(X - a, Y - b, 2 * a, 2 * b); c.clip(); (c.save(), c.translate(X, Y), inwin(c), c.restore()) if inwin else None; [(path(c, ('M', X + k * a, Y - b), ('L', X + k * a * .62, Y - b), ('C', X + k * a * .72, Y, X + k * a * .74, Y + b * .4, X + k * a * .86, Y + b), ('L', X + k * a, Y + b), 'Z'), fill_stroke(c, q('E8674F'), 7, ink)) for k in (-1, 1)]; poly(c, [(X - a, Y - b), (X - a * .4, Y - b), (X - a, Y + b * .7)]); fillc(c, (1, 1, 1), .10); c.restore(); c.rectangle(X - a, Y - b, 2 * a, 2 * b); c.set_source_rgb(*ink); c.set_line_width(9); c.stroke(); rrect_(c, X - a - 30, Y + b + 10, 2 * a + 60, 24, 5, q('FFF6E9'), 8, ink)
    rr(c, 128, -440, 176, 330, 6); fill_stroke(c, q('FFF6E9'), 9, ink); c.rectangle(144, -424, 144, 314); fillc(c, mix(mt('2A2440', lit), rgb('FFC766'), .8 * glow_)); (c.save(), c.rectangle(144, -424, 144, 314), c.clip(), c.translate(216, -110), indoor(c), c.restore()) if indoor else None; dw = 144 * math.cos(door * 1.35); sk = 20 * math.sin(door * 1.35); D = [(288, -424), (288 - dw, -424 - sk), (288 - dw, -110 + sk), (288, -110)]; poly(c, D); fill_stroke(c, q('2F9E94') if door < .9 else q('278A82'), 9, ink); m = lambda u, v: (288 - dw * u, lerp(-424 - sk * u, -110 + sk * u, v)); poly(c, [m(.24, .10), m(.76, .10), m(.76, .36), m(.24, .36)]); fill_stroke(c, mix(q('4A5A8E'), rgb('FFD27A'), glow_), 7, ink); poly(c, [m(.22, .52), m(.78, .52), m(.78, .90), m(.22, .90)]); c.set_source_rgb(*mix(q('2F9E94'), ink, .35)); c.set_line_width(6); c.stroke(); kx, ky = m(.90, .55); oval(c, kx, ky, 10, 10); fill_stroke(c, q(SUN), 5, ink); text(c, num, 346, -330, 54, q(PAPER), stroke=6, stroke_col=ink); rr(c, 330, -300, 34, 52, 8); fill_stroke(c, mix(q('8A8CA8'), rgb('FFE3A0'), glow_), 6, ink)
    [rrect_(c, 116 - 16 * i, -112 + 38 * i, 200 + 32 * i, 40, 4, q(('C9B9AE', 'BBAAA2', 'AE9C98')[i]), 8, ink) for i in range(3)]; c.restore(); S = lambda P_: [(x + s * u, y + s * v) for u, v in P_]
    cap39(c, S([(-330, -648), (-200, -652), (0, -653), (200, -652), (330, -648)]), 40 * s, ash, P, 2); [line(c, S([(-508, -470), (-342, -640)]), 30 * s * ash, ashc(P, .4)), line(c, S([(508, -470), (342, -640)]), 30 * s * ash, ashc(P, .4))] if ash > .05 else None; cap39(c, S([(-470, -122), (-300, -124), (-100, -124), (90, -122)]), 26 * s, ash, P, 4); cap39(c, S([(-408, -160), (-300, -162), (-100, -162), (26, -160)]), 18 * s, ash, P, 5); cap39(c, S([(226, -692), (282, -694), (338, -692)]), 24 * s, ash, P, 6); cap39(c, S([(86, -36), (216, -38), (346, -36)]), 14 * s, ash, P, 7)
YARD39 = (410, 1206)      # where somebody would stand in this picture, seen from behind
def yard39(c, t, tod='dusk', ash=0.0, fall=1.0, him=None, big=None, bird=True, rain=0.0, glow_=None, door=0.0, inwin=None, indoor=None, front=None, birdat=None, wet=0.0, caron=True):
    """The first picture and the last one: a lawn, a flamingo, a mailbox, and nobody. bird: it sits on something."""
    P = P39(tod); A = round(ash * 10) / 10; key = ('yard', tod if isinstance(tod, str) else id(tod), A); hy = 930
    def bg(c_):
        c_.translate(210, 0); c_.save(); c_.translate(-210, 0); _sky39(c_, P, 1500, 900); c_.restore(); R = random.Random(19); [pinetree39(c_, x, 940, R.uniform(330, 620) if not 230 < x < 640 else 300, P, A, 60 + i) for i, x in enumerate(range(-190, 1290, 96))]; little39(c_, -190, 950, 420, P, 'B9D6A8', '4E6A72', .3 if P['lit'] > .8 else 1, A); little39(c_, 1270, 950, 420, P, 'E8B8A0', '7A4E5A', .3 if P['lit'] > .8 else 1, A); c_.rectangle(-210, hy, 1500, 1200); g0, g1 = P['lawn']; lgrad(c_, 0, hy, 0, 1780, ((0, mix(rgb(g0), ashc(P, .55), .86 * A)), (1, mix(rgb(g1), ashc(P, 0), .80 * A)))); c_.fill(); line(c_, [(-210, hy), (1290, hy)], 5, mink(P['lit']), .5)
        poly(c_, [(800, hy), (1290, hy), (1290, 1900), (1010, 1900)]); lgrad(c_, 0, hy, 0, 1800, ((0, mix(mt('B9B2C4', P['lit']), ashc(P, .6), .8 * A)), (1, mix(mt('9A93A8', P['lit']), ashc(P, .1), .8 * A)))); c_.fill(); poly(c_, [(640, 1000), (760, 1000), (800, 1760), (520, 1760)]); fillc(c_, mix(mt('D9CDB8', P['lit']), ashc(P, .5), .8 * A)); grass39(c_, P, A, -200, 560, hy + 8, 1700, 5, 190); c_.rectangle(-210, 1700, 1500, 60); fillc(c_, mix(rgb(P['walk']), ashc(P, .5), .8 * A)); line(c_, [(-210, 1700), (1290, 1700)], 6, mink(P['lit']), .5); c_.rectangle(-210, 1760, 1500, 700); fillc(c_, mix(rgb(P['road']), ashc(P, .1), .85 * A)); line(c_, [(-210, 1760), (1290, 1760)], 6, mink(P['lit']), .5)
    put39(c, once39(key, 1500, 2300, bg), -210, 0); (car39(c, 1010, 1030, 420, P, ash, -1) if caron else None); home39(c, 470, 1010, .84, t, P, ash, (.0 if P['lit'] > .95 else .55 if P['lit'] > .8 else 1.0) if glow_ is None else glow_, door, inwin, indoor); bx, by = YARD39; spot39(c, bx, by, 440, P, ash * .4)
    if big: big(c)
    if bird: q = birdat or (bx + 6, by - 800); bird28(c, q[0], q[1], 74, t, P['lit'] + .08, 1, blink=1.0 if t % 2.3 < .1 else 0, look=math.sin(t * 1.3))
    flamingo39(c, 92, 1250, 330, P, ash, t); mailbox39(c, 902, 1690, 300, P, ash)
    if him: him(c)
    if front: front(c)
    ashfall39(c, t, fall, P); (rain39(c, t, rain) if rain > .02 else None)

# ---------------- what it is, and where it comes from ----------------
def shards39(c, t, R_=400, seed=3):
    """What the lens shows: rock and glass, with edges."""
    c.rectangle(-R_ * 1.1, -R_ * 1.1, 2.2 * R_, 2.2 * R_); lgrad(c, 0, -R_, 0, R_, ((0, 'E9EEF6'), (1, 'B9C3D8'))); c.fill(); R = random.Random(seed)
    for i in range(17):
        a, d = R.uniform(0, 6.28), R_ * math.sqrt(R.random()) * .92; x, y = d * math.cos(a) + 5 * math.sin(t * 1.2 + i), d * math.sin(a); r = R.uniform(.13, .27) * R_; k = R.randint(4, 7); ph = R.uniform(0, 6) + .05 * math.sin(t + i); P_ = [(x + r * R.uniform(.55, 1.15) * math.cos(ph + j * 6.283 / k), y + r * R.uniform(.55, 1.15) * math.sin(ph + j * 6.283 / k)) for j in range(k)]; gl = i % 2; poly(c, P_); c.set_line_join(cairo.LINE_JOIN_MITER)
        if gl: c.set_source_rgba(*rgb(('A9E0D0', '8FC8E6', 'C9E9C0')[i % 3]), .82)
        else: c.set_source_rgb(*rgb(('6E6472', '8A7A74', '57525F')[i % 3]))
        c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(R_ * .022); c.stroke(); m = P_[0]; line(c, [(x, y), m], R_ * .012, INK if not gl else (1, 1, 1), .6); line(c, [(x, y), P_[k // 2]], R_ * .012, INK if not gl else (1, 1, 1), .6)
        if gl: poly(c, [P_[0], P_[1], (x, y)]); fillc(c, (1, 1, 1), .45)
def star39(c, x, y, r, a=1.0): poly(c, [(x + (r if i % 2 == 0 else r * .20) * math.cos(i * math.pi / 4), y + (r if i % 2 == 0 else r * .20) * math.sin(i * math.pi / 4)) for i in range(8)]); fillc(c, (1, 1, 1), a)
def lens39(c, x, y, R_, t, k=1.0, rot=.7):
    """A magnifying glass."""
    c.save(); c.translate(x, y); c.scale(max(.02, k), max(.02, k)); c.save(); c.rotate(rot); line(c, [(R_ * 1.02, 0), (R_ * 2.3, 0)], R_ * .30, INK); line(c, [(R_ * 1.10, 0), (R_ * 2.3, 0)], R_ * .18, rgb('B5653A')); c.restore(); c.save(); c.new_path(); c.arc(0, 0, R_, 0, 7); c.clip(); shards39(c, t, R_); [star39(c, R_ * a, R_ * b, R_ * .12 * abs(math.sin(t * 2.6 + i * 1.9)), .95) for i, (a, b) in enumerate(((-.4, -.45), (.45, -.2), (.1, .5), (-.55, .3)))]; c.restore(); c.new_path(); c.arc(0, 0, R_, 0, 7); c.set_source_rgb(*INK); c.set_line_width(R_ * .20); c.stroke_preserve(); c.set_source_rgb(*rgb('E9B84A')); c.set_line_width(R_ * .10); c.stroke(); c.new_path(); c.arc(0, 0, R_ * .82, math.pi * 1.05, math.pi * 1.35); c.set_source_rgba(1, 1, 1, .75); c.set_line_width(R_ * .06); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
def mitt39(c, x, y, s, flake=1.0, t=0.0):
    """His open mitten, from above, with something on it."""
    c.save(); c.translate(x, y); c.scale(s, s); line(c, [(.10, .60), (.75, 2.6)], .86, INK); line(c, [(.10, .60), (.75, 2.6)], .66, TEAL); oval(c, -.52, .05, .22, .36, .5); fill_stroke(c, EMBER, .085); path(c, ('M', -.42, .40), ('C', -.62, -.10, -.50, -.72, 0, -.76), ('C', .50, -.72, .62, -.10, .46, .40), ('C', .30, .62, -.26, .62, -.42, .40), 'Z'); fill_stroke(c, EMBER, .085); path(c, ('M', -.26, .24), ('C', -.38, -.10, -.30, -.52, 0, -.54), ('C', .30, -.52, .38, -.10, .28, .24)); c.set_source_rgba(*mix(EMBER, INK, .30), .7); c.set_line_width(.045); c.stroke(); c.save(); c.translate(.06, .56); c.rotate(-.30); rr(c, -.48, -.09, .96, .26, .10); fill_stroke(c, PAPER, .08); c.restore()
    if flake > .02: poly(c, [(.10 * flake * math.cos(i * 1.05 + .3) * (1.2 if i % 2 else .8), -.16 + .09 * flake * math.sin(i * 1.05 + .3) * (1.2 if i % 2 else .8)) for i in range(6)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, ASH_L, .035)
    c.restore()
def volcano39(c, t, k, lab=0.0):
    """Ninety miles in one picture. k: how far the cloud has come."""
    P = dict(sky=('17152A', '4A2E58', 'B8564E', 'F2A25E')); _sky39(c, P, W, 1230); R = random.Random(8); [(oval(c, R.uniform(0, W), R.uniform(0, 380), 1.8, 1.8), fillc(c, (1, 1, 1), .6)) for _ in range(40)]
    X, Y = 250, 720; glow(c, X, Y, 330, rgb('FF7A3C'), .75)
    for i in range(46):      # the cloud leans with the wind
        u = i / 45
        if u > k: break
        x = X + 26 * math.sin(i) + 800 * max(0, u - .10) ** 1.1; y = Y - 40 - 300 * min(1, u / .30) ** .8 + 46 * math.sin(i * 1.7) + 30 * u; r = 52 + 118 * min(1, u / .35) - 46 * max(0, u - .55); w = 8 * math.sin(t * 1.4 + i); oval(c, x + w, y, r, r * .80); fillc(c, mix(rgb('4A4454'), rgb('8E8896'), (i * 37 % 10) / 10 * .8)); oval(c, x + w - r * .22, y - r * .24, r * .55, r * .38); fillc(c, mix(rgb('8E8896'), rgb('E8A47A'), .30 * (1 - u)), .55)
    if (t * 1.3) % 1 < .16 and k > .3: line(c, [(X + 40, 470), (X + 84, 520), (X + 52, 560), (X + 108, 640)], 9, (1, .97, .85))
    path(c, ('M', -120, 1130), ('C', 40, 1060, 130, 860, 190, 730), ('L', 226, 744), ('L', 262, 728), ('L', 312, 738), ('C', 380, 880, 470, 1060, 620, 1130), 'Z'); lgrad(c, 0, 720, 0, 1130, ((0, '6E4A5A'), (1, '33263E'))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); [line(c, S_, w_, rgb(q)) for w_, q in ((20, 'E2483E'), (9, 'FFC23D')) for S_ in ([(240, 742), (232, 800), (262, 850), (250, 910)], [(280, 742), (300, 790), (288, 830)])]
    for i, (y, col) in enumerate(((1060, '3C3050'), (1130, '2A2540'))): c.new_path(); c.move_to(-60, 2000); [c.line_to(x, y + 26 * math.sin(x / 120 + i * 2) + (40 - .03 * x)) for x in range(-60, W + 80, 30)]; c.line_to(W + 80, 2000); c.close_path(); fillc(c, col)
    P2 = dict(TOD39['ash'], lit=.62); [little39(c, x, y, s_, P2, col, rf, 1, .7 * clamp(k * 3 - 2)) for x, y, s_, col, rf in ((800, 1130, 110, 'B9D6A8', '4E6A72'), (1000, 1136, 110, 'E8B8A0', '7A4E5A'), (905, 1146, 140, 'F3D9A2', '6A4E7A'))]; [ (oval(c, 720 + 330 * R.random(), 640 + 440 * ((R.random() + t * .16) % 1), 4, 4), fillc(c, ASH_L, .85)) for _ in range(int(70 * clamp(k * 3 - 2)))]
    if lab > .02: a = ease(lab); y = 1212; x1 = lerp(250, 905, a); line(c, [(250, y), (x1, y)], 20, INK); line(c, [(250, y), (x1, y)], 9, SUN); [line(c, [(q, y - 20), (q, y + 20)], 9, SUN) for q in ((250, x1) if a > .98 else (250,))]

# ---------------- what the radio says ----------------
def radio39(c, x, y, s, t, lit=1.0, on=1.0, ash=0.0, P=None):
    """Mint green, and louder than it looks. x, y: the middle of its foot."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .035; j = 1 + .012 * math.sin(t * 31) * on; c.save(); c.translate(x, y); c.scale(j, 2 - j); path(c, ('M', -s * .34, -s * .72), ('C', -s * .34, -s * .98, s * .34, -s * .98, s * .34, -s * .72)); c.set_source_rgb(*ink); c.set_line_width(s * .11); c.stroke_preserve(); c.set_source_rgb(*q('C9CFE4')); c.set_line_width(s * .05); c.stroke(); line(c, [(s * .42, -s * .70), (s * .78, -s * 1.42)], s * .05, ink); line(c, [(s * .42, -s * .70), (s * .78, -s * 1.42)], s * .018, q('E9EDF7')); rr(c, -s * .62, -s * .74, s * 1.24, s * .74, s * .16); fill_stroke(c, q('6FD8BC'), lw, ink); c.new_path(); c.arc(-s * .26, -s * .37, s * .25, 0, 7); fill_stroke(c, q('F6EBDC'), lw * .8, ink); [line(c, [(-s * .26 - w_, -s * .37 + dy), (-s * .26 + w_, -s * .37 + dy)], s * .028, ink, .75) for dy, w_ in ((-s * .13, s * .13), (-s * .045, s * .19), (s * .045, s * .19), (s * .13, s * .13))]; rr(c, s * .10, -s * .62, s * .42, s * .22, s * .04); fill_stroke(c, q('FFE7A6'), lw * .7, ink); line(c, [(s * .34, -s * .60), (s * .34, -s * .42)], s * .025, q('E2483E')); [(c.new_path(), c.arc(s * a, -s * .18, s * .075, 0, 7), fill_stroke(c, q(PAPER), lw * .7, ink)) for a in (.20, .42)]; c.restore()
    for i in range(3):
        v = (t * 1.25 + i / 3) % 1
        for k in (-1, 1): c.new_path(); c.arc(x - s * .1, y - s * .5, s * (.80 + .75 * v), -.42 + (math.pi if k < 0 else 0), .42 + (math.pi if k < 0 else 0)); c.set_source_rgba(*SUN, .85 * on * (1 - v)); c.set_line_width(s * .05); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def sill39(c, t, tod, ash, shut, him=None, front=None):
    """The window from the inside, open or shut, with the lawn behind it. shut: 0 to 1."""
    P = P39(tod); c.save(); rr(c, 90, 400, 900, 640, 8); c.clip(); c.save(); c.translate(540, 800); c.scale(.74, .74); c.translate(-540, -800); out39(c, t, tod, ash, 470, .9); c.restore(); y = lerp(420, 1020, shut); c.rectangle(90, 400, 900, y - 400); c.set_source_rgba(.75, .86, 1, .16); c.fill(); poly(c, [(150, 400), (420, 400), (200, y), (90, y), (90, 560)]); fillc(c, (1, 1, 1), .10); c.restore()
    c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(-200, -200, W + 400, H + 400); c.rectangle(90, 400, 900, 640); lgrad(c, 0, 300, 0, 1500, ((0, 'E9C58E'), (1, 'B98A6A'))); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.restore(); [line(c, [(x, 1130), (x, 2000)], 5, INK, .18) for x in range(40, W, 110)]; [(oval(c, x + (40 if (j % 2) else 0), y_, 9, 9), fillc(c, 'F6E3B8', .7)) for j, y_ in enumerate(range(120, 400, 70)) for x in range(20, W, 84)]
    for w_, col in ((54, INK), (32, rgb('FFF6E9'))): c.rectangle(90, 400, 900, 640); c.set_source_rgb(*col); c.set_line_width(w_); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    for w_, col in ((34, INK), (18, rgb('FFF6E9'))): line(c, [(104, y), (976, y)], w_, col)
    fl = (1 - shut); [(path(c, ('M', 540 + k * 520, 360), ('L', 540 + k * 300, 360), ('C', 540 + k * (330 - 60 * fl * math.sin(t * 2.6)), 640, 540 + k * (300 - 110 * fl * math.sin(t * 2.6 - 1)), 860, 540 + k * (372 - 90 * fl * math.sin(t * 2.6 - 1.7)), 1080), ('L', 540 + k * 520, 1080), 'Z'), fill_stroke(c, rgb('E8674F'), 11), [line(c, [(540 + k * (505 - 45 * i), 372), (540 + k * (505 - 40 * i), 1064)], 6, mix(rgb('E8674F'), INK, .3), .6) for i in range(1, 4)]) for k in (-1, 1)]; line(c, [(0, 352), (W, 352)], 34, INK); line(c, [(0, 352), (W, 352)], 18, rgb('B5653A')); rrect_(c, 20, 1040, 1040, 74, 8, rgb('FFF6E9'), 12)
    if him: him(c)
    if front: front(c)
def towel39(c, x, y, w, k=1.0, t=0.0, lift=0.0):
    """A wet towel, rolled up. x, y: its middle on the floor."""
    if k <= .02: return
    h = 92 * k; y -= lift; rr(c, x - w / 2, y - h, w, h, h * .5); fill_stroke(c, rgb('5FA8E8'), 13); c.save(); rr(c, x - w / 2, y - h, w, h, h * .5); c.clip(); [line(c, [(x - w / 2 + 70 * i, y - h), (x - w / 2 + 70 * i - 26, y)], 15, (1, 1, 1), .85) for i in range(1, int(w / 70) + 2)]; c.rectangle(x - w, y - h * .32, 2 * w, h); c.set_source_rgba(*INK, .16); c.fill(); c.restore(); rr(c, x - w / 2, y - h, w, h, h * .5); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke(); [(lambda v: (path(c, ('M', x + dx, y + 10 + 60 * v), ('C', x + dx + 11, y + 26 + 60 * v, x + dx - 11, y + 26 + 60 * v, x + dx, y + 10 + 60 * v), 'Z'), fillc(c, 'BDEBFF', 1 - v)))((t * 1.1 + i * .3) % 1) for i, dx in enumerate((-w * .33, w * .1, w * .38))]
def room39(c, t, light=0.0, door=0.0, towel=1.0, tx=0.0, lift=0.0, prints=0.0, ash=1.0, him=None, hand=None):
    """The living room, toward the front door. light: how much morning there is. door: 0 shut, 1 open. prints: big gray feet on the carpet."""
    k = light; wl = mix(rgb('5A4A6E'), rgb('F2CF9A'), k); c.rectangle(-200, -200, W + 400, H + 400); c.set_source_rgb(*wl); c.fill(); [(oval(c, x + (42 if j % 2 else 0), y, 9, 9), fillc(c, mix(wl, (1, 1, 1), .25))) for j, y in enumerate(range(80, 1130, 74)) for x in range(-20, W + 60, 84)]; c.rectangle(-200, 1180, W + 400, 1200); fillc(c, mix(rgb('3E2E4A'), rgb('B5764E'), k)); [line(c, [(540 + (x - 540) * .9, 1180), (540 + (x - 540) * 2.2, 2100)], 5, INK, .25) for x in range(-300, 1500, 120)]; rr(c, -200, 1150, W + 400, 34, 4); fill_stroke(c, mix(rgb('8A7A94'), rgb('FFF6E9'), k), 10)
    X0, X1, Y0, Y1 = 330, 750, 400, 1172; rr(c, X0 - 40, Y0 - 40, X1 - X0 + 80, Y1 - Y0 + 40, 6); fill_stroke(c, mix(rgb('8A7A94'), rgb('FFF6E9'), k), 13); c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); lgrad(c, 0, Y0, 0, Y1, ((0, mix(rgb('2A2836'), rgb('BFE6FB'), k)), (1, mix(rgb('4A4854'), rgb('8CCB7E'), k)))); c.fill(); a = door * 1.25; dw = (X1 - X0) * math.cos(a); sk = 60 * math.sin(a); D = [(X1, Y0), (X1 - dw, Y0 - sk * .3), (X1 - dw, Y1 + sk), (X1, Y1)]; poly(c, D); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(rgb('24645E'), rgb('2F9E94'), k), 13); m = lambda u, v: (X1 - dw * u, lerp(Y0 - sk * .3 * u, Y1 + sk * u, v)); poly(c, [m(.22, .10), m(.78, .10), m(.78, .38), m(.22, .38)]); fill_stroke(c, mix(rgb('4A4854'), rgb('CFEFFF'), k), 11); [(poly(c, [m(.20, a_), m(.80, a_), m(.80, b_), m(.20, b_)]), c.set_source_rgb(*mix(rgb('24645E'), INK, .25)), c.set_line_width(8), c.stroke()) for a_, b_ in ((.50, .92),)]; kx, ky = m(.90, .54); oval(c, kx, ky, 21, 21); fill_stroke(c, SUN, 9)
    if prints > .02:
        for i, (x, y, s_) in enumerate(((610, 1262, .7), (430, 1370, .9), (650, 1500, 1.1), (440, 1660, 1.35), (690, 1840, 1.6))):
            if prints * 5.2 > i + .4: c.save(); c.translate(x, y); c.scale((1 if i % 2 else -1) * 110 * s_, 46 * s_); c.rotate(.0); path(c, ('M', -.5, -.7), ('C', -.9, -.3, -.8, .5, -.5, .7), ('L', .5, .8), ('C', .9, .4, .8, -.5, .4, -.8), 'Z'); fillc(c, ashc(TOD39['rain'], .6), .85); [(oval(c, -.58 + .29 * j, 1.0 + .12 * math.sin(j), .17 - .012 * j, .24 - .02 * j), fillc(c, ashc(TOD39['rain'], .6), .85)) for j in range(5)]; c.restore()
    towel39(c, 540 + tx, 1186 + abs(tx) * .1, 470, towel, t, lift)
    if him: him(c)
    if hand: hand(c)
def row39(c, t, P, u):
    """The whole street, and everybody is inside."""
    _sky39(c, P, W, 900); R = random.Random(3); [pinetree39(c, x, 750, R.uniform(230, 360), P, .5, i) for i, x in enumerate(range(-30, W + 80, 104))]
    def who(sd, dx=0, kid=False): return lambda c_, X, Y, s: (glow(c_, X, Y, s * .2, SUN, .4), face26(c_, X + dx * s * .04, Y + s * .035, s * (.060 if not kid else .050), sd, kid, mood='calm', look=(math.sin(t * 1.1 + sd), .3), blink=1.0 if (t + sd * .7) % 2.7 < .1 else 0))
    c.rectangle(0, 730, W, 1400); lgrad(c, 0, 730, 0, 1800, ((0, mix(rgb(P['lawn'][0]), ashc(P, .55), .5)), (1, mix(rgb(P['lawn'][1]), ashc(P, 0), .5)))); c.fill()
    for i, (x, y, s_, col, rf, sd) in enumerate(((190, 770, 400, '9FC4D8', '5A5F8A', (2, 7)), (640, 766, 390, 'E8B8A0', '7A4E5A', (5, 11)), (1070, 770, 400, 'B9D6A8', '4E6A72', (9, 14)), (60, 1200, 560, 'E6D3A0', '6E5A86', (3, 12)), (1010, 1200, 560, 'C9B4DC', '5A4E72', (8, 6)))): little39(c, x, y, s_, P, col, rf, 1.0, .55, (who(sd[0], 1, i == 1), who(sd[1], -1, i == 3)), t)
    def me(c_, X, Y, s): glow(c_, X, Y, s * .2, SUN, .4); head(c_, X, Y + s * .045, s * .062, mood='calm', look=(math.sin(t * 1.1), .2), halo=False, lw=s * .008)
    little39(c, 535, 1226, 600, P, 'F3D9A2', '6A4E7A', 1.0, .55, (me, lambda c_, X, Y, s: None), t, '2F9E94')
def pane39(c, t, P, him, ash=.5, fall=1.0, z=1.0):
    """Him behind the big window, from outside. him(c) draws him and his room."""
    c.rectangle(-200, -200, W + 400, H + 400); c.set_source_rgb(*mt(P['house'], P['lit'])); c.fill(); [line(c, [(-200, y), (W + 200, y)], 6, mink(P['lit']), .28) for y in range(-60, H + 200, 74)]; c.save(); c.rectangle(80, 390, 920, 830); c.clip(); lgrad(c, 0, 390, 0, 1220, ((0, 'E9B264'), (1, 'A8683E'))); c.paint(); glow(c, 760, 520, 420, rgb('FFE3A0'), .8); him(c); c.restore()
    [(path(c, ('M', 540 + k * 470, 380), ('L', 540 + k * 330, 380), ('C', 540 + k * 350, 700, 540 + k * 360, 900, 540 + k * 420, 1226), ('L', 540 + k * 470, 1226), 'Z'), fill_stroke(c, mt('E8674F', P['lit'] + .25), 11)) for k in (-1, 1)]; poly(c, [(110, 400), (420, 400), (180, 1210), (110, 1210)]); fillc(c, (1, 1, 1), .10)
    for w_, col in ((66, mink(P['lit'])), (40, mt('FFF6E9', P['lit']))): c.rectangle(80, 390, 920, 830); c.set_source_rgb(*col); c.set_line_width(w_); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    rrect_(c, 10, 1236, 1060, 70, 8, mt('FFF6E9', P['lit']), 12, mink(P['lit'])); cap39(c, [(16, 1240), (200, 1236), (400, 1236), (640, 1236), (880, 1236), (1064, 1240)], 74, ash, P, 4); ashfall39(c, t, fall, P)

# ---------------- small things ----------------
def pop39(c, x, y, s, rot=0.0, bite=0.0, ash=0.0, P=None):
    """An ice pop, for July."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -.075, .30, .15, .52, .05); fill_stroke(c, rgb('E9CFA0'), .05); rr(c, -.30, -.70, .60, 1.06, .28); fill_stroke(c, rgb('FF6E8A'), .065); c.save(); rr(c, -.30, -.70, .60, 1.06, .28); c.clip(); c.rectangle(-.4, -.05, .8, .5); fillc(c, 'FFC23D'); c.restore(); rr(c, -.30, -.70, .60, 1.06, .28); c.set_source_rgb(*INK); c.set_line_width(.065); c.stroke(); line(c, [(-.12, -.42), (-.12, .10)], .07, (1, 1, 1), .5); c.restore(); (cap39(c, [(x - s * .28, y - s * .52), (x, y - s * .70), (x + s * .28, y - s * .52)], s * .30, ash, P or TOD39['dusk'], 3) if ash > .02 else None)
def news39(c, x, y, s, t, rot=0.0):
    """Today's paper, held up. We see the front page, he sees the crossword."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); poly(c, [(-1.0, -.78), (0, -.72), (1.0, -.78), (1.02, .80), (0, .86), (-1.02, .80)]); fill_stroke(c, rgb('F4EEDF'), .040); text(c, 'THE DAILY PINE', 0, -.50, .205, INK, 'IM FELL Double Pica SC'); line(c, [(-.90, -.43), (.90, -.43)], .014, INK); line(c, [(-.90, -.40), (.90, -.40)], .006, INK); text(c, 'BIGFOOT:', 0, -.14, .270, INK); text(c, 'STILL NO PROOF', 0, .10, .235, INK); c.rectangle(-.88, .20, .92, .54); fill_stroke(c, rgb('B9B4A8'), .022); c.save(); c.rectangle(-.88, .20, .92, .54); c.clip(); [pine(c, -.80 + .15 * i, .76, .34 + .10 * (i % 3), rgb('7A766C'), i) for i in range(7)]; c.restore(); text(c, '?', -.42, .62, .34, rgb('F4EEDF'), stroke=.035); [line(c, [(.14, .24 + .078 * i), (.88 - .12 * (i % 3 == 2), .24 + .078 * i)], .018, INK, .45) for i in range(7)]; line(c, [(0, -.72), (0, -.62)], .010, INK, .4); c.restore()
def can39(c, x, y, s, rot=0.0, pour=0.0, t=0.0):
    """A watering can, spout to the left. Gives back where the water comes out."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); path(c, ('M', .36, -.30), ('C', .90, -.42, .92, .30, .42, .30)); c.set_source_rgb(*INK); c.set_line_width(.20); c.stroke_preserve(); c.set_source_rgb(*rgb('F2B63C')); c.set_line_width(.10); c.stroke(); poly(c, [(-.40, .10), (-1.02, -.40), (-.94, -.52), (-.36, -.22)]); fill_stroke(c, rgb('F2B63C'), .07); c.save(); c.translate(-1.0, -.47); c.rotate(-.75); rr(c, -.12, -.20, .16, .40, .05); fill_stroke(c, rgb('FFD98A'), .06); c.restore(); rr(c, -.42, -.42, .84, .84, .12); fill_stroke(c, rgb('F2B63C'), .07); line(c, [(-.40, -.20), (.40, -.20)], .05, rgb('C98A24')); c.restore(); co, si = math.cos(rot), math.sin(rot); return x + s * (-1.10 * co + .52 * si), y + s * (-1.10 * si - .52 * co)
def stream39(c, x, y, x1, y1, t, a=1.0, w=60):
    """Water out of a can."""
    for i in range(26):
        v = (t * 1.9 + i / 26) % 1; q = math.sin(i * 2.4); px = lerp(x, x1, v) + q * w * (.25 + v); py = lerp(y, y1, v ** 1.7) - 26 * math.sin(math.pi * v); line(c, [(px, py), (px - 3, py + 22)], 7, rgb('BDEBFF'), a * .95)
def backof39(c, x, y, r, t=0.0, lit=.7, tilt=0.0):
    """Him from behind, in the dark of his own living room."""
    ink = mink(lit); path(c, ('M', x - r * 1.5, y + r * 9), ('C', x - r * 1.55, y + r * 2.1, x - r * 1.2, y + r * 1.25, x, y + r * 1.02), ('C', x + r * 1.2, y + r * 1.25, x + r * 1.55, y + r * 2.1, x + r * 1.5, y + r * 9), 'Z'); fill_stroke(c, mt(TEAL, lit), r * .115, ink); rr(c, x - r * .62, y + r * .86, r * 1.24, r * .42, r * .2); fill_stroke(c, mix(mt(TEAL, lit), INK, .25), r * .10, ink); head(c, x, y, r, face=False, halo=True, tilt=tilt)
def mug39(c, x, y, s, t, lit=1.0, steam=1.0):
    c.new_path(); c.arc(x + s * .46, y - s * .02, s * .22, -1.5, 1.5); c.set_source_rgb(*INK); c.set_line_width(s * .22); c.stroke_preserve(); c.set_source_rgb(*rgb('E2483E')); c.set_line_width(s * .10); c.stroke(); rr(c, x - s * .42, y - s * .46, s * .84, s * .92, s * .12); fill_stroke(c, rgb('E2483E'), s * .075); c.save(); c.translate(x, y); sun_x = 0; c.set_source_rgb(*SUN_L); c.new_path(); c.arc(0, s * .10, s * .15, math.pi, 2 * math.pi); c.close_path(); c.fill(); [line(c, [(math.sin(a) * s * .21, s * .10 - math.cos(a) * s * .21), (math.sin(a) * s * .29, s * .10 - math.cos(a) * s * .29)], s * .04, SUN_L) for a in (-1.1, -.55, 0, .55, 1.1)]; c.restore()
    if steam > .02: [line(c, [(x - s * .14 + s * .20 * i + s * .05 * math.sin(t * 3 + i + j * .7), y - s * (.60 + .10 * j)) for j in range(6)], s * .05, (1, 1, 1), .45 * steam) for i in range(2)]
def wrist39(c, t, k, P, warm=1.0):
    """The back of a very large hand that has been held out politely. k: how far the bow is tied."""
    q = mix(mix(ashc(P, .95), rgb('FFE9BE'), .35 * warm), (1, 1, 1), .06); dk = mix(ashc(P, 0), rgb('8A5A3A'), .25 * warm); F = [(1240, 470), (1000, 560), (780, 680), (640, 742), (520, 770), (400, 800), (306, 842), (262, 902), (300, 936), (380, 912), (470, 900), (420, 960), (366, 1040), (396, 1072), (470, 1020), (540, 950), (520, 1040), (492, 1112), (532, 1132), (590, 1060), (640, 960), (650, 1040), (640, 1100), (690, 1106), (726, 1020), (752, 930), (860, 880), (1050, 800), (1240, 720)]; key = ('wr', 1); G = _c39.get(key) or fur39(F, 20, 4, 42); _c39[key] = G; poly(c, G); lgrad(c, 0, 460, 0, 1130, ((0, q, .46), (.6, dk, .30), (1, dk, .14))); c.fill(); c.save(); poly(c, G); c.clip(); R = random.Random(7)
    for i in range(150): x, y = R.uniform(260, 1240), R.uniform(470, 1130); line(c, [(x, y), (x - 26, y + 22)], 6, mix(q, dk, R.random()), .50)
    c.restore(); poly(c, G, False); c.set_source_rgba(*q, .42); c.set_line_width(7); c.stroke()
    def ledge(P_, w, seed): Rr = random.Random(seed); S = smooth39(P_, 7); n = len(S); top = [(px, py - w * math.sin(math.pi * clamp(.05 + .9 * i / (n - 1))) ** .5 * Rr.uniform(.78, 1.15)) for i, (px, py) in enumerate(S)]; c.new_path(); c.move_to(*S[0]); [c.line_to(*p) for p in top]; [c.line_to(px, py + w * .28) for px, py in S[::-1]]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*dk); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*q); c.fill()
    ledge([(270, 896), (306, 842), (400, 800), (520, 770), (620, 746)], 44, 2); ledge([(800, 672), (900, 612), (1000, 560), (1120, 515), (1240, 470)], 50, 3); [ledge(L_, 20, 5 + i) for i, L_ in enumerate(([(372, 1036), (400, 984), (440, 936)], [(496, 1106), (512, 1040), (532, 972)], [(646, 1094), (650, 1030), (650, 972)]))]
    x, y = 706, 800
    if k > .02:
        c.save(); c.translate(x, y); c.rotate(-.48); c.scale(max(.02, min(1, k * 1.4)), 1); rr(c, -40, -118, 80, 250, 30); fill_stroke(c, RIB, 13); line(c, [(-16, -96), (-16, 110)], 7, (1, 1, 1), .35); c.restore(); kb = out_back(clamp((k - .45) / .55), 1.6); (bow(c, x - 6, y + 6, 250 * max(.02, kb), t, .5, 1.0) if kb > .02 else None)
    return x, y
def darkarm39(c, a, e, h, m=1, w=58, turn=0.0):
    """An arm of the one with the light, from near: dark, with a thin edge of lamplight, and a mitten with a thumb. m: which side the thumb is on."""
    G, K = rgb('FFE9B0'), (.03, .04, .10); d = math.atan2(h[1] - e[1], h[0] - e[0]) + turn
    def hand(col, o): c.save(); c.translate(*h); c.rotate(d); oval(c, w * .62, 0, w * .92 + o, w * .66 + o); fillc(c, col); line(c, [(w * .45, m * w * .30), (w * 1.05, m * w * 1.02)], w * .46 + 2 * o, col); c.restore()
    line(c, [a, e, h], w + 13, G); hand(G, 6.5); line(c, [a, e, h], w, K); hand(K, 0)
def armup39(c, S, E, Hd, w=78):
    """An arm of his that reaches up, from behind."""
    c.set_line_cap(cairo.LINE_CAP_ROUND); line(c, [S, E, Hd], w, INK); line(c, [S, E, Hd], w - 28, TEAL); d = math.atan2(Hd[1] - E[1], Hd[0] - E[0]); c.save(); c.translate(*Hd); c.rotate(d); rr(c, -w * .42, -w * .46, w * .30, w * .92, 8); fill_stroke(c, PAPER, 11); c.arc(w * .34, 0, w * .44, 0, 2 * math.pi); fill_stroke(c, EMBER, 12); c.restore()
def grip39(c, x, y, s, P, k=1.0):
    """Four very large fingers on somebody's shoulder, and only the ash that is still on them."""
    if k < .02: return
    q = ashc(P, .55); dk = mix(TEAL, INK, .42)
    for i in range(4):
        u = (i - 1.5) * .47; L_ = s * (1.22 - .14 * abs(i - 1.3)) * k; c.save(); c.translate(x + s * u, y + s * (.34 * u + .10 * u * u)); c.rotate(.16 - .10 * (i - 1.5)); w = s * .45
        path(c, ('M', -w / 2, -s * .16), ('L', -w / 2, L_ - w / 2), ('C', -w / 2, L_ + w * .18, w / 2, L_ + w * .18, w / 2, L_ - w / 2), ('L', w / 2, -s * .16), 'Z'); c.set_source_rgba(*q, .88); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*dk, .9); c.set_line_width(s * .075); c.stroke(); oval(c, 0, L_ - w * .36, w * .27, w * .24); c.set_source_rgba(1, 1, 1, .45); c.fill(); c.restore()
