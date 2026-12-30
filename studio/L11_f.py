"""Long 11, shots of the morning: birds draw the hill before the sun does; the rescue team has just fallen asleep; what colour it is; the form; the note; the fourth light; and a few seconds with closed eyes."""
from L11_e import *
import cv2
ODAWN = dict(tod='dawn', ivy=0.0)
# ================ one hears it first ================
_edge = {}
def edges11(key, draw):
    """The lines of a picture, as a sound would show them (made once)."""
    if key not in _edge:
        s, c = surface(); draw(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, -1, 4)[:, :W, :3]; g = cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), (0, 0), 1.6); e = cv2.dilate(cv2.Canny(g, 26, 70), np.ones((3, 3), np.uint8)).astype(np.float32); _edge[key] = np.clip(e * .9 + cv2.GaussianBlur(e, (0, 0), 9) * 1.5, 0, 255).astype(np.float32) / 255
    return _edge[key]
def soundpic11(c, key, draw, calls, t, col=GOLDS, reach=900, base=0.0, v=1500):
    """Black, and every call draws a part of the picture. calls: [(time, x, y)] in screen pixels."""
    E = edges11(key, draw); h2, w2 = H // 4, W // 4; ys, xs = np.mgrid[0:h2, 0:w2].astype(np.float32) * 4; M = np.full((h2, w2), base, np.float32)
    for a, x, y in calls:
        u = t - a
        if u < 0: continue
        d = np.hypot(xs - x, ys - y); r = u * v; M += np.clip((r - d) / 90, 0, 1) * np.exp(-d / reach * 1.4) * np.exp(-np.maximum(0, r - d) / 2300) * 1.25 + 1.1 * np.exp(-((r - d) / 40) ** 2) * np.exp(-d / reach * 1.4)
    m = np.clip(cv2.resize(M, (W, H), interpolation=cv2.INTER_LINEAR) * E, 0, 1)[:, :, None]; A = np.zeros((H, W, 4), np.uint8); A[:, :, :3] = np.clip(m * (np.array(col[::-1], np.float32) * 255 * .86 + 36), 0, 255); A[:, :, 0] = np.maximum(A[:, :, 0], 14); A[:, :, 1:3] = np.maximum(A[:, :, 1:3], 6); s = cairo.ImageSurface.create_for_data(A, cairo.FORMAT_RGB24, W, H); c.set_source_surface(s, 0, 0); c.paint()
def bird11(c, x, y, s, t, col='F28A4C', face=1, sing=0.0):
    with At(c, x, y - .10 * s * sing, s, -.10 * sing, face): sv(c, 'M-1.05 .18 L-.40 -.02 L-.36 .22 Z'); fill_stroke(c, mix(rgb(col), INK, .35), .10); sv(c, 'M-.52 .10 C-.50 -.40 -.10 -.52 .10 -.60 C.30 -.86 .74 -.80 .78 -.44 C.80 -.10 .50 .50 .02 .50 C-.30 .50 -.50 .36 -.52 .10 Z'); fill_stroke(c, rgb(col), .10); sv(c, 'M-.36 .06 C-.20 -.22 .16 -.20 .22 .06 C.12 .30 -.18 .32 -.36 .06 Z'); fill_stroke(c, mix(rgb(col), INK, .22), .08); o = .16 * sing; poly(c, [(.74, -.54), (1.08, -.50 - o), (.76, -.42)]); fill_stroke(c, SUN, .07); poly(c, [(.74, -.46), (1.02, -.42 + o), (.72, -.36)]); fill_stroke(c, SUN, .07); disc(c, .50, -.56, .07); fillc(c, INK); [line(c, [(k, .48), (k, .74)], .07, INK) for k in (-.10, .12)]
