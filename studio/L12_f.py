"""Long 12, shots of the morning: the plane, his own bubble, Ida, number thirty-seven, the last letter."""
from L12_set import *
from L12_a import writing12
from L12_b import beach12, LX12
from L12_c import onsheet12
from L12_d import papers12
from pagekit import _hand, hw
FACTS = []; NOHUD = {'m_lights', 'm_drawer', 'm_rub', 'm_last'}
def n8_card(c, t, u, d): card12(c, u, t, 8)
def m_sun(c, t, u, d):
    k = ease(clamp(u / 1.5)); v = (t - A('m1', 6) + .25) / 2.2; far = lambda c: (glow(c, 1130, 560 - 40 * k, 700, SUN, .5 * k), sun3(c, 1130, 560 - 40 * k + 40 * (1 - k), 88, 'FFF6D0', 'FFC24A'), plane12(c, lerp(1980, 1360, v), lerp(210, 290, v), lerp(300, 380, v), t, 0, -1) if v > 0 else None)
    gallery12(c, t, 'dawn12', (1010, 540, lerp(1.04, 1.10, u / d)), 0, 0, lambda c: (him12(c, 1040, 742, 470, t, mood='tired' if u < .9 else 'calm' if v < 0 else 'shock', look=(.6, -.1 if v < 0 else -.6), hands=((-.15, .19), (.15, .19)), blink=1 if u < .5 else 0), [crab12(c, x, 742, 130, t, i, f, (.5, -.2), blink=1 if u < .8 + .1 * i else 0) for i, x, f in ((2, 850, 1), (6, 1220, -1), (8, 1330, -1))]), far=far)
def m_plane(c, t, u, d):
    e = u - .35; ro = .5 * math.sin(e * 9) * min(1, e / .15) if e > 0 else 0; sky12(c, 'dawn12', 760, t, 5, 6); sun3(c, 420, 640, 90, 'FFF6D0', 'FFC24A'); Sea12('dawn12', 760).draw(c, t); isle12(c, 1500, 800, .34, t, 'dawn12', 0, beam=False)
    with light12('morn12'): plane12(c, lerp(380, 1010, ease(u / d)), 420 + 8 * math.sin(t * 2), lerp(760, 980, u / d), t, ro)
def m_right(c, t, u, d):
    a = -2.3 + u * 1.15; x, y = 120 + 880 * math.cos(a), 160 + 470 * math.sin(a); rot = math.atan2(470 * math.cos(a), -880 * math.sin(a))
    beach12(c, t, 'morn12', (lerp(-10, -40, u / d), 175, lerp(.86, .94, u / d)), 'HELP', extra=lambda c: topman12(c, 560, 235, 110, -.2, (1, 1)), top=lambda c: (planetop12(c, x + 130, y + 170, 640, rot, True, .28), planetop12(c, x, y, 640, rot, bank=.5)))
def cgboat12(c, x, y, s, t):
    with At(c, x, y, s): rr(c, -.24, -.52, .42, .34, .03); fs(c, 'F9FBFF', .02); rr(c, -.18, -.46, .30, .14, .02); fs(c, '35406E', .016); line(c, [(-.02, -.52), (-.02, -.72)], .025, inkk()); sv(c, 'M-.56 -.20 L.60 -.25 C.54 -.05 .46 .08 .30 .10 L-.42 .10 C-.52 .06 -.55 -.04 -.56 -.20 Z'); fs(c, 'F9FBFF', .02); poly(c, [(.26, -.232), (.36, -.237), (.24, .098), (.14, .098)]); fl8(c, 'FF6A2E'); poly(c, [(.385, -.238), (.42, -.240), (.30, .098), (.265, .098)]); fl8(c, '2F62C4'); line(c, [(-.55, -.185), (.59, -.235)], .035, inkk()); line(c, [(-.55, -.185), (.59, -.235)], .016, Q('B9C2DA'))
