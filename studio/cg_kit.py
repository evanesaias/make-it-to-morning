"""The look of Crooked Getaway: a night-time ink comic. Black, off-white, one red, and gold only for loot.
There is no grey: everything between black and white is printed dots or hatching. Every thing has a hard light side and a hard shadow side (`ink`).
Each shot is a panel on a black page; panels slide, split and get wiped with ink. Only the frame loop, the timeline and small helpers come from engine.py."""
import math, random, zlib
import numpy as np, cairocffi as cairo
from engine import W, H, FPS, CX, Cam, clamp, ease, out_back, out_cubic, lerp, ramp, surface, blit, timeline, render, stills
from rig import rgb, mix

INK, PAPER, RED, GOLD = rgb('12141A'), rgb('F5F1E8'), rgb('E5383B'), rgb('D9A441')
COAL = rgb('1D2029')          # the page a little lighter than ink, for big quiet areas
_now = [0]                    # drawing number: lines are redrawn 8 times a second and never sit quite still
def seed_of(*a): return zlib.crc32(repr(a).encode())
def dark(col): return sum(col) < 1.0

# ---------- printed dots ----------
_ht = {}
def halftone(c, key, fn, col=PAPER, pitch=15, a=1.0):
    """A whole-picture screen of dots. fn(X, Y) -> 0..1, how much is covered. Kept under `key`, so use another key for another fn."""
    k = (key, tuple(round(x, 3) for x in col), pitch)
    if k not in _ht:
        Y, X = np.mgrid[0:H, 0:W].astype(np.float32); v = np.clip(fn(X, Y), 0, 1); u = (X + Y) * math.pi / pitch / 1.0; q = (X - Y) * math.pi / pitch / 1.0
        th = (np.cos(u) + np.cos(q)) * .25 + .5; m = np.clip((v - (1 - th)) * pitch * .9 + .5, 0, 1); m[v < .02] = 0; al = (m * 255).astype(np.uint8)
        s, _ = surface(W, H, True); s.flush(); b = np.frombuffer(s.get_data(), np.uint8).reshape(H, -1, 4)
        for i, x in enumerate(col[::-1]): b[:, :W, i] = (al * x).astype(np.uint8)
        b[:, :W, 3] = al; s.mark_dirty(); _ht[k] = s
    c.set_source_surface(_ht[k]); c.paint() if a > .995 else c.paint_with_alpha(a)
def pool(c, x, y, r, col=PAPER, core=.35, squash=1.0, top=.85, pitch=15, a=1.0):
    """A pool of lamplight made of dots."""
    halftone(c, ('pool', round(x), round(y), round(r), core, squash, top), lambda X, Y: top * np.clip(1 - (np.hypot(X - x, (Y - y) / squash) / r - core) / (1 - core), 0, 1) ** 1.3, col, pitch, a)
def fall(c, y0, y1, col=PAPER, top=.6, pitch=15, a=1.0): halftone(c, ('fall', y0, y1, top), lambda X, Y: top * np.clip((Y - y0) / (y1 - y0), 0, 1), col, pitch, a)
_pat = {}
def screen(col, kind='dots', k=.5, size=13):
    """A small repeating print: 'dots' or 'hatch'."""
    key = (tuple(round(x, 3) for x in col), kind, k, size)
    if key not in _pat:
        S = size * 4; s, x = surface(S, S, True); x.set_source_rgb(*col)
        if kind == 'dots':
            r = size * math.sqrt(k / math.pi) * .98
            for i in range(-1, 6):
                for j in range(-1, 6):
                    if (i + j) % 2 == 0: x.arc(i * size / 1.0, j * size / 1.0, r * 1.38, 0, 7); x.fill()
        else:
            x.set_line_width(size * k); [(x.move_to(i * size - S, S + 4), x.line_to(i * size + 4, -4), x.stroke()) for i in range(0, 10)]
        p = cairo.SurfacePattern(s); p.set_extend(cairo.EXTEND_REPEAT); _pat[key] = p
    return _pat[key]

# ---------- ink ----------
def curve(c, pts, closed=True):
    """A smooth line through the points."""
    n = len(pts); g = (lambda i: pts[i % n]) if closed else (lambda i: pts[clamp_i(i, n)]); c.move_to(*pts[0])
    for i in range(n if closed else n - 1):
        a, b, d, e = g(i - 1), g(i), g(i + 1), g(i + 2); c.curve_to(b[0] + (d[0] - a[0]) / 6, b[1] + (d[1] - a[1]) / 6, d[0] - (e[0] - b[0]) / 6, d[1] - (e[1] - b[1]) / 6, *d)
    if closed: c.close_path()
def clamp_i(i, n): return max(0, min(n - 1, i))
def poly(c, pts): c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
def wob(pts, j, sd=0):
    if not j: return pts
    r = random.Random(seed_of(len(pts), round(pts[0][0]), sd) + _now[0] % 4 * 977); return [(x + r.uniform(-j, j), y + r.uniform(-j, j)) for x, y in pts]
def ink(c, pts, col=PAPER, smooth=True, d=(-14, -12), lw=5, rim=None, tone=True, j=.8, line=None, path=None):
    """One thing with a light side and a shadow side. d: where the light comes from. rim: a thin light edge so that dark things show on the dark page."""
    q = wob(pts, j) if pts else None; path = path or (lambda: (c.new_path(), curve(c, q) if smooth else poly(c, q))); dk = dark(col); rim = dk if rim is None else rim
    c.save(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if rim: path(); c.set_source_rgb(*PAPER); c.set_line_width(lw * 1.7); c.stroke()
    path(); c.set_source_rgb(*col); c.fill()
    if d and (d[0] or d[1]):
        path(); c.save(); c.clip(); s = -1 if dk else 1
        for k, w in (((1.9, 1), (1, 0)) if tone else ((1, 0),)):
            c.new_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); m = c.get_matrix(); c.rectangle(-9999, -9999, 19998, 19998); c.translate(d[0] * k * s, d[1] * k * s); _sub(c, q, smooth, path); c.set_matrix(m)
            c.set_source(screen(PAPER if dk else INK, 'hatch' if dk else 'dots', .42 if dk else .5, 11)) if w else c.set_source_rgb(*(PAPER if dk else INK)); c.fill()
        c.restore()
    if not dk or line: path(); c.set_source_rgb(*(line or INK)); c.set_line_width(lw); c.stroke()
    c.restore()