LCAM = (1600, 742, 1.12)      # what one hears first: the hole, seen from the path
BIRDS = ((1105, 588, 34, 'F28A4C', 1), (1400, 560, 30, '5AA8E8', 1), (1905, 606, 32, 'E8D04A', -1), (760, 610, 34, 'E8485A', 1), (2110, 690, 30, '8AC85A', -1))
def outm11(c, t, cam, front=None, sing=None):
    """Outside, in the morning. sing(i): how wide bird number i opens its beak."""
    def fr(c):
        [bird11(c, x, y, s, t, col, f, sing(i) if sing else 0) for i, (x, y, s, col, f) in enumerate(BIRDS)]
        if front: front(c)
    out11(c, t, cam=cam, front=fr, **ODAWN)
def m_loud(c, t, u, d):
    """Black. A bird, and there is a branch. Another one, and there is a hill."""
    calls = [(a, *at11(LCAM, *BIRDS[i][:2])) for a, i in CHIRPS]; q = A('m1', 7) - .05; k = ease((t - q) / 1.9); sg = lambda i: max([0] + [math.exp(-((t - a) * 9)) for a, j in CHIRPS if j == i and t >= a]); w = ease((t - S1('m1') - .20) / 1.5); pic = lambda c, tt=0.0, w=0.0: outm11(c, tt, LCAM, lambda c: pairout11(c, tt, w), None)
    if k < .995: soundpic11(c, 'loud', lambda c: outm11(c, 0.0, LCAM), [q_ for q_ in calls if q_[0] <= t], t, base=.10 * k)
    if k > .01: c.push_group(); outm11(c, t, LCAM, lambda c: pairout11(c, t, w), sg); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(k)
def pairout11(c, t, w):
    """She comes out of the hole, and he behind her."""
    if w < .02: return
    c.save(); c.new_path(); c.rectangle(900, 300, 1400, 668); c.rectangle(900, 960, 900, 400); c.clip(); yl, yh = lerp(958, 1030, w), lerp(956, 1012, max(0, w * 1.15 - .15)); xl, xh = lerp(1660, 1500, w), lerp(1690, 1680, w); wk = 1.0 if w < .98 else 0
    (hwalk11(c, xh, yh, 262, t, 1.0, .9 * wk, -1, mood='happy', look=(-.3, 0)) if wk else him11(c, xh, yh, 262, 1.0, t, -1, None, mood='happy', look=(-.3, 0))) if w > .25 else None; (lwalk11(c, xl, yl, 272, t, .9, -1, mood='happy', **UP5) if wk else lucy11(c, xl, yl, 272, t, facing=-1, stick=-.3, mood='happy', look=(-.3, -.3), **UP5)); c.restore()
# ================ the rescue team ================
SLX = ((330, 0), (560, 1), (800, 2), (1010, 3))
def camp11(c, t, who=(0, 1, 2, 3), earlx=None):
    """Five nights in folding chairs."""
    rr(c, 96, 1016, 170, 92, 12); fill_stroke(c, rgb('E8743E'), 9); text(c, 'RESCUE', 181, 1078, 36, PAPER); [sleeper11(c, SLX[i][0], 1100, 330, SLX[i][1], t) for i in who]
    if earlx: sleeper11(c, earlx, 1106, 350, 1, t, earl=True)
