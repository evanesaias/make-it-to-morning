"""Set pieces for Night 42 (a swarm of bees). `bees42`: hundreds of small bees at any points, and `mask42` gives points in any shape one can draw, so a swarm can be a cloud, somebody who waits, or the coat of a car. `bee42`: one bee from near with a face, a hat and something in its hands; `top42`: a bee from above that can dance; `eight42`: the way of the dance. Places: the lake with the road that comes around a rock (`corner42`), under water (`under42`), the parking spot (`lot42`), his car from the inside (`inside42`), its windshield (`glass42`), the map with the dance on it (`map42`), a road with a carpool lane (`lane42`)."""
import rig
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays, bubble_, bubbles, ripples
from assets_ski import cross_, tick_, shake
from assets_cave import soundword
from assets_sea import pill
from assets_sink import lamp37, stands37
from assets_ash import darkarm39
from assets_poles import side26, back26, folk26, face26
from runstory import bow, carrier, heropack, RIB

HON, HON_L, HON_D, BRN = rgb('FFB81F'), rgb('FFD95E'), rgb('D9860F'), rgb('3A2722')
TOD42 = {
 'gold':  dict(sky=('6DB6DE', 'B9E0DA', 'FFEBB0', 'FFD27C'), far='93BBA4', hill='64A077', near='3C7A58', water=('9AD7D3', '2F7F9A'), grass=('B4CE62', '6F9C40'), road=('EBCF9C', 'C29C68'), rock=('C4AE95', '8F7867'), wood=('C98F5A', '8E5C3A'), lit=1.0, sun=(120, 660)),
 'dusk':  dict(sky=('343A78', '7E5590', 'E8806C', 'FFC078'), far='6E6090', hill='4A5078', near='2C4A5A', water=('E59A80', '3A4678'), grass=('7E8A58', '43603F'), road=('B99A8C', '7C6474'), rock=('8E7488', '55496A'), wood=('94644E', '5E3E40'), lit=.80, sun=(120, 760)),
 'night': dict(sky=('050A22', '0E1C48', '1C3866', '2A5078'), far='17324F', hill='11283F', near='0B1C2E', water=('2A567E', '0A1A34'), grass=('1F4C4C', '0E2832'), road=('46527A', '262F50'), rock=('3E4A6C', '222B45'), wood=('4A4058', '2A2740'), lit=.46, sun=None),
 'dawn':  dict(sky=('5C74C4', 'C98BB0', 'FFAE80', 'FFE29C'), far='B394AC', hill='86809A', near='4C7064', water=('FFC79E', '6C82B8'), grass=('D2C062', '82924A'), road=('F6D0A2', 'BC9072'), rock=('D0A894', '8C6E70'), wood=('C98A62', '8C5A44'), lit=.98, sun=(960, 700)),
}
def P42(tod): return TOD42[tod] if isinstance(tod, str) else tod
def cq(v): return rgb(v) if isinstance(v, str) else v
_c42 = {}
def once42(key, w, h, fn, alpha=True):
    if key not in _c42: s, c = surface(w, h, alpha); fn(c); _c42[key] = s
    return _c42[key]
def put42(c, s, x, y, a=1.0): c.save(); c.set_source_surface(s, x, y); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint() if a > .998 else c.paint_with_alpha(a); c.restore()
def back42(c, key, fn, dx=0.0, dy=0.0):
    """A ground that is drawn once, 1500 x 2300, and whose edges go on."""
    s = once42(key, 1500, 2300, lambda q: (q.translate(210, 190), fn(q)), False); c.set_source_surface(s, -210 + dx, -190 + dy); c.get_source().set_extend(cairo.EXTEND_PAD); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint()

# ---------------- many bees ----------------
_r42 = {}
def rnd42(n, seed):
    k = (n, seed)
    if k not in _r42: r = np.random.default_rng(seed); _r42[k] = dict(p=r.uniform(0, 6.283, (n, 4)), f=r.uniform(4.0, 11.0, (n, 2)), s=r.choice([.78, 1.0, 1.24], n, p=[.34, .42, .24]), u=r.uniform(0, 1, (n, 3)), g=r.normal(0, 1, (n, 2)))
    return _r42[k]
def bees42(c, P, s, t, seed=0, jit=1.0, lit=1.0, a=1.0, crawl=False, dark=0.0, rim=None):
    """Small bees at the points P (n, 2), s: how long one is. jit: how much they fly about. crawl: they sit on something and only move a little. dark: 1 is a bee against the light. rim: a colour for the edge."""
    P = np.asarray(P, float); n = len(P)
    if not n: return
    R = rnd42(n, seed); X = P[:, 0] + jit * s * .95 * np.sin(t * R['f'][:, 0] + R['p'][:, 0]); Y = P[:, 1] + jit * s * .85 * np.sin(t * R['f'][:, 1] + R['p'][:, 1])
    if crawl: an = R['p'][:, 2] + .5 * np.sin(t * .9 + R['p'][:, 3]); X = X + s * .22 * np.sin(t * 1.3 + R['p'][:, 0]); Y = Y + s * .22 * np.cos(t * 1.1 + R['p'][:, 1])
    else: d = np.where(np.cos(t * R['f'][:, 0] * .5 + R['p'][:, 0]) > 0, 1.0, -1.0); an = np.where(d > 0, 0.0, math.pi) + .45 * np.sin(t * 2.3 + R['p'][:, 2])
    ca, sa = np.cos(an), np.sin(an); fl = .5 + .5 * np.sin(t * 95 + R['p'][:, 3]); hon = mix(mt(HON, lit), BRN, .72 * dark); ink = mix(mink(lit), BRN, .4); wing = mix(mt((.93, .97, 1), lit), HON_L, .35 * dark); c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for q in (.78, 1.0, 1.24):
        I = np.nonzero(R['s'] == q)[0]; z = s * q
        if not len(I): continue
        seg = [(X[i], Y[i], ca[i], sa[i], fl[i]) for i in I]; c.new_path()
        for x, y, u, v, f in seg:
            for m in ((-1, 1) if crawl else (1,)): w = m if crawl else (1 if u > 0 else -1); px, py = v * w, -u * w; c.move_to(x + px * z * .18, y + py * z * .18); c.line_to(x - u * z * (.34 + (.12 if crawl else 0)) + px * z * (.34 + .34 * (0 if crawl else f)), y - v * z * (.34 + (.12 if crawl else 0)) + py * z * (.34 + .34 * (0 if crawl else f)))
        c.set_line_width(z * .30); c.set_source_rgba(*wing, .72 * a); c.stroke()
        for w, col, l0, l1 in ((.76, rim or ink, .34, .30), (.50, hon, .32, .27)):
            for x, y, u, v, f in seg: c.move_to(x - u * z * l0, y - v * z * l0); c.line_to(x + u * z * l1, y + v * z * l1)
            c.set_line_width(z * w); c.set_source_rgba(*col, a); c.stroke()
        for x, y, u, v, f in seg:
            for o in (-.24, .02): c.move_to(x + u * z * o - v * z * .16, y + v * z * o + u * z * .16); c.line_to(x + u * z * o + v * z * .16, y + v * z * o - u * z * .16)
        c.set_line_width(z * .13); c.set_source_rgba(*ink, a); c.stroke()
        for x, y, u, v, f in seg: c.move_to(x + u * z * .36, y + v * z * .36); c.line_to(x + u * z * .37, y + v * z * .37)
        c.set_line_width(z * .40); c.set_source_rgba(*ink, a); c.stroke()
    c.restore()
_m42 = {}
def mask42(key, fn, n, seed=1, w=540, h=960, k=.5, even=True):
    """n points inside whatever fn draws (in the coordinates of the picture, 1080 x 1920). They are spread evenly."""
    kk = (key, n, seed)
    if kk in _m42: return _m42[kk]
    s, c = surface(w, h, True); c.scale(k, k); c.set_source_rgb(1, 1, 1); fn(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(h, -1, 4)[:, :w, 3]; ys, xs = np.nonzero(a > 120); r = np.random.default_rng(seed); m = len(xs)
    I = r.integers(0, m, n * (6 if even else 1)); Q = np.stack([xs[I] + r.uniform(0, 1, len(I)), ys[I] + r.uniform(0, 1, len(I))], 1)
    if even:      # out of six, keep the one that has the most room
        cell = max(1.0, math.sqrt(m / n)); G = {}; out = []
        for g in range(n):
            best, bd = None, -1
            for q in Q[g * 6:g * 6 + 6]:
                i, j = int(q[0] / cell), int(q[1] / cell); near = [p for a_ in (-1, 0, 1) for b_ in (-1, 0, 1) for p in G.get((i + a_, j + b_), ())]; d = min([(p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 for p in near] or [1e9])
                if d > bd: best, bd = q, d
            G.setdefault((int(best[0] / cell), int(best[1] / cell)), []).append(best); out.append(best)
        Q = np.array(out)
    _m42[kk] = Q / k; return _m42[kk]
def morph42(A, B, t, t0, t1, seed=5, spread=.45, arc=90.0):
    """Every bee flies from its place in A to its place in B, each one a little later than the next."""
    n = len(A); u = rnd42(n, seed)['u']; d = (t1 - t0) * (1 - spread); k = np.clip((t - t0 - u[:, 0] * (t1 - t0) * spread) / max(1e-6, d), 0, 1); k = k * k * (3 - 2 * k); o = np.sin(np.pi * k) * arc; an = u[:, 1] * 6.283; return A + (B - A) * k[:, None] + np.stack([np.cos(an) * o, np.sin(an) * o], 1)
def cloud42(n, x, y, rx, ry, t, seed=3, turn=1.0, dense=1.7):
    """A swarm in the air: everybody goes round and round."""
    R = rnd42(n, seed); r = R['u'][:, 0] ** (1 / dense) * 1.0; an = R['p'][:, 0] + t * turn * (2.4 - 1.5 * r) * np.where(R['u'][:, 1] > .25, 1, -1); return np.stack([x + rx * r * np.cos(an), y + ry * r * np.sin(an + .4 * np.sin(R['p'][:, 1]))], 1)
def stream42(n, pts, t, seed=4, v=.35, w0=26, w1=90, grow=1.0, back=0.0):
    """Bees on their way along a line of points: w0, w1: how wide the stream is at its start and end. grow: how far it has come."""
    Q = np.array(pts, float); D = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]); D = D / D[-1]; R = rnd42(n, seed); u = ((R['u'][:, 0] + t * v * (.8 + .4 * R['u'][:, 1])) % 1) * grow; x = np.interp(u, D, Q[:, 0]); y = np.interp(u, D, Q[:, 1]); w = w0 + (w1 - w0) * u; o = np.clip(R['g'], -2, 2) * w[:, None] * .5; return np.stack([x + o[:, 0], y + o[:, 1]], 1)

# ---------------- one bee ----------------
def fuzz42(c, x, y, rx, ry, col, ink, lw, n=13, seed=1, rot=0.0):
    """Something round with fur on it."""
    R = random.Random(seed); P = []; c.new_path()
    for i in range(n * 2): a = rot + i * math.pi / n; q = 1.0 if i % 2 else 1.13 + R.uniform(-.03, .05); P.append((x + rx * q * math.cos(a), y + ry * q * math.sin(a)))
    c.move_to(*P[-1])
    for i in range(0, n * 2, 2): (x1, y1), (x2, y2) = P[i], P[i + 1]; c.curve_to(x1, y1, x1, y1, x2, y2)
    c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, col, lw, ink)
def hardhat42(c, x, y, r, lit=1.0, col='FF7A3C'):
    ink = mink(lit); lw = r * .15; path(c, ('M', x - r * .92, y - r * .42), ('C', x - r * .92, y - r * 1.35, x + r * .92, y - r * 1.35, x + r * .92, y - r * .42), 'Z'); fill_stroke(c, mt(col, lit), lw, ink); rr(c, x - r * .20, y - r * 1.22, r * .40, r * .80, r * .12); fill_stroke(c, mt(mix(rgb(col), (1, 1, 1), .25), lit), lw * .7, ink); rr(c, x - r * 1.18, y - r * .56, r * 2.36, r * .26, r * .12); fill_stroke(c, mt(mix(rgb(col), INK, .12), lit), lw * .9, ink)
