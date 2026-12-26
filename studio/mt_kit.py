"""Look for the money tricks channel (sample): flat candy colours, one thick plum outline, everything round, and Penny, a coin on legs who only wants to go home to the wallet."""
import math, random
import cairocffi as cairo
from engine import W, H, FPS, CX, clamp, ease, out_back, out_cubic, lerp, ramp, surface, timeline, render, stills
from rig import rgb, mix
PLUM, WHITE, PINK, YEL, MINT, SKY, COP, COP2, GRN, RED, LILAC = [rgb(x) for x in ('2B1238', 'FFFDF7', 'FF5C93', 'FFD23F', '3DDBB4', '4FB8FF', 'F2935C', 'C9632F', '6CCB5F', 'F0404A', 'B18CFF')]
LW = 11
def path(c, p, r=0):
    """A closed shape with round corners."""
    c.new_path(); n = len(p)
    for i in range(n):
        a, b, d = p[i - 1], p[i], p[(i + 1) % n]; l1, l2 = math.dist(a, b), math.dist(b, d); q = min(r, l1 / 2, l2 / 2); u = (b[0] + (a[0] - b[0]) * q / l1, b[1] + (a[1] - b[1]) * q / l1); v = (b[0] + (d[0] - b[0]) * q / l2, b[1] + (d[1] - b[1]) * q / l2)
        (c.move_to if i == 0 else c.line_to)(*u); c.curve_to(*b, *b, *v)
    c.close_path()
def fill(c, col, lw=LW, line=PLUM):
    c.set_source_rgb(*col); (c.fill_preserve() if lw else c.fill())
    if lw: c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*line); c.set_line_width(lw); c.stroke()
def shape(c, p, col, r=0, lw=LW): path(c, p, r); fill(c, col, lw)
def rbox(c, x, y, w, h, col, r=30, lw=LW, drop=0):
    if drop: path(c, [(x - w / 2 + drop, y - h / 2 + drop), (x + w / 2 + drop, y - h / 2 + drop), (x + w / 2 + drop, y + h / 2 + drop), (x - w / 2 + drop, y + h / 2 + drop)], r); fill(c, PLUM, 0)
    shape(c, [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], col, r, lw)