def m_guy(c, t, u, d): k = ease(u / d); outm11(c, t, (lerp(880, 900, k), 868, lerp(1.62, 1.72, k)), lambda c: (sleeper11(c, 760, 1108, 400, 1, t, earl=True), rr(c, 560, 1040, 76, 76, 10), fill_stroke(c, rgb('FFF6E9'), 8), text(c, 'GAS', 598, 1090, 34, rgb('3FA66E')), lantern(c, 930, 1106, 62, .5)))
def m_team(c, t, u, d):
    k = ease(u / d); q = A('m2', 12) - .1; outm11(c, t, (lerp(400, 860, k), 890, 1.52), lambda c: camp11(c, t, earlx=1270)); v = t - A('m2', 14) + .1
    if v > 0:      # five nights, one mark each
        kp = popt(v + 1, 1, .2, 1.6); c.save(); c.translate(960, 124); c.scale(kp * .84, kp * .84); c.translate(-1589, -250); rr(c, 1399, 158, 380, 184, 40); fill_stroke(c, INK, 0); rr(c, 1399, 158, 380, 184, 40); c.set_source_rgb(*PAPER); c.set_line_width(8); c.stroke()
        for i in range(5): w = ease((v - .13 * i) / .12); (line(c, [(1500 + 62 * i, 190), (1500 + 62 * i - 8, 190 + 120 * w)], 24, INK), line(c, [(1500 + 62 * i, 190), (1500 + 62 * i - 8, 190 + 120 * w)], 12, PAPER)) if w > .02 and i < 4 else ((line(c, [(1462, 292), (lerp(1462, 1716, w), lerp(292, 208, w))], 24, INK), line(c, [(1462, 292), (lerp(1462, 1716, w), lerp(292, 208, w))], 12, SUN)) if w > .02 else None)
        c.restore()
def m_ago(c, t, u, d):
    k = ease(u / d); wash_ = None; outm11(c, t, (690, 850, lerp(1.50, 1.58, k)), lambda c: (him11(c, 470, 1030, 340, 1.0, t, 1, None, mood='happy' if u > 1.3 else 'calm', look=(.4, .7)), lucy11(c, 910, 1032, 352, t, mood='happy', look=(-.3, .4), stick=None, facing=-1, tilt=.06, **UP5), sleeper11(c, 330, 1130, 330, 0, t), sleeper11(c, 690, 1140, 350, 1, t, earl=True), sleeper11(c, 1070, 1130, 330, 3, t)))
# ================ what colour is it ================
def sky11(c, t, sx=1420, sy=430, r=250, k=1.0, melt=0.0, pat=0.0):
    """The sun over the hills. pat: a piece of butter on it."""
    vgrad(c, [(0, '3A4A9E'), (.35, 'B070B4'), (.62, 'F08C8E'), (.82, 'FFBE7E'), (1, 'FFEBAA')], 0, 960); glow(c, sx, sy, r * 4.6, SUN, .75 * k); [(poly(c, [(sx + math.cos(a) * r * 1.2, sy + math.sin(a) * r * 1.2), (sx + math.cos(a - .05) * 1900, sy + math.sin(a - .05) * 1900), (sx + math.cos(a + .05) * 1900, sy + math.sin(a + .05) * 1900)]), c.set_source_rgba(1, .93, .66, .16), c.fill()) for a in (i * math.pi / 10 + t * .05 for i in range(20))]; disc(c, sx, sy, r); fill_stroke(c, rgb('FFD64A'), 13); disc(c, sx - r * .14, sy - r * .14, r * .74); fillc(c, 'FFE88E', .8)
    if pat > .02:
        with At(c, sx, sy - r * .62, r / 215 * min(1.12, pat)):
            sv(c, f'M-170 20 C-150 -40 150 -46 172 16 C182 {60 + 60 * melt} 150 {84 + 110 * melt} 118 {54 + 40 * melt} C96 {30 + 30 * melt} 70 {60 + 40 * melt} 60 {96 + 130 * melt} C48 {150 + 130 * melt} 6 {146 + 120 * melt} 2 {88 + 70 * melt} C-4 {50 + 40 * melt} -40 {50 + 40 * melt} -52 {80 + 60 * melt} C-70 {130 + 60 * melt} -112 {110 + 60 * melt} -114 {60 + 40 * melt} C-150 {80 + 50 * melt} -184 60 -170 20 Z'); fill_stroke(c, rgb('FFF0A0'), 11); poly(c, [(-104, -46), (40, -84), (112, -30), (-36, 14)]); fill_stroke(c, rgb('FFF6C4'), 11); poly(c, [(-104, -46), (-36, 14), (-36, 66), (-104, 4)]); fill_stroke(c, rgb('F2C23E'), 11); poly(c, [(-36, 14), (112, -30), (112, 20), (-36, 66)]); fill_stroke(c, rgb('FFD85A'), 11)
    for i, (base, amp, col) in enumerate(((800, 60, 'B07AA8'), (880, 46, '7A5E9E'))): c.new_path(); c.move_to(-20, H + 20); [c.line_to(x, base - amp * (.6 * math.sin(x / 330 + i * 2) + .4 * math.sin(x / 140 + i))) for x in range(-20, W + 40, 20)]; c.line_to(W + 20, H + 20); c.close_path(); fillc(c, col)
    for i in range(30): x = i * 68 + 20 * math.sin(i * 2.3); fpine(c, x, 960, 120 + 50 * math.sin(i * 1.9) ** 2, mix(rgb('3A6A64'), rgb('7A5E9E'), .25), i)
    c.rectangle(-10, 952, W + 20, 200); fillc(c, '6AA86A')
