"""A cave with real light in it (Long 11). A place is painted once, in daylight colours, on four sheets at the same time: colour, distance, shape (what bulges toward us) and lines.
After that every frame is only light: lamps with a place in the room (`lamp11`), whose light falls on every bump and stops in steps like in a comic, and sounds (`pulse11`), rings that run through the room as far as it really is and make the lines glow.
    R = Room11('big', 2600, 1300, paint)              paint(p): p.rock, p.stal, p.mite, p.floor ... draw on all four sheets
    show11(c, R, cam, lamps, pulses, amb, actors)     cam = (x, y, zoom): that point of the room is in the middle of the picture
A sound of 1 travels at V11 pixels a second. Use after `import widescreen`."""
import numpy as np, cv2, functools
from polekit import *
cv2.setNumThreads(1)
V11 = 1500.0                 # how fast a sound runs through the picture
ZR = 1500.0                  # how far away the farthest wall is, in pixels
HB = 120.0                   # how far the roundest thing comes toward us
Q2 = 2                       # the light is worked out on every second pixel
MEM = 1150.0                 # how long a line remembers a sound (in pixels the ring has gone on)
_K5 = np.ones((3, 3), np.uint8)
RK = ('F0C49A', 'D9A07A', 'B87A66', '8E5A5C', '64405A', '3E2A48')      # rock, light to dark
FLOW = ('FFE9C6', 'F2CFA0', 'D9A67E')                                  # stone that water has made: smooth and pale
_rng = np.random.default_rng(11)
@functools.lru_cache(8)
def _noise(w, h, seed=1, base=90, oct=4):
    """Bumps of rock, -1..1."""
    r = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); a = 1.0; s = base; tot = 0
    for _ in range(oct):
        q = r.normal(0, 1, (int(h / s) + 4, int(w / s) + 4)).astype(np.float32); q = cv2.resize(q, (int(q.shape[1] * s), int(q.shape[0] * s)), interpolation=cv2.INTER_CUBIC)[:h, :w]; out += a * q; tot += a; a *= .55; s = max(4, s / 2.1)
    return out / tot
