"""Who rides the night train (Long 10): the conductor, Wren with her paper crown, her dad who sleeps, the man with the meeting, Jim the flagman of 1952, Gus at 83 and at 8 (both have the ears), people of a Swedish village in 1712, a donkey.
who10 names: 'cond', 'wren', 'dad', 'man', 'jim', 'gus', 'kidgus'. p10(c, who, x, y, s, ...) stands on (x, y) and is s high; b10(c, who, x, y, r, ...) is a bust with its head at (x, y); h10[who] draws only the head. Use after `import widescreen`."""
from rhymefolk import *
SKF, SKW, SKJ10, SKG = 'B97C56', 'E3AE86', 'F6CDB0', 'F1CDB4'
def eyelid(c, x, y, rx, col, lw, up=1): c.new_path(); c.arc(x, y - up * rx * .4, rx * 1.3, math.pi * (.15 if up > 0 else 1.15), math.pi * (.85 if up > 0 else 1.85)); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
def face10(c, mood='calm', look=(0, 0), talk=0.0, blink=0.0, brow='4A2F2A', lw=.105, dx=.37, ey=.06, my=.58, cheek='F08A90', ca=.5, tear=0.0, gap=False, nose='9A5A48', mw=.25, bw=.13, by=-.27, big=1.0, freckles=False, lash=0.0, nosebig=1.0):
    """Eyes, brows, cheeks, nose, mouth. moods: calm, happy, laugh, shock, wide, wet (moved to tears), sad, worry, flat, grim, smug, cross, strict, sleep, soft (small smile). talk: 0..1."""
    ink = inkk(); lx, ly = look[0] * .13, look[1] * .10
    for s in (-1, 1): oval(c, s * .64 + lx * .5, my - .16, .15, .10); fl8(c, cheek, ca)
    if freckles: [(disc(c, s * .60 + q + lx, my - .30 + w, .036), fl8(c, 'C8875E')) for s in (-1, 1) for q, w in ((-.11, .01), (.02, -.05), (.12, .03))]
    m2 = {'soft': 'calm', 'wet': 'worry', 'wide': 'shock'}.get(mood, mood)
    for s in (-1, 1):
        px, py = s * dx + lx, ey + ly
        if mood == 'sleep': c.new_path(); c.arc(px, py - .02, .16, math.pi * .12, math.pi * .88); c.set_source_rgb(*ink); c.set_line_width(lw * .85); c.stroke()
        elif mood in ('happy', 'laugh') and blink < .6: c.new_path(); c.arc(px, py + .06, .16, math.pi * 1.12, math.pi * 1.88); c.set_source_rgb(*ink); c.set_line_width(lw * .9); c.stroke()
        elif blink > .6: line(c, [(px - .15, py + .02), (px + .15, py + .02)], lw * .85, ink)
        elif mood in ('shock', 'wide'): oval(c, px, py, .21 * big, .25 * big); fill_stroke(c, Q((1, 1, 1)), lw * .6, ink); oval(c, px + lx * .6, py + ly * .6, .09, .11); fillc(c, ink)
        elif mood == 'wet':
            oval(c, px, py, .165, .215); fillc(c, ink); oval(c, px + .05, py - .08, .062, .070); fillc(c, (1, 1, 1)); oval(c, px - .05, py + .09, .040, .045); fillc(c, (1, 1, 1), .85); c.new_path(); c.arc(px, py - .02, .205, math.pi * .20, math.pi * .80); c.set_source_rgba(.75, .90, 1, .95); c.set_line_width(lw * .62); c.stroke()
        else: oval(c, px, py, .125, .185); fillc(c, ink); oval(c, px + .04, py - .078, .045, .070); fillc(c, (1, 1, 1), max(.6, AMB[0]))
        if lash > 0 and mood != 'sleep' and blink < .6: line(c, [(px + s * .13, py - .10), (px + s * .23, py - .17)], lw * .55, ink)
    if tear > 0:
        for s in (-1, 1): q = (tear + (0 if s > 0 else .35)) % 1.0; sv(c, f'M{s * dx + lx} {ey + .20 + .55 * q - .13} C{s * dx + lx + .10} {ey + .20 + .55 * q} {s * dx + lx + .08} {ey + .30 + .55 * q} {s * dx + lx} {ey + .30 + .55 * q} C{s * dx + lx - .08} {ey + .30 + .55 * q} {s * dx + lx - .10} {ey + .20 + .55 * q} {s * dx + lx} {ey + .20 + .55 * q - .13} Z'); fillc(c, 'BFE6FF', .95 * (1 - ramp(q, .8, 1)))
    B_ = {'wet': (-.05, .10), 'wide': (-.10, .07), 'soft': (-.03, .02), 'happy': (-.07, 0), 'laugh': (-.09, 0), 'sleep': (.02, .03)}.get(mood) or BROW.get(mood, (0, 0)); d, a = B_; bc = mix(Q(brow), ink, .25)
    [line(c, [(s * dx - s * bw + lx * .9, by + ly + d - a), (s * dx + s * bw + lx * .9, by + ly + d + a)], lw * .78, bc) for s in (-1, 1)]
    curve(c, f'M{lx * 1.4 - .06 * nosebig:.3f} {ey + .24 + ly:.3f} C{lx * 1.4 - .03:.3f} {ey + .24 + .08 * nosebig + ly:.3f} {lx * 1.4 + .05 * nosebig:.3f} {ey + .24 + .08 * nosebig + ly:.3f} {lx * 1.4 + .07 * nosebig:.3f} {ey + .25 + ly:.3f}', lw * .75, nose)
    if mood == 'sleep':
        o = .05 + .05 * talk; oval(c, lx, my + .04, .10, .06 + o); fill_stroke(c, Q('6A1F30'), lw * .6, ink)
    elif mood == 'soft' and talk < .08: c.new_path(); c.arc(lx, my - .10 + ly, .16, math.pi * .22, math.pi * .78); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    elif mood == 'wet' and talk < .08: c.new_path(); c.move_to(lx - .17, my + .03); c.curve_to(lx - .06, my - .04, lx + .05, my + .10, lx + .17, my - .01); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    else: mouth9(c, m2, talk, look, my, lw, mw, gap=gap)
