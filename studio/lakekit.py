"""The frozen lake of Long 6 in widescreen: sky, northern lights, far shore with a road, black ice that mirrors them, the same lake under snow so that it looks like a field,
a closed summer beach (ice cream stand, lifeguard chair, eight swan boats), a ball of last year's snow with somebody in it, a storm, and the one with the light with his face at last. Use after `import widescreen`.
lake6(c, t, 'aur6') paints the whole frame. Everything that stands in it is coloured with Q() inside light_('aur6')."""
from boothview import *
from assets_ice import lgrad, soft
from assets_tide import foot29, boot29, print29, pair29
from assets_sea import shake
from runstory import bow, heropack, carrier, RIB

# ---------------- light: sky from top to horizon, hills, ice (far, middle, near), snow (sunny, middle, shade), k daylight, tint of the dark, st stars ----------------
def _t6(sky, hill, ice, snow, k, tint, st=0.0, crest='FFFFFF'): return dict(sky=sky, far=hill, ice=ice, snow=snow, me=(hill, hill, hill), g=snow, bush=hill, rip=crest, k=k, tint=tint, st=st, crest=crest, sea=(ice[0], ice[1], ice[2], ice[2]))
OC.update({
 'aur6':   _t6(('030918', '06223A', '0C4654', '3E9C8E'), '0A2A3A', ('2F7E80', '0E3C4C', '051722'), ('86B4BE', '416E86', '142A40'), .64, '06202E', 1.0, 'BFF5E0'),
 'four6':  _t6(('050722', '141A5E', '383C9E', '9384CE'), '262A74', ('7A78C4', '2C3484', '0A0E3A'), ('A6ACE4', '5A62B0', '1E235C'), .68, '0E1244', 1.0, 'DCD8FF'),
 'eve6':   _t6(('343A8C', '9A62A8', 'F2938C', 'FFD3A0'), '7A5698', ('F4B49E', 'A2769E', '4A4688'), ('FFE6D6', 'DDB0C4', '8C78B0'), .95, '3F2C66', .12, 'FFE9CC'),
 'day6':   _t6(('4C98DC', '92C8EE', 'D2EAF2', 'FFF4E2'), '8FAACC', ('D2EEF3', '78BAD6', '2F7CA8'), ('FFFFFF', 'DFEAF7', 'A9C2E2'), 1.0, '38608C', 0, 'FFFFFF'),
 'moon6':  _t6(('040A22', '0D2856', '2A5C94', '8CB6D6'), '1F4470', ('A6CEE2', '3A6C9C', '0C2246'), ('C6DCF0', '7096C2', '2A426E'), .74, '0C2044', .75, 'EAF7FF'),
 'storm6': _t6(('0A0F1E', '1A2639', '35485F', '6A8094'), '2C3C54', ('5E7288', '33455C', '121B2C'), ('A3B6C8', '5E738C', '24324A'), .62, '101A2C', 0, 'CFDDE8'),
 'year6':  _t6(('0A0C2B', '151A4C', '2C3480', '4650A6'), '262C6B', ('7683CC', '545FB0', '3B438E'), ('8D99DA', '5C68B6', '363E86'), .66, '10143C', .45, 'C9D2FF'),
 'mid6':   _t6(('05061C', '0C1032', '1E2664', '2F3988'), '181D50', ('5C69B4', '414C94', '272E6E'), ('7280C4', '4A56A0', '262D6A'), .58, '0B0E30', .35, 'B4BEF4'),
 'three6': _t6(('040A1C', '0B1E42', '183C6C', '265684'), '132C52', ('6390BC', '40668F', '23416F'), ('7CA6CC', '4A729C', '203C66'), .60, '0A1836', .30, 'BFE0F6'),
 'dawn6':  _t6(('2C2C74', 'B4508F', 'FF9660', 'FFD88A'), '7A4C94', ('FFD9C0', 'DDB0C2', 'B58BC4'), ('FFE6D2', 'E8BCC6', 'B084C0'), .97, '4A2C62', 0, 'FFF0CE'),
 'light6': _t6(('5C8FD6', 'A9CDF3', 'E2E2DC', 'FFE6CF'), '8FA8D8', ('FFF8F2', 'DFE6F3', 'BFD3F0'), ('FFFFFF', 'E6ECF7', 'B9CCE9'), 1.0, '4A5C96', 0, 'FFFFFF'),
 'home6':  _t6(('3C8CDE', '8AC8F4', 'DDEFF0', 'FFEBC0'), '86A6D0', ('DDF2F4', '86C4DC', '3A88B4'), ('FFFFFF', 'E4EEF9', 'A8C4E6'), 1.0, '3A5C8C', 0, 'FFFBEA'),
 'mud6':   _t6(('1C1D5A', '6E4496', 'E27890', 'FFB98E'), '4E3A78', ('E8A08E', '8E6A96', '3E3468'), ('F0C0A6', 'A57A9A', '4A3A6A'), .80, '2A1E54', .30, 'FFD9B4'),
 'old6':   _t6(('0B1512', '1C2C2A', '3C4E46', '6E7A66'), '2A3834', ('8A9888', '566860', '26342F'), ('A8B2A0', '66786C', '2C3A34'), .62, '141E1A', 0, 'E2E2C8'),
 'white6': _t6(('7D90B4', 'A7B6D0', 'CBD5E4', 'E3E9F0'), 'A9B8D0', ('D4DDE9', 'B4C2D8', '8E9FBE'), ('E9EEF4', 'C3CEE0', '93A4C2'), .90, '4E5E84', 0, 'FFFFFF'),
})
LW6 = 2800      # the painted land is wider than the picture; blit it at x = -440
def _arr(s, w, h): s.flush(); return np.frombuffer(s.get_data(), np.uint8).reshape(h, s.get_stride() // 4, 4)[:, :w]
def _surf(a, fmt=cairo.FORMAT_ARGB32): h, w = a.shape[:2]; b = np.ascontiguousarray(a); s = cairo.ImageSurface.create_for_data(bytearray(b.tobytes()), fmt, w, h, w * 4); return s
def _skyp(c, tod, hz, w=LW6): c.set_source_surface(sky_base(tod, hz), -100, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
def crackline(c, R, x, y, v, n=8, col=(1, 1, 1), a=.5, dirn=1, k=1.0, w0=1.4):
    """One old crack in the ice, lying flat, with a few branches. v: 0 far .. 1 near."""
    P = [(x, y)]
    for i in range(n): x += dirn * R.uniform(30, 150) * (.25 + 1.25 * v); y += R.uniform(-13, 15) * (.15 + 1.1 * v); P.append((x, y))
    m = max(2, int(len(P) * k)); line(c, P[:m], (w0 + 4.2 * v) * 2.4, col, a * .34); line(c, P[:m], w0 + 2.6 * v, col, a)
    for i in range(1, m - 1):
        if R.random() < .45: q = R.choice((-1, 1)); line(c, [P[i], (P[i][0] + R.uniform(20, 80) * (.3 + v), P[i][1] + q * R.uniform(8, 34) * (.15 + v))], .8 + 1.8 * v, col, a * .8)
def _land6(tod, hz, cover, seed, road, trees):
    """Far shore and ice (or snow, cover 1), see-through above the hills. road: (x0, x1) on the far shore."""
    P = OC[tod]
    def hills(c):
        for lay, (amp, sd, k, base) in enumerate(((66, 3, .50, hz - 16), (34, 9, .16, hz - 2))):
            RR = random.Random(sd + seed); ph = [RR.uniform(0, 6.3) for _ in range(4)]; c.new_path(); c.move_to(-10, hz + 30)
            for x in range(-10, LW6 + 31, 14): u = x / LW6; c.line_to(x, base - amp * (.52 + .30 * math.sin(u * 11 + ph[0]) + .16 * math.sin(u * 27 + ph[1]) + .06 * math.sin(u * 70 + ph[2])))
            c.line_to(LW6 + 20, hz + 30); c.close_path(); fillc(c, mix(rgb(P['far']), rgb(P['sky'][3]), k))
        R = random.Random(seed + 40); dk = mix(rgb(P['far']), rgb(P['tint']), .55)
        for i in range(int(210 * trees)):
            x = R.uniform(0, LW6)
            if road and road[0] - 30 < x < road[1] + 30 and R.random() < .8: continue
            flat_pine(c, x, hz + 5, R.uniform(24, 62) * (1.25 if R.random() < .15 else 1), mix(dk, rgb(P['sky'][3]), R.uniform(0, .20)), i)
        g = rgb(P['snow'][0]); c.new_path(); c.move_to(-10, hz + 14); [c.line_to(x, hz - 3 + 3.5 * math.sin(x / 61.0) + 2 * math.sin(x / 23.0)) for x in range(-10, LW6 + 31, 12)]; c.line_to(LW6 + 20, hz + 14); c.close_path(); fillc(c, mix(g, rgb(P['tint']), .30 * (1 - P['k'])))
        if road:
            x0, x1 = road; c.new_path(); c.move_to(x0 - 160, hz + 6); c.curve_to(x0 - 60, hz - 14, x0, hz - 17, x0 + 60, hz - 18); c.line_to(x1 - 60, hz - 18); c.curve_to(x1, hz - 17, x1 + 60, hz - 14, x1 + 160, hz + 6); c.close_path(); fillc(c, mix(g, rgb(P['sky'][3]), .12)); [line(c, [(x, hz - 18), (x, hz - 30)], 2.2, mix(dk, INK, .3)) for x in range(int(x0), int(x1), 58)]
    def draw(c):
        hills(c); y0 = hz + 8; n = H - y0; g = [rgb(q) for q in P['ice']]; s = [rgb(q) for q in P['snow']]
        G = [mix(a, b, clamp(cover)) for a, b in zip(g, s)]; grad(c, 0, y0, 0, H, ((0, G[0]), (.38, G[1]), (1, G[2]))); c.rectangle(0, y0, LW6, n + 2); c.fill()
        if cover < .97:      # the ice is a dark mirror
            s0, c0 = surface(LW6, H); _skyp(c0, tod, hz); hills(c0); a = _arr(s0, LW6, H); m = min(n, int(y0 / .80)); src = a[np.clip(y0 - 3 - (np.arange(m) * .80).astype(int), 0, H - 1)].copy(); src = cv2.GaussianBlur(src, (5, 15), 0).astype(np.float32)
            k = (np.clip(1 - np.arange(m) / (m * 1.02), 0, 1) ** .9 * (.80 if P['st'] > .5 else .66) * (1 - cover))[:, None, None]; q = np.zeros((m, LW6, 4), np.float32); q[..., :3] = src[..., :3] * k; q[..., 3:] = 255 * k; c.set_source_surface(_surf(q.astype(np.uint8)), 0, y0); c.paint()
        R = random.Random(seed + 7)
        if cover < .9:
            for i in range(26): v = ((i + .5) / 26) ** 1.55; crackline(c, R, R.uniform(-80, LW6), y0 + 8 + n * v, v, 9, mix(rgb(P['crest']), (1, 1, 1), .3), (.12 + .34 * v) * (1 - cover), 1 if i % 2 else -1)
            for i in range(90): v = R.random() ** 1.3; y = y0 + 12 + n * v; oval(c, R.uniform(0, LW6), y, (1.5 + 7 * v) * R.uniform(.5, 1.3), (.8 + 3 * v) * R.uniform(.5, 1.2)); fillc(c, rgb(P['crest']), .22 * (1 - cover))
        for i in range(int(16 + 60 * cover)):      # wind-blown snow that lies on it
            v = R.random() ** 1.35; y = y0 + 6 + n * v; L_ = (70 + 430 * v) * R.uniform(.5, 1.25); x = R.uniform(-160, LW6); h_ = L_ * R.uniform(.035, .06); soft(c, x, y, L_, h_ * 1.5, mix(s[0], (1, 1, 1), .15), R.uniform(.16, .40) * (1 - .45 * cover))
        for i in range(int(20 + 90 * cover)): v = R.random() ** 1.5; y = y0 + 8 + n * v; L_ = (60 + 380 * v) * R.uniform(.5, 1.2); x = R.uniform(-100, LW6); q = 2 + 11 * v; c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - q, x + L_ * .7, y - q, x + L_, y); c.curve_to(x + L_ * .7, y - q * .3, x + L_ * .3, y - q * .3, x, y); c.close_path(); fillc(c, (1, 1, 1) if P['k'] < .9 else s[2], (.08 + .16 * cover) * (1 if P['k'] < .9 else 1.3))
        line(c, [(0, y0 + 1), (LW6, y0 + 1)], 3, mix(s[0], (1, 1, 1), .2), .55); c.rectangle(0, H - 2, LW6, 3); c.set_source_rgb(*G[2]); c.fill()
    return once(('land6', tod, hz, round(cover, 2), seed, road, trees), LW6, H, draw)

_AX, _AY = np.meshgrid(np.linspace(0, 1, 320, dtype=np.float32), np.linspace(0, 1, 150, dtype=np.float32))
CURT = ((.80, .10, .9, .4, (.24, 1.0, .62), (.10, .55, .72), 1.0), (.62, .13, .7, 2.6, (.30, 1.0, .72), (.42, .36, .92), .75), (.48, .10, 1.1, 4.4, (.36, .95, .80), (.80, .30, .78), .60))
def aurora6(c, t, hz=430, a=1.0, x0=0, w=W, mirror=.42):
    """Northern lights: three slow curtains, soft at the top, bright at the hem. mirror: how much of it the ice gives back."""
    if a <= .01: return
    img = np.zeros((150, 320, 3), np.float32); X, Y = _AX, _AY
    for j, (y0, am, f, ph, lo, hi, s) in enumerate(CURT):
        hem = y0 + am * np.sin(2 * np.pi * f * X + ph + t * .16) + am * .45 * np.sin(2 * np.pi * f * 2.7 * X - t * .23 + ph * 2) ; d = hem - Y; ray = .60 + .28 * np.sin(2 * np.pi * (X * 17 + .7 * np.sin(2 * np.pi * X * 2.1 + t * .2 + j)) + t * .7) + .16 * np.sin(2 * np.pi * X * 43 - t * 1.1 + j * 2); wv = .55 + .45 * np.sin(2 * np.pi * X * 1.3 + t * .33 + j * 2.2); k = np.clip(d / .55, 0, 1)
        q = np.where(d > 0, np.exp(-d / .23) * (1 - np.exp(-d / .014)), 0) * np.clip(ray, 0, 1.2) * wv * s; img += q[..., None] * (np.asarray(lo, np.float32) * (1 - k[..., None]) + np.asarray(hi, np.float32) * k[..., None])
    img = np.clip(img * a * 1.05, 0, 1); o = np.zeros((150, 320, 4), np.uint8); o[..., 2] = img[..., 0] * 255; o[..., 1] = img[..., 1] * 255; o[..., 0] = img[..., 2] * 255; o[..., 3] = o[..., :3].max(2); s = _surf(o)
    def put(sy, y, k):
        c.save(); c.translate(x0, y); c.scale(w / 320, sy); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.set_operator(cairo.OPERATOR_ADD); c.paint_with_alpha(k); c.restore()
    c.save(); c.rectangle(x0, -200, w, hz + 204); c.clip(); put(hz / 150, 0, 1); c.restore()
    if mirror > .01: c.save(); c.rectangle(x0, hz + 8, w, H); c.clip(); put(-hz / 150 * .95, hz + 8 + hz * .95, mirror); c.restore()
def lake6(c, t, tod='four6', hz=430, px=0.0, cover=0.0, seed=1, road=None, aur=0.0, moon=None, sun=None, clouds=(), tw=1.0, trees=1.0, box=None):
    """The whole picture: sky, lights, far shore, ice. px: the camera has moved to the right; moon: (x, y, r, phase); sun: (x, y, r)."""
    P = OC[tod]; c.set_source_surface(sky_base(tod, hz), -340 - px * .04, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    if P['st'] > .3 and tw: twinkle(c, t, hz, a=tw * P['st'])
    if aur > .01: aurora6(c, t, hz, aur, -300, W + 600, .42 * (1 - cover))
    if moon: moon3(c, *moon)
    if sun: sun3(c, *sun)
    for x, y, w, h, sd, v in clouds: cc = mix(rgb(P['sky'][2]), rgb(P['crest']), .45); cloudbank(c, x + v * t, y, w, h, mix(cc, rgb(P['sky'][1]), .30), 1, sd); cloudbank(c, x + v * t + h * .12, y + h * .02, w * .92, h * .74, mix(cc, (1, 1, 1), .10), 1, sd)
    c.set_source_surface(_land6(tod, hz, cover, seed, road, trees), -440 - px, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    if aur > .01 and cover < .5: c.save(); c.rectangle(-300, hz + 8, W + 600, H); c.clip(); aurora6(c, t, hz, aur * .0, -300, W + 600, 0); c.restore()
    if moon and cover < .9:      # its path on the ice
        R = random.Random(4)
        for i in range(34): v = (i / 34) ** 1.3; y = hz + 12 + (H - hz) * v; L_ = (20 + 150 * v) * (.55 + .45 * math.sin(i * 2.1 + t * 1.3)); oval(c, moon[0] + R.gauss(0, 8 + 46 * v), y, L_ / 2, 1.2 + 4 * v); fillc(c, rgb(P['crest']), .34 * (1 - .5 * v) * (1 - cover))
def shore6(c, tod='four6', y=820, h=70, seed=2, x0=-60, x1=W + 60, a=1.0, dip=1.0):
    """The beach in the snow, in front of the ice. y: where it starts in the middle of the picture."""
    P = OC[tod]; s = [rgb(q) for q in P['snow']]; f = lambda x: y - h * (.30 * math.sin(x * .0021 + seed) + .16 * math.sin(x * .0067 + seed * 2.3) + .05 * math.sin(x * .021 + seed)) * dip
    T_ = [(x, f(x)) for x in range(int(x0), int(x1) + 21, 18)]; poly(c, T_ + [(x1 + 20, H + 400), (x0, H + 400)]); grad(c, 0, y - h * .5, 0, H + 40, ((0, mix(s[0], (1, 1, 1), .10)), (.35, s[1]), (1, mix(s[2], s[1], .35)))); c.fill(); line(c, [(q, w + 7) for q, w in T_], 12, s[2], .35 * a); line(c, T_, 6, mix(s[0], (1, 1, 1), .55), .95)
    R = random.Random(seed + 3)
    for i in range(30): v = R.random(); yy = lerp(y + 26, H + 20, v); L_ = R.uniform(90, 300) * (.6 + .8 * v); x = R.uniform(x0, x1); q = 6 + 10 * v; c.new_path(); c.move_to(x, yy); c.curve_to(x + L_ * .3, yy - q, x + L_ * .7, yy - q, x + L_, yy); c.curve_to(x + L_ * .7, yy - q * .3, x + L_ * .3, yy - q * .3, x, yy); c.close_path(); fillc(c, (1, 1, 1) if P['k'] < .9 else s[2], .13 if P['k'] < .9 else .30)
    return f

# ---------------- a ball of last year's snow ----------------
def globe6(c, x, y, r, t, fig=None, a=1.0, k=1.0, light=None, seed=0, n=170, dense=1.0, tod='year6'):
    """A small round storm that stands on the ice on a clear night. x, y: the middle of its foot; r: its radius. fig(c): who stands in it; light: (x, y) of the lamp, so the snow around it glows."""
    if a <= .01: return
    P = OC[tod]; cy = y - r * .74; R = random.Random(seed + 5); hi = rgb(P['crest']); c.push_group()
    c.save(); c.translate(x, y + r * .03); c.scale(1, .17); glow(c, 0, 0, r * 1.75, mix(hi, rgb('8FA8FF'), .5), .55 * k); c.restore(); glow(c, x, cy, r * 1.55, rgb('9DB4FF'), .30 * k)
    c.save(); c.new_path(); c.arc(x, cy, r, math.asin(.80), math.pi - math.asin(.80)) if False else None; c.new_path(); a0 = math.asin(.74); c.arc(x, cy, r, math.pi - a0, 2 * math.pi + a0); c.curve_to(x + r * .5, y + r * .13, x - r * .5, y + r * .13, x - r * math.cos(a0), cy + r * .74); c.close_path(); c.clip()
    g = cairo.RadialGradient(x, cy, r * .10, x, cy, r * 1.0); g.add_color_stop_rgba(0, *rgb('1C2566'), .80); g.add_color_stop_rgba(.55, *rgb('333E8C'), .76); g.add_color_stop_rgba(.82, *rgb('7F8FD2'), .62); g.add_color_stop_rgba(.94, *hi, .52); g.add_color_stop_rgba(1, *hi, 0); c.set_source(g); c.paint()
    oval(c, x, y + r * .02, r * .80, r * .15); fillc(c, mix(rgb(P['snow'][0]), (1, 1, 1), .2), .95); soft(c, x, y - r * .05, r * .9, r * .12, (1, 1, 1), .35)
    if light: glow(c, light[0], light[1], r * 1.05, SUN, .42 * k); glow(c, light[0], light[1], r * .45, SUN_L, .55 * k)
    F = [(R.uniform(0, 2 * math.pi), R.uniform(.05, 1.0) ** .6, R.random(), R.uniform(.6, 1.5), R.random()) for _ in range(int(n * dense))]; c.set_line_cap(cairo.LINE_CAP_ROUND)
    def flk(front):
        for q, rad, h_, v, z in F:
            q = q + t * 2.1 * v; dep = math.sin(q)
            if (dep > 0) != front: continue
            hh = ((h_ - t * .11 * v) % 1); yy = y - r * 1.70 * hh; w_ = math.sqrt(max(0, 1 - ((yy - cy) / r) ** 2)) * r * rad; X = x + w_ * math.cos(q); L_ = r * (.05 + .09 * abs(dep)) * v; s = -1 if dep > 0 else 1; line(c, [(X, yy), (X + s * L_, yy - r * .012)], r * (.010 + .013 * z + .008 * (dep > 0)), hi, (.45 + .5 * z) * (1 if front else .7))
    flk(False)
    if fig: fig(c)
    flk(True); c.restore()
    for i in range(26):      # the wind that holds it together: torn streaks, no glass
        a1 = R.uniform(0, 2 * math.pi) + t * R.uniform(.9, 1.7); q = R.uniform(.88, 1.10); L_ = R.uniform(.16, .75); z = R.random()
        if math.sin(a1 + L_ / 2) > .60: continue
        n_ = 9; PT = [(x + r * (q + .05 * v * v) * math.cos(a1 + L_ * v), cy + r * (q + .05 * v * v) * math.sin(a1 + L_ * v)) for v in [j / n_ for j in range(n_ + 1)]]; [line(c, PT[j:j + 2], r * (.006 + .022 * z) * math.sin(math.pi * (j + .7) / (n_ + .4)), mix(hi, (1, 1, 1), .4), .10 + .34 * z * math.sin(math.pi * (j + .7) / (n_ + .4))) for j in range(n_)]
    for i in range(34): q = R.uniform(0, 2 * math.pi) + t * 1.3 * R.uniform(.8, 1.3); rad = r * R.uniform(1.0, 1.22); yy = cy + rad * math.sin(q) * .96; (line(c, [(x + rad * math.cos(q), yy), (x + rad * math.cos(q + .05), cy + rad * math.sin(q + .05) * .96)], r * R.uniform(.008, .018), hi, R.uniform(.25, .75)) if yy < y - r * .02 else None)
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(clamp(a))

# ---------------- the one with the light ----------------
COAT, COAT_D, COAT_L, FURC = '34408C', '232C66', '5262B4', 'F1E3CF'      # the lifeguard's winter coat from the lost and found
def kfar6(c, x, y, s, t, lan=(.13, -.17), free=(-.14, .24), feet=((-.07, 0), (.07, 0)), rot=0.0, up=0.0, face=1, a=1.0, light=1.0, col='FFF3C9', dark=(.03, .04, .12), lean=0.0, lit=0.0):
    """Him from far away: a coat, two legs and a light where his head must be. x, y: the ground; s: his height; lan, free: his hands, from the shoulder; up: off the ground; rot: he turns over; lit: 1 shows his colours. Returns where the lamp is."""
    c.save(); c.translate(x, y - up * s); c.rotate(rot); c.scale(face, 1); w = max(1.8, s * .020); q = rgb(col); ln = lambda P: line(c, P, w, q, .88 * a); body = mix(dark, rgb(COAT), lit); leg = mix(dark, MOON, lit * .85)
    hip = (-lean * s * .10, -s * .46); sh = (lean * s * .28 + s * .01, -s * .80)
    for fx, fy in feet: f = (fx * s, fy * s); k = joint(*hip, *f, s * .235, s * .235, -1); line(c, [hip, k, f], s * .070, leg, a); ln([hip, k, f, (f[0] + s * .055, f[1])])
    C = [(sh[0] - s * .085, sh[1]), (sh[0] + s * .085, sh[1]), (hip[0] + s * .155, hip[1] + s * .16), (hip[0] - s * .155, hip[1] + s * .16)]; h = (sh[0] + free[0] * s, sh[1] + free[1] * s); e = joint(*sh, *h, s * .16, s * .16, -1); line(c, [sh, e, h], s * .058, body, a)
    poly(c, C); fillc(c, body, a); ln(C + C[:1]); ln([sh, e, h]); L_ = (sh[0] + lan[0] * s, sh[1] + lan[1] * s); e = joint(*sh, *L_, s * .16, s * .16, 1); line(c, [sh, e, L_], s * .058, body, a); ln([sh, e, L_])
    f = light * a * (.92 + .08 * noise(t * 1.7)); hx, hy = sh[0] + s * .02, sh[1] - s * .115
    if light < .9 or lit > .02: oval(c, hx, hy, s * .095, s * .095); fillc(c, mix(dark, MOON, .25 + .75 * lit), a); c.set_source_rgba(*q, .8 * a); c.set_line_width(w); c.stroke()
    glow(c, *L_, s * 1.35, SUN, .50 * f); glow(c, *L_, s * .58, SUN_L, .95 * f)
    if f > .02: c.new_path(); c.arc(*L_, s * .112, 0, 2 * math.pi); c.set_source_rgba(1, .97, .82, f); c.fill()
    c.restore(); ca, sa = math.cos(rot), math.sin(rot); X, Y = L_[0] * face, L_[1]; return x + X * ca - Y * sa, y - up * s + X * sa + Y * ca
def lantern6(c, x, y, s, lit=1.0, t=0.0, swing=0.0, halo=1.0):
    """The lantern of Night 1. x, y: its ring; s: its height."""
    f = lit * (.93 + .07 * noise(t * 1.6)); c.save(); c.translate(x, y); c.rotate(swing); c.scale(s, s)
    if f > .02 and halo > .01: glow(c, 0, .62, 2.6 * halo, SUN, .42 * f); glow(c, 0, .62, 1.05, SUN_L, .70 * f)
    lantern(c, 0, .80, 1.05, f); c.restore(); return x + math.sin(-swing) * s * .7, y + math.cos(swing) * s * .7
def bfoot6(c, x, y, r, rot=0.0, k=1, wig=0.0, lit=None):
    """A foot without anything on it, from the side, so that one sees it: heel, arch, five toes. x, y: the ankle; the sole is .40 r lower; k: -1 toes to the left."""
    a = AMB[0] * .35 + .65 if lit is None else lit; ink = inkk(); q = mix((.05, .06, .2), mix(MOON, GOLD, SUNNY[0]), a); d = mix((.05, .06, .2), mix(MOON_S, GOLD_S, SUNNY[0]), a); c.save(); c.translate(x, y); c.rotate(rot); c.scale(r * k, r); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .13
    c.new_path(); c.arc(1.38, .13 - .05 * max(0, math.sin(wig * 7)) * (wig > 0), .27, 0, 2 * math.pi); fill_stroke(c, q, lw, ink)
    c.new_path(); c.move_to(-.34, -1.0); c.curve_to(-.38, -.50, -.66, -.16, -.62, .12); c.curve_to(-.58, .44, -.28, .42, -.06, .36); c.curve_to(.18, .28, .42, .28, .66, .38); c.curve_to(.90, .46, 1.20, .42, 1.22, .20); c.curve_to(1.20, -.06, .94, -.14, .74, -.24); c.curve_to(.50, -.38, .38, -.60, .34, -1.0); c.close_path(); fill_stroke(c, q, lw, ink)
    c.save(); c.rectangle(-.29, -1.2, .58, .5); fillc(c, q); c.restore(); oval(c, .30, .20, .24, .09); fillc(c, d, .6); c.new_path(); c.arc(.02, -.36, .13, math.pi * .15, math.pi * 1.1); c.set_source_rgb(*mix(d, ink, .35)); c.set_line_width(.06); c.stroke()
    for i, (tx, tr) in enumerate(((1.24, .185), (1.06, .170), (.89, .155), (.73, .140))): ty = .43 - tr - .05 * max(0, math.sin(wig * 7 + i * 1.3)) * (wig > 0); c.new_path(); c.arc(tx, ty, tr, 0, 2 * math.pi); fill_stroke(c, q, .10, ink)
    c.restore()
def _legs6(c, x, y, s, hip, feet, facing, lit, bare, far=None, fr=(0, 0), t=0.0):
    w = s * .050; ink = inkk()
    for i, (fx, fy) in enumerate(feet):
        if far is not None and i != far: continue
        f = (x + fx * s, y + fy * s - s * .035); k = joint(*hip, *f, s * .165, s * .165, -facing); line(c, [hip, k, f], w * (1.75 if not bare else 1.55), ink); line(c, [hip, k, f], w * (.95 if not bare else .85), Q('3A3F70') if not bare else mix((.05, .06, .2), mix(MOON, GOLD, SUNNY[0]), AMB[0] * .35 + .65))
        if bare: m = (lerp(k[0], f[0], .52), lerp(k[1], f[1], .52)); line(c, [hip, k, m], w * 1.85, ink); line(c, [hip, k, m], w * 1.10, Q('3A3F70')); bfoot6(c, f[0], f[1] + s * .010, s * .064, fr[i], facing)
        else: boot29(c, x + fx * s - facing * s * .004, y + fy * s + s * .012, s * .150, AMB[0] * .35 + .65, 1.0 if bare is None else 0.0, facing, fr[i], ('ribbon' if i else 'yellow') if bare is None else 'yellow', 0, t)
def arm6(c, a, h, w, facing=1, col=COAT, bend=1, l=None, mit=EMBER):
    l = l or w * 2.7; e = joint(*a, *h, l, l, facing * bend); line(c, [a, e, h], w * 1.95, inkk()); line(c, [a, e, h], w * 1.20, Q(col)); c.new_path(); d = math.atan2(h[1] - e[1], h[0] - e[0]); c.save(); c.translate(*h); c.rotate(d); rr(c, -w * .55, -w * .62, w * .38, w * 1.24, w * .16); fill_stroke(c, Q(FURC), w * .26, inkk()); c.restore(); c.new_path(); c.arc(h[0], h[1], w * .74, 0, 2 * math.pi); fill_stroke(c, Q(mit), w * .36, inkk())
def keep6(c, x, y, s, t=0.0, facing=1, feet=None, hands=None, lean=0.0, crouch=0.0, bare=True, lan=None, fr=(0, 0), back=False, bends=(1, 1), glow_=1.0, coat=1.0, **face):
    """Him in the long coat, from the side. x, y: the ground between his feet; s: his height; lan: 0 or 1, the hand that has the lantern; bare: True bare feet, False new boots, None the old ones; back: from behind, and one can read the coat."""
    r = s * .185; w = s * .050; ink = inkk(); face.setdefault('halo', False); hip = (x - lean * s * .10, y - s * (.32 - crouch * .16)); sh = (hip[0] + math.sin(lean) * s * .24, hip[1] - math.cos(lean) * s * .24); hd = (sh[0] + math.sin(lean) * r * 1.1, sh[1] - r)
    feet = feet or ((-.08, 0), (.08, 0)); hands = hands or ((-.15, .19), (.15, .19)); a = (sh[0], sh[1] + s * .045); H_ = [(sh[0] + h[0] * s, sh[1] + h[1] * s) for h in hands]; out = dict(head=hd, shoulder=sh, hip=hip, r=r, hands=H_)
    def lamp(i): out['lamp'] = lantern6(c, H_[i][0], H_[i][1] + w * .3, s * .19, glow_, t, .05 * math.sin(t * 3.1) - lean * .2)
    if lan == 0: lamp(0)
    arm6(c, a, H_[0], w, facing, bend=bends[0]); _legs6(c, x, y, s, hip, feet, facing, 1, bare, None, fr, t)
    n = (math.cos(lean), math.sin(lean)); hem = (hip[0] - math.sin(lean) * s * .02, hip[1] + s * .115 * (1 - .5 * crouch)); sw = .012 * s * math.sin(t * 2.3 + x)
    P_ = [(sh[0] - n[0] * s * .070, sh[1] - n[1] * s * .070 + s * .015), ((sh[0] - n[0] * s * .125, sh[1] + s * .10), (hem[0] - s * .135, hem[1] - s * .08), (hem[0] - s * .150 + sw, hem[1])), ((hem[0] - s * .05, hem[1] + s * .022), (hem[0] + s * .05, hem[1] + s * .022), (hem[0] + s * .150 + sw, hem[1])), ((hem[0] + s * .135, hem[1] - s * .08), (sh[0] + n[0] * s * .125, sh[1] + s * .10), (sh[0] + n[0] * s * .070, sh[1] + n[1] * s * .070 + s * .015))]
    c.set_line_join(cairo.LINE_JOIN_ROUND); curved(c, P_); fill_stroke(c, Q(COAT), w * .46, ink); c.save(); curved(c, P_); c.clip(); c.new_path(); c.rectangle(hem[0] - s * .3, hem[1] - s * .030, s * .6, s * .06); fillc(c, Q(COAT_D)); oval(c, hem[0] - facing * s * .13, hem[1] - s * .12, s * .05, s * .24); fillc(c, Q(COAT_D), .7); c.restore()
    if back: c.save(); c.translate((sh[0] + hip[0]) / 2, sh[1] + s * .115); c.rotate(lean); text(c, 'LIFE', 0, 0, s * .066, Q(PAPER)); text(c, 'GUARD', 0, s * .062, s * .066, Q(PAPER)); c.restore()
    else: line(c, [(sh[0] + facing * s * .040, sh[1] + s * .05), (hem[0] + facing * s * .055, hem[1])], s * .012, Q(COAT_D)); [(c.new_path(), c.arc(lerp(sh[0], hem[0], v) + facing * s * .072, lerp(sh[1] + s * .04, hem[1], v), s * .011, 0, 2 * math.pi), fillc(c, Q('F3C766'))) for v in (.25, .52, .79)]
    line(c, [(sh[0] - n[0] * s * .062, sh[1] - n[1] * s * .062 + s * .004), (sh[0] + n[0] * s * .062, sh[1] + n[1] * s * .062 + s * .004)], s * .060, ink); line(c, [(sh[0] - n[0] * s * .062, sh[1] - n[1] * s * .062 + s * .004), (sh[0] + n[0] * s * .062, sh[1] + n[1] * s * .062 + s * .004)], s * .038, Q(FURC))
    if lan == 1: lamp(1)
    arm6(c, a, H_[1], w, facing, bend=bends[1]); head(c, hd[0], hd[1], r, face=not back, **face) if facing > 0 else (c.save(), c.translate(hd[0], 0), c.scale(-1, 1), c.translate(-hd[0], 0), head(c, hd[0], hd[1], r, face=not back, **face), c.restore()); return out
def kbust6(c, x, y, r, t=0.0, hands=None, bends=(1, -1), front=(True, True), shiver=0.0, coat=1.0, back=False, **face):
    """Him in the coat from the waist up. hands: from the head, in r; None: no arm on that side."""
    x += shiver * r * .022 * math.sin(t * 58); y += shiver * r * .012 * math.sin(t * 47 + 1); lw = r * .115; ink = inkk(); hands = hands or ((-1.05, 3.2), (1.05, 3.2)); A = [(x - r * .86, y + r * 1.75), (x + r * .86, y + r * 1.75)]; H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]; col = Q(COAT)
    def slv(i):
        a, h = A[i], H_[i]; e = joint(*a, *h, r * 1.15, r * 1.1, bends[i]); line(c, [a, e, h], r * .68, ink); line(c, [a, e, h], r * .47, col); d = math.atan2(h[1] - e[1], h[0] - e[0]); c.save(); c.translate(*h); c.rotate(d); rr(c, -r * .33, -r * .34, r * .24, r * .68, r * .09); fill_stroke(c, Q(FURC), r * .09, ink); c.new_path(); c.arc(r * .16, -r * .20, r * .13, 0, 2 * math.pi); fill_stroke(c, Q(EMBER), r * .09, ink); c.save(); c.scale(1.12, 1); c.new_path(); c.arc(r * .12, 0, r * .27, 0, 2 * math.pi); c.restore(); fill_stroke(c, Q(EMBER), r * .10, ink); c.restore()
    for i in (0, 1):
        if H_[i] and not front[i]: slv(i)
    c.new_path(); c.move_to(x - r * 1.34, y + r * 9); c.curve_to(x - r * 1.36, y + r * 1.9, x - r * 1.06, y + r * 1.20, x, y + r * 1.04); c.curve_to(x + r * 1.06, y + r * 1.20, x + r * 1.36, y + r * 1.9, x + r * 1.34, y + r * 9); c.close_path(); fill_stroke(c, col, lw, ink)
    if back: text(c, 'LIFE', x, y + r * 2.35, r * .72, Q(PAPER)); text(c, 'GUARD', x, y + r * 3.02, r * .72, Q(PAPER))
    else:
        c.new_path(); c.move_to(x - r * .10, y + r * 1.25); c.line_to(x + r * .10, y + r * 1.25); c.line_to(x + r * .14, y + r * 9); c.line_to(x - r * .14, y + r * 9); c.close_path(); fillc(c, Q(COAT_D)); [(line(c, [(x - r * .30, y + r * (1.95 + .72 * i)), (x + r * .30, y + r * (1.95 + .72 * i))], r * .15, ink), line(c, [(x - r * .30, y + r * (1.95 + .72 * i)), (x + r * .30, y + r * (1.95 + .72 * i))], r * .075, Q('F3C766'))) for i in range(6)]
    if not back: rr(c, x - r * .56, y + r * .84, r * 1.12, r * .34, r * .16); fill_stroke(c, mix(Q(TEAL), ink, .22), lw * .8, ink)
    c.new_path(); c.move_to(x - r * 1.02, y + r * 1.42); c.curve_to(x - r * .98, y + r * .98, x - r * .52, y + r * .92, x - (r * .10 if not back else -r * .2), y + r * 1.52); c.curve_to(x - r * .30, y + r * 1.66, x - r * .8, y + r * 1.66, x - r * 1.02, y + r * 1.42); c.close_path(); fill_stroke(c, Q(FURC), lw * .85, ink); c.new_path(); c.move_to(x + r * 1.02, y + r * 1.42); c.curve_to(x + r * .98, y + r * .98, x + r * .52, y + r * .92, x + (r * .10 if not back else -r * .2), y + r * 1.52); c.curve_to(x + r * .30, y + r * 1.66, x + r * .8, y + r * 1.66, x + r * 1.02, y + r * 1.42); c.close_path(); fill_stroke(c, Q(FURC), lw * .85, ink)
    head(c, x, y, r, face=not back, **face)
    for i in (0, 1):
        if H_[i] and front[i]: slv(i)
    return dict(hands=H_, r=r, head=(x, y))

def kaway6(c, x, y, s, ph=0.0, t=0.0, bare=True, lan=None, glow_=1.0, up=(0, 0), look=0.0):
    """Him from behind, walking away; one can read the coat. ph: where he is in his step; lan: -1 or 1, the side with the lantern; up: how far each arm is raised (0 hangs, 1 over his head)."""
    ink = inkk(); w = s * .050; r = s * .185; b_ = .012 * s * abs(math.sin(ph)); hip, sh = (x, y - s * .30 - b_), (x, y - s * .55 - b_); out = {}
    for j in (-1, 1):
        h = max(0, j * math.sin(ph)); fx, fy = x + j * s * .070, y - h * s * .055; line(c, [(x + j * s * .055, hip[1]), (fx, fy - s * .05)], s * .100, ink); line(c, [(x + j * s * .055, hip[1]), (fx, fy - s * .05)], s * .052, Q('3A3F70')); q = AMB[0] * .35 + .65
        if bare: oval(c, fx, fy - s * .022, s * .044, s * .032); fill_stroke(c, mix((.05, .06, .2), mix(MOON, GOLD, SUNNY[0]), q), s * .020, ink)
        else: rr(c, fx - s * .052, fy - s * .105, s * .104, s * .105, s * .026); fill_stroke(c, Q(EMBER), s * .020, ink)
    for j, u in zip((-1, 1), up):
        a = (x + j * s * .095, sh[1] + s * .06); sw = j * math.sin(ph) * .05 * s; h = (lerp(x + j * s * .175, x + j * s * .20, u), lerp(sh[1] + s * .245 + sw, sh[1] - s * .22, u)); (out.update(lamp=lantern6(c, h[0], h[1] + w * .4, s * .19, glow_, t, .05 * math.sin(t * 3.1))) if lan == j else None); arm6(c, a, h, w, j, bend=1 if u < .5 else -1)
    P_ = [(x - s * .085, sh[1] + s * .012), ((x - s * .15, sh[1] + s * .10), (x - s * .155, hip[1] + s * .02), (x - s * .170, hip[1] + s * .125)), ((x - s * .06, hip[1] + s * .150), (x + s * .06, hip[1] + s * .150), (x + s * .170, hip[1] + s * .125)), ((x + s * .155, hip[1] + s * .02), (x + s * .15, sh[1] + s * .10), (x + s * .085, sh[1] + s * .012))]
    curved(c, P_); fill_stroke(c, Q(COAT), w * .46, ink); text(c, 'LIFE', x, sh[1] + s * .135, s * .080, Q(PAPER)); text(c, 'GUARD', x, sh[1] + s * .208, s * .080, Q(PAPER)); line(c, [(x, hip[1] + s * .02), (x, hip[1] + s * .13)], s * .010, Q(COAT_D))
    line(c, [(x - s * .070, sh[1] + s * .008), (x + s * .070, sh[1] + s * .008)], s * .062, ink); line(c, [(x - s * .070, sh[1] + s * .008), (x + s * .070, sh[1] + s * .008)], s * .040, Q(FURC)); head(c, x, y - s * .745 - b_, r, face=False, halo=False, tilt=.05 * math.sin(ph) + look); return out

# ---------------- a summer beach in January ----------------
def heap6(c, x0, x1, y, h, seed=0, col=None, lw=0.0, drip=.25):
    """Snow that lies on an edge from x0 to x1."""
    R = random.Random(seed); n = max(5, int((x1 - x0) / max(1e-6, h) / .9)); T_ = [(x0 - h * .10, y + h * .10)]
    for i in range(n + 1): v = i / n; T_.append((lerp(x0, x1, v), y - h * (.55 + .45 * math.sin(math.pi * v) ** .5) * R.uniform(.82, 1.12) * (min(1, v * 5 + .25) * min(1, (1 - v) * 5 + .25))))
    T_.append((x1 + h * .10, y + h * .10)); B_ = [(lerp(x1, x0, i / 9), y + h * drip * R.uniform(.2, 1.1)) for i in range(10)]; P_ = T_ + B_; m = len(P_); c.new_path(); q = lambda i: P_[i % m]; c.move_to((q(0)[0] + q(1)[0]) / 2, (q(0)[1] + q(1)[1]) / 2)
    for i in range(1, m + 1): a, b = q(i), q(i + 1); c.curve_to(a[0], a[1], a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    c.close_path(); col = col or Q('FAFCFF')
    if lw: fill_stroke(c, col, lw, inkk())
    else: fillc(c, col)
def cone6(c, x, y, s, snow_=1.0, tilt=0.0):
    """A giant ice cream on a roof. Where the ice cream stops and the snow begins, nobody knows. x, y: its tip; s: its height."""
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); lw = .022
    poly(c, [(0, 0), (-.20, -.50), (.20, -.50)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q('E3A65A'), lw, ink); c.save(); poly(c, [(0, 0), (-.20, -.50), (.20, -.50)]); c.clip(); [line(c, [(-.3 + .09 * i, -.52), (-.05 + .09 * i, .02)], .012, Q('A86E34')) for i in range(-3, 9)]; [line(c, [(.3 - .09 * i, -.52), (.05 - .09 * i, .02)], .012, Q('A86E34')) for i in range(-3, 9)]; c.restore()
    for i, (w, yy, col) in enumerate(((.245, -.53, 'FFE9CF'), (.205, -.63, 'FFF3E0'), (.155, -.725, 'FFE9CF'), (.095, -.81, 'FFF6E8'))): rr(c, -w, yy - .065, 2 * w, .125, .062); fill_stroke(c, Q(col), lw, ink); line(c, [(-w * .55, yy - .028), (w * .15, yy - .034)], .014, (1, 1, 1), .5 * AMB[0])
    if snow_ > .02: heap6(c, -.20 * snow_, .20 * snow_, -.68, .20 * snow_, 5, None, lw); heap6(c, -.12, .12, -.82, .15 * snow_, 6, None, lw)
    c.new_path(); c.arc(.01, -.93 - .07 * snow_, .045, 0, 2 * math.pi); fill_stroke(c, Q('E83A4E'), lw, ink); c.restore()
MENU6 = ('VANILLA', 'VERY VANILLA', 'ALSO VANILLA')
def stand6(c, x, y, s, t=0.0, who=None, lamp=0.0, lan=1.0, lanlit=0.0, snow_=1.0, cone=True, flap=0.0, shut=0.0, tie=0.0, wob=0.0, cloud=0.0):
    """The ice cream stand. x, y: the ground under its middle; s: its width. who(c): somebody behind the counter, in units of s (the counter is at y -.34, the middle of the window at x -.12); lamp: light inside; lan: the lantern hangs on its hook; flap: wind in the awning; tie: the ribbon is tied to the post."""
    ink = inkk(); c.save(); c.translate(x, y); c.scale(s, s); lw = .0115; fs = lambda col, k=1.0: fsq(c, col, lw * k)
    oval(c, 0, .005, .60, .030); fillc(c, ink, .22)
    if cone: cone6(c, .30, -.86, .66, snow_, .06 + .03 * math.sin(t * 5) * flap)
    c.rectangle(-.50, -.72, 1.0, .72); fs('BFE8DC'); [line(c, [(-.50 + .0833 * i, -.33), (-.50 + .0833 * i, -.01)], .005, Q('6FB8A6'), .8) for i in range(1, 12)]; c.rectangle(-.50, -.055, 1.0, .055); fs('F4F0E6', .8)
    # the window
    c.rectangle(-.40, -.665, .56, .325); fs('2A2550'); c.save(); c.rectangle(-.40, -.665, .56, .325); c.clip()
    g = mix(Q('241F4C'), rgb('FFCB72'), .85 * lamp); c.set_source_rgb(*g); c.paint(); [(c.rectangle(-.40, -.60 + .12 * i, .56, .010), fillc(c, mix(Q('14122E'), rgb('A8683A'), .7 * lamp))) for i in range(2)]
    R = random.Random(3); [(rr(c, -.385 + .062 * i, -.655 + .12 * j + .012, .042, .040 + .0 * R.random(), .008), fillc(c, mix(Q(('F3C766', 'F48CA0', '8FD6C4', 'F4F0E6')[(i + j) % 4]), rgb('FFCB72'), .25 * lamp), .55 + .4 * lamp)) for j in range(2) for i in range(9)]
    if lamp > .02: glow(c, -.12, -.62, .5, SUN_L, .5 * lamp)
    if who: who(c)
    c.restore()
    if shut > .02: h = .325 * shut; c.rectangle(-.40, -.665, .56, h); fs('F4F0E6'); [line(c, [(-.40, -.665 + h * i / 5), (.16, -.665 + h * i / 5)], .004, ink, .5) for i in range(1, 5)]
    rr(c, -.44, -.345, .64, .040, .012); fs('F4F0E6'); heap6(c, -.02, .19, -.345, .030 * snow_, 11)
    # menu
    rr(c, .235, -.605, .225, .43, .012); fs('3A3358'); text(c, 'MENU', .3475, -.545, .046, Q('FFE08A')); [text(c, m, .3475, -.488 + .054 * i, .030 if i else .036, Q(PAPER)) for i, m in enumerate(MENU6)]; cone6(c, .3475, -.200, .135, 0)
    # awning
    n = 11; x0, x1 = -.55, .55; yt, yb = -.80, -.665
    for i in range(n):
        a, b = lerp(x0 + .03, x1 - .03, i / n), lerp(x0 + .03, x1 - .03, (i + 1) / n); p, q = lerp(x0, x1, i / n), lerp(x0, x1, (i + 1) / n); f = .018 * flap * math.sin(t * 13 + i * 1.1); c.new_path(); c.move_to(a, yt); c.line_to(b, yt); c.line_to(q, yb + f); c.curve_to(q, yb + .050 + f, p, yb + .050 + f, p, yb + f); c.close_path(); fs('E8505B' if i % 2 == 0 else 'FFF6E9', .8)
    if snow_ > .02: heap6(c, x0 + .05, x1 - .05, yt + .012, .085 * snow_, 21, None, lw)
    # name
    c.save(); c.translate(-.13, -.90 - .035 * snow_); c.rotate(-.015 + wob); rr(c, -.36, -.085, .72, .150, .020); fs('2B7FD0'); rr(c, -.345, -.072, .69, .124, .014); c.set_source_rgb(*Q('BFE3FF')); c.set_line_width(.005); c.stroke(); text(c, 'MOONLIGHT BEACH', 0, .005, .072, Q(PAPER)); text(c, 'ICE CREAM · BOATS · SUN', 0, .045, .032, Q('FFE08A')); heap6(c, -.33, .33, -.085, .040 * snow_, 23); c.restore()
    # the post with the hook, the lantern and what it means
    line(c, [(-.60, .0), (-.60, -.60)], .040, ink); line(c, [(-.60, .0), (-.60, -.60)], .022, Q('C99A6A')); line(c, [(-.60, -.585), (-.665, -.585), (-.665, -.560)], .016, ink); heap6(c, -.630, -.570, -.60, .024 * snow_, 25)
    rr(c, -.755, -.330, .180, .150, .010); fs('FFF6E9', .8); text(c, "WE'RE OPEN", -.665, -.290, .028, Q('E8505B')); text(c, 'WHEN THE', -.665, -.257, .026, Q(INK)); text(c, 'LIGHT IS ON', -.665, -.222, .027, Q(INK)); heap6(c, -.750, -.580, -.330, .022 * snow_, 26)
    if lan > .02: lantern6(c, -.665, -.555, .115, lanlit, t, .10 * flap * math.sin(t * 6.1) + .02 * math.sin(t * 1.7))
    if tie > .02: line(c, [(-.624, -.10), (-.576, -.10)], .030 * tie, ink); line(c, [(-.624, -.10), (-.576, -.10)], .020 * tie, Q('F0283C', max(.7, AMB[0]))); c.save(); c.translate(-.60, -.10); c.scale(.001, .001); bow(c, 0, 0, 95 * tie, t, .4 + flap, max(.75, AMB[0])); c.restore()
    if snow_ > .02: heap6(c, -.58, .20, .012, .060 * snow_, 27); heap6(c, .12, .60, .014, .085 * snow_, 28)
    c.restore()
def chair6(c, x, y, s, snow_=1.0, who=None, sign='OFF DUTY'):
    """The lifeguard's chair. x, y: the ground; s: its height."""
    ink = inkk(); c.save(); c.translate(x, y); c.scale(s, s); lw = .016; wd = lambda P, w=.034: (line(c, P, w + .024, ink), line(c, P, w, Q('F6F1E6')))
    wd([(-.26, 0), (-.17, -.92)]); wd([(.26, 0), (.17, -.92)]); [wd([(-.245 + .012 * i, -.10 - .13 * i), (.245 - .012 * i, -.10 - .13 * i)], .024) for i in range(4)]; wd([(-.24, -.60), (.24, -.60)], .040); rr(c, -.19, -.90, .38, .20, .02); fsq(c, 'E8505B', lw); text(c, 'LIFEGUARD', 0, -.815, .062, Q(PAPER)); text(c, sign, 0, -.745, .046, Q('FFE08A'))
    if who: who(c)
    if snow_ > .02: heap6(c, -.22, .22, -.615, .085 * snow_, 31, None, lw * .8); heap6(c, -.18, .18, -.90, .05 * snow_, 32, None, lw * .8)
    c.restore()
SW_HULL = [(-.52, -.31), ((-.50, -.24), (-.50, -.10), (-.40, -.045)), ((-.26, .012), (.20, .016), (.36, -.035)), ((.47, -.075), (.53, -.17), (.50, -.27)), ((.485, -.33), (.44, -.36), (.385, -.355)), ((.31, -.33), (.27, -.265), (.18, -.262)), ((.02, -.262), (-.12, -.262), (-.24, -.270)), ((-.34, -.29), (-.42, -.35), (-.52, -.31))]
def swan6(c, x, y, s, n=7, t=0.0, who=None, snowy=.6, lan=None, lanlit=1.0, tilt=0.0, blink=0.0, look=0.0, bury=0.0, hook=False, bowk=0.0, facing=1, col='FAFCFF', front=None):
    """A swan boat from the side. x, y: the ice under its middle; s: its length. who(c): the one inside, in units of s (the seat is at (-.04, -.20)); lan: the lantern hangs from its beak; bury: how deep it is in the snow; hook: number seven has a hook on its beak. Returns where the lamp is."""
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s * facing, s); lw = .016; w_ = Q(col); sh = mix(w_, Q('8FA3D8'), .45); fs = lambda q, k=1.0: (c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, q, lw * k, ink)); lamp = None
    oval(c, 0, .012, .56, .035); fillc(c, ink, .22)
    c.new_path(); c.move_to(-.30, -.20); c.curve_to(-.36, -.44, -.30, -.54, -.20, -.55); c.curve_to(-.14, -.55, -.12, -.48, -.13, -.20); c.close_path(); fs(Q('3E6FC4')); heap6(c, -.30, -.15, -.545, .05 * snowy, 3)
    if who: c.save(); c.rectangle(-2, -3, 4, 2.86); c.clip(); who(c); c.restore()
    # neck and head
    nk = [(.40, -.24), ((.56, -.36), (.27, -.58), (.34, -.80))]; P_ = bez(nk, 18); line(c, P_, .155, ink); line(c, P_, .122, w_); line(c, [(p[0] + .030, p[1]) for p in P_[2:]], .030, sh, .55); hx, hy = .365, -.855 + .008 * look
    c.new_path(); c.save(); c.translate(hx, hy); c.rotate(.10 + .06 * look); c.scale(1.18, .92); c.arc(0, 0, .098, 0, 2 * math.pi); c.restore(); fs(w_); line(c, P_[-3:], .118, w_)
    c.new_path(); c.move_to(hx + .070, hy - .045); c.curve_to(hx + .15, hy - .040, hx + .235, hy + .020, hx + .245, hy + .055); c.curve_to(hx + .20, hy + .075, hx + .12, hy + .070, hx + .072, hy + .052); c.close_path(); fs(Q('FF8A2E'), .85); c.new_path(); c.move_to(hx + .030, hy - .060); c.curve_to(hx + .075, hy - .075, hx + .105, hy - .050, hx + .100, hy - .025); c.curve_to(hx + .095, hy + .020, hx + .080, hy + .045, hx + .074, hy + .052); c.curve_to(hx + .060, hy + .005, hx + .045, hy - .020, hx + .030, hy - .060); c.close_path(); fillc(c, ink)
    if blink > .5: line(c, [(hx - .005, hy - .012), (hx + .038, hy - .008)], .014, ink)
    else: c.new_path(); c.arc(hx + .012, hy - .012, .020, 0, 2 * math.pi); fillc(c, ink); c.new_path(); c.arc(hx + .017, hy - .018, .007, 0, 2 * math.pi); fillc(c, (1, 1, 1))
    heap6(c, hx - .075, hx + .055, hy - .082, .042 * snowy, 4)
    if hook or lan: line(c, [(hx + .205, hy + .062), (hx + .205, hy + .090)], .010, ink)
    if lan: q = lantern6(c, hx + .205, hy + .085, .135, lanlit, t, lan if isinstance(lan, float) else .06 * math.sin(t * 2.7)); lamp = q
    curved(c, SW_HULL); fs(w_); c.save(); curved(c, SW_HULL); c.clip(); c.rectangle(-.6, -.075, 1.3, .1); fillc(c, sh, .55); c.restore()
    c.new_path(); c.move_to(.17, -.255); c.curve_to(.02, -.335, -.22, -.350, -.36, -.385); c.curve_to(-.46, -.41, -.54, -.45, -.60, -.50); c.curve_to(-.60, -.42, -.57, -.37, -.52, -.335); c.curve_to(-.53, -.29, -.49, -.245, -.44, -.235); c.curve_to(-.43, -.19, -.37, -.155, -.31, -.155); c.curve_to(-.28, -.115, -.20, -.095, -.14, -.110); c.curve_to(-.08, -.085, .04, -.095, .09, -.135); c.curve_to(.14, -.165, .17, -.21, .17, -.255); c.close_path(); fs(mix(w_, (1, 1, 1), .25)); [(c.new_path(), c.move_to(*a), c.curve_to(*b, *b, *d), c.set_source_rgb(*mix(ink, w_, .25)), c.set_line_width(lw * .6), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for a, b, d in (((-.50, -.335), (-.36, -.27), (-.20, -.255)), ((-.42, -.235), (-.28, -.20), (-.12, -.200)), ((-.29, -.155), (-.18, -.145), (-.04, -.155)))]
    c.new_path(); c.arc(.235, -.150, .074, 0, 2 * math.pi); fs(Q('2B7FD0'), .75); c.save(); c.translate(.235, -.112); c.scale(1 if facing > 0 else -1, 1); text(c, str(n), 0, 0, .108, Q(PAPER)); c.restore()
    heap6(c, -.42, -.10, -.350, .050 * snowy, 5); heap6(c, .30, .47, -.345, .030 * snowy, 6)
    if front: front(c)
    if bowk > .02: c.save(); c.translate(.375, -.60); c.scale(.001, .001); bow(c, 0, 0, 120 * bowk, t, .8, max(.75, AMB[0])); c.restore()
    if bury > .02: heap6(c, -.66, .64, .04, .30 * bury, 7)
    M = c.get_matrix(); c.restore(); return (x + facing * s * (lamp[0]) , y + s * lamp[1]) if lamp else None
def spool6(c, x, y, s, k=1.0, t=0.0, rot=0.0, sale=True):
    """The big roll of red ribbon. x, y: its middle; s: its height; k: how much is left on it."""
    ink = inkk(); red = Q('F0283C', max(.72, AMB[0])); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .026; w = .30; h = lerp(.16, .40, k)
    c.rectangle(-w, -h, 2 * w, 2 * h); fsq(c, 'F0283C', lw) if False else fill_stroke(c, red, lw, ink); [line(c, [(-w, -h + 2 * h * i / 9), (w, -h + 2 * h * i / 9)], .008, mix(red, ink, .35), .8) for i in range(1, 9)]; c.rectangle(-w, -h * .86, 2 * w, h * .22); fillc(c, (1, 1, 1), .22)
    for d in (-1, 1): oval(c, d * w, 0, .115, .50); fill_stroke(c, Q('E9C79A' if d < 0 else 'F6DDB8'), lw, ink)
    oval(c, w, 0, .038, .11); fillc(c, ink); c.save(); c.translate(0, 0); rr(c, -.235, -.115, .47, .23, .03); fill_stroke(c, Q(PAPER), lw * .7, ink); text(c, '500 YDS', 0, .040, .115, Q(INK)); c.restore()
    if sale:
        c.save(); c.translate(.30, -.40); c.rotate(.18); c.new_path(); [c.line_to(math.cos(math.pi * i / 10) * (.20 if i % 2 else .155), math.sin(math.pi * i / 10) * (.20 if i % 2 else .155)) for i in range(20)]; c.close_path(); fill_stroke(c, Q(SUN), lw * .8, ink); text(c, 'SALE', 0, .036, .100, Q('E8354A')); c.restore()
    c.restore()
def ribline6(c, P, w=9, t=0.0, a=1.0, wave=0.0):
    """The ribbon as a line over the snow."""
    if len(P) < 2: return
    if wave > .01: P = [(x, y + wave * math.sin(i * .9 + t * 6)) for i, (x, y) in enumerate(P)]
    line(c, P, w * 1.7, inkk(), a * .9); line(c, P, w, Q('F0283C', max(.75, AMB[0])), a); line(c, P, w * .28, mix(rgb('F0283C'), (1, 1, 1), .5), .55 * a)
def countsign6(c, x, y, s, n, u=9.0, t=0.0, rot=0.0, have=None, wiggle=None, cloud=0.0, drop=1.0, ph=0.0):
    """The board on the wall of the stand: it used to count the days until summer. n: the number that hangs there; have: the plates that still wait in the row below; wiggle: one of them moves; cloud: the storm above the 1; drop: 0..1 the plate has just been hung up."""
    ink = inkk(); have = [q for q in (3, 2, 1) if q < n] if have is None else have; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .012
    [line(c, [(k * .46, -.66), (k * .46, -.42)], .012, ink) for k in (-1, 1)]; rr(c, -.66, -.45, 1.32, .93, .03); fsq(c, 'C98E5E', lw); [line(c, [(-.64, -.45 + .155 * i), (.64, -.45 + .155 * i)], .005, Q('8E5A3A'), .8) for i in range(1, 6)]; [(c.new_path(), c.arc(a * .625, b * .39 + .015, .010, 0, 2 * math.pi), fillc(c, Q('8E5A3A'))) for a in (-1, 1) for b in (-1, 1)]
    text(c, 'DAYS TO SUMMER', -.20, -.330, .070, Q('F0DCC0')); line(c, [(-.50, -.366), (.10, -.342)], .017, Q('FFFFFF')); text(c, 'NIGHT', -.255, .030, .240, Q('FFF6E9'), stroke=.022, stroke_col=ink)
    def plate(px, py, q, z, a): c.save(); c.translate(px, py); c.rotate(a); line(c, [(0, 0), (0, z * .16)], .010, ink); rr(c, -z * .40, z * .14, z * .80, z * .98, z * .08); fsq(c, 'FFF6E9', lw * (1 if z > .3 else .8)); g = cairo.LinearGradient(0, z * .2, 0, z * 1.05); g.add_color_stop_rgb(0, *Q('FFC23D')); g.add_color_stop_rgb(1, *Q('FF5A34')); text(c, str(q), 0, z * .92, z * .88, source=g, stroke=z * .045, stroke_col=ink); c.restore()
    if n: k = out_back(clamp(drop), 1.5); plate(.355, -.395 - .6 * (1 - k), n, .50, .10 * math.sin(u * 7) * math.exp(-u * 2.2) + ph)
    for i, q in enumerate((3, 2, 1)):
        hx = -.44 + .20 * i; c.new_path(); c.arc(hx, .170, .013, 0, 2 * math.pi); fillc(c, ink)
        if q in have: plate(hx, .175, q, .195, .22 * math.sin(t * 16) * (1 if wiggle == q else 0))
    if cloud > .02:
        c.save(); c.translate(.245, .325); c.scale(cloud * 1.15, cloud * 1.15); [(oval(c, dx, dy, a, b), fillc(c, Q('FFFFFF'))) for dx, dy, a, b in ((-.07, .0, .075, .055), (.0, -.03, .085, .070), (.08, .0, .075, .052), (0, .02, .13, .035))]; [line(c, [(-.10 + .055 * i, .065), (-.13 + .055 * i, .125)], .013, Q('FFFFFF')) for i in range(5)]; c.restore(); [line(c, P_, .013, Q('FFFFFF')) for P_ in ([(.095, .30), (.050, .285)], [(.050, .285), (.074, .265)], [(.050, .285), (.072, .308)])]
    heap6(c, -.64, .64, -.45, .07, 41); c.restore()

# ---------------- him in his own clothes, from behind; the driver, now and forty years ago ----------------
def back6(c, x, y, s, t=0.0, ph=0.0, up=(0, 0), wag=0.0, boots='old', hop=0.0, rot=0.0, look=0.0, ribbon=True, lean=0.0):
    """Him from behind with his yellow pack. up: how far each arm is raised; wag: the raised hands swing; hop: off the ground, in heights; rot: he turns over."""
    c.save(); c.translate(x, y); (soft(c, 0, s * .01, s * .22, s * .030, (.02, .02, .08), .45) if hop < .5 else None); c.translate(0, -hop * s); c.rotate(rot); ink = inkk(); w = s * .050; r = s * .185; b_ = .012 * s * abs(math.sin(ph)); hip, sh = (0, -s * .30 - b_), (lean * s, -s * .55 - b_)
    for j in (-1, 1):
        h = max(0, j * math.sin(ph)); fx, fy = j * s * .070, -h * s * .055; line(c, [(j * s * .055, hip[1]), (fx, fy - s * .05)], s * .100, ink); line(c, [(j * s * .055, hip[1]), (fx, fy - s * .05)], s * .052, Q('3A3F70')); rr(c, fx - s * .052, fy - s * .105, s * .104, s * .105, s * .026); fill_stroke(c, Q({'old': 'C88462', 'new': EMBER}.get(boots, EMBER)), s * .020, ink); line(c, [(fx - s * .044, fy - s * .010), (fx + s * .044, fy - s * .010)], s * .022, ink)
    for j, u in zip((-1, 1), up): a = (sh[0] + j * s * .085, sh[1] + s * .055); sw = j * math.sin(ph) * .05 * s; h = (lerp(sh[0] + j * s * .150, sh[0] + j * s * (.27 + .07 * wag), u), lerp(sh[1] + s * .245 + sw, sh[1] - s * (.24 - .02 * abs(wag)), u)); arm6(c, a, h, w, j, TEAL, bend=1 if u < .5 else -1)
    P_ = [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)]; line(c, P_, s * .235, ink); line(c, P_, s * .190, Q(TEAL)); rr(c, sh[0] - s * .108, sh[1] + s * .012, s * .216, s * .250, s * .055); fill_stroke(c, Q(SUN), s * .024, ink); rr(c, sh[0] - s * .072, sh[1] + s * .150, s * .144, s * .085, s * .024); fill_stroke(c, Q(mix(SUN, INK, .15)), s * .018, ink)
    if ribbon: bow(c, sh[0], sh[1] + s * .075, s * .105, t, .5, max(.75, AMB[0]))
    head(c, sh[0], -s * .745 - b_, r, face=False, halo=False, tilt=.05 * math.sin(ph) + look); c.restore()
def bback6(c, x, y, r, t=0.0, up=(0, 0), wag=0.0, tilt=0.0, coat=False, bino=False, ribbon=True):
    """Him from behind, from the waist up, big in the picture."""
    ink = inkk(); col = COAT if coat else TEAL; lw = r * .115
    for j, u in zip((-1, 1), up):
        a = (x + j * r * .90, y + r * 1.80); h = (lerp(x + j * r * 1.30, x + j * r * (1.75 + .42 * wag), u), lerp(y + r * 4.2, y - r * (.62 - .10 * abs(wag)), u)) if not bino else (x + j * r * .95, y + r * .30); e = joint(*a, *h, r * 1.45, r * 1.35, -j if u > .4 and not bino else j); line(c, [a, e, h], r * .66, ink); line(c, [a, e, h], r * .45, Q(col)); d = math.atan2(h[1] - e[1], h[0] - e[0]); c.save(); c.translate(*h); c.rotate(d); rr(c, -r * .36, -r * .33, r * .24, r * .66, r * .09); fill_stroke(c, Q(FURC if coat else PAPER), r * .09, ink); c.save(); c.scale(1.12, 1); c.new_path(); c.arc(r * .10, 0, r * .30, 0, 2 * math.pi); c.restore(); fill_stroke(c, Q(EMBER), r * .10, ink); c.restore()
    c.new_path(); c.move_to(x - r * 1.26, y + r * 9); c.curve_to(x - r * 1.30, y + r * 1.9, x - r * 1.05, y + r * 1.16, x, y + r * 1.02); c.curve_to(x + r * 1.05, y + r * 1.16, x + r * 1.30, y + r * 1.9, x + r * 1.26, y + r * 9); c.close_path(); fill_stroke(c, Q(col), lw, ink); rr(c, x - r * .62, y + r * .84, r * 1.24, r * .40, r * .2); fill_stroke(c, mix(Q(TEAL), ink, .22) if not coat else Q(FURC), lw * .9, ink)
    if coat: text(c, 'LIFE', x, y + r * 2.25, r * .74, Q(PAPER)); text(c, 'GUARD', x, y + r * 2.95, r * .74, Q(PAPER))
    else:
        rr(c, x - r * .80, y + r * 1.36, r * 1.60, r * 2.0, r * .34); fill_stroke(c, Q(SUN), lw, ink); rr(c, x - r * .52, y + r * 2.30, r * 1.04, r * .72, r * .16); fill_stroke(c, Q(mix(SUN, INK, .15)), lw * .8, ink)
        if ribbon: bow(c, x, y + r * 1.86, r * .72, t, .5, max(.75, AMB[0]))
    head(c, x, y, r, face=False, halo=False, tilt=tilt, lw=lw)
BEARD, BEARD_Y = 'D9DCE8', '5A3A2C'
def dhead6(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, young=0.0, tilt=0.0, frost_=0.0, cold=0.0):
    """The plow driver's head. young: forty years ago: the same nose, the same cap, a brown beard."""
    ink = inkk(); lw = r * .115; bd = mix(Q(BEARD), Q(BEARD_Y), young); c.save(); c.translate(x, y); c.rotate(tilt); x = y = 0.0; lx, ly = look[0] * r * .13, look[1] * r * .1; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, Q('F3C6A5'), lw, ink); L_ = lerp(1.42, 1.20, young); c.new_path(); c.move_to(x - r * .97, y + r * .12); c.curve_to(x - r * .98, y + r * .98, x - r * .5, y + r * L_, x, y + r * L_); c.curve_to(x + r * .5, y + r * L_, x + r * .98, y + r * .98, x + r * .97, y + r * .12); c.curve_to(x + r * .7, y + r * .52, x + r * .4, y + r * .38, x, y + r * .40); c.curve_to(x - r * .4, y + r * .38, x - r * .7, y + r * .52, x - r * .97, y + r * .12); c.close_path(); fill_stroke(c, bd, lw, ink); my = y + r * .74
    if talk > .08: oval(c, x + lx, my, r * .176, r * .16 * (.3 + .8 * talk)); fillc(c, mix(ink, EMBER, .25))
    elif mood == 'grim': line(c, [(x - r * .18, my + r * .03), (x + r * .18, my + r * .03)], lw * .8, ink)
    elif mood == 'shock': oval(c, x + lx, my + r * .02, r * .11, r * .14); fillc(c, ink)
    elif mood == 'smile': c.new_path(); c.arc(x + lx, my - r * .16, r * .30, math.pi * .14, math.pi * .86); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    else: c.new_path(); c.arc(x, my - r * .10, r * .22, math.pi * .2, math.pi * .8); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    c.new_path(); c.arc(x + lx * 1.4, y + r * .28 + ly, r * .15, 0, 2 * math.pi); fill_stroke(c, mix(Q('F0A98C'), Q('F0708C'), cold * .6), lw * .7, ink); wide = mood == 'shock'
    for k in (-1, 1):
        px, py = x + k * r * .38 + lx, y + r * .02 + ly
        if blink > .6: line(c, [(px - r * .1, py), (px + r * .1, py)], lw * .8, ink)
        elif mood == 'smile': c.new_path(); c.arc(px, py + r * .07, r * .13, math.pi * 1.12, math.pi * 1.88); c.set_source_rgb(*ink); c.set_line_width(lw * .85); c.stroke()
        elif wide: oval(c, px, py, r * .17, r * .20); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .6); c.stroke(); c.new_path(); c.arc(px + lx * .5, py + ly * .5, r * .085, 0, 2 * math.pi); fillc(c, ink)
        else: c.new_path(); c.arc(px, py, r * .115, 0, 2 * math.pi); fillc(c, ink); c.new_path(); c.arc(px + r * .035, py - r * .04, r * .035, 0, 2 * math.pi); fillc(c, (1, 1, 1))
        dy = (.10 if mood == 'grim' else -.10 if wide or mood == 'smile' else -.02) * r; line(c, [(px - k * r * .18, py - r * .27 + dy), (px + k * r * .2, py - r * .27 - dy * .3)], lw * 1.35, bd)
    c.new_path(); c.move_to(x - r * 1.02, y - r * .24); c.curve_to(x - r * 1.05, y - r * 1.02, x - r * .55, y - r * 1.26, x, y - r * 1.26); c.curve_to(x + r * .55, y - r * 1.26, x + r * 1.05, y - r * 1.02, x + r * 1.02, y - r * .24); c.close_path(); fill_stroke(c, Q('3F62D8'), lw, ink); c.new_path(); c.move_to(x - r * 1.10, y - r * .22); c.curve_to(x - r * .6, y - r * .46, x + r * .6, y - r * .46, x + r * 1.10, y - r * .22); c.curve_to(x + r * .7, y - r * .02, x - r * .7, y - r * .02, x - r * 1.10, y - r * .22); c.close_path(); fill_stroke(c, Q('2D48A8'), lw, ink)
    rr(c, x - r * .45, y - r * .98, r * .90, r * .42, r * .1); fill_stroke(c, Q(PAPER), lw * .7, ink); text(c, 'PLOW', x, y - r * .685, r * .255, ink); c.restore()
