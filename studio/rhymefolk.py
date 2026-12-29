"""Who lives in Lakeside (Long 9): a cow who is always there first, Birdie (101), Mabel (8, and 108 at the end), Todd (mayor, fire department, barber), a ten-foot toad in overalls, a trout, and everybody else from picklefolk.py (awake, z = 0).
Every figure stands on (x, y) and is s high. Heads: cowhead9, bhead9, mhead9, thead9 (x, y = middle, r = size). Use after `import widescreen`."""
from polekit import *
from picklefolk import Who, townie, zed, head4, SKN
SKB, SKM, SKT = 'F3CDB0', 'F8D3B4', 'EDB890'
def body9(c, x, y, s, head, coat='8E7CC0', sleeve=None, legs='3A3F70', boot='D9434A', hand=SKB, feet=None, hands=None, lean=0.0, crouch=0.0, facing=1, wide=1.0, skirt=None, over=None, behind=None, hw=.050, up=0.0, tall=1.0, hr=.185):
    """The build of our hero, with other clothes. head(c, x, y, r) draws the head; over(c, sh, hip, w) goes over the body, behind(c, sh, hip) under it. Hands and feet in body heights, as in rig.hero."""
    r = s * hr; w = s * hw; ink = inkk(); y -= up * s; hip = (x - lean * s * .10, y - s * (.32 - crouch * .16) * tall); sh = (hip[0] + math.sin(lean) * s * .24, hip[1] - math.cos(lean) * s * .24); hd = (sh[0] + math.sin(lean) * r * 1.1, sh[1] - r * 1.0); feet = feet or ((-.08, 0), (.08, 0)); hands = hands or ((-.15, .19), (.15, .19)); sl = Q(sleeve or coat)
    def arm(h, side):
        if h is None: return
        h = (sh[0] + h[0] * s, sh[1] + h[1] * s); a = (sh[0] + side * s * .045 * wide, sh[1] + s * .045); e = joint(*a, *h, s * .135, s * .135, facing if side > 0 else -facing if abs(h[0] - a[0]) < s * .1 else facing); line(c, [a, e, h], w * 1.75, ink); line(c, [a, e, h], w * .98, sl); disc(c, *h, w * .74); fill_stroke(c, Q(hand), w * .40, ink)
    if behind: behind(c, sh, hip)
    arm(hands[0], -1)
    for fx, fy in feet:
        f = (x + fx * s, y + fy * s - s * .02); k = joint(*hip, *f, s * .165 * tall, s * .165 * tall, -facing); line(c, [hip, k, f], w * 1.55, ink); line(c, [hip, k, f], w * .80, Q(legs)); c.save(); c.translate(f[0] + facing * s * .016, f[1]); rr(c, -s * .046, -s * .070, s * .070, s * .075, s * .02); fs(c, boot, w * .40); rr(c, -s * .046, -s * .032, s * .104, s * .056, s * .024); fs(c, boot, w * .40); c.restore()
    tw_ = s * .170 * wide
    if skirt:
        poly(c, [(sh[0] - tw_ * .45, sh[1] + s * .10), (sh[0] + tw_ * .45, sh[1] + s * .10), (hip[0] + tw_ * .82, hip[1] + s * .13), (hip[0] - tw_ * .82, hip[1] + s * .13)]); fs(c, skirt, w * .50)
    line(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)], tw_ + w * .85, ink); line(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)], tw_, Q(coat))
    if over: over(c, sh, hip, tw_)
    arm(hands[1], 1); head(c, hd[0], hd[1], r); return dict(head=hd, sh=sh, hip=hip, r=r)
def eyes9(c, dx, y, rx, ry, look, blink, lw, k=1.0, lid=0.0, skin=None, spread=1.0):
    """Two eyes of the family everybody here belongs to."""
    ink = inkk()
    for s in (-1, 1):
        px, py = s * dx + look[0] * .13, y + look[1] * .10
        if blink > .6: line(c, [(px - rx * 1.2, py + .02), (px + rx * 1.2, py + .02)], lw * .85, ink); continue
        oval(c, px, py, rx, ry); fillc(c, ink); oval(c, px + rx * .32, py - ry * .42, rx * .36, rx * .38); fillc(c, (1, 1, 1), max(.6, AMB[0]))
def mouth9(c, mood, talk, look, y, lw, w=.24, gap=False, teeth=True):
    ink = inkk(); lx, my = look[0] * .13, y + look[1] * .10
    if talk > .08 or mood == 'laugh':
        o = .10 + .22 * min(1, talk) + (.08 if mood == 'laugh' else 0); ww = w * (1.15 if mood == 'laugh' else .85); c.new_path(); c.move_to(lx - ww, my - .05); c.curve_to(lx - ww * .8, my + o * 1.3, lx + ww * .8, my + o * 1.3, lx + ww, my - .05); c.close_path(); fill_stroke(c, Q('6A1F30'), lw * .65, ink)
        if teeth: rr(c, lx - ww * .66, my - .045, ww * 1.32, .075, .03); fillc(c, Q('FFFDF4'))
        if gap: c.rectangle(lx - .035, my - .055, .07, .09); fillc(c, Q('6A1F30'))
    elif mood in ('shock', 'gasp'): oval(c, lx, my + .04, .10, .14); fillc(c, ink)
    elif mood in ('sad', 'worry'): c.new_path(); c.arc(lx, my + .18, .18, math.pi * 1.2, math.pi * 1.8); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    elif mood in ('grim', 'flat'): line(c, [(lx - .16, my), (lx + .16, my)], lw * .8, ink)
    elif mood == 'smug': curve(c, f'M{lx - .18:.3f} {my + .02:.3f} C{lx:.3f} {my + .10:.3f} {lx + .15:.3f} {my + .05:.3f} {lx + .24:.3f} {my - .08:.3f}', lw * .8, ink if False else '161832')
    else:
        c.new_path(); c.arc(lx, my - .12, w * .85, math.pi * .18, math.pi * .82); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
        if gap: rr(c, lx - .05, my + .045, .10, .085, .02); fill_stroke(c, Q('FFFDF4'), lw * .45, ink)
BROW = {'shock': (-.10, .07), 'gasp': (-.10, .07), 'worry': (-.03, .09), 'sad': (-.02, .10), 'cross': (.05, -.09), 'grim': (.04, -.03), 'smug': (-.04, -.05), 'strict': (.03, -.06)}
def brows9(c, dx, y, w, mood, look, lw, col): d, a = BROW.get(mood, (0, 0)); [line(c, [(s * dx - s * w + look[0] * .12, y + d - a), (s * dx + s * w + look[0] * .12, y + d + a)], lw, col) for s in (-1, 1)]      # a > 0: the inner ends go up (worried)