def m_ask(c, t, u, d):
    r = popk(u - .08, .25)
    def front(c, e): guard12(c, 1330, 1010, 640, 1, t, mood='soft', look=(-.8, .1), facing=-1, hands=((-.16, .20), (-.20, .06)), talk=.4 + .4 * math.sin(t * 17) if .2 < u < 1.6 else 0); him12(c, 640, 1010, 560, t, mood='tired' if u < .4 else 'calm', look=(.8, -.2), blink=bl(t, .4))
    sea_side(c, t, 'morn12', (980, 560, 1.08), front=front, y0=735, seed=3, palm=False, far=None, mid=lambda c: cgboat12(c, 1010, 640, 420, t))
    if r > .02: bubble12(c, 960, 210, 720, 170, (1300, 390), r); (text(c, 'ARE YOU OKAY?', 960, 240, 88, INK) if r > .7 else None)
FB1, FB2 = "I'm fine!", ("I", "don't", "need", "any", "help!")
def mybubble12(c, t, x, y, size, k=1.0, wipe=0.0, join=0.0, col=INK):
    """What he always says. wipe: 0..1 his mitten takes words out; join: 0..1 what is left moves together. Returns where the mitten is."""
    sp = tw(' ', size) * 1.1; W2 = [tw(w, size) for w in FB2]; tot = sum(W2) + sp * 4; x0 = x - tot / 2; w1 = tw(FB1, size); y1, y2 = y - size * .28, y + size * .92; at = (x, y)
    parts_ = [('f', x - w1 / 2, w1, y1, 0, .52)]; X = []; xx = x0
    for i, w in enumerate(FB2): X.append(xx); (parts_.append((i, xx, W2[i], y2, .52 if i == 1 else .78, .76 if i == 1 else .98)) if i in (1, 3) else None); xx += W2[i] + sp
    keep = (0, 2, 4); tot2 = sum(W2[i] for i in keep) + sp * 2; xx = x - tot2 / 2; X2 = {}
    for i in keep: X2[i] = xx; xx += W2[i] + sp
    n1 = clamp((t - A('m2', 8)) / (A('m2', 11) - A('m2', 8) + .1)); n2 = clamp((t - A('m2', 11)) / (Z('m2', 13) - A('m2', 11)))
    def word(s, px, py, a=1.0):
        if a < .02: return
        if a > .98: text(c, s, px, py, size, col, align='l'); return
        c.push_group(); text(c, s, px, py, size, col, align='l'); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
    def smear(px, w, py, q): smear12(c, px, px + w, py, q, int(px), 1 - join, size * .92, INKP) if q > .02 and join < .98 else None
    q = clamp((wipe - 0) / .46); word(FB1, x - w1 / 2, y1, (1 if n1 > .02 else 0) * (1 - .90 * q) * (1 - join)); smear(x - w1 / 2, w1, y1, q); at = (lerp(x - w1 / 2, x + w1 / 2, q), y1 - size * .3) if wipe < .48 else at
    for i, w in enumerate(FB2):
        if n2 * 5 < i + .1: continue
        if i in keep: word(w, lerp(X[i], X2[i], ease(join)), lerp(y2, y + size * .30, ease(join)))
        else: a0, a1 = (.52, .72) if i == 1 else (.78, .96); q = clamp((wipe - a0) / (a1 - a0)); word(w, X[i], y2, (1 - .90 * q) * (1 - join)); smear(X[i], W2[i], y2, q); at = (lerp(X[i], X[i] + W2[i], q), y2 - size * .3) if a0 - .04 <= wipe < a1 + .03 else at
    return at
def m_fine(c, t, u, d):
    r = popt(t, A('m2', 8) - .10, .25); q = t > T_FINE + .75; sky12(c, 'morn12', 660, t, 4, 7); Sea12('morn12', 660).draw(c, t); x, y, s = 960, 790, 195; bust(c, x, y, s, t, mood='happy' if not q else 'calm' if t < T_FINE + 1.2 else 'sad', talk=.5 + .4 * math.sin(t * 18) if S0('m2') < t < T_FINE and r > .5 else 0, look=(0, 0) if not q else (.15 * math.sin(t * 2), -1), pack=False, hands=((-1.5, 1.4), (1.5, 1.4)) if not q else ((-1.0, 3.0), (1.0, 3.0)), bends=(-1, 1) if not q else (1, -1), blink=bl(t, 1.1))
    if r > .02: bubble12(c, 960, 290, 1330, 340, (960, 508), r); mybubble12(c, t, 960, 282, 118)
