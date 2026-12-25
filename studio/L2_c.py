"""Long 2, third part: night five, the other side, the dark, the lake, and nine o'clock."""
from L2_base import *
from L2_a import nightword, digit, cardbase, counter, noteboard
from L2_b import swarm, HITS, METAL, s_poster4, packfront, openpack, item, tick_3, cross_3, bubble3
import assets_fire
from rig import cap

def card5(c, t, u, d):
    cardbase(c, t, u, 'red5', lit=.7); ash3(c, t, 1.0, True, 60); nightword(c, u); P = swarm(5, 210, 11, 13)
    for i, (x, y, a, b, fx, fy, r) in enumerate(P):
        k = ease((u - .05 - .40 * r) / .5); xx = lerp(x + fx * .8, x + a, k) + 4 * math.sin(t * 2 + i); yy = lerp(y + 600, y + b, k) + 4 * math.cos(t * 1.7 + i * 2); q = (5 + 9 * r) * (.75 + .25 * math.sin(t * 9 + i * 3)); glow(c, xx, yy, q * 4.6, rgb('FF7A2E'), .40 * k); c.arc(xx, yy, q, 0, 2 * math.pi); fillc(c, ('FFD27A', 'FFB14A', 'FFF0C0')[i % 3], k)
    vignette(c, .45); fade_in(c, u, .22)
def masked(c, x, y, r, t, **k): b = bust(c, x, y, r, t, halo=False, **k); n95(c, x, y, r)
def hemask(c, x, y, s, left=False, **k):
    """Him with the mask on, from head to foot."""
    r_ = he(c, x, y, s, left, **k); hd = r_['head']; r = r_['r']
    if left:
        with Mir(c, x): n95(c, *hd, r, flip=True)
    else: n95(c, *hd, r)
    return r_

# ---------------- night five: down, and back up ----------------
def s_decide(c, t, u, d):
    go = t > A('n5a', 13) - .1; k = ease(ramp(t, A('n5a', 17) - .1, A('n5a', 19) + .1)); hx = lerp(860, 590, k)
    incab(c, t, 760, 560, 1.52 + .06 * u / d, 'smoke', dark=.10, radio='dead', st=None, tbl=False, view=dict(sea=690, here=()), actors=lambda c: (openpack(c, 470, 985, 190) if k < .5 else None, packfront(c, 470, 985, 190) if k < .5 else None, hemask(c, hx, 990, 500, True if go else False, mood='calm' if not go else 'cross', look=(.8, -.3) if not go else (.9, .1), pack=k > .5, feet=walk(t, .14, .06, 10) if 0 < k < 1 else None, hands=((-.16, .18), (.16, .18)) if k < .02 else ((-.14, .10), (.22, .08)))))
    if t > A('n5a', 19) - .06: stamp(c, 'GO EARLY', 1330, 300, 150, t - A('n5a', 19) + .06, SUN, -.04)
    fact_tag(c, t, A('n5a', 8), A('n5a', 20) - .1, 'CAL FIRE'); vignette(c, .4)
def stairman(c, x, y, sg, pf, mask=True, **k):
    """Him on the stairs of the tower, with the mask on whichever way he faces."""
    r_ = hero(c, x, y, 330, facing=-sg, feet=((-.12 * math.cos(pf), -.06 * max(0, math.sin(pf))), (.12 * math.cos(pf), -.06 * max(0, -math.sin(pf)))), **k); hd = r_['head']
    if mask: n95(c, *hd, r_['r'])
def s_down5(c, t, u, d):
    v = lerp(.92, .30, ease(u / d) * .9 + .1 * u / d); pf = t * 17
    climb(c, t, v, 'smoke', lit=0, who=lambda c, x, y, sg: stairman(c, x, y, sg, pf, hands=((-.20, .02), (.22, .02)), lean=-.10 * sg, mood='calm', look=(.4, .5)), lead=40)
    ash3(c, t, .8, n=26); counter(c, int(111 * v), 1, lab='STEPS'); vignette(c, .42)
def s_bend(c, t, u, d):
    """Around the second bend: and there the whole forest stands in flames."""
    a = A('n5b', 8) - .12; k = clamp(u / (a - S0('n5b') + .15)); f = out_cubic((t - a) / .28) if t > a else 0; z = lerp(1.02, 1.42, ease(k)) - .26 * f + .05 * max(0, t - a)
    def who(c):
        if f < .05: hero(c, lerp(760, 940, k), lerp(1150, 985, k), lerp(560, 380, k), face=False, feet=walk(t, .10, .05, 9))
        else: hero(c, 900 - 30 * f, 1000, 400, face=False, lean=-.16 * f, hands=((-.26, -.12), (.26, -.14)))
    forestpath(c, t, 'smoke', max(.22 * ease(k), f), z, lerp(960, 1000, k), bend=1 if k < .50 else 2, haze=1.0 - .3 * f, who=who); glow(c, 1010, 560, 1300, rgb('FF7A2E'), .25 * flick(t) * f); vignette(c, .43)
def s_hill(c, t, u, d):
    hillfire(c, t, .95 * ease(ramp(t, A('n5b', 14) - .1, A('n5b', 19) + .3)), .20 * ramp(t, A('n5b', 14) - .1, A('n5b', 23) + .3), labels=.5 * ramp(t, A('n5b', 18), A('n5b', 19) + .1) + .5 * ramp(t, A('n5b', 21), A('n5b', 23))); fact_tag(c, t, A('n5b', 14), A('n5b', 24), 'NATIONAL PARK SERVICE'); vignette(c, .4)
def s_way1(c, t, u, d):
    c.set_source_rgb(*rgb('3A2A2C')); c.paint(); glow(c, 960, 260, 1100, rgb('FFB45A'), .3)
    with Look(c, 700, 640, 1.22 + .05 * u / d):
        c.save(); c.translate(0, 20); mapsheet(c, t, (1, 1), dead=(1, 2, 4)); [flame(c, x, y, s, t + i, .96, i) for i, (x, y, s) in enumerate(((610, 930, 120), (520, 905, 150), (430, 940, 130), (330, 925, 150), (690, 900, 90)))]; c.restore()
        if t > A('n5b', 28) - .08: cross_3(c, 560, 900, 130, out_back((t - A('n5b', 28) + .08) / .2, 2))
    vignette(c, .42)
def s_boots5(c, t, u, d):
    """The edge of the rocks. His own feet are gone."""
    P = VT['smoke']; k = ease(ramp(t, A('n5c', 8), A('n5c', 13))); vgrad(c, [(0, 'B07848'), (1, 'E3BC88')])
    with Look(c, 960, lerp(500, 620, k), lerp(1.05, 1.45, k)):
        [tpine(c, 120 + i * 260, 860 + 30 * math.sin(i * 2), 420, mix(rgb(P['pn']), rgb('D9A566'), .62)) for i in range(8)]; boulder(c, 520, 1010, 560, 330, *rockset('smoke')[:2], 3, 9); boulder(c, 1180, 1060, 700, 330, *rockset('smoke')[:2], 6, 9); boulder(c, 1720, 1120, 560, 330, *rockset('smoke')[:2], 9, 9)
        hemask(c, 860, 890, 560, mood='calm', look=(.2, 1.0 if k > .2 else .3), tilt=.10 * k, hands=((-.18, .16), (.20, .12)), feet=((-.09, 0), (.12, -.08 * max(0, math.sin(t * 5)) * k)))
        smokesea(c, t * 1.6, 742, True, .0, 1.0, -300, 2300, 3, z=.62, rows=5)
    ash3(c, t, .7, n=24); vignette(c, .35)