def ears10(c, skin, r=.18, x=.98, y=.12, lw=.09):
    for s in (-1, 1): oval(c, s * x, y, r * .92, r); fs(c, skin, lw); c.new_path(); c.arc(s * (x + r * .16), y, r * .48, math.pi * (1.35 if s < 0 else -.35), math.pi * (.65 if s < 0 else .35) + (2 * math.pi if s < 0 else 0)); c.set_source_rgba(*mix(Q(skin), inkk(), .45), .9); c.set_line_width(lw * .7); c.stroke()

# ---------------- heads (unit circle) ----------------
def railcap10(c, col, band, badge, lw, word=None, visor='23264A', high=1.0):
    """A railroad cap: round top, band, shiny visor, a plate in front."""
    sv(c, f'M-1.06 -.42 C-1.24 {-.86 * high} -1.02 {-1.30 * high} 0 {-1.32 * high} C1.02 {-1.30 * high} 1.24 {-.86 * high} 1.06 -.42 C.60 -.66 -.60 -.66 -1.06 -.42 Z'); fs(c, col, lw); sv(c, 'M-1.05 -.40 C-.62 -.66 .62 -.66 1.05 -.40 L1.03 -.66 C.60 -.90 -.60 -.90 -1.03 -.66 Z'); fs(c, band, lw * .85)
    sv(c, 'M-.92 -.44 C-.50 -.64 .50 -.64 .92 -.44 C.80 -.16 .40 -.20 0 -.20 C-.40 -.20 -.80 -.16 -.92 -.44 Z'); fs(c, visor, lw); curve(c, 'M-.62 -.40 C-.30 -.50 .10 -.50 .34 -.46', lw * .5, 'FFFFFF', .45)
    if word: w = .30 + .105 * len(word); rr(c, -w / 2 - .12, -1.12, w + .24, .34, .06); fs(c, badge, lw * .75); text(c, word, 0, -.865, .25, inkk())
    else: disc(c, 0, -.94, .19); fs(c, badge, lw * .75); c.new_path(); c.arc(0, -.90, .085, math.pi, 2 * math.pi); c.close_path(); fl8(c, 'E8503A'); [line(c, [(math.sin(q) * .10, -.905 - math.cos(q) * .10), (math.sin(q) * .145, -.905 - math.cos(q) * .145)], .028, Q('E8503A')) for q in (-1.1, -.55, 0, .55, 1.1)]
def hcond(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, tear=0.0, **_):
    with At(c, x, y, r, tilt):
        lw = .105
        for s in (-1, 1): [(disc(c, s * a, b, q), fs(c, '3A3040', lw * .9)) for a, b, q in ((.98, -.18, .30), (1.08, .22, .28), (.98, .58, .25))]
        disc(c, 0, 0, 1); fs(c, SKF, lw); [(disc(c, s * 1.02, .52, .075), fs(c, 'FFC23D', lw * .6)) for s in (-1, 1)]
        face10(c, mood, look, talk, blink, '3A3040', lw, cheek='E86A6A', ca=.42, lash=1.0, nose='7A4630', tear=tear); curve(c, 'M-.99 -.10 C-.96 -.30 -.90 -.42 -.80 -.50', lw * .9, '9C97AC'); railcap10(c, '2F3F86', 'C93A4E', 'FFC23D', lw)