def m_wipe(c, t, u, d):
    w = clamp((t - T_WIPE[0]) / (T_WIPE[1] - T_WIPE[0] - .25)); j = clamp((t - T_WIPE[1]) / .38); q = t > T_WIPE[1] - .15; sky12(c, 'morn12', 660, t, 4, 7); Sea12('morn12', 660).draw(c, t); x, y, s = 960, 790, 195; hot = popt(t, S0('m3') - .06, .3)
    if hot > .02: glow(c, 960, 290, 760, SUN_L, .5 * min(1, hot))
    face = dict(mood='cross' if not q else 'calm' if t < S0('m3') - .1 else 'sad' if False else 'calm', look=(0, -1) if not q else (0, 0), pack=False, blink=bl(t, .6)); bubble12(c, 960, 290, lerp(1330, 1010, ease(j)), lerp(340, 230, ease(j)), (960, 508), 1 + .05 * math.sin(math.pi * clamp((t - S0('m3')) / .3)))
    at = mybubble12(c, t, 960, 282, 118, wipe=w, join=j); up = ease((t - T_WIPE[0] + .35) / .3) * (1 - ease((t - T_WIPE[1] + .05) / .3)); hx, hy = lerp(1500, at[0], up), lerp(1000, at[1] + 10 * math.sin(t * 34), up); bust(c, x, y, s, t, hands=((-1.0, 3.0), None) if up > .03 else ((-1.0, 3.0), (1.0, 3.0)), **face)
    if up > .03: P = [(x + s * .85, y + s * 1.7), (lerp(x + s * 2.2, max(hx + 130, x + s * 1.9), .8), lerp(y + s * 1.2, hy + 260, .7)), (hx + 34, hy + 70)]; line(c, P, s * .62, INK); line(c, P, s * .45, TEAL); mitten12(c, hx, hy, 116, -.25, thumb=-1, cuff=True) if False else (line(c, [(hx + 60, hy + 96), (hx + 40, hy + 66)], 128, INK), line(c, [(hx + 60, hy + 96), (hx + 40, hy + 66)], 104, PAPER), oval(c, hx, hy + 10, 92, 76, .5), fs(c, EMBER, 13), oval(c, hx - 46, hy - 34, 50, 28, -.7), fs(c, EMBER, 12))
def m_so(c, t, u, d):
    k = ease(u / .5)
    def far(c): x, y = 1500, 430; rockshape12(c, x, y + 4, 58); workboat12(c, x + 74, y + 2, 66, t, broken=1, tilt=.2); disc(c, x, y - 30, 9); fillc(c, rgb('E8404A')); line(c, [(x, y - 26), (x + 16 * math.sin(t * 9), y - 52)], 6, rgb('5A3A2A'))
    def front(c, e): guard12(c, 420, 1010, 640, 1, t, mood='shock', look=(.9, -.2), hands=((-.16, .20), (.16, .20))); him12(c, 840, 1010, 560, t, mood='calm', look=(.9, -.3), hands=((-.15, .19), (lerp(.15, .34, k), lerp(.19, -.13, k))))
    sea_side(c, t, 'morn12', (980, 550, lerp(1.04, 1.10, u / d)), front=front, y0=735, seed=3, palm=False, far=far); q = popt(t, A('m3', 3) + .35, .3)
    if q > .02: disc(c, 960 + (1512 - 980) * 1.07, 540 + (408 - 550) * 1.07, 96 * q); c.set_source_rgb(*rgb('FFD34E')); c.set_line_width(12); c.stroke()