def _sub(c, q, smooth, path):
    if q: curve(c, q) if smooth else poly(c, q)
    else:
        p = path.sub if hasattr(path, 'sub') else path; p()
def slab(c, x0, y0, x1, y1, col=PAPER, **k): k.setdefault('smooth', False); ink(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col, **k)
def box(c, x, y, w, h, col=PAPER, rot=0, **k): c.save(); c.translate(x, y); c.rotate(rot); slab(c, -w / 2, -h / 2, w / 2, h / 2, col, **k); c.restore()
def disc(c, x, y, r, col=PAPER, ry=None, n=14, **k): ry = ry or r; k.setdefault('d', (-r * .18, -r * .16)); ink(c, [(x + math.cos(2 * math.pi * i / n) * r, y + math.sin(2 * math.pi * i / n) * ry) for i in range(n)], col, **k)
def flat(c, pts, col, smooth=False, a=1): c.new_path(); (curve if smooth else poly)(c, pts); c.set_source_rgba(*col, a); c.fill()
def rect(c, x0, y0, x1, y1, col, a=1): c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_rgba(*col, a); c.fill()
def tint(c, pts, col=INK, kind='dots', k=.5, size=13, smooth=False): c.new_path(); (curve if smooth else poly)(c, pts); c.set_source(screen(col, kind, k, size)); c.fill()
def dot(c, x, y, r, col, a=1): c.new_path(); c.arc(x, y, max(.1, r), 0, 7); c.set_source_rgba(*col, a); c.fill()
def ring(c, x, y, r, w, col, a=1): c.new_path(); c.arc(x, y, max(.1, r), 0, 7); c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke()
def line(c, pts, w, col=INK, dash=None, smooth=False, a=1):
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_dash(dash or []); c.new_path()
    if smooth: curve(c, pts, False)
    else: c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
    c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke(); c.restore()
def brush(c, pts, w, col=INK, sd=0, ends=(.1, .1)):
    """A brush stroke: thick in the middle, thin at the ends."""
    n = 24; P = along(pts, n); r = random.Random(seed_of(sd, len(pts)) + _now[0] % 3); L_, R_ = [], []
    for i, (x, y) in enumerate(P):
        a, b = P[max(0, i - 1)], P[min(n, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy) or 1; u = i / n; k = w / 2 * (ends[0] + (1 - ends[0]) * min(1, u * 3) ** .7) * (ends[1] + (1 - ends[1]) * min(1, (1 - u) * 3) ** .7) * r.uniform(.9, 1.1); L_.append((x - dy / l * k, y + dx / l * k)); R_.append((x + dy / l * k, y - dx / l * k))
    flat(c, L_ + R_[::-1], col)
def along(pts, n):
    """n + 1 points at even distances on a polyline."""
    d = [0]; [d.append(d[-1] + math.hypot(b[0] - a[0], b[1] - a[1])) for a, b in zip(pts, pts[1:])]; T = d[-1] or 1
    return [(float(np.interp(T * i / n, d, [p[0] for p in pts])), float(np.interp(T * i / n, d, [p[1] for p in pts]))) for i in range(n + 1)]
def trace(c, pts, p, w=14, col=RED, head=True, dash=None):
    """A line that travels over a map or a plan. p: how far it has come."""
    if p <= 0: return pts[0]
    d = [0]; [d.append(d[-1] + math.hypot(b[0] - a[0], b[1] - a[1])) for a, b in zip(pts, pts[1:])]; at = d[-1] * min(1, p); q = [pts[0]]
    for i in range(1, len(pts)):
        if d[i] <= at: q.append(pts[i])
        else: k = (at - d[i - 1]) / (d[i] - d[i - 1]); q.append((lerp(pts[i - 1][0], pts[i][0], k), lerp(pts[i - 1][1], pts[i][1], k))); break
    line(c, q, w + 8, INK); line(c, q, w, col, dash)
    if head: dot(c, *q[-1], w * 1.35, INK); dot(c, *q[-1], w * 1.05, col); dot(c, *q[-1], w * .4, PAPER)
    return q[-1]
def rays(c, x, y, n=18, r0=0, r1=2600, col=RED, a=1, turn=0, k=.5):
    for i in range(n): t = turn + 2 * math.pi * i / n; w = math.pi / n * k; flat(c, [(x + math.cos(t - w) * r0, y + math.sin(t - w) * r0), (x + math.cos(t - w) * r1, y + math.sin(t - w) * r1), (x + math.cos(t + w) * r1, y + math.sin(t + w) * r1), (x + math.cos(t + w) * r0, y + math.sin(t + w) * r0)], col, a=a)
def beam(c, x, y, ang, spread, l, col=PAPER, a=1.0):
    """Torchlight: hard edges, straight out of the lamp."""
    p = [(x, y)] + [(x + math.cos(ang + spread * k) * l, y + math.sin(ang + spread * k) * l) for k in (-.5, -.25, 0, .25, .5)]; flat(c, p, col, a=a); return p

# ---------- lettering ----------
_t, _tc = surface(8, 8)
def width(s, size, font='Anton'): _tc.select_font_face(font); _tc.set_font_size(size); return _tc.text_extents(s)[4]
def put(c, s, x, y, size, col=INK, align='c', font='Special Elite', a=1):
    """Plain letters. y is the baseline. The typewriter is the voice of the file."""
    c.select_font_face(font); c.set_font_size(size); w = c.text_extents(s)[4]; c.move_to(x - (w / 2 if align == 'c' else w if align == 'r' else 0), y); c.set_source_rgba(*col, a); c.show_text(s); return w
def big(c, s, x, y, size, col=PAPER, rot=0, align='c', edge=INK, drop=RED, out=0, k=1.0):
    """Comic lettering with a hard drop shadow. k: how far it has popped in."""
    if k <= 0: return
    c.save(); c.translate(x, y - size * .36); c.rotate(rot); c.scale(k, k); c.translate(0, size * .36); c.select_font_face('Anton'); c.set_font_size(size); c.set_line_join(cairo.LINE_JOIN_ROUND); w = c.text_extents(s)[4]; x0 = -(w / 2 if align == 'c' else w if align == 'r' else 0); o = size * .055
    for dx, dy, cc, st in ([(o, o, drop, size * .09)] if drop else []) + [(0, 0, edge, size * .13)] + ([(0, 0, out, size * .05)] if out else []): c.new_path(); c.move_to(x0 + dx, dy); c.text_path(s); c.set_source_rgb(*cc); c.set_line_width(st); c.stroke_preserve(); c.fill()
    c.new_path(); c.move_to(x0, 0); c.text_path(s); c.set_source_rgb(*col); c.fill(); c.restore()
def label(c, s, x, y, size=46, col=INK, paper=PAPER, rot=0, pad=20, font='Special Elite'):
    """A typed strip from the case file. x, y is its middle."""
    w = width(s, size, font) + pad * 2; h = size * 1.5; c.save(); c.translate(x, y); c.rotate(rot); rect(c, -w / 2 + 8, -h / 2 + 9, w / 2 + 8, h / 2 + 9, INK); slab(c, -w / 2, -h / 2, w / 2, h / 2, paper, d=None, lw=4); put(c, s, 0, size * .30, size, col, font=font); c.restore(); return w
def stamp(c, s, x, y, size=120, col=RED, rot=-.12, k=1.0, frame=True):
    """A rubber stamp. k: 0 is still in the air, 1 is on the paper."""
    if k <= 0: return
    z = lerp(1.9, 1, ease(k)); c.save(); c.translate(x, y); c.rotate(rot); c.scale(z, z); w = width(s, size) + size * .5; h = size * 1.42; c.push_group()
    if frame: c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*col); c.set_line_width(size * .10); c.stroke()
    put(c, s, 0, size * .43, size, col, font='Anton'); r = random.Random(seed_of(s)); c.set_operator(cairo.OPERATOR_DEST_OUT)
    for _ in range(70): c.arc(r.uniform(-w / 2, w / 2), r.uniform(-h / 2, h / 2), r.uniform(.6, 3.4) * size / 110, 0, 7); c.set_source_rgba(0, 0, 0, .85); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(min(1, k * 1.6)); c.restore()

