"""Paper, ink and a wet thumb (Long 12), after L12_mail.py. `page12`: a sheet of a pad with a handwritten letter that can write itself word by word, be rubbed out piece by piece (`rub`), and show the grooves of the pen where light falls on it from the side (`strip`).
`print12`: a thumbprint. `pen12`: a pen that says WASHABLE. `hand12`: his mitten with the pen, `thumb12`: a wet thumb that rubs. `words12`: a sheet as big as a wall with every word he knows, clean or rubbed out, with the way a thumb went through it.
`ink12`, `blot12`, `neigh12`, `inkisle12`: a second world, drawn in blue ink on paper, where the neighbor lives whom he only imagines. It can run (`melt`). Works for any letter: put it in L12_mail.LETTERS or hand over your own rows. Use after `import widescreen`."""
from islekit import *
from L12_mail import LETTERS, WORDS, PATH1, PATH2, parts, check
check()
HAND = 'Gochi Hand'; INKW, INKP, PAPR, PRINTC = rgb('2447C9'), rgb('8EA6EC'), rgb('FBF6E8'), rgb('9AA3BE')
PW, PH = 1560, 1000                      # a sheet
FS12, ROW0, ROWH, X012 = 70, 322, 128, 96
_ms, _mx = surface(8, 8)
def hw(s, size=FS12): _mx.select_font_face(HAND); _mx.set_font_size(size); return _mx.text_extents(s)[4]
_lay = {}
def layout12(key, rows=None):
    """[(row, x0, x1, text, stays, y)] for the pieces and [(x0, x1, y, word, piece)] for the words, in the pixels of the sheet."""
    if key in _lay: return _lay[key]
    rows = rows or LETTERS[key]; seg, wd = [], []; n = len(rows); y0 = ROW0 + (5 - n) * ROWH * .42
    for r, row in enumerate(rows):
        x = X012 + (0 if n > 1 else 430); y = y0 + r * ROWH
        for txt, stays in parts(row):
            w = hw(txt); k = len(seg); seg.append((r, x, x + w, txt, stays, y)); i = 0
            for m in __import__('re').finditer(r'\S+', txt): a, b = x + hw(txt[:m.start()]), x + hw(txt[:m.end()]); glue = bool(m.start() == 0 and wd and wd[-1][1] > a - 2 and wd[-1][2] == y); (wd.append((wd.pop()[0], b, y, 0, k)) if False else wd.append((a, b, y, m[0], k, glue)))
            x += w
    _lay[key] = (seg, wd); return _lay[key]
def _hand(c, s, x, y, col, a=1.0, size=FS12): c.select_font_face(HAND); c.set_font_size(size); c.set_source_rgba(*col, a); c.move_to(x, y); c.show_text(s); c.new_path()
def smear12(c, x0, x1, y, k=1.0, seed=0, a=1.0, h=62, col=INKP):
    """What is left where a wet thumb has been, from x0 to x1 (k: how far it has come)."""
    if k < .02: return
    R = random.Random(seed); x1 = lerp(x0, x1, k); x0 -= 12; x1 += 14; w = x1 - x0; n = max(3, int(w / 46)); up = [(x0 + w * i / n, y - h * .80 + R.uniform(-6, 6)) for i in range(n + 1)]; dn = [(x0 + w * i / n, y + h * .22 + R.uniform(-6, 6)) for i in range(n + 1)]
    A = [(x0 - 10, y - h * .3)] + up + [(x1 + 12, y - h * .3)] + dn[::-1]; m = [((A[i][0] + A[(i + 1) % len(A)][0]) / 2, (A[i][1] + A[(i + 1) % len(A)][1]) / 2) for i in range(len(A))]; c.new_path(); c.move_to(*m[-1])
    for i in range(len(A)): p0, p1, p2 = m[i - 1], A[i], m[i]; c.curve_to(p0[0] + 2 / 3 * (p1[0] - p0[0]), p0[1] + 2 / 3 * (p1[1] - p0[1]), p2[0] + 2 / 3 * (p1[0] - p2[0]), p2[1] + 2 / 3 * (p1[1] - p2[1]), *p2)
    c.close_path(); g = cairo.LinearGradient(x0, 0, x1, 0); [g.add_color_stop_rgba(p, *col, q * a) for p, q in ((0, .30), (.25, .46), (.7, .34), (1, .60))]; c.set_source(g); c.fill_preserve(); c.set_source_rgba(*mix(col, INKW, .35), .34 * a); c.set_line_width(3); c.stroke()
    for i in range(7): yy = y - h * .70 + h * .84 * (i + .5) / 7 + R.uniform(-3, 3); b0 = x0 + w * R.uniform(0, .25); line(c, [(b0, yy), ((b0 + x1) / 2, yy + R.uniform(-3, 3)), (x1 - w * R.uniform(0, .15), yy)], R.uniform(2.5, 7), mix(col, INKW, R.uniform(.1, .4)), R.uniform(.12, .30) * a)