def hwren(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, crown=1.0, pencil=1.0, tear=0.0, **_):
    with At(c, x, y, r, tilt):
        lw = .105; hc = '3B2A3A'; ears10(c, SKW, .17); sv(c, 'M-1.12 .56 C-1.44 -.50 -.96 -1.26 0 -1.24 C.96 -1.26 1.44 -.50 1.12 .56 C1.02 .74 .82 .72 .74 .58 L-.74 .58 C-.82 .72 -1.02 .74 -1.12 .56 Z'); fs(c, hc, lw); disc(c, 0, 0, 1); fs(c, SKW, lw)
        face10(c, mood, look, talk, blink, hc, lw, gap=True, by=-.33, tear=tear)
        for s in (-1, 1): oval(c, s * .38 + look[0] * .08, .07 + look[1] * .05, .30, .30); c.set_source_rgb(*inkk()); c.set_line_width(lw * 1.35); c.stroke_preserve(); c.set_source_rgb(*Q('FF9A3C')); c.set_line_width(lw * .62); c.stroke()
        line(c, [(-.09 + look[0] * .08, .04), (.09 + look[0] * .08, .04)], lw * .9, Q('FF9A3C')); sv(c, 'M-1.03 .02 C-1.10 -.82 -.60 -1.16 0 -1.14 C.60 -1.16 1.10 -.82 1.03 .02 C.92 -.30 .78 -.44 .60 -.40 C.44 -.34 .28 -.44 .16 -.50 C.02 -.36 -.20 -.34 -.34 -.46 C-.50 -.30 -.86 -.40 -1.03 .02 Z'); fs(c, hc, lw)
        if pencil > .5:
            with At(c, 1.02, -.20, 1, -.62): rr(c, -.10, -.62, .17, .92, .03); fs(c, 'FFC23D', lw * .75); sv(c, 'M-.10 .30 L-.015 .52 L.07 .30 Z'); fs(c, 'F2D9B4', lw * .6); rr(c, -.10, -.74, .17, .15, .04); fs(c, 'F08AA0', lw * .6)
        if crown > .5:
            with At(c, .04, -.92, 1, .07): sv(c, 'M-.72 .10 L-.80 -.60 L-.44 -.34 L-.20 -.80 L.02 -.36 L.28 -.82 L.48 -.34 L.84 -.56 L.74 .10 C.30 -.02 -.30 -.02 -.72 .10 Z'); fs(c, 'FFD34E', lw); [(disc(c, a, b, .075), fs(c, 'F2578A', lw * .5)) for a, b in ((-.80, -.62), (-.20, -.82), (.28, -.84), (.84, -.58))]; text(c, '29', .03, -.02, .27, inkk())
def hdad(c, x, y, r, mood='sleep', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, pillow=1.0, **_):
    with At(c, x, y, r, tilt):
        lw = .105; hc = '3B2A3A'; ears10(c, SKW, .19); disc(c, 0, 0, 1); fs(c, SKW, lw); sv(c, 'M-1.0 .06 C-.98 .20 -.90 .98 0 1.06 C.90 .98 .98 .20 1.0 .06 C.82 .28 .66 .30 .46 .32 C.20 .24 -.20 .24 -.46 .32 C-.66 .30 -.82 .28 -1.0 .06 Z'); fs(c, hc, lw); face10(c, mood, look, talk, blink, hc, lw, my=.60, by=-.22); sv(c, 'M-1.04 .02 C-1.22 -.86 -.62 -1.28 .10 -1.20 C.86 -1.22 1.20 -.70 1.04 .02 C.92 -.36 .66 -.62 .30 -.60 C-.10 -.44 -.62 -.52 -.80 -.42 C-.92 -.30 -.98 -.14 -1.04 .02 Z'); fs(c, hc, lw)
        if pillow > .5: sv(c, 'M-1.10 .34 C-1.52 .40 -1.60 1.02 -1.14 1.26 C-.50 1.50 .50 1.50 1.14 1.26 C1.60 1.02 1.52 .40 1.10 .34 C1.00 .86 .52 1.06 0 1.06 C-.52 1.06 -1.00 .86 -1.10 .34 Z'); fs(c, '4FA8C8', lw)
def hman(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, **_):
    with At(c, x, y, r, tilt):
        lw = .105; hc = '6B5344'; ears10(c, 'F2C7A2', .17); disc(c, 0, 0, 1); fs(c, 'F2C7A2', lw); face10(c, mood, look, talk, blink, hc, lw, my=.66, by=-.30); lx = look[0] * .13
        sv(c, f'M{lx} .38 C{lx + .16} .30 {lx + .34} .36 {lx + .44} .50 C{lx + .28} .56 {lx + .12} .52 {lx} .46 C{lx - .12} .52 {lx - .28} .56 {lx - .44} .50 C{lx - .34} .36 {lx - .16} .30 {lx} .38 Z'); fs(c, hc, lw * .7); sv(c, 'M-1.02 -.10 C-1.10 -.84 -.60 -1.20 .06 -1.18 C.80 -1.18 1.10 -.70 1.02 -.10 C.92 -.44 .80 -.60 .62 -.70 C.20 -.58 -.40 -.62 -.70 -.78 C-.86 -.58 -.96 -.36 -1.02 -.10 Z'); fs(c, hc, lw); curve(c, 'M-.66 -.80 C-.40 -.98 .10 -1.02 .40 -.98', lw * .6, 'A48870', .9)
def hjim(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, tear=0.0, cap=1.0, **_):
    with At(c, x, y, r, tilt):
        lw = .105; hc = 'C9682E'; ears10(c, SKJ10, .33, 1.10, .10, .10); disc(c, 0, 0, 1); fs(c, SKJ10, lw); face10(c, mood, look, talk, blink, hc, lw, freckles=True, tear=tear)
        for s in (-1, 1): sv(c, f'M{s * 1.00} .02 C{s * 1.02} -.20 {s * .98} -.38 {s * .88} -.50 L{s * .70} -.44 C{s * .82} -.30 {s * .84} -.12 {s * .84} .02 Z'); fs(c, hc, lw * .8)
        sv(c, 'M-.36 -.46 C-.20 -.24 .02 -.26 .16 -.44 C.24 -.26 .42 -.24 .54 -.46 Z'); fs(c, hc, lw * .8)
        railcap10(c, '39466E', '39466E', 'F2C14E', lw, 'FLAGMAN', '1E2136')