# ---------- captions: a narrator's box, the spoken word in red ----------
CAP_SZ, CAP_W, CAP_AT, CAP_FONT = (50, 1240, 985, 'Archivo Black') if W > H else (66, 860, 1452, 'Archivo Black')
def captions(L):
    out = []
    for o in L.values():
        ph, cur = [], []
        for i, w in enumerate(o.words):
            cur.append(w); full = width(' '.join(q[0] for q in cur), CAP_SZ, CAP_FONT)
            if w[0][-1] in '.?!:' or (w[0][-1] == ',' and full > CAP_W * .30) or i + 1 == len(o.words): ph.append(cur); cur = []
        for p in ph:
            ws = [width(q[0], CAP_SZ, CAP_FONT) for q in p]; sp = width(' ', CAP_SZ, CAP_FONT); tot = lambda a, b: sum(ws[a:b]) + sp * (b - a - 1); n = max(1, math.ceil(tot(0, len(p)) / CAP_W)); best = None
            while best is None:
                def go(a, k):
                    if k == 1: return (tot(a, len(p)), [len(p)]) if tot(a, len(p)) <= CAP_W else None
                    r = [(max(tot(a, b), g[0]), [b] + g[1]) for b in range(a + 1, len(p) - k + 2) if tot(a, b) <= CAP_W for g in (go(b, k - 1),) if g]; return min(r, default=None)
                best = go(0, n); n += 1
            a = 0
            for b in best[1]: out.append(dict(words=p[a:b], key=o.key)); a = b
    for i, ch in enumerate(out): ch['t0'] = ch['words'][0][1] - .04; ch['t1'] = min(out[i + 1]['words'][0][1] - .04 if i + 1 < len(out) else 1e9, ch['words'][-1][2] + .45)
    return out
def draw_captions(c, chunks, t, y=None):
    y = y or CAP_AT
    for ch in chunks:
        if ch['t0'] <= t < ch['t1']:
            ws = ch['words']; sp = width(' ', CAP_SZ, CAP_FONT); wd = [width(w[0], CAP_SZ, CAP_FONT) for w in ws]; full = sum(wd) + sp * (len(ws) - 1); h = CAP_SZ * 1.72; k = ease((t - ch['t0']) / .08); w2 = full / 2 + 32
            c.save(); c.translate(CX, y); c.scale(lerp(.94, 1, k), lerp(.94, 1, k)); rect(c, -w2 + 10, -h / 2 + 12, w2 + 10, h / 2 + 12, INK); rect(c, -w2 - 5, -h / 2 - 5, w2 + 5, h / 2 + 5, INK); rect(c, -w2, -h / 2, w2, h / 2, PAPER); x = -full / 2
            for (w, a, b), ww in zip(ws, wd): put(c, w, x, CAP_SZ * .35, CAP_SZ, RED if a - .03 <= t < b + .06 else INK, 'l', CAP_FONT); x += ww + sp
            c.restore(); return