def m_color(c, t, u, d): sky11(c, t, 1500, 380, 210); hb11(c, 560, 540, 190, t, 1.0, .8, mood='happy', look=(.8, 0)); lb11(c, 1110, 530, 192, t, goggles=0, mood='calm', talk=talk('l43', t), look=(.5, -.5), tilt=-.07); glow(c, 1300, 300, 700, SUN_L, .20)
def m_yellow(c, t, u, d):
    """Exactly like butter."""
    q = A('l44', 1) - .12; p = popt(t, q, .26, 1.6); sky11(c, t, 960, 400, 330, pat=p, melt=ease((t - q - .5) / 2.0)); hb11(c, 560, 700, 150, t, 1.0, .5, mood='happy', look=(.7, -.3), talk=0, tilt=.04 * math.sin(t * 3)); lb11(c, 1360, 706, 150, t, goggles=0, mood='happy', talk=talk('l44', t), look=(-.6, -.4), tilt=.05 * math.sin(t * 2.6)); label11(c, 'YELLOW', 330, 280, 92, popt(t, S0('m3') - .04, .18, 2.0) * (1 - ease((t - q - .3) / .2)), INK, SUN, -.05, rim=False)
# ================ the form ================
def medic11(c, x, y, r, t, mood='tired', look=(0, 0), talk=0.0, blink=0.0, hands=None, bends=(1, -1), tilt=0.0, arms=(0, 1)):
    """One of the rescue team, awake again."""
    a = [(x + s_ * r * .82, y + r * 1.74) for s_ in (-1, 1)]; hands = hands or ((-1.1, 3.2), (1.1, 3.2)); c.new_path(); c.move_to(x - r * 1.30, y + r * 9); c.curve_to(x - r * 1.34, y + r * 1.9, x - r * 1.10, y + r * 1.14, x, y + r * 1.02); c.curve_to(x + r * 1.10, y + r * 1.14, x + r * 1.34, y + r * 1.9, x + r * 1.30, y + r * 9); c.close_path(); fill_stroke(c, rgb('E8743E'), r * .115); [(c.rectangle(x + s_ * r * .70 - r * .10, y + r * 1.5, r * .20, r * 8), fillc(c, 'FFF6E9')) for s_ in (-1, 1)]; rr(c, x - r * .60, y + r * .88, r * 1.2, r * .36, r * .18); fill_stroke(c, rgb('B8542E'), r * .10)
    with At(c, x, y, r, tilt): lw = .11; sk = 'C98A62'; ears10(c, sk, .17); disc(c, 0, 0, 1); fs(c, sk, lw); face10(c, mood, look, talk, blink, '3A2A2E', lw); [(c.new_path(), c.arc(s_ * .37, .22, .17, math.pi * .2, math.pi * .8), c.set_source_rgba(*rgb('7A4A5A'), .7), c.set_line_width(.05), c.stroke()) for s_ in (-1, 1)]; sv(c, 'M-1.10 -.26 C-1.18 -.96 -.70 -1.40 0 -1.40 C.70 -1.40 1.18 -.96 1.10 -.26 C.60 -.50 -.60 -.50 -1.10 -.26 Z'); fs(c, 'FFFFFF', lw); rr(c, -.22, -1.04, .44, .36, .1); fs(c, '4A5276', lw * .8); disc(c, 0, -.86, .13); fs(c, 'FFF3B8', lw * .6)
    [arm10(c, a[i], (x + hands[i][0] * r, y + hands[i][1] * r), r, bends[i], 'E8743E', 'C98A62', .42) for i in arms]