def dbust6(c, x, y, r, t=0.0, hands=None, bends=(1, -1), front=(True, True), young=0.0, **face):
    """The driver from the waist up. hands: from his head, in r."""
    ink = inkk(); lw = r * .115; body = Q('35427E' if young < .5 else '7A3E34'); A = [(x - r * 1.0, y + r * 1.8), (x + r * 1.0, y + r * 1.8)]; hands = hands or (None, None)
    def slv(i): h = (x + hands[i][0] * r, y + hands[i][1] * r); e = joint(*A[i], *h, r * 1.2, r * 1.15, bends[i]); line(c, [A[i], e, h], r * .72, ink); line(c, [A[i], e, h], r * .50, body); c.new_path(); c.arc(h[0], h[1], r * .32, 0, 2 * math.pi); fill_stroke(c, Q('7A5646'), r * .10, ink)
    for i in (0, 1):
        if hands[i] and not front[i]: slv(i)
    c.new_path(); c.move_to(x - r * 1.42, y + r * 9); c.curve_to(x - r * 1.46, y + r * 1.9, x - r * 1.15, y + r * 1.16, x, y + r * 1.02); c.curve_to(x + r * 1.15, y + r * 1.16, x + r * 1.46, y + r * 1.9, x + r * 1.42, y + r * 9); c.close_path(); fill_stroke(c, body, lw, ink)
    if young < .5:
        for k in (-1, 1):
            c.new_path(); c.move_to(x + k * r * .30, y + r * 1.12); c.line_to(x + k * r * .98, y + r * 1.30); c.line_to(x + k * r * 1.1, y + r * 9); c.line_to(x + k * r * .10, y + r * 9); c.line_to(x + k * r * .10, y + r * 1.9); c.close_path(); fill_stroke(c, Q('D8F03C'), lw * .8, ink); c.rectangle(x + (r * .14 if k > 0 else -r * 1.05), y + r * 2.5, r * .91, r * .26); fillc(c, Q('E8ECF5'))
    else: line(c, [(x, y + r * 1.4), (x, y + r * 9)], r * .10, ink); [line(c, [(x + k * r * .62, y + r * 1.5), (x + k * r * .70, y + r * 9)], r * .09, mix(body, ink, .4)) for k in (-1, 1)]
    dhead6(c, x, y, r, young=young, **face)
    for i in (0, 1):
        if hands[i] and front[i]: slv(i)