class Painter:
    """Draws on four sheets at once. z: 0 is right in front of us, 1 is the far wall. bul: how round it is, 0..1."""
    def __init__(s, w, h):
        s.w, s.h = w, h; s.S = [surface(w, h) for _ in range(5)]; s.A, s.D, s.B, s.L, s.R = [q[1] for q in s.S]; s.D.set_source_rgb(1, 1, 1); s.D.paint(); s.B.set_source_rgb(0, 0, 0); s.B.paint(); s.L.set_source_rgb(0, 0, 0); s.L.paint(); s.R.set_source_rgb(.5, .5, .5); s.R.paint(); s.D.set_antialias(cairo.ANTIALIAS_NONE); s.ink = rgb('2A1830')
    def shape(s, path, col, z, bul=None, lw=6.0, rough=.5, glowline=1.0, grad_=None, ink=None):
        """path(c) lays the outline. col: a colour or [(position, colour)] from top to bottom. bul: ('x', x0, x1, k) a standing roll, ('y', y0, y1, k) a lying one, ('o', x, y, r, k) a dome, ('up', y0, y1, k) a floor that faces up, ('down', y0, y1, k) a ceiling, None flat."""
        c = s.A; path(c)
        if isinstance(col, (list, tuple)) and len(col) and isinstance(col[0], (list, tuple)):
            x0, y0, x1, y1 = c.path_extents(); g = cairo.LinearGradient(*(grad_ or (0, y0, 0, y1))); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in col]; c.set_source(g)
        else: c.set_source_rgb(*(rgb(col) if isinstance(col, str) else col))
        if lw > 0: c.fill_preserve(); c.set_source_rgb(*(rgb(ink) if ink else s.ink)); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        else: c.fill()
        path(s.D); s.D.set_source_rgb(z, z, z); s.D.fill(); path(s.R); s.R.set_source_rgb(rough, rough, rough); s.R.fill(); path(s.B); s._bul(bul); s.B.fill()
        path(s.L); s.L.set_source_rgb(0, 0, 0); s.L.fill()
        if lw > 0 and glowline > 0: path(s.L); s.L.set_source_rgb(glowline, glowline, glowline); s.L.set_line_width(max(4.0, lw * .95)); s.L.set_line_join(cairo.LINE_JOIN_ROUND); s.L.set_line_cap(cairo.LINE_CAP_ROUND); s.L.stroke()
    def _bul(s, b):
        c = s.B
        if b is None: c.set_source_rgb(.0, .0, .0); return
        k = b[-1]; roll = [(0, 0), (.06, .47), (.16, .73), (.30, .92), (.5, 1), (.70, .92), (.84, .73), (.94, .47), (1, 0)]
        if b[0] in 'xy' and len(b[0]) == 1: g = cairo.LinearGradient(b[1], 0, b[2], 0) if b[0] == 'x' else cairo.LinearGradient(0, b[1], 0, b[2]); [g.add_color_stop_rgb(p, v * k, v * k, v * k) for p, v in roll]
        elif b[0] == 'o': g = cairo.RadialGradient(b[1], b[2], 0, b[1], b[2], b[3]); [g.add_color_stop_rgb(p, *(3 * (math.sqrt(max(0, 1 - p * p)) * k,))) for p in (0, .2, .4, .55, .7, .8, .88, .94, 1)]
        elif b[0] == 'up': g = cairo.LinearGradient(0, b[1], 0, b[2]); g.add_color_stop_rgb(0, 0, 0, 0); g.add_color_stop_rgb(1, k, k, k)
        else: g = cairo.LinearGradient(0, b[1], 0, b[2]); g.add_color_stop_rgb(0, k, k, k); g.add_color_stop_rgb(1, 0, 0, 0)
        c.set_source(g)
    def mark(s, P, w, col, a=1.0, gl=.0, close=False):
        """A line that is only painted on. gl: how much a sound sees of it."""
        line(s.A, P, w, rgb(col) if isinstance(col, str) else col, a)
        if gl > 0: line(s.L, P, max(2.4, w * .8), (gl, gl, gl))
    def blob(s, x, y, a, b, col, al=1.0, rot=0.0): oval(s.A, x, y, a, b, rot); fillc(s.A, col, al)
    def relief(s, x, y, r, k, z=None):
        """A soft dent or bump in what is there."""
        c = s.B; c.save(); c.set_operator(cairo.OPERATOR_ADD if k > 0 else cairo.OPERATOR_DARKEN); g = cairo.RadialGradient(x, y, 0, x, y, r); q = abs(k); g.add_color_stop_rgba(0, q, q, q, 1); g.add_color_stop_rgba(1, 0, 0, 0, 1 if k > 0 else 0); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill(); c.restore()
    # ---------------- stone ----------------
    def stal(s, x, y, w, h, z, col=None, seed=0, lw=6.0, drips=True, rough=.25, bend=0.0):
        """Hangs from (x, y)."""
        R = random.Random(seed * 7 + 1); col = col or [(0, RK[2]), (.35, FLOW[2]), (1, FLOW[0])]; n = 5; Lp, Rp = [], []
        for i in range(n + 1): u = i / n; ww = w * .5 * (1 - u) ** .72 * (1 + .10 * R.uniform(-1, 1) * (0 < i < n)); xx = x + bend * u * u; Lp.append((xx - ww, y + h * u)); Rp.append((xx + ww, y + h * u))
        def path(c):
            c.new_path(); c.move_to(x - w * .72, y - 14); c.curve_to(x - w * .52, y, *Lp[0], Lp[1][0], Lp[1][1])
            for a, b in zip(Lp[1:], Lp[2:]): m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); c.curve_to(*a, *m, *b)
            for a, b in zip(Rp[::-1], Rp[::-1][1:-1]): m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); c.curve_to(*a, *m, *b)
            c.curve_to(*Rp[0], x + w * .52, y, x + w * .72, y - 14); c.close_path()
        s.shape(path, col, z, ('x', x - w * .5, x + w * .5, min(1, w / 2 / HB)), lw, rough)
        for i in range(2 if w > 40 else 1): u = R.uniform(.12, .5); q = R.uniform(-.24, .24) * w; s.mark([(x + q, y + h * u * .3), (x + q * .7 + bend * .3, y + h * (u + .22))], max(2, w * .035), RK[3], .45)
        return (x + bend, y + h)
    def mite(s, x, y, w, h, z, col=None, seed=0, lw=6.0, rough=.3, top=.34):
        """Stands on (x, y)."""
        R = random.Random(seed * 5 + 2); col = col or [(0, FLOW[0]), (.5, FLOW[2]), (1, RK[2])]; t = w * top
        j = [R.uniform(-.05, .05) * w for _ in range(6)]
        def path(c):
            c.new_path(); c.move_to(x - w * .62, y + 10); c.curve_to(x - w * .50, y - h * .05, x - w * .44 + j[0], y - h * .22, x - w * .36 + j[1], y - h * .46); c.curve_to(x - w * .32 + j[2], y - h * .70, x - t * .62, y - h * .84, x - t * .5, y - h * .94); c.curve_to(x - t * .30, y - h * 1.02, x + t * .30, y - h * 1.02, x + t * .5, y - h * .94)
            c.curve_to(x + t * .62, y - h * .84, x + w * .32 + j[3], y - h * .70, x + w * .36 + j[4], y - h * .46); c.curve_to(x + w * .44 + j[5], y - h * .22, x + w * .50, y - h * .05, x + w * .62, y + 10); c.close_path()
        s.shape(path, col, z, ('x', x - w * .5, x + w * .5, min(1, w / 2 / HB)), lw, rough)
        for i in range(3): u = .22 + .22 * i + R.uniform(-.05, .05); ww = w * lerp(.40, .20, u) * .8; s.A.new_path(); s.A.move_to(x - ww, y - h * u); s.A.curve_to(x - ww * .4, y - h * u + w * .07, x + ww * .4, y - h * u + w * .07, x + ww, y - h * u); s.A.set_source_rgba(*rgb(RK[3]), .40); s.A.set_line_width(max(2, w * .03)); s.A.stroke()
        return (x, y - h)
    def column(s, x, y0, y1, w, z, seed=0, lw=6.0):
        s.stal(x, y0, w * 1.05, (y1 - y0) * .62, z + .004, seed=seed, lw=lw); s.mite(x, y1, w * 1.2, (y1 - y0) * .60, z, seed=seed + 3, lw=lw, top=.5)
    def rough_edge(s, P, amp, seed=0, step=34):
        """A line between points that looks like broken rock."""
        R = random.Random(seed); out = []
        for (x0, y0), (x1, y1) in zip(P, P[1:]):
            d = math.hypot(x1 - x0, y1 - y0); n = max(1, int(d / step)); nx, ny = -(y1 - y0) / d, (x1 - x0) / d
            for i in range(n): u = i / n; q = R.uniform(-amp, amp) if (i or not out) else 0; out.append((lerp(x0, x1, u) + nx * q, lerp(y0, y1, u) + ny * q))
        out.append(P[-1]); return out
    def rock(s, P, col, z, bul=None, lw=6.0, amp=9, seed=0, rough=.8, smooth=True, close=True, step=46):
        """A piece of wall. P: its corners."""
        E = s.rough_edge(P + [P[0]], amp, seed, step)[:-1] if amp else P
        def path(c):
            c.new_path(); n = len(E); m = [((E[i][0] + E[(i + 1) % n][0]) / 2, (E[i][1] + E[(i + 1) % n][1]) / 2) for i in range(n)]; c.move_to(*m[-1])
            for i in range(n): c.curve_to(lerp(m[i - 1][0], E[i][0], .66), lerp(m[i - 1][1], E[i][1], .66), lerp(m[i][0], E[i][0], .66), lerp(m[i][1], E[i][1], .66), *m[i])
            c.close_path()
        s.shape(path, col, z, bul, lw, rough); return E
    def strata(s, x0, x1, y, n, gap, col=RK[4], a=.35, seed=0, w=5, wob=14):
        R = random.Random(seed)
        for i in range(n):
            yy = y + gap * i + R.uniform(-.2, .2) * gap; x = x0 + R.uniform(0, 120)
            while x < x1:
                L_ = R.uniform(90, 340); P = [(x + L_ * k / 6, yy + wob * math.sin((x + L_ * k / 6) / 210 + i) + R.uniform(-3, 3)) for k in range(7)]; P = [p for p in P if p[0] < x1]; (s.mark(P, w * R.uniform(.6, 1.1), col, a, .28) if len(P) > 1 else None); x += L_ + R.uniform(60, 260)