def hgus(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, tear=0.0, glasses=1.0, **_):
    with At(c, x, y, r, tilt):
        lw = .105; hc = 'F4F1EC'; ears10(c, SKG, .36, 1.12, .12, .10); disc(c, 0, 0, 1); fs(c, SKG, lw)
        for s in (-1, 1): sv(c, f'M{s * .98} .10 C{s * 1.22} -.02 {s * 1.24} -.36 {s * 1.00} -.52 L{s * .78} -.46 C{s * .86} -.26 {s * .88} -.08 {s * .86} .08 Z'); fs(c, hc, lw * .85)
        face10(c, mood, look, talk, blink, 'D9D5D2', lw, my=.70, by=-.24, bw=.17, freckles=True, tear=tear, nosebig=1.5); lx = look[0] * .13; [curve(c, f'M{s * .16} {-.40} C{s * .30} {-.45} {s * .46} {-.44} {s * .60} {-.38}', lw * .4, 'B98A70', .8) for s in (-1, 1)]; [curve(c, f'M{s * .74} .10 C{s * .82} .06 {s * .86} .0 {s * .88} -.06', lw * .4, 'B98A70', .8) for s in (-1, 1)]
        up = .06 * talk; sv(c, f'M{lx} {.40 - up} C{lx + .20} {.30 - up} {lx + .52} {.38 - up} {lx + .62} {.66 - up} C{lx + .40} {.70 - up} {lx + .16} {.66 - up} {lx} {.56 - up} C{lx - .16} {.66 - up} {lx - .40} {.70 - up} {lx - .62} {.66 - up} C{lx - .52} {.38 - up} {lx - .20} {.30 - up} {lx} {.40 - up} Z'); fs(c, hc, lw * .85)
        if glasses > .5:
            for s in (-1, 1): oval(c, s * .37 + look[0] * .06, .12, .25, .23); c.set_source_rgb(*inkk()); c.set_line_width(lw * 1.0); c.stroke_preserve(); c.set_source_rgb(*Q('F2C14E')); c.set_line_width(lw * .45); c.stroke()
            line(c, [(-.12 + look[0] * .06, .10), (.12 + look[0] * .06, .10)], lw * .7, Q('F2C14E'))
        railcap10(c, 'B8344A', '7A2036', 'F2C14E', lw, 'STATION', '23264A')
def hkidgus(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, tear=0.0, **_):
    with At(c, x, y, r, tilt):
        lw = .105; hc = 'D9743A'; ears10(c, SKJ10, .40, 1.14, .14, .10); disc(c, 0, 0, 1); fs(c, SKJ10, lw); face10(c, mood, look, talk, blink, hc, lw, gap=True, freckles=True, tear=tear); sv(c, 'M-1.0 -.14 C-1.10 -.84 -.60 -1.16 -.16 -1.14 C-.20 -1.46 .16 -1.50 .16 -1.18 C.40 -1.46 .66 -1.24 .44 -1.06 C.86 -.98 1.08 -.62 1.0 -.14 C.84 -.44 .70 -.56 .52 -.58 C.30 -.46 .10 -.52 0 -.64 C-.20 -.46 -.60 -.46 -.72 -.56 C-.86 -.44 -.94 -.30 -1.0 -.14 Z'); fs(c, hc, lw)