# ---------------- the cow ----------------
def cowhead9(c, x, y, r, t=0.0, chew=1.0, look=(0, 0), lid=.46, blink=0.0, grass=True, tilt=0.0, mood='calm', ears=0.0, moo=0.0):
    """From the front. lid: how far her eyes are shut (.46 is her usual opinion of things)."""
    k = math.sin(t * 6.2) * chew; mx = .10 * k + look[0] * .05; lw = .10; fl = .06 * math.sin(t * 1.9) + ears
    with At(c, x, y, r, tilt):
        for s in (-1, 1):
            with At(c, s * .66, -.52, 1, s * (.16 + fl * s * .5 + .10 * max(0, math.sin(t * .9 + s)) ** 8), s): sv(c, 'M0 -.10 C.30 -.34 .72 -.30 .96 -.04 C.80 .20 .34 .26 0 .14 Z'); fs(c, 'F6F1E8' if s < 0 else '4A3A44', lw); sv(c, 'M.20 -.04 C.40 -.16 .62 -.14 .78 -.02 C.62 .10 .40 .12 .20 .06 Z'); fl8(c, 'F2A6B0')
            sv(c, f'M{s * .30} -.92 C{s * .34} -1.18 {s * .56} -1.26 {s * .66} -1.30 C{s * .66} -1.10 {s * .60} -.94 {s * .52} -.82 Z'); fs(c, 'EAD9B8', lw * .9)
        H_ = 'M-.70 -.62 C-.66 -1.08 .66 -1.08 .70 -.62 C.74 -.18 .58 .26 .56 .52 L-.56 .52 C-.58 .26 -.74 -.18 -.70 -.62 Z'; sv(c, H_); fs(c, 'FBF7EF', lw); c.save(); sv(c, H_); c.clip(); sv(c, 'M.02 -1.2 C.16 -.8 .06 -.5 .16 -.24 C.26 .02 .50 .10 .9 .02 L.9 -1.2 Z'); fl8(c, '4A3A44'); c.restore(); sv(c, H_); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke()
        sv(c, 'M-.30 -.98 C-.34 -1.26 -.08 -1.20 -.06 -1.04 C.02 -1.30 .30 -1.22 .24 -.96 C.10 -.70 -.16 -.72 -.30 -.98 Z'); fs(c, 'D9A05C', lw * .85)
        for s in (-1, 1):
            px, py = s * .37 + look[0] * .06, -.30 + look[1] * .04; oval(c, px, py, .165, .19); fill_stroke(c, Q((1, 1, 1)), lw * .6, inkk()); oval(c, px + look[0] * .07, py + .03 + look[1] * .06, .085, .11); fillc(c, inkk()); disc(c, px + look[0] * .07 + .03, py - .01 + look[1] * .06, .030); fillc(c, (1, 1, 1))
            L_ = 1.0 if blink > .6 else lid
            if L_ > .02: c.save(); oval(c, px, py, .175, .20); c.clip(); c.rectangle(px - .2, py - .22, .4, .44 * L_); fillc(c, Q('E9DFD2' if s < 0 else '5E4A56')); c.restore(); line(c, [(px - .17, py - .20 + .40 * L_), (px + .17, py - .20 + .40 * L_)], lw * .75, inkk())
        oval(c, mx, .58 + .02 * abs(k), .70, .40 + .10 * moo); fs(c, 'F2A6B0', lw); [(oval(c, mx + s * .28, .46, .075, .10, s * .3), fl8(c, 'A8576A')) for s in (-1, 1)]
        if moo > .05: oval(c, mx, .76, .22, .06 + .16 * moo); fill_stroke(c, Q('6A1F30'), lw * .6, inkk())
        else: curve(c, f'M{mx - .26:.3f} .72 C{mx - .1:.3f} {.80 + .05 * k:.3f} {mx + .1:.3f} {.80 - .05 * k:.3f} {mx + .26:.3f} .71', lw * .75, '7E3A4E')
        if grass: curve(c, f'M{mx + .30:.3f} .74 C{mx + .5:.3f} .72 {mx + .72:.3f} {.62 + .1 * k:.3f} {mx + .90:.3f} {.40 + .12 * k:.3f}', .06, '7FB04A'); curve(c, f'M{mx + .28:.3f} .76 C{mx + .46:.3f} .84 {mx + .60:.3f} {.90 + .1 * k:.3f} {mx + .74:.3f} {.98 + .1 * k:.3f}', .05, '9AC45A')
def cow9(c, x, y, s, t=0.0, face=1, chew=1.0, look=(0, 0), lid=.46, blink=0.0, vests=0, up=0.0, legs=(0, 0, 0, 0), tail=1.0, tilt=0.0, grass=True, lie=0.0, moo=0.0, head=(0, 0), lw=None):
    """From the side, her face to us. legs: how far each foot is lifted (hind far, hind near, front far, front near). vests: how many life jackets."""
    with At(c, x, y - up * s, s, tilt, face):
        lw = lw or .026; ink = inkk(); d = .22 * lie
        sw = .10 * math.sin(t * 2.3) * tail; curve(c, f'M-.62 {-.66 + d:.3f} C-.80 {-.62 + d:.3f} {-.80 + sw:.3f} {-.40 + d:.3f} {-.74 + sw:.3f} {-.26 + d:.3f}', .050, '161832'); curve(c, f'M-.62 {-.66 + d:.3f} C-.80 {-.62 + d:.3f} {-.80 + sw:.3f} {-.40 + d:.3f} {-.74 + sw:.3f} {-.26 + d:.3f}', .026, 'FBF7EF'); oval(c, -.74 + sw, -.22 + d, .035, .07); fs(c, '4A3A44', lw * .8)
        def leg(q, lx, front, far):
            f = legs[q]; k = .5 if lie > .5 else 1; top = -.36 + d; yb = -f * .30; P = [(lx, top), (lx + (.05 if front else -.04) * (f * 2.4), lerp(top, yb, .52)), (lx - (.02 if front else -.03) * (f * 6), yb - .062)]
            if lie > .5: return
            line(c, P, .112 + lw * 1.2, ink); line(c, P, .112, Q('E7E0D6' if far else 'FBF7EF')); hx, hy = P[-1]; rr(c, hx - .062, hy - .004, .124, .068, .02); fs(c, '4A3A44', lw)
        leg(0, -.38, False, True); leg(2, .20, True, True)
        B = f'M-.60 {-.70 + d:.3f} C-.30 {-.79 + d:.3f} .08 {-.78 + d:.3f} .34 {-.74 + d:.3f} C.52 {-.70 + d:.3f} .52 {-.46 + d:.3f} .42 {-.34 + d:.3f} C.30 {-.26 + d:.3f} -.44 {-.23 + d:.3f} -.56 {-.31 + d:.3f} C-.72 {-.42 + d:.3f} -.72 {-.66 + d:.3f} -.60 {-.70 + d:.3f} Z'
        if lie < .5: sv(c, 'M-.44 -.30 C-.44 -.18 -.22 -.18 -.20 -.29 Z'); fs(c, 'F2A6B0', lw)
        sv(c, B); fs(c, 'FBF7EF', lw); c.save(); sv(c, B); c.clip(); sv(c, f'M-.50 {-.86 + d:.3f} C-.22 {-.86 + d:.3f} -.18 {-.62 + d:.3f} -.30 {-.52 + d:.3f} C-.44 {-.44 + d:.3f} -.54 {-.60 + d:.3f} -.50 {-.86 + d:.3f} Z'); fl8(c, '4A3A44'); sv(c, f'M.02 {-.30 + d:.3f} C-.06 {-.44 + d:.3f} .10 {-.56 + d:.3f} .22 {-.48 + d:.3f} C.34 {-.40 + d:.3f} .30 {-.18 + d:.3f} .16 {-.18 + d:.3f} Z'); fl8(c, '4A3A44'); sv(c, f'M-.80 {-.50 + d:.3f} C-.66 {-.52 + d:.3f} -.58 {-.40 + d:.3f} -.62 {-.24 + d:.3f} L-.86 {-.2 + d:.3f} Z'); fl8(c, '4A3A44'); c.restore(); sv(c, B); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
        leg(1, -.50, False, False); leg(3, .32, True, False)
        if lie > .5: [(rr(c, q, -.08, .22, .085, .04), fs(c, 'FBF7EF', lw)) for q in (-.50, .16)]
        for i in range(vests): vx = (-.44, -.12, .18, .30)[i]; rr(c, vx - .10, -.80 + d, .21, .52, .05); fs(c, 'FF7A2E', lw); [(c.rectangle(vx - .10, yy + d, .21, .045), fl8(c, 'FFF3B8')) for yy in (-.66, -.44)]; rr(c, vx - .10, -.80 + d, .21, .52, .05); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
        hx, hy = .56 + head[0], -.80 + d + head[1]; line(c, [(.36, -.60 + d), (hx - .04, hy + .06)], .24 + lw * 1.4, ink); line(c, [(.36, -.60 + d), (hx - .04, hy + .06)], .24, Q('FBF7EF')); line(c, [(.40, -.52 + d), (.56, -.60 + d)], .055 + lw, ink); line(c, [(.40, -.52 + d), (.56, -.60 + d)], .055, Q('D9434A')); bx = .50 + .02 * math.sin(t * 3); sv(c, f'M{bx - .045} {-.55 + d:.3f} L{bx + .045} {-.55 + d:.3f} L{bx + .065} {-.45 + d:.3f} L{bx - .065} {-.45 + d:.3f} Z'); fs(c, 'F2C14E', lw * .9)
        cowhead9(c, hx, hy, .185, t, chew, look, lid, blink, grass, .04 * math.sin(t * 1.3), moo=moo)