def driver6(c, x, y, s, t=0.0, hands=None, feet=None, facing=1, young=0.0, prop=None, **face):
    """The driver, whole. x, y: the ground; s: his height; hands: from the shoulders, in s; prop(c, hand): what he holds in his right hand."""
    ink = inkk(); w = s * .062; body = Q('35427E' if young < .5 else '7A3E34'); r = s * .150; hip, sh = (x, y - s * .34), (x, y - s * .64); hands = hands or ((-.20, .28), (.20, .28)); feet = feet or ((-.09, 0), (.09, 0)); H_ = [(sh[0] + h[0] * s, sh[1] + h[1] * s) for h in hands]
    for fx, fy in feet: f = (x + fx * s, y + fy * s - s * .03); line(c, [(x + (fx * .7) * s, hip[1]), f], s * .125, ink); line(c, [(x + (fx * .7) * s, hip[1]), f], s * .080, body); rr(c, f[0] - s * .055 + facing * s * .012, f[1] - s * .035, s * .115, s * .070, s * .022); fill_stroke(c, Q('5A4038'), w * .36, ink)
    arm6(c, (sh[0] - s * .115, sh[1] + s * .06), H_[0], w, -1, '35427E' if young < .5 else '7A3E34', mit='7A5646'); line(c, [(hip[0], hip[1]), (sh[0], sh[1] + s * .07)], s * .315, ink); line(c, [(hip[0], hip[1]), (sh[0], sh[1] + s * .07)], s * .265, body)
    if young < .5: [(poly(c, [(x + k * s * .025, sh[1] - s * .05), (x + k * s * .125, sh[1] - s * .01), (x + k * s * .128, hip[1] + s * .10), (x + k * s * .012, hip[1] + s * .10)]), fill_stroke(c, Q('D8F03C'), w * .30, ink), c.rectangle(x + (s * .016 if k > 0 else -s * .124), sh[1] + s * .17, s * .108, s * .036), fillc(c, Q('E8ECF5'))) for k in (-1, 1)]
    if prop: prop(c, H_[1])
    arm6(c, (sh[0] + s * .115, sh[1] + s * .06), H_[1], w, 1, '35427E' if young < .5 else '7A3E34', mit='7A5646'); dhead6(c, x, sh[1] - r * .90, r, young=young, **face); return dict(head=(x, sh[1] - r * .90), r=r, hands=H_, shoulder=sh)