def hswede(c, x, y, r, kind=0, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, **_):
    """1712. kind: 0 tricorne and beard, 1 bonnet, 2 tricorne and long hair, 3 bride with a crown of leaves, 4 groom, 5 girl with a kerchief, 6 parson."""
    with At(c, x, y, r, tilt):
        lw = .105; hc = ('B98A4A', 'E8D9A8', 'D8C08A', 'E8D9A8', 'C9A05A', 'E8D9A8', 'EDEAE4')[kind]; sk = 'F6D8C0'; ears10(c, sk, .16)
        if kind in (2, 4, 6): [(sv(c, f'M{s * .70} -.70 C{s * 1.34} -.40 {s * 1.30} .70 {s * 1.16} 1.10 C{s * .90} 1.20 {s * .74} .96 {s * .80} .60 Z'), fs(c, hc, lw)) for s in (-1, 1)]
        if kind in (3,): [([(oval(c, s * (1.02 + .04 * i), .30 + .34 * i, .20, .20), fs(c, hc, lw * .9)) for i in range(3)]) for s in (-1, 1)]
        disc(c, 0, 0, 1); fs(c, sk, lw)
        if kind == 0: sv(c, 'M-.98 .06 C-.94 .90 -.40 1.36 0 1.40 C.40 1.36 .94 .90 .98 .06 C.70 .40 .50 .34 .30 .30 L-.30 .30 C-.50 .34 -.70 .40 -.98 .06 Z'); fs(c, hc, lw)
        face10(c, mood, look, talk, blink, hc, lw, my=.60, lash=1.0 if kind in (1, 3, 5) else 0)
        if kind in (0, 2, 4): sv(c, 'M-1.02 -.30 C-.60 -.62 .60 -.62 1.02 -.30 C1.0 -.90 .60 -1.16 0 -1.16 C-.60 -1.16 -1.0 -.90 -1.02 -.30 Z'); fs(c, '3A3040', lw); sv(c, 'M-1.52 -.36 C-1.30 -.86 -.70 -.94 0 -.64 C.70 -.94 1.30 -.86 1.52 -.36 C.90 -.56 .40 -.44 0 -.36 C-.40 -.44 -.90 -.56 -1.52 -.36 Z'); fs(c, '3A3040', lw)
        elif kind == 1: sv(c, 'M-1.10 .20 C-1.34 -.86 -.70 -1.40 0 -1.38 C.70 -1.40 1.34 -.86 1.10 .20 C.96 -.30 .60 -.62 0 -.62 C-.60 -.62 -.96 -.30 -1.10 .20 Z'); fs(c, 'F6F2EA', lw); curve(c, 'M-1.0 -.20 C-.86 -.76 -.50 -1.0 0 -1.0 C.50 -1.0 .86 -.76 1.0 -.20', lw * .5, 'B9B0A4')
        elif kind == 5: sv(c, 'M-1.08 .30 C-1.24 -.80 -.66 -1.24 0 -1.22 C.66 -1.24 1.24 -.80 1.08 .30 C.90 -.36 .50 -.60 0 -.60 C-.50 -.60 -.90 -.36 -1.08 .30 Z'); fs(c, '8A5A4A', lw)
        elif kind == 3: sv(c, 'M-1.02 -.06 C-1.10 -.84 -.60 -1.16 0 -1.14 C.60 -1.16 1.10 -.84 1.02 -.06 C.80 -.50 .40 -.60 0 -.60 C-.40 -.60 -.80 -.50 -1.02 -.06 Z'); fs(c, hc, lw); [(oval(c, .98 * math.sin(q), -.18 - .92 * math.cos(q), .17, .11, q), fs(c, '6E7A4A', lw * .6)) for q in (-1.2, -.9, -.6, -.3, 0, .3, .6, .9, 1.2)]; [(disc(c, .98 * math.sin(q), -.22 - .96 * math.cos(q), .085), fs(c, 'FFFFFF', lw * .5)) for q in (-.75, -.15, .45, 1.05)]
        else: sv(c, 'M-1.0 -.20 C-1.06 -.80 -.56 -1.10 0 -1.08 C.56 -1.10 1.06 -.80 1.0 -.20 C.60 -.62 -.60 -.62 -1.0 -.20 Z'); fs(c, hc, lw)
h10 = dict(cond=hcond, wren=hwren, dad=hdad, man=hman, jim=hjim, gus=hgus, kidgus=hkidgus)

# ---------------- clothes ----------------
def _coat(col, btn='FFC23D', tie=None, two=False, belt=None, pocket=None):
    def f(c, sh, hip, w):
        ink = inkk(); x0, y0 = sh; x1, y1 = hip; line(c, [(x0, y0 + w * .5), (x1, y1 + w * .30)], w * .05, ink, .8)
        for i in range(3): q = (i + .8) / 3.4; [(disc(c, lerp(x0, x1, q) + k * w * .16, lerp(y0 + w * .3, y1 + w * .2, q), w * .055), fl8(c, btn)) for k in ((-1, 1) if two else (1,))]
        if tie: poly(c, [(x0 - w * .11, y0 + w * .16), (x0 + w * .11, y0 + w * .16), (x0 + w * .07, y0 + w * .62), (x0, y0 + w * .74), (x0 - w * .07, y0 + w * .62)]); fs(c, tie, w * .05)
        if belt: line(c, [(x1 - w * .52, y1 - w * .06), (x1 + w * .52, y1 - w * .06)], w * .16, Q(belt))
        if pocket: rr(c, x1 + w * .06, y1 - w * .36, w * .36, w * .30, w * .04); c.set_source_rgba(*ink, .7); c.set_line_width(w * .05); c.stroke()
    return f
def _vestgus(c, sh, hip, w):
    x0, y0 = sh; x1, y1 = hip; [(poly(c, [(x0 + k * w * .10, y0 + w * .34), (x0 + k * w * .52, y0 + w * .10), (x1 + k * w * .52, y1 + w * .30), (x1 + k * w * .02, y1 + w * .34)]), fs(c, '6A3A4E', w * .06)) for k in (-1, 1)]; [(disc(c, x1, lerp(y0 + w * .6, y1 + w * .2, q / 2), w * .05), fl8(c, 'F2C14E')) for q in range(3)]
def _stripes(col):
    def f(c, sh, hip, w): [line(c, [(lerp(sh[0], hip[0], q) - w * .46, lerp(sh[1] + w * .3, hip[1] + w * .3, q)), (lerp(sh[0], hip[0], q) + w * .46, lerp(sh[1] + w * .3, hip[1] + w * .3, q))], w * .15, Q(col)) for q in (.12, .46, .80)]
    return f