# ---------- people: hats, coats and hands ----------
def limb(c, x, y, a1, a2, l, w, col, side, skin=PAPER, cuff=None, d=(-7, -6), hand_=True, lw=4):
    """Shoulder to elbow to hand. Angles in degrees: 0 hangs down, 90 points away from the body, 180 up; a2 counts from the upper arm."""
    a, b = math.radians(a1), math.radians(a1 + a2); ex, ey = x + side * math.sin(a) * l, y + math.cos(a) * l; hx, hy = ex + side * math.sin(b) * l, ey + math.cos(b) * l; ux, uy = side * math.sin(b), math.cos(b)
    if hand_:
        px, py = hx + ux * w * .30, hy + uy * w * .30; ink(c, [(px - uy * w * .42, py + ux * w * .42), (px + ux * w * .75 - uy * w * .34, py + uy * w * .75 + ux * w * .34), (px + ux * w * 1.0, py + uy * w * 1.0), (px + ux * w * .72 + uy * w * .36, py + uy * w * .72 - ux * w * .36), (px + uy * w * .42, py - ux * w * .42)], skin, d=d, lw=lw)
    n1, n2 = (math.cos(a), -side * math.sin(a)), (math.cos(b), -side * math.sin(b)); q = lambda p, n, k: (p[0] + n[0] * k, p[1] + n[1] * k); S, E, P = (x, y), (ex, ey), (hx, hy); m = ((n1[0] + n2[0]) / 2, (n1[1] + n2[1]) / 2)
    ink(c, [q(S, n1, w * .62), q(E, m, w * .56), q(P, n2, w * .50), q(P, n2, -w * .50), q(E, m, -w * .56), q(S, n1, -w * .62), (x - side * math.sin(a) * w * .5, y - math.cos(a) * w * .5)], col, d=d, lw=lw)
    if cuff: ink(c, [q(P, n2, w * .54), q((hx - ux * w * .4, hy - uy * w * .4), n2, w * .54), q((hx - ux * w * .4, hy - uy * w * .4), n2, -w * .54), q(P, n2, -w * .54)], cuff, smooth=False, d=None, lw=lw)
    return px if hand_ else hx, py if hand_ else hy