# ---------------- the car, a year ago ----------------
WIN6 = (500, 84, 1040, 580)
def splat6(c, x, y, s, k=1.0, t=0.0, seed=2, drip=1.0):
    """What a snowball leaves on a window. k: 0..1 it lands; drip: how far it has run down."""
    if k <= .02: return
    R = random.Random(seed); c.save(); c.translate(x, y); c.scale(k, k); wh = Q('FFFFFF', max(.8, AMB[0]))
    for i in range(46):      # crumbs: many near, a few far out, no two alike
        a = R.uniform(0, 2 * math.pi); q = R.random(); L_ = s * (.70 + 1.05 * q ** 1.8); z = s * (.16 - .11 * q) * R.uniform(.5, 1.25); oval(c, math.cos(a) * L_, math.sin(a) * L_ * .92, z * R.uniform(1.0, 1.9), z, a); fillc(c, wh, .95)
    P_ = [(math.cos(2 * math.pi * i / 26) * s * R.uniform(.60, .92), math.sin(2 * math.pi * i / 26) * s * R.uniform(.58, .88)) for i in range(26)]; poly(c, P_); fillc(c, wh); soft(c, s * .1, s * .14, s * .55, s * .5, rgb('A9BCE8'), .55); [(oval(c, a * s, b * s, q * s, q * s), fillc(c, rgb('B9C8EC'), .7)) for a, b, q in ((-.25, -.2, .12), (.2, .1, .15), (-.1, .32, .09), (.32, -.28, .08))]
    for i in range(5): xx = s * (-.5 + .25 * i); L_ = s * (.5 + .5 * R.random()) * drip; line(c, [(xx, s * .5), (xx, s * .55 + L_)], s * .07, wh, .8)
    c.restore()