W10 = dict(cond=dict(coat='3A4FA0', legs='2A3466', boot='2A2438', hand=SKF, over=_coat('3A4FA0', two=True, tie='C93A4E')), wren=dict(coat='9A6FD0', sleeve='F2B8D0', legs='4A6AB0', boot='FF7A5A', hand=SKW, hr=.215, hw=.058, wide=.95, over=_stripes('B48CE4')), dad=dict(coat='5A8A6A', legs='4A4458', boot='7A5238', hand=SKW, wide=1.15),
           man=dict(coat='7C8092', legs='5C6074', boot='2A2438', hand='F2C7A2', over=_coat('7C8092', btn='D8DAE4', tie='C93A4E')), jim=dict(coat='3A4668', legs='2C3450', boot='2A2230', hand=SKJ10, over=_coat('3A4668', btn='F2C14E', pocket=True)), gus=dict(coat='F2E6D2', legs='4A4458', boot='3A2A2E', hand=SKG, wide=1.05, over=_vestgus),
           kidgus=dict(coat='4A9A8A', legs='6B5A4A', boot='7A4A30', hand=SKJ10, hr=.225, hw=.058, over=_stripes('F2E6C8')))
def p10(c, who, x, y, s, t=0.0, feet=None, hands=None, lean=0.0, crouch=0.0, facing=1, up=0.0, over2=None, behind=None, skirt=None, kind=0, **face):
    """Somebody from head to toe."""
    if who == 'swede': co = SWC[kind]; hf = lambda c, x, y, r: hswede(c, x, y, r, kind, t=t, **face)
    else: co = W10[who]; hf = lambda c, x, y, r: h10[who](c, x, y, r, t=t, **face)
    k = {q: v for q, v in co.items() if q not in ('over',)}; ov = co.get('over')
    def over(c, sh, hip, w):
        if ov: ov(c, sh, hip, w)
        if over2: over2(c, sh, hip, w)
    return body9(c, x, y, s, hf, feet=feet, hands=hands, lean=lean, crouch=crouch, facing=facing, up=up, over=over, behind=behind, **{**k, **({'skirt': skirt} if skirt else {})})