def formpaper11(c, x, y, k, t, head='', rot=-.02, ask=0.0):
    """The form. There is a line on it for the head."""
    with At(c, x, y, k, rot):
        rr(c, -430, -430, 860, 900, 34); fill_stroke(c, rgb('B8804E'), 16); rr(c, -380, -350, 760, 780, 10); fill_stroke(c, rgb('FFFDF4'), 10); rr(c, -130, -462, 260, 84, 20); fill_stroke(c, rgb('A8B0CC'), 14); text(c, 'PATIENT', -340, -262, 66, INK, align='l'); line(c, [(-340, -236), (340, -236)], 7, INK)
        for i, (w, v) in enumerate((('ARMS', 'OK'), ('LEGS', 'OK'), ('HEAD', head))):
            yy = -130 + 160 * i; text(c, w, -340, yy, 72, INK, align='l'); line(c, [(-90, yy + 12), (340, yy + 12)], 6, rgb('B8B4C8')); (text(c, v, -70, yy - 4, 84, rgb('2F6FE0'), align='l') if v else None)
            if i < 2: tick11(c, 300, yy - 28, 34, 1)
        if ask > .02: rr(c, -110, 102, 470, 110, 16); c.set_source_rgba(*EMBER, ask); c.set_line_width(12); c.stroke()
def pen11(c, x, y, s, rot=.6):
    with At(c, x, y, s, rot): rr(c, -.10, -1.6, .20, 1.36, .06); fill_stroke(c, rgb('3E7CC8'), .055); poly(c, [(-.10, -.26), (.10, -.26), (0, 0)]); fill_stroke(c, rgb('FFE9C6'), .05)
def m_form(c, t, u, d):
    q = A('m5', 8) - .15; sky11(c, t, 1700, 260, 150); medic11(c, 1480, 420, 185, t, mood='flat' if t < q else 'worry', look=(-.8, .5), blink=1.0 if (t * .55) % 1 < .16 else 0, hands=((-1.1, 3.2), (1.1, 3.2)), arms=(1,)); k = ease(u / .4); formpaper11(c, 700, lerp(1400, 540, k), .98, t, '', -.03, ask=(.5 + .5 * math.sin(t * 9)) if t > q else 0); p = (700 + (60 if t < q else 20) + 14 * math.sin(t * 5), lerp(1300, 700, k) + 10 * math.cos(t * 4)); pen11(c, p[0], p[1], 210, .62)
    arm10(c, (1480 - 185 * .82, 420 + 185 * 1.74), (p[0] + 120, p[1] - 168), 185, 1, 'E8743E', 'C98A62', .42)
def m_moon(c, t, u, d):
    a, b = A('l45', 3) - .08, A('l45', 6) - .08; sky11(c, t, 960, 250, 170); medic11(c, 400, 480, 172, t, mood='shock' if S1('l45') - 3.3 < t < b else 'flat' if t < b else 'worry', look=(.9, 0) if t < b else (.2, .8), hands=((-1.1, 3.2), (.85, 2.2)), bends=(1, -1)); hb11(c, 1000, 520, 178, t, 1.0, .5, mood='calm' if t < a else 'happy', look=(-.6, 0) if t < a else (0, 0), tilt=.06 * math.sin(t * 3) * (t > a)); k = ease((t - a) / .3); lb11(c, 1520, 500, 180, t, goggles=0, mood='happy', talk=talk('l45', t), look=(-.7, 0), tilt=-.05, hands=((lerp(-1.1, -1.95, k), lerp(3.2, 1.75, k)), (1.1, 3.2)), bends=(1, -1)); formpaper11(c, 560, 900, .36, t, 'MOON' if t > A('l45', 8) else '', -.10)