def crown42(c, x, y, r, lit=1.0, rot=0.0):
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(r, r); path(c, ('M', -.62, 0), ('L', -.74, -.72), ('L', -.34, -.36), ('L', 0, -.92), ('L', .34, -.36), ('L', .74, -.72), ('L', .62, 0), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('FFF0B0', lit), .13, ink); [(c.new_path(), c.arc(px, py, .10, 0, 7), fill_stroke(c, mt(col, lit), .08, ink)) for px, py, col in ((-.74, -.76, 'FF5A6E'), (0, -.96, '4DB8FF'), (.74, -.76, 'FF5A6E'))]; c.restore()
def thing42(c, kind, x, y, s, lit=1.0, word='', t=0.0):
    """What a bee takes along when it moves. x, y: where the hand is; s: how long the bee is."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .030
    if kind == 'case': rr(c, x - s * .10, y - s * .02, s * .20, s * .14, s * .04); c.set_source_rgb(*ink); c.set_line_width(s * .05); c.stroke(); rr(c, x - s * .22, y + s * .07, s * .44, s * .32, s * .05); fill_stroke(c, q('E8674F'), lw, ink); [(c.rectangle(x + m * s * .12 - s * .025, y + s * .07, s * .05, s * .32), fillc(c, q('B9432F'))) for m in (-1, 1)]; rr(c, x - s * .22, y + s * .07, s * .44, s * .32, s * .05); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    elif kind == 'box': rr(c, x - s * .30, y - s * .06, s * .60, s * .44, s * .03); fill_stroke(c, q('D8A668'), lw, ink); c.rectangle(x - s * .30, y - s * .06, s * .60, s * .09); fill_stroke(c, q('C08C50'), lw * .8, ink); text(c, word, x, y + s * .25, s * .60 / max(3.2, len(word) * .62), ink) if word else None
    elif kind == 'lamp': line(c, [(x, y + s * .40), (x, y - s * .55)], s * .055, ink); oval(c, x, y + s * .42, s * .15, s * .045); fill_stroke(c, q('8E6A4A'), lw, ink); glow(c, x, y - s * .55, s * .5, SUN_L, .5 * lit); path(c, ('M', x - s * .12, y - s * .82), ('L', x + s * .12, y - s * .82), ('L', x + s * .23, y - s * .50), ('L', x - s * .23, y - s * .50), 'Z'); fill_stroke(c, q('FFE9A0'), lw, ink)
    elif kind == 'plant': rr(c, x - s * .11, y + s * .10, s * .22, s * .22, s * .03); fill_stroke(c, q('C9643C'), lw, ink); [(path(c, ('M', x, y + s * .10), ('C', x + m * s * .06, y - s * .10, x + m * s * .22, y - s * .16, x + m * s * .30, y - s * .30 + abs(m) * .02 * s), ('C', x + m * s * .12, y - s * .30, x - m * s * .02, y - s * .12, x, y + s * .10), 'Z'), fill_stroke(c, q('58B368'), lw * .8, ink)) for m in (-1, 1, -.25)]
    elif kind == 'clip': c.save(); c.translate(x, y); c.rotate(-.15); rr(c, -s * .15, -s * .20, s * .30, s * .40, s * .03); fill_stroke(c, q('A9744A'), lw, ink); c.rectangle(-s * .115, -s * .145, s * .23, s * .31); fillc(c, q('FFFDF4')); [line(c, [(-s * .08, -s * .07 + s * .08 * i), (s * .08, -s * .07 + s * .08 * i)], s * .018, q('9AA0B8')) for i in range(3)]; rr(c, -s * .06, -s * .235, s * .12, s * .06, s * .02); fill_stroke(c, q('C9D0DE'), lw * .8, ink); c.restore()
    elif kind == 'tape': c.new_path(); c.arc(x, y, s * .13, 0, 7); fill_stroke(c, q('F0E4C8'), lw, ink); c.new_path(); c.arc(x, y, s * .05, 0, 7); fill_stroke(c, q('E8674F'), lw * .7, ink)
    elif kind == 'rug': c.save(); c.translate(x, y + s * .08); c.rotate(.12); rr(c, -s * .52, -s * .10, s * 1.04, s * .20, s * .10); fill_stroke(c, q('B0508C'), lw, ink); [(c.rectangle(-s * .30 + s * .2 * i, -s * .10, s * .06, s * .20), fillc(c, q('F2C86A'))) for i in range(4)]; c.new_path(); c.arc(s * .44, 0, s * .055, 0, 7); c.set_source_rgb(*ink); c.set_line_width(lw * .7); c.stroke(); c.restore()
def wing42(c, x, y, a, b, rot, lit=1.0, al=.62, lw=.02): c.save(); c.translate(x, y); c.rotate(rot); c.scale(a, b); c.new_path(); c.arc(1, 0, 1, 0, 7); c.restore(); c.set_source_rgba(*mt((.90, .96, 1), lit), al); c.fill_preserve(); c.set_source_rgba(*mink(lit), .85); c.set_line_width(lw); c.stroke()
def bee42(c, x, y, s, t=0.0, face=1, mood='calm', look=(0, 0), hat=None, hold=None, word='', lit=1.0, tilt=0.0, talk=0.0, blink=0.0, fly=True, arms=None, seed=0, queen=False, mirror=True):
    """A bee from the side, with its face to us. x, y: between body and head; s: its length. arms: where its two hands are, in lengths. mood: calm, happy, stern, wow, sleep, sad."""
    ink = mink(lit); q = lambda v: mt(v, lit); bob = s * .035 * math.sin(t * 5.2 + seed) if fly else 0; fl = math.sin(t * 74 + seed); c.save(); c.translate(x, y + bob); c.scale(face * s, s); c.rotate(tilt); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); lw = .036
    long_ = .15 if queen else 0
    for w_, r_, L_ in ((-.10, -2.35, .30), (.0, -1.92, .34)): wing42(c, w_, -.16, L_, .125 * (.55 + .45 * abs(fl)) if fly else .125, r_ + .16 * fl * fly, lit, .66, .022)
    [line(c, [(px, .16), (px - .05, .30 + .02 * math.sin(t * 9 + i)), (px - .01, .37)], .032, ink) for i, px in enumerate((-.24, -.10))]
    path(c, ('M', -.02, -.22), ('C', -.28, -.34, -.62 - long_, -.20, -.76 - long_, .10), ('C', -.62 - long_, .32, -.24, .36, -.02, .22), 'Z'); fill_stroke(c, q(HON), lw, ink); c.save(); path(c, ('M', -.02, -.22), ('C', -.28, -.34, -.62 - long_, -.20, -.76 - long_, .10), ('C', -.62 - long_, .32, -.24, .36, -.02, .22), 'Z'); c.clip()
    for i in range(3 + queen): X = -.22 - .165 * i; path(c, ('M', X, -.5), ('C', X - .07, -.2, X - .07, .2, X, .5), ('L', X - .085, .5), ('C', X - .155, .2, X - .155, -.2, X - .085, -.5), 'Z'); fillc(c, q(BRN))
    oval(c, -.36, -.17, .20, .045, -.2); fillc(c, (1, 1, 1), .35 * lit); c.restore(); path(c, ('M', -.02, -.22), ('C', -.28, -.34, -.62 - long_, -.20, -.76 - long_, .10), ('C', -.62 - long_, .32, -.24, .36, -.02, .22), 'Z'); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    fuzz42(c, .02, .02, .215, .225, q('F6A93A'), ink, lw, 11, 3)
    for m in (-1, 1): A = (.36 + m * .07, -.27); B_ = (.40 + m * .17, -.50 + .02 * math.sin(t * 7 + m + seed)); path(c, ('M', *A), ('C', A[0], A[1] - .14, B_[0] - m * .04, B_[1] + .02, *B_)); c.set_source_rgb(*ink); c.set_line_width(.032); c.stroke(); c.new_path(); c.arc(*B_, .036, 0, 7); fillc(c, ink)
    c.new_path(); c.arc(.36, -.06, .255, 0, 7); fill_stroke(c, q(HON_L), lw, ink); lx, ly = look[0] * .035 * face, look[1] * .03
    if hat == 'hard': hardhat42(c, .36, -.10, .235, lit)
    if hat == 'crown': crown42(c, .36, -.27, .17, lit)
    for m in (-1, 1): oval(c, .37 + m * .165 + lx, .045 + ly, .040, .026); fillc(c, q('F0808C'), .7)
    for m in (-1, 1):
        ex, ey = .375 + m * .095 + lx, -.065 + ly
        if blink > .5 or mood in ('happy', 'sleep'): c.new_path(); (c.arc(ex, ey + .02, .042, math.pi * 1.1, math.pi * 1.9) if mood == 'happy' else c.arc(ex, ey - .01, .042, math.pi * .12, math.pi * .88)); c.set_source_rgb(*ink); c.set_line_width(.028); c.stroke()
        elif mood == 'wow': oval(c, ex, ey, .062, .076); fillc(c, q('FFFFFF')); oval(c, ex, ey, .062, .076); c.set_source_rgb(*ink); c.set_line_width(.022); c.stroke(); oval(c, ex + lx * .4, ey, .026, .032); fillc(c, ink)
        else: oval(c, ex, ey, .040, .060); fillc(c, ink); oval(c, ex + .012, ey - .024, .013, .016); fillc(c, (1, 1, 1), lit)
        if mood == 'stern': line(c, [(ex - m * .058, ey - .068), (ex + m * .058, ey - .105)], .030, ink)
        if mood == 'sad': line(c, [(ex - m * .05, ey - .115), (ex + m * .055, ey - .080)], .024, ink)
    mx, my = .375 + lx, .075 + ly; c.set_source_rgb(*ink); c.set_line_width(.026)
    if talk > .08: oval(c, mx, my, .042, .016 + .045 * min(1, talk)); fillc(c, ink)
    elif mood == 'wow': oval(c, mx, my + .01, .024, .034); fillc(c, ink)
    elif mood in ('stern', 'sleep'): line(c, [(mx - .04, my), (mx + .04, my)], .026, ink)
    elif mood == 'sad': c.new_path(); c.arc(mx, my + .045, .045, math.pi * 1.2, math.pi * 1.8); c.stroke()
    else: c.new_path(); c.arc(mx, my - .03, .050, math.pi * .15, math.pi * .85); c.stroke()
    AR = arms or ((.20, .30), (.30, .28)) if hold or arms else ((.12, .30 + .015 * math.sin(t * 8)), (.24, .27 + .015 * math.sin(t * 8 + 1)))
    if hold: c.save(); hx, hy = (AR[0][0] + AR[1][0]) / 2, (AR[0][1] + AR[1][1]) / 2; c.translate(hx, hy); (c.scale(face, 1) if mirror else None); thing42(c, hold, 0, 0, 1.0, lit, word, t); c.restore()
    for (hx, hy), a0 in zip(AR, ((.06, .14), (.16, .13))): line(c, [a0, ((a0[0] + hx) / 2 + .02, (a0[1] + hy) / 2 + .03), (hx, hy)], .044, ink); c.new_path(); c.arc(hx, hy, .036, 0, 7); fillc(c, ink)
    c.restore()
def top42(c, x, y, s, rot=0.0, wag=0.0, t=0.0, lit=1.0, buzz=0.0, hat=None, dark=0.0, a=1.0, seed=0, awake=1.0):
    """A bee from above, its head toward rot (0: up the picture). wag: how far its tail is out to the side. dark: 1 against the light."""
    ink = mix(mink(lit), BRN, .3); q = lambda v: mix(mt(v, lit), BRN, .66 * dark); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .038
    [line(c, [(m * .10, py), (m * .25, py + dy), (m * .33, py + dy * 2.1)], .030, ink, a) for m in (-1, 1) for py, dy in ((-.16, -.07), (-.06, .02), (.04, .09))]
    c.save(); c.translate(0, .04); c.rotate(wag); path(c, ('M', -.17, .02), ('C', -.23, .24, -.13, .46, 0, .50), ('C', .13, .46, .23, .24, .17, .02), 'Z'); c.set_source_rgba(*q(HON), a); c.fill_preserve(); c.set_source_rgba(*ink, a); c.set_line_width(lw); c.stroke(); [line(c, [(-w_, Y), (0, Y + .03), (w_, Y)], .058, q(BRN), a) for Y, w_ in ((.12, .165), (.24, .165), (.36, .115))]; c.restore()
    fl = .10 * math.sin(t * 90 + seed) * buzz
    for m in (-1, 1): wing42(c, m * .10, -.06, .235, .088, (math.pi / 2 + m * -(.52 + fl + .35 * buzz)), lit, (.70 if not dark else .42) * a, .018)
    fuzz42(c, 0, -.08, .150, .150, q('F6A93A'), ink, lw, 10, 5) if a > .9 else None
    c.new_path(); c.arc(0, -.30, .118, 0, 7); c.set_source_rgba(*q(HON_L), a); c.fill_preserve(); c.set_source_rgba(*ink, a); c.set_line_width(lw); c.stroke()
    for m in (-1, 1): path(c, ('M', m * .04, -.40), ('C', m * .06, -.48, m * .10, -.52, m * .15, -.53)); c.set_source_rgba(*ink, a); c.set_line_width(.026); c.stroke(); (oval(c, m * .075, -.325, .034, .044, m * .3), fillc(c, ink, a)) if awake > .5 else line(c, [(m * .05, -.315), (m * .10, -.33)], .020, ink, a)
    if hat == 'hard': c.new_path(); c.arc(0, -.30, .112, 0, 7); fill_stroke(c, mt('FF7A3C', lit), .030, ink); line(c, [(0, -.40), (0, -.21)], .040, mt('FFA066', lit)); path(c, ('M', -.10, -.38), ('C', -.05, -.46, .05, -.46, .10, -.38)); c.set_source_rgb(*ink); c.set_line_width(.030); c.stroke()
    if hat == 'crown': [(c.new_path(), c.arc(.075 * math.cos(b), -.30 + .075 * math.sin(b), .030, 0, 7), fill_stroke(c, mt('FFF0B0', lit), .018, ink)) for b in [i * 1.2566 for i in range(5)]]
    c.restore()

# ---------------- the lake, and the road that comes around a rock ----------------
def ridge42(c, y, amp, seed, col, x0=-260, x1=1340, step=20, y1=1400):
    R = random.Random(seed); ph = [R.uniform(0, 6) for _ in range(4)]; c.new_path(); c.move_to(x0, y1)
    for x in range(x0, x1 + step, step): u = x / 1000; c.line_to(x, y - amp * (.55 * math.sin(u * 4.2 + ph[0]) + .30 * math.sin(u * 9.4 + ph[1]) + .15 * math.sin(u * 21 + ph[2])))
    c.line_to(x1, y1); c.close_path(); fillc(c, col)
def firs42(c, x0, x1, y, h, col, seed, dx=26, dy=0.0):
    R = random.Random(seed); x = x0
    while x < x1: s = h * R.uniform(.62, 1.15); pine(c, x, y + R.uniform(-3, 5) + dy * (x - x0), s, mix(cq(col), INK, R.uniform(0, .10)), R.randrange(99)); x += dx * R.uniform(.7, 1.3)
def cloudy42(c, P, seed=2, n=5, y0=360, y1=640):
    R = random.Random(seed)
    for _ in range(n):
        x, y, w = R.uniform(-200, 1280), R.uniform(y0, y1), R.uniform(120, 260)
        for i in range(5): oval(c, x + w * (i - 2) * .42, y - w * .10 * (1 - abs(i - 2) * .4), w * .34, w * .14); fillc(c, mix(rgb(P['sky'][2]), (1, 1, 1), .45), .55 * (P['lit'] > .6) + .06)
def sky42(c, P, hz=800, y0=-200):
    c.rectangle(-260, y0, 1600, hz - y0 + 40); n = len(P['sky']); lgrad(c, 0, y0 + 120, 0, hz, [(i / (n - 1), q) for i, q in enumerate(P['sky'])]); c.fill()
    if P['lit'] < .6:
        R = random.Random(8); [(c.new_path(), c.arc(R.uniform(-200, 1280), R.uniform(y0 + 30, hz - 90), R.uniform(1.2, 3.2), 0, 7), c.set_source_rgba(1, 1, 1, R.uniform(.25, .9)), c.fill()) for _ in range(150)]
def rock42(c, pts, P, lw=13, seed=1):
    ink = mink(P['lit']); poly(c, pts); lgrad(c, 0, min(p[1] for p in pts), 0, max(p[1] for p in pts), ((0, P['rock'][0]), (1, P['rock'][1]))); c.fill_preserve(); c.save(); c.clip(); R = random.Random(seed); xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    for _ in range(11): x, y = R.uniform(min(xs), max(xs)), R.uniform(min(ys), max(ys)); w = R.uniform(60, 190); poly(c, [(x, y), (x + w, y - w * .20), (x + w * 1.1, y + w * .30), (x + w * .2, y + w * .45)]); fillc(c, mix(rgb(P['rock'][1]), INK, .12) if R.random() < .55 else mix(rgb(P['rock'][0]), (1, 1, 1), .14), .50)
    c.restore(); poly(c, pts); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
ROCK42 = [(716, 852), (694, 770), (716, 690), (700, 640), (742, 560), (800, 520), (826, 452), (900, 420), (966, 372), (1060, 350), (1150, 300), (1400, 280), (1400, 1010), (1130, 960), (960, 905), (836, 868)]
def _corner42(P):
    def f(c):
        sky42(c, P); (sun_(c, P['sun'][0], P['sun'][1], 46, 0, .9) if P['sun'] else None); cloudy42(c, P); ridge42(c, 756, 62, 4, P['far']); ridge42(c, 790, 40, 9, P['hill']); firs42(c, -240, 760, 812, 74, P['near'], 3, 24)
        c.rectangle(-260, 808, 1600, 1500); lgrad(c, 0, 808, 0, 1700, ((0, P['water'][0]), (.55, mix(rgb(P['water'][0]), rgb(P['water'][1]), .7)), (1, P['water'][1]))); c.fill(); R = random.Random(5)
        for i in range(34): y = 822 + 14 * i ** 1.12; x = R.uniform(-240, 700); w = R.uniform(30, 90) * (1 + i * .05); line(c, [(x, y), (x + w, y)], 3 + i * .16, mix(rgb(P['water'][0]), (1, 1, 1), .5), .5 if P['lit'] > .6 else .22)
        path(c, ('M', 664, 806), ('C', 654, 880, 742, 930, 770, 1010), ('C', 800, 1100, 720, 1180, 640, 1244), ('L', 1400, 1330), ('L', 1400, 800), 'Z'); lgrad(c, 0, 806, 0, 1300, ((0, P['grass'][0]), (1, P['grass'][1]))); c.fill_preserve(); c.set_source_rgba(*mink(P['lit']), .8); c.set_line_width(9); c.stroke()
        path(c, ('M', 700, 846), ('C', 712, 904, 800, 960, 836, 1040), ('C', 866, 1110, 820, 1190, 770, 1250), ('L', 1130, 1300), ('C', 1120, 1200, 1086, 1090, 1010, 1010), ('C', 930, 930, 830, 900, 792, 846), 'Z'); lgrad(c, 0, 846, 0, 1300, ((0, P['road'][0]), (1, P['road'][1]))); c.fill_preserve(); c.set_source_rgba(*mink(P['lit']), .55); c.set_line_width(7); c.stroke()
        for i in range(26): u = R.random(); x, y = lerp(760, 960, u) + R.uniform(-30, 60) * (.3 + u), lerp(880, 1230, u); oval(c, x, y, 5 + 7 * u, 2.5 + 3 * u); fillc(c, P['road'][1], .8)
        firs42(c, 790, 1380, 470, 250, P['near'], 12, 74, -.22); rock42(c, ROCK42, P, 13, 4); firs42(c, 1010, 1400, 992, 210, mix(rgb(P['near']), rgb(P['grass'][1]), .35), 21, 92, .10)
        for i in range(40): x = R.uniform(700, 1380); y = R.uniform(1010, 1290); (line(c, [(x, y), (x + R.uniform(-8, 8), y - R.uniform(16, 34))], 5, mix(rgb(P['grass'][0]), INK, .18)) if x > 1090 or x < 730 else None)
    return f
def rockfront42(c, tod='dawn'):
    """The rock once more, in front of whatever comes around it."""
    c.save(); c.rectangle(600, 200, 800, 700); c.clip(); poly(c, ROCK42); c.clip(); put42(c, _c42[f'corner-{tod}'], -210, -190); c.restore()
def jetty42(c, t, P, x0=150, x1=1400, y=1232, h=62):
    """Planks over the water; he stands on them at y + 20."""
    ink = mink(P['lit']); q0, q1 = rgb(P['wood'][0]), rgb(P['wood'][1])
    for x in (x0 + 60, x0 + 380, x0 + 700): rr(c, x - 20, y + 30, 40, 250, 10); fill_stroke(c, q1, 11, ink); [(oval(c, x, y + 262, 60 * (1 + .5 * v), 13 * (1 + .5 * v)), c.set_source_rgba(*mix(rgb(P['water'][0]), (1, 1, 1), .5), .6 * (1 - v)), c.set_line_width(5), c.stroke()) for v in [((t * .5 + x * .001 + j / 2) % 1) for j in (0, 1)]]
    poly(c, [(x0 + 24, y), (x1, y - 14), (x1, y + h - 14), (x0, y + h)]); fill_stroke(c, q0, 12, ink); c.rectangle(x0, y + h - 8, x1 - x0, 26); fill_stroke(c, q1, 10, ink)
    for i in range(int((x1 - x0) / 92)): x = x0 + 92 * (i + 1); line(c, [(x + 6, y - 1), (x, y + h - 8)], 6, ink, .55)
def corner42(c, t, tod='gold', jet=True, dx=0.0):
    P = P42(tod); back42(c, f'corner-{tod}', _corner42(P), dx); R = random.Random(3)
    for i in range(12): x, y = R.uniform(-100, 660), R.uniform(840, 1200); w = R.uniform(24, 70); a = .5 + .5 * math.sin(t * R.uniform(1.5, 3.4) + i); line(c, [(x - w * a, y), (x + w * a, y)], 5, mix(rgb(P['water'][0]), (1, 1, 1), .75), .55 * a * (1 if P['lit'] > .6 else .4))
    if jet: jetty42(c, t, P)
    return P
def ring42(c, x, y, s, t=0.0, part='all', lit=1.0, face=1):
    """A swimming ring that is a duck. x, y: its middle; s: how wide. part: 'back' goes behind whoever wears it, 'front' before."""
    ink = mink(lit); Y_ = mt('FFE14D', lit); D_ = mt('F0B52A', lit); lw = s * .030; c.save(); c.translate(x, y); c.scale(face, 1)
    if part in ('all', 'back'): path(c, ('M', -s * .46, 0), ('C', -s * .46, -s * .20, s * .46, -s * .20, s * .46, 0)); c.set_source_rgb(*ink); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(s * .21); c.stroke_preserve(); c.set_source_rgb(*D_); c.set_line_width(s * .15); c.stroke()
    if part in ('all', 'front'):
        poly(c, [(-s * .52, -s * .03), (-s * .72, -s * .15), (-s * .60, s * .06)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Y_, lw, ink)
        path(c, ('M', -s * .46, 0), ('C', -s * .44, s * .21, s * .44, s * .21, s * .46, 0)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*ink); c.set_line_width(s * .24); c.stroke_preserve(); c.set_source_rgb(*Y_); c.set_line_width(s * .18); c.stroke(); path(c, ('M', -s * .40, -s * .01), ('C', -s * .30, s * .09, 0, s * .12, s * .16, s * .10)); c.set_source_rgba(1, 1, 1, .5 * lit); c.set_line_width(s * .035); c.stroke()
        line(c, [(s * .46, s * .02), (s * .50, -s * .24)], s * .20, ink); line(c, [(s * .46, s * .02), (s * .50, -s * .24)], s * .14, Y_); hx, hy = s * .52, -s * .32 + s * .008 * math.sin(t * 4); c.new_path(); c.arc(hx, hy, s * .135, 0, 7); fill_stroke(c, Y_, lw, ink); path(c, ('M', hx + s * .10, hy - s * .02), ('C', hx + s * .20, hy - s * .05, hx + s * .28, hy, hx + s * .27, hy + s * .04), ('C', hx + s * .22, hy + s * .08, hx + s * .14, hy + s * .08, hx + s * .10, hy + s * .06), 'Z'); fill_stroke(c, mt('FF8A3C', lit), lw * .9, ink); c.new_path(); c.arc(hx + s * .03, hy - s * .03, s * .024, 0, 7); fillc(c, ink)
    c.restore()
def swimmer42(c, x, y, s, t, fn=None, lit=1.0, ring=True, face=1, **k):
    """Our hero (or whoever fn draws) with the duck around him."""
    hip = y - s * .36
    if ring: ring42(c, x, hip, s * .46, t, 'back', lit, face)
    r = fn(c, x, y, s) if fn else heropack(c, x, y, s, t, lit=lit, facing=face, **k)
    if ring: ring42(c, x, hip, s * .46, t, 'front', lit, face)
    return r
def nodive42(c, x, y, s, k, t=0.0):
    """The sign with the red ring: a little man who dives, and it says no."""
    if k <= .02: return
    c.save(); c.translate(x, y); c.scale(k, k); c.new_path(); c.arc(0, 0, s, 0, 7); fill_stroke(c, PAPER, s * .10); c.new_path(); c.arc(s * .30, -s * .20, s * .165, 0, 7); fillc(c, INK); [line(c, P_, s * w_, INK) for P_, w_ in (([(s * .08, -s * .22), (-s * .26, -s * .10)], .24), ([(-s * .28, -s * .10), (-s * .40, -s * .44), (-s * .62, -s * .30)], .14), ([(s * .06, -s * .16), (s * .30, s * .10), (s * .56, s * .22)], .12))]; [line(c, [(-s * .52 + i * s * .27, s * .50 + s * .05 * (i % 2)), (-s * .38 + i * s * .27, s * .50 + s * .05 * ((i + 1) % 2))], s * .075, rgb('3E8FC4')) for i in range(4)]
    c.new_path(); c.arc(0, 0, s * .86, 0, 7); c.set_source_rgb(*rgb('F0283C')); c.set_line_width(s * .19); c.stroke(); line(c, [(-s * .58, s * .58), (s * .58, -s * .58)], s * .15, rgb('F0283C')); c.new_path(); c.arc(0, 0, s, 0, 7); c.set_source_rgb(*INK); c.set_line_width(s * .09); c.stroke(); c.restore()

# ---------------- under water ----------------
WL42 = 800
def under42(c, t, tod='gold'):
    """Cut open: air above y = 800, water below."""
    P = P42(tod)
    def f(c):
        sky42(c, P, 800); cloudy42(c, P, 4, 4, 300, 560); ridge42(c, 740, 56, 6, P['far']); ridge42(c, 776, 34, 7, P['hill']); firs42(c, -240, 1330, 806, 92, P['near'], 5, 27)
        c.rectangle(-260, 800, 1600, 1500); lgrad(c, 0, 800, 0, 1900, ((0, '4FB4BE'), (.45, '2A7F9C'), (1, '123F62'))); c.fill()
        for i in range(6): x = -140 + 230 * i; poly(c, [(x, 800), (x + 90, 800), (x - 130, 1900), (x - 330, 1900)]); fillc(c, (1, 1, .85), .055)
        ridge42(c, 1800, 26, 5, '2C5F5A', y1=2300); R = random.Random(9)
        for i in range(16): x = R.uniform(-200, 1280); h = R.uniform(120, 330); path(c, ('M', x, 1840), ('C', x + 30, 1840 - h * .4, x - 30, 1840 - h * .7, x + 14, 1840 - h)); c.set_source_rgba(*rgb('2F7A5E'), .9); c.set_line_width(R.uniform(9, 17)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    back42(c, f'under-{tod}', f); pts = [(x, 800 + 7 * math.sin(x * .013 + t * 2.4) + 4 * math.sin(x * .031 - t * 3.1)) for x in range(-260, 1360, 24)]; c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.line_to(1360, 832); c.line_to(-260, 832); c.close_path(); fillc(c, '6FCAD0'); line(c, pts, 10, (.93, 1, 1), .95)
    return P
def waiter42(t, x=700, y=796, s=450, n=1500):
    """A swarm in the shape of somebody who waits: one hand on the hip, the other one with a watch in front of its face, and a foot that taps. Gives back the points, the place of the watch and the middle of the head."""
    k = s / 1000; O = np.array([540, 960]); W_ = (1, 1, 1)
    def body(c): c.save(); c.translate(540, 960); c.arc(0, -868, 128, 0, 7); c.fill(); path(c, ('M', -40, -760), ('C', -170, -720, -176, -560, -120, -400), ('L', 120, -400), ('C', 176, -560, 170, -720, 40, -760), 'Z'); c.fill(); line(c, [(-62, -420), (-86, -40)], 92, W_); line(c, [(-96, -26), (-20, -26)], 62, W_); line(c, [(62, -420), (108, -50)], 92, W_); line(c, [(120, -650), (276, -540), (134, -440)], 62, W_); c.restore()
    def arm(c): c.save(); c.translate(540, 960); line(c, [(-120, -650), (-270, -560), (-190, -700)], 60, W_); c.restore()
    def foot(c): c.save(); c.translate(540, 960); line(c, [(112, -26), (216, -26)], 62, W_); c.restore()
    A = mask42('waitbody', body, int(n * .82)) - O; B = mask42('waitarm', arm, int(n * .12), 2) - O; F = mask42('waitfoot', foot, int(n * .06), 3) - O
    up = max(0, math.sin(t * 9.5)) * .42; d = F - np.array([104, -14]); F = np.stack([104 + d[:, 0] * math.cos(-up) - d[:, 1] * math.sin(-up), -14 + d[:, 0] * math.sin(-up) + d[:, 1] * math.cos(-up)], 1); lift = 12 * math.sin(t * 3); B = B + np.array([0, lift]); P_ = np.concatenate([A, B, F]) * k + np.array([x, y]); return P_, (x - 214 * k, y + (-690 + lift) * k), (x, y - 868 * k)
def watch42(c, x, y, r, t, lit=1.0):
    ink = mink(lit); rr(c, x - r * .42, y - r * 1.5, r * .84, r * 3.0, r * .2); fill_stroke(c, mt('8E5C3A', lit), r * .16, ink); c.new_path(); c.arc(x, y, r, 0, 7); fill_stroke(c, mt('FFFDF4', lit), r * .22, ink); a = t * 6.283 / 2.2; line(c, [(x, y), (x + r * .60 * math.sin(a), y - r * .60 * math.cos(a))], r * .14, ink); line(c, [(x, y), (x + r * .42 * math.sin(a / 12 + 1), y - r * .42 * math.cos(a / 12 + 1))], r * .17, rgb('F0283C'))
def diver42(c, x, y, r, t, mood='scared', hold=True):
    """Him under water, with his cheeks full of air and two fingers on his nose."""
    bust(c, x, y, r, t, hands=((-1.35, .55 + .14 * math.sin(t * 5)), None), bends=(-1, 1), mood=mood, look=(.35, -1.0), tilt=.04 * math.sin(t * 2.4))
    [(oval(c, x + m * r * .60, y + r * .42, r * .27, r * .24), fill_stroke(c, mix(MOON, rgb('F29BC0'), .35), r * .075)) for m in (-1, 1)]; oval(c, x, y + r * .52, r * .09, r * .05); fillc(c, INK)
    if hold: sh = (x + r * .82, y + r * 1.75); h = (x + r * .20, y + r * .34); arm3(c, sh, (x + r * 1.42, y + r * 1.05), h, r)

# ---------------- he runs ----------------
def hood42(c, hd, r, t, lit=1.0, face=1, look=(.5, 0)):
    """His jacket pulled up over his head: only the cap on top, and two eyes in the dark. hd: the middle of his head."""
    x, y = hd; ink = mink(lit); path(c, ('M', x - r * 1.16, y + r * 1.15), ('C', x - r * 1.42, y + r * .1, x - r * 1.20, y - r * .72, x, y - r * .78), ('C', x + r * 1.20, y - r * .72, x + r * 1.42, y + r * .1, x + r * 1.16, y + r * 1.15), 'Z'); fill_stroke(c, mt(TEAL, lit), r * .13, ink)
    ox = x + face * r * .24; oval(c, ox, y + r * .10, r * .80, r * .52); fill_stroke(c, (.05, .06, .14), r * .12, ink)
    for m in (-1, 1): ex, ey = ox + m * r * .30 + look[0] * r * .06, y + r * .08; oval(c, ex, ey, r * .20, r * .24); fillc(c, (1, 1, 1)); oval(c, ex + look[0] * r * .08, ey + look[1] * r * .08, r * .085, r * .10); fillc(c, INK)
    c.save(); c.translate(x, y - r * .30); (c.scale(face, 1) if face < 0 else None); cap(c, r * .98, r * .115, True, mt(EMBER, lit)); c.restore()
def runner42(c, x, y, s, ph, t, lit=1.0, hooded=True, duck=True, face=1):
    """Running, hands at the collar. ph: where he is in his step."""
    a = math.sin(ph); f = ((-.02 + .20 * a, -.10 * max(0, math.cos(ph))), (-.02 - .20 * a, -.10 * max(0, -math.cos(ph)))); hop = abs(math.cos(ph)) * s * .045
    def fn(c, x, y, s):
        old = rig.head      # his head is in the jacket, so it is not drawn
        if hooded: rig.head = lambda *a, **k: None
        try: return heropack(c, x, y, s, t, facing=face, feet=f, hands=((-.13, -.17), (.17, -.16)), lean=.20 * face, mood='scared', look=(1, 0), lit=lit)
        finally: rig.head = old
    r = swimmer42(c, x, y - hop, s, t, fn, lit, duck, face); (hood42(c, r['head'], r['r'], t, lit, face) if hooded else None)
    if hooded:      # his two mittens hold it from outside
        for m in (-1, 1): X, Y = r['head'][0] + m * r['r'] * 1.12, r['head'][1] + r['r'] * .42; c.new_path(); c.arc(X, Y, s * .042, 0, 7); fill_stroke(c, mt(EMBER, lit), s * .020, mink(lit))
    return r
def swatter42(c, x, y, s, rot, lit=1.0):
    """For flies. Not for this."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); line(c, [(0, .1), (0, -.62)], .085, ink); line(c, [(0, .1), (0, -.62)], .045, mt('C9D0DE', lit)); rr(c, -.25, -1.18, .50, .58, .10); fill_stroke(c, mt('F2578A', lit), .05, ink); [line(c, [(-.17 + .085 * i, -1.10), (-.17 + .085 * i, -.68)], .020, ink, .55) for i in range(5)]; [line(c, [(-.18, -1.04 + .10 * i), (.18, -1.04 + .10 * i)], .020, ink, .55) for i in range(4)]; c.restore()