def circ(c, x, y, r, col, lw=LW, ry=None): c.save(); c.translate(x, y); c.scale(1, (ry or r) / r); c.new_path(); c.arc(0, 0, r, 0, 7); c.restore(); fill(c, col, lw)
def line(c, p, w, col=PLUM): c.new_path(); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
def tube(c, p, w, col): line(c, p, w + LW * 1.7); line(c, p, w, col)
_t, _tc = surface(8, 8)
def width(s, z, f='Bowlby One'): _tc.select_font_face(f, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if f == 'Fredoka' else cairo.FONT_WEIGHT_NORMAL); _tc.set_font_size(z); return _tc.text_extents(s)[4]
def text(c, s, x, y, z, col=WHITE, edge=PLUM, k=1, rot=0, f='Bowlby One', drop=True, maxw=960):
    """Big words. y is their middle."""
    if k <= 0: return
    z = min(z, z * maxw / max(1, width(s, z, f))); c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); c.select_font_face(f, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if f == 'Fredoka' else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(z); w = c.text_extents(s)[4]; c.set_line_join(cairo.LINE_JOIN_ROUND)
    if edge:
        for d in ((z * .07, 0) if drop else (0,)): c.new_path(); c.move_to(-w / 2 + d * .6, z * .36 + d); c.text_path(s); c.set_source_rgb(*edge); c.set_line_width(z * .20); c.stroke_preserve(); c.fill()
    c.new_path(); c.move_to(-w / 2, z * .36); c.text_path(s); c.set_source_rgb(*col); c.fill(); c.restore()
def burst(c, col, col2, t=0, x=CX, y=860, n=14):
    c.set_source_rgb(*col); c.paint(); c.set_source_rgb(*col2)
    for i in range(n): a = t * .12 + 2 * math.pi * i / n; c.new_path(); c.move_to(x, y); c.line_to(x + 2400 * math.cos(a), y + 2400 * math.sin(a)); c.line_to(x + 2400 * math.cos(a + math.pi / n), y + 2400 * math.sin(a + math.pi / n)); c.close_path(); c.fill()
def dots(c, col, col2, t=0, s=120):
    c.set_source_rgb(*col); c.paint(); c.set_source_rgb(*col2); o = (t * 26) % s
    for j in range(-1, int(H / s * 2) + 2):
        for i in range(-1, int(W / s) + 2): c.new_path(); c.arc(i * s + (s / 2 if j % 2 else 0) + o, j * s / 2 + o * .5, s * .13, 0, 7); c.fill()
def eyes(c, x, y, s, look=(0, 0), mood='ok', t=0):
    bl = (t % 2.7) < .10
    for k in (-1, 1):
        ex = x + k * 42 * s
        if mood == 'happy': c.new_path(); c.arc(ex, y + 10 * s, 26 * s, math.pi, 2 * math.pi); c.set_source_rgb(*PLUM); c.set_line_width(12 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); continue
        if bl: line(c, [(ex - 24 * s, y), (ex + 24 * s, y)], 11 * s); continue
        circ(c, ex, y, (40 if mood == 'shock' else 33) * s, WHITE, 8 * s); c.new_path(); c.arc(ex + look[0] * 14 * s, y + look[1] * 14 * s, (12 if mood == 'shock' else 17) * s, 0, 7); c.set_source_rgb(*PLUM); c.fill()
        if mood == 'cross': line(c, [(ex - 34 * s, y - 44 * s + k * 14 * s), (ex + 34 * s, y - 44 * s - k * 14 * s)], 13 * s)
        if mood == 'worry': line(c, [(ex - 28 * s, y - 54 * s - k * 9 * s), (ex + 28 * s, y - 54 * s + k * 9 * s)], 11 * s)
def mouth(c, x, y, s, kind='smile'):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if kind == 'smile': c.new_path(); c.arc(x, y - 10 * s, 34 * s, .35, math.pi - .35); c.set_source_rgb(*PLUM); c.set_line_width(11 * s); c.stroke()
    if kind == 'flat': line(c, [(x - 28 * s, y + 10 * s), (x + 28 * s, y + 10 * s)], 11 * s)
    if kind == 'sad': c.new_path(); c.arc(x, y + 44 * s, 32 * s, math.pi + .4, 2 * math.pi - .4); c.set_source_rgb(*PLUM); c.set_line_width(11 * s); c.stroke()
    if kind == 'o': circ(c, x, y + 16 * s, 22 * s, PLUM, 0, 28 * s)
    if kind == 'open': c.new_path(); c.arc(x, y - 4 * s, 42 * s, 0, math.pi); c.close_path(); fill(c, RED, 9 * s)
def penny(c, x, y, s=1.0, t=0, mood='ok', mth='smile', look=(0, 0), walk=0, armL=20, armR=20, rot=0, helmet=False, squash=0):
    """x, y: the ground between the feet; about 430 high at s = 1. Arm angles: 0 hangs, 90 straight out, 170 up."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * (1 + squash), s * (1 - squash)); b = -10 * abs(math.sin(t * 9)) * (walk > 0); c.translate(0, b)
    for k in (-1, 1):
        q = math.sin(t * 9 + (0 if k > 0 else math.pi)) * 46 * walk; fx = k * 50 + q; fy = -max(0, math.cos(t * 9 + (0 if k > 0 else math.pi))) * 26 * walk; tube(c, [(k * 46, -110), (fx, fy - 18 - b)], 15, COP2); path(c, [(fx - 34, fy - b), (fx - 30, fy - 34 - b), (fx + 34, fy - 34 - b), (fx + 48, fy - b)], 16); fill(c, PINK, 9)
    for k, an in ((-1, armL), (1, armR)): a = math.radians(an); hx, hy = k * 150 + k * math.sin(a) * 120, -235 + math.cos(a) * 120; tube(c, [(k * 140, -235), (k * 150 + k * math.sin(a) * 60 + k * 10, -235 + math.cos(a) * 60 + 8), (hx, hy)], 15, COP2); circ(c, hx, hy, 25, WHITE, 9)
    circ(c, 10, -250, 166, COP2); circ(c, 0, -254, 162, COP); circ(c, 0, -254, 130, COP, 6)
    c.new_path(); c.arc(0, -254, 146, 3.5, 4.5); c.set_source_rgb(*mix(COP, WHITE, .55)); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    eyes(c, 0, -285, 1.0, look, mood, t); mouth(c, 0, -205, 1.0, mth); [circ(c, k * 88, -222, 17, PINK, 0, 12) for k in (-1, 1)]
    if helmet:
        c.save(); c.translate(0, -254); shape(c, [(-20, -250), (150, -190), (196, -20), (120, -80), (60, -150), (-60, -176)], RED, 40); path(c, [(-178, 40), (-172, -90), (-110, -168), (0, -190), (110, -168), (172, -90), (178, 40), (120, 60), (112, -40), (26, -56), (0, 10), (-26, -56), (-112, -40), (-120, 60)], 22); fill(c, YEL); c.restore()
    c.restore()
CAP_Z = 78
def captions(L):
    out = []
    for o in L.values():
        cur = []
        for i, w in enumerate(o.words):
            cur.append(w); full = width(' '.join(q[0] for q in cur), CAP_Z, 'Fredoka'); nx = o.words[i + 1][0] if i + 1 < len(o.words) else None
            if nx is None or w[0][-1] in '.?!:' or full + width(' ' + nx, CAP_Z, 'Fredoka') > 800 or (w[0][-1] == ',' and full > 330): out.append(dict(words=cur, who=o.who)); cur = []
    for i, q in enumerate(out): q['t0'] = q['words'][0][1] - .04; q['t1'] = min(out[i + 1]['words'][0][1] - .04 if i + 1 < len(out) else 1e9, q['words'][-1][2] + .5)
    return out
def draw_caps(c, CH, t, y=1500):
    for q in CH:
        if q['t0'] <= t < q['t1'] and q['who'] == 'narrator':
            ws = q['words']; sp = width(' ', CAP_Z, 'Fredoka'); wd = [width(w[0], CAP_Z, 'Fredoka') for w in ws]; full = sum(wd) + sp * (len(ws) - 1); k = out_back((t - q['t0']) / .12, 1.5); c.save(); c.translate(CX, y); c.scale(.9 + .1 * k, .9 + .1 * k); rbox(c, 0, 0, full + 84, 132, WHITE, 62, 9, 10); x = -full / 2
            for (w, a, b), ww in zip(ws, wd):
                hot = a - .03 <= t < b + .05
                if hot: rbox(c, x + ww / 2, 2, ww + 26, 98, YEL, 34, 0)
                c.select_font_face('Fredoka', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(CAP_Z); c.move_to(x, 27); c.set_source_rgb(*PLUM); c.show_text(w); x += ww + sp
            c.restore(); return