# ================ Ida ================
def m_ida(c, t, u, d):
    k = ease(u / d); sky12(c, 'morn12', 640, t, 4, 14); Sea12('morn12', 640).draw(c, t); glow(c, 960, 420, 900, SUN_L, .35); q = ease((u - .45) / .35); bida12(c, 960, lerp(560, 530, k), 235, t, mood='soft' if u < .5 else 'happy', look=(0, 0), blink=bl(t, 2.2), hands=((-1.05, 3.2), (lerp(1.05, 1.55, q), lerp(3.2, 1.15, q))), up_thumb=q, bends=(1, -1) if q < .1 else (1, 1))
def two12(c, t, him=None, her=None, cam=(960, 540, 1.0), extra=None):
    """The two of them on the beach, next to each other."""
    a = dict(mood='calm', look=(.8, 0)); a.update(him or {}); b = dict(mood='calm', look=(-.8, .1)); b.update(her or {})
    def front(c, e): him12(c, 660, 1015, 590, t, blink=bl(t, .3), **a); ida12(c, 1270, 1015, 640, t, facing=-1, blink=bl(t, 1.7), **b); (extra(c) if extra else None)
    sea_side(c, t, 'morn12', cam, front=front, y0=735, seed=3, palm=False, mid=lambda c: cgboat12(c, 960, 620, 330, t))
def m_thou(c, t, u, d):
    k = clamp((t - A('m4', 5)) / 2.0); g = ease(k); R = random.Random(5); o = t > S1('m4') + .1
    two12(c, t, dict(mood='laugh' if t < S1('m4') + .2 else 'shock', look=(.8, .0), talk=.6 if o else .3, hands=((-.22, .02 + .02 * math.sin(t * 11)), (.22, .0 + .02 * math.cos(t * 12)))), dict(mood='flat' if g > .5 else 'calm'), (960, 560, 1.05))
    if k > 0:
        w, h = lerp(260, 1660, g), lerp(110, 330, g); x, y = lerp(560, 960, g), lerp(300, 212, g); bubble12(c, x, y, w, h, (690, 452), 1); c.save(); rr(c, x - w / 2 + 12, y - h / 2 + 12, w - 24, h - 24, 40); c.clip(); xx, yy = x - w / 2 + 30, y - h / 2 + 52; ws = WORDS + WORDS; i = 0
        while yy < y + h / 2 and i < len(ws): s = 38; _hand(c, ws[(i * 7) % len(ws)], xx, yy, INKW, 1, s); xx += hw(ws[(i * 7) % len(ws)], s) + 16; i += 1; (xx, yy) = (x - w / 2 + 26, yy + 40) if xx > x + w / 2 - 20 else (xx, yy)
        c.restore()
def m_hello(c, t, u, d):
    k = ease(u / d); r = popt(t, S0('i7') - .04, .25); two12(c, t, dict(mood='shock' if u < .8 else 'calm', look=(.8, 0), hands=((-.15, .19), (.15, .19))), dict(mood='soft', talk=.6 if S0('i7') < t < S1('i7') - .2 else 0, hands=((-.17, .19), (.20, -.10))), (lerp(960, 1010, k), 560, lerp(1.05, 1.12, k)))
    if r > .02: bubble12(c, 1330, 172, 460, 144, (1330, 372), r); (text(c, 'HELLO.', 1330, 204, 92, rgb('E8604A')) if r > .7 else None)
def m_much(c, t, u, d):
    """The bill for one night of writing."""
    q = t > S1('i8') - .1
    def ex(c): papers12(c, 11, 9, 860, 1090, 960, 1010, 150)
    sky12(c, 'morn12', 640, t, 4, 14); Sea12('morn12', 640).draw(c, t); bida12(c, 640, 520, 225, t, mood='flat' if not q else 'smug', look=(.85, .1), talk=.7 * abs(math.sin(t * 13)) if S0('i8') < t < S1('i8') else 0, blink=bl(t, 1.2), hands=((-1.05, 3.1), (1.05, 3.1))); bust(c, 1390, 600, 200, t, mood='calm' if not q else 'laugh', look=(-.8, -.1), pack=False, hands=((-1.0, 3.0), (1.0, 3.0)), blink=1 if q and u % 1.3 < .12 else 0)