# ================ the note ================
def m_sub(c, t, u, d):
    """Tell somebody when you'll be back."""
    q = A('m6', 8) - .55; k = popt(t, q, .22, 2.0); cam = (lerp(1130, 1150, u / d), 800, 1.62); outm11(c, t, cam, lambda c: (him11(c, 860, 1052, 350, 1.0, t, 1, None, mood='happy', look=(.6, -.3), hands=((-.16, .17), (.30, -.18) if t > q - .35 else (.17, .13))), lucy11(c, 1390, 1056, 360, t, mood='happy', look=(-.4, 0), facing=-1, stick=-.25, **UP5)))
    if k > .03:
        X, Y = at11(cam, 1104, 872)
        with At(c, X, Y, k, .05): rr(c, -190, -112, 380, 224, 12); fill_stroke(c, rgb('FFF6C4'), 11); text(c, 'BACK', 0, -14, 88, INK); text(c, 'SUNDAY', 0, 76, 80, EMBER); disc(c, 0, -96, 17); fill_stroke(c, rgb('E8485A'), 8)
# ================ where he got it ================
def daymoon11(c, x, y, r, t, wink=0.0, a=.62):
    c.push_group(); disc(c, x, y, r); fillc(c, 'EEF1FF'); [(disc(c, x + dx * r, y + dy * r, q * r), fillc(c, CRATER, .7)) for dx, dy, q in ((-.55, -.42, .18), (.58, -.30, .14), (-.62, .40, .15), (.52, .52, .17), (.05, -.72, .12), (.0, .80, .10))]; [line(c, [(x + s_ * r * .34 - r * .13, y), (x + s_ * r * .34 + r * .13, y)], r * .07, rgb('6A74A8')) if s_ > 0 and wink > .5 else (oval(c, x + s_ * r * .34, y - r * .02, r * .085, r * .12), fillc(c, '6A74A8')) for s_ in (-1, 1)]; c.new_path(); c.arc(x, y + r * .20, r * .20, math.pi * .2, math.pi * .8); c.set_source_rgb(*rgb('6A74A8')); c.set_line_width(r * .07); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def m_where(c, t, u, d):
    """She taps on it. He has never asked. Up there somebody knows."""
    q = S0('m7'); up = ease((t - A('m7', 3) + .1) / .5); w = A('m7', 5) + .75; sky11(c, t, 230, 520, 150, .7); daymoon11(c, 1560, 210, 105, t, 1 if w < t < w + .22 else 0, a=.35 + .40 * up); tap = abs(math.sin((t - S0('l46')) * 7)) if S0('l46') < t < S0('l46') + .9 else 0
    k = 1 - ease((t - S1('l46') - .2) / .3); hb11(c, 760, 560, 200, t, 1.0, .6, mood='calm' if t < q else 'sad' if t < A('m7', 3) else 'calm', look=(.6, 0) if t < q else (0, .2) if t < A('m7', 3) else (.7, -1.0)); lb11(c, 1290, 560, 196, t, goggles=0, mood='calm', talk=talk('l46', t), look=(-.6, 0) if up < .5 else (-.2, -.5), tilt=-.06, hands=((lerp(-1.1, -2.0, k), lerp(3.2, -.30 - .10 * tap, k)), (1.1, 3.2)), bends=(1, -1), glove=False)