# ---------------- the parking spot ----------------
CARY = 'F4C22E'
def _lot42(P, tod):
    def f(c):
        sky42(c, P, 800); (sun_(c, P['sun'][0], P['sun'][1] + 30, 46, 0, .9) if P['sun'] else None); cloudy42(c, P, 6, 4, 330, 560); ridge42(c, 736, 60, 11, P['far']); ridge42(c, 776, 40, 13, P['hill']); firs42(c, -250, 1330, 812, 96, P['near'], 7, 28)
        c.rectangle(-260, 808, 1600, 190); lgrad(c, 0, 808, 0, 990, ((0, P['water'][0]), (1, P['water'][1]))); c.fill(); R = random.Random(2); [line(c, [(x, y), (x + w, y)], 4, mix(rgb(P['water'][0]), (1, 1, 1), .5), .5 if P['lit'] > .6 else .2) for x, y, w in [(R.uniform(-240, 1280), R.uniform(824, 960), R.uniform(40, 130)) for _ in range(22)]]
        firs42(c, 830, 1420, 1010, 560, P['near'], 31, 170); firs42(c, -260, 60, 1010, 640, P['near'], 33, 170)
        c.new_path(); c.move_to(-260, 984); [c.line_to(x, 984 + 8 * math.sin(x * .011)) for x in range(-260, 1361, 40)]; c.line_to(1360, 2300); c.line_to(-260, 2300); c.close_path(); lgrad(c, 0, 984, 0, 1220, ((0, P['grass'][0]), (1, P['grass'][1]))); c.fill_preserve(); c.set_source_rgba(*mink(P['lit']), .7); c.set_line_width(8); c.stroke()
        path(c, ('M', -260, 1110), ('C', 200, 1088, 800, 1088, 1360, 1112), ('L', 1360, 2300), ('L', -260, 2300), 'Z'); lgrad(c, 0, 1090, 0, 1800, ((0, P['road'][0]), (1, P['road'][1]))); c.fill_preserve(); c.set_source_rgba(*mink(P['lit']), .5); c.set_line_width(7); c.stroke(); R = random.Random(12)
        for i in range(60): y = 1120 + 780 * R.random() ** 1.4; x = R.uniform(-240, 1340); q = 5 + (y - 1100) * .016; oval(c, x, y, q, q * .5); fillc(c, P['road'][1], .85)
        for i in range(46): x = R.uniform(-250, 1340); y = R.uniform(1004, 1092); line(c, [(x, y), (x + R.uniform(-8, 8), y - R.uniform(16, 38))], 5, mix(rgb(P['grass'][0]), INK, .20))
    return f