def m_sub(c, t, u, d):
    k = popk(u + .02, .35, 1.2)
    def front(c, e):
        x, y, s = 700, 700, 300 * min(1.05, k); rr(c, x + 6, 800, 46, 260, 8); fs(c, WOODF, 11); pop = max(0, math.sin((t - S0('m5') - .5) * 6)) * .25 if t > S0('m5') + .5 else 0; mailbox12(c, x, y, s, 1, ease((u - .35) / .3), pop, .055)
        for i in range(5):
            v = clamp((u - .5 - .28 * i) / .55)
            if 0 < v < 1: ex, ey = lerp(1980, x - .22 * s, v), lerp(180 + 60 * i, y - .1 * s, v) - 260 * math.sin(math.pi * v) * .8; c.save(); c.translate(ex, ey); c.rotate(-2.4 * (1 - v)); rr(c, -80, -52, 160, 104, 8); fs(c, 'FFF6E0', 9); line(c, [(-76, -48), (0, 14), (76, -48)], 7, inkk()); disc(c, 0, 10, 13); fillc(c, Q('E8404A')); c.restore()
        crab12(c, 1120, 990, 220, t, 2, -1, (-.7, -.6), claw=.5 + .5 * math.sin(t * 7), blink=bl(t, .9))
    sea_side(c, t, 'morn12', (960, 560, 1.06), front=front, y0=745, seed=12, palm=False)