class Room11:
    """One place in the cave, ready for light."""
    keep = {}
    def __init__(s, name, w, h, paint, seed=1, bumps=1.0):
        s.name, s.w, s.h = name, w, h; p = Painter(w, h); paint(p); s.info = getattr(p, 'info', {})
        [q[0].flush() for q in p.S]; f = lambda i: np.frombuffer(p.S[i][0].get_data(), np.uint8).reshape(h, p.S[i][0].get_stride() // 4, 4)[:, :w]
        s.alb = f(0)[:, :, :3].copy(); l = f(3)[:, :, 0].astype(np.float32); s.lin = np.clip(np.maximum(l, 1.9 * cv2.GaussianBlur(l, (0, 0), 4.0)) + 1.15 * cv2.GaussianBlur(l, (0, 0), 15.0), 0, 255).astype(np.uint8)
        d = f(1)[::Q2, ::Q2, 0][:h // Q2, :w // Q2].astype(np.float32) / 255; b = cv2.GaussianBlur(cv2.resize(f(2)[:, :, 0], (w // Q2, h // Q2), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, (0, 0), 2.2) * HB; r = cv2.resize(f(4)[:, :, 0], (w // Q2, h // Q2), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
        b = b + _noise(w // Q2, h // Q2, seed, 120, 2) * r * 30 * bumps; gx = cv2.Sobel(b, cv2.CV_32F, 1, 0, ksize=3) / 8 / Q2; gy = cv2.Sobel(b, cv2.CV_32F, 0, 1, ksize=3) / 8 / Q2; gx, gy = np.clip(gx, -2.2, 2.2), np.clip(gy, -2.2, 2.2); q = 1 / np.sqrt(gx * gx + gy * gy + 1)
        s.z = d * ZR - b; s.nx, s.ny, s.nz = (-gx * q).astype(np.float16), (-gy * q).astype(np.float16), q.astype(np.float16)
def room11(name):
    """Every place is painted when it is needed for the first time. ROOMS11[name] = (w, h, paint, seed)."""
    if name not in Room11.keep:
        while len(Room11.keep) > 4: Room11.keep.pop(next(iter(Room11.keep)))
        w, h, fn, seed = ROOMS11[name]; Room11.keep[name] = Room11(name, w, h, fn, seed)
    r = Room11.keep.pop(name); Room11.keep[name] = r; return r
ROOMS11 = {}
def lamp11(x, y, z=.25, col=(1.0, .80, .46), power=1.0, r=620.0, steps=.7, wrap=.30): return (x, y, z * ZR, col, power, r, steps, wrap)
def pulse11(x, y, t0, col=(1.0, .45, .66), power=1.0, z=.3, reach=1500.0, tail=260.0, v=V11, front=26.0, fill=.42): return (x, y, z * ZR, t0, col, power, reach, tail, v, front, fill)
def _bands(v, k):
    """Light that stops in steps, k of the way."""
    n = 4.0; q = v * n; f = np.floor(q); u = q - f; st = (f + np.clip((u - .86) / .14, 0, 1)) / n + .10 * np.clip(v / .08, 0, 1); return v * (1 - k) + st * k
_buf = {}
def _crop(R, cam):
    """The part of the room the camera sees: 2x3 matrix from picture to room."""
    x, y, z = cam[:3]; return np.array([[1 / z, 0, x - W / 2 / z], [0, 1 / z, y - H / 2 / z]], np.float32)
def light11(R, cam, lamps=(), pulses=(), t=0.0, amb=(.07, .06, .13)):
    """(light on the walls, light of the sounds on what they touch, light of the sounds in the lines), on every second pixel of the picture, blue green red."""
    x, y, z = cam[:3]; w2, h2 = W // Q2, H // Q2; M = np.array([[1 / z, 0, (x - W / 2 / z) / Q2], [0, 1 / z, (y - H / 2 / z) / Q2]], np.float32); g = lambda a, f=cv2.INTER_LINEAR: cv2.warpAffine(a, M, (w2, h2), flags=f | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    Z = g(R.z, cv2.INTER_NEAREST); L_ = np.empty((h2, w2, 3), np.float32); L_[:] = amb[::-1]; P_ = np.zeros((h2, w2, 3), np.float32); G_ = np.zeros((h2, w2, 3), np.float32) if pulses else None; xs = ((np.arange(w2, dtype=np.float32) + .5) * Q2 - W / 2) / z + x; ys = ((np.arange(h2, dtype=np.float32) + .5) * Q2 - H / 2) / z + y; N_ = None
    for lx, ly, lz, col, pw, r, st, wr in lamps:
        if pw < .01: continue
        if N_ is None: N_ = [g(q.astype(np.float32)) for q in (R.nx, R.ny, R.nz)]
        dx = (lx - xs)[None, :]; dy = (ly - ys)[:, None]; dz = (Z - lz) * .62; d2 = dx * dx + dy * dy + dz * dz; d = np.sqrt(d2) + 1; nl = (N_[0] * dx + N_[1] * dy + N_[2] * dz) / d; f = pw * (np.exp(-d2 / (r * r) * .95) + .22 * np.exp(-d2 / (r * r * 5.0))); v = np.clip(f * (wr + (1 - wr) * np.clip(nl, 0, 1)), 0, 1.25); v = _bands(v, st)
        for i in range(3): L_[:, :, i] += v * col[2 - i]
    for px, py, pz, t0, col, pw, reach, tail, vv, fr, fill in pulses:
        u = t - t0
        if u < 0 or pw < .01: continue
        rad = u * vv
        if rad > reach * 1.7 + 5 * MEM: continue
        dx = (px - xs)[None, :]; dy = (py - ys)[:, None]; dz = Z - pz; d = np.sqrt(dx * dx + dy * dy + dz * dz); s_ = rad - d; a_ = pw * np.exp(-d / reach * 1.15); w_ = np.exp(-(s_ / (fr * .62)) ** 2 * .5) * a_; f_ = np.exp(-(s_ / fr) ** 2 * .5) * a_; p_ = np.maximum(s_, 0); on = (s_ > 0) * a_; e = f_ * .8 + fill * on * np.exp(-p_ / tail); k_ = f_ + .85 * on * np.exp(-p_ / MEM)
        for i in range(3): P_[:, :, i] += e * col[2 - i] + w_ * .35 * (1 - col[2 - i]); G_[:, :, i] += k_ * col[2 - i] + w_ * .70 * (1 - col[2 - i])
    if G_ is not None: G_ = cv2.GaussianBlur(cv2.dilate(G_, _K5), (3, 3), 0)
    return L_, P_, G_
def show11(c, R, cam, lamps=(), pulses=(), t=0.0, amb=(.07, .06, .13), lines=1.0, solid=.45, hum=None, over=None):
    """Paints the room. hum: a steady glow of all lines (colour, strength), for a sound that does not stop. over(light, sound): a last word on both."""
    if isinstance(R, str): R = room11(R)
    L_, P_, G_ = light11(R, cam, lamps, pulses, t, amb)
    if over: L_, P_ = over(L_, P_)
    M = _crop(R, cam); A = cv2.warpAffine(R.alb, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE); K = 1.6
    tot = L_ + P_ * solid; q = cv2.resize(np.clip(tot * (255 / K), 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR); out = cv2.multiply(A, q, scale=K / 255)
    if (pulses or hum) and lines > 0:
        E = cv2.warpAffine(R.lin, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE); g = G_ * lines if G_ is not None else np.zeros_like(P_)
        if hum: g = g + np.array(hum[0][::-1], np.float32) * hum[1]
        g = cv2.resize(np.clip(g * (255 / K), 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR); out = cv2.add(out, cv2.multiply(cv2.merge((E, E, E)), g, scale=K / 255))
    if 's' not in _buf: _buf['a'] = np.zeros((H, W, 4), np.uint8); _buf['s'] = cairo.ImageSurface.create_for_data(_buf['a'], cairo.FORMAT_RGB24, W, H)
    _buf['a'][:, :, :3] = out; _buf['s'].mark_dirty(); c.save(); c.identity_matrix() if False else None; c.set_source_surface(_buf['s'], 0, 0); c.paint(); c.restore()
class In11:
    """with In11(c, cam): draw in the room's own pixels."""
    def __init__(s, c, cam): s.c, s.cam = c, cam
    def __enter__(s): x, y, z = s.cam[:3]; s.c.save(); s.c.translate(W / 2, H / 2); s.c.scale(z, z); s.c.translate(-x, -y); return s.c
    def __exit__(s, *a): s.c.restore()
def at11(cam, x, y): return (W / 2 + (x - cam[0]) * cam[2], H / 2 + (y - cam[1]) * cam[2])
def lit11(c, box, draw, dark=0.0, tint=None, ta=0.0, col=(.045, .035, .10), rim=None, ra=0.0, rw=4.0):
    """Somebody in this light. dark: how much of him the dark has; tint, ta: a colour that lies on him; rim, ra: his outline glows in this colour (what a sound shows of him)."""
    x0, y0, x1, y1 = box; c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip(); c.push_group(); r = draw(c); c.set_operator(cairo.OPERATOR_ATOP)
    if ta > .004: c.set_source_rgba(*tint, ta); c.paint()
    if dark > .004: c.set_source_rgba(*col, dark); c.paint()
    g = c.pop_group()
    if rim is not None and ra > .01:
        for i in range(12): an = 2 * math.pi * i / 12; c.save(); c.translate(math.cos(an) * rw, math.sin(an) * rw); c.set_source_rgba(*rim, min(1, ra)); c.mask(g); c.restore()
    c.set_source(g); c.paint(); c.restore(); return r