# ---------------- Birdie, 101 (and Mabel, 108) ----------------
def bhead9(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, who='birdie', t=0.0, glint=0.0, **_):
    """who='mabel': the same age, a hundred years later: braids, freckles, a gap in her teeth."""
    lw = .105; ink = inkk(); hair = 'F4F1F6'; b = who == 'birdie'; skin = SKB if b else SKM; lx, ly = look[0] * .13, look[1] * .10
    with At(c, x, y, r, tilt):
        if b: [(disc(c, 1.02 * math.cos(a), -.16 + 1.04 * math.sin(a), .40), fs(c, hair, lw)) for a in [math.pi * (.90 + .20 * i) for i in range(7)]]
        else:
            for s in (-1, 1):
                q = .10 * math.sin(t * 2 + s)
                with At(c, s * .92, -.30, 1, s * (-.20 + q), s): [(oval(c, .30 + .30 * i, -.02 * i, .23 - .025 * i, .20 - .02 * i), fs(c, hair, lw)) for i in range(3)]; rr(c, .96, -.14, .12, .24, .04); fs(c, 'F2B63C', lw * .8); sv(c, 'M1.06 -.10 C1.26 -.20 1.34 -.02 1.30 .10 C1.20 .14 1.10 .10 1.06 .08 Z'); fs(c, hair, lw * .8)
        for s in (-1, 1): disc(c, s * .98, .10, .17); fs(c, skin, lw * .85); disc(c, s * 1.02, .30, .065); fs(c, 'FFF8E8' if b else '7AC4E8', lw * .6)
        disc(c, 0, 0, 1); fs(c, skin, lw)
        if b: sv(c, 'M-.98 -.16 C-1.10 -.92 -.56 -1.16 -.10 -1.10 C.30 -1.24 1.10 -.98 .98 -.16 C.80 -.50 .60 -.62 .34 -.60 C.10 -.72 -.30 -.70 -.50 -.56 C-.74 -.52 -.90 -.38 -.98 -.16 Z'); fs(c, hair, lw)
        else: sv(c, 'M-1.0 -.12 C-1.12 -.86 -.60 -1.16 0 -1.14 C.60 -1.16 1.12 -.86 1.0 -.12 C.86 -.46 .50 -.66 .04 -.70 L-.04 -.70 C-.50 -.66 -.86 -.46 -1.0 -.12 Z'); fs(c, hair, lw); line(c, [(0, -1.10), (0, -.72)], lw * .5, ink, .4)
        if b:      # the little blue bird in her hair
            with At(c, .62, -.98, .34, .15): sv(c, 'M-.7 .1 C-.6 -.5 .1 -.6 .3 -.2 L.75 -.05 L.3 .08 C.2 .5 -.4 .5 -.7 .1 Z'); fs(c, '4FA8E0', .26); sv(c, 'M-.62 .05 L-1.25 -.25 L-1.1 .25 Z'); fs(c, '4FA8E0', .26); disc(c, .10, -.14, .07); fillc(c, ink)
        for s in (-1, 1): oval(c, s * .66 + lx * .5, .42, .15, .10); fl8(c, 'F08A90', .55); line(c, [(s * .78 + lx, .02), (s * .92 + lx * .5, -.06)], .035, Q('C98E78')); line(c, [(s * .80 + lx, .12), (s * .94 + lx * .5, .12)], .035, Q('C98E78'))
        [curve(c, f'M{-.26 + lx * .6:.3f} {-.50 + .09 * i} C{-.08:.3f} {-.54 + .09 * i} {.10:.3f} {-.54 + .09 * i} {.28 + lx * .6:.3f} {-.50 + .09 * i}', .032, 'C98E78') for i in range(2 if b else 1)]
        if not b: [(disc(c, s * .62 + dx + lx, .28 + dy, .035), fl8(c, 'C8875E')) for s in (-1, 1) for dx, dy in ((-.10, 0), (.02, -.05), (.10, .03))]
        ex = .40
        for s in (-1, 1):
            px, py = s * ex + lx, .04 + ly; disc(c, px, py, .335); c.set_source_rgba(1, 1, 1, .20); c.fill()
            if blink > .6 or mood in ('laugh', 'sing'): c.new_path(); c.arc(px, py + .08, .17, math.pi * 1.12, math.pi * 1.88); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
            else: oval(c, px + look[0] * .06, py + look[1] * .05, .125, .165); fillc(c, ink); disc(c, px + look[0] * .06 + .045, py - .06 + look[1] * .05, .050); fillc(c, (1, 1, 1))
            if mood == 'tears': disc(c, px + .06, py + .20, .06); fillc(c, 'BFE6FF', .95)
            disc(c, px, py, .335); c.set_source_rgb(*ink); c.set_line_width(lw * 1.25); c.stroke_preserve(); c.set_source_rgb(*Q('D9434A' if b else 'F2B63C')); c.set_line_width(lw * .62); c.stroke()
            if glint > .02: c.save(); disc(c, px, py, .30); c.clip(); line(c, [(px - .5, py + .3), (px + .1, py - .5)], .14, (1, 1, 1), .75 * glint); c.restore()
        line(c, [(-.07 + lx, .02 + ly), (.07 + lx, .02 + ly)], lw * 1.1, ink); line(c, [(-.07 + lx, .02 + ly), (.07 + lx, .02 + ly)], lw * .5, Q('D9434A' if b else 'F2B63C')); brows9(c, ex, -.38 + ly, .13, mood, look, lw * .7, Q('B9B4C4'))
        disc(c, lx * 1.4, .34 + ly, .11); fs(c, mix(rgb(skin), rgb('F08A90'), .35), lw * .6); mouth9(c, 'laugh' if mood == 'laugh' else mood if mood not in ('sing', 'tears') else 'calm', talk, look, .64, lw, .22, gap=not b, teeth=not b); [curve(c, f'M{s * .34 + lx:.3f} .50 C{s * .40 + lx:.3f} .58 {s * .40 + lx:.3f} .68 {s * .36 + lx:.3f} .76', .032, 'C98E78') for s in (-1, 1)]
