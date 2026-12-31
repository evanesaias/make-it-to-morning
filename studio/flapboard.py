"""A split-flap board like in an old station, for any text (new with Long 13). board13(c, x, y, w, cells, ...) draws it with its middle at (x, y), w wide; cells comes from L13_base.cells13(t):
for every cell the letter that leaves, the letter that comes and how far the flap between them has fallen. chip13: one or two cells for the corner of the picture. words13: a finished text without any movement."""
import sys
from polekit import *
CELL, CELLD, FACE = '262B40', '1B1F30', 'FFF0CF'
_gl = {}
def _glyph(ch, h, col, dark):
    """One letter on its dark card, as a small picture: h pixels high."""
    key = (ch, h, col, dark)
    if key not in _gl:
        if len(_gl) > 900: _gl.clear()
        w = int(h * .66); s, c = surface(w, h, True); rr(c, 0, 0, w, h, h * .10); g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgb(0, *mix(rgb(CELL), (1, 1, 1), .07 - dark)); g.add_color_stop_rgb(.49, *mix(rgb(CELL), INK, dark * 2)); g.add_color_stop_rgb(.51, *mix(rgb(CELLD), INK, dark * 2)); g.add_color_stop_rgb(1, *mix(rgb(CELL), INK, .05 + dark)); c.set_source(g); c.fill()
        if ch != ' ':
            c.select_font_face('Lilita One'); size = h * .84; c.set_font_size(size); e = c.text_extents(ch); k = min(1, w * .84 / max(1, e[2])); c.translate(w / 2, h * .5 + size * .335); c.scale(k, 1); c.move_to(-e[0] - e[2] / 2, 0); c.set_source_rgb(*mix(rgb(col), INK, dark)); c.show_text(ch)
        _gl[key] = s
    return _gl[key]
def flap13(c, x, y, h, a, b, u, col=FACE, dark=0.0):
    """One cell, upper left corner at (x, y). a goes, b comes, u: 0..1 the flap between them falls."""
    h = int(h); w = int(h * .66); A_, B_ = _glyph(a, h, col, dark), _glyph(b, h, col, dark); m = h / 2
    def part(s, y0, y1, top=0.0, k=1.0, shade=0.0):
        c.save(); c.translate(x, y + m); c.scale(1, k); c.rectangle(0, y0 - m, w, y1 - y0); c.clip(); c.set_source_surface(s, 0, -m); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint()
        if shade > .01: c.set_source_rgba(0, 0, .04, shade); c.paint()
        c.restore()
    if u >= 1 or a == b: part(B_, 0, h)
    else:
        part(B_, 0, m); part(A_, m, h)
        if u < .5: part(A_, 0, m, k=max(.02, math.cos(u * math.pi)), shade=.45 * u)
        else: part(B_, m, h, k=max(.02, -math.cos(u * math.pi)), shade=.45 * (1 - u))
    c.rectangle(x, y + m - h * .012, w, h * .024); c.set_source_rgba(0, 0, .04, .85); c.fill()
def words13(rows): return [[(ch, ch, 1.0) for ch in r] for r in rows]
def board13(c, x, y, w, cells, lit=1.0, title=True, hot=None, rim=True, glow_=.0, colr=None):
    """The whole board, w wide. lit: how bright its letters are. hot: (row, first column, colour): these cells have another colour. Returns its height."""
    nr, nc = len(cells), len(cells[0]); cw = w * .90 / nc; ch = cw / .70; pad_ = w * .05; ht = ch * 1.16 * nr + pad_ * 1.7 + (w * .075 if title else 0); x0, y0 = x - w / 2, y - ht / 2; dark = 1 - lit
    if glow_ > .02: glow(c, x, y, w * .85, rgb('FFD98A'), glow_)
    if rim: rr(c, x0 - w * .012, y0 - w * .012, w * 1.024, ht + w * .024, w * .030); fs(c, 'B9863C', w * .010); rr(c, x0 + w * .008, y0 + w * .008, w * .984, ht - w * .016, w * .022); fillc(c, mix(rgb('10131F'), (0, 0, .03), .3 * dark)); c.fill()
    yy = y0 + pad_ * .85
    if title:
        text(c, 'DOWNHILL FROM HERE', x, yy + w * .036, w * .046, mix(rgb('FFC23D'), INK, .5 * dark), track=w * .008); yy += w * .075
        for k in (-1, 1): disc(c, x + k * w * .42, yy - w * .055, w * .010); fillc(c, mix(rgb('FFC23D'), INK, .5 * dark))
    for r, row in enumerate(cells):
        for j, (a, b, u) in enumerate(row):
            col = FACE
            if r > 0 and j > 7: col = 'FFD35A'
            if hot and r == hot[0] and j >= hot[1]: col = hot[2]
            if colr: col = colr(r, j) or col
            flap13(c, x0 + pad_ + j * cw + cw * .03, yy + r * ch * 1.16, cw / .70 * 1.0, a, b, u, col, .55 * dark)
    return ht
def chip13(c, cells, x1=W - 44, y=34, a=1.0, hot=0.0):
    """The corner of the picture: GUESTS and the last cell of the board."""
    w = tw('GUESTS', 34) + 34 + 22 + 40 + 24; x0 = x1 - w; rr(c, x0, y, w, 68, 34); c.set_source_rgba(*INK, .80); c.fill(); text(c, 'GUESTS', x0 + 32, y + 46, 34, SUN, align='l'); q = cells; flap13(c, x1 - 24 - 40, y + 6, 56, q[0], q[1], q[2], 'FFF6E9' if hot < .5 else 'FFC23D')