CX42, CY42, CS42 = 540, 1176, 900      # where the car stands, and how long it is
GAPX, GAPY = CX42 - CS42 / 2 + .52 * CS42, CY42 - .505 * CS42      # the gap at the top of his window
def inwin42(c, i, bx, him=None): pass
def lot42(c, t, tod='gold', car=True, him=None, door=0.0, dx=0.0, lit=None, bow_=0.0, inside=0.0, shake_=0.0, cardx=None):
    """His car next to the lake, from the side, nose to the right. him: a dict with his face (he sits behind the front window)."""
    P = P42(tod); back42(c, f'lot-{tod}', _lot42(P, tod), dx); L_ = lit if lit is not None else P['lit'] * .97 + .03
    if car:
        def who(c, i, bx):
            if i == 1 and him is not None: head(c, .478, -.378, .060, lw=.0085, halo=False, **him)
        jx = shake_ * 7 * math.sin(t * 60); side26(c, CX42 + (dx if cardx is None else cardx) + jx, CY42, CS42, 'hatch', CARY, L_, inside=inside, who=who if him is not None else None, door=door)
    return P
def carmask42():
    """Where bees can sit on the car."""
    from assets_poles import BODY26
    def f(c): c.save(); c.translate(CX42 - CS42 / 2, CY42); c.scale(CS42, CS42); path(c, *BODY26['hatch'][0]); c.fill(); c.new_path(); c.arc(.205, -.082, .085, 0, 7); c.fill(); c.new_path(); c.arc(.795, -.082, .085, 0, 7); c.fill(); c.restore()
    return f