def head(c, x, y, r, hat='fedora', hatcol=INK, band=RED, skin=PAPER, look=0, eyes='slit', tash=False, beard=False, mouth='flat', back=False, hair=INK, tilt=0, specs=False, shadow=None, hair_=None):
    """A head seen from the front, turned a little (look -1..1). Under a brim the face lies in shadow and only the chin catches the light."""
    c.save(); c.translate(x, y); c.rotate(tilt); q = r / 100; k = look * 22 * q; brim = hat in ('fedora', 'bowler', 'top', 'kepi', 'cap'); shadow = (hat in ('fedora', 'top')) if shadow is None else shadow
    slab(c, -34 * q, 60 * q, 34 * q, 150 * q, skin, d=(-10 * q, 0), lw=4 * q)
    if hair_ == 'bun': disc(c, -k * 1.4, -100 * q, 46 * q, hair, d=(-8 * q, -8 * q), lw=4 * q)
    face = [(-80 * q, -50 * q), (-84 * q, 10 * q), (-66 * q, 66 * q), (-24 * q + k * .5, 104 * q), (24 * q + k * .5, 104 * q), (66 * q, 66 * q), (84 * q, 10 * q), (80 * q, -50 * q), (44 * q, -98 * q), (-44 * q, -98 * q)]; ink(c, face, hair if back else skin, d=(-22 * q, -4 * q), lw=5 * q)
    if not back:
        c.save(); c.new_path(); curve(c, face); c.clip()
        if hat in (None, 'none') or hat == 'cap' or hat == 'kepi': pass
        if hair_ or hat is None: flat(c, [(-100 * q, -30 * q), (-74 * q, -34 * q), (-60 * q, -62 * q), (-10 * q + k, -70 * q), (52 * q, -58 * q), (74 * q, -30 * q), (100 * q, -30 * q), (100 * q, -130 * q), (-100 * q, -130 * q)], hair)
        if shadow: flat(c, [(-110 * q, -120 * q), (110 * q, -120 * q), (110 * q, 26 * q), (40 * q + k, 14 * q), (8 * q + k, 34 * q), (-30 * q + k, 12 * q), (-110 * q, 20 * q)], INK)
        c.restore(); ec = PAPER if shadow else INK
        for s in (-1, 1):
            ex = s * 34 * q + k; ey = -8 * q
            if eyes == 'slit': flat(c, [(ex - 17 * q, ey - (2 - s * 5) * q), (ex + 17 * q, ey - (2 + s * 5) * q), (ex + 14 * q, ey + 7 * q), (ex - 14 * q, ey + 7 * q)], ec)
            elif eyes == 'wide': dot(c, ex, ey, 19 * q, PAPER); ring(c, ex, ey, 19 * q, 4 * q, INK); dot(c, ex + look * 7 * q, ey, 8 * q, INK)
            elif eyes == 'shut': line(c, [(ex - 15 * q, ey), (ex, ey + 6 * q), (ex + 15 * q, ey)], 6 * q, ec, smooth=True)
            elif eyes == 'dot': dot(c, ex, ey, 9 * q, ec); line(c, [(ex - 16 * q, ey - 24 * q), (ex + 16 * q, ey - 24 * q)], 7 * q, ec)
            if specs: ring(c, ex, ey, 25 * q, 5 * q, ec)
        line(c, [(k * 1.3 - 4 * q, 0), (k * 1.6 + 13 * q * (1 if look >= 0 else -1), 34 * q), (k * 1.3 - 6 * q, 40 * q)], 5 * q, INK if not shadow else INK)
        mx, my = k * 1.2, 66 * q
        if beard: flat(c, [(-80 * q, 10 * q), (-46 * q, 44 * q), (46 * q, 44 * q), (80 * q, 10 * q), (62 * q, 84 * q), (k, 126 * q), (-62 * q, 84 * q)], hair, True); line(c, [(mx - 16 * q, my + 4 * q), (mx + 16 * q, my + 4 * q)], 6 * q, PAPER)
        elif mouth == 'flat': line(c, [(mx - 20 * q, my), (mx + 20 * q, my)], 6 * q, INK)
        elif mouth == 'smile': line(c, [(mx - 28 * q, my - 8 * q), (mx, my + 6 * q), (mx + 30 * q, my - 12 * q)], 6 * q, INK, smooth=True)
        elif mouth == 'frown': line(c, [(mx - 24 * q, my + 8 * q), (mx, my - 4 * q), (mx + 24 * q, my + 8 * q)], 6 * q, INK, smooth=True)
        elif mouth == 'o': disc(c, mx, my, 12 * q, INK, 15 * q, d=None, rim=False)
        elif mouth == 'talk': ink(c, [(mx - 24 * q, my - 8 * q), (mx + 24 * q, my - 8 * q), (mx + 12 * q, my + 14 * q), (mx - 12 * q, my + 14 * q)], INK, d=None, rim=False)
        if tash: flat(c, [(mx - 46 * q, my - 8 * q), (mx - 18 * q, my - 26 * q), (mx, my - 18 * q), (mx + 18 * q, my - 26 * q), (mx + 46 * q, my - 8 * q), (mx + 16 * q, my - 6 * q), (mx, my - 10 * q), (mx - 16 * q, my - 6 * q)], hair)
        for s in (-1, 1): line(c, [(s * 84 * q, -14 * q), (s * 97 * q, -6 * q), (s * 92 * q, 22 * q), (s * 78 * q, 28 * q)], 5 * q, INK if not dark(skin) else PAPER, smooth=True)
    dd = (-14 * q, -8 * q); lw = 5 * q
    if hat == 'fedora': ink(c, [(-78 * q, -62 * q), (-74 * q, -126 * q), (-44 * q, -170 * q), (-6 * q, -152 * q), (40 * q, -172 * q), (74 * q, -126 * q), (78 * q, -62 * q)], hatcol, d=dd, lw=lw); slab(c, -77 * q, -88 * q, 77 * q, -62 * q, band, d=None, lw=2 * q); ink(c, [(-146 * q, -46 * q), (-80 * q, -68 * q), (80 * q, -68 * q), (146 * q, -50 * q), (90 * q, -34 * q), (0, -28 * q), (-90 * q, -32 * q)], hatcol, d=dd, lw=lw)
    if hat == 'bowler': ink(c, [(-76 * q, -58 * q), (-74 * q, -116 * q), (-40 * q, -156 * q), (40 * q, -156 * q), (74 * q, -116 * q), (76 * q, -58 * q)], hatcol, d=dd, lw=lw); slab(c, -76 * q, -80 * q, 76 * q, -60 * q, band, d=None, lw=2 * q); ink(c, [(-118 * q, -62 * q), (0, -66 * q), (118 * q, -62 * q), (92 * q, -42 * q), (0, -40 * q), (-92 * q, -42 * q)], hatcol, d=dd, lw=lw)
    if hat == 'top': slab(c, -72 * q, -240 * q, 72 * q, -60 * q, hatcol, d=dd, lw=lw); slab(c, -72 * q, -92 * q, 72 * q, -62 * q, band, d=None, lw=2 * q); ink(c, [(-128 * q, -60 * q), (0, -66 * q), (128 * q, -60 * q), (94 * q, -40 * q), (0, -36 * q), (-94 * q, -40 * q)], hatcol, d=dd, lw=lw)
    if hat == 'cap': ink(c, [(-90 * q, -50 * q), (-96 * q, -96 * q), (-50 * q, -134 * q), (40 * q, -132 * q), (100 * q, -98 * q), (92 * q, -54 * q)], hatcol, d=dd, lw=lw); ink(c, [(-60 * q + k, -58 * q), (60 * q + k, -58 * q), (90 * q + k * 2, -34 * q), (0 + k * 2, -26 * q), (-90 * q + k * 2, -34 * q)], hatcol, d=dd, lw=lw)
    if hat == 'kepi': slab(c, -78 * q, -142 * q, 78 * q, -54 * q, hatcol, d=dd, lw=lw); slab(c, -78 * q, -76 * q, 78 * q, -56 * q, band, d=None, lw=2 * q); ink(c, [(-66 * q + k, -56 * q), (66 * q + k, -56 * q), (72 * q + k, -34 * q), (0 + k, -26 * q), (-72 * q + k, -34 * q)], hatcol, d=dd, lw=lw)
    if hat == 'lady': ink(c, [(-150 * q, -56 * q), (-70 * q, -92 * q), (-40 * q, -140 * q), (60 * q, -136 * q), (84 * q, -92 * q), (156 * q, -60 * q), (60 * q, -40 * q), (-60 * q, -40 * q)], hatcol, d=dd, lw=lw); brush(c, [(40 * q, -96 * q), (110 * q, -170 * q), (176 * q, -160 * q)], 34 * q, band)
    c.restore()
