"""Look of the scary stories channel (sample): no outlines. Night built from soft layers: shapes, blur, fog, one sick yellow light, film grain. Layers are drawn small, blurred and laid over each other."""
import math, random
import numpy as np, cv2, cairocffi as cairo
from engine import W, H, FPS, CX, clamp, ease, out_cubic, lerp, ramp, surface, timeline, render, stills
from rig import rgb, mix
N0, N1, N2, N3, FOG, LAMP, LAMP2, SKIN, SKIND, HAIR, KNIT, RUST = [rgb(x) for x in ('060B11', '101F28', '1E3A45', '33606C', '5B8A90', 'F0BE55', 'C98325', 'C9A892', '4E6468', '0B0E12', '3B5258', '7A3226')]
def curve(c, p, closed=True):
    n = len(p); g = (lambda i: p[i % n]) if closed else (lambda i: p[max(0, min(n - 1, i))]); c.move_to(*p[0])
    for i in range(n if closed else n - 1): a, b, d, e = g(i - 1), g(i), g(i + 1), g(i + 2); c.curve_to(b[0] + (d[0] - a[0]) / 6, b[1] + (d[1] - a[1]) / 6, d[0] - (e[0] - b[0]) / 6, d[1] - (e[1] - b[1]) / 6, *d)
    if closed: c.close_path()
def src(c, col, a=1): c.set_source(col) if isinstance(col, cairo.Pattern) else c.set_source_rgba(*col, a)
def blob(c, p, col, a=1): c.new_path(); curve(c, p); src(c, col, a); c.fill()
def poly(c, p, col, a=1): c.new_path(); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); src(c, col, a); c.fill()
def rect(c, x, y, w, h, col, a=1): c.new_path(); c.rectangle(x, y, w, h); src(c, col, a); c.fill()
def oval(c, x, y, rx, ry, col, a=1): c.save(); c.translate(x, y); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); src(c, col, a); c.fill()
def line(c, p, w, col, a=1, smooth=True): c.new_path(); (curve(c, p, False) if smooth else (c.move_to(*p[0]), [c.line_to(*q) for q in p[1:]])); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); src(c, col, a); c.set_line_width(w); c.stroke()
def taper(c, p, w0, w1, col, a=1):
    """A line that gets thinner: arms and fingers."""
    n = 26; q = []
    for i in range(n + 1):
        u = i / n * (len(p) - 1); k = min(len(p) - 2, int(u)); f = u - k; P = lambda j: p[max(0, min(len(p) - 1, j))]; a0, b, d, e = P(k - 1), P(k), P(k + 1), P(k + 2); q.append(tuple(.5 * (2 * b[m] + (d[m] - a0[m]) * f + (2 * a0[m] - 5 * b[m] + 4 * d[m] - e[m]) * f * f + (3 * b[m] - a0[m] - 3 * d[m] + e[m]) * f ** 3) for m in (0, 1)))
    L_, R_ = [], []
    for i, (x, y) in enumerate(q):
        A, B = q[max(0, i - 1)], q[min(n, i + 1)]; l = math.dist(A, B) or 1; nx, ny = -(B[1] - A[1]) / l, (B[0] - A[0]) / l; w = lerp(w0, w1, i / n) / 2; L_.append((x + nx * w, y + ny * w)); R_.append((x - nx * w, y - ny * w))
    poly(c, L_ + R_[::-1], col, a); oval(c, *q[-1], w1 / 2, w1 / 2, col, a); oval(c, *q[0], w0 / 2, w0 / 2, col, a)
def vgrad(stops, y0=0, y1=H): g = cairo.LinearGradient(0, y0, 0, y1); [g.add_color_stop_rgba(p, *(col if len(col) == 4 else (*col, 1))) for p, col in stops]; return g
def rgrad(x, y, r, col, a=1, inner=0): g = cairo.RadialGradient(x, y, r * inner, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(.4, *col, a * .42); g.add_color_stop_rgba(1, *col, 0); return g
def glow(c, x, y, r, col, a=1): c.new_path(); c.rectangle(x - r, y - r, 2 * r, 2 * r); c.set_source(rgrad(x, y, r, col, a)); c.fill()
_cache = {}
def layer(c, fn, blur=0, s=.5, a=1, key=None, dx=0, dy=0, z=1, zx=CX, zy=H / 2):
    """Draw fn on its own small sheet, blur it, lay it down. key: keep the finished sheet."""
    if key is None or key not in _cache:
        w, h = int(W * s), int(H * s); q = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); x = cairo.Context(q); x.scale(s, s); fn(x); q.flush()
        if blur: b = np.frombuffer(q.get_data(), np.uint8).reshape(h, -1, 4); b[:, :w] = cv2.GaussianBlur(b[:, :w].copy(), (0, 0), blur * s, borderType=cv2.BORDER_REPLICATE); q.mark_dirty()
        if key is not None: _cache[key] = q
    else: q = _cache[key]
    c.save(); c.translate(zx + dx, zy + dy); c.scale(z, z); c.translate(-zx, -zy); c.scale(1 / s, 1 / s); c.set_source_surface(q); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint_with_alpha(a) if a < 1 else c.paint(); c.restore()