def coat42(n=1500): return mask42('carcoat', carmask42(), n, 4)

# ---------------- in the car ----------------
WR42 = [(792, 946), (780, 566), (1052, 470), (1110, 1046)]      # his window (the right one in the picture): far below, far above, near above, near below
WL42_ = [(1080 - x, y) for x, y in WR42]
WB42 = [(372, 742), (398, 560), (682, 560), (708, 742)]
def inset42(P_, k): cx, cy = sum(p[0] for p in P_) / len(P_), sum(p[1] for p in P_) / len(P_); return [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in P_]
def rpoly42(c, P_, r=34):
    """A polygon with round corners."""
    n = len(P_); c.new_path()
    for i in range(n):
        a, b, d = P_[i - 1], P_[i], P_[(i + 1) % n]; la, ld = math.hypot(a[0] - b[0], a[1] - b[1]), math.hypot(d[0] - b[0], d[1] - b[1]); p, q = (b[0] + (a[0] - b[0]) * r / la, b[1] + (a[1] - b[1]) * r / la), (b[0] + (d[0] - b[0]) * r / ld, b[1] + (d[1] - b[1]) * r / ld); (c.move_to(*p) if i == 0 else c.line_to(*p)); c.curve_to(b[0], b[1], b[0], b[1], *q)
    c.close_path()
def winbees42(key, P_, n, seed):
    def f(c): rpoly42(c, P_); c.fill()
    return mask42('win-' + key, f, n, seed)
def scenery42(c, tod, dx=0.0, dy=0.0):
    """What one sees through the windows: sky, hills, firs."""
    P = P42(tod)
    def f(c): sky42(c, P, 860); (sun_(c, 150, 700, 40, 0, .8) if tod in ('gold', 'dusk') else sun_(c, 930, 720, 40, 0, .8) if tod == 'dawn' else None); ridge42(c, 800, 60, 5, P['far']); ridge42(c, 850, 40, 8, P['hill']); c.rectangle(-260, 870, 1600, 1500); lgrad(c, 0, 870, 0, 1200, ((0, P['water'][0]), (1, P['water'][1]))); c.fill(); firs42(c, -260, 330, 1040, 430, P['near'], 41, 120); firs42(c, 770, 1420, 1040, 470, P['near'], 43, 130)
    back42(c, f'scene-{tod}', f, dx, dy)