def person(c, x, y, s, coat=INK, legs=INK, hat='fedora', armL=(10, 6), armR=(10, 6), lean=0, flip=False, walk=0, belt=True, collar=True, long_=True, skin=PAPER, tie=None, cuff=None, dress=False, back=False, bag=False, buttons=False, top=True, **f):
    """x, y: the ground between the feet, s: height. armL is the arm on the left of the picture. Gives back the places of both hands."""
    c.save(); c.translate(x, y); c.rotate(lean); c.scale(-1 if flip else 1, 1); q = s / 1000; d = (-16 * q, -10 * q); lw = max(2.5, 6 * q)
    if dress: ink(c, [(-90 * q, -520 * q), (90 * q, -520 * q), (170 * q, -40 * q), (150 * q, 0), (-150 * q, 0), (-170 * q, -40 * q)], coat, d=d, lw=lw)
    else:
        for k in (-1, 1):
            fx, kx = k * 60 * q + walk * k * 90 * q, k * 54 * q + walk * k * 34 * q; ink(c, [(k * 46 * q - 46 * q, -430 * q), (k * 46 * q + 46 * q, -430 * q), (kx + 40 * q, -210 * q), (fx + 32 * q, -22 * q), (fx - 34 * q, -22 * q), (kx - 42 * q, -210 * q)], legs, d=d, lw=lw); ink(c, [(fx - 38 * q, 0), (fx - 40 * q, -34 * q), (fx + 16 * q, -42 * q), (fx + 74 * q, -14 * q), (fx + 76 * q, 0)], INK, d=(-6 * q, -8 * q), lw=lw)
    hl = limb(c, -122 * q, -650 * q, *armL, 172 * q, 78 * q, coat, -1, skin, cuff, d=(-10 * q, -8 * q), lw=lw)
    hem = -285 * q if long_ else -400 * q; wa = 112 if belt else 134; ink(c, [(-60 * q, -728 * q), (-148 * q, -690 * q), (-142 * q, -520 * q), (-wa * q, -440 * q), (-150 * q if long_ else -120 * q, hem), (0, hem + 16 * q), (150 * q if long_ else 120 * q, hem), (wa * q, -440 * q), (142 * q, -520 * q), (148 * q, -690 * q), (60 * q, -728 * q)], coat, d=d, lw=lw) if not dress else ink(c, [(-50 * q, -728 * q), (-120 * q, -690 * q), (-84 * q, -500 * q), (84 * q, -500 * q), (120 * q, -690 * q), (50 * q, -728 * q)], coat, d=d, lw=lw)
    o = INK if not dark(coat) else PAPER
    if not back:
        if tie is not None: flat(c, [(-44 * q, -728 * q), (44 * q, -728 * q), (0, -560 * q)], PAPER); line(c, [(-46 * q, -728 * q), (0, -556 * q), (46 * q, -728 * q)], lw * .8, INK); flat(c, [(-14 * q, -716 * q), (14 * q, -716 * q), (20 * q, -600 * q), (0, -568 * q), (-20 * q, -600 * q)], tie)
        elif not dress: line(c, [(0, -700 * q), (6 * q, hem + 10 * q)], lw * .8, o)
        if buttons: [dot(c, 26 * q, (-640 + 70 * i) * q, 9 * q, o) for i in range(5)]
        if belt and not dress: slab(c, -114 * q, -468 * q, 114 * q, -426 * q, coat, d=None, rim=dark(coat), lw=lw * .8); box(c, 10 * q, -447 * q, 46 * q, 52 * q, o, d=None, lw=lw * .7, rim=False)
    head(c, 0, -838 * q, 96 * q, hat=hat, skin=skin, back=back, **f)
    if collar and not dress:
        for k in (-1, 1): ink(c, [(k * 8 * q, -690 * q), (k * 78 * q, -742 * q), (k * 92 * q, -800 * q), (k * 116 * q, -720 * q), (k * 70 * q, -640 * q)], coat, smooth=False, d=(-8 * q, -6 * q), lw=lw)
    hr = limb(c, 122 * q, -650 * q, *armR, 172 * q, 78 * q, coat, 1, skin, cuff, d=(-10 * q, -8 * q), lw=lw)
    if bag: line(c, [(hr[0] - 50 * q, hr[1] + 60 * q), (hr[0], hr[1] + 14 * q), (hr[0] + 50 * q, hr[1] + 60 * q)], 14 * q, INK); slab(c, hr[0] - 100 * q, hr[1] + 56 * q, hr[0] + 100 * q, hr[1] + 176 * q, INK, d=(-10 * q, -8 * q), lw=lw)
    m = c.get_matrix(); c.restore(); inv = c.get_matrix(); inv.invert(); P = lambda p: inv.transform_point(*m.transform_point(*p)); return P(hl), P(hr)
def finger(c, pts, w, skin=PAPER, lw=6):
    line(c, pts, w + lw * 2, INK, smooth=len(pts) > 2); line(c, pts, w, skin, smooth=len(pts) > 2)