def _apron(c, sh, hip, w): poly(c, [(hip[0] - w * .34, hip[1] - w * .30), (hip[0] + w * .34, hip[1] - w * .30), (hip[0] + w * .46, hip[1] + w * .86), (hip[0] - w * .46, hip[1] + w * .86)]); fs(c, 'F6F2EA', w * .05)
def _long(c, sh, hip, w): poly(c, [(sh[0] - w * .44, sh[1] + w * .20), (sh[0] + w * .44, sh[1] + w * .20), (hip[0] + w * .86, hip[1] + w * .86), (hip[0] - w * .86, hip[1] + w * .86)]); fs(c, '6A5A50', w * .06); line(c, [(sh[0], sh[1] + w * .2), (hip[0], hip[1] + w * .84)], w * .06, inkk()); [(disc(c, sh[0] + w * .12, sh[1] + w * (.45 + .32 * i), w * .05), fl8(c, 'F2E6C8')) for i in range(4)]
SWC = [dict(coat='6A5A50', legs='E8E0D0', boot='3A2A2E', hand='F6D8C0', over=_long, wide=1.1), dict(coat='8A6A5A', legs='E8E0D0', boot='3A2A2E', hand='F6D8C0', skirt='5A4A4A', over=_apron), dict(coat='7A7060', legs='E8E0D0', boot='3A2A2E', hand='F6D8C0', over=_long), dict(coat='FBF7EE', legs='E8E0D0', boot='8A6A5A', hand='F6D8C0', skirt='FBF7EE'), dict(coat='4A4048', legs='E8E0D0', boot='2A2230', hand='F6D8C0', over=_long), dict(coat='A88A6A', legs='E8E0D0', boot='3A2A2E', hand='F6D8C0', skirt='7A6A5A', over=_apron), dict(coat='2E2A30', legs='2E2A30', boot='2A2230', hand='F6D8C0', skirt='2E2A30')]
def arm10(c, a, h, r, bend, col, hand, w=.39): e = joint(*a, *h, r * 1.15, r * 1.1, bend); line(c, [a, e, h], r * (w + .19), inkk()); line(c, [a, e, h], r * w, Q(col)); disc(c, *h, r * .27); fs(c, hand, r * .10)
def b10(c, who, x, y, r, t=0.0, hands=None, bends=(1, -1), front=(True, True), blanket=None, kind=0, **face):
    """From the waist up. hands: offsets from the head in units of r (None: no arm). blanket: a colour, over the shoulders and the head."""
    co = SWC[kind] if who == 'swede' else W10[who]; wd = {'wren': .92, 'kidgus': .92, 'dad': 1.20, 'gus': 1.06}.get(who, 1.05); lw = r * .115; a = [(x + s * r * .78 * wd, y + r * 1.72) for s in (-1, 1)]; hands = hands or ((-1.0 * wd, 3.2), (1.0 * wd, 3.2)); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]; sl = co.get('sleeve') or co['coat']
    if blanket: sv(c, f'M{x} {y - r * 1.62} C{x + r * 1.5} {y - r * 1.6} {x + r * 1.56} {y - r * .1} {x + r * 1.34} {y + r * 1.0} C{x + r * 1.9} {y + r * 1.8} {x + r * 2.1} {y + r * 4} {x + r * 2.1} {y + r * 9} L{x - r * 2.1} {y + r * 9} C{x - r * 2.1} {y + r * 4} {x - r * 1.9} {y + r * 1.8} {x - r * 1.34} {y + r * 1.0} C{x - r * 1.56} {y - r * .1} {x - r * 1.5} {y - r * 1.6} {x} {y - r * 1.62} Z'); fs(c, blanket, lw)
    [arm10(c, a[i], H_[i], r, bends[i], sl, co['hand']) for i in (0, 1) if H_[i] and not front[i]]
    c.new_path(); c.move_to(x - r * 1.18 * wd, y + r * 9); c.curve_to(x - r * 1.22 * wd, y + r * 1.9, x - r * 1.02 * wd, y + r * 1.14, x, y + r * 1.02); c.curve_to(x + r * 1.02 * wd, y + r * 1.14, x + r * 1.22 * wd, y + r * 1.9, x + r * 1.18 * wd, y + r * 9); c.close_path(); fs(c, co['coat'], lw)
    if who in ('cond', 'jim', 'man', 'swede'):
        two = who == 'cond'; line(c, [(x, y + r * 1.4), (x, y + r * 9)], r * .06, inkk(), .8); [(disc(c, x + k * r * .30, y + r * (1.85 + .62 * i), r * .095), fs(c, 'FFC23D' if who != 'man' else 'D8DAE4', lw * .4)) for i in range(5) for k in ((-1, 1) if two else (1,))]
        [(sv(c, f'M{x} {y + r * 1.86} L{x + s * r * .30} {y + r * 1.04} L{x + s * r * .78} {y + r * 1.20} L{x + s * r * .50} {y + r * 1.78} Z'), fs(c, mix(rgb(co['coat']), INK, .18), lw * .7)) for s in (-1, 1)]
        if who in ('cond', 'man'): poly(c, [(x - r * .13, y + r * 1.10), (x + r * .13, y + r * 1.10), (x + r * .10, y + r * 1.66), (x, y + r * 1.82), (x - r * .10, y + r * 1.66)]); fs(c, 'C93A4E', lw * .6)
        if who == 'jim': rr(c, x - r * .52, y + r * .90, r * 1.04, r * .34, r * .15); fs(c, 'A8483A', lw * .8)
    elif who == 'gus':
        [(sv(c, f'M{x + s * r * .10} {y + r * 2.1} L{x + s * r * .52} {y + r * 1.08} L{x + s * r * 1.02} {y + r * 1.30} L{x + s * r * 1.12} {y + r * 9} L{x + s * r * .04} {y + r * 9} Z'), fs(c, '6A3A4E', lw * .85)) for s in (-1, 1)]; [(disc(c, x, y + r * (2.5 + .6 * i), r * .085), fs(c, 'F2C14E', lw * .4)) for i in range(4)]; poly(c, [(x - r * .36, y + r * .98), (x, y + r * 1.20), (x + r * .36, y + r * .98), (x + r * .36, y + r * 1.40), (x, y + r * 1.20), (x - r * .36, y + r * 1.40)]); fs(c, 'C93A4E', lw * .7)
    else:
        if who in ('wren', 'kidgus'): c.save(); c.new_path(); c.move_to(x - r * 1.18 * wd, y + r * 9); c.curve_to(x - r * 1.22 * wd, y + r * 1.9, x - r * 1.02 * wd, y + r * 1.14, x, y + r * 1.02); c.curve_to(x + r * 1.02 * wd, y + r * 1.14, x + r * 1.22 * wd, y + r * 1.9, x + r * 1.18 * wd, y + r * 9); c.close_path(); c.clip(); [line(c, [(x - r * 1.3, y + r * (1.65 + .62 * i)), (x + r * 1.3, y + r * (1.65 + .62 * i))], r * .24, Q('B48CE4' if who == 'wren' else 'F2E6C8')) for i in range(7)]; c.restore()
        rr(c, x - r * .56, y + r * .86, r * 1.12, r * .38, r * .18); fs(c, mix(rgb(co['coat']), INK, .16), lw * .8)
    if blanket: [(sv(c, f'M{x + s * r * 1.30} {y + r * .95} C{x + s * r * .95} {y + r * 1.5} {x + s * r * .50} {y + r * 1.9} {x + s * r * .10} {y + r * 2.3} L{x + s * r * .14} {y + r * 9} L{x + s * r * 2.1} {y + r * 9} C{x + s * r * 2.1} {y + r * 4} {x + s * r * 1.9} {y + r * 1.8} {x + s * r * 1.30} {y + r * .95} Z'), fs(c, blanket, lw)) for s in (-1, 1)]
    (hswede(c, x, y, r, kind, t=t, **face) if who == 'swede' else h10[who](c, x, y, r, t=t, **face))
    if blanket: sv(c, f'M{x - r * 1.36} {y + r * 1.02} C{x - r * 1.66} {y - r * .3} {x - r * 1.44} {y - r * 1.68} {x} {y - r * 1.70} C{x + r * 1.44} {y - r * 1.68} {x + r * 1.66} {y - r * .3} {x + r * 1.36} {y + r * 1.02} C{x + r * 1.18} {y + r * .3} {x + r * 1.20} {y - r * 1.06} {x} {y - r * 1.10} C{x - r * 1.20} {y - r * 1.06} {x - r * 1.18} {y + r * .3} {x - r * 1.36} {y + r * 1.02} Z'); fs(c, blanket, lw)
    [arm10(c, a[i], H_[i], r, bends[i], sl, co['hand']) for i in (0, 1) if H_[i] and front[i]]