def s_wait5(c, t, u, d):
    k = ramp(t, A('n5c', 15), A('n5c', 23)); wind = ease(ramp(t, A('n5c', 20), A('n5c', 23) + .3)); tod = 'smoke'
    with Look(c, 960, 470, 1.30):
        yourtower(c, t, tod, 1180, 1120, 1180, w=560, lit=0, stairs=True, who=lambda c, x, y, s: head(c, x, y + .010 * s, s * .040, mood='tired', look=(-.9, -.1), halo=False, blink=1 if (t % 1.9) < .12 else 0), bg=lambda: vgrad(c, [(0, mixh2('B9824E', '5A3048', k)), (1, mixh2('E3BC88', 'A8583A', k))], w=2400, h=1400) or c.translate(0, 0)); sgx, sgy = 520, 610      # the windsock on its pole
        line(c, [(sgx, sgy), (sgx, 1200)], 26, INK); line(c, [(sgx, sgy), (sgx, 1200)], 13, rgb('C9D0EE')); a = lerp(1.35, -.08, wind) + .10 * math.sin(t * 6) * wind + .03 * math.sin(t * 2); c.save(); c.translate(sgx, sgy + 14); c.rotate(a)
        for i in range(5): x0, x1 = i * 62, (i + 1) * 62; w0, w1 = 48 - i * 6, 48 - (i + 1) * 6; wv = 8 * math.sin(t * 9 - i) * wind; poly(c, [(x0, -w0 + wv), (x1, -w1 + wv), (x1, w1 + wv), (x0, w0 + wv)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, EMBER if i % 2 == 0 else PAPER, 8)
        c.restore(); c.save(); c.translate(1300, 0); c.restore()
    smokesea(c, t * (1 + 3 * wind), lerp(560, 900, wind), True, 0, .96, 0, 2200, 5, rows=4); vignette(c, .4)
def mixh2(a, b, k): return '%02X%02X%02X' % tuple(int(255 * v) for v in mix(rgb(a), rgb(b), k))
def s_clear(c, t, u, d):
    """The smoke pulls away like a curtain. The fire is much closer than it was."""
    k = ease(ramp(u, .15, d - .35))
    with vlook(c, 1200, 690 - 30 * k, .82 + .03 * u / d): valley(c, t, 'red5', here=(5,), fl=lambda n: flash(5, t, 'n5') if n == 5 else 0, fire=.98); smokesea(c, t, lerp(120, 1420, k), False, .8 * (1 - k), 1 - .3 * k, 0, VW, 2, hot=((360, 1.4), (760, 1.3)))
    for i in range(5): line(c, [(-300 + 2600 * ((u * .9 + i * .23) % 1) + j * 40, 250 + i * 130 + 14 * math.sin(j * .5 + i)) for j in range(10)], 9, (1, 1, 1), .20 * math.sin(math.pi * min(1, u / d)))
    ash3(c, t, .8, True, 34); vignette(c, .45)
def s_still(c, t, u, d):
    k = ease(u / d)
    with vlook(c, lerp(1500, 2010, k), lerp(600, 440, k), lerp(1.0, 1.75, k)): valley(c, t, 'red5', here=(5,), fl=lambda n: flash(5, t, 'n5') if n == 5 else 0, fire=1.0)
    glyphs(c, t, sig('n5', 5), CX, 830, 36); ash3(c, t, .6, True, 26); vignette(c, .48)
def s_pencilup(c, t, u, d):
    v = max(flash(5, t), .0); k = ease(ramp(t, A('n5d', 11) - .15, A('n5d', 14) + .1)); outlook(c, t, 0, mood='cross' if k > .5 else 'tired', look=(.7, -.05), tod='red5', room=.16, z=1.22, cx=880, cy=560, lampon=False, dim_=.34, ref=(TC[5], v), hx=760, hy=500, r=230)
    x, y = lerp(1700, 1230, k), lerp(1250, 700, k); line(c, [(x + 430, y + 520), (x + 26, y + 70)], 150, INK); line(c, [(x + 430, y + 520), (x + 26, y + 70)], 110, TEAL); pencil(c, x - 130, y - 330, 1.55, 1.15); c.arc(x, y, 84, 0, 2 * math.pi); fill_stroke(c, EMBER, 20); rr(c, x - 96, y - 40, 120, 52, 26); fill_stroke(c, EMBER, 16)
    glow(c, 1900, 330, 760, TC[5], .30 * v); vignette(c, .48)
def paper(c, x, y, w, h, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); rr(c, -w / 2 + 14, -h / 2 + 20, w, h, 16); c.set_source_rgba(0, 0, 0, .35); c.fill(); rr(c, -w / 2, -h / 2, w, h, 16); fill_stroke(c, PAPER, 13); [line(c, [(-w / 2 + 40, -h / 2 + 110 + i * 92), (w / 2 - 40, -h / 2 + 110 + i * 92)], 4, rgb('9DB4DC'), .6) for i in range(int((h - 130) / 92) + 1)]; [(c.arc(-w / 2 + 90 + i * (w - 180) / 11, -h / 2 + 26, 10, 0, 2 * math.pi), fillc(c, INK)) for i in range(12)]; c.restore()
def s_write(c, t, u, d):
    """The pencil draws a line exactly as long as the light is on."""
    b = sig('pen', 5); v = flash(5, t, 'pen'); vgrad(c, [(0, '1E1428'), (1, '2E1C24')]); glow(c, 960, -60, 1100, TC[5], .20 + .55 * v)
    with Look(c, CX, 540, 1.0 + .04 * u / d):
        paper(c, 960, 560, 1440, 720, -.012); X = []; x = 338; s = 58
        for i, e in enumerate(b['q']): w = (3 if e[2] == '-' else 1) * s; X.append((x, w)); x += w + (44 if i != 2 else 140)
        tip = None
        for i, (a, z, e, li) in enumerate(b['q']):
            tt = t - b['t0']; x, w = X[i]; k = clamp((tt - a) / max(.05, (z - a) * .95))
            if tt > a: line(c, [(x, 560), (x + max(4, w * k), 560 + 3 * math.sin(k * 5 + i))], 40, PENCIL_); tip = (x + w * k, 556)
        if tip and t < T_GO[5] + .8:
            nxt = [q for q in T_GO if q > t]; mv = 0
            if nxt and flash(5, t, 'pen') < .1: i = T_GO.index(nxt[0]); k = ease(1 - clamp((nxt[0] - t) / .22)); tip = (lerp(tip[0], X[i][0], k), 556 - 40 * math.sin(math.pi * k))
            pencil(c, tip[0], tip[1], 1.25, -1.0)
        elif not tip: pencil(c, X[0][0], 520, 1.25, -1.0)
    glow(c, 1800, 60, 420, TC[5], .9 * v); vignette(c, .45)
PENCIL_ = rgb('3A3F6B')
def s_compare(c, t, u, d):
    vgrad(c, [(0, '1E1428'), (1, '2E1C24')]); a1, a2 = S0('n5f') - .05, A('n5f', 12) - .12; s = 50; top = fake(3, 'OK'); low = fake(5, 'GO')
    def row(b, y, ta, labs, col):
        k = out_back((t - ta) / .28, 1.3) if t > ta else 0
        if k <= 0: return None
        w = glyph_width(b['q'], s); x0 = 1110 - w / 2; xx = x0; X = []
        rr(c, 170, y - 128, 1580, 256, 40); c.set_source_rgba(*mix(PAPER, col, .1), .10); c.fill()
        for i, e in enumerate(b['q']): ww = (3 if e[2] == '-' else 1) * s; q = clamp((t - ta - i * .045) / .12); (rr(c, xx, y - 30, max(50, ww * q), 60, 25), fill_stroke(c, col, 11)) if q > 0 else None; X.append((xx, xx + ww)); xx += ww + s * (1.0 if i + 1 < len(b['q']) and b['q'][i + 1][3] == e[3] else 2.8)
        return X
    X1 = row(top, 330, a1, 'OK', TC[3]); X2 = row(low, 690, a2, '?O', TC[5])
    if X1: text(c, 'OK', 330, 384, 150, SUN, stroke=20)
    def ring(X, i, j, y, a, col, lab, up):
        if t < a: return
        k = ease((t - a) / .35); m = (X[i][0] + X[j][1]) / 2; w = X[j][1] - X[i][0]; pts = [(m + math.cos(q) * (w / 2 + 42), y + math.sin(q) * 78) for q in [-1.9 + z / 36 * 2 * math.pi * 1.03 * k for z in range(37)]]; line(c, pts, 20, INK); line(c, pts, 10, col); (text(c, lab, m, y + (-104 if up else 168), 104 * out_back((t - a - .2) / .25, 1.8), PAPER, stroke=16) if t > a + .2 else None)
    if X1: ring(X1, 0, 2, 330, A('n5f', 8) - .05, EMBER, 'O', True)
    if X2:
        ring(X2, 3, 5, 690, A('n5f', 15) - .1, EMBER, 'O', False)
        if t > A('n5f', 16) - .1: ring(X2, 0, 2, 690, A('n5f', 16) - .1, SUN, '?', False)
    if t > A('n5f', 11) - .05: stamp(c, 'FIRST', 1570, 190, 84, t - A('n5f', 11) + .05, SUN, .05)
    if t > A('n5f', 15) - .05: stamp(c, 'LAST', 1590, 545, 84, t - A('n5f', 15) + .05, TC[5], .05)
    vignette(c, .42)
def s_jacket(c, t, u, d):
    """The coat comes off the hook. It has been hanging over the answer for five days."""
    a = A('n5g', 1) - .05; off = ease(ramp(t, a, a + .75)); hit = Z('n5g', 6) + .12; v = t - hit; b = math.exp(-max(0, v) / .5) if v > 0 else 0; z = 1.0 + .05 * u / d + (.16 * out_cubic(v / 1.2) if v > 0 else 0); cy = lerp(540, 640, out_cubic(v / 1.2) if v > 0 else 0)
    with Look(c, 960, cy, z):
        c.set_source_rgb(*rgb('4E3038')); c.paint(); [(c.rectangle(-240 + i * 190, -140, 190, 1500), fillc(c, ('5A3840', '4A2C36', '52323C')[i % 3]), line(c, [(-240 + i * 190, -140), (-240 + i * 190, 1300)], 9, INK, .5)) for i in range(14)]; glow(c, 1700, 200, 900, TC[5], .25); glow(c, 200, 900, 900, rgb('FF6A2A'), .30 * flick(t))
        poster(c, 960, 500, 590, 1, (1, 1), bump=1.6 * b * abs(math.cos(v * 9)) if v > 0 else 0); c.arc(975, 535, 17, 0, 2 * math.pi); fill_stroke(c, rgb('9AA6CF'), 9)
        if off < .995: raincoat(c, 975 + 900 * off, 520 - 130 * math.sin(math.pi * off), 760, t, 2)
        if v > 0: night(c, .55 * ease(v / .3), ((960, 735, 420, .55, 1),), (.05, .02, .06)); glow(c, 960, 735, 520, rgb('E8354A'), .30 * (.6 + .4 * math.cos(v * 6)))
        x = lerp(1950, 1630, ease(u / .3)); masked(c, x, 640, 160, t, mood='shock' if v > .15 else 'cross', look=(-.85, .25), hands=((-1.4 + .9 * off, 1.6) if off < 1 else (-1.0, 3.2), (1.0, 3.2)), pack=False)
    vignette(c, .45)
def recall(c, t, u, d, n, tod, x0, w, fire, lab, sea=None):
    """An evening we have already seen, now with the letters under it."""
    c.save(); c.rectangle(x0, 0, w, H); c.clip(); c.translate(x0 + w / 2 - 960, 0); otherpeak(c, t, n, tod, .55 + .45 * math.sin(t * 14), 1, 960, 760, 600); (smokesea(c, t, 850, False, .8, rows=3, hot=((400, 1.0),)) if sea else None); c.set_source_rgba(.10, .06, .16, .22); c.rectangle(-200, 0, W + 400, H); c.fill(); c.restore(); k = out_back((u - .10) / .25, 1.5) if u > .10 else 0; m = x0 + w / 2
    rr(c, m - 150, 128, 300, 72, 34); c.set_source_rgba(*INK, .84); c.fill(); text(c, lab, m, 178, 46, PAPER)
    if k > 0: glyphs(c, t, fake(n, 'GO'), m, 830, 27 if w < 1200 else 36, lab=False, done=True); text(c, 'GO', m, 560, (330 if w < 1200 else 420) * k, rgb('FF4A3A'), stroke=38)
def s_recall4(c, t, u, d): recall(c, t, u, d, 5, 'red4', 0, W, 0, 'NIGHT 4', True); vignette(c, .42)
def s_recall3(c, t, u, d): recall(c, t, u, d, 4, 'red3', 0, W / 2, 0, 'NIGHT 3'); recall(c, t, u, d, 5, 'red3', W / 2, W / 2, 0, 'NIGHT 3'); line(c, [(CX, 0), (CX, H)], 14, INK); vignette(c, .42)
def spell(c, t, b, x, y, size, words, col=None, gap=.55):
    """A longer message, letter by letter as the light sends it. words: ('YOU', 'GO')."""
    col = col or TC[b['who']]; ends = {}
    for a, z, e, li in b['q']: ends[li] = z
    rows = []; i = 0; sp = size * gap; full = [sum(tw(ch, size) for ch in w) + (len(w) - 1) * size * .06 for w in words]; wd = sum(full) + sp * (len(words) - 1); xx = x - wd / 2
    for w, fw in zip(words, full):
        for ch in w:
            q = tw(ch, size); tt = t - b['t0'] - ends[i]
            if tt > 0: k = out_back(tt / .2, 2.2); text(c, ch, xx + q / 2, y + size * .36, size * min(1.3, k), mix(col, (1, 1, 1), .35 * math.exp(-tt / .15)), stroke=size * .11)
            elif t > b['t0']: c.arc(xx + q / 2, y + size * .30, size * .05, 0, 2 * math.pi); fillc(c, (1, 1, 1), .4)
            xx += q + size * .06; i += 1
        xx += sp - size * .06
def s_yougo(c, t, u, d):
    b = sig('spell', 3); v = flash(3, t, 'spell'); outlook(c, t, v, mood='cross', look=(.4, .1), tod='red5', room=.24, z=1.04 + .04 * u / d, hand=v, cy=600, grime=.5, over=lambda c: glow(c, 0, 760, 620, rgb('FF6A2A'), .32 * flick(t))); wash(c, (.03, .02, .08), .18); spell(c, t, b, 1420, 205, 190, ('YOU', 'GO'))
    if t > A('n5i', 6): q = clamp((t - A('n5i', 6)) / 1.2); rr(c, 1255, 292, 330, 36, 18); c.set_source_rgba(*INK, .8); c.fill(); rr(c, 1263, 299, max(22, 314 * q), 22, 11); fillc(c, SUN)
    vignette(c, .4)
def s_youfirst(c, t, u, d):
    b = sig('spell', 5); a = Z('n5i', 17) + .35; fc = t > a
    if not fc:
        with vlook(c, 1700, 560, 1.12 + .05 * u / d): valley(c, t, 'red5', here=(5,), fl=lambda n: flash(5, t, 'spell') if n == 5 else 0, fire=1.0)
        ash3(c, t, .6, True, 24); spell(c, t, b, 760, 800, 210, ('YOU', 'FIRST'))
    else: vgrad(c, [(0, '1C1030'), (1, '5C2432')]); glow(c, 1900, 300, 900, TC[5], .5); bust(c, 960, 520, 270, t, mood='smug' if t < a + .32 else 'cross', look=(.8, -.1), halo=False, blink=1 if a + .10 < t < a + .28 else 0, hands=((-1.0, 3.2), (1.0, 3.2)), pack=False)
    vignette(c, .45)

# ---------------- the other side of the valley ----------------
def when(c, t, u, s='NIGHT 3   9:04 PM', y=84):
    k = out_back((u - .05) / .3, 1.3); w = tw(s, 50) + 90; c.save(); c.translate(44 + w / 2, y - 200 * (1 - clamp(k))); rr(c, -w / 2, -46, w, 92, 44); c.set_source_rgba(*INK, .88); c.fill(); text(c, s, 0, 18, 50, TC[5]); c.restore()
def bigshade(c, t, x=700, y=830, s=1.0, pack=1.0, look=1, a=.50, lean=0.0):
    """The shadow of Five on the wall. A lamp on the floor makes anybody tall."""
    c.push_group(); c.save(); c.translate(x + 6 * math.sin(t * 1.1), y); c.rotate(lean); c.scale(s, s); c.set_source_rgb(.02, .03, .09); c.arc(0, -560, 118, 0, 2 * math.pi); c.fill(); rr(c, -120, -640, 240, 78, 36); c.fill(); rr(c, -190 if look > 0 else 60, -596, 130, 34, 16) if 0 else None; rr(c, -205, -470, 410, 700, 130); c.fill()
    if pack > .02: rr(c, 90, -500, 300 * pack, 440, 100); c.fill(); rr(c, 130, -560, 210 * pack, 90, 44); c.fill()
    c.restore(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def tinyboots(c, x, y, s, t=0.0, face=1, tap=0.0):
    """Five's boots, seen for a moment: very small ones, next to a very big pack."""
    for i, q in enumerate((-.42, .30)): c.save(); c.translate(x + q * s, y - (s * .10 * abs(math.sin(t * 6)) * tap if i else 0)); c.scale(face * s, s); c.new_path(); c.move_to(-.24, -.62); c.line_to(.10, -.62); c.line_to(.11, -.18); c.curve_to(.26, -.14, .44, -.10, .44, .02); c.line_to(-.24, .02); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('E8354A'), .06); rr(c, -.27, -.76, .40, .17, .07); fill_stroke(c, PAPER, .05); c.restore()
def bluepack(c, x, y, s, squash=0.0): c.save(); c.translate(x, y); c.scale(s / 100 * (1 + .12 * squash), s / 100 * (1 - .14 * squash)); rr(c, -52, -112, 104, 112, 24); fill_stroke(c, rgb('4E7A55'), 5); rr(c, -58, -146, 116, 38, 19); fill_stroke(c, rgb('B8434C'), 5); rr(c, -36, -54, 72, 40, 10); fill_stroke(c, rgb('6E9A70'), 4.4); [line(c, [(q, -146), (q, -108)], 5, INK) for q in (-26, 26)]; c.arc(0, -36, 5, 0, 2 * math.pi); fill_stroke(c, SUN, 3); c.restore()
def s_side5(c, t, u, d):
    a = 1.75
    if u < a:      # over the lake, from your light to the other one
        k = ease(u / a); k2 = k * k * (3 - 2 * k)
        with vlook(c, lerp(1200, 2084, k2), lerp(760, 392, k2), lerp(.95, 4.6, k ** 2.6)): valley(c, t, 'red3', here=(5,), fl=lambda n: 0, fire=.46); summit(c, 1200, 1268, 330, 'red3', 5, False, 300); tower(c, 1200, 1274, 560, t, 'red3', lit=1)
        wash(c, (.02, .03, .10), ease((u - a + .22) / .2)); vignette(c, .45)
    else:
        incab5(c, t, 1240, 540, 1.04 + .03 * (u - a), fl=0, fire=.46, dark=.40, holes=((1560, 540, 480, .95, .8), (760, 1000, 700, .95, .5)), radio=1, shadow=lambda c: bigshade(c, t, 560, 860, 1.12)); wash(c, (.02, .03, .10), 1 - ease((u - a) / .2)); when(c, t, u - a); vignette(c, .45)
def s_radio5(c, t, u, d):
    talk = talk_amt(L['r1'], t); incab5(c, t, 1470, 500, 1.95 + .06 * u / d, fl=0, fire=.46, dark=.42, holes=((1560, 540, 420, .95, .9),), radio=.3 + 1.0 * talk, heli=.25 + .25 * math.sin(t * 2.2), shadow=lambda c: bigshade(c, t, 1010, 900, 1.05)); when(c, t, 9); vignette(c, .45)
def s_heli5(c, t, u, d):
    with Look(c, 1000, 500, 1.085 + .04 * u / d): across(c, t, 0, .5, 'red3', 1.0)
    helicopter(c, lerp(1500, 1250, ease(u / d)) + 14 * math.sin(t * 1.3), 420 + 16 * math.sin(t * 1.9), 470, t, -1); when(c, t, 9); vignette(c, .45)
def s_door5(c, t, u, d):
    """The pack is on, the boots walk, one hand on the door."""
    k = ease(ramp(t, A('n5k', 4) - .05, A('n5k', 7))); g = ease(ramp(t, A('n5k', 5) + .05, A('n5k', 7) + .10)); bx = lerp(820, 560, ease(u / 1.1)); mv = u < 1.05
    incab5(c, t, lerp(800, 500, k), lerp(690, 560, k), lerp(1.36, 2.35, k), fl=0, fire=.46, dark=.34, holes=((270, 560, 560, .95, .7), (820, 940, 640, .95, .8)), radio=0, heli=.30 + .3 * math.sin(t * 2.2), shadow=lambda c: bigshade(c, t, bx + 420, 800, 1.10, 1.0), actors=lambda c: tinyboots(c, bx, 950, 112, t, -1, 1.0 if mv else 0), front=lambda c: mitten5(c, lerp(900, 384, g), lerp(960, 556, g), 96, -.80, g, 760) if g > .01 else None)
    when(c, t, 9); vignette(c, .45)
def s_look5(c, t, u, d):
    k = ease(ramp(t, A('n5k', 12), A('n5k', 21))); incab5(c, t, lerp(1000, 1220, k), lerp(480, 330, k), lerp(1.3, 3.0, k), fl=flash(3, t, 'flip'), fire=.46, dark=.36, holes=((1220, 380, 620, .95, .7),), radio=0); b = sig('flip', 3)
    glyphs(c, t, b, CX, 800, 40, lab=True); when(c, t, 9); vignette(c, .48)
def s_lightcan(c, t, u, d):
    """The helicopter has to turn around. A line of light goes straight through the same smoke."""
    k = ease(clamp((t - S0('n5l') + .2) / 2.5)); a = A('n5l', 7) - .10; q = ease((t - a) / .45) if t > a else 0
    with Look(c, 1000, 500, 1.085 + .04 * u / d): across(c, t, .0, .55, 'red3', 1.0)
    smokesea(c, t * 1.2, lerp(560, 480, k), False, .9, .92, -100, 2100, 7, z=1.0, rows=4, hot=((350, 1.2), (800, 1.0)))
    if k < .99: helicopter(c, lerp(900, 2150, k * k), lerp(330, 180, k), lerp(330, 230, k), t, 1, 1 - k)
    if q > 0:
        x0, y0, x1, y1 = 1960, 1010, lerp(1960, 960, q), lerp(1010, 262, q)
        for w, al in ((150, .16), (74, .28), (26, .75), (9, 1)): line(c, [(x0, y0), (x1, y1)], w, mix(TC[5], (1, 1, 1), .5 if w < 30 else 0), al)
        glow(c, x1, y1, 260 * (1 + .1 * math.sin(t * 20)), TC[5], .9 * q)
    when(c, t, 9); vignette(c, .45)
def s_pack5(c, t, u, d):
    a = A('n5l', 14) - .02; fall = clamp((t - a) / .22) ** 2; land = t - a - .22; sq = math.exp(-land / .10) * math.cos(land * 30) if land > 0 else 0; sh = 7 * math.exp(-land / .12) if land > 0 else 0; y = lerp(290, 962, fall); v = flash(5, t, 'flip'); k = ease(ramp(t, Z('n5l', 15) - .12, Z('n5l', 15) + .24)); wk = ease(ramp(t, a + .30, Z('n5l', 15) + .10))
    incab5(c, t, 830, 690, 1.42, fl=0, fire=.46, dark=.36, holes=((820, 940, 640, .95, .8), (860, 540, 520, .95, .9 * v)), radio=0, lamp=v, dy=sh * noise(t * 9), shadow=lambda c: bigshade(c, t, 1130, 800, 1.0, 1 - fall), actors=lambda c: (bluepack(c, 440, y, 270, max(0, sq)) if fall > 0 else None, tinyboots(c, lerp(690, 1150, wk), 968, 112, t, 1 if wk < .98 else -1, 1.0 if 0 < wk < 1 else 0), [(c.arc(440 + sg * (120 + 160 * land), 958 - 20 * land, 22 * (1 - land * 1.6), 0, 2 * math.pi), fillc(c, 'B9C2E6', .5 * (1 - land * 1.6))) for sg in (-1, 1)] if 0 < land < .6 else None), front=lambda c: mitten5(c, lerp(1230, 992, k), lerp(1150, 520, k), 100, -.50, 1, 900) if k > .01 else None)
    when(c, t, 9); vignette(c, .45)
# ---------------- two lights ----------------
def twolights(c, t, z=.84, cx=1240, cy=700, mine=1.0, five=1.0, fire=1.0, fl5=0.0, fl3=0.0, tod='red5'):
    with vlook(c, cx, cy, z): valley(c, t, tod, here=(5,) if five > 0 else (), fl=lambda n: fl5 if n == 5 else 0, fire=fire, steady=five); summit(c, 1200, 1268, 330, tod, 5, False, 300); tower(c, 1200, 1274, 560, t, tod, lit=mine, fl=fl3)
def s_aslong(c, t, u, d):
    a, b = A('n5m', 4), A('n5m', 16); p5 = .5 + .5 * math.sin(t * 5); on3 = t < A('n5m', 11); z, cx, cy = .84 + .02 * u / d, 1330, 720; S = lambda x, y: ((x - cx) * z + 960, (y - cy) * z + 540)
    twolights(c, t, z, cx, cy, 1, 1, 1.0, .75 if not on3 else .35, .75 if on3 else .25); p, q = S(1200, 1274 - 560 * .77), S(*lampspot(5)); k = ease(ramp(t, A('n5m', 4), A('n5m', 7)))
    n = 26; [(lambda v: (c.arc(lerp(p[0], q[0], v), lerp(p[1], q[1], v) - 150 * math.sin(math.pi * v), 6 + 2 * math.sin(t * 6 - i * .7), 0, 2 * math.pi), fillc(c, mix(TC[3], TC[5], v), .9)))(i / n) for i in range(1, int(n * k))]
    for (x, y), nn, a0 in ((q, 5, A('n5m', 8)), (p, 3, A('n5m', 19))):
        if t > a0 - .05: kk = out_back((t - a0 + .05) / .25, 1.8); c.save(); c.translate(x + (-250 if nn == 5 else 250), y - (70 if nn == 5 else 70)); c.scale(kk, kk); w = tw('NOT LEAVING', 44) + 56; rr(c, -w / 2, -40, w, 78, 28); fill_stroke(c, TC[nn], 9); text(c, 'NOT LEAVING', 0, 16, 44, INK); c.restore()
    ash3(c, t, .7, True, 30); vignette(c, .45)
def s_house(c, t, u, d):
    """A house in the smoke with its lights on, and the people who can find it because of that."""
    k = ease(ramp(t, A('n5n', 9) - .3, A('n5n', 12) + .2)); vgrad(c, [(0, '5A3A34'), (.7, '9C6448'), (1, '6A4438')]); glow(c, 200, 300, 900, rgb('FF7A2E'), .35 * flick(t))
    with Look(c, CX, 540, 1.0 + .05 * u / d):
        [tpine(c, x, 860, s_, mix(rgb('3A2628'), rgb('9C6448'), .35)) for x, s_ in ((140, 560), (330, 420), (1580, 500), (1790, 620))]; c.rectangle(-100, 806, W + 200, 440); fillc(c, '4A3230'); on = [ease((t - A('n5n', 4) - i * .16) / .12) for i in range(5)]
        rr(c, 620, 470, 620, 380, 8); fill_stroke(c, rgb('7E8FA8'), 13); poly(c, [(570, 486), (930, 250), (1290, 486)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('5A3A48'), 14)
        for i, (x, y, w_, h_) in enumerate(((680, 540, 130, 130), (1050, 540, 130, 130), (880, 345, 100, 90), (680, 700, 130, 110))): glow(c, x + w_ / 2, y + h_ / 2, 230, SUN, .75 * on[i]); rr(c, x, y, w_, h_, 5); fill_stroke(c, mix(rgb('2A2A44'), rgb('FFDC8A'), on[i]), 11); line(c, [(x + w_ / 2, y), (x + w_ / 2, y + h_)], 7, INK); line(c, [(x, y + h_ / 2), (x + w_, y + h_ / 2)], 7, INK)
        rr(c, 880, 620, 124, 230, 6); fill_stroke(c, rgb('B8434C'), 11); c.arc(980, 740, 8, 0, 2 * math.pi); fillc(c, SUN); glow(c, 1060, 640, 260, SUN, .85 * on[4]); c.arc(1040, 640, 15, 0, 2 * math.pi); fill_stroke(c, mix(rgb('55608F'), PAPER, on[4]), 6)
        if k > .01: x = lerp(2500, 1560, k); poly(c, [(x - 330, 780), (x - 1150, 620), (x - 1150, 960)]); fillc(c, (1, 1, .85), .16); assets_fire.truck19(c, x, 945, 760, t, .95, 1, -1)
        for i in range(9): v = (i / 9 + t * .035) % 1; oval(c, -400 + 2800 * v, 380 + 60 * i % 480 + 40 * math.sin(i * 2), 520, 105); fillc(c, 'B98A66', .26)
    if t > A('n5n', 11) - .05: tick_3(c, 930, 180, 66, out_back((t - A('n5n', 11) + .05) / .22, 2.2))
    fact_tag(c, t, A('n5n', 3), A('n5n', 16) - .1, 'CAL FIRE'); ash3(c, t, .6, True, 20); vignette(c, .42)
def s_onething(c, t, u, d):
    v = .85 + .15 * math.sin(t * 5); outlook(c, t, v, mood='sad', look=(.6, .1), tod='red5', room=.16, z=1.05 + .06 * u / d, cy=600, grime=.5, over=lambda c: glow(c, 0, 760, 620, rgb('FF6A2A'), .35 * flick(t)), hand=.4)
    for i in range(4):
        if t > A('n5n', 23 + i) - .06: w = ("I'M", 'STILL', 'UP', 'HERE')[i]; x, y = ((1180, 190), (1450, 190), (1240, 330), (1480, 330))[i]; stamp(c, w, x, y, 132, t - A('n5n', 23 + i) + .06, SUN, (-.04, .02, -.02, .04)[i])
    vignette(c, .42)
T_OFF = A('n5o', 12) + .04
def s_off(c, t, u, d):
    k = ease(ramp(t, A('n5o', 9) - .35, A('n5o', 11))); on = 1 if t < T_OFF else 0; z = 1.10 + .22 * ease(u / d)
    outlook(c, t, .92 * on, mood='sad', look=(.75, .25), tod='red5', room=.12 * on, z=z, cx=900, cy=560, hand=.4 + .8 * k, dim_=0 if on else .84, grime=.4 * on); vignette(c, .5)
def s_black(c, t, u, d): twolights(c, t, .88, 1330, 680, 0, 1, 1.0, .5 + .10 * math.sin(t * 3)); night(c, .18); ash3(c, t, .5, True, 20); vignette(c, .55)
def s_come(c, t, u, d):
    outlook(c, t, 0, mood='scared', look=(.85, -.12), tod='red5', room=.04, z=1.62 + .10 * u / d, cx=740, cy=520, lampon=False, dim_=.60, ref=(TC[5], .55 + .10 * math.sin(t * 3)), hx=720, hy=520, r=235, spark=.7); vignette(c, .55)
def s_lastok(c, t, u, d):
    """Five says OK. For the first time in three nights it really is OK. Then the light goes out, and the camera finds nothing left to look at."""
    v = flash(5, t, 'last'); b = sig('last', 5); h = 0 if t >= T_OUT else 1; q = ease(ramp(t, T_OUT + .45, S0('n5r') + .1)); z = lerp(1.62 + .10 * ease(u / 4.0), .84, q)
    with vlook(c, lerp(2010, 1240, q), lerp(470, 700, q), z):
        valley(c, t, 'red5', here=(5,) if h else (), fl=lambda n: v if n == 5 else 0, fire=1.0, steady=h * .9)
        if q > 0: summit(c, 1200, 1268, 330, 'red5', 5, False, 300); tower(c, 1200, 1274, 560, t, 'red5', lit=0)
    night(c, .22 * q)
    if t < T_OUT + .25: glyphs(c, t, b, CX, 820, 44, lab=True, a=1 - ease((t - T_OUT) / .25) if t >= T_OUT else 1)
    ash3(c, t, .4, True, 16); vignette(c, .53)
# ---------------- the way down ----------------
def s_steps5(c, t, u, d):
    k = u / d; v = lerp(.96, .04, ease(k)); n = int(111 * (1 - v) / .96) if v > .05 else 111; pf = t * 15
    climb(c, t, v, 'red5', lit=0, who=lambda c, x, y, sg: stairman(c, x, y, sg, pf, hands=((-.16, .12), (.24, .02)), lean=-.08 * sg, mood='calm', blink=1), lead=40); night(c, .50, ((960, 640, 420, .95, .5),)); glow(c, 0, 1000, 900, rgb('FF6A2A'), .30 * flick(t)); ash3(c, t, .7, True, 28)
    counter(c, min(111, n), 1 + (.12 if n >= 111 and u > d - .3 else 0), lab='COUNTING'); vignette(c, .48)
def s_rocks5(c, t, u, d):
    x = lerp(1050, 1500, u / d); pf = t * 7; rockway(c, t, x + 80, 1.05, 'red5', lambda c: hemask(c, x, slope_y(x) + 14, 330, feet=((-.17 - .05 * math.sin(pf), -.05), (.13 + .05 * math.sin(pf), .07)), hands=((-.24, .02 + .05 * math.sin(pf)), (.24, .10)), lean=.10, mood='scared', look=(.6, .6)), 1, sparks=.8); vignette(c, .45)
def s_bare(c, t, u, d):
    x = lerp(1600, 1680, u / d); rockway(c, t, 1540, .92, 'red5', lambda c: hemask(c, x, slope_y(x) + 10, 330, feet=((-.16, -.04), (.14, .06)), hands=((-.24, .0), (.24, .08)), lean=.10, mood='calm', look=(.8, .4)), 2, sparks=.5, dy=-20)
    g = cairo.LinearGradient(0, 860, 0, 1080); g.add_color_stop_rgb(0, *rgb('C8602E')); g.add_color_stop_rgb(1, *rgb('2A1424')); c.new_path(); c.move_to(1240, 1090); c.curve_to(1360, 930, 1580, 850, 1940, 832); c.line_to(1940, 1090); c.close_path(); c.set_source(g); c.fill(); [line(c, [(1480 + i * 71 % 330, 878 + i * 21), (1590 + i * 71 % 330, 878 + i * 21)], 5, rgb('FFB46A'), .55) for i in range(9)]
    for w, x_, y_, a in (('BARE STONE', 560, 330, A('n5s', 16)), ('WATER', 1640, 730, A('n5s', 20))):
        if t > a - .08: k = out_back((t - a + .08) / .25, 1.7); c.save(); c.translate(x_, y_); c.scale(k, k); ww = tw(w, 62) + 84; rr(c, -ww / 2, -52, ww, 100, 36); fill_stroke(c, PAPER, 11); text(c, w, 0, 20, 62, INK); c.restore()
    fact_tag(c, t, A('n5s', 10), S1('n5s') + .2, 'NATIONAL WEATHER SERVICE', y=880); vignette(c, .42)
def s_trees5(c, t, u, d):
    T_ = [A('n5s2', i) - .05 for i in (6, 7, 8)]; T_ += [T_[-1] + .42 + i * .11 for i in range(14)]; n = sum(t > q for q in T_); lk = t > T_[0] and t < A('n5s2', 9); fr = max([math.exp(-(t - q) / .12) for q in T_ if t > q] + [0])
    with Look(c, CX, 540, 1.0):
        rockway(c, t, 1180, 1.10 - .10 * ease(u / d), 'red5', lambda c: hemask(c, 1260, slope_y(1260) + 14, 330, lk, feet=((-.17, -.05), (.13, .07)) if not lk else None, hands=((-.24, .02), (.24, .10)), lean=.10, mood='shock' if lk else 'scared', look=(.8, -.5) if lk else (.7, .4)), n, sparks=1.0, dy=-90, first=19, per=1)
    for i in range(3):
        if T_[i] < t < T_[i] + .55: q = t - T_[i]; text(c, str(i + 1), 330 + i * 130, 250, 150 * (1 + .4 * math.exp(-q / .06)), EMBER, stroke=20)
    wash(c, rgb('FF8A3A'), .10 * fr); vignette(c, .45)
def s_sparks5(c, t, u, d):
    """Straight up: a river of sparks."""
    vgrad(c, [(0, '0A0716'), (1, '3A1626')]); R = random.Random(6); [(glow(c, x, y, r * 4.5, rgb('FF7A2E'), .5), c.save(), c.translate(x, y), c.rotate(-.18), rr(c, -r * (1 + 2.2 * k), -r * .5, r * (2 + 4.4 * k), r, r * .5), fillc(c, 'FFD98A'), c.restore()) for i in range(120) for k in [R.uniform(.4, 1.4)] for r in [4.5 * k] for y in [120 + 620 * R.random() + 36 * math.sin(t * 1.4 + i)] for x in [(R.uniform(0, 2300) + t * 760 * k) % 2300 - 190]]
    [tpine(c, q, 1130, s_, rgb('0A0612')) for q, s_ in ((60, 620), (260, 470), (1720, 520), (1880, 660))]; hemask(c, 960, 1130, 470, mood='scared', look=(.4, -1), tilt=-.16, hands=((-.20, -.02), (.22, -.06)))
    if t > A('n5t', 10) - .05: stamp(c, 'MILES', 1450, 330, 170, t - A('n5t', 10) + .05, SUN, -.05)
    fact_tag(c, t, A('n5t', 6), A('n5t', 11), 'U.S. FIRE ADMINISTRATION'); vignette(c, .45)
def s_wet(c, t, u, d):
    a = A('n5t', 18) - .1; k = clamp((t - a) / .16); v = t - a - .16; vgrad(c, [(0, '3A1626'), (.45, '8A3A26'), (.46, 'B8582E'), (1, '2A1424')]); [line(c, [(R_.uniform(0, W), 560 + i * 26), (R_.uniform(0, W), 560 + i * 26)], 5, rgb('FFB46A'), .25) for i in range(18) for R_ in [random.Random(i)]]
    oval(c, 200, 1000, 900, 170); fillc(c, '4A2A30'); R = random.Random(2); [(oval(c, R.uniform(-100, 900), R.uniform(880, 1080), R.uniform(16, 46), R.uniform(8, 20)), fillc(c, R.choice(('7A4A48', '5E3640')))) for _ in range(40)]
    if v > 0: [(c.save(), c.translate(1130, 850), c.scale(1, .28), c.arc(0, 0, 110 + 620 * q, 0, 2 * math.pi), c.restore(), c.set_source_rgba(1, .85, .7, .75 * (1 - q)), c.set_line_width(12), c.stroke()) for q in ((v * .7) % 1, (v * .7 + .33) % 1, (v * .7 + .66) % 1) if q < v * .7 + .01]
    for i, (x, y) in enumerate(((700, 840), (lerp(980, 1130, k), lerp(560, 850, k)))): c.save(); c.translate(x, y); c.scale(280, 280); line(c, [(-.10, -.55), (-.26, -4.4)], .46, INK); line(c, [(-.10, -.55), (-.26, -4.4)], .34, rgb('2B2F5C')); c.new_path(); c.move_to(-.34, -.62); c.line_to(.12, -.62); c.line_to(.13, -.18); c.curve_to(.32, -.14, .56, -.10, .56, .06); c.line_to(-.34, .06); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, EMBER, .055); rr(c, -.38, -.78, .54, .20, .08); fill_stroke(c, PAPER, .045); rr(c, -.36, .02, .94, .09, .03); fill_stroke(c, INK, .02); c.restore()
    if v > 0:
        for i in range(16): an = -math.pi * (i + .5) / 16; q = v * 1.5; x, y = 1130 + math.cos(an) * 520 * q, 850 + math.sin(an) * 620 * q + 900 * q * q; r = 17 * (1 - q * .8); (c.arc(x, y, max(1, r), 0, 2 * math.pi), fillc(c, 'FFD9B0', .9)) if y < 900 else None
        c.save(); c.rectangle(860, 850, 560, 60); c.clip(); oval(c, 1120, 872, 190, 26); fillc(c, 'C8683A', .85); c.restore()
    vignette(c, .45)

# ---------------- the other shore ----------------
def beach(c, t, x, y, s, on=0.0, mood='calm', look=(.9, -.1), tilt=0.0, blink=0.0, tor=True, mask=True, arm=None):
    """Him at the water's edge, sitting, a flashlight in his hand."""
    r = sit(c, x, y, s, t, mood=mood, look=look, tilt=tilt, blink=blink, hug=.4); hd = r['head']; (n95(c, *hd, r['r']) if mask else None)
    if tor: hx, hy = x + s * .50, y - s * .44; line(c, [(x + s * .22, y - s * .40), (x + s * .36, y - s * .26), (hx, hy)], s * .135, INK); line(c, [(x + s * .22, y - s * .40), (x + s * .36, y - s * .26), (hx, hy)], s * .09, TEAL); torch3(c, hx + s * .05, hy, s * .42, 1.15, on); c.arc(hx, hy, s * .062, 0, 2 * math.pi); fill_stroke(c, EMBER, s * .024)
    if on > .02: a = -.42; poly(c, [(x + s * .72, y - s * .52), (x + s * 5, y - s * 2.6), (x + s * 5, y - s * 1.3)]); grad(c, x + s * .7, 0, x + s * 4.6, 0, ((0, (1, 1, .85), .42 * on), (1, (1, 1, .85), 0))); c.fill()
def nothing(c, t, a, x, y):
    if a - .08 < t < a + 1.0: k = out_back((t - a + .08) / .22, 1.7); c.save(); c.translate(x, y); c.scale(k, k); rr(c, -200, -62, 400, 120, 44); c.set_source_rgba(*INK, .86); c.fill(); text(c, 'NOTHING', 0, 22, 70, PAPER); c.restore()
def s_shore1(c, t, u, d):
    k = ease(u / d); v = flash(3, t, 'n6'); lakeside(c, t, 'red5', lerp(1050, 1190, k), 660, 1.02 + .12 * k, firel=1.0, who=lambda c: beach(c, t, 760, 1062, 330, v, 'tired' if t < A('n6a', 5) else 'calm')); nothing(c, t, A('n6a', 12), 1450, 470); vignette(c, .5)
def s_torch1(c, t, u, d):
    v = flash(3, t, 'n6'); lakeside(c, t, 'red5', 1090, 850, 1.72 + .10 * u / d, firel=.9, who=lambda c: beach(c, t, 830, 1062, 330, v, 'scared' if t < A('n6a', 14) else 'sad')); nothing(c, t, A('n6a', 14), 1420, 330); vignette(c, .5)
def s_vigil(c, t, u, d):
    p = ramp(u, 0, d); v = 1 if int(u * 5) % 2 == 0 else 0; hr = int(lerp(11, 16, p)); lab = f'{(hr - 1) % 12 + 1}:00'
    lakeside(c, t * 3, 'red5', 1100, 660, 1.06, firel=1 - .5 * p, who=lambda c: beach(c, t, 760, 1062, 330, v * .9, 'tired' if p > .4 else 'calm', blink=1 if p > .5 and (u % 1.0) < .16 else 0, tilt=.08 * math.sin(u * 2.4) * p))
    q = (lerp(11, 16, p) % 1); z = 1 + .15 * math.exp(-q / .08); bigclock(c, lab, 'PM' if hr < 12 else 'AM', 1500, 240, z); vignette(c, .5)
def s_dies(c, t, u, d):
    k = ramp(t, A('n6b', 13), Z('n6b', 14) + .15); v = (1 - k) * (.55 + .45 * (math.sin(t * 31) > -.3)) if k < 1 else 0; vgrad(c, [(0, '12102A'), (1, '3A2030')]); stars(c, W, 700, 120, 4, .8); glow(c, 960, 1100, 800, rgb('B8582E'), .25)
    bust(c, 700, 470, 215, t, mood='tired' if k < 1 else 'sad', look=(.9, .3), halo=False, hands=((-1.0, 3.2), None), pack=True); n95(c, 700, 470, 215); torch3(c, 1210, 640, 430, .85, v); hx, hy = 1160, 690; line(c, [(890, 1010), (1040, 960), (hx, hy)], 130, INK); line(c, [(890, 1010), (1040, 960), (hx, hy)], 92, TEAL); c.arc(hx, hy, 66, 0, 2 * math.pi); fill_stroke(c, EMBER, 19); rr(c, hx - 20, hy - 76, 108, 48, 24); fill_stroke(c, EMBER, 15)
    if v > .02: poly(c, [(1440, 470), (2300, 40), (2300, 640)]); grad(c, 1440, 0, 2100, 0, ((0, (1, 1, .85), .5 * v), (1, (1, 1, .85), 0))); c.fill()
    vignette(c, .5)
def s_sunrise(c, t, u, d):
    k = ease(ramp(u, .2, d + .3)); lakeside(c, t, 'dawn', lerp(980, 900, k), 655, 1.06, firel=0, sun=k, who=lambda c: beach(c, t, 1240, 1062, 330, 0, 'tired' if u < 1.1 else 'calm', look=(-.9, -.3), tor=False, mask=False)); wash(c, (.10, .08, .24), .45 * (1 - ease(u / 1.1))); vignette(c, .32)
def dawnbg(c, t, x=300, r=1.0): vgrad(c, [(0, '3C4796'), (.40, 'B8609C'), (.72, 'FF9C6C'), (1, 'FFE6A6')]); glow(c, x, 640, 900 * r, rgb('FFE9A8'), .75); c.arc(x, 640, 90 * r, 0, 2 * math.pi); fillc(c, 'FFF6D8')
def s_mirror6(c, t, u, d):
    k = ease(ramp(t, A('n6c', 8) - .1, A('n6c', 10) + .25)); hole = ease(ramp(t, A('n6c', 12), A('n6c', 13) + .2)); dawnbg(c, t); bust(c, 1000, 430, 215, t, mood='calm' if k < 1 else 'happy', look=(0, .9) if k < .6 else (0, .35), halo=False, hands=(None, None)); y = lerp(1300, 760, out_back(k, 1.1)); handmirror(c, 1000, y, lerp(330, 380, hole), .03 * math.sin(t * 2), shine=.30 * hole * (.6 + .4 * math.sin(t * 5)))
    for sg in (-1, 1): c.save(); c.translate(1000 + sg * 205, y + 40); c.rotate(-sg * .3); rr(c, -50, -58, 100, 116, 44); fill_stroke(c, EMBER, 17); rr(c, -58, 48, 116, 52, 22); fill_stroke(c, PAPER, 14); rr(c, -50, 90, 100, 600, 40); fill_stroke(c, TEAL, 17); c.restore()
    vignette(c, .3)
def oldlook(c, x, y, s, t, face=1, flash_=0.0):
    """A lookout from 1915: big hat, big moustache, a mirror on a stick."""
    c.save(); c.translate(x, y); c.scale(face * s / 100, s / 100); K, P_ = rgb('6A4A2E'), rgb('E8D2A2'); rr(c, -17, -62, 34, 60, 12); fill_stroke(c, rgb('9A7448'), 4); [line(c, [(q, -6), (q * 1.1, 34)], 11, INK) for q in (-8, 8)]; c.arc(0, -80, 19, 0, 2 * math.pi); fill_stroke(c, P_, 4); oval(c, 0, -94, 34, 6); fill_stroke(c, K, 4); rr(c, -17, -118, 34, 26, 8); fill_stroke(c, K, 4); [(c.new_path(), c.move_to(0, -73), c.curve_to(q * 8, -79, q * 16, -72, q * 21, -78), c.set_source_rgb(*K), c.set_line_width(5.4), c.stroke()) for q in (-1, 1)]; [(c.arc(q, -84, 2.3, 0, 2 * math.pi), fillc(c, INK)) for q in (-6, 7)]
    line(c, [(12, -48), (34, -40), (46, -58)], 9, INK); line(c, [(12, -48), (34, -40), (46, -58)], 5, rgb('9A7448')); c.save(); c.translate(50, -72); c.rotate(-.3); rr(c, -13, -13, 26, 26, 3); fill_stroke(c, mix(rgb('CDBB90'), (1, 1, 1), flash_), 3.6); c.restore(); c.restore()
    if flash_ > .02: gx, gy = x + face * s * .50, y - s * .72; glow(c, gx, gy, s * 1.6, rgb('FFF6D0'), .9 * flash_); [line(c, [(gx, gy), (gx + math.cos(a) * s * 1.1 * flash_, gy + math.sin(a) * s * 1.1 * flash_)], 7, (1, 1, .9), .9 * flash_) for a in (.4, 1.97, 3.54, 5.11)]
def s_first(c, t, u, d):
    """How the first ones did it."""
    vgrad(c, [(0, 'C9A36A'), (1, 'EBD6A4')]); glow(c, 960, 160, 620, rgb('FFF3CC'), .9); c.arc(960, 150, 64, 0, 2 * math.pi); fillc(c, 'FFFBE8'); A_, B_ = max(0, math.sin(t * 9)) ** .5 * (int(t / .9) % 2 == 0), max(0, math.sin(t * 9 + 1)) ** .5 * (int(t / .9) % 2 == 1)
    with Look(c, CX, 540, 1.0 + .05 * u / d):
        for (ax, ay, xl, xr, by, sd), cols in (((960, 520, 500, 1420, 900, 3), ('B08E58', '9A7846')), ((330, 560, -300, 900, 1120, 7), ('8E6C40', '785A34')), ((1610, 520, 1060, 2300, 1120, 9), ('8E6C40', '785A34'))): l, r = mount(c, ax, ay, xl, xr, by, *cols, 'C9A36A', sd, 40, 8); woodland(c, l, r, ay, by, ('785A34', '5E4628'), sd, 260, 26, 60, .35)
        c.rectangle(-200, 1000, W + 400, 300); fillc(c, '5E4628'); oldlook(c, 330, 530, 210, t, 1, A_); oldlook(c, 1610, 490, 210, t + 1, -1, B_); p, q = (435, 378), (1505, 338); v = A_ if A_ > B_ else -B_
        if abs(v) > .05: [line(c, [p, q], w, rgb('FFFBE0'), al * abs(v)) for w, al in ((34, .20), (10, .55), (4, .9))]
    c.set_source_rgba(.35, .22, .08, .10); c.paint()
    if t > A('n6c', 19) - .1: k = out_back((t - A('n6c', 19) + .1) / .25, 1.6); c.save(); c.translate(960, 330); c.scale(k, k); c.rotate(-.05); rr(c, -170, -66, 340, 132, 14); c.set_source_rgb(*rgb('6A4A2E')); c.set_line_width(11); c.stroke(); text(c, '1915', 0, 40, 112, rgb('6A4A2E')); c.restore()
    if t > A('n6c', 28) - .05: stamp(c, 'MILES', 960, 640, 130, t - A('n6c', 28) + .05, rgb('FFF3CC'), -.03, rgb('4A3018'))
    fact_tag(c, t, A('n6c', 18), A('n6c', 29), 'U.S. FOREST SERVICE HISTORY'); vignette(c, .5, (.20, .12, .04))
def s_onlysun(c, t, u, d):
    k = ease(ramp(t, A('n6c', 31) - .1, A('n6c', 33) + .15)); dawnbg(c, t, 420, 1.3); a = math.atan2(-60, -900); handmirror(c, 1330, 600, 460, -.10 + .10 * k, shine=.8 * k)
    [line(c, [(560, 640), (lerp(560, 1240, k), lerp(640, 604, k))], w, rgb('FFF6D0'), al) for w, al in ((80, .18), (34, .4), (12, .9))] if k > .02 else None; hx = 1330; [(c.save(), c.translate(hx + sg * 255, 700), c.rotate(-sg * .25), rr(c, -56, -64, 112, 128, 50), fill_stroke(c, EMBER, 19), rr(c, -64, 52, 128, 58, 24), fill_stroke(c, PAPER, 16), rr(c, -56, 100, 112, 600, 44), fill_stroke(c, TEAL, 19), c.restore()) for sg in (-1, 1)]; vignette(c, .28)
def s_make(c, t, u, d):
    k = ease(u / d); dawnbg(c, t, 260, 1.15); mk = t > A('n6d', 7) - .15; bust(c, 1000, 520, 285 + 25 * k, t, mood='happy' if mk else 'calm', look=(-.3, .1) if not mk else (0, 0), halo=False, hands=((-1.0, 3.2), (1.0, 3.2)), tilt=-.05 * mk)
    vignette(c, .28)
def s_flashm(c, t, u, d):
    v = flash(3, t, 'mir'); b = sig('mir', 3)
    def who(c): r = sit(c, 1180, 1070, 360, t, mood='calm', look=(.6, -.1), hug=.3); hx, hy = 1390, 810; line(c, [(1262, 910), (1330, 940), (hx, hy + 40)], 48, INK); line(c, [(1262, 910), (1330, 940), (hx, hy + 40)], 32, TEAL); handmirror(c, hx, hy - 10, 118, .18, shine=v); c.arc(hx, hy + 46, 22, 0, 2 * math.pi); fill_stroke(c, EMBER, 8)
    lakeside(c, t, 'dawn', 1080, 650, 1.10 + .03 * u / d, firel=0, sun=1, who=who); [line(c, [(1320, 700), (2000, 240 + i * 70)], 10, (1, 1, .92), .22 * v) for i in range(5)]; wash(c, (1, 1, .9), .16 * v); glyphs(c, t, b, 560, 760, 32, lab=True); vignette(c, .28)
def s_reply(c, t, u, d):
    """The far shore. Nothing. Nothing. And then something."""
    v = flash(5, t, 'mir'); b = sig('mir', 5); lakeside(c, t, 'dawn', 1500, 470, 1.48 + .16 * ease(u / d), five=v, firel=0, sun=1, near=False); wash(c, (1, 1, .95), .10 * v); glyphs(c, t, b, CX, 850, 46, lab=True, col=rgb('BFE4FF')); vignette(c, .3)
def s_joy(c, t, u, d):
    h = abs(math.sin(u * 7.5)); lakeside(c, t, 'dawn', 1080, 660, 1.12, firel=0, sun=1, who=lambda c: (he(c, 1180, 1070 - 90 * h, 430, mood='laugh', talk=.8, hands=((-.26, -.24), (.28, -.26)), feet=((-.12, .02 * h), (.12, -.04 * h))), handmirror(c, 1180 + 430 * .28, 1070 - 90 * h - 430 * .56 - 430 * .26, 84, .3, shine=.7), [(c.save(), c.translate(1180, 1085), c.scale(1, .22), c.arc(0, 0, 90 + 240 * q, 0, 2 * math.pi), c.restore(), c.set_source_rgba(1, 1, 1, .7 * (1 - q)), c.set_line_width(8), c.stroke()) for q in ((u * 1.4) % 1, (u * 1.4 + .5) % 1)])); vignette(c, .28)

# ---------------- nine o'clock ----------------
HIS, HERS = (3, 1), (3, 2)      # his cot and the one next to it
def himcot(c, t, mood='calm', look=(0, 0), blink=0.0, sit_=0.0, up=0.0):
    x, y, w = cotpos(*HIS); cot(c, x, y, w, t, None if sit_ > .5 else (lambda c, hx, hy, r: head(c, hx, hy + r * .1, r * 1.32, mood=mood, look=look, blink=blink, halo=False)), 'F0562F', 'FFD98A', '9AA6CF')
    if sit_ > .5: c.save(); c.rectangle(x - w, y - w * 3, w * 3, w * 2.67); c.clip(); bust(c, x + w * .30, y - w * .66, w * .125, t, mood=mood, look=look, blink=blink, halo=False, pack=False, hands=((-1.0, 3.2), (1.0, 3.2))); c.restore()
def hercot(c, t, lump=True):
    x, y, w = cotpos(*HERS); cot(c, x, y, w, t, None, '4E7A55', '8FBF94', '9AA6CF'); (rr(c, x + w * .04, y - w * .42, w * .20, w * .11, w * .05), fill_stroke(c, rgb('E9ECFF'), w * .012)) if 0 else None
def s_gym1(c, t, u, d): gym(c, t, 1, 1.02 + .10 * ease(u / d), lerp(860, 960, u / d), 520, skip=(HIS, HERS), awake=lambda r, i: (r * 7 + i * 3) % 4 == 0, clock_='8:40', extra=lambda c: (himcot(c, t, 'tired', (.5, 0)), hercot(c, t))); vignette(c, .3)
def s_bath(c, t, u, d):
    k = ease(u / d); gym(c, t, 1, 1.9 + .35 * k, 1560, 430, skip=(HIS, HERS), clock_='8:47', sign=1); bust(c, 520, 640, 185, t, mood='happy', look=(.9, -.3), halo=False, hands=((-.80, 1.25), (.80, 1.25)), bends=(-1, 1), pack=False); [(lambda q: (c.new_path(), c.arc(520 + sg * 90, 660 + 120 * q, 10 * (1 - q * .5), 0, 2 * math.pi), fillc(c, '8FD0FF', 1 - q)))((t * 1.1 + sg * .25) % 1) for sg in (-1, 1)]; vignette(c, .32)
def s_lightsoff(c, t, u, d):
    T_ = [A('n7b', 3) + .1, A('n7b', 5) - .02, A('n7b', 7) - .05]; on = 1 - sum(t > q for q in T_) / 3; gym(c, t, on, 1.004, 960, 540, skip=(HIS, HERS), clock_='9:00', sign=1, extra=lambda c: (himcot(c, t, 'calm', (0, -.8)), hercot(c, t))); vignette(c, .35)
def s_awake(c, t, u, d):
    k = out_back((t - A('n7b', 12) + .1) / .3, 1.3) if t > A('n7b', 12) - .1 else 0; vgrad(c, [(0, '0C1030'), (1, '1A2048')]); glow(c, 1500, 300, 500, rgb('5CF08A'), .18); cot(c, 60, 1180, 1500, t, lambda c, x, y, r: head(c, x + 30, y + 20, r * 1.15, mood='calm', look=(.5, -.6), blink=1 if (t % 1.7) < .1 else 0, halo=True), 'F0562F', 'FFD98A', '9AA6CF')
    if k > 0: c.save(); c.translate(1230, 330); c.scale(k, k); c.rotate(.02); rr(c, -540, -120, 1080, 240, 22); fill_stroke(c, rgb('2E6B66'), 15); text(c, RULE[0], 0, -18, 74, rgb('FFF3D6'), track=1); text(c, RULE[1], 0, 76, 72, rgb('FFF3D6')); c.restore()
    vignette(c, .48)
def lying(c, t, x, y, r, look, mood='calm', blink=0.0): head(c, x, y, r, mood=mood, look=look, blink=blink, halo=True)
def s_sit7(c, t, u, d):
    look = (1.1 * math.sin(u * 2.0 - .6), -.05); gymback(c, t, .66, 1.55, 960 + 40 * math.sin(u), 500); bust(c, 960, 560, 195, t, mood='calm', look=look, halo=True, pack=False)
    for i, n in enumerate((1, 2, 4, 5)):
        a = A('n7c', 1) + i * .28
        if t > a: k = out_back((t - a) / .25, 1.7); x = (260, 560, 1360, 1660)[i]; y = 300 + 14 * math.sin(t * 2 + i); c.arc(x, y, 92 * k, 0, 2 * math.pi); fill_stroke(c, mix(TC[n], INK, .25), 13); text(c, '?', x, y + 50, 146 * k, INK)
    vignette(c, .45)
def s_point(c, t, u, d):
    k = ease(ramp(t, A('n7c', 12) - .1, A('n7c', 14) + .2)); gymback(c, t, .66, 1.55, 940, 480); bust(c, 860, 600, 195, t, mood='calm', look=(.4, -1.0 * k), halo=True, pack=False, hands=((-1.0, 3.2), (1.75, lerp(2.4, .1, k)))); torch3(c, 860 + 195 * 1.86, 600 + 195 * lerp(2.4, .1, k) - 60, 260, .06, 0); hx, hy = 860 + 195 * 1.80, 600 + 195 * lerp(2.4, .1, k); c.arc(hx, hy, 52, 0, 2 * math.pi); fill_stroke(c, EMBER, 17); vignette(c, .45)
def s_spot(c, t, u, d):
    v = flash(3, t, 'n7'); ceiling(c, t, v); glyphs(c, t, sig('n7', 3), CX, 860, 38, lab=True); vignette(c, .45)
def face7(n, at, z=1.0):
    """A light somewhere in the dark, and then the face behind it."""
    def f(c, t, u, d):
        v = flash(n, t, 'n7'); b = sig('n7', n); k = ease((t - at()) / .25) if t > at() else 0; lv = max(v, .62 * k); gymback(c, t, .74, 1.6, 960, 470); r = {1: 190, 2: 172, 4: 178}[n]; x, y = 760, 470 if n != 4 else 500
        poly(c, [(1262, 610), (1318, 610), (1560, -40), (1020, -40)]); grad(c, 0, 610, 0, 0, ((0, TC[n], .55 * v), (1, TC[n], .10 * v))); c.fill()
        c.push_group(); person_(c, n, True, x, y, r, t, look=(.35, -.35) if t < at() + .5 else (.1, 0), mood='happy' if t > at() + .55 else 'smile'); c.save(); c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(.03, .04, .14, .93 * (1 - lv)); c.paint(); g = cairo.RadialGradient(1290, 560, 0, 1290, 560, 900); g.add_color_stop_rgba(0, *TC[n], .42 * lv); g.add_color_stop_rgba(1, *TC[n], 0); c.set_source(g); c.paint(); c.restore(); g = c.pop_group(); c.set_source(g); c.paint()
        torch3(c, 1290, 730, 330, 0, v, TC[n]); c.arc(1290, 760, 46, 0, 2 * math.pi); fill_stroke(c, mix(rgb({1: 'D79A72', 2: 'C98A66', 4: '8A5A44'}[n]), (.03, .04, .14), .5 * (1 - lv)), 13)
        if k > 0: q = out_back((t - at()) / .25, 1.8); c.arc(1600, 330, 96 * q, 0, 2 * math.pi); fill_stroke(c, TC[n], 15); text(c, str(n), 1600, 374, 128 * q, INK)
        glyphs(c, t, b, CX, 800, 34, lab=True); vignette(c, .45)
    f.__name__ = f's_face{n}'; return f
def s_wrong7(c, t, u, d):
    vgrad(c, [(0, '141A44'), (1, '2A2E68')]); w = W / 3; sw = lambda i: A('n7g', 4) - .05 + i * .22
    for i, n in enumerate((1, 2, 4)):
        x = w * (i + .5); c.save(); c.rectangle(i * w, 0, w, H); c.clip(); glow(c, x, 760, 520, TC[n], .35); k = out_back((u - .05 - i * .1) / .3, 1.2)
        c.save(); c.translate(0, 0); cloudbubble(c, x, 290, 520, 400, None, max(.02, k), 12); (c.new_path(), c.save(), c.translate(x, 290), c.scale(215, 160), c.arc(0, 0, 1, 0, 2 * math.pi), c.restore(), c.save(), c.clip(), person_(c, n, False, x - (22 if n == 1 else 0), 272 + (30 if n == 4 else 0), 72 if n == 4 else 82, t), c.restore()) if k > .5 else None; c.restore()
        person_(c, n, True, x, 720 + 14 * math.sin(t * 3 + i), {1: 128, 2: 120, 4: 122}[n], t, mood='happy' if t > sw(i) else 'smile', look=(0, 0)); c.restore()
        if t > sw(i): cross_3(c, x, 290, 120, out_back((t - sw(i)) / .2, 2))
        if i: line(c, [(i * w, 0), (i * w, H)], 13, INK)
    vignette(c, .35)
def s_quiet7(c, t, u, d):
    k = u / d; gym(c, t, 0, 1.25, lerp(620, 1050, ease(k)), 560, skip=(HIS, HERS), extra=lambda c: (himcot(c, t, 'sad', (1.0, 0), sit_=1), hercot(c, t))); text(c, '5', 0, -100, 10, INK); q = ease((u - .5) / .4)
    if q > 0: c.arc(CX, 330, 100, 0, 2 * math.pi); c.set_source_rgba(*TC[5], .8 * q * (.6 + .4 * math.sin(t * 4))); c.set_line_width(12); c.set_dash([26, 20], t * 30); c.stroke(); c.set_dash([]); c.push_group(); text(c, '5', CX, 374, 130, TC[5]); c.pop_group_to_source(); c.paint_with_alpha(.55 * q)
    vignette(c, .5)
def nextcot(c, t, v, k, mood='smile', talk=0.0, look=(-.7, -.05), him='calm', himlook=(.8, .1), blink=0.0, hblink=0.0):
    """Two cots side by side. In the other one: a very small person with a very steady hand. k: 0 a shape under a blanket, 1 a face."""
    gymback(c, t, .72, 1.5, 960, 440); lv = max(v, .66 * k); cot(c, -260, 1150, 1180, t, None, 'F0562F', 'FFD98A', '9AA6CF'); bust(c, 380, 560, 180, t, mood=him, look=himlook, blink=hblink, halo=False, pack=False)
    c.save(); c.arc(380, 560, 178, 0, 2 * math.pi); c.clip(); g = cairo.RadialGradient(660, 520, 0, 660, 520, 460); g.add_color_stop_rgba(0, *TC[5], .55 * v); g.add_color_stop_rgba(1, *TC[5], 0); c.set_source(g); c.paint(); c.restore()
    c.push_group(); cot(c, 960, 1170, 1240, t, None, '4E7A55', '8FBF94', '9AA6CF'); person_(c, 5, True, 1340, 700, 118, t, mood=mood, talk=talk, look=look, blink=blink); c.save(); c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(.03, .04, .14, .95 * (1 - lv)); c.paint(); g = cairo.RadialGradient(1590, 560, 0, 1590, 560, 800); g.add_color_stop_rgba(0, *TC[5], .40 * lv); g.add_color_stop_rgba(1, *TC[5], 0); c.set_source(g); c.paint(); c.restore(); g = c.pop_group(); c.set_source(g); c.paint()
    poly(c, [(1570, 640), (1612, 640), (1790, -40), (1400, -40)]); grad(c, 0, 640, 0, 0, ((0, TC[5], .60 * v), (1, TC[5], .12 * v))); c.fill(); torch3(c, 1590, 740, 250, 0, v, TC[5]); c.arc(1590, 765, 36, 0, 2 * math.pi); fill_stroke(c, mix(rgb('8FD0FF'), (.03, .04, .14), .5 * (1 - lv)), 11)
def s_next7(c, t, u, d): nextcot(c, t, 0, 0, him='calm', himlook=(1.0 * ease((u - .4) / .4), 0)); vignette(c, .5)
def s_five7(c, t, u, d):
    b = sig('n7', 5); v = flash(5, t, 'n7'); a = b['t0'] + b['q'][3][0] - .1; k = ease((t - a) / .3) if t > a else 0; nextcot(c, t, v, k, 'smile', 0, (.2, -.3), 'shock' if k > .2 else 'calm', (.9, -.05)); glyphs(c, t, b, 760, 250, 40, lab=True); vignette(c, .45)
def s_talk5(c, t, u, d):
    o = L['f1']; tk = talk_amt(o, t); gn = t > A('f1', 7) - .1; gymback(c, t, .66, 1.7, 1000, 440); z = 1.0 + .06 * ease(u / d)
    with Look(c, CX, 540, z):
        torso_k = person_(c, 5, True, 1130, 470, 215, t, mood='happy' if gn and tk < .1 else 'smile', talk=tk, look=(-.8, -.05), blink=1 if t > Z('f1', 9) + .1 else 0); g = cairo.RadialGradient(1800, 300, 0, 1800, 300, 1100); g.add_color_stop_rgba(0, *TC[5], .28); g.add_color_stop_rgba(1, *TC[5], 0); c.set_source(g); c.paint()
        head(c, 330, 720, 175, mood='shock' if t < A('f1', 5) else 'happy', look=(.9, -.35), halo=False, face=True); rr(c, 60, 890, 540, 400, 120); fill_stroke(c, TEAL, 20); head(c, 330, 720, 175, mood='shock' if t < A('f1', 5) else 'happy', look=(.9, -.35), halo=False)
    vignette(c, .42)
def crowdlight(t, a0):
    R = random.Random(17); order = [(r, i) for r in range(4) for i in range(GN[r]) if (r, i) not in (HIS, HERS)]; R.shuffle(order); T_ = {}; first = [(2, 4), (3, 0), (1, 2)]; T_[first[0]] = A('n7i', 3) - .05; T_[first[1]] = A('n7i', 8) - .05; T_[first[2]] = A('n7i', 11) - .05; rest = [q for q in order if q not in first]
    for j, q in enumerate(rest): T_[q] = A('n7i', 12) + .35 + 3.4 * (j / len(rest)) ** .75
    col = {q: mix(rgb(R.choice(('FFE9B0', 'FFFFFF', 'CFE8FF', 'FFD0E8', 'D8FFD8', 'FFE27A'))), (1, 1, 1), .25) for q in order}
    def lights(r, i):
        if (r, i) not in T_: return 0, None
        u = t - T_[(r, i)]
        if u < 0: return 0, None
        b = morse('OK', .10 + .02 * ((r * 5 + i) % 4)); L_ = b[-1][1] + .6; w = u % L_; first_ = u < L_; on = any(a <= w < z for a, z, *_ in b); return (1.0 if on else (.12 if first_ else .45)), col[(r, i)]
    return lights, (lambda r, i: 1 if (r, i) in T_ and t > T_[(r, i)] - .3 else 0)
def himlights(c, t):
    himcot(c, t, 'happy', (0, 0), sit_=1); hercot(c, t); x, y, w = cotpos(*HERS); c.save(); c.rectangle(x - w, y - w * 3, w * 3, w * 2.71); c.clip(); person_(c, 5, True, x + w * .30, y - w * .53, w * .095, t, mood='happy'); c.restore()
def s_more7(c, t, u, d):
    li, aw = crowdlight(t, 0); k = ease(u / d); gym(c, t, 0, lerp(1.30, 1.06, k), lerp(1080, 960, k), lerp(500, 540, k), li, '9:06', skip=(HIS, HERS), awake=aw, extra=lambda c: himlights(c, t)); vignette(c, .45)
def s_all7(c, t, u, d):
    li, aw = crowdlight(t, 0); k = ease(u / d); gym(c, t, 0, 1.06 + .02 * k, 960, 540, li, '9:07', skip=(HIS, HERS), awake=aw, extra=lambda c: himlights(c, t), dark=.80 - .12 * k); vignette(c, .42)
def s_end(c, t, u, d):
    """From outside: a school in the dark, and every window says the same thing. Then the row of lights gets a sixth place, and it is empty."""
    li, _ = crowdlight(t, 0); b0 = A('n7j', 16) + .35; per = 4.4; k = ease(u / 6.0); on = t >= b0; q = morse('OK', .135); w = (t - b0) % per if on else 0; v = 1.0 if on and any(a <= w < z for a, z, *_ in q) else 0
    school(c, t, (lambda i: max(v, .10 + .16 * (math.sin(t * 7 + i * 2.1) > .3)) if on else .35 + .55 * (math.sin(t * (5 + i % 3) + i * 1.9) > -.2)), v if on else .35, 1.06 - .06 * k, 40 - 40 * k)
    a = A('n7j', 8) - .06; k2 = out_back((t - a) / .28, 1.6) if t > a else 0
    if k2 > 0: text(c, 'ARE YOU OK?', CX, 206, 176 * k2, PAPER, stroke=24)
    if t > A('n7j', 11) - .1: b = dict(who=3, word='OK', q=q, t0=b0 + per * math.floor(max(0, t - b0) / per), t1=0); kk = out_back((t - A('n7j', 11) + .1) / .25, 1.4); c.save(); c.translate(CX, 330); c.scale(kk, kk); c.translate(-CX, -330); glyphs(c, t if on else b0 - .05, b, CX, 330, 50, dim=.24); c.restore()
    for i in range(6):      # five lights, and a place for one more
        a = S1('n7j') + .30 + i * .13 + (.45 if i == 5 else 0)
        if t < a: continue
        kk = out_back((t - a) / .28, 2.0); x, y = 960 + (i - 2.5) * 128, 478; n = i + 1
        if i < 5: glow(c, x, y, 110, TC[n], .30 + .45 * v); c.arc(x, y, 43 * kk, 0, 2 * math.pi); fill_stroke(c, mix(TC[n], (1, 1, 1), .35 * v), 9); text(c, str(n), x, y + 20, 56 * kk, INK)
        else: p = .5 + .5 * math.sin(t * 4.2); c.arc(x, y, (46 + 3 * p) * kk, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .10 + .10 * p); c.fill_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(8); c.set_dash([20, 14], t * 16); c.stroke(); c.set_dash([]); text(c, 'YOU', x, y + 13, 36 * kk, PAPER)
        if i == 2: c.save(); c.translate(x, y - 14); c.scale(.9, .9); cap(c, 42 * kk, 6, True); c.restore()
    fade_out(c, u, d, .7); vignette(c, .35)
BT = lambda tag, n: sig(tag, n)['t0']
SHOTS_C = [(CS[5], card5), (A('n5a', 2) - .10, s_decide), (A('n5a', 20) - .15, s_down5), (S0('n5b') - .15, s_bend), (A('n5b', 13) - .10, s_hill), (A('n5b', 24) - .12, s_way1), (S0('n5c') - .20, s_boots5), (A('n5c', 14) - .12, s_wait5), (A('n5c', 24) - .10, s_clear), (S0('n5d') - .15, s_still), (A('n5d', 5) - .15, s_pencilup), (S0('n5e') - .25, s_write), (S0('n5f') - .20, s_compare), (S0('n5g') - .15, s_jacket),
           (S0('n5h') - .10, s_recall4), (A('n5h', 7) - .12, s_recall3), (S0('n5i') - .15, s_yougo), (A('n5i', 10) - .15, s_youfirst), (S0('n5j') - .20, s_side5), (A('n5j', 11) - .10, s_radio5), (A('r1', 12) - .10, s_heli5), (S0('n5k') - .15, s_door5), (A('n5k', 10) - .15, s_look5), (S0('n5l') - .20, s_lightcan), (A('n5l', 10) - .20, s_pack5),
           (S0('n5m') - .15, s_aslong), (S0('n5n') - .15, s_house), (A('n5n', 16) - .15, s_onething), (S0('n5o') - .20, s_off), (T_OFF + .55, s_black), (S0('n5p') - .15, s_come), (T_LAST - .35, s_lastok), (S0('n5r') - .10, s_steps5), (S0('n5s') - .15, s_rocks5), (A('n5s', 9) - .12, s_bare), (S0('n5s2') - .12, s_trees5), (S0('n5t') - .12, s_sparks5), (A('n5t', 11) - .15, s_wet),
           (S0('n6a') - .30, s_shore1), (A('n6a', 13) - .45, s_torch1), (S0('n6b') - .15, s_vigil), (A('n6b', 12) - .15, s_dies), (S0('n6c') - .30, s_sunrise), (A('n6c', 6) - .15, s_mirror6), (A('n6c', 16) - .12, s_first), (A('n6c', 29) - .12, s_onlysun), (S0('n6d') - .15, s_make), (T_MIR - .40, s_flashm), (BT('mir', 3) + 3.05, s_reply), (T_REP + 3.55, s_joy),
           (S0('n7a') - .45, s_gym1), (A('n7a', 13) - .15, s_bath), (S0('n7b') - .20, s_lightsoff), (A('n7b', 8) - .15, s_awake), (S0('n7c') - .15, s_sit7), (A('n7c', 10) - .15, s_point), (BT('n7', 3) - .05, s_spot), (BT('n7', 1) - .15, face7(1, lambda: A('n7d', 3) - .05)), (BT('n7', 2) - .15, face7(2, lambda: A('n7e', 5) - .05)), (BT('n7', 4) - .15, face7(4, lambda: A('n7f', 6) - .05)), (S0('n7g') - .15, s_wrong7),
           (S0('n7h') - .15, s_quiet7), (A('n7h', 3) - .15, s_next7), (BT('n7', 5) - .10, s_five7), (S0('f1') - .15, s_talk5), (S0('n7i') - .20, s_more7), (S0('n7j') - .15, s_all7), (A('n7j', 7) - .35, s_end)]