def frost6(c, x, y, w, h, a, seed=3):
    """Ice flowers that grow in from the corners of a window; at 1 one cannot see out any more."""
    if a <= .01: return
    c.save(); rr(c, x, y, w, h, 96); c.clip(); R = random.Random(seed)
    if a > .5: c.set_source_rgba(.86, .93, 1, .92 * ease((a - .5) / .5)); c.paint()
    for cx, cy in ((x, y), (x + w, y), (x, y + h), (x + w, y + h)):
        g = cairo.RadialGradient(cx, cy, 0, cx, cy, 520 * a + 60); g.add_color_stop_rgba(0, .93, .97, 1, .95 * min(1, a * 1.3)); g.add_color_stop_rgba(.6, .85, .93, 1, .50 * a); g.add_color_stop_rgba(1, .8, .9, 1, 0); c.set_source(g); c.paint(); dx, dy = (1 if cx == x else -1), (1 if cy == y else -1)
        for _ in range(11):
            an = R.uniform(.06, 1.5); L_ = R.uniform(150, 520) * a; ex, ey = cx + dx * math.cos(an) * L_, cy + dy * math.sin(an) * L_; line(c, [(cx, cy), (ex, ey)], 4.5, (1, 1, 1), .85 * min(1, a * 1.4)); b = math.atan2(ey - cy, ex - cx)
            for q in (.3, .45, .6, .75, .9): px, py = lerp(cx, ex, q), lerp(cy, ey, q); [line(c, [(px, py), (px + math.cos(b + k * .85) * L_ * .16 * (1.2 - q), py + math.sin(b + k * .85) * L_ * .16 * (1.2 - q))], 3, (1, 1, 1), .8 * min(1, a * 1.4)) for k in (-1, 1)]
    c.restore()