def fog(c, t, a=.5, y0=700, y1=1500, col=FOG, sd=1, v=26):
    """Slow banks of fog, brightest between y0 and y1."""
    k = ('fog', sd, y0, y1, col)
    if k not in _cache:
        r = np.random.default_rng(sd); w, h = W // 2, H // 4; f = sum(cv2.resize(r.random((2 ** (o + 1) + 2, 2 ** o + 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) / 1.7 ** o for o in range(1, 6)); f = (f - f.min()) / (f.max() - f.min()); f = np.concatenate([f, f[:, ::-1]], 1); Y = np.linspace(0, H, h)[:, None]; m = np.clip((Y - y0) / 260, 0, 1) * np.clip((y1 - Y) / 260, 0, 1); al = np.clip(f * 1.5 - .35, 0, 1) * m
        q = cairo.ImageSurface(cairo.FORMAT_ARGB32, w * 2, h); b = np.frombuffer(q.get_data(), np.uint8).reshape(h, -1, 4)
        for i, x in enumerate(col[::-1]): b[:, :w * 2, i] = (al * x * 255).astype(np.uint8)
        b[:, :w * 2, 3] = (al * 255).astype(np.uint8); q.mark_dirty(); _cache[k] = q
    q = _cache[k]; o = (t * v) % (2 * W)
    for m in (0, 2 * W): c.save(); c.translate(-o + m, 0); c.scale(2, 4); c.set_source_surface(q); c.paint_with_alpha(a); c.restore()
_post = {}
def post(c, t, dark=0, vig=.70, grain=1.0):
    """Vignette, grain, a light that is never quite still."""
    if not _post:
        Y, X = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32); d = np.hypot((X / (W / 4) - .5) * 1.25, (Y / (H / 4) - .46) * 1.10); al = (np.clip((d - .30) / .46, 0, 1) ** 1.5 * 255).astype(np.uint8); q = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // 4, H // 4); b = np.frombuffer(q.get_data(), np.uint8).reshape(H // 4, -1, 4); b[:, :W // 4, 3] = al; q.mark_dirty(); _post['v'] = q
        for i in range(5):
            r = np.random.default_rng(i); g = r.normal(0, 1, (H // 2, W // 2)).astype(np.float32); g = cv2.GaussianBlur(g, (0, 0), .7) * 1.5; q = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // 2, H // 2); b = np.frombuffer(q.get_data(), np.uint8).reshape(H // 2, -1, 4); al = np.clip(np.abs(g) * 20, 0, 60).astype(np.uint8); b[:, :W // 2, 3] = al
            for k in range(3): b[:, :W // 2, k] = np.where(g > 0, (al * .8).astype(np.uint8), 0)
            q.mark_dirty(); _post[i] = q
    c.save(); c.scale(4, 4); c.set_source_surface(_post['v']); c.paint_with_alpha(vig); c.restore(); c.save(); c.scale(2, 2); c.set_source_surface(_post[int(t * 15) % 5]); c.paint_with_alpha(grain * .75); c.restore()
    if dark > 0: rect(c, 0, 0, W, H, (0, 0, 0), dark)
class Cam:
    """A held breath: the picture drifts a little, always."""
    def __init__(s, c, t, z=1.0, x=CX, y=H / 2, amt=1.0, dx=0, dy=0): s.c = c; s.a = (z * 1.03, x, y, dx + amt * (9 * math.sin(t * .7) + 4 * math.sin(t * 1.9 + 1)), dy + amt * (8 * math.sin(t * .9 + 2) + 5 * math.sin(t * 1.45)))
    def __enter__(s): z, x, y, dx, dy = s.a; s.c.save(); s.c.translate(x + dx, y + dy); s.c.scale(z, z); s.c.translate(-x, -y); return s.c
    def __exit__(s, *q): s.c.restore()
F, Z = 'Lora', 74
_t, _tc = surface(8, 8)
def font(c, z): c.select_font_face(F, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(z)
def width(s, z): font(_tc, z); return _tc.text_extents(s)[4]
def captions(L):
    out = []
    for o in L.values():
        cur = []
        for i, w in enumerate(o.words):
            cur.append(w); full = width(' '.join(q[0] for q in cur), Z); nx = o.words[i + 1][0] if i + 1 < len(o.words) else None
            if nx is None or w[0][-1] in '.?!' or full + width(' ' + nx, Z) > 830 or (w[0][-1] == ',' and full > 260): out.append(dict(words=cur)); cur = []
    for i, q in enumerate(out): q['t0'] = q['words'][0][1] - .04; q['t1'] = min(out[i + 1]['words'][0][1] - .04 if i + 1 < len(out) else 1e9, q['words'][-1][2] + .55)
    return out
def draw_caps(c, CH, t, y=1440):
    """No box: pale words that come up as they are whispered."""
    for q in CH:
        if q['t0'] <= t < q['t1']:
            ws = q['words']; sp = width(' ', Z); wd = [width(w[0], Z) for w in ws]; full = sum(wd) + sp * (len(ws) - 1); x = CX - full / 2; out = clamp((q['t1'] - t) / .15)
            for (w, a, b), ww in zip(ws, wd):
                k = ease((t - a + .08) / .16); font(c, Z)
                for lw, al in ((22, .22), (13, .5), (7, .9)): c.new_path(); c.move_to(x, y); c.text_path(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(.01, .02, .03, al * (.35 + .65 * k) * out); c.set_line_width(lw); c.stroke()
                c.new_path(); c.move_to(x, y); c.text_path(w); c.set_source_rgba(.96, .93, .84, (.22 + .78 * k) * out); c.fill(); x += ww + sp
            return