# ================ the fourth light ================
def m_three(c, t, u, d):
    """The three he brought, and where they went."""
    c.set_source_rgb(*DARKB); c.paint(); on = [popt(t, a - .06, .24, 1.7) for a in (A('m8', 3), A('m8', 4), A('m8', 5))]; off = (A('m8', 10) + .02, A('m8', 13), A('m8', 15) - .02)
    for i in range(3):
        f = 1 - ease((t - off[i]) / .22); x = 400 + 560 * i; k = on[i]
        if k < .03: continue
        with Cam(c, k, x, 480):
            if f > .02: glow(c, x, 480, 470, (SUN_L, SUN, rgb('C9D6FF'))[i], .60 * f)
            disc(c, x, 480, 196); fillc(c, mix(rgb('1A1838'), (rgb('4A3E5A'), rgb('5A3E3A'), rgb('3A4476'))[i], f)); disc(c, x, 480, 196); c.set_source_rgb(*mix(rgb('3A3A62'), PAPER, f)); c.set_line_width(11); c.stroke()
            (torch11(c, x - 40, 500, 108, f, -.42) if i == 0 else lantern(c, x, 498, 250, f) if i == 1 else moonhead11(c, x, 500, 104, f, f, mood='happy' if f > .5 else 'worry')); text(c, str(i + 1), x, 800, 104, mix(rgb('4A4E7A'), SUN, f), stroke=13)
def m_fourth(c, t, u, d):
    """The fourth one was not on any list."""
    q = A('m8', 21) - .15; k = ease((t - q) / .5); c.set_source_rgb(*DARKB); c.paint()
    if k > .01: c.push_group(); sunburst11(c, 960, 520, 'F2A94A', 'FFCB6A', 20, t); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(k)
    glow(c, 960, 500, 1000, SUN_L, .25 + .55 * k); lit11(c, (300, 0, 1620, 1080), lambda c: lb11(c, 960, 480, 220, t, goggles=0, mood='happy', look=(0, -.1), tilt=.05 * math.sin(t * 2), lamp=0, clean=1), lerp(.80, 0, k), None, 0, DARKB); label11(c, '4', 330, 250, 120, popt(t, A('m8', 17) - .1, .2, 1.8), INK, SUN, -.05, rim=False); w = popt(t, A('m8', 23) - .1, .22, 1.7)
    if w > .03:
        with At(c, 1560, 330, w, .04): rr(c, -250, -160, 500, 320, 26); fill_stroke(c, PAPER, 13); text(c, 'LUCY', 0, -58, 112, INK); dots11(c, 'lucy', 0, 0, 15, INK); text(c, '= LIGHT', 0, 118, 92, EMBER)
    fact_tag(c, t, A('m8', 25), S0('m8') + 99, 'Latin: lux', y=905)
# ================ and if yours goes out ================
def m_close(c, t, u, d):
    """A bed, a small lamp, and then the lids come down. They are ours."""
    q = A('m9', 5) + .1; e = A('m9', 6) - .10; lampon = 1 - ease((t - q) / .10); vgrad(c, [(0, '0C1440'), (1, '22316E')], 0, H); c.set_source_rgba(*DARKB, .80 * (1 - lampon)); c.paint(); R = random.Random(4); [(disc(c, R.uniform(0, W), R.uniform(0, 600), R.uniform(1.2, 3)), fillc(c, (1, 1, 1), R.uniform(.2, .8))) for _ in range(90)]; glow(c, 1450, 520, 800, SUN, .60 * lampon); lantern(c, 1450, 760, 330, lampon); (hb11(c, 760, 520, 215, t, 1.0, .3, mood='calm', look=(.5, 0) if t < q else (.2, 0), blink=0) if lampon > .5 else (dhim11(c, t, 760, 520, 215, .62, 0, .34, mood='wide' if t < e else 'calm', look=(.6, 0) if t < e else (0, 0), blink=1.0 if t > e + .30 else 0)))
    v = ease((t - e - .35) / 1.15)
    if v > .005:
        for s_ in (-1, 1): y = 540 + s_ * lerp(760, -4, v); b = lerp(240, 0, v); c.new_path(); c.move_to(-40, 540 + s_ * 900); c.line_to(-40, y - s_ * 0); c.curve_to(500, y + s_ * b * .0 - s_ * 0 + s_ * b, 1420, y + s_ * b, W + 40, y); c.line_to(W + 40, 540 + s_ * 900); c.close_path(); c.set_source_rgb(.016, .013, .038); c.fill()