def inside42(c, t, tod='gold', tod2=None, k2=0.0, him=None, cover=0.0, gap=1.0, lamp=None, lit=None, seat2=None, hand=0.0, hum=0.0, hx=560, hy=880, hr=172, still=0.0, part=None, front=None, wheel=True, bow_=0.0, dome=0.0):
    """His car from the dashboard, looking back at him. cover: how much of the windows is full of bees (0 to 1). gap: how far his window stays open at the top. lamp: (x, y, strength) of a light outside, one sees it between the bees. part: (x, y, r) a place on the glass that the bees leave free. him(c, x, y, r) draws him, seat2(c) whoever sits next to him, front(c) what is before both."""
    P = P42(tod); L_ = lit if lit is not None else {'gold': .80, 'dusk': .62, 'night': .36, 'dawn': .86}[tod]; L_ = lerp(L_, L_ * .72, cover) + (.22 * lamp[2] if lamp else 0); ink = mink(L_); q = lambda v: mt(v, L_)
    c.rectangle(-300, -300, W + 600, H + 600); fillc(c, q('5A4A72')); path(c, ('M', -300, -300), ('L', 1380, -300), ('L', 1380, 470), ('C', 900, 400, 180, 400, -300, 470), 'Z'); lgrad(c, 0, 250, 0, 470, ((0, q('8A7BA6')), (1, q('6C5D8A')))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(12); c.stroke()
    warm = P['sky'][3]; bg = {'gold': 'FFD98A', 'dusk': 'F2A070', 'night': '2C4C84', 'dawn': 'FFC890'}[tod]
    for key, W_, n in (('back', WB42, 74), ('left', WL42_, 190), ('right', WR42, 190)):
        c.save(); rpoly42(c, W_); c.clip(); scenery42(c, tod, 0, -60 if key == 'back' else 0)
        if tod2 and k2 > .01: c.push_group(); scenery42(c, tod2, 0, -60 if key == 'back' else 0); c.pop_group_to_source(); c.paint_with_alpha(k2)
        if cover > .02:
            c.set_source_rgba(*rgb(bg), .55 * cover); c.paint()
            if lamp and lamp[2] > .01: glow(c, lamp[0], lamp[1], 620, SUN, .95 * lamp[2]); glow(c, lamp[0], lamp[1], 300, SUN_L, 1.0 * lamp[2]); glow(c, lamp[0], lamp[1], 130, (1, .98, .86), 1.0 * lamp[2])
            if hand > .02 and key == 'right' and part: palm42(c, part[0], part[1] + 16, 92, hand, t)
            B_ = winbees42(key, inset42(W_, .985), n, 6); u = rnd42(len(B_), 6)['u'][:, 0]; keep = u < cover * 1.05; B_ = B_[keep]
            if part and key == 'right': d = np.hypot(B_[:, 0] - part[0], B_[:, 1] - part[1]); B_ = B_[d > part[2]] if part[2] > 1 else B_
            c.save(); top = [(W_[1][0], W_[1][1] + 20 * gap), (W_[2][0], W_[2][1] + 40 * gap), (1300, W_[2][1] + 40 * gap), (1300, 1400), (600, 1400), (600, W_[1][1] + 20 * gap)] if key == 'right' else None
            if top: poly(c, top); c.clip()
            dk = {'gold': .55, 'dusk': .62, 'night': .80, 'dawn': .45}[tod]; bees42(c, B_, (44 if key != 'back' else 38) * (1 + .16 * hum), t * (1 - .85 * still), 6, .12 + .10 * hum, lerp(.62, 1.0, L_), 1.0, True, dk - (.35 * lamp[2] if lamp else 0)); c.restore()
            if lamp and lamp[2] > .01: c.save(); c.set_operator(cairo.OPERATOR_ADD); glow(c, lamp[0], lamp[1], 430, rgb('B06E1C'), .62 * lamp[2]); glow(c, lamp[0], lamp[1], 170, rgb('D09A40'), .60 * lamp[2] * (0 if part else 1)); c.restore()
        if key == 'right' and gap > .02: poly(c, [(W_[1][0] - 4, W_[1][1] - 40), (W_[2][0] + 90, W_[2][1] - 40), (W_[2][0] + 90, W_[2][1] + 36 * gap), (W_[1][0] - 4, W_[1][1] + 18 * gap)]); fillc(c, mix(rgb(P['sky'][2]), (1, 1, 1), .25), .92); line(c, [(W_[1][0] - 4, W_[1][1] + 20 * gap), (W_[2][0] + 90, W_[2][1] + 38 * gap)], 9, (.88, .97, 1), .95)
        poly(c, [(W_[0][0] + 40, W_[0][1]), (W_[1][0] + 60, W_[1][1]), (W_[1][0] + 100, W_[1][1]), (W_[0][0] + 80, W_[0][1])]); fillc(c, (1, 1, 1), .10); c.restore(); rpoly42(c, W_); c.set_source_rgb(*ink); c.set_line_width(26 if key != 'back' else 18); c.stroke_preserve(); c.set_source_rgb(*q('7A6A98')); c.set_line_width(8); c.stroke()
    if bow_ > .02: bow(c, 962, 512, 104 * bow_, t, .4, min(1, L_ + .3))
    rr(c, 250, 786, 580, 90, 40); fill_stroke(c, q('4E4468'), 13, ink)      # the back seat
    for sx in (212, 628): rr(c, sx - 78, 700, 156, 118, 44); fill_stroke(c, q('6A5E92'), 14, ink); rr(c, sx - 168, 806, 336, 1300, 96); fill_stroke(c, q('5E5284'), 15, ink); [line(c, [(sx + m * 104, 850), (sx + m * 116, 1900)], 7, ink, .45) for m in (-1, 1)]
    if seat2: seat2(c)
    if him: him(c, hx, hy, hr)
    if dome > .01: glow(c, 540, 300, 700, SUN_L, .30 * dome)
    if front: front(c)
    if wheel: c.save(); c.translate(720, 1640); c.scale(1, .52); [(c.new_path(), c.arc(0, 0, 330, math.pi, 2 * math.pi), c.set_source_rgb(*v), c.set_line_width(w), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for w, v in ((92, ink), (58, q('3C3658')))]; c.restore(); path(c, ('M', -300, 1640), ('C', 200, 1560, 900, 1560, 1380, 1640), ('L', 1380, 2300), ('L', -300, 2300), 'Z'); fill_stroke(c, q('3A3254'), 15, ink); [(rr(c, 120 + 150 * i, 1690, 110, 70, 20), fill_stroke(c, q('2A2440'), 9, ink)) for i in range(2)]
    return P
def gapclose42(c, t, tod, up, peek=0.0, him=None, lit=1.0, n=1, tape=0.0):
    """The top of his window, from near. up: 0 is open, 1 as far as it goes, and that is an inch too low. peek: who looks in over the edge."""
    P = P42(tod); ink = mink(lit); q = lambda v: mt(v, lit); scenery42(c, tod, 60, -120); edge = lerp(1250, 610, up)
    if peek > .01:
        for i in range(n): x = 540 + (i - (n - 1) / 2) * 260; y = lerp(edge + 120, edge - 8, ease(peek)); bee42(c, x - 60, y + 40, 330, t, 1 if i % 2 == 0 else -1, 'calm', (0, .8), hat='hard' if n > 1 else None, lit=lit, seed=i * 3, fly=False)
    path(c, ('M', -300, edge), ('L', 1400, edge - 26), ('L', 1400, 2300), ('L', -300, 2300), 'Z'); c.set_source_rgba(.80, .93, 1, .34); c.fill(); line(c, [(-300, edge), (1400, edge - 26)], 26, mix(ink, rgb('5E7FA6'), .55)); line(c, [(-300, edge - 3), (1400, edge - 29)], 12, (.90, .98, 1), .95); [(poly(c, [(x, edge), (x + 110, edge), (x - 420, 2200), (x - 530, 2200)]), fillc(c, (1, 1, 1), .13)) for x in (380, 620, 1120)]
    path(c, ('M', -300, -300), ('L', 1400, -300), ('L', 1400, 474), ('C', 900, 498, 200, 510, -300, 520), 'Z'); fill_stroke(c, mt(CARY, lit), 20, ink); line(c, [(-300, 548), (1400, 502)], 30, ink); line(c, [(-300, 470), (1400, 426)], 9, mix(rgb(CARY), (1, 1, 1), .5), .6)
    if tape > .01: x0 = 540; h = (edge - 8) - 536; [line(c, [(x0 + m * 60, 530), (x0 + m * 60, edge - 10)], 9, rgb('F0283C')) for m in ()]; rr(c, x0 - 34, 534, 68, max(4, h * tape), 6); fill_stroke(c, SUN, 9, ink); [line(c, [(x0 - 26, 546 + 13 * i), (x0 - (4 if i % 2 else -6), 546 + 13 * i)], 5, ink) for i in range(int(max(0, h * tape - 14) / 13))]
    if him: him(c)
    return edge
def face42(c, x, y, r, t=0.0, mood='calm', look=(0, 0), lit=1.0, hat=None, blink=0.0, hands=None, talk=0.0, ant=1.0):
    """A bee's head from the front. hands: how far below its middle the edge is that it holds on to."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = r * .13; c.save(); c.translate(x, y); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for m in (-1, 1): sw = r * .06 * math.sin(t * 6 + m); path(c, ('M', m * r * .34, -r * .86), ('C', m * r * .40, -r * 1.5 * ant, m * r * .7 + sw, -r * 1.7 * ant, m * r * .95 + sw, -r * 1.62 * ant)); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); c.new_path(); c.arc(m * r * .97 + sw, -r * 1.62 * ant, r * .14, 0, 7); fillc(c, ink)
    c.new_path(); c.arc(0, 0, r, 0, 7); fill_stroke(c, q(HON_L), lw, ink); oval(c, -r * .4, -r * .55, r * .28, r * .13, -.5); fillc(c, (1, 1, 1), .45 * lit); lx, ly = look[0] * r * .16, look[1] * r * .14
    for m in (-1, 1):
        oval(c, m * r * .62 + lx * .5, r * .34 + ly * .5, r * .16, r * .10); fillc(c, q('F0808C'), .7); ex, ey = m * r * .36 + lx, -r * .04 + ly
        if blink > .5 or mood == 'happy': c.new_path(); c.arc(ex, ey + r * .05, r * .15, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
        elif mood == 'wow': oval(c, ex, ey, r * .25, r * .30); fillc(c, q('FFFFFF')); oval(c, ex, ey, r * .25, r * .30); c.set_source_rgb(*ink); c.set_line_width(lw * .65); c.stroke(); oval(c, ex + lx * .3, ey + ly * .3, r * .10, r * .13); fillc(c, ink)
        else: oval(c, ex, ey, r * .15, r * .22); fillc(c, ink); oval(c, ex + r * .045, ey - r * .09, r * .05, r * .06); fillc(c, (1, 1, 1), lit)
        if mood == 'stern': line(c, [(ex - m * r * .22, ey - r * .26), (ex + m * r * .22, ey - r * .40)], lw * .9, ink)
    if talk > .08: oval(c, lx, r * .48 + ly, r * .16, r * (.05 + .16 * min(1, talk))); fillc(c, ink)
    else: c.new_path(); c.arc(lx, r * .30 + ly, r * .19, math.pi * .15, math.pi * .85); c.set_source_rgb(*ink); c.set_line_width(lw * .75); c.stroke()
    if hat == 'hard': hardhat42(c, 0, -r * .06, r * .98, lit)
    if hands is not None: [(oval(c, m * r * 1.02, hands, r * .20, r * .14), fillc(c, ink)) for m in (-1, 1)]
    c.restore()

# ---------------- the windshield, and the dance on it ----------------
ANG42 = .62      # which way the hollow tree is: so far to the right of the sun
def eight42(u, x, y, A=ANG42, L_=330, w=130):
    """The dance: straight on with a wiggle, back around one side, straight on, back around the other side. u counts the rounds. Gives back x, y, where the head points and how far the tail is out."""
    n, p = int(math.floor(u)), u % 1; sd = 1 if n % 2 == 0 else -1; d = (math.sin(A), -math.cos(A)); e = (math.cos(A) * sd, math.sin(A) * sd)
    if p < .5: k = p / .5; j = L_ * (k - .5); return x + d[0] * j, y + d[1] * j, A, .50 * math.sin(u * 2 * math.pi * 15)
    k = (p - .5) / .5; a = math.pi * k; X, Y = x + d[0] * L_ / 2 * math.cos(a) + e[0] * w * math.sin(a), y + d[1] * L_ / 2 * math.cos(a) + e[1] * w * math.sin(a); vx, vy = -d[0] * L_ / 2 * math.sin(a) + e[0] * w * math.cos(a), -d[1] * L_ / 2 * math.sin(a) + e[1] * w * math.cos(a); return X, Y, math.atan2(vx, -vy), 0.0
def trail42(c, fn, u, back=1.0, n=46, col=(1, 1, 1), r=10.0, ink=INK):
    """Dots where she has been."""
    for w, v_ in ((5.0, ink), (0, col)):
        for i in range(1, n): v = u - back * i / n; X, Y = fn(v)[:2]; c.new_path(); c.arc(X, Y, r * (1 - .4 * i / n) + w, 0, 7); fillc(c, v_, (1 - i / n) ** .6)
def round42(u, x, y, r=92): a = u * 2 * math.pi; return x + r * math.cos(a), y + r * math.sin(a), a + math.pi, .10 * math.sin(u * 40)
GL42 = [(30, 1240), (92, 470), (150, 400), (930, 400), (988, 470), (1050, 1240)]
_a42 = None
def crowd42(n=64, seed=9, x=540, y=800, rx=330, ry=300):
    """Who watches: bees around the free place in the middle, each with its head toward it."""
    R = random.Random(seed); out = []; k = 0
    while len(out) < n and k < 9000:
        k += 1; X, Y = R.uniform(70, 1010), R.uniform(430, 1230); d = math.hypot((X - x) / rx, (Y - y) / ry)
        if d < 1.0 or any(math.hypot(X - a, Y - b) < 66 for a, b, _, _ in out): continue
        out.append((X, Y, math.atan2(x - X, -(y - Y)) + R.uniform(-.25, .25), R.uniform(76, 98)))
    return out
CROWD42 = crowd42()
def glass42(c, t, tod='gold', tod2=None, k2=0.0, crowd=1.0, lit=1.0, sway=1.0, only=None, mid=None, beat=0.0, dash=True, dark=0.0):
    """The windshield from the driver's seat. mid(c): what goes on in the middle. crowd: how many of them watch. beat: they sway."""
    P = P42(tod); scenery42(c, tod, 0, 40)
    if tod2 and k2 > .01: c.push_group(); scenery42(c, tod2, 0, 40); c.pop_group_to_source(); c.paint_with_alpha(k2)
    wash(c, (.03, .04, .12), dark); g = cairo.LinearGradient(0, 400, 1080, 1240); [g.add_color_stop_rgba(p, 1, 1, 1, a) for p, a in ((0, .20), (.30, .03), (.42, .15), (.55, .02), (1, .0))]; c.set_source(g); c.paint()
    if mid: mid(c, 0)
    for i, (x, y, a, s) in enumerate(CROWD42[:int(len(CROWD42) * crowd)]):
        b = .13 * math.sin(t * 6.4 + (0 if beat else i * 1.7)) * sway; top42(c, x, y, s, a + b, .10 * math.sin(t * 7 + i), t, lit, 0, seed=i)
    if mid: mid(c, 1)
    ink = mink(.8 * lit); L_ = .62 * lit; path(c, ('M', -400, -400), ('L', 1480, -400), ('L', 1480, 2400), ('L', 1080, 2400), ('L', 1040, 1240), ('L', 978, 470), ('C', 972, 420, 950, 400, 900, 396), ('L', 180, 396), ('C', 130, 400, 108, 420, 102, 470), ('L', 40, 1240), ('L', 0, 2400), ('L', -400, 2400), 'Z'); fill_stroke(c, mt('6C5D8A', L_), 20, ink)
    if dash: path(c, ('M', -400, 1290), ('C', 100, 1200, 980, 1200, 1480, 1290), ('L', 1480, 2400), ('L', -400, 2400), 'Z'); fill_stroke(c, mt('4A4064', L_), 18, ink); c.save(); c.translate(700, 1760); c.scale(1, .72); [(c.new_path(), c.arc(0, 0, 360, 0, 7), c.set_source_rgb(*v), c.set_line_width(w), c.stroke()) for w, v in ((84, ink), (52, mt('342C4C', L_)))]; c.restore()
    return P
def suntop42(c, x, y, t, k=1.0):
    if k > .02: c.save(); c.translate(x, y); c.scale(k, k); glow(c, 0, 0, 150, SUN, .55); [line(c, [(math.cos(a) * 62, math.sin(a) * 62), (math.cos(a) * 84, math.sin(a) * 84)], 14, w) for w in (SUN,) for a in [i * math.pi / 4 + t * .5 for i in range(8)]]; c.new_path(); c.arc(0, 0, 46, 0, 7); fill_stroke(c, SUN, 11); c.restore()
def angle42(c, x, y, k, A=ANG42, up=470, L_=430, t=0.0, a2=1.0):
    """Straight up is the sun, and she dances so far beside it."""
    if k <= .01: return
    c.set_dash([26, 18], -t * 60); line(c, [(x, y), (x, y - up * ease(k * 1.6))], 13, PAPER, .95); c.set_dash([])
    q = ease(ramp(k, .35, .8)); b = A * q
    if q > .01: c.new_path(); c.move_to(x, y); c.arc(x, y, up * .46, -math.pi / 2, -math.pi / 2 + b); c.close_path(); fillc(c, SUN, .42 * a2); c.new_path(); c.arc(x, y, up * .46, -math.pi / 2, -math.pi / 2 + b); c.set_source_rgb(*SUN); c.set_line_width(13); c.stroke(); arrow42(c, (x, y), (x + math.sin(b) * L_, y - math.cos(b) * L_), 24, EMBER)
def arrow42(c, a, b, w=24, col=EMBER, ink=INK, hd=2.6):
    d = math.atan2(b[1] - a[1], b[0] - a[0]); L_ = math.hypot(b[0] - a[0], b[1] - a[1]); h = w * hd; c.save(); c.translate(*a); c.rotate(d); poly(c, [(0, -w / 2), (L_ - h, -w / 2), (L_ - h, -h * .62), (L_, 0), (L_ - h, h * .62), (L_ - h, w / 2), (0, w / 2)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, col, w * .42, ink); c.restore()

# ---------------- the map ----------------
MCAR = (430, 1120)
MTREE = (MCAR[0] + math.sin(ANG42) * 640, MCAR[1] - math.cos(ANG42) * 640)
def _map42(tod):
    P = P42(tod)
    def f(c):
        c.rectangle(-300, -300, 1700, 2700); fillc(c, mix(rgb(P['grass'][0]), rgb(P['grass'][1]), .4)); path(c, ('M', -300, 300), ('C', 60, 420, 180, 620, 120, 860), ('C', 80, 1060, 180, 1160, 120, 1360), ('C', 60, 1560, 100, 1800, -300, 1900), 'Z'); fill_stroke(c, P['water'][1] if False else mix(rgb(P['water'][0]), rgb(P['water'][1]), .35), 12, mink(P['lit'])); path(c, ('M', 380, 2400), ('C', 400, 1800, 300, 1500, 320, 1280), ('C', 340, 1050, 620, 1010, 700, 860), ('C', 790, 700, 560, 560, 600, 300), ('C', 620, 150, 700, 0, 720, -300))
        for w, v in ((86, mink(P['lit'])), (68, rgb(P['road'][0]))): c.set_source_rgb(*v); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve()
        c.new_path(); rr(c, MCAR[0] - 130, MCAR[1] - 100, 230, 210, 60); fillc(c, P['road'][0]); R = random.Random(17); T_ = []
        road = [(380, 2200), (340, 1700), (305, 1500), (320, 1280), (400, 1120), (560, 1010), (690, 880), (720, 760), (640, 600), (600, 420), (610, 250), (700, 0)]
        def far(x, y): return min(math.hypot(x - lerp(a[0], b[0], u), y - lerp(a[1], b[1], u)) for a, b in zip(road, road[1:]) for u in (0, .33, .66)) > 104 and math.hypot(x - MCAR[0], y - MCAR[1]) > 190 and math.hypot(x - MTREE[0], y - MTREE[1]) > 170 and x > 190
        for _ in range(1500):
            x, y = R.uniform(150, 1320), R.uniform(-250, 2350)
            if far(x, y) and all(math.hypot(x - a, y - b) > 62 for a, b, _ in T_): T_.append((x, y, R.uniform(40, 62)))
        for x, y, r in sorted(T_, key=lambda q: q[1]): oval(c, x + 12, y + 16, r, r * .92); fillc(c, INK, .20); c.new_path(); c.arc(x, y, r, 0, 7); fill_stroke(c, mix(rgb(P['near']), rgb(P['grass'][0]), R.uniform(.0, .28)), 8, mink(P['lit'])); oval(c, x - r * .3, y - r * .34, r * .36, r * .24, -.6); fillc(c, (1, 1, 1), .16)
    return f
def cartop42(c, x, y, s, rot=0.0, lit=1.0):
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -.25, -.5, .5, 1.0, .13); fill_stroke(c, mt(CARY, lit), .035, ink); rr(c, -.19, -.24, .38, .20, .05); fill_stroke(c, mt('24304E', lit), .025, ink); rr(c, -.19, .22, .38, .14, .05); fill_stroke(c, mt('24304E', lit), .025, ink); rr(c, -.19, -.02, .38, .22, .04); fillc(c, mix(rgb(CARY), (1, 1, 1), .25)); [(rr(c, m * .24 - .025, y0, .05, .16, .02), fillc(c, ink)) for m in (-1, 1) for y0 in (-.38, .24)]; c.restore()
def map42(c, t, tod='gold', n=0.0, ring=0.0, line_=True):
    """The same place from above, with the sun at the top. n: how far the wiggle has come (1 is half a mile). ring: a circle around the car instead."""
    back42(c, f'map-{tod}', _map42(tod)); x, y = MCAR; d = (math.sin(ANG42), -math.cos(ANG42)); e = (math.cos(ANG42), math.sin(ANG42))
    if line_: c.set_dash([24, 18], -t * 40); line(c, [(x, y - 70), (x, 520)], 11, PAPER, .9); c.set_dash([]); suntop42(c, x, 470, t, .9)
    if n > .01:
        L_ = 560 * n; pts = [(x + d[0] * 80, y + d[1] * 80)]; m = 26
        for i in range(1, m + 1):
            v = i / m
            if v > n: break
            q = 30 * (-1) ** i; pts.append((x + d[0] * (80 + 470 * v) + e[0] * q, y + d[1] * (80 + 470 * v) + e[1] * q))
        for w, v in ((34, INK), (18, SUN)): line(c, pts, w, v)
        for v, lab in ((.5, '1/4'), (1.0, '1/2')):
            if n >= v: k = out_back(min(1, (n - v) * 6 + .35), 1.6); pill(c, lab + ' MILE', x + d[0] * (80 + 470 * v) - e[0] * 178 + (30 if v == 1 else 0), y + d[1] * (80 + 470 * v) - e[1] * 178 + (26 if v == 1 else 0), 44, k, INK, SUN)
    treeicon42(c, *MTREE, 200, t, n)
    if ring > .01: r = 150 + 16 * math.sin(t * 6); c.new_path(); c.arc(x, y, r * ease(ring), 0, 7); c.set_source_rgba(*SUN, .28); c.fill_preserve(); c.set_dash([30, 20], -t * 160); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*SUN); c.set_line_width(14); c.stroke(); c.set_dash([])
    cartop42(c, x, y, 176, .10); return P42(tod)
def treeicon42(c, x, y, s, t=0.0, k=1.0):
    """The hollow tree, as it stands on a map."""
    c.save(); c.translate(x, y + s * .3); c.scale(s, s); oval(c, 0, .06, .42, .10); fillc(c, INK, .30); hollow_(c, .040, 1.0); c.restore()
def hollow_(c, lw, lit, bark='8A6246'):
    """An old tree without a top, one hole in it. One unit high."""
    ink = mink(lit); q = lambda v: mt(v, lit); path(c, ('M', -.34, .06), ('C', -.22, -.04, -.20, -.20, -.20, -.40), ('L', -.23, -.78), ('L', -.15, -.70), ('L', -.10, -.92), ('L', .0, -.76), ('L', .10, -.98), ('L', .15, -.74), ('L', .24, -.86), ('L', .20, -.40), ('C', .20, -.20, .24, -.04, .36, .06), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q(bark), lw, ink); line(c, [(.18, -.52), (.36, -.62), (.42, -.74)], .07 + lw * 1.2, ink); line(c, [(.18, -.52), (.36, -.62), (.42, -.74)], .055, q(bark)); [(oval(c, .44 + dx, -.78 + dy, .09, .07), fill_stroke(c, q('6FA04A'), lw * .8, ink)) for dx, dy in ((-.05, .0), (.06, -.04))]; [line(c, P_, lw * .7, ink, .5) for P_ in ([(-.12, -.10), (-.13, -.30)], [(.10, -.02), (.09, -.20)], [(-.08, -.62), (-.09, -.74)], [(.10, -.62), (.11, -.74)])]; oval(c, .0, -.44, .105, .125); fill_stroke(c, (.10, .07, .10), lw * 1.1, ink)

# ---------------- a family that moves ----------------
def mover42(c, x, y, s, t, face=-1, hold='box', word='', seed=0, hat=None, mood='happy', queen=False, lit=1.0):
    """A bee with something heavy: it hangs below her."""
    bob = 9 * math.sin(t * 4.4 + seed); X = x + face * s * .05; Y = y + s * .33 + bob
    thing42(c, hold, X, Y + (s * .20 if hold == 'lamp' else 0), s * 1.15, lit, word, t); bee42(c, x, y + bob, s, t, face, mood, (0, .3), hat, None, '', lit, .06 * math.sin(t * 3 + seed), 0, 0, True, ((.02, .32), (.18, .32)), seed, queen)
def suitman42(t, x=560, y=1190, s=640, n=1500, wave=1.0):
    """The swarm as somebody with a hat and a suitcase, who waves."""
    k = s / 1000; O = np.array([540, 960]); W_ = (1, 1, 1)
    def body(c):
        c.save(); c.translate(540, 960); c.arc(0, -850, 112, 0, 7); c.fill(); rr(c, -170, -968, 340, 34, 14); c.fill(); rr(c, -104, -1086, 208, 130, 26); c.fill(); path(c, ('M', -40, -752), ('C', -170, -716, -176, -560, -120, -400), ('L', 120, -400), ('C', 176, -560, 170, -716, 40, -752), 'Z'); c.fill(); [(line(c, [(m * 60, -420), (m * 78, -40)], 92, W_), line(c, [(m * 78 - 10, -26), (m * 78 + 62, -26)], 62, W_)) for m in (-1, 1)]
        line(c, [(-122, -640), (-216, -470), (-226, -330)], 60, W_); rr(c, -372, -306, 290, 220, 26); c.fill(); c.restore()
    def arm(c): c.save(); c.translate(540, 960); line(c, [(122, -640), (262, -560), (318, -760)], 60, W_); c.arc(322, -790, 46, 0, 7); c.fill(); c.restore()
    A = mask42('suitbody', body, int(n * .90)) - O; B = mask42('suitarm', arm, int(n * .10), 2) - O; a = wave * .22 * math.sin(t * 9); d = B - np.array([190, -600]); B = np.stack([190 + d[:, 0] * math.cos(a) - d[:, 1] * math.sin(a), -600 + d[:, 0] * math.sin(a) + d[:, 1] * math.cos(a)], 1); return np.concatenate([A, B]) * k + np.array([x, y]), (x, y - 850 * k)
def bigtree42(c, x, y, s, t, lit=1.0, faces=0, sign=None, who=None):
    """The hollow tree from near. faces: how many of them look out of it. who(c, x, y): what sits in its door."""
    c.save(); c.translate(x, y); c.scale(s, s); hollow_(c, .018, lit); c.restore(); hx, hy = x, y - .44 * s; rx, ry = .105 * s, .125 * s
    if faces: c.save(); oval(c, hx, hy, rx, ry); c.clip(); [face42(c, hx + dx * rx, hy + dy * ry, rx * .42, t + i, 'calm', (.3 * math.sin(t * 2 + i), 0), lit * .95) for i, (dx, dy) in enumerate(((-.55, -.45), (.52, -.50), (0, .02), (-.62, .55), (.60, .52), (0, .85), (0, -.95))[:faces])]; c.restore(); oval(c, hx, hy, rx, ry); c.set_source_rgb(*mink(lit)); c.set_line_width(s * .020); c.stroke()
    if who: who(c, hx, hy)
    if sign: w = tw(sign, s * .060) + s * .06; rr(c, x - w / 2, y - .24 * s, w, s * .095, s * .012); fill_stroke(c, mt('F3E2B8', lit), s * .014, mink(lit)); text(c, sign, x, y - .24 * s + s * .069, s * .060, mink(lit)); [(c.new_path(), c.arc(x + m * (w / 2 - s * .018), y - .24 * s + s * .018, s * .006, 0, 7), fillc(c, mink(lit))) for m in (-1, 1)]
def oldboot42(c, x, y, s, lit=1.0):
    """Somebody's old boot, with stink."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); path(c, ('M', -.34, -.92), ('L', -.34, -.10), ('C', -.34, .0, -.30, .02, -.22, .02), ('L', .56, .02), ('C', .70, .0, .68, -.26, .50, -.30), ('C', .34, -.33, .14, -.40, .12, -.52), ('L', .14, -.92), 'Z'); fill_stroke(c, q('7E5A44'), .035, ink); rr(c, -.36, -.04, 1.02, .10, .04); fill_stroke(c, q('3A3040'), .03, ink); oval(c, -.10, -.92, .24, .07); fill_stroke(c, (.10, .07, .10), .035, ink); [line(c, [(.0, -.80 + .11 * i), (.14, -.74 + .11 * i)], .030, q('E8D9B8')) for i in range(4)]; path(c, ('M', .36, -.30), ('C', .42, -.20, .56, -.18, .62, -.12)); c.set_source_rgba(*ink, .6); c.set_line_width(.02); c.stroke(); c.restore()
def stink42(c, x, y, s, t, a=1.0): [(path(c, ('M', x + dx * s, y), ('C', x + (dx + .10) * s, y - s * .20, x + (dx - .10) * s, y - s * .34, x + dx * s + s * .04 * math.sin(t * 5 + i), y - s * .56)), c.set_source_rgba(*rgb('8CB04A'), a), c.set_line_width(s * .05), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for i, dx in enumerate((-.24, 0, .24))]
def mailbox42(c, x, y, s, t=0.0, lit=1.0, open_=1.0, flag=0.0):
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); rr(c, -.06, -.02, .12, 1.3, .02); fill_stroke(c, q('8E5C3A'), .035, ink); path(c, ('M', -.44, 0), ('L', -.44, -.30), ('C', -.44, -.62, .44, -.62, .44, -.30), ('L', .44, 0), 'Z'); fill_stroke(c, q('5C86C4'), .035, ink); path(c, ('M', -.34, -.04), ('L', -.34, -.28), ('C', -.34, -.52, .34, -.52, .34, -.28), ('L', .34, -.04), 'Z'); fill_stroke(c, (.08, .08, .14), .025, ink); path(c, ('M', -.40, .02), ('L', .40, .02), ('L', .46, .02 + .34 * open_), ('L', -.46, .02 + .34 * open_), 'Z'); fill_stroke(c, q('7FA6DC'), .035, ink); line(c, [(.46, -.20), (.60, -.20), (.60, -.44)], .05, ink); rr(c, .50, -.56, .20, .13, .02); fill_stroke(c, q('F0283C'), .025, ink); c.restore()
def queenseat42(c, x, y, s, t, lit=1.0, mood='happy', belt=True):
    """The queen on the seat next to him, with her belt on. x, y: the middle of her head; s: her size."""
    ink = mink(lit); q = lambda v: mt(v, lit); [wing42(c, x + m * s * .34, y + s * .62, s * .44, s * .16, -math.pi / 2 + m * 1.05 + .05 * math.sin(t * 40), lit, .62, s * .022) for m in (-1, 1)]
    def bod(c): path(c, ('M', x - s * .30, y + s * .32), ('C', x - s * .66, y + s * .70, x - s * .62, y + s * 1.62, x, y + s * 1.86), ('C', x + s * .62, y + s * 1.62, x + s * .66, y + s * .70, x + s * .30, y + s * .32), 'Z')
    bod(c); fill_stroke(c, q(HON), s * .05, ink); c.save(); bod(c); c.clip(); [(path(c, ('M', x - s, y + s * Y), ('C', x - s * .4, y + s * (Y + .14), x + s * .4, y + s * (Y + .14), x + s, y + s * Y), ('L', x + s, y + s * (Y + .15)), ('C', x + s * .4, y + s * (Y + .29), x - s * .4, y + s * (Y + .29), x - s, y + s * (Y + .15)), 'Z'), fillc(c, q(BRN))) for Y in (.72, 1.04, 1.36)]; c.restore(); bod(c); c.set_source_rgb(*ink); c.set_line_width(s * .05); c.stroke(); fuzz42(c, x, y + s * .46, s * .42, s * .22, q('F6A93A'), ink, s * .045, 12, 2)
    if belt: [line(c, [(x + s * .62, y + s * .30), (x - s * .52, y + s * 1.52)], w, v) for w, v in ((s * .20, ink), (s * .13, q('C9D0DE')))]
    face42(c, x, y, s * .46, t, mood, (0, 0), lit); crown42(c, x, y - s * .36, s * .34, lit, .06 * math.sin(t * 3))
def beard42(x, y, r, n=170):
    """Where bees hang on his chin."""
    def f(c): path(c, ('M', 540 - 95, 940), ('C', 540 - 110, 1040, 540 - 70, 1150, 540, 1172), ('C', 540 + 70, 1150, 540 + 110, 1040, 540 + 95, 940), ('C', 540 + 60, 985, 540 - 60, 985, 540 - 95, 940), 'Z'); c.fill()
    return (mask42('beard', f, n, 3) - np.array([540, 880])) * (r / 100) + np.array([x, y])

# ---------------- the carpool lane ----------------
VPL = (540, 640)
NZ42 = 2.0
def pl42(X, Z, h=0.0, H_=3.9, f=743): return VPL[0] + f * X / Z, VPL[1] + f * (H_ - h) / Z
def lane42(c, t, tod='dawn', v=16.0, own=None, sign=1.0, k=0.0):
    """A road from above and behind: on the left the lane with the diamonds, on the right everybody else, and they stand. own(c, x, y, m): what drives on the left, m: pixels in a yard."""
    P = P42(tod)
    def f(c): sky42(c, P, 660); sun_(c, 880, 560, 40, 0, .9); cloudy42(c, P, 9, 4, 420, 540); ridge42(c, 612, 60, 15, P['far']); ridge42(c, 640, 34, 16, P['hill']); c.rectangle(-260, 652, 1600, 1700); lgrad(c, 0, 652, 0, 1500, ((0, P['grass'][0]), (1, P['grass'][1]))); c.fill(); firs42(c, -260, 1360, 664, 60, P['near'], 5, 26)
    back42(c, f'lane-{tod}', f); road = [(-4.1, NZ42), (-4.1, 90), (9.6, 90), (9.6, NZ42)]; poly(c, [pl42(*q) for q in road]); lgrad(c, 0, 660, 0, 1900, ((0, 'A896B4'), (1, '6E6888'))); c.fill()
    for X, col, w in ((-3.6, PAPER, .16), (9.2, PAPER, .16), (.18, SUN, .14), (.42, SUN, .14)): poly(c, [pl42(X - w / 2, NZ42), pl42(X - w / 2, 90), pl42(X + w / 2, 90), pl42(X + w / 2, NZ42)]); fillc(c, col)
    for X in (3.9, 7.4 - .1): [(poly(c, [pl42(X - .08, max(NZ42, z)), pl42(X - .08, z + 3), pl42(X + .08, z + 3), pl42(X + .08, max(NZ42, z))]), fillc(c, PAPER)) for z in [((i * 9 - v * t) % 72) + .5 for i in range(8)]]
    for i in range(5):
        z = ((i * 16 - v * t) % 80) + 1.5
        if z > NZ42 + .1: D = [(-1.6, z + NZ42), (-1.05, z + 1.6), (-1.6, z), (-2.15, z + 1.6)]; poly(c, [pl42(X, max(NZ42, Z)) for X, Z in D] + [pl42(*D[0])]); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*PAPER); c.set_line_width(max(1.5, 743 / z * .20)); c.stroke()
    for side, X0 in ((-1, -4.4),): poly(c, [pl42(X0, NZ42), pl42(X0, 90), pl42(X0, 90, .8), pl42(X0, NZ42, .8)]); fill_stroke(c, mt('C9C0D0', P['lit']), 6, mink(P['lit']))
    KN = ('sedan', 'suv', 'van', 'hatch', 'pickup'); CL = ('C8463E', '3E6FB4', 'E8E4EC', '2F8F7C', '7A7F92', '5B4A8C', '35404F', 'A85A7A'); L_ = []
    for ln, X in enumerate((2.15, 5.7)):
        for i in range(11): z = ((i * 6.0 + ln * 3.1 - (v - 1.0) * t) % 66) + 2.0; L_.append((z, X, KN[(i * 3 + ln) % 5], CL[(i * 5 + ln * 3) % 8], i + ln))
    if own: L_.append((4.95, -1.66, None, None, 0))
    if sign > .02:
        for z in (30 - 9 * k,): (x0, y0), (x1, y1) = pl42(-5.0, z), pl42(1.4, z); hh = 743 / z; [rr(c, x - hh * .14, VPL[1] - hh * 3.6, hh * .28, y0 - VPL[1] + hh * 3.6, 3) or fill_stroke(c, mt('8A86A0', P['lit']), 6, mink(P['lit'])) for x in (x0,)]
        sx, sy, sw, sh = 60, 372, 560, 236; rr(c, sx, sy, sw, sh, 24); fill_stroke(c, 'FFFFFF' if False else (1, 1, 1), 13); rr(c, sx + 14, sy + 14, sw - 28, sh - 28, 16); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); poly(c, [(sx + 92, sy + 48), (sx + 140, sy + sh / 2), (sx + 92, sy + sh - 48), (sx + 44, sy + sh / 2)]); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INK); c.set_line_width(17); c.stroke(); text(c, 'CARPOOL', sx + 344, sy + 104, 86, INK); text(c, '2 OR MORE', sx + 344, sy + 186, 68, INK)
    for z, X, kind, col, i in sorted(L_, key=lambda q: -q[0]):
        if z < 2.2: continue
        x, y = pl42(X, z); m = 743 / z
        if kind is None: own(c, x, y, m)
        else: back26(c, x, y, m, kind, col, .96, brake=.9 if (i + int(t * 1.5)) % 3 else .4)
    return P

# ---------------- the one with the light, on the other side of the glass ----------------
def palm42(c, x, y, s, k=1.0, t=0.0, col=(.05, .05, .11), edge='FFE9B0'):
    """A hand flat on the glass, from inside: five fingers and a palm, the light behind it."""
    F = [((-.34, -.10), (-.62, -.72)), ((-.12, -.24), (-.20, -1.04)), ((.12, -.24), (.20, -1.04)), ((.33, -.12), (.56, -.80)), ((-.36, .22), (-.90, -.06))]; c.save(); c.translate(x, y); c.scale(s * k, s * k); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, v in ((.11, rgb(edge)), (0, col)):
        [line(c, f, (.25 if i < 4 else .29) + w, v) for i, f in enumerate(F)]; rr(c, -.46 - w / 2, -.32 - w / 2, .92 + w, .92 + w, .36); fillc(c, v); line(c, [(0, .5), (.02, 2.6)], .56 + w, v)
    [oval(c, f[1][0], f[1][1], .085, .10) or fillc(c, edge, .16) for f in F]; c.restore()
def note42(c, x, y, s, k=0, wings=False, col=SUN, t=0.0, a=1.0, rot=0.0):
    """A note, and if a bee hums it, it has wings."""
    if a <= .02: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.push_group()
    if wings: [wing42(c, 0, -.18, .30, .12, -math.pi / 2 + m * (1.0 + .35 * math.sin(t * 60)), 1, .75, .03) for m in (-1, 1)]
    for w, v in ((.24, INK), (.11, cq(col))):
        line(c, [(.17, .24), (.17, -.46)], w, v); (line(c, [(.17, -.46), (.42, -.24)], w, v) if k % 2 else line(c, [(.17, -.46), (.44, -.50)], w, v)); oval(c, 0, .30, .20 + (w - .11) * .55, .15 + (w - .11) * .55, -.35); fillc(c, v)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
def gaphands42(c, t, k, b, off=0.0, x=540, y=566):
    """From inside: two dark hands on the other side of his window tie a ribbon to its edge. k: the band, b: the bow, off: the hands go away."""
    lamp37(c, 760, 330, .55 * (1 - .5 * off), t, 60); w = math.sin(t * 11) * (1 - ramp(b, .4, 1)); H1, H2 = (lerp(x - 84 + 12 * w, 60, off), lerp(y + 6 - 10 * w, 240, off)), (lerp(x + 84 - 12 * w, 1060, off), lerp(y + 6 + 10 * w, 240, off))
    return H1, H2