OLDCO = {'birdie': dict(coat='9A86CE', sleeve='9A86CE', skirt='2E7C86', legs='E8C9A8', boot='D9434A', hand=SKB), 'mabel': dict(coat='E8A33C', sleeve='E8A33C', skirt='7A4A8E', legs='E8C9A8', boot='4E9A5A', hand=SKM)}
def _cardi(who):
    def over(c, sh, hip, w):
        s = w / .17; line(c, [(sh[0], sh[1] + s * .02), (hip[0], hip[1] + s * .05)], s * .012, inkk(), .8); [(disc(c, lerp(sh[0], hip[0], q) + s * .026, lerp(sh[1], hip[1], q) + s * .05, s * .013), fl8(c, 'FFF8E8')) for q in (.1, .45, .8)]
        rr(c, sh[0] - s * .062, sh[1] - s * .012, s * .124, s * .042, s * .02); fs(c, 'FFF8E8', s * .015)
    return over
def birdie9(c, x, y, s, t=0.0, who='birdie', feet=None, hands=None, lean=.10, crouch=0.0, facing=1, up=0.0, vest=False, **face):
    """On her own feet: small, bent a little, red rubber boots."""
    co = OLDCO[who]; ov = _cardi(who); return body9(c, x, y, s, lambda c, a, b, r: bhead9(c, a, b, r, who=who, t=t, **face), feet=feet, hands=hands, lean=lean * facing, crouch=crouch, facing=facing, wide=1.05, up=up, hr=.200, over=(lambda c, sh, hip, w: (ov(c, sh, hip, w), vest9(c, sh, hip, w))) if vest else ov, **co)
def vest9(c, sh, hip, w, col='FF7A2E'):
    """An orange life jacket on anybody built by body9."""
    s = w / .17; rr(c, sh[0] - w * .66, sh[1] + s * .005, w * 1.32, hip[1] - sh[1] + s * .02, s * .05); fs(c, col, s * .020); c.rectangle(sh[0] - w * .64, sh[1] + s * .11, w * 1.28, s * .030); fl8(c, 'FFF3B8'); line(c, [(sh[0], sh[1] + s * .01), (hip[0], hip[1] + s * .02)], s * .014, inkk())
def chairback9(c, s): [(line(c, [(k * .20, -.40), (k * .24, -1.02)], .058, inkk()), line(c, [(k * .20, -.40), (k * .24, -1.02)], .034, Q('B4743E'))) for k in (-1, 1)]; [(rr(c, -.24, y_, .48, .07, .03), fs(c, 'C98A4E', .020)) for y_ in (-1.0, -.86, -.72)]
def rocker9(c, x, y, s, t=0.0, rock=0.0, who='birdie', empty=False, facing=1, hands=None, lap=None, vest=False, blanket=True, **face):
    """Her rocking chair, seen from a little to the side, with her in it. rock: the angle. s: how high the chair is."""
    ink = inkk(); co = OLDCO[who]
    with At(c, x, y, s, rock, facing):
        for dy, k in ((-.02, 1), ): curve(c, 'M-.42 -.06 C-.24 .02 .24 .02 .44 -.07', .075, '161832'); curve(c, 'M-.42 -.06 C-.24 .02 .24 .02 .44 -.07', .045, '8E5630')
        chairback9(c, s)
        if not empty:
            hd = (0, -.98); sh = (0, -.74)
            line(c, [(0, -.42), (0, -.66)], .36, ink); line(c, [(0, -.42), (0, -.66)], .31, Q(co['coat'])); line(c, [(0, -.70), (0, -.42)], .012, ink, .7); [(disc(c, .03, yy, .013), fl8(c, 'FFF8E8')) for yy in (-.62, -.53, -.44)]
            if vest: rr(c, -.18, -.74, .36, .32, .06); fs(c, 'FF7A2E', .022); c.rectangle(-.175, -.60, .35, .035); fl8(c, 'FFF3B8')
        [(line(c, P, .056, ink), line(c, P, .032, Q('B4743E'))) for P in ([(-.22, -.40), (-.26, -.04)], [(.22, -.40), (.27, -.04)])]; rr(c, -.27, -.44, .54, .085, .03); fs(c, 'C98A4E', .022)
        if not empty:
            for k in (-1, 1): P = [(k * .09, -.42), (k * .12, -.30), (k * .12, -.09)]; line(c, P, .105, ink); line(c, P, .078, Q(co['legs'])); rr(c, k * .12 - .055, -.16, .11, .13, .03); fs(c, co['boot'], .020); rr(c, k * .12 - .06 + (.02 if k > 0 else -.02), -.075, .14, .065, .03); fs(c, co['boot'], .020)
            sv(c, 'M-.24 -.48 C-.12 -.52 .12 -.52 .24 -.48 L.27 -.24 C.10 -.19 -.10 -.19 -.27 -.24 Z'); fs(c, co['skirt'], .022); [(disc(c, -.20 + .08 * i, -.42 + .07 * (i % 3), .013), fl8(c, 'FFF3D0')) for i in range(6)]
            hs = hands or ((-.24, -.50), (.24, -.50))
            for k, h in zip((-1, 1), hs): a = (k * .145, -.69); e = joint(*a, *h, .16, .16, k); line(c, [a, e, h], .098, ink); line(c, [a, e, h], .062, Q(co['sleeve'])); disc(c, *h, .040); fs(c, co['hand'], .018)
        for k in (-1, 1): line(c, [(k * .27, -.40), (k * .29, -.60)], .050, ink); line(c, [(k * .27, -.40), (k * .29, -.60)], .028, Q('B4743E')); rr(c, k * .28 - .07, -.635, .14, .05, .02); fs(c, 'C98A4E', .020)
        if lap: lap(c)
    if not empty: a = (x + s * (math.sin(rock) * .98 * 1) * 1, y - s * .985 * math.cos(rock)); bhead9(c, a[0], a[1], s * .165, who=who, t=t, tilt=rock * .6, **face); return a
    return None