def print12(c, x, y, s, rot=.35, a=1.0, col=INKW, part=1.0):
    """A thumbprint, s high: ridges in an oval, a loop in the middle."""
    if a < .01: return
    with At(c, x, y, s, rot):
        oval(c, 0, 0, .33, .47); c.save(); c.clip(); c.set_source_rgba(*col, .12 * a); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND); R = random.Random(8)
        for i in range(11):
            r = .030 + .052 * i; c.new_path(); c.move_to(-r, .62); c.curve_to(-r * 1.02, .10, -r * 1.05, -r * 1.00 + .02, 0, -r * 1.12 + .04); c.curve_to(r * 1.05, -r * 1.00 + .02, r * 1.02, .10, r * 1.05, .62); c.set_line_width(.026); c.set_source_rgba(*col, a * R.uniform(.70, .95)); c.set_dash([R.uniform(.35, .8), .035, R.uniform(.2, .6), .03], R.uniform(0, 1)); c.stroke()
        c.set_dash([])
        for i in range(5): xx = -.24 + .12 * i; line(c, [(xx, .42), (xx + .05, .50)], .02, col, .5 * a)
        c.restore()
PRINTS = {'w1': (1380, 868, 150, .42), 'w2': (1330, 716, 140, -.30), 'w3': (1210, 792, 146, .15), 'w4': (1398, 846, 140, .55), 'w5': (1096, 566, 330, .24), 'w7': (1330, 800, 140, .3)}      # one on every answer, from the first one on
def sheet12(c, head=True, seed=0, wet=0.0, lines_=True, stain=True):
    """An empty sheet. The pad belongs to somebody: LIGHT NO. 36."""
    c.save(); c.translate(10, 16); rr(c, 0, 0, PW, PH, 14); c.set_source_rgba(0, 0, .05, .30); c.fill(); c.restore(); rr(c, 0, 0, PW, PH, 14); c.set_source_rgb(*PAPR); c.fill(); c.save(); rr(c, 0, 0, PW, PH, 14); c.clip(); R = random.Random(seed + 3)
    g = cairo.LinearGradient(0, 0, PW, 0); [g.add_color_stop_rgba(p, .55, .48, .40, q) for p, q in ((0, .10), (.08, 0), (.30, .05), (.36, 0), (.62, .05), (.68, 0), (.94, 0), (1, .12))]; c.set_source(g); c.paint()      # it was rolled up
    if lines_: [line(c, [(60, y), (PW - 60, y)], 2, PRINTC, .30) for y in range(int(ROW0) + 18, PH - 40, ROWH // 1)]
    if head:
        with At(c, 118, 122, 92): sv(c, 'M-.17 .50 C-.14 .1 -.12 -.1 -.10 -.26 L.10 -.26 C.12 -.1 .14 .1 .17 .50 Z'); c.set_source_rgb(*PRINTC); c.set_line_width(.06); c.stroke(); rr(c, -.09, -.46, .18, .18, .02); c.stroke(); sv(c, 'M-.13 -.46 L0 -.62 L.13 -.46 Z'); fillc(c, PRINTC); [line(c, [(k * .22, -.38), (k * .50, -.38 + d)], .05, PRINTC) for k in (-1, 1) for d in (-.14, 0, .14)]
        text(c, 'LIGHT NO. 36', 190, 138, 46, PRINTC, align='l', track=3); text(c, 'NOTES', PW - 90, 138, 46, PRINTC, align='r', track=3); line(c, [(60, 192), (PW - 60, 192)], 5, PRINTC, .8)
    if wet > .01 and stain:
        for i in range(7): x, y, r = R.uniform(0, PW), R.uniform(0, PH), R.uniform(60, 210); oval(c, x, y, r, r * .7, R.uniform(-1, 1)); c.set_source_rgba(.42, .56, .90, .07 * wet); c.fill_preserve(); c.set_source_rgba(.36, .48, .84, .12 * wet); c.set_line_width(4); c.stroke()
    c.restore(); rr(c, 0, 0, PW, PH, 14); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
def page12(c, key, x=960, y=540, z=1.0, rot=0.0, ink=None, rub=0.0, thumb=None, hot=None, strip=None, dark=0.0, wet=None, rows=None, over=None, groove=0.0, hotcol=None, shade=(.03, .04, .14), print_a=None, rubseg=None, seed=0, head=True):
    """The sheet with a letter, its middle at (x, y).
    ink: None everything is written, or fn(i) -> 0..1 for word i (his pen). rub: 0 clean, 1 all is gone but the pieces that stay; rubseg: fn(k) -> 0..1 for piece k. hot: fn(i) -> 0..1 lets word i of the letter glow (somebody reads it out).
    strip: (middle, half width, strength) a stripe of light from the side: in it one sees the grooves of everything that was ever written. dark: how dark it is around it. print_a: how clear the thumbprint is (default: on every answer)."""
    seg, wd = layout12(key, rows); w_ = (rub if rubseg is None else 1.0) if wet is None else wet; pr = print_a if print_a is not None else (1.0 if (rub > .5 and rubseg is None) else 0.0)
    def static(cc):
        cc.translate(30, 30); sheet12(cc, head, seed or len(key) * 7 + ord(key[-1]), w_)
    def body(cc):
        cc.translate(30, 30); sheet12(cc, head, seed or ord(key[-1]), w_)
        for k, (r, x0, x1, txt, stays, yy) in enumerate(seg):
            q = 0.0 if stays else rub
            if q > .5: smear12(cc, x0, x1 - (hw(' ') if txt.endswith(' ') else 0), yy, 1.0, k * 17 + ord(key[-1])); _hand(cc, txt, x0, yy, INKW, .085)
            else: _hand(cc, txt, x0, yy, INKW)
        if pr > .01 and key in PRINTS: px, py, ps, pa = PRINTS[key]; print12(cc, px, py, ps, pa, pr)
    still = ink is None and rubseg is None
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(z, z); c.translate(-PW / 2, -PH / 2)
    if still: blit(c, once(('page12', key, rub > .5, round(pr, 2), round(w_, 2), head, seed), PW + 60, PH + 60, body), -30, -30)
    else:
        blit(c, once(('sheet12', key, round(w_, 1), head, seed), PW + 60, PH + 60, static), -30, -30)
        for k, (r, x0, x1, txt, stays, yy) in enumerate(seg):
            q = 0.0 if stays else (rubseg(k) if rubseg else rub)
            if ink is not None: continue
            if q > .01: xe = lerp(x0, x1, q); smear12(c, x0, x1 - (hw(' ') if txt.endswith(' ') else 0), yy, q, k * 17 + ord(key[-1])); _hand(c, txt, x0, yy, INKW, .085); c.save(); c.rectangle(xe + 10, yy - 100, 3000, 200); c.clip(); _hand(c, txt, x0, yy, INKW); c.restore()
            else: _hand(c, txt, x0, yy, INKW)
        if ink is not None:
            for i, (a, b, yy, w, k, glue) in enumerate(wd):
                q = ink(i)
                if q <= 0: continue
                if q < 1: c.save(); c.rectangle(a - 8, yy - 100, (b - a + 14) * q, 200); c.clip()
                _hand(c, w, a, yy, INKW)
                if q < 1: c.restore()
        if pr > .01 and key in PRINTS: px, py, ps, pa = PRINTS[key]; print12(c, px, py, ps, pa, pr)
    if over: over(c)
    if dark > .01 or strip:
        c.push_group(); rr(c, -4, -4, PW + 8, PH + 8, 16); c.clip(); c.set_source_rgba(*shade, dark); c.paint()
        if strip:
            sx, sw, sa = strip; g = cairo.LinearGradient(sx - sw, 0, sx + sw, 0); [g.add_color_stop_rgba(p, 0, 0, 0, q * sa) for p, q in ((0, 0), (.30, .75), (.5, 1), (.70, .75), (1, 0))]; c.set_operator(cairo.OPERATOR_DEST_OUT); c.set_source(g); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
        gg = c.pop_group(); c.set_source(gg); c.paint()
        if strip and sa > .01:
            c.push_group(); c.save(); rr(c, 0, 0, PW, PH, 14); c.clip(); c.rectangle(sx - sw, 0, 2 * sw, PH); c.clip(); c.set_source_rgba(1, .95, .74, .34); c.paint()
            for k, (r, x0, x1, txt, stays, yy) in enumerate(seg):
                if stays or x1 < sx - sw or x0 > sx + sw: continue
                for dx, dy, col, a in ((3.4, 3.0, (.26, .20, .30), .80), (-2.6, -2.4, (1, 1, .96), .95), (0, 0, (.78, .72, .66), 1.0)): _hand(c, txt, x0 + dx, yy + dy, col, a)
            c.restore(); gg = c.pop_group(); g = cairo.LinearGradient(sx - sw, 0, sx + sw, 0); [g.add_color_stop_rgba(p, 0, 0, 0, q * sa) for p, q in ((0, 0), (.30, .80), (.5, 1), (.70, .80), (1, 0))]; c.set_source(gg); c.mask(g)
    if hot:
        for i, (a, b, yy, w, k, glue) in enumerate(wd):
            q = hot(i)
            if q > .01: hc = hotcol or INKW; c.save(); c.translate((a + b) / 2, yy - 20); kk = 1 + .035 * q; c.scale(kk, kk); c.translate(-(a + b) / 2, -(yy - 20)); glow(c, (a + b) / 2, yy - 22, (b - a) * .62 + 60, SUN_L, .50 * q); _hand(c, w, a, yy, mix(INKW, hc, q)); c.select_font_face(HAND); c.set_font_size(FS12); c.move_to(a, yy); c.text_path(w); c.set_source_rgba(*mix(INKW, hc, q), q); c.set_line_width(2.8); c.stroke(); c.restore()
    c.restore()
def onpage12(x, y, z, rot, px, py):
    """Where a point of the sheet is on the screen."""
    dx, dy = (px - PW / 2) * z, (py - PH / 2) * z; return x + dx * math.cos(rot) - dy * math.sin(rot), y + dx * math.sin(rot) + dy * math.cos(rot)
def wordat12(key, i, k=1.0):
    """The place on the sheet where the pen is when a part k of word i is written."""
    a, b, yy, *_ = layout12(key)[1][i]; return lerp(a, b, k), yy - 12 * abs(math.sin(k * 9))

# ---------------- pen, mitten, thumb ----------------
def pen12(c, x, y, s, rot=-.9, cap_=0.0, word=True, lw=.030):
    """A blue felt pen, its tip at (x, y), its length s. It says WASHABLE on it, for everybody who can read."""
    with At(c, x, y, s, rot):      # lies along +x
        poly(c, [(0, 0), (.055, -.026), (.055, .026)]); fs(c, INKW, lw * .5); poly(c, [(.05, -.032), (.15, -.058), (.15, .058), (.05, .032)]); fs(c, 'E9EDF6', lw * .7); rr(c, .15, -.066, .62, .132, .02); fs(c, 'FDFDFF', lw * .8); rr(c, .70, -.066, .30, .132, .03); fs(c, INKW, lw * .8); rr(c, .72, -.090, .20, .030, .01); fs(c, mix(INKW, INK, .2), lw * .5)
        if word: text(c, 'WASHABLE', .425, .034, .098, Q(INKW), track=.006)
        c.rectangle(.15, .035, .85, .030); c.set_source_rgba(0, 0, .1, .10); c.fill()
def mitten12(c, x, y, s, rot=0.0, col=EMBER, sl=TEAL, thumb=1, fist=False, cuff=True):
    """His mitten from above, fingers up. Two parts: a thumb of wool, and the rest."""
    with At(c, x, y, s, rot):
        rr(c, -.34, .52, .68, 2.8, .2); fs(c, sl, .085)
        if cuff: rr(c, -.42, .36, .84, .32, .13); fs(c, PAPER, .075)
        oval(c, thumb * .44, .06, .17, .29, thumb * .52); fs(c, col, .078); rr(c, -.39, -.56 if not fist else -.34, .78, .98 if not fist else .76, .36); fs(c, col, .085); curve(c, f'M{thumb * .30} -.02 C{thumb * .26} .10 {thumb * .26} .20 {thumb * .30} .30', .05, 'B8431F', .7); oval(c, -.12 * thumb, -.30 if not fist else -.12, .14, .07, -.5 * thumb); fl8(c, (1, 1, 1), .22)
def hand12(c, x, y, s, t=0.0, wob=1.0, flip=1):
    """His mitten with the pen, the tip of the pen at (x, y)."""
    j = wob * 5 * math.sin(t * 21); pen12(c, x + j * .4, y + j * .5, s * 1.55, -.82); hx, hy = x + s * .62 + j, y - s * .02 + s * .16
    line(c, [(hx + s * .10, hy + s * .18), (hx + s * .72, hy + s * 1.05), (hx + s * 1.5, hy + s * 2.6), (hx + s * 3.6, hy + s * 7.4)], s * .62, inkk()); line(c, [(hx + s * .10, hy + s * .18), (hx + s * .72, hy + s * 1.05), (hx + s * 1.5, hy + s * 2.6), (hx + s * 3.6, hy + s * 7.4)], s * .46, Q(TEAL)); line(c, [(hx + s * .16, hy + s * .24), (hx + s * .30, hy + s * .46)], s * .74, inkk()); line(c, [(hx + s * .16, hy + s * .24), (hx + s * .30, hy + s * .46)], s * .60, Q(PAPER))
    oval(c, hx, hy, s * .42, s * .34, .5); fs(c, EMBER, s * .075); oval(c, hx - s * .22, hy - s * .20, s * .24, s * .13, -.75); fs(c, EMBER, s * .07)
SKI, SKID, HRI = '9A6240', '7A4A30', '3A2A3A'
def thumb12(c, x, y, s, rot=0.0, blue=1.0, sleeve=None, wet=1.0):
    """A thumb seen from above, its tip at (x, y), pointing up and a little to the left; s: its width. The rest of the hand is behind it. blue: how much ink is on it."""
    with At(c, x, y, s, rot):
        line(c, [(1.9, 3.4), (4.6, 8.2), (9.0, 17.0)], 2.15, inkk()); line(c, [(1.9, 3.4), (4.6, 8.2), (9.0, 17.0)], 1.88, Q(SKI)); line(c, [(5.0, 9.0), (9.0, 17.0)], 2.9, inkk()); line(c, [(5.05, 9.1), (9.0, 17.0)], 2.62, Q('FFE7A8')); line(c, [(4.05, 9.55), (6.05, 8.55)], .55, inkk()); line(c, [(4.05, 9.55), (6.05, 8.55)], .30, Q('F6D27A'))
        sv(c, 'M.20 1.30 C.80 .92 1.50 .86 2.15 1.12 C2.90 1.40 3.40 2.10 3.55 2.90 C3.75 3.80 3.40 4.60 2.70 4.90 C1.90 5.20 .90 4.60 .30 3.6 C-.20 2.7 -.20 1.6 .20 1.30 Z'); fs(c, SKI, .13)
        for a, b, d, e in ((1.30, 1.02, .72, 1.95), (2.10, 1.18, 1.52, 2.20), (2.86, 1.62, 2.30, 2.60)): curve(c, f'M{a} {b} C{a - .10} {b + .40} {d + .22} {e - .30} {d} {e}', .10, SKID, .85)
        sv(c, 'M-.50 .30 C-.56 -.16 -.30 -.36 0 -.36 C.30 -.36 .56 -.16 .50 .30 C.48 .80 .62 1.20 .86 1.70 C1.10 2.20 1.0 2.90 .60 3.20 C.20 2.80 -.30 2.10 -.42 1.50 C-.50 1.10 -.48 .70 -.50 .30 Z'); fs(c, SKI, .12)
        c.save(); sv(c, 'M-.50 .30 C-.56 -.16 -.30 -.36 0 -.36 C.30 -.36 .56 -.16 .50 .30 C.48 .80 .62 1.20 .86 1.70 C1.10 2.20 1.0 2.90 .60 3.20 C.20 2.80 -.30 2.10 -.42 1.50 C-.50 1.10 -.48 .70 -.50 .30 Z'); c.clip()
        if blue > .01: g = cairo.RadialGradient(0, -.1, .1, 0, -.05, .95); g.add_color_stop_rgba(0, *Q(INKW), .92 * blue); g.add_color_stop_rgba(.55, *Q(INKW), .70 * blue); g.add_color_stop_rgba(1, *Q(INKW), 0); c.set_source(g); c.paint()
        c.restore(); sv(c, 'M-.27 .34 C-.31 -.02 -.16 -.16 0 -.16 C.16 -.16 .31 -.02 .27 .34 C.16 .44 -.16 .44 -.27 .34 Z'); fs(c, mix(rgb('F0C6A8'), INKW, .42 * blue), .07); curve(c, 'M-.14 .02 C-.10 -.06 .02 -.09 .10 -.07', .05, 'FFFFFF', .7); curve(c, 'M-.36 1.02 C-.16 1.12 .18 1.10 .40 .98', .06, SKID, .8); curve(c, 'M-.32 1.14 C-.14 1.22 .16 1.20 .42 1.10', .05, SKID, .7)

# ---------------- a sheet as big as a wall ----------------
WW, WH = 5600, 3150
CLUST = [(980, 640), (2420, 420), (3860, 690), (4640, 1330), (3240, 1330), (1560, 1430), (860, 2200), (2260, 2150), (3170, 2520), (4080, 2060), (4660, 2700)]      # the middles of the seven and the four sentences
FIRST = [('yes', 560, 150, 120), ('no', 800, 170, 120), ('up', 1010, 140, 110), ('down', 1230, 175, 110), ('left', 1500, 150, 110), ('right', 1760, 180, 110), ('boat', 520, 330, 110), ('rock', 760, 345, 110), ('mother', 1700, 330, 112), ('Tuesday', 1480, 900, 120), ('sandwich', 420, 1010, 170)]
_words = None
def wordmap12():
    """Every word on the big sheet: (word, x of its middle, baseline, size, rotation, phrase number or -1, number in the phrase), and the way of the thumb as points."""
    global _words
    if _words: return _words
    R = random.Random(12); out, box, way = [], [], []
    def put(w, x, y, s, r, p=-1, k=-1, pad=14):
        wd = hw(w, s); hx, hy = (wd / 2 + pad, s * .46 + pad) if abs(r) < .8 else (s * .46 + pad, wd / 2 + pad); b = (x - hx, y - s * .28 - hy, x + hx, y - s * .28 + hy)
        if p < 0 and (b[0] < 60 or b[1] < 50 or b[2] > WW - 60 or b[3] > WH - 60 or any(b[0] < q[2] and b[2] > q[0] and b[1] < q[3] and b[3] > q[1] for q in box)): return False
        out.append((w, x, y, s, r, p, k)); box.append(b); return True
    ph = [q.split() for q in (PATH1 + ' | ' + PATH2).split(' | ')]
    for p, (ws, (cx, cy)) in enumerate(zip(ph, CLUST)):
        s = 132 if len(ws) < 6 else 116; rows = [ws] if len(ws) <= 4 else [ws[:3], ws[3:]] if len(ws) == 5 else [ws[:4], ws[4:]]; k = 0
        for i, r in enumerate(rows):
            gap = 74; tot = sum(hw(w, s) for w in r) + gap * (len(r) - 1); x = cx - tot / 2 + (0 if len(rows) == 1 else (-70, 70)[i])
            for w in r: ww = hw(w, s); dy = R.uniform(-34, 34); put(w, x + ww / 2, cy + (i - (len(rows) - 1) / 2) * 190 + dy, s, R.uniform(-.05, .05), p, k, 26); way.append((x + ww / 2, cy + (i - (len(rows) - 1) / 2) * 190 + dy - s * .28, p, k, ww, w)); x += ww + gap; k += 1
    for w, x, y, s in FIRST: put(w, x, y, s, R.uniform(-.04, .04), -2, 0, 4)
    for w in WORDS * 2:
        for tr in range(60):
            s = R.choice((58, 66, 74, 84, 96, 112)); r = R.choice((0, 0, 0, R.uniform(-.12, .12), R.uniform(-.12, .12), -math.pi / 2, math.pi / 2))
            if put(w, R.uniform(80, WW - 80), R.uniform(90, WH - 70), s, r): break
    _words = (out, way); return _words
def bigsheet12(rubbed):
    def draw(c):
        out, way = wordmap12(); c.set_source_rgb(*PAPR); c.paint(); R = random.Random(2)
        for i in range(8): x = WW * (i + .5) / 8; g = cairo.LinearGradient(x - 90, 0, x + 90, 0); [g.add_color_stop_rgba(p, .55, .48, .40, q) for p, q in ((0, 0), (.5, .10), (.52, .03), (1, 0))]; c.set_source(g); c.rectangle(x - 90, 0, 180, WH); c.fill()
        if rubbed: [(oval(c, R.uniform(0, WW), R.uniform(0, WH), R.uniform(120, 420), R.uniform(90, 260), R.uniform(-1, 1)), c.set_source_rgba(*INKP, .10), c.fill()) for _ in range(60)]
        for i, (w, x, y, s, r, p, k) in enumerate(out):
            ww = hw(w, s); c.save(); c.translate(x, y); c.rotate(r); stay = not rubbed or p >= 0
            if stay:
                if rubbed and w == 'idea': a, b = hw('id', s), hw('ide', s); _hand(c, 'id', -ww / 2, 0, INKW, 1, s); _hand(c, 'a', -ww / 2 + b, 0, INKW, 1, s); smear12(c, -ww / 2 + a + 10, -ww / 2 + b - 10, 0, 1, 5, 1, s * .92); _hand(c, 'e', -ww / 2 + a, 0, INKW, .10, s)
                else: _hand(c, w, -ww / 2, 0, INKW, 1, s)
            else: smear12(c, -ww / 2, ww / 2, 0, 1, i * 3, .95, s * .88); _hand(c, w, -ww / 2, 0, INKW, .07, s)
            c.restore()
    return once(('bigsheet12', rubbed), WW, WH, draw, False)
def words12(c, x, y, z, rubbed=False, rot=0.0, way=0.0, lit=None, part=None, new=None):
    """The big sheet, (x, y) of it in the middle of the picture. way: 0..n words the thumb has already gone to; lit: number of the word that is being read. new: fn(i) -> 0..1, only while he is still writing (the words come one by one)."""
    out, W_ = wordmap12()
    with Look(c, x, y, z, rot, box=(0, 0, WW, WH) if W / z <= WW else None):
        if new is None: c.set_source_surface(bigsheet12(rubbed), 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
        else:
            c.set_source_rgb(*PAPR); c.paint()
            for i, (w, xx, yy, s, r, p, k) in enumerate(out):
                q = new(i, w, p)
                if q > .02: c.save(); c.translate(xx, yy); c.rotate(r); ww = hw(w, s); c.rectangle(-ww / 2 - 10, -s * 1.2, (ww + 20) * min(1, q), s * 2); c.clip(); _hand(c, w, -ww / 2, 0, INKW, 1, s); c.restore()
        if way > .01:      # the smear from word to word
            P = [(a, b) for a, b, *_ in W_]; n = int(way); fr = way - n; Q_ = P[:n + 1] + ([(lerp(P[n][0], P[n + 1][0], fr), lerp(P[n][1], P[n + 1][1], fr))] if n + 1 < len(P) and fr > .01 else [])
            for k in range(1, len(Q_)):
                (x0, y0), (x1, y1) = Q_[k - 1], Q_[k]; d = math.hypot(x1 - x0, y1 - y0) + 1e-6; a0 = min(.45, (W_[k - 1][4] / 2 + 6) / d); a1 = min(.45, (W_[k][4] / 2 + 6) / d) if k < len(Q_) - 1 or fr < .01 else 0
                p0, p1 = (lerp(x0, x1, a0), lerp(y0, y1, a0)), (lerp(x1, x0, a1), lerp(y1, y0, a1)); line(c, [p0, p1], 30, INKP, .55); line(c, [p0, p1], 13, mix(INKP, INKW, .4), .45)
        if lit is not None and 0 <= lit < len(W_):
            a, b, p, k, ww, w = W_[lit]; q = next(o for o in out if o[5] == p and o[6] == k); glow(c, a, b, ww * .7 + 80, SUN_L, .62); c.save(); c.translate(q[1], q[2]); c.rotate(q[4]); c.scale(1.10, 1.10); w2 = w if w != 'idea' else 'id'; _hand(c, w2, -ww / 2, 0, INKW, 1, q[3]); (_hand(c, 'a', -ww / 2 + hw('ide', q[3]), 0, INKW, 1, q[3]) if w == 'idea' else None); c.restore()

# ---------------- the world in ink ----------------
def _j12(P, a, seed): R = random.Random(seed); return [(x + R.uniform(-a, a), y + R.uniform(-a, a)) for x, y in P]
def ink12(c, P, w=9, t=0.0, a=1.0, j=2.2, seed=0, close=False, col=INKW): poly(c, _j12(P, j, seed * 31 + int(t * 6) % 3), close); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(w); c.set_source_rgba(*col, a); c.stroke()
def wash12(c, P, a=.20, t=0.0, seed=0, col=INKP, edge=.30):
    """A watery blue surface with a darker rim, as ink dries."""
    Pj = _j12(P, 5, seed); poly(c, Pj); c.set_source_rgba(*col, a * 1.6); c.fill_preserve(); c.set_source_rgba(*mix(col, INKW, .4), edge); c.set_line_width(5); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def circ12(x, y, r, n=26, a0=0.0, a1=2 * math.pi, ry=None): return [(x + r * math.cos(lerp(a0, a1, i / n)), y + (ry or r) * math.sin(lerp(a0, a1, i / n))) for i in range(n + 1)]
def inkpaper12(c, seed=1):
    def draw(cc):
        cc.set_source_rgb(*PAPR); cc.paint(); R = random.Random(seed)
        for i in range(9): oval(cc, R.uniform(0, W), R.uniform(0, H), R.uniform(160, 420), R.uniform(110, 260), R.uniform(-1, 1)); cc.set_source_rgba(*INKP, .055); cc.fill_preserve(); cc.set_source_rgba(*INKP, .10); cc.set_line_width(4); cc.stroke()
        for y in range(150, H, 128): line(cc, [(0, y), (W, y)], 2, PRINTC, .22)
        [(disc(cc, R.uniform(0, W), R.uniform(0, H), R.uniform(1, 4)), fillc(cc, INKW, R.uniform(.05, .3))) for _ in range(40)]
    blit(c, once(('inkpaper12', seed), W, H, draw, False))
def inkisle12(c, x, y, s, t=0.0, beam=1.0, house=True, melt=0.0, tower=True):
    """His island, the way one draws it on the back of a letter."""
    S_ = lambda P: [(x + a * s, y + b * s) for a, b in P]; hill = [(-1.0, .08), (-.72, -.04), (-.36, -.12), (.10, -.14), (.52, -.10), (.86, .0), (1.0, .08)]; wash12(c, S_(hill), .16, t, 3); ink12(c, S_(hill), 9, t, 1 - melt, seed=1)
    if tower:
        wash12(c, S_([(.42, -.12), (.46, -.86), (.64, -.86), (.68, -.12)]), .10, t, 4); ink12(c, S_([(.42, -.12), (.46, -.86), (.64, -.86), (.68, -.12)]), 8, t, 1 - melt, seed=2); ink12(c, S_([(.47, -.88), (.47, -1.02), (.63, -1.02), (.63, -.88)]), 8, t, 1 - melt, seed=3); ink12(c, S_([(.44, -1.02), (.55, -1.12), (.66, -1.02)]), 8, t, 1 - melt, seed=4)
        if beam > .02: [ink12(c, S_([(.55 + k * .14, -.95), (.55 + k * (.14 + .26 * beam), -.95 + d)]), 7, t, .8 * beam * (1 - melt), seed=5 + k + int(d * 90)) for k in (-1, 1) for d in (-.10, 0, .10)]
    if house: wash12(c, S_([(-.10, -.12), (-.10, -.34), (.26, -.34), (.26, -.12)]), .14, t, 6); ink12(c, S_([(-.10, -.12), (-.10, -.34), (.26, -.34), (.26, -.12)]), 8, t, 1 - melt, seed=7); ink12(c, S_([(-.16, -.32), (.08, -.52), (.32, -.32), (-.16, -.32)]), 8, t, 1 - melt, seed=8); ink12(c, S_([(.0, -.12), (.0, -.25), (.09, -.25), (.09, -.12)]), 6, t, 1 - melt, seed=9)
    ink12(c, S_([(-.66, -.06), (-.60, -.30), (-.50, -.52)]), 11, t, 1 - melt, seed=10); [ink12(c, S_([(-.50, -.52), (-.50 + .16 * math.cos(a), -.56 + .10 * math.sin(a)), (-.50 + .30 * math.cos(a), -.46 + .16 * math.sin(a) + .05)]), 8, t, 1 - melt, seed=11 + i) for i, a in enumerate((-.3, -1.2, -2.0, -2.9, .3, 2.8))]
    for k in range(3): yy = .16 + .13 * k; ink12(c, S_([(-1.25 + .10 * i, yy + .022 * math.sin(i * 1.4 + t * 2 + k)) for i in range(26)]), 6, t, (.75 - .18 * k) * (1 - melt * .5), seed=30 + k)
def neigh12(c, x, y, s, t=0.0, pose='wave', mood='happy', melt=0.0, look=0.0, moust=1.0, hat=1.0, body=True):
    """The neighbor whom he imagines: a big moustache, a captain's hat, a striped bathing suit. melt: the ink runs, first the moustache, then the hat, and what is left is a round head with a cap and some craters. (x, y): his feet; s: his height."""
    S_ = lambda P: [(x + a * s, y + b * s) for a, b in P]; m1, m2 = clamp(melt * 2.2), clamp(melt * 2.2 - .8); hy = -.80
    if body:
        wash12(c, S_([(-.14, -.60), (.14, -.60), (.17, -.26), (-.17, -.26)]), .18, t, 41); ink12(c, S_([(-.14, -.60), (.14, -.60), (.17, -.26), (-.17, -.26), (-.14, -.60)]), 9, t, seed=42); [ink12(c, S_([(-.15, -.60 + .09 * k), (.15, -.60 + .09 * k)]), 9, t, .85, seed=43 + k) for k in (1, 2, 3)]; [ink12(c, S_([(k * .09, -.26), (k * .10, -.03), (k * .17, -.01)]), 10, t, seed=50 + k) for k in (-1, 1)]
        P1, P2 = {'wave': ([(-.14, -.56), (-.28, -.44), (-.26, -.30)], [(.14, -.56), (.30, -.66), (.36 + .05 * math.sin(t * 9), -.88)]), 'help': ([(-.14, -.56), (-.32, -.70), (-.34, -.98 + .04 * math.sin(t * 11))], [(.14, -.56), (.32, -.70), (.34, -.98 + .04 * math.sin(t * 11 + 1))]), 'point': ([(-.14, -.56), (-.28, -.44), (-.22, -.32)], [(.14, -.56), (.30, -.46), (.42, -.24)]), 'write': ([(-.14, -.56), (-.24, -.40), (-.06, -.36)], [(.14, -.56), (.26, -.40), (.10 + .03 * math.sin(t * 14), -.36)]), 'calm': ([(-.14, -.56), (-.26, -.42), (-.22, -.28)], [(.14, -.56), (.26, -.42), (.22, -.28)])}[pose]; ink12(c, S_(P1), 10, t, seed=60); ink12(c, S_(P2), 10, t, seed=61)
    c.new_path(); poly(c, S_(circ12(0, hy, .165))); c.set_source_rgb(*PAPR); c.fill(); wash12(c, S_(circ12(0, hy, .165)), .08, t, 62, edge=.0); ink12(c, S_(circ12(0, hy, .165)), 9, t, seed=63)
    if melt > .3: [ink12(c, S_(circ12(a, hy + b, r, 12)), 5, t, .55 * clamp((melt - .3) * 3), seed=64 + i) for i, (a, b, r) in enumerate(((-.115, .02, .024), (.10, .06, .030), (-.06, .125, .020), (.118, -.03, .016)))]
    lx = look * .03
    if mood == 'happy' and melt < .5: [ink12(c, S_(circ12(k * .058 + lx, hy - .008, .028, 8, math.pi * 1.1, math.pi * 1.9)), 8, t, seed=70 + k) for k in (-1, 1)]
    else: [(poly(c, S_(circ12(k * .058 + lx, hy - .012, .016, 10, ry=.026))), c.set_source_rgb(*INKW), c.fill()) for k in (-1, 1)]
    if m2 < .98:      # the hat of a captain
        a = 1 - m2; dy = .10 * m2; ink12(c, S_([(-.19, hy - .13 + dy), (-.23, hy - .26 + dy), (0, hy - .32 + dy), (.23, hy - .26 + dy), (.19, hy - .13 + dy), (-.19, hy - .13 + dy)]), 9, t, a, seed=80); wash12(c, S_([(-.19, hy - .13 + dy), (-.23, hy - .26 + dy), (0, hy - .32 + dy), (.23, hy - .26 + dy), (.19, hy - .13 + dy)]), .22 * a, t, 81, edge=.3 * a); ink12(c, S_([(-.20, hy - .12 + dy), (0, hy - .075 + dy), (.20, hy - .12 + dy)]), 13, t, a, seed=82); ink12(c, S_([(-.03, hy - .22 + dy), (.03, hy - .22 + dy), (0, hy - .17 + dy), (-.03, hy - .22 + dy)]), 6, t, a, seed=83)
    if melt > .5: q = clamp((melt - .5) * 3); ink12(c, S_(circ12(0, hy - .02, .172, 16, math.pi * 1.06, math.pi * 1.94)), 9, t, q, seed=84); ink12(c, S_([(-.165, hy - .055), (.06, hy - .085), (.27, hy - .06), (.25, hy - .035), (.05, hy - .055)]), 8, t, q, seed=85)
    if m1 < .98:      # and the moustache
        a = 1 - m1; d = .16 * m1; [(wash12(c, S_([(0, hy + .045 + d), (k * .07, hy + .025 + d), (k * .17, hy + .07 + d), (k * .23, hy + .02 + d), (k * .16, hy + .115 + d), (k * .06, hy + .10 + d)]), .55 * a, t, 90 + k, edge=.4 * a), ink12(c, S_([(0, hy + .045 + d), (k * .07, hy + .025 + d), (k * .17, hy + .07 + d), (k * .23, hy + .02 + d), (k * .16, hy + .115 + d), (k * .06, hy + .10 + d), (0, hy + .06 + d)]), 8, t, a, seed=92 + k)) for k in (-1, 1)]
    if melt > .35: q = clamp((melt - .35) * 3); ink12(c, S_(circ12(lx, hy + .115 if mood != 'calm' else hy + .06, .040, 8, *((math.pi * 1.2, math.pi * 1.8) if mood == 'sad' else (math.pi * .2, math.pi * .8)))), 7, t, q, seed=96)
    if 0 < melt < 1.6:      # drops of blue run down
        R = random.Random(7)
        for i in range(12): a = R.uniform(-.22, .22); y0 = hy + R.uniform(-.25, .10); L_ = clamp(melt * 1.4 - R.uniform(0, .5)) * R.uniform(.3, 1.0); (line(c, S_([(a, y0), (a + .004, y0 + L_)]), R.uniform(5, 13), INKP, .55 * (1 - clamp(melt - .9) * 1.5)), disc(c, x + (a + .004) * s, y + (y0 + L_) * s, 8), fillc(c, mix(INKP, INKW, .4), .6 * (1 - clamp(melt - .9) * 1.5))) if L_ > .02 else None
if __name__ == '__main__':
    import sys
    def draw(c, t):
        i = int(t); u = 1.3; c.set_source_rgb(*rgb('4A3A5E')); c.paint()
        if i < 4: page12(c, ('w1', 'w2', 'w3', 'w4')[i], 960, 540, 1.04, rub=1.0)
        elif i == 4: page12(c, 'w1', 960, 540, 1.04, ink=lambda k: clamp(20.4 - k)); hand12(c, *onpage12(960, 540, 1.04, 0, *wordat12('w1', 20, .4)), 190, u)
        elif i == 5: page12(c, 'w1', 960, 540, 1.04, rub=1.0, dark=.62, strip=(560, 330, 1.0))
        elif i == 6: page12(c, 'w4', 960, 540, 1.04, rubseg=lambda k: (1, 0, .6, 0, 0, 0, 0)[k] if k < 7 else 0); thumb12(c, 1000, 400, 130, -.3)
        elif i == 7: page12(c, 'w5', 960, 540, 1.04, rub=1.0)
        elif i == 8: words12(c, WW / 2, WH / 2, .343)
        elif i == 9: words12(c, WW / 2, WH / 2, .343, True, way=47)
        elif i == 10: words12(c, 980, 640, 1.0, True, way=3, lit=3)
        elif i == 11: inkpaper12(c); inkisle12(c, 1150, 800, 520, u); neigh12(c, 480, 960, 700, u)
        elif i == 12: inkpaper12(c); [neigh12(c, 330 + 420 * k, 960, 640, u, 'calm', 'sad' if k > 1 else 'calm', melt=(.0, .4, .75, 1.6)[k]) for k in range(4)]
        elif i == 13: c.set_source_rgb(*rgb('F2CB92')); c.paint(); pen12(c, 200, 300, 900, .1); mitten12(c, 1300, 500, 200, -.2); print12(c, 500, 760, 420)
        elif i == 14: page12(c, 'w7', 960, 540, 1.04, rub=1.0)
        elif i == 15: words12(c, 1200, 620, .9)
    stills(draw, range(16), sys.argv[1], 4, .32)