# ================ number thirty-seven ================
LIGHTS12 = [(190 + 1560 * (i % 9) / 8 + 26 * math.sin(i * 2.7), 235 + 178 * (i // 9) + 30 * math.sin(i * 1.9 + 1)) for i in range(36)]
def m_lights(c, t, u, d):
    c.set_source_rgb(*rgb('14305E')); c.paint(); R = random.Random(3); [line(c, [(x - 40, y), (x, y - 6), (x + 40, y)], 4, rgb('2F5A96'), .7) for x, y in ((R.uniform(0, W), R.uniform(0, H)) for _ in range(70))]
    n = clamp(u / .95) * 36
    for i, (x, y) in enumerate(LIGHTS12):
        if i > n: continue
        q = max(0, math.sin(t * 3.2 + i * 1.7)) ** 3; oval(c, x, y + 6, 46, 14); fillc(c, rgb('E9C48E')); glow(c, x, y - 82, 74, SUN_L, .35 + .6 * q); tower12(c, x, y + 4, 96, t, 1, beam=False, num=None, lw=.04)
    k = popt(t, A('m6', 3) - .05, .25, 2.0); (text(c, '36', 960, 620, 420 * k, SUN, stroke=50 * k) if k > .03 else None); vignette(c, .35)
LIST12 = [(29, 'Nearly There'), (30, 'Close Enough'), (31, 'Good Enough'), (32, 'Almost'), (33, 'Not Yet'), (34, 'Any Minute Now'), (35, 'Just About'), (36, 'Far Enough')]
def list12(c, t, x, y, z, rot=0.0, scroll=0.0, checks=None, n37=0.0, moon=0.0, ck37=0.0):
    """Her list of lights, on the pad with the lighthouse. scroll: rows it has gone up."""
    with At(c, x, y, z, rot):
        c.save(); c.translate(10, 16); rr(c, -520, -460, 1040, 1200, 16); c.set_source_rgba(0, 0, .05, .3); c.fill(); c.restore(); rr(c, -520, -460, 1040, 1200, 16); c.set_source_rgb(*PAPR); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); c.save(); rr(c, -514, -454, 1028, 1188, 14); c.clip()
        for i, (n, w) in enumerate(LIST12 + [(37, '')]):
            yy = -330 + 128 * (i - scroll); line(c, [(-480, yy + 34), (480, yy + 34)], 3, PRINTC, .5)
            if n < 37: _hand(c, str(n), -450, yy, INKW, 1, 104); _hand(c, w, -270, yy, INKW, 1, 96); q = checks(i) if checks else 0; (line(c, [(384, yy - 34), (416, yy - 2), (416 + 66 * min(1, q), yy - 2 - 80 * min(1, q))], 15, rgb('1F9A6E')) if q > .05 else None)
            else:
                if n37 > .01: c.save(); c.rectangle(-460, yy - 110, 10 + hw('37', 104) * n37 + 8, 170); c.clip(); _hand(c, '37', -450, yy, INKW, 1, 104); c.restore()
                if moon > .01:
                    mx, my, r = -160, yy - 36, 62; line(c, circ12(mx, my, r, 30, -1.3, -1.3 + 2 * math.pi * min(1, moon * 1.8)), 9, INKW); q = clamp(moon * 1.8 - .8)
                    if q > .02: line(c, circ12(mx, my - 6, r + 4, 20, math.pi * 1.06, math.pi * (1.06 + .88 * q)), 9, INKW); line(c, [(mx - r, my - 16), (mx + 20, my - 26), (mx + 20 + 88 * q, my - 18), (mx + 14 + 80 * q, my - 8), (mx + 20, my - 14)], 8, INKW); [(disc(c, mx + a, my + 10, 7), fillc(c, INKW)) for a in (-18, 18) if q > .5]; line(c, circ12(mx, my + 16, 18, 10, .3, math.pi - .3), 7, INKW) if q > .8 else None
                if ck37 > .02: line(c, [(384, yy - 34), (416, yy - 2), (416 + 66 * min(1, ck37), yy - 2 - 80 * min(1, ck37))], 15, rgb('1F9A6E'))
        c.restore()
def m_check(c, t, u, d):
    a = A('m6', 10) - .1; b = Z('m6', 16); n = clamp((t - a) / (b - a)) * 8.2; sky12(c, 'morn12', 640, t, 4, 14); Sea12('morn12', 640).draw(c, t); list12(c, t, 1240, 432, .80, .03, 0, lambda i: clamp((n - i) * 1.6)); bida12(c, 420, 520, 205, t, mood='strict' if u < 1.0 else 'soft', look=(.9, .2 + .5 * n / 8), blink=bl(t, .9), hands=((-1.05, 3.1), (1.9, 1.6)), bends=(1, 1))
def m_pen(c, t, u, d):
    """He gives it back."""
    k = ease((t - A('m6', 20) - .1) / .55); g = ease((t - Z('m6', 23) - .05) / .4); sky12(c, 'morn12', 640, t, 4, 14); Sea12('morn12', 640).draw(c, t); hx = lerp(1120, 960, k); hy = 640
    bida12(c, 420, 480, 215, t, mood='soft', look=(.8, .2), blink=bl(t, .9), hands=((-1.05, 3.1), (lerp(1.6, 2.1, k), lerp(1.6, .95, k))), bends=(1, 1), thumb=1); bust(c, 1500, 500, 205, t, mood='sad' if k < .6 else 'calm', look=(-.8, .3), pack=False, hands=((lerp(-2.0, -2.35, k), lerp(1.3, .85, k)), (1.0, 3.0)), bends=(-1, -1), blink=bl(t, 1.4)); px, py = 1500 - lerp(2.0, 2.35, k) * 205, 500 + lerp(1.3, .85, k) * 205; pen12(c, px - 200, py - 26, 330, .06)
def m_37(c, t, u, d):
    a = Z('m6', 23) + .42; n = clamp((t - a) / .55); m = clamp((t - T_37 - .30) / .95); ck = clamp((t - S1('m6') - .20) / .2); desk12(c, 'sand'); z = lerp(1.25, 1.36, u / d); x, y = 960, 330; list12(c, t, x, y, z, 0, 5, lambda i: 1, n, m, ck)
    yy = -330 + 128 * 3; P = (-450 + hw('37', 104) * n, yy - 30) if m <= 0 else (-160 + 62 * math.cos(-1.3 + 2 * math.pi * min(1, m * 1.8)), yy - 36 + 62 * math.sin(-1.3 + 2 * math.pi * min(1, m * 1.8))) if m < .56 else (-60, yy - 40) if ck <= 0 else (416 + 66 * ck, yy - 2 - 80 * ck); dn = ease((t - S1('m6') - .50) / .3); hx, hy = x + P[0] * z, y + P[1] * z + 700 * dn; pen12(c, hx, hy, 300, -.82); q = 200; bx, by = hx + q * .62, hy + q * .14; line(c, [(bx + 20, by + 36), (bx + 144, by + 210), (bx + 300, by + 520), (bx + 720, by + 1480)], 124, INK); line(c, [(bx + 20, by + 36), (bx + 144, by + 210), (bx + 300, by + 520), (bx + 720, by + 1480)], 98, rgb(SKI)); oval(c, bx, by, 84, 68, .5); fs(c, SKI, 14); oval(c, bx - 44, by - 40, 50, 27, -.75); fs(c, SKI, 12); oval(c, bx - 74, by - 62, 19, 15, -.75); fillc(c, INKW)
# ================ a week later ================
def m_mail(c, t, u, d):
    """His own front door."""
    k = ease(clamp(u / 1.1)); vgrad(c, [(0, '7FD0F4'), (1, 'E9F8F2')], 0, 760); c.rectangle(0, 760, W, 400); fillc(c, rgb('7CC470')); line(c, [(0, 760), (W, 760)], 9, INK); poly(c, [(620, 1080), (760, 760), (980, 760), (1200, 1080)]); fs(c, 'E9D9B4', 9); rr(c, 560, 180, 660, 584, 10); fs(c, 'F6E7C8', 13); sv(c, 'M500 200 L890 -60 L1280 200 Z'); fs(c, ROOF, 13); rr(c, 770, 400, 200, 362, 14); fs(c, '4C8AE8', 12); disc(c, 936, 590, 13); fs(c, 'FFD34E', 6); rr(c, 610, 330, 120, 140, 8); fs(c, 'BFE6F6', 10); rr(c, 1040, 330, 130, 140, 8); fs(c, 'BFE6F6', 10); [cloudbank(c, x, y, 330, 90, (1, 1, 1), .9, i) for i, (x, y) in enumerate(((60, 200), (1450, 170)))]
    rr(c, 1450, 720, 40, 330, 8); fs(c, WOODF, 11); o = t > A('m7', 4) - .1; mailbox12(c, 1450, 640, 190, 1, 1, .3 * max(0, 1 - (t - A('m7', 4)) / .3) if o else 0, .06); him12(c, lerp(880, 1190, k), 1010, 560, t, mood='calm' if not o else 'happy', look=(.9, -.1), **(walkk(t, .9) if k < .98 else dict(hands=((-.15, .19), (.28, -.10)))), blink=bl(t))
def m_drawer(c, t, u, d):
    q = ease((t - A('m7', 12) + .1) / .6); kitchen12(c, t, 'morn12', (lerp(1010, 1130, q), lerp(500, 640, q), lerp(1.20, 1.55, q)), k=1.0, days=0, moonl=0, actors=lambda c: ida12(c, 800, 1010, 640, t, mood='happy' if q < .3 else 'soft', look=(.8, .3), hands=((-.16, .19), (.33, .02)) if q > .2 else ((-.16, .19), (.22, -.14)), blink=bl(t, .5)), chair_=False)
    if q < .3: x, y = 800 + .22 * 640, 1010 - 640 * .56 - .14 * 640
def _w7rub(t):
    a, b = RUB7; T_ = {0: (a, a + 1.25), 1: (a + 1.50, b - .22), 2: (T_CAN, T_CAN + .50), 4: (T_CAN + .66, T_CAN + .84)}; R_ = {k: clamp((t - p) / (q - p)) for k, (p, q) in T_.items()}; return R_
def m_still(c, t, u, d): k = u / d; desk12(c, 'day'); page12(c, 'w7', 960, 520, lerp(1.04, 1.10, k), -.01); [mitten12(c, 960 + s * (PW / 2 * 1.07 - 10), 520 + PH / 2 * 1.07 - 60, 150, -s * .55, thumb=-s) for s in (-1, 1)]; vignette(c, .2)
def m_rub(c, t, u, d):
    R_ = _w7rub(t); seg = layout12('w7')[0]; z = lerp(1.10, 1.16, ease(u / d)); desk12(c, 'day'); k = 0 if t < RUB7[0] + 1.38 else 1 if t < RUB7[1] - .10 else 2 if t < T_CAN + .58 else 4; s = seg[k]; page12(c, 'w7', 960, 520, z, 0, rubseg=lambda i: R_.get(i, 0.0), wet=.5); px, py = lerp(s[1], s[2], R_[k]), s[5] - 26
    if k and R_[k] <= 0: s0 = seg[{1: 0, 2: 1, 4: 2}[k]]; t0 = {1: RUB7[0] + 1.25, 2: RUB7[1] - .22, 4: T_CAN + .50}[k]; g = ease((t - t0) / {1: .25, 2: .22, 4: .16}[k]); px, py = lerp(s0[2], s[1], g), lerp(s0[5], s[5], g) - 26 - 40 * math.sin(math.pi * g)
    x, y = onpage12(960, 520, z, 0, px, py); up = 1 - ease((t - RUB7[0] + .32) / .30); dn = ease((t - T_CAN - .90) / .3); j = math.sin(t * 34) * 13 * (0 < R_[k] < 1); thumb12(c, x + 14, y + 10 + j + 760 * max(up, dn), 128, -.30); vignette(c, .2)
def m_last(c, t, u, d):
    """Her answer. And his."""
    k = ease(u / d); z = lerp(1.16, 1.24, k); cy = lerp(520, 420, ease(u / 2.2)); desk12(c, 'day'); T1 = S1('i9') + .62; p2 = t > T1; page12(c, 'w7', 960, cy, z, 0, rub=1.0, wet=.5, hot=hot12('i9', kept12('w7')[:5], t)); px, py = 1080, 800
    if p2:
        with onsheet12(c, 960, cy, z): c.save(); c.translate(px, py); c.rotate(-.18); c.push_group(); oval(c, 0, -6, 58, 70); c.set_source_rgb(*INKW); c.fill(); oval(c, -58, 16, 22, 40, -.55); c.fill(); R = random.Random(4); c.set_operator(cairo.OPERATOR_DEST_OUT); [line(c, [(-80 + 15 * i, -84), (-80 + 15 * i + 7 * math.sin(i), 90)], 3.4, (0, 0, 0), .8) for i in range(12)]; [line(c, [(-90, -80 + 14 * i), (90, -80 + 14 * i + 5 * math.sin(i))], 3.0, (0, 0, 0), .55) for i in range(13)]; c.set_operator(cairo.OPERATOR_OVER); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.92); c.restore()
    x, y = onpage12(960, cy, z, 0, px, py); a = ease((t - T1 + .38) / .36); b = ease((t - T1 - .14) / .36); (mitten12(c, x + 260 * (1 - a) + 330 * b, y + 26 + 560 * (1 - a) + 640 * b, 176, -.18, thumb=-1)) if 0 < a and b < 1 else None
    glow(c, 1500, 60, 1300, SUN_L, .30 * ease(u / 1.5)); vignette(c, .22); fade_out(c, u, d, .45)
SHOTS_F = [(CS[8], n8_card), (S0('m1') - .10, m_sun), (A('m1', 9) - .10, m_plane), (A('m1', 13) - .10, m_right), (S0('m2') - .12, m_ask), (A('m2', 7) - .10, m_fine), (A('m2', 14) - .12, m_wipe), (A('m3', 3) - .10, m_so), (S0('m4') - .12, m_ida), (A('m4', 3) - .10, m_thou), (S0('i7') - .14, m_hello), (S0('i8') - .12, m_much), (S0('m5') - .12, m_sub), (S0('m6') - .12, m_lights), (A('m6', 5) - .10, m_check), (A('m6', 17) - .10, m_pen), (Z('m6', 23) + .30, m_37), (S0('m7') - .12, m_mail), (A('m7', 7) - .10, m_drawer), (A('m7', 18) - .10, m_still), (S1('m7') + .06, m_rub), (S0('i9') - .12, m_last)]