def m_black(c, t, u, d):
    """Only sounds. Whoever peeks sees where they are."""
    c.set_source_rgb(.016, .013, .038); c.paint(); a_ = .62
    for a in KNOCKS[-3:]:
        for j in (0, .10): v = t - a - j; (disc(c, 330, 470, 30 + 620 * v), c.set_source_rgba(*BLUE, a_ * .8 * math.exp(-v * 3.6)), c.set_line_width(9 * math.exp(-v * 2)), c.stroke()) if 0 < v < 1.2 else None
    for i, a in enumerate(TICKS[-2:]):
        for j in (0, .08): v = t - a - j; x = 1640 - 170 * i; (oval(c, x, 830, 20 + 420 * v, 6 + 120 * v), c.set_source_rgba(.9, .94, 1, a_ * .9 * (1 - v / .6)), c.set_line_width(7), c.stroke()) if 0 < v < .6 else None
    [tk11(c, 1360, 480, t - a, -1, 1.3, tuple(q * .8 for q in PINK), word=False) for a in CLICKS[-2:]]; v = t - BONKS[2]
    if 0 < v < .7: [line(c, [(960 + math.cos(w) * (60 + 260 * v), 400 + math.sin(w) * (60 + 260 * v)), (960 + math.cos(w) * (110 + 420 * v), 400 + math.sin(w) * (110 + 420 * v))], 10, SUN, .8 * (1 - v / .7)) for w in (i * math.pi / 5 for i in range(10))]
def m_shine(c, t, u, d):
    """Shining."""
    q = S0('m10') - .10; k = ease((t - q) / .16); c.set_source_rgb(*DARKB); c.paint()
    if t < q: dhim11(c, t, 700, 560, 196, .55, 0, .36, mood='calm', look=(.6, 0), blink=1.0 if u < .5 else 0); dher11(c, t, 1270, 560, 194, goggles=0.0, mood='happy', talk=talk('l48', t), look=(-.6, 0), tilt=-.06, dark=.34); return
    v = t - q; sunburst11(c, 700, 560, 'FFB93E', 'FFD968', 20, t * 1.4); glow(c, 700, 540, 1100, SUN_L, .85); z = 1 + .05 * math.exp(-v * 4)
    with Cam(c, z, 960, 560): lb11(c, 1270, 570, 194, t, goggles=0, mood='happy', look=(-.5, 0), tilt=-.06 + .02 * math.sin(t * 3), clean=.6); hb11(c, 700, 560, 200, t, 1.0, 1.2, mood='happy' if v > .5 else 'laugh', look=(0, 0), tilt=.04 * math.sin(t * 3), hands=((-1.62, .36), (1.0, 3.2)), bends=(-1, -1)); helmet_him11(c, 700, 560, 200, .04 * math.sin(t * 3))
    wash(c, (1, 1, 1), .7 * (1 - ease(v / .25))) if v < .25 else None; fade_out(c, u, d, .30, (1, .93, .72)) if False else None
SHOTS_F = [(CS[6], m_loud), (s_('m2') - .14, m_guy), (A('m2', 7) - .12, m_team), (A('m2', 19) - .14, m_ago), (s_('l43') - .16, m_color), (s_('m3') - .10, m_yellow), (s_('m5') - .14, m_form), (s_('l45') - .14, m_moon), (s_('m6') - .14, m_sub), (s_('l46') - .16, m_where),
           (s_('m8') - .14, m_three), (A('m8', 16) - .16, m_fourth), (s_('m9') - .14, m_close), (S1('m9') + .40, m_black), (s_('l48') - .12, m_shine)]
NOHUD = ('m_close', 'm_black', 'm_shine', 'm_fourth', 'm_three')