# ---------------- Mabel, 8 ----------------
def mhead9(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, wet=0.0, hc='E0632E', kid=0, **_):
    """kid: 0 Mabel; 1 to 4 other children (hair, skin)."""
    lw = .105; ink = inkk(); hc, skin, kind = (('E0632E', SKM, 'braids'), ('2A2230', '8A5638', 'puffs'), ('4A2F2A', 'E3AE86', 'mop'), ('E8D9A8', SKM, 'bowl'), ('1E1A24', 'D79A72', 'tuft'), ('4FA8C8', 'B97C56', 'braids'), ('E58AA8', SKM, 'puffs'), ('6A5AA8', 'E3AE86', 'mop'))[kid]; lx, ly = look[0] * .13, look[1] * .10
    with At(c, x, y, r, tilt):
        for s in (-1, 1):
            q = .10 * math.sin(t * 3 + s) + .25 * wet
            if kind == 'braids':
                with At(c, s * .90, -.18, 1, s * (-.30 + q), s): [(oval(c, .28 + .29 * i, -.03 * i, .22 - .02 * i, .19 - .02 * i), fs(c, hc, lw)) for i in range(3)]; rr(c, .92, -.18, .12, .24, .04); fs(c, '4FC0B0', lw * .8); sv(c, 'M1.02 -.14 C1.24 -.26 1.36 -.10 1.30 .04 C1.20 .10 1.08 .06 1.02 .02 Z'); fs(c, hc, lw * .8)
            elif kind == 'puffs': disc(c, s * .80, -.78, .46); fs(c, hc, lw); disc(c, s * .60, -.60, .10); fs(c, 'F2D25A', lw * .7)
            disc(c, s * .98, .12, .18); fs(c, skin, lw * .85)
        disc(c, 0, 0, 1); fs(c, skin, lw)
        if kind == 'braids': sv(c, 'M-1.0 -.08 C-1.12 -.86 -.60 -1.18 0 -1.16 C.60 -1.18 1.12 -.86 1.0 -.08 C.86 -.40 .56 -.58 .26 -.66 C.10 -.50 -.10 -.52 -.24 -.68 C-.56 -.58 -.86 -.40 -1.0 -.08 Z'); fs(c, hc, lw); line(c, [(0, -1.12), (0, -.62)], lw * .5, ink, .35)
        elif kind == 'puffs': sv(c, 'M-1.0 -.10 C-1.08 -.80 -.56 -1.12 0 -1.10 C.56 -1.12 1.08 -.80 1.0 -.10 C.80 -.52 .40 -.62 0 -.62 C-.40 -.62 -.80 -.52 -1.0 -.10 Z'); fs(c, hc, lw)
        elif kind == 'mop': sv(c, 'M-1.06 .20 C-1.26 -.70 -.70 -1.26 0 -1.20 C.70 -1.26 1.26 -.70 1.06 .20 C.90 0 .84 -.24 .72 -.36 C.52 -.24 .40 -.30 .30 -.46 C.10 -.26 -.16 -.30 -.26 -.48 C-.40 -.24 -.60 -.26 -.70 -.40 C-.82 -.24 -.90 0 -1.06 .20 Z'); fs(c, hc, lw)
        elif kind == 'bowl': sv(c, 'M-1.08 .06 C-1.16 -.86 -.62 -1.22 0 -1.20 C.62 -1.22 1.16 -.86 1.08 .06 C.70 -.18 -.70 -.18 -1.08 .06 Z'); fs(c, hc, lw)
        else: sv(c, 'M-.98 -.22 C-1.0 -.80 -.56 -1.10 -.20 -1.08 C-.24 -1.44 .10 -1.46 .10 -1.16 C.30 -1.50 .56 -1.30 .34 -1.04 C.70 -1.0 1.0 -.70 .98 -.22 C.70 -.56 -.70 -.56 -.98 -.22 Z'); fs(c, hc, lw)
        for s in (-1, 1): oval(c, s * .64 + lx * .5, .42, .15, .10); fl8(c, 'F08A90', .5)
        if kid in (0, 3, 6): [(disc(c, s * .60 + dx + lx, .30 + dy, .035), fl8(c, 'C8875E')) for s in (-1, 1) for dx, dy in ((-.10, 0), (.02, -.05), (.11, .03))]
        if mood in ('laugh', 'happy') and blink < .6: [(c.new_path(), c.arc(s * .37 + lx, .12 + ly, .15, math.pi * 1.12, math.pi * 1.88), c.set_source_rgb(*ink), c.set_line_width(lw * .85), c.stroke()) for s in (-1, 1)]
        elif mood in ('shock', 'gasp', 'wide'): [(oval(c, s * .37 + lx, .06 + ly, .21, .25), fill_stroke(c, Q((1, 1, 1)), lw * .6, ink), oval(c, s * .37 + lx * 1.6, .07 + ly * 1.6, .09, .11), fillc(c, ink)) for s in (-1, 1)]
        else: eyes9(c, .37, .08, .125, .185, look, blink, lw)
        brows9(c, .37, -.27 + ly, .13, mood, look, lw * .7, mix(Q(hc), ink, .3)); curve(c, f'M{lx * 1.4 - .05:.3f} {.32 + ly:.3f} C{lx * 1.4 - .02:.3f} {.38 + ly:.3f} {lx * 1.4 + .04:.3f} {.38 + ly:.3f} {lx * 1.4 + .06:.3f} {.33 + ly:.3f}', lw * .7, '9A5A48'); mouth9(c, mood, talk, look, .60, lw, .25, gap=kid == 0)
KIDCO = [dict(coat='F6C93A', boot='4E9A5A', legs='3E6FB0', hand=SKM), dict(coat='E8674F', boot='3A4468', legs='4A6A4E', hand='8A5638'), dict(coat='4FA8C8', boot='E8674F', legs='5A4A7A', hand='E3AE86'), dict(coat='8FC46A', boot='F2B63C', legs='46526E', hand=SKM), dict(coat='C07AC0', boot='3E8FC4', legs='3A3F70', hand='D79A72'), dict(coat='B8F0E0', boot='FF8AB0', legs='6A5AA8', hand='B97C56'), dict(coat='FFD1E0', boot='6A5AA8', legs='4FC0B0', hand=SKM), dict(coat='D8F07A', boot='4FA8C8', legs='E58AA8', hand='E3AE86')]
def mabel9(c, x, y, s, t=0.0, kid=0, feet=None, hands=None, lean=0.0, crouch=0.0, facing=1, up=0.0, vest=False, **face):
    """A child: s is about .62 of our hero. Mabel wears a yellow raincoat."""
    def over(c, sh, hip, w):
        q = w / .17
        if vest: vest9(c, sh, hip, w); return
        line(c, [(sh[0], sh[1] + q * .02), (hip[0], hip[1] + q * .05)], q * .012, inkk(), .8); [(disc(c, lerp(sh[0], hip[0], v) + q * .03, lerp(sh[1], hip[1], v) + q * .05, q * .014), fillc(c, inkk())) for v in (.1, .5, .9)] if kid in (0, 5) else None
    return body9(c, x, y, s, lambda c, a, b, r: mhead9(c, a, b, r, t=t, kid=kid, **face), feet=feet, hands=hands, lean=lean, crouch=crouch, facing=facing, wide=1.05, up=up, hr=.245, over=over, skirt=KIDCO[kid]['coat'] if kid in (0, 5) else None, hw=.058, **KIDCO[kid])

# ---------------- Todd ----------------
def hat9(c, kind, lw):
    """fire, mayor, barber (or None)."""
    if kind == 'fire': sv(c, 'M-1.05 -.52 C-1.02 -1.30 -.50 -1.62 0 -1.62 C.50 -1.62 1.02 -1.30 1.05 -.52 Z'); fs(c, 'E0362E', lw); sv(c, 'M-1.42 -.40 C-.90 -.72 .90 -.72 1.42 -.40 C1.0 -.30 -1.0 -.30 -1.42 -.40 Z'); fs(c, 'C42A26', lw); sv(c, 'M-.30 -1.34 L.30 -1.34 L.34 -.86 L0 -.62 L-.34 -.86 Z'); fs(c, 'FFD35A', lw * .8); text(c, '1', 0, -.84, .46, INK); line(c, [(0, -1.62), (0, -1.36)], lw * .9, inkk())
    elif kind == 'mayor': rr(c, -.62, -1.78, 1.24, 1.16, .12); fs(c, '2A2F42', lw); c.rectangle(-.62, -.92, 1.24, .22); fl8(c, 'D9434A'); rr(c, -.62, -1.78, 1.24, 1.16, .12); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke(); oval(c, 0, -.60, 1.10, .17); fs(c, '2A2F42', lw)
    elif kind == 'barber': sv(c, 'M-.86 -.50 L-.92 -1.16 L.92 -1.16 L.86 -.50 Z'); fs(c, 'FFFDF6', lw); c.rectangle(-.88, -.74, 1.76, .16); fl8(c, '7AC4E8'); sv(c, 'M-.86 -.50 L-.92 -1.16 L.92 -1.16 L.86 -.50 Z'); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke()