def bliz6(c, t, k=1.0, wind=1.0, haze=.0, col='AEBDD2', layers=(0, 1, 2), a=1.0):
    """The storm in front of everything. The big flakes move on twos, like a drawn film, which also keeps the file small."""
    if haze > .01:
        for i in range(5): y = H * (.12 + .2 * i); x = ((t * (260 + 70 * i) * wind + i * 700) % 3800) - 900; soft(c, W - x, y, 900, 150, rgb(col), haze * (.35 + .12 * math.sin(i * 2.1)))
        c.set_source_rgba(*rgb(col), haze * .30); c.paint()
    t2 = math.floor(t * 15) / 15
    if 0 in layers: snow(c, t2, .9 * wind, .5, .55 * a * k, (0,), 1.1)
    if 1 in layers: snow(c, t2, 1.05 * wind, .55, .70 * a * k, (1,), 1.0)
    if 2 in layers and k > .5: snow(c, t2, 1.0 * wind, .6, .45 * a * k, (2,), 1.0)
def incar6(c, t, tod='year6', fr=.3, light=None, who=None, gap=0.0, warm=0.0, sn=1.0, splat=0.0, gifts=True, wheel=True, dark=0.0, clock_=None, vent=0.0, over=None, hz=330, dawn=0.0, out=None, drip=1.0, blow=0.0):
    """Inside his car, looking across the driver's seat at the window. He sits at about (960, 500), r 150. light: (x, y, size) out there; fr: ice flowers; gap: how far the window is open; splat: a snowball has hit it; over(c): in front of him."""
    m = lambda a, b: mix(rgb(a), rgb(b), warm); c.set_source_rgb(*m('1B1845', '4A2B4E')); c.paint(); x, y, w, h = WIN6; P = OC[tod]
    def glass(x, y, w, h, r_, gp):      # what is on the glass goes down with it
        rr(c, x, y, w, h, r_); c.clip()
        if gp > .5: c.rectangle(x, y + gp, w, h); c.clip(); c.translate(0, gp)
    def pane(x, y, w, h, r_, fr_, fx=0, gp=0.0):
        c.save(); rr(c, x, y, w, h, r_); c.clip(); c.save(); c.translate(0, 40); lake6(c, t, tod, hz=hz, px=fx, cover=1.0, seed=4); c.restore()
        if out: out(c)
        if light: far_light(c, light[0], light[1], light[2], t)
        if sn > .01: c.save(); c.rectangle(x, y, w, h); c.clip(); t2 = math.floor(t * 15) / 15; snow(c, t2, .9, .6, .8 * sn, (0, 1), .85); c.restore()
        c.restore(); c.save(); glass(x, y, w, h, r_, gp); g = cairo.LinearGradient(x, y, x + w, y + h); [g.add_color_stop_rgba(p, 1, 1, 1, a) for p, a in ((0, .12), (.32, .02), (.5, .08), (.72, 0))]; c.set_source(g); c.paint(); frost6(c, x, y, w, h, fr_, 3 + int(fx)); c.restore()
    pane(-60, 130, 440, 470, 90, min(1, fr * 1.15 + .05), 300); rr(c, -60, 130, 440, 470, 90); c.set_source_rgb(*INK); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(*m('3A3478', '7A4660')); c.set_line_width(13); c.stroke()
    pane(x, y, w, h, 100, fr, gp=gap)
    if splat > .02: c.save(); glass(x, y, w, h, 100, gap); splat6(c, x + w * .70, y + h * .42, 118, splat, t, drip=drip); c.restore()
    if gap > .5: c.save(); rr(c, x, y, w, h, 100); c.clip(); c.rectangle(x, y + gap - 9, w, 14); fillc(c, INK, .75); c.rectangle(x, y + gap - 5, w, 7); fillc(c, (.92, .97, 1), .95); c.restore()
    rr(c, x, y, w, h, 100); c.set_source_rgb(*INK); c.set_line_width(40); c.stroke_preserve(); c.set_source_rgb(*m('3A3478', '7A4660')); c.set_line_width(16); c.stroke()
    c.rectangle(-10, y + h + 26, W + 20, H); fillc(c, m('2B2664', '5E3654')); c.rectangle(-10, y + h + 26, W + 20, 15); fillc(c, INK); rr(c, 1120, 800, 260, 60, 26); fill_stroke(c, m('3F3888', '7E4660'), 12); rr(c, 1330, 742, 96, 30, 14); fill_stroke(c, rgb('8E97C4'), 10)
    if gifts: gift(c, 60, 640, 230, rgb('39A96B'), SUN); gift(c, 250, 740, 270, rgb('E9E2F5'), rgb('F0283C'), bow=1 if gifts != 'open' else .02)
    rr(c, 735, 470, 450, 1100, 120); fill_stroke(c, m('4A4396', '8E4F68'), 20); rr(c, 820, 352, 280, 190, 66); fill_stroke(c, m('544CA6', '9A5870'), 20)
    if who: who(c)
    if wheel:
        c.save(); c.translate(1700, 960); c.scale(.62, 1); [(c.new_path(), c.arc(0, 0, 268, 0, 2 * math.pi), c.set_source_rgb(*q), c.set_line_width(ww), c.stroke()) for ww, q in ((70, INK), (42, m('5A53B0', 'A8607A')))]; c.restore(); rr(c, 1640, 900, 180, 110, 40); fill_stroke(c, m('453E90', '8E4F68'), 16)
        c.new_path(); c.move_to(1590, H + 10); c.curve_to(1600, 800, 1700, 690, 1930, 670); c.line_to(1930, H + 10); c.close_path(); c.set_source_rgba(*INK, .0); c.fill()
    if clock_: rr(c, 1626, 668, 236, 100, 26); fill_stroke(c, INK, 9, m('3A3478', '7A4660')); text(c, clock_, 1744, 740, 74, rgb('6FE7D8'))
    if over: over(c)
    if dark > .01: c.set_source_rgba(.02, .02, .08, dark); c.paint()