def hand(c, x, y, s, rot=0, pose='grip', sleeve=INK, cuff=None, flip=False, skin=PAPER):
    """A big hand that comes in from below (turn it with rot). pose: 'grip' around something at (x, y), 'point' upward, 'flat' (palm up), 'pinch'. (x, y) is what it holds or touches."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(-s if flip else s, s)
    def arm(dy=0): ink(c, [(-78, 250 + dy), (78, 250 + dy), (110, 900 + dy), (-110, 900 + dy)], sleeve, smooth=False, d=(-20, 0), lw=7); (slab(c, -88, 222 + dy, 88, 280 + dy, cuff or PAPER, d=(-14, 0), lw=7))
    if pose == 'point':
        arm(140); ink(c, [(-70, 190), (-84, 300), (-60, 380), (62, 380), (88, 290), (74, 180), (0, 160)], skin, d=(-16, -8), lw=7); [finger(c, [(26 + 26 * i, 200 + 14 * i), (30 + 24 * i, 262 + 8 * i)], 34, skin) for i in (1, 0)]; finger(c, [(-36, 230), (-22, 110), (0, 22)], 44, skin); finger(c, [(-66, 300), (-18, 262), (24, 262)], 38, skin)
    if pose in ('grip', 'pinch'):
        arm(); ink(c, [(-64, 60), (-88, 170), (-66, 250), (66, 250), (90, 160), (72, 50), (0, 30)], skin, d=(-16, -8), lw=7)
        if pose == 'grip': [finger(c, [(84 - 6 * i, 40 + 44 * i), (20, 18 + 44 * i), (-36, 30 + 44 * i)], 38, skin) for i in range(4)]; finger(c, [(-76, 150), (-74, 60), (-30, 6)], 42, skin)
        else: [finger(c, [(66 - 10 * i, 90 + 30 * i), (62 - 12 * i, 20 + 30 * i), (10, -4 + 26 * i)], 36, skin) for i in (2, 1, 0)]; finger(c, [(-66, 160), (-64, 60), (-10, 6)], 40, skin)
    if pose == 'flat':
        arm(40); ink(c, [(-150, 40), (-80, 30), (60, 34), (120, 60), (90, 200), (70, 290), (-66, 290), (-86, 180)], skin, d=(-16, -8), lw=7); [finger(c, [(-60 + 10 * i, 60 + 24 * i), (-190 + 16 * i, 26 + 26 * i)], 34, skin) for i in range(3)]; finger(c, [(70, 120), (130, 40), (190, 10)], 40, skin)
    c.restore()

# ---------- things for any case ----------
def tag(c, x, y, n, s=1.0, rot=0, name=None, col=RED):
    """An evidence tag on a string. x, y: where the string hangs."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); line(c, [(0, 0), (-10, 40), (0, 84)], 5, PAPER, smooth=True); line(c, [(0, 0), (10, 36), (0, 84)], 5, PAPER, smooth=True); ink(c, [(-34, 60), (34, 60), (84, 116), (84, 330), (-84, 330), (-84, 116)], PAPER, smooth=False, d=(-10, -8), lw=6); dot(c, 0, 94, 13, INK); put(c, str(n), 0, 292, 170, col, font='Anton'); c.restore()