def thead9(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, hat='fire', t=0.0, hatup=0.0, **_):
    lw = .105; ink = inkk(); lx, ly = look[0] * .13, look[1] * .10; hc = '7A4A2E'
    with At(c, x, y, r, tilt):
        c.save(); c.scale(1.10, 1); [(disc(c, s * .98, .12, .20), fs(c, SKT, lw * .85)) for s in (-1, 1)]; disc(c, 0, 0, 1); fs(c, SKT, lw); c.restore()
        [(sv(c, f'M{s * .80} -.60 C{s * 1.20} -.56 {s * 1.26} -.10 {s * 1.10} .12 C{s * 1.02} -.10 {s * .98} -.34 {s * .80} -.60 Z'), fs(c, hc, lw * .9)) for s in (-1, 1)]
        if hat is None or hatup > .02: [line(c, [(-.30 + .3 * i, -.98), (-.22 + .3 * i, -1.16 - .05 * (i % 2))], lw * .7, Q(hc)) for i in range(3)]
        for s in (-1, 1): oval(c, s * .72 + lx * .5, .36, .17, .11); fl8(c, 'F07A72', .5)
        if mood in ('laugh', 'happy') and blink < .6: [(c.new_path(), c.arc(s * .38 + lx, .06 + ly, .15, math.pi * 1.12, math.pi * 1.88), c.set_source_rgb(*ink), c.set_line_width(lw * .85), c.stroke()) for s in (-1, 1)]
        elif mood in ('shock', 'gasp', 'wide', 'uhoh'): [(oval(c, s * .38 + lx, .0 + ly, .21, .25), fill_stroke(c, Q((1, 1, 1)), lw * .6, ink), oval(c, s * .38 + lx * 1.7, .01 + ly * 1.9, .085, .105), fillc(c, ink)) for s in (-1, 1)]
        else: eyes9(c, .38, .02, .115, .165, look, blink, lw)
        brows9(c, .38, -.32 + ly, .19, 'worry' if mood == 'uhoh' else mood, look, lw * 1.3, Q(hc)); oval(c, lx * 1.4, .30 + ly, .22, .17); fs(c, 'F0A07C', lw * .7)
        if talk > .08 or mood == 'laugh': mouth9(c, mood, max(talk, .3 if mood == 'laugh' else 0), look, .72, lw, .26)
        elif mood in ('uhoh', 'worry', 'sad'): c.new_path(); c.arc(lx, .98, .14, math.pi * 1.2, math.pi * 1.8); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
        else: c.new_path(); c.arc(lx, .66, .18, math.pi * .2, math.pi * .8); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
        with At(c, lx * 1.2, .52 + ly, 1, .03 * math.sin(t * 5) * (talk > .1)): sv(c, 'M0 -.06 C.16 -.18 .44 -.14 .66 .02 C.76 .10 .84 .06 .90 -.02 C.90 .22 .66 .34 .42 .26 C.24 .22 .10 .16 0 .10 C-.10 .16 -.24 .22 -.42 .26 C-.66 .34 -.90 .22 -.90 -.02 C-.84 .06 -.76 .10 -.66 .02 C-.44 -.14 -.16 -.18 0 -.06 Z'); fs(c, hc, lw * .9)
        if hat:
            with At(c, 0, -hatup, 1): hat9(c, hat, lw)
def dungarees9(c, sh, hip, w, stretch=0.0):
    """The overalls. Everything depends on them later."""
    s = w / .23; line(c, [(hip[0], hip[1] - s * .01), (lerp(hip[0], sh[0], .42), lerp(hip[1], sh[1], .42))], w + s * .012, inkk()); line(c, [(hip[0], hip[1] - s * .01), (lerp(hip[0], sh[0], .42), lerp(hip[1], sh[1], .42))], w - s * .012, Q('4A78B8')); bx, by = lerp(hip[0], sh[0], .52), lerp(hip[1], sh[1], .52); rr(c, bx - w * .36, by - s * .062, w * .72, s * .16, s * .02); fs(c, '4A78B8', s * .018); rr(c, bx - w * .16, by - s * .02, w * .32, s * .07, s * .012); fs(c, '3E68A4', s * .012)
    for k in (-1, 1): line(c, [(bx + k * w * .30, by - s * .045), (sh[0] + k * w * .33, sh[1] + s * .005)], s * .046, inkk()); line(c, [(bx + k * w * .30, by - s * .045), (sh[0] + k * w * .33, sh[1] + s * .005)], s * .028, Q('4A78B8')); disc(c, bx + k * w * .30, by - s * .040, s * .015); fs(c, 'FFD35A', s * .010)
def plaid9(c, sh, hip, w):
    s = w / .23; [line(c, [(sh[0] - w * .46, sh[1] + s * (.03 + .035 * i)), (sh[0] + w * .46, sh[1] + s * (.03 + .035 * i))], s * .008, Q('8E2430'), .8) for i in range(4)]; dungarees9(c, sh, hip, w)
def todd9(c, x, y, s, t=0.0, feet=None, hands=None, lean=0.0, crouch=0.0, facing=1, up=0.0, vest=False, **face):
    return body9(c, x, y, s, lambda c, a, b, r: thead9(c, a, b, r, t=t, **face), coat='D9434A', legs='4A78B8', boot='6B4A3A', hand=SKT, feet=feet or ((-.10, 0), (.10, 0)), hands=hands, lean=lean, crouch=crouch, facing=facing, wide=1.36, up=up, hw=.060, hr=.175, over=(lambda c, sh, hip, w: (plaid9(c, sh, hip, w), vest9(c, sh, hip, w))) if vest else plaid9)