def splitdoor6(c, x, y, s, t=0.0, tod='year6', who=None, below=None, open_=1.0, fr=.6, snowy=1.0, lit=0.0, seed=1):
    """The driver's door from outside, very big. x, y: the lower left corner of the door; s: its width. who(c): the one inside, at the window (his head at about (.52, -1.12)); below(c): who sits in front of the door; open_: how far the window is down. All in units of s."""
    ink = inkk(); c.save(); c.translate(x, y); c.scale(s, s); lw = .022; T_ = Q(TEAL); D_ = mix(T_, ink, .28)
    c.rectangle(-1.6, -.95, 4.2, .80); fill_stroke(c, T_, lw, ink); c.rectangle(-1.6, -.34, 4.2, .22); fillc(c, D_); line(c, [(-1.6, -.34), (2.6, -.34)], .010, ink)
    poly(c, [(-1.6, -1.72), (.90, -1.72), (1.28, -.95), (-1.6, -.95)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, T_, lw, ink)
    WP = [(-.02, -.98), (-.02, -1.60), (.84, -1.60), (1.13, -.98)]; poly(c, WP); fill_stroke(c, mix(rgb('1B1845'), Q('4A3A6E'), .4), lw, ink); c.save(); poly(c, WP); c.clip(); rr(c, -.22, -1.30, .52, .8, .10); fill_stroke(c, mix(rgb('3A347E'), ink, .1), lw * .8, ink)
    if lit > .01: glow(c, .5, -1.25, .9, SUN, .35 * lit)
    c.restore(); c.save(); c.rectangle(-3, -4, 8, 3.02); c.clip(); (who(c) if who else None); c.restore()
    if open_ < .97: c.save(); poly(c, WP); c.clip(); yy = lerp(-1.62, -.97, open_); c.rectangle(-.1, yy, 1.4, 2); fillc(c, Q('BFD6F4'), .30 + .60 * fr); c.rectangle(-.1, yy, 1.4, .014); fillc(c, (1, 1, 1), .9); c.restore()
    c.new_path(); c.move_to(-.02, -.98); c.line_to(-.02, -1.60); c.line_to(.84, -1.60); c.line_to(1.13, -.98); c.set_source_rgb(*ink); c.set_line_width(lw * 1.2); c.stroke(); line(c, [(-.10, -.985), (1.22, -.985)], lw * 1.7, ink); line(c, [(-.10, -.985), (1.22, -.985)], lw * .7, mix(T_, (1, 1, 1), .25))
    [line(c, P_, .016, ink) for P_ in ([(-.10, -1.70), (-.10, -.15)], [(1.26, -.95), (1.26, -.15)])]; rr(c, -.02, -.84, .20, .055, .02); fill_stroke(c, mix(D_, ink, .3), lw * .7, ink); rr(c, .02, -.832, .13, .022, .01); fillc(c, Q('C9D0EE'))
    poly(c, [(-1.3, -.98), (-1.3, -1.56), (-.22, -1.60), (-.22, -.98)]); fill_stroke(c, mix(rgb('1B1845'), Q('4A3A6E'), .3), lw, ink); c.save(); poly(c, [(-1.3, -.98), (-1.3, -1.56), (-.22, -1.60), (-.22, -.98)]); c.clip(); c.set_source_rgba(*Q('DCE9FF'), .55 * fr); c.paint(); c.restore()
    if snowy > .02: heap6(c, -1.6, .92, -1.715, .16 * snowy, 51, None, lw); heap6(c, 1.0, 2.6, -.955, .10 * snowy, 52, None, lw)
    c.rectangle(-1.6, -.15, 4.2, .10); fill_stroke(c, mix(D_, ink, .45), lw, ink)
    if below: below(c)
    c.restore()
def pipe6(c, t, cover=0.0, smoke_=1.0, tod='year6', shake_=1.0, dig=0.0, sn=1.0, hands=None, front=None, red=1.0):
    """The back of his car and the tailpipe, very near. cover: 0 the pipe is free, 1 it is under the snow; smoke_: how much comes out."""
    lake6(c, t, tod, hz=330, cover=1.0, seed=4); P = OC[tod]; sh = shake_ * 2.2 * math.sin(t * 61)
    with light_(tod, .80):
        ink = inkk(); T_ = Q(TEAL); c.save(); c.translate(sh, sh * .6)
        rr(c, 560, -260, 1700, 950, 130); fill_stroke(c, T_, 20, ink); rr(c, 700, -200, 1500, 400, 90); fill_stroke(c, mix(rgb('1B2154'), ink, .2), 20, ink); rr(c, 610, 340, 130, 220, 36); fill_stroke(c, Q('E8354A', 1), 17, ink); glow(c, 675, 450, 260, rgb('FF4A4A'), .50 * red); rr(c, 1010, 390, 470, 190, 28); fill_stroke(c, Q(PAPER), 16, ink); text(c, 'BRRR 47', 1245, 520, 104, INK)
        rr(c, 480, 630, 1600, 130, 50); fill_stroke(c, mix(T_, ink, .5), 20, ink); heap6(c, 640, 1980, -190, 130, 61, None, 16); heap6(c, 520, 2000, 632, 46, 62, None, 13)
        for i in range(16):
            v = (t * .62 + i / 16) % 1; a = smoke_ * .60 * (1 - v) * min(1, v * 7)
            if a > .01: puff(c, 800 - 640 * v + 26 * math.sin(i * 2.1 + t), 838 - 250 * v * v - 30 * v + 34 * math.sin(i * 1.7), 24 + 96 * v, mix(Q('E6ECF8'), rgb(P['sky'][3]), .25), a)
        c.new_path(); c.arc(812, 832, 62, 0, 2 * math.pi); fill_stroke(c, Q('C4CBE6'), 18, ink); c.new_path(); c.arc(812, 832, 38, 0, 2 * math.pi); fillc(c, ink); rr(c, 812, 770, 420, 122, 30); c.save(); c.rectangle(850, 760, 900, 140); c.clip(); rr(c, 700, 772, 700, 120, 30); fill_stroke(c, Q('A9B2D2'), 17, ink); c.restore(); c.restore()
        if hands: hands(c)
        yy = lerp(1010, 720, cover); wh = Q('F6F9FF'); T2 = [(x, yy + 36 * math.sin(x * .0045 + 1) + 16 * math.sin(x * .013) + (190 * math.exp(-((x - 780) / 190.0) ** 2) * dig)) for x in range(-20, W + 41, 20)]; poly(c, T2 + [(W + 40, H + 40), (-20, H + 40)]); grad(c, 0, yy - 40, 0, H + 60, ((0, wh), (.35, mix(wh, rgb(P['snow'][1]), .45)), (1, rgb(P['snow'][1])))); c.fill(); line(c, T2, 15, ink); line(c, [(x, y + 15) for x, y in T2], 9, (1, 1, 1), .55)
        if front: front(c)
    if sn > .01: bliz6(c, t, .8 * sn, 1.0, .14 * sn)
def co6(c, x, y, s, a):
    for dx, r, col, ch in ((-.62, .74, rgb('3B4066'), 'C'), (.66, .86, rgb('E8354A'), 'O')): c.new_path(); c.arc(x + dx * s, y, r * s, 0, 2 * math.pi); fillc(c, INK, a); c.new_path(); c.arc(x + dx * s, y, r * s - s * .16, 0, 2 * math.pi); fillc(c, col, a); c.select_font_face('Lilita One'); c.set_font_size(s * .95); c.set_source_rgba(1, 1, 1, a); c.move_to(x + dx * s - s * .27, y + s * .33); c.show_text(ch)
def road6(c, x, y, s, t=0.0, tod='year6', lights=0.0, hazard=0.0, ribbon=None, bury=.35, cover=.8, driver=None, shade=.14, body=TEAL, ground=None, door=0.0):
    """His car on the snowy road, from the side; the same drawing as in Night 1. Returns nothing. door: his door stands open."""
    P = OC[tod]; car(c, x, y, s, lights=lights, cabin=.10 + .25 * lights, cover=cover, bury=bury, hazard=hazard, ribbon=ribbon, t=t, driver=driver, shade=shade, ground=ground or mix(rgb(P['snow'][0]), rgb(P['snow'][1]), .35), body=body)
    if door > .02:      # it opens toward us: a second panel in front
        k = s / 1000; c.save(); c.translate(x - s / 2, y); c.scale(k, k); w_ = 270 * door; poly(c, [(632, -322), (632 + w_ * .55, -352), (632 + w_ * .55, -96), (632, -112)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(body, INK, shade + .05), 15); poly(c, [(632 + w_ * .06, -326), (610 + w_ * .10, -424), (590 + w_ * .55, -452), (632 + w_ * .50, -350)]); fill_stroke(c, rgb('2A3570'), 12); c.restore()

# ---------------- the lake cut open, and from below ----------------
def icebot6(x, x0=520, x1=1480, a=132, b=44): return lerp(a, b, ease((x - x0) / (x1 - x0)))      # how thick the ice is at x, in pixels: 22 to an inch
def cut6(c, t, tod='day6', y=560, thick=icebot6, back=None, on=None, creek=1.0, cover=0.0, x0=-40, x1=W + 40, white=None, water=1.0, bed=True, hz=250, holes=(), crack=0.0, fish=True, light=.95, under=None):
    """The lake from the side, cut open. y: the top of the ice; thick(x): how thick it is there; on(c): who stands on it; creek: moving water that comes in from the right; holes: [(x, how deep)] drilled; white: (x0, x1, h) a layer of white ice on top."""
    P = OC[tod]; lake6(c, t, tod, hz=hz, cover=max(cover, .55)); k = P['k']; day = k > .9
    if back: back(c)
    top = [(x, y + 2 * math.sin(x * .02)) for x in range(x0, x1 + 21, 20)]; bot = [(x, y + thick(x) + 5 * math.sin(x * .017 + 1) + 3 * math.sin(x * .05)) for x in range(x0, x1 + 21, 20)]
    W0_, W1_, W2_ = (('2E8FB4', '15628E', '0A3560') if day else ('1C5A84', '0E3560', '061A38')); poly(c, bot + [(x1 + 20, H + 40), (x0, H + 40)]); grad(c, 0, y + 60, 0, H, ((0, W0_), (.4, W1_), (1, W2_))); c.fill()
    R = random.Random(6)
    for i in range(9): x = lerp(80, W - 60, i / 8) + 30 * math.sin(i * 3); c.new_path(); c.move_to(x, y + thick(x)); c.line_to(x + 70, y + thick(x)); c.line_to(x - 60, H); c.line_to(x - 240, H); c.close_path(); fillc(c, (.75, .95, 1), .05 + .02 * math.sin(t * .9 + i))
    if bed: c.new_path(); c.move_to(x0, H - 60); c.curve_to(500, H - 40, 900, H - 80, 1250, H - 150); c.curve_to(1500, H - 220, 1700, H - 330, x1 + 40, H - 400); c.line_to(x1 + 40, H + 40); c.line_to(x0, H + 40); c.close_path(); fillc(c, mix(rgb('6A5A62'), rgb(W2_), .55)); [(oval(c, x, H - 40 - max(0, (x - 1000)) * .30 + R.uniform(0, 60), R.uniform(12, 34), R.uniform(8, 18)), fillc(c, mix(rgb('8A7A80'), rgb(W2_), .5))) for x in [R.uniform(0, W) for _ in range(30)]]
    if creek > .01:
        for i in range(30): v = (t * .42 * R.uniform(.7, 1.3) + R.random()) % 1; x = lerp(W + 60, 1020, v) ; yy = y + 88 + 230 * R.random() + 40 * math.sin(v * 5 + i); L_ = R.uniform(70, 170); line(c, [(x, yy), (x - L_ * .5, yy + 9 * math.sin(i + t * 3)), (x - L_, yy + 4)], 6, (.80, .97, 1), .60 * creek * math.sin(math.pi * v))
    if under: under(c)
    if fish: fx = 420 + 120 * math.sin(t * .5); fishy6(c, fx, H - 150 + 14 * math.sin(t * 1.3), 62, t, 1 if math.cos(t * .5) > 0 else -1)
    poly(c, top + bot[::-1]); g = cairo.LinearGradient(0, y, 0, y + 140); a_, b_ = ((rgb('E8FAFF'), rgb('8FD0E6')) if day else (rgb('BFE4F6'), rgb('4C8CB4'))); g.add_color_stop_rgb(0, *a_); g.add_color_stop_rgb(1, *b_); c.set_source(g); c.fill(); c.save(); poly(c, top + bot[::-1]); c.clip()
    for i in range(26): x = R.uniform(x0, x1); line(c, [(x, y + R.uniform(8, 60)), (x + R.uniform(20, 60), y + R.uniform(8, 80))], 4, (1, 1, 1), .40)
    if white: a, b, h_ = white; c.rectangle(a, y - 4, b - a, h_); fillc(c, 'F4F8FC'); [(c.new_path(), c.arc(R.uniform(a, b), y + R.uniform(4, h_ - 4), R.uniform(3, 9), 0, 2 * math.pi), c.set_source_rgba(*rgb('9DB8CE'), .9), c.set_line_width(2.5), c.stroke()) for _ in range(int((b - a) / 9))]
    for hx, dp in holes: c.rectangle(hx - 15, y - 6, 30, (thick(hx) + 14) * dp); fillc(c, mix(rgb(W0_), INK, .25)); line(c, [(hx - 15, y - 4), (hx - 15, y + thick(hx) * dp)], 4, INK, .55); line(c, [(hx + 15, y - 4), (hx + 15, y + thick(hx) * dp)], 4, INK, .55)
    if crack > .01: RR = random.Random(9); [line(c, [(1180 + i * 60, y), (1180 + i * 60 + RR.uniform(-30, 30), y + thick(1200) * .5), (1180 + i * 60 + RR.uniform(-40, 40), y + thick(1200) * 1.05 * crack)], 5, (1, 1, 1), .9 * crack) for i in range(6)]
    c.restore(); line(c, top, 9, INK); line(c, bot, 7, INK, .85); s_ = rgb(P['snow'][0])
    for i in range(16): x = R.uniform(x0, x1); q = R.uniform(60, 220); heap6(c, x, x + q, y + 1, R.uniform(8, 20), i + 70, s_)
    if on: on(c)
def fishy6(c, x, y, s, t=0.0, face=1, look=(0, 0), wide=0.0):
    """Somebody who lives down there."""
    c.save(); c.translate(x, y); c.scale(s * face, s); w = .16 * math.sin(t * 6); poly(c, [(-.95, 0), (-1.5, -.42 + w), (-1.38, w * .6), (-1.5, .42 + w)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('E8A13A'), .10); oval(c, 0, 0, 1.05, .52); fill_stroke(c, rgb('F3B650'), .10); c.new_path(); c.move_to(-.25, -.46); c.curve_to(-.1, -.86, .25, -.80, .32, -.46); fill_stroke(c, rgb('E8A13A'), .09); [line(c, [(-.5 + .3 * i, -.30), (-.42 + .3 * i, 0), (-.5 + .3 * i, .30)], .06, rgb('C97F28')) for i in range(3)]
    r_ = .20 + .07 * wide; c.new_path(); c.arc(.58, -.12, r_, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), .07); c.new_path(); c.arc(.58 + look[0] * .07, -.12 + look[1] * .08, .09, 0, 2 * math.pi); fillc(c, INK); (oval(c, .98, .10, .07, .10), fillc(c, INK)) if wide > .3 else line(c, [(.80, .16), (.98, .12)], .07, INK); c.restore()
def underice6(c, t, steps=(), glow_=(960, 330), crack=(), fish=(1420, 800), a=1.0, tod='mid6'):
    """From under the ice: a bright ceiling, two bare feet on it, and the light of his own head. steps: [(x, y, rot, side, strength)] where a foot stands; crack: [(x, y, k, seed)]."""
    grad(c, 0, 0, 0, H, ((0, '5FA3CC'), (.30, '2E6A9C'), (.62, '123A66'), (1, '04122C'))); c.paint(); R = random.Random(12)
    for i in range(14): x, y = R.uniform(-100, W + 100), R.uniform(-40, 520); soft(c, x, y, R.uniform(160, 420), R.uniform(40, 110), rgb('A9DCF4'), R.uniform(.10, .28), R.uniform(-.3, .3))
    glow(c, glow_[0], glow_[1], 760, rgb('CFE2FF'), .62 * a); glow(c, glow_[0], glow_[1], 300, rgb('F0F6FF'), .60 * a)
    for i in range(12): v = i / 12; crackline(c, R, R.uniform(-100, W), 40 + 620 * v, .2 + .7 * (1 - v), 8, (1, 1, 1), .16)
    for i in range(26): x, y = R.uniform(0, W), R.uniform(20, 640); c.new_path(); c.arc(x, y, R.uniform(5, 26), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .16); c.set_line_width(4); c.stroke()
    for x, y, k, sd in crack:
        if k > .02: cracks6(c, x, y, 420, k, sd)
    for x, y, rot, side, k in steps:
        if k > .02: c.save(); c.translate(x, y); c.rotate(rot); c.scale(side, 1); soft(c, 0, 10, 130 * k, 170 * k, (1, 1, 1), .75 * k); sole6(c, 0, 0, 150, k); c.restore()
    for i in range(16): v = (t * .16 * R.uniform(.7, 1.4) + R.random()) % 1; c.new_path(); c.arc(R.uniform(100, W - 100) + 14 * math.sin(t * 2 + i), lerp(H + 20, 260, v), R.uniform(4, 11), 0, 2 * math.pi); c.set_source_rgba(.85, .96, 1, .55 * math.sin(math.pi * v)); c.set_line_width(3.5); c.stroke()
    if fish: fishy6(c, fish[0], fish[1], 92, t, -1, (-.6, -1), 1.0)
def sole6(c, x, y, s, a=1.0):
    """The sole of a bare foot, pressed flat against ice."""
    c.save(); c.translate(x, y); c.scale(s, s); q = mix(rgb('8FC0E4'), MOON, .75); c.new_path(); c.move_to(-.05, .62); c.curve_to(-.26, .62, -.27, .30, -.19, .08); c.curve_to(-.14, -.08, -.29, -.18, -.27, -.34); c.curve_to(-.23, -.54, .22, -.54, .27, -.30); c.curve_to(.30, -.08, .14, .02, .17, .28); c.curve_to(.20, .52, .12, .62, -.05, .62); c.close_path(); c.set_source_rgba(*q, a); c.fill_preserve(); c.set_source_rgba(*INK, .75 * a); c.set_line_width(.035); c.stroke()
    for dx, dy, r in ((-.21, -.63, .105), (-.045, -.69, .080), (.085, -.665, .072), (.195, -.605, .064), (.28, -.51, .056)): c.new_path(); c.arc(dx, dy, r, 0, 2 * math.pi); c.set_source_rgba(*q, a); c.fill_preserve(); c.set_source_rgba(*INK, .75 * a); c.set_line_width(.032); c.stroke()
    c.restore()
def cracks6(c, x, y, R0, k, seed=1, n=8, flat=1.0, w=7.0, a=.95):
    """White cracks that run out from one point. flat: 1 from above or below, .3 lying in front of us."""
    if k <= 0: return
    R = random.Random(seed)
    for i in range(n):
        an = 2 * math.pi * (i + R.uniform(-.3, .3)) / n; L_ = R0 * R.uniform(.5, 1.0); P_ = [(x, y)]; m = 7
        for j in range(1, m + 1): q = L_ * j / m; b = an + R.uniform(-.13, .13) + .10 * math.sin(j * 1.7 + i); P_.append((x + math.cos(b) * q, y + math.sin(b) * q * flat))
        e = clamp(k * 1.15 - .10 * (i % 3)) * m; j = int(e); Q_ = P_[:j + 1] + ([(lerp(P_[j][0], P_[j + 1][0], e - j), lerp(P_[j][1], P_[j + 1][1], e - j))] if j < m else [])
        if len(Q_) > 1: line(c, Q_, w * 2.6, (1, 1, 1), .22 * a); line(c, Q_, w * (1 - .4 * R.random()), (1, 1, 1), a); [line(c, [Q_[z], (Q_[z][0] + math.cos(an + q_) * L_ * .12, Q_[z][1] + math.sin(an + q_) * L_ * .12 * flat)], w * .5, (1, 1, 1), a * .8) for z in range(2, len(Q_), 3) for q_ in [R.choice((-1, 1)) * R.uniform(.4, .8)]]
def bprint6(c, x, y, s, rot=0.0, side=1, a=1.0, tod='day6', glow_=0.0, gold=0.0):
    """A bare footprint in snow, from above; toes up at rot 0. glow_: it lights up, when he remembers it."""
    P = OC[tod]; dk = mix(rgb(P['snow'][2]), rgb(P['tint']), .30); lt = mix(rgb(P['snow'][0]), (1, 1, 1), .5)
    if glow_ > .01: glow(c, x, y, s * 1.5, SUN if gold else rgb('CFE4FF'), .75 * glow_)
    def shp(dx, dy, col, al):
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * side, s); c.translate(dx, dy); c.new_path(); c.move_to(-.04, .50); c.curve_to(-.21, .50, -.21, .24, -.14, .06); c.curve_to(-.10, -.06, -.23, -.14, -.21, -.27); c.curve_to(-.18, -.43, .17, -.43, .21, -.24); c.curve_to(.24, -.06, .11, .02, .14, .22); c.curve_to(.16, .42, .09, .50, -.04, .50); c.close_path(); [(c.new_sub_path(), c.arc(a_, b_, r_, 0, 2 * math.pi)) for a_, b_, r_ in ((-.165, -.500, .082), (-.035, -.548, .062), (.067, -.528, .056), (.152, -.480, .050), (.218, -.405, .044))]; fillc(c, col, al); c.restore()
    shp(.04, .05, lt, .85 * a); shp(0, 0, mix(dk, SUN_L if gold else (1, 1, 1), .75 * glow_), .92 * a); shp(-.022, -.030, mix(mix(dk, INK, .30), SUN if gold else (1, 1, 1), .8 * glow_), .55 * a)
def trail6(c, P_, n=40, s0=14, s1=90, upto=1.0, a=1.0, tod='day6', persp=True, skip=0, glow_=None, y0=430, y1=1080, gap=.34, gold=0.0):
    """A line of bare footprints along the points P_ (from the first one to the last). Their size goes with how near they are: s0 at y0, s1 at y1."""
    D = [0]; [D.append(D[-1] + math.dist(p, q)) for p, q in zip(P_, P_[1:])]; pos = 0.0; i = 0; out = []
    def pt(d):
        for j in range(1, len(P_)):
            if d <= D[j]: v = (d - D[j - 1]) / max(1e-6, D[j] - D[j - 1]); p, q = P_[j - 1], P_[j]; return lerp(p[0], q[0], v), lerp(p[1], q[1], v), math.atan2(q[1] - p[1], q[0] - p[0])
        return (*P_[-1], math.atan2(P_[-1][1] - P_[-2][1], P_[-1][0] - P_[-2][0]))
    while pos < D[-1] * upto and i < 200:
        x, y, an = pt(pos); s = lerp(s0, s1, clamp((y - y0) / (y1 - y0))) if persp else s1; side = 1 if i % 2 else -1; dx, dy = -math.sin(an) * s * gap * side, math.cos(an) * s * gap * side
        if i >= skip: out.append((x + dx, y + dy * (.45 if persp else 1), s, an + math.pi / 2, side, pos / D[-1]))
        pos += s * (.82 if not persp else .74); i += 1
    for x, y, s, r_, sd, v in out:
        c.save()
        if persp: c.translate(x, y); c.scale(1, .52); c.translate(-x, -y)
        bprint6(c, x, y, s, r_, sd, a, tod, glow_(v) if glow_ else 0, gold); c.restore()
    return out
def tag6(c, x, y, s, words, k=1.0, col=PAPER, ink=INK, bg=None, rot=0.0, size=46):
    """A label that pops in."""
    if k <= .02: return
    w = tw(words, size) + 56; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k * s, k * s); rr(c, -w / 2, -size * .78, w, size * 1.56, size * .5); fill_stroke(c, bg or ink, 7, PAPER if not bg else ink); text(c, words, 0, size * .34, size, col); c.restore()