def magnifier(c, x, y, r, fn, rot=.7, col=INK):
    """The mark of the channel, once in a video: whatever fn draws is seen through the glass."""
    c.save(); c.translate(x, y); c.rotate(rot); slab(c, -r * .12, r * 1.0, r * .12, r * 1.35, GOLD, d=(-6, 0)); ink(c, [(-r * .17, r * 1.3), (r * .17, r * 1.3), (r * .2, r * 2.3), (0, r * 2.4), (-r * .2, r * 2.3)], RED, d=(-r * .08, 0), lw=7); c.restore()
    dot(c, x, y, r * 1.14, INK); c.save(); c.new_path(); c.arc(x, y, r, 0, 7); c.clip(); fn(); c.restore(); ring(c, x, y, r * 1.06, r * .13, INK); ring(c, x, y, r * 1.14, 7, PAPER); ring(c, x, y, r * .99, 6, PAPER); c.new_path(); c.arc(x, y, r * .84, 3.5, 4.3); c.set_source_rgba(*PAPER, .9); c.set_line_width(r * .05); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def fingerprint(c, x, y, s, col=INK, w=9, p=1.0, rot=0):
    """Loops and ridges of nobody in particular."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s * 1.32); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col); c.set_line_width(w); r = random.Random(11)
    for i in range(1, 11):
        if i / 10 > p + .05: break
        R = i * 17; g0 = r.uniform(.1, .5)
        for a0, a1 in ((math.pi * .92 - .05 * i, math.pi * 1.5 - .1), (math.pi * 1.5 + .08 * (i % 3), math.pi * 2.08 + .05 * i)): c.new_path(); c.save(); c.translate(0, -8 + i * 1.5); c.arc(0, 0, R, a0 + g0 * .3, a1 - (g0 * .3 if i % 2 else 0)); c.restore(); c.stroke()
        if i > 2: c.new_path(); c.arc(-4, R * .20, R * .93, .30 + .02 * i, math.pi - .34 - .02 * i); c.stroke()
    c.restore()
def sheet(c, x, y, w, h, rot=0, col=PAPER, fold=False):
    """A sheet from the file with its shadow."""
    c.save(); c.translate(x, y); c.rotate(rot); rect(c, -w / 2 + 18, -h / 2 + 20, w / 2 + 18, h / 2 + 20, INK); slab(c, -w / 2, -h / 2, w / 2, h / 2, col, d=None, lw=6)
    if fold: line(c, [(-w / 2, 0), (w / 2, 0)], 3, INK, a=.35)
    c.restore()
def typed_lines(c, x, y, w, n, gap=40, h=9, col=INK, sd=1, a=.8):
    r = random.Random(sd); [rect(c, x, y + i * gap, x + w * r.uniform(.55, 1), y + i * gap + h, col, a) for i in range(n)]
def roofs(c, y, sd=1, lit_=.35, col=INK, h=(120, 260), paris=True):
    """A row of houses at night."""
    r = random.Random(sd); x = -40
    while x < W + 40:
        w = r.uniform(130, 230); hh = r.uniform(*h); t = y - hh
        ink(c, [(x, H + 60), (x, t), (x + 26, t - 74), (x + w - 26, t - 74), (x + w, t), (x + w, H + 60)] if paris else [(x, H + 60), (x, t), (x + w, t), (x + w, H + 60)], col, smooth=False, d=(-10, -8), lw=4, tone=False)
        if paris: cx = x + r.uniform(.3, .7) * w; slab(c, cx - 22, t - 130, cx + 22, t - 70, col, d=(-6, 0), lw=4); [slab(c, cx + k, t - 152, cx + k + 12, t - 128, RED if r.random() < .5 else col, d=None, lw=3) for k in (-18, 6)]
        for i in range(int(w // 58)):
            for jn in range(int((H - t) // 92)):
                if r.random() < lit_: rect(c, x + 22 + i * 56, t + 26 + jn * 92, x + 48 + i * 56, t + 74 + jn * 92, PAPER)
        x += w + r.uniform(-4, 6)
def moon(c, x, y, r): dot(c, x, y, r, PAPER); c.save(); c.new_path(); c.arc(x, y, r, 0, 7); c.clip(); c.set_source(screen(INK, 'dots', .35, 13)); c.rectangle(x + r * .1, y - r, r, 2 * r); c.fill(); c.restore()
def boards(c, y, col=PAPER, n=9, x=CX): [line(c, [(x + (i - n / 2) * 90, y), (x + (i - n / 2) * 330, H + 20)], 4, col) for i in range(n + 1)]
def bricks(c, x0, y0, x1, y1, col=PAPER, sd=3, k=.28, a=1):
    r = random.Random(sd); j = 0; y = y0
    while y < y1:
        x = x0 - (45 if j % 2 else 0)
        while x < x1:
            if r.random() < k: line(c, [(max(x0, x + 6), y), (min(x1, x + 84), y), (min(x1, x + 84), min(y1, y + 34))], 4, col, a=a)
            x += 90
        y += 42; j += 1

# ---------- the page ----------
def quad(i, m=30, sk=16):
    r = random.Random(100 + i); q = lambda: r.uniform(0, sk); return [(m + q(), m + q()), (W - m - q(), m + q()), (W - m - q(), H - m - q()), (m + q(), H - m - q())]
def panel(c, pts, fn, lw=9, col=PAPER):
    c.save(); c.new_path(); poly(c, pts); c.clip(); c.set_source_rgb(*INK); c.paint(); fn(); c.restore(); c.save(); c.set_line_join(cairo.LINE_JOIN_MITER); c.new_path(); poly(c, pts); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke(); c.restore()
_wipe = {}
def splash(c, u, sd=0):
    """A brush full of ink runs over the page. u 0..1: covers at .5, gone at 1."""
    r = random.Random(sd); n = 7
    for i in range(n):
        y = H * (i + .5) / n; k = clamp(u * 1.5 - r.uniform(0, .35)); a, b = (lerp(-300, W + 300, ease(clamp(k * 2 - 1))), lerp(-300, W + 300, ease(clamp(k * 2)))); h = H / n * .66
        if b > a + 5: flat(c, [(a - r.uniform(0, 90), y - h), (b, y - h * .9), (b + r.uniform(40, 160), y - h * .2), (b + r.uniform(0, 60), y + h * .5), (b, y + h), (a, y + h), (a + r.uniform(30, 120), y)], INK)
_dust = []
def dust(c):
    """Bad printing: a few specks of paper in the black and of ink in the white."""
    if not _dust:
        for k in range(3):
            s, x = surface(W, H, True); r = random.Random(70 + k)
            for _ in range(520): x.arc(r.uniform(0, W), r.uniform(0, H), r.uniform(.5, 1.7), 0, 7); x.set_source_rgba(*(PAPER if r.random() < .6 else INK), r.uniform(.25, .7)); x.fill()
            _dust.append(s)
    c.set_source_surface(_dust[_now[0] // 2 % 3]); c.paint()
class Show:
    """Puts a video together. shots = [(start, function(c, t, u, d))]; turns = {name of a shot: 'left', 'right', 'up', 'down' or 'ink'}: how it comes in (others are plain cuts); bare = shots that draw their own panels."""
    def __init__(s, shots, total, chunks, turns={}, bare=(), cap_y={}, hide=()):
        s.SHOTS = [(round(a * FPS) / FPS, f) for a, f in shots]; s.SHOTS[0] = (0.0, shots[0][1]); s.TOTAL = total; s.STARTS = [a for a, _ in s.SHOTS] + [total]; s.chunks, s.turns, s.bare, s.cap_y, s.hide = chunks, turns, bare, cap_y, hide
    def one(s, c, i, t):
        a, b = s.STARTS[i], s.STARTS[i + 1]; f = s.SHOTS[i][1]; go = lambda: f(c, t - a, clamp((t - a) / (b - a)), b - a); c.save()
        if f.__name__ in s.bare: go()
        else: panel(c, quad(i), go)
        c.restore()
    def draw(s, c, t):
        _now[0] = int(t * 8 + 1e-6); i = max(k for k, a in enumerate(s.STARTS[:-1]) if a <= t + 1e-4); a = s.STARTS[i]; nm = s.SHOTS[i][1].__name__; w = s.turns.get(nm); c.set_source_rgb(*INK); c.paint()
        if w in ('left', 'right', 'up', 'down') and i and t - a < .26:
            k = out_cubic((t - a + 1 / FPS) / .27); dx, dy = dict(left=(1, 0), right=(-1, 0), up=(0, 1), down=(0, -1))[w]
            c.save(); c.translate(-dx * W * k, -dy * H * k); s.one(c, i - 1, a - .01); c.restore(); c.save(); c.translate(dx * W * (1 - k), dy * H * (1 - k)); s.one(c, i, t); c.restore()
        elif w == 'ink' and i and t - a < .30:
            k = (t - a) / .30; s.one(c, i - 1 if k < .42 else i, a - .01 if k < .42 else t); splash(c, k, i)
        else: s.one(c, i, t)
        dust(c)
        if nm not in s.hide: draw_captions(c, s.chunks, t, s.cap_y.get(nm))
def main(E, name):
    """What every video file can do: info | sheet all|0,3 [.2,.6] | render out.mp4 [t0 t1]"""
    import sys, os
    m = sys.argv[1]; tmp = os.environ.get('CG_TMP', '/tmp')
    if m == 'info': print('TOTAL', E['TOTAL']); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(E['SHOTS'], E['STARTS'][1:]))]
    if m == 'sheet':
        w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.65]; S = E['STARTS']; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(E['SHOTS'])); n = len(ids) * len(w); stills(E['draw'], [S[i] + (S[i + 1] - S[i]) * q for i in ids for q in w], f'{tmp}/{name}.jpg', 7 if n > 8 else 4, .30 if n > 8 else .45)
    if m == 'render': render(E['draw'], E['TOTAL'], sys.argv[2], *(float(x) for x in sys.argv[3:5]))