def bust9(c, x, y, r, who, t=0.0, hands=None, bends=(1, -1), vest=False, coat=None, **face):
    """From the waist up. who: 'birdie', 'mabel108', 'mabel', 'todd', or a number (another child). hands: offsets from the head in units of r (None: no arm)."""
    kid = who == 'mabel' or isinstance(who, int); k = 0 if who == 'mabel' else who; co = KIDCO[k] if kid else OLDCO['birdie' if who == 'birdie' else 'mabel'] if who != 'todd' else dict(coat='D9434A', hand=SKT); wd = 1.42 if who == 'todd' else .92 if kid else 1.06; lw = r * .115; coat = Q(co['coat']); a = [(x + s * r * .78 * wd, y + r * 1.72) for s in (-1, 1)]; hands = hands or ((-1.0 * wd, 3.2), (1.0 * wd, 3.2)); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]
    c.new_path(); c.move_to(x - r * 1.18 * wd, y + r * 9); c.curve_to(x - r * 1.22 * wd, y + r * 1.9, x - r * 1.02 * wd, y + r * 1.14, x, y + r * 1.02); c.curve_to(x + r * 1.02 * wd, y + r * 1.14, x + r * 1.22 * wd, y + r * 1.9, x + r * 1.18 * wd, y + r * 9); c.close_path(); fill_stroke(c, coat, lw, inkk())
    if who == 'todd':
        for i in range(3): line(c, [(x - r * 1.45, y + r * (1.55 + .34 * i)), (x + r * 1.45, y + r * (1.55 + .34 * i))], r * .05, Q('8E2430'), .7)
        c.new_path(); c.move_to(x - r * 1.66, y + r * 9); c.line_to(x - r * 1.60, y + r * 3.2); c.line_to(x - r * .82, y + r * 2.5); c.line_to(x + r * .82, y + r * 2.5); c.line_to(x + r * 1.60, y + r * 3.2); c.line_to(x + r * 1.66, y + r * 9); c.close_path(); fs(c, '4A78B8', lw); rr(c, x - r * .82, y + r * 2.02, r * 1.64, r * 1.5, r * .12); fs(c, '4A78B8', lw * .9); rr(c, x - r * .38, y + r * 2.42, r * .76, r * .62, r * .08); fs(c, '3E68A4', lw * .6)
        for s in (-1, 1): line(c, [(x + s * r * .66, y + r * 2.2), (x + s * r * .78, y + r * 1.24)], r * .36, inkk()); line(c, [(x + s * r * .66, y + r * 2.2), (x + s * r * .78, y + r * 1.24)], r * .24, Q('4A78B8')); disc(c, x + s * r * .66, y + r * 2.22, r * .12); fs(c, 'FFD35A', lw * .5)
    elif not kid: line(c, [(x, y + r * 1.2), (x, y + r * 9)], r * .05, inkk(), .8); [(disc(c, x + r * .16, y + r * (1.7 + .55 * i), r * .075), fl8(c, 'FFF8E8')) for i in range(5)]; rr(c, x - r * .56, y + r * .88, r * 1.12, r * .36, r * .17); fs(c, 'FFF8E8', lw * .8)
    else: line(c, [(x, y + r * 1.2), (x, y + r * 9)], r * .06, inkk(), .8); [(disc(c, x + r * .18, y + r * (1.6 + .55 * i), r * .08), fillc(c, inkk())) for i in range(5)]; rr(c, x - r * .60, y + r * .86, r * 1.20, r * .38, r * .18); fill_stroke(c, mix(coat, inkk(), .16), lw * .8, inkk())
    if vest: rr(c, x - r * 1.16 * wd, y + r * 1.36, r * 2.32 * wd, r * 9, r * .3); fs(c, 'FF7A2E', lw); c.rectangle(x - r * 1.14 * wd, y + r * 2.1, r * 2.28 * wd, r * .24); fl8(c, 'FFF3B8'); line(c, [(x, y + r * 1.4), (x, y + r * 9)], r * .07, inkk())
    hf = {'todd': thead9, 'birdie': bhead9}.get(who); (hf(c, x, y, r, t=t, **face) if hf else bhead9(c, x, y, r, t=t, **{**face, 'who': 'mabel'}) if who == 'mabel108' else mhead9(c, x, y, r, t=t, kid=k, **face))
    for i in (0, 1):
        if H_[i]: e = joint(*a[i], *H_[i], r * 1.15, r * 1.1, bends[i]); line(c, [a[i], e, H_[i]], r * (.66 if who == 'todd' else .58), inkk()); line(c, [a[i], e, H_[i]], r * (.46 if who == 'todd' else .39), coat); disc(c, *H_[i], r * (.27 if who != 'todd' else .32)); fs(c, co['hand'], lw * .85)

# ---------------- the toad and the trout ----------------
def toad9(c, x, y, s, rot=0.0, t=0.0, base=True, wave=0.0, plate='LAKESIDE', spoonlike=False, moss=0.0):
    """Ten feet of fiberglass in overalls, one hand up. s: his height; (x, y): under his feet. wave: how far the hand has swung (he does not do it himself, the water does)."""
    G, D, L_ = '78B454', '5A9244', 'CFE39A'; lw = .022
    with At(c, x, y, s, rot):
        if base: rr(c, -.40, -.02, .80, .20, .02); fs(c, 'B9A89A', lw); rr(c, -.46, .14, .92, .08, .02); fs(c, 'A29286', lw); (rr(c, -.24, .015, .48, .105, .02), fs(c, 'F2C14E', lw * .7), text(c, plate, 0, .092, .078, INK)) if plate else None
        for k in (-1, 1): sv(c, f'M{k * .06} -.20 C{k * .16} -.26 {k * .32} -.20 {k * .30} -.08 L{k * .10} -.06 Z'); fs(c, '4A78B8', lw); [(oval(c, k * (.16 + .07 * i), -.022 - .012 * (i % 2), .052, .030), fs(c, G, lw * .8)) for i in range(4)]
        with At(c, -.27, -.46, 1, .5): line(c, [(0, 0), (-.02, .20)], .125, inkk()); line(c, [(0, 0), (-.02, .20)], .090, Q(G)); [(disc(c, -.02 + .035 * (i - 1), .235 + .012 * (i == 1), .030), fs(c, G, lw * .8)) for i in range(3)]
        B = 'M-.24 -.50 C-.34 -.36 -.34 -.14 -.18 -.10 C-.06 -.07 .06 -.07 .18 -.10 C.34 -.14 .34 -.36 .24 -.50 Z'; sv(c, B); fs(c, L_, lw); c.save(); sv(c, B); c.clip(); c.rectangle(-.4, -.33, .8, .4); fl8(c, '4A78B8'); c.restore(); sv(c, B); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke(); rr(c, -.145, -.44, .29, .17, .02); fs(c, '4A78B8', lw * .9); rr(c, -.07, -.40, .14, .10, .015); fs(c, '3E68A4', lw * .6)
        for k in (-1, 1): line(c, [(k * .12, -.42), (k * .21, -.545)], .062, inkk()); line(c, [(k * .12, -.42), (k * .21, -.545)], .040, Q('4A78B8')); disc(c, k * .12, -.415, .020); fs(c, 'FFD35A', lw * .6)
        with At(c, .25, -.47, 1, -.15 + wave): line(c, [(0, 0), (.13, -.10), (.17, -.33)], .125, inkk()); line(c, [(0, 0), (.13, -.10), (.17, -.33)], .090, Q(G)); [(line(c, [(.17, -.36), (.17 + .085 * (i - 1), -.47 - .02 * (i == 1))], .066, inkk()), line(c, [(.17, -.36), (.17 + .085 * (i - 1), -.47 - .02 * (i == 1))], .040, Q(G)), disc(c, .17 + .085 * (i - 1), -.475 - .02 * (i == 1), .036), fs(c, G, lw * .8)) for i in range(3)]; oval(c, .17, -.355, .062, .055); fs(c, L_, lw * .8)
        for k in (-1, 1): disc(c, k * .19, -.90, .105); fs(c, G, lw)
        H_ = 'M-.36 -.66 C-.40 -.84 -.20 -.92 0 -.92 C.20 -.92 .40 -.84 .36 -.66 C.34 -.52 .16 -.48 0 -.48 C-.16 -.48 -.34 -.52 -.36 -.66 Z'; sv(c, H_); fs(c, G, lw); c.save(); sv(c, H_); c.clip(); oval(c, 0, -.50, .30, .10); fl8(c, L_); [(disc(c, a, b, q), fl8(c, D)) for a, b, q in ((-.24, -.80, .028), (-.14, -.87, .020), (.24, -.80, .024), (.10, -.875, .018), (-.31, -.70, .018), (.31, -.71, .020))]; c.restore(); sv(c, H_); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke()
        for k in (-1, 1): disc(c, k * .19, -.91, .070); fill_stroke(c, Q('FFF6D8'), lw * .8, inkk()); disc(c, k * .19 + .012, -.905, .034); fillc(c, inkk()); disc(c, k * .19 + .026, -.92, .012); fillc(c, (1, 1, 1)); disc(c, k * .045, -.735, .009); fillc(c, inkk())
        curve(c, 'M-.28 -.64 C-.18 -.55 .18 -.55 .28 -.64', lw * 1.1, '161832'); curve(c, 'M-.30 -.665 C-.29 -.64 -.27 -.63 -.25 -.63', lw * .9, '161832'); curve(c, 'M.30 -.665 C.29 -.64 .27 -.63 .25 -.63', lw * .9, '161832'); curve(c, 'M-.27 -.80 C-.22 -.86 -.16 -.88 -.10 -.89', .022, 'FFFFFF', .45)
        if moss > .02: [(oval(c, a, b, q, q * .6), fl8(c, '3E6A3A', .7 * moss)) for a, b, q in ((-.30, -.12, .06), (.22, -.14, .05), (-.2, -.94, .05), (.1, -.52, .04))]