def top6(c, t, tod='day6', cover=0.0, dx=0.0, dy=0.0, seed=2, ring=None):
    """The ice from straight above. cover: 1 only snow; ring: (x, y, r) a round patch of fresh snow."""
    P = OC[tod]
    def draw(q):
        R = random.Random(seed); g = [mix(rgb(a), rgb(b), clamp(cover)) for a, b in zip(P['ice'], P['snow'])]; r = cairo.RadialGradient(1300, 700, 100, 1300, 700, 1700); r.add_color_stop_rgb(0, *mix(g[1], g[0], .35)); r.add_color_stop_rgb(1, *mix(g[1], g[2], .75)); q.set_source(r); q.paint()
        for i in range(46): soft(q, R.uniform(0, 2600), R.uniform(0, 1500), R.uniform(120, 460), R.uniform(60, 200), rgb(P['ice'][0]), R.uniform(.05, .20) * (1 - cover * .6), R.uniform(0, 3))
        for i in range(int(17 * (1 - cover))): x, y, an = R.uniform(0, 2600), R.uniform(0, 1500), R.uniform(0, 6.3); cracks6(q, x, y, R.uniform(200, 640), 1, i, R.choice((2, 3, 4)), 1, 3.5, .30)
        for i in range(120): q.new_path(); q.arc(R.uniform(0, 2600), R.uniform(0, 1500), R.uniform(3, 15), 0, 2 * math.pi); q.set_source_rgba(1, 1, 1, .22 * (1 - .7 * cover)); q.set_line_width(2.4); q.stroke()
        for i in range(int(26 + 60 * cover)): x, y, L_ = R.uniform(-100, 2600), R.uniform(0, 1500), R.uniform(120, 420); q.new_path(); q.move_to(x, y); q.curve_to(x + L_ * .3, y - 26, x + L_ * .7, y - 22, x + L_, y); q.curve_to(x + L_ * .7, y - 8, x + L_ * .3, y - 8, x, y); q.close_path(); fillc(q, mix(rgb(P['snow'][0]), (1, 1, 1), .4), .22 if P['k'] < .9 else .5)
    s = once(('top6', tod, round(cover, 2), seed), 2600, 1500, draw, False); c.set_source_surface(s, -340 - dx, -210 - dy); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    if ring:
        x, y, r = ring; R = random.Random(8); s0, s1 = mix(rgb(P['snow'][0]), (1, 1, 1), .45), rgb(P['snow'][1])
        for j, (k, a) in enumerate(((1.12, .30), (1.05, .55), (1.0, 1))): c.new_path(); [c.line_to(x + math.cos(2 * math.pi * i / 60) * r * k * (1 + .025 * math.sin(i * 1.7 + j) + .02 * math.sin(i * .9)), y + math.sin(2 * math.pi * i / 60) * r * k * (1 + .025 * math.sin(i * 1.7 + j) + .02 * math.sin(i * .9))) for i in range(60)]; c.close_path(); fillc(c, s0, a)
        soft(c, x - r * .2, y - r * .25, r * .8, r * .7, (1, 1, 1), .6); [(c.new_path(), c.arc(x, y, r * q, a, a + R.uniform(.5, 1.5)), c.set_source_rgba(*s1, .55), c.set_line_width(R.uniform(4, 10)), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for q, a in [(R.uniform(.25, .95), R.uniform(0, 6.3)) for _ in range(22)]]