# ---------------- a donkey who has all night ----------------
def donkey10(c, x, y, s, t=0.0, face=1, chew=1.0, lid=.45, look=0.0):
    with At(c, x, y, s, 0, face):
        lw = .026; g, d, b = '9A93A8', '7C7590', 'F2EADC'; sw = .05 * math.sin(t * 2.2)
        curve(c, f'M-.46 -.60 C-.60 -.56 {-.62 + sw} -.36 {-.58 + sw} -.24', .055, '161832'); curve(c, f'M-.46 -.60 C-.60 -.56 {-.62 + sw} -.36 {-.58 + sw} -.24', .026, g); oval(c, -.58 + sw, -.20, .035, .06); fs(c, '4A4458', lw)
        for lx, col in ((-.34, d), (.22, d), (-.42, g), (.30, g)): line(c, [(lx, -.36), (lx, -.05)], .095 + lw * 1.6, inkk()); line(c, [(lx, -.36), (lx, -.05)], .095, Q(col)); rr(c, lx - .058, -.055, .116, .06, .015); fs(c, '4A4458', lw)
        sv(c, 'M-.48 -.66 C-.20 -.72 .16 -.70 .36 -.70 C.48 -.60 .46 -.40 .36 -.32 C.10 -.24 -.30 -.24 -.46 -.32 C-.56 -.42 -.56 -.60 -.48 -.66 Z'); fs(c, g, lw); sv(c, 'M-.36 -.30 C-.10 -.24 .12 -.25 .28 -.29 C.10 -.36 -.20 -.36 -.36 -.30 Z'); fl8(c, b)
        line(c, [(.32, -.56), (.52, -.86)], .20 + lw * 1.6, inkk()); line(c, [(.32, -.56), (.52, -.86)], .20, Q(g)); [line(c, [(.24 + .055 * i, -.70 - .075 * i), (.20 + .055 * i, -.79 - .075 * i)], .05, Q('4A4458')) for i in range(5)]
        for s_, k in ((-.05, d), (.07, g)): sv(c, f'M{.50 + s_} -1.00 C{.36 + s_} -1.16 {.38 + s_} -1.34 {.46 + s_ + sw * .4} -1.42 C{.58 + s_} -1.30 {.62 + s_} -1.12 {.58 + s_} -1.00 Z'); fs(c, k, lw)
        k = .012 * math.sin(t * 6) * chew; sv(c, 'M.42 -.98 C.46 -1.10 .66 -1.10 .72 -.98 L.92 -.76 C.98 -.62 .84 -.54 .72 -.58 L.46 -.72 C.38 -.80 .38 -.90 .42 -.98 Z'); fs(c, g, lw); sv(c, f'M.78 -.84 C.94 -.86 1.02 {-.70 + k} .94 {-.60 + k} C.86 {-.52 + k} .72 {-.54 + k} .70 -.64 Z'); fs(c, b, lw); oval(c, .92, -.72 + k, .016, .022); fillc(c, inkk()); curve(c, f'M.74 {-.60 + k} C.80 {-.57 + k} .86 {-.57 + k} .90 {-.60 + k}', .014, '4A4458')
        disc(c, .62, -.88, .050); fill_stroke(c, Q((1, 1, 1)), lw * .6, inkk()); disc(c, .635 + .012 * look, -.875, .024); fillc(c, inkk()); c.save(); disc(c, .62, -.88, .052); c.clip(); c.rectangle(.56, -.94, .12, .12 * lid * .95); fl8(c, d); c.restore(); line(c, [(.57, -.936 + .114 * lid), (.67, -.936 + .114 * lid)], .014, inkk())
if __name__ == '__main__':
    import sys
    def draw(c, t):
        i = int(t); c.set_source_rgb(*rgb(('BFD8E8', '161B45')[i % 2])); c.paint(); t = t * 3.1
        with light_('blue' if i % 2 == 0 else 'two'):
            if i < 2: b10(c, 'cond', 260, 330, 130, t, talk=.5, mood='calm'); b10(c, 'wren', 700, 360, 130, t, mood='laugh'); b10(c, 'dad', 1130, 330, 130, t, tilt=.12); b10(c, 'man', 1580, 330, 130, t, mood='worry', look=(.5, 0)); [p10(c, w, 200 + 330 * j, 1040, h, t, mood=m) for j, (w, h, m) in enumerate((('cond', 440, 'calm'), ('wren', 300, 'calm'), ('dad', 450, 'sleep'), ('man', 440, 'flat'), ('jim', 460, 'calm'), ('gus', 420, 'soft')))]
            elif i < 4: b10(c, 'jim', 260, 330, 130, t, mood='wet', tear=.3); b10(c, 'gus', 760, 330, 130, t, mood='wet', talk=0); b10(c, 'kidgus', 1230, 360, 130, t, mood='calm', look=(.5, 0)); b10(c, 'cond', 1660, 360, 120, t, blanket='C93A4E', mood='worry'); [p10(c, 'swede', 170 + 230 * j, 1040, 400, t, kind=j) for j in range(7)]; donkey10(c, 1740, 1040, 330, t)
    stills(draw, range(4), sys.argv[1], 2, .42)