def trout9(c, x, y, s, t=0.0, face=1, tilt=0.0, lid=.35, look=0.0):
    """Swims past and does not think much of any of this. s: its length."""
    w = math.sin(t * 5.0); lw = .018
    with At(c, x, y, s, tilt + .03 * w, face):
        sv(c, f'M-.40 0 C-.50 {.02 * w:.3f} -.56 {-.10 + .06 * w:.3f} -.66 {-.17 + .10 * w:.3f} C-.62 {-.05 + .09 * w:.3f} -.62 {.05 + .09 * w:.3f} -.66 {.17 + .10 * w:.3f} C-.56 {.10 + .06 * w:.3f} -.50 .04 -.40 .02 Z'); fs(c, 'B47A3C', lw)
        sv(c, 'M-.06 -.13 C0 -.25 .10 -.25 .16 -.13 Z'); fs(c, 'B47A3C', lw); sv(c, 'M-.28 -.09 C-.27 -.15 -.21 -.15 -.20 -.10 Z'); fs(c, 'C98A4E', lw); sv(c, 'M-.16 .11 C-.18 .20 -.10 .21 -.04 .13 Z'); fs(c, 'D99A5A', lw)
        B = 'M-.44 .01 C-.30 -.13 -.02 -.17 .20 -.14 C.36 -.12 .47 -.05 .50 .02 C.45 .10 .34 .14 .16 .14 C-.06 .15 -.30 .12 -.44 .01 Z'; sv(c, B); fs(c, 'A8A04E', lw); c.save(); sv(c, B); c.clip(); c.rectangle(-.5, .055, 1.1, .2); fl8(c, 'F2E2B0'); c.rectangle(-.5, -.015, .84, .065); fl8(c, 'E8857A', .85); R = random.Random(4); [(disc(c, R.uniform(-.40, .30), R.uniform(-.14, .02), R.uniform(.008, .016)), fillc(c, inkk(), .75)) for _ in range(46)]; c.restore(); sv(c, B); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke()
        curve(c, 'M.27 -.11 C.32 -.03 .32 .05 .27 .11', lw * .9, '161832'); sv(c, f'M.18 .03 C.12 {.05 + .02 * w:.3f} .08 {.12 + .02 * w:.3f} .10 {.16 + .02 * w:.3f} C.17 .15 .21 .10 .22 .06 Z'); fs(c, 'D99A5A', lw * .9)
        disc(c, .385, -.030, .038); fill_stroke(c, Q('FFF6D8'), lw * .7, inkk()); disc(c, .392 + .012 * look, -.026, .019); fillc(c, inkk()); c.save(); disc(c, .385, -.030, .041); c.clip(); c.rectangle(.33, -.08, .11, .09 * lid + .012); fl8(c, '8A8440'); c.restore(); line(c, [(.345, -.075 + .085 * lid), (.425, -.066 + .085 * lid)], lw * .8, inkk()); curve(c, 'M.495 .030 C.46 .045 .43 .050 .405 .062', lw * .8, '161832')
# ---------------- everybody else ----------------
_SPR = {}
def folk9(c, x, y, s, i, t=0.0, tod='x', mood=None, hop=0.0, flip=1, arms='hang', vest=False):
    """Somebody from town as a ready picture: quick, for crowds. i: who. hop: height in body heights."""
    p = PEOPLE9[i % len(PEOPLE9)]; big = 1 if s > 95 else 0; key = ('folk9', i % len(PEOPLE9), tod, mood, arms, vest, big, round(AMB[0], 2)); S_ = (130, 300)[big]
    def draw(c): zed(c, S_ * .5, S_ * 1.16, S_, p, i * 1.3, 0.0, mood=mood, seed=i, arms='hang', hands=((-.24, -.20), (.24, -.22)) if arms == 'up' else ((-.12, -.06), (.12, -.06)) if arms == 'clap' else None, front=(lambda c: (rr(c, -.125, -.01, .25, .27, .05), fs(c, 'FF7A2E', .022), c.rectangle(-.12, .10, .24, .03), fl8(c, 'FFF3B8'))) if vest else None)
    im = once(key, int(S_), int(S_ * 1.25), draw); k = s / S_; c.save(); c.translate(x, y - hop * s); c.scale(k * flip, k); c.set_source_surface(im, -S_ * .5, -S_ * 1.16); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore(); return p.h
PEOPLE9 = [townie(i) for i in range(48)]
if __name__ == '__main__':
    import sys
    def draw(c, t):
        i = int(t); tod = 'gold' if i < 3 else 'two'; c.set_source_rgb(*rgb('BFE0E8' if i < 3 else '232A68')); c.paint(); t = t * 3.3
        with light_('blue' if i < 3 else 'two'):
            if i in (0, 3): cow9(c, 400, 620, 560, t); cow9(c, 1080, 560, 420, t, vests=4, legs=(0, .4, 0, .5), face=-1); cowhead9(c, 1560, 420, 260, t, look=(-.8, 0)); trout9(c, 1000, 900, 900, t)
            if i in (1, 4): birdie9(c, 220, 980, 620, t, look=(.5, 0)); rocker9(c, 640, 980, 720, t, .06, mood='calm', talk=.5); bust9(c, 1130, 420, 150, 'birdie', t, mood='sing', talk=.6, hands=((-.9, 2.4), (.9, 2.4))); bust9(c, 1620, 420, 150, 'mabel108', t, mood='calm', look=(-.5, 0))
            if i in (2, 5): mabel9(c, 170, 980, 470, t, look=(.5, 0), mood='laugh'); mabel9(c, 420, 980, 470, t, kid=1); todd9(c, 720, 980, 700, t, hat='fire'); bust9(c, 1080, 400, 130, 'mabel', t, talk=.7); bust9(c, 1420, 400, 130, 'todd', t, hat='mayor', mood='uhoh'); toad9(c, 1740, 950, 720, 0, t); [folk9(c, 900 + 110 * q, 1040, 220, q * 3 + 1, vest=q % 2 == 0) for q in range(5)]
    stills(draw, range(6), sys.argv[1], 2, .42)
