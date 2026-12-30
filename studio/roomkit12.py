"""Rooms and maps of Far Enough (Long 12), part 2 after islekit.py: the keeper's house from inside with a rug and a door in the floor (`home12`), the round room under the lamp where the light comes down the stairs sideways (`watch12`, `sw`: where the stripe of light is), the lamp room with its big lens and the red switch with Ida's sign (`lamp12`, `lens12`, `switch12`),
the house cut open with rain, roof, pipe and stone tank (`cutaway12`), a sea map with Far Enough and Not Quite, the way of the tide and the way of a boat (`map12`), the rock with her broken boat and the light on the horizon (`rock12`), her kitchen with a telephone that rings and a drawer full of pens (`kitchen12`), a street that closes its curtains (`curtains12`), a sky with all its stars (`sky_all12`). Use after `import widescreen`."""
from idakit import *
WALL, WOODF, WOODD = 'F3E7CF', 'C08A58', '8A5C3A'
# ---------------- window, table, bed ----------------
def view12(c, x, y, w, h, tod, t, hz=.62, beam=0.0, extra=None, round_=False):
    """What one sees through a window."""
    c.save(); (disc(c, x + w / 2, y + h / 2, w / 2) if round_ else rr(c, x, y, w, h, 10)); c.clip(); P = OC[tod]; g = cairo.LinearGradient(0, y, 0, y + h * hz); n = len(P['sky']); [g.add_color_stop_rgb(i / (n - 1), *rgb(q)) for i, q in enumerate(P['sky'])]; c.set_source(g); c.paint(); R = random.Random(int(x))
    if P['st'] > .2: [(disc(c, x + R.uniform(0, w), y + R.uniform(0, h * hz * .8), R.uniform(1, 2.6)), fillc(c, (1, 1, 1), R.uniform(.3, .9) * P['st'])) for _ in range(26)]
    if P['st'] < .2: [cloudbank(c, x + ((q * w * .7 + t * 6) % (w * 1.6)) - w * .4, y + h * (.24 + .14 * q), w * .5, h * .13, mix(rgb(P['sky'][3]), (1, 1, 1), .6), .8, q + 3) for q in (0, 1)]
    g = cairo.LinearGradient(0, y + h * hz, 0, y + h); m = P['sea']; [g.add_color_stop_rgb(i / (len(m) - 1), *rgb(q)) for i, q in enumerate(m)]; c.set_source(g); c.rectangle(x - 5, y + h * hz, w + 10, h); c.fill(); [line(c, [(x + w * v + 9 * math.sin(t + k), y + h * (hz + .06 + .07 * k)), (x + w * (v + .16) + 9 * math.sin(t + k), y + h * (hz + .06 + .07 * k))], 3, rgb(P['crest']), .5) for k, v in enumerate((.1, .55, .3, .7))]
    if beam > .01: a = th12(t); beam12(c, x + w * .5, y - 60, a, w * 3, .5 * beam, .10, flash=.4)
    if extra: extra(c)
    c.restore()
def quilt12(c, x, y, w, h, lw=9):
    rr(c, x, y, w, h, 22); fs(c, '3F6FC0', lw); c.save(); rr(c, x, y, w, h, 22); c.clip(); [(c.rectangle(x + w * i / 7, y, w / 14, h), fl8(c, 'FFFFFF', .16)) for i in range(7)]; [(c.rectangle(x, y + h * i / 4, w, h / 9), fl8(c, 'FFD94A', .30)) for i in range(4)]; c.restore(); rr(c, x, y, w, h, 22); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke()
def bed12(c, x, y, w, who=None):
    """(x, y): the lower left corner of the bed."""
    rr(c, x - 14, y - 270, 34, 270, 12); fs(c, WOODD, 9); rr(c, x + w - 20, y - 190, 34, 190, 12); fs(c, WOODD, 9); rr(c, x + 6, y - 120, w - 12, 60, 10); fs(c, WOODF, 9); rr(c, x + 14, y - 168, w - 30, 64, 22); fs(c, 'FFFDF6', 9); rr(c, x + 26, y - 212, 150, 74, 30); fs(c, 'FFFDF6', 9)
    if who: who(c)
    quilt12(c, x + 150, y - 182, w - 168, 96)
def pad12(c, x, y, s, rot=0.0, pen=True, n=1.0):
    """The pad and the pen, lying on a table, seen a little from above."""
    with At(c, x, y, s, rot, 1, s * .62):
        rr(c, -.52, -.36 - .03 * n, 1.04, .72, .02); fs(c, 'E3D9C2', .022); rr(c, -.52, -.40 - .05 * n, 1.04, .72, .02); fs(c, 'FBF6E8', .022); [line(c, [(-.44, -.16 + .11 * k), (.44, -.16 + .11 * k)], .008, PRINTC, .5) for k in range(4)]; text(c, 'LIGHT NO. 36', -.44, -.28, .085, PRINTC, align='l'); line(c, [(-.46, -.24), (.46, -.24)], .012, PRINTC)
    if pen: pen12(c, x + s * .10, y + s * .02, s * .66, -.22)
def table12(c, x, y, w, h=210, col=WOODF): [(rr(c, q, y, 26, h, 8), fs(c, WOODD, 8)) for q in (x + 26, x + w - 52)]; rr(c, x, y - 28, w, 40, 10); fs(c, col, 9); line(c, [(x + 20, y - 8), (x + w - 60, y - 8)], 4, inkk(), .22)
def stove12(c, x, y, s, t=0.0, fire=0.0, pot=0.0, boil=0.0):
    """An iron stove; pot: a kettle of water on it."""
    with At(c, x, y, s):
        rr(c, .30, -2.6, .16, 1.75, .02); fs(c, '4A5276', .04); rr(c, -.52, -.86, 1.04, .74, .06); fs(c, '4A5276', .045); rr(c, -.58, -.92, 1.16, .12, .03); fs(c, '35406E', .045); [line(c, [(k * .38, -.12), (k * .42, .0)], .09, inkk()) for k in (-1, 1)]; rr(c, -.32, -.66, .50, .36, .05); fill_stroke(c, mix(Q('22263E'), rgb('FF8A3A'), fire), .04, inkk())
        if fire > .05: flame(c, -.07, -.32, .30, t, fire); glow(c, -.07, -.46, .9, rgb('FF9A4A'), .4 * fire)
        if pot > .02:
            rr(c, -.40, -1.40, .72, .48, .08); fs(c, 'E8503E', .045); line(c, [(-.46, -1.40), (.38, -1.40)], .09, inkk()); line(c, [(-.46, -1.40), (.38, -1.40)], .04, Q('F28A78')); [line(c, [(q, -1.22), (q + d, -1.22)], .08, inkk()) for q, d in ((-.40, -.12), (.32, .12))]
            if boil > .05:
                for i in range(6): v = (t * .7 + i / 6) % 1; disc(c, -.04 + .20 * math.sin(i * 2.1 + t), -1.46 - 1.0 * v, .08 + .16 * v); fillc(c, (1, 1, 1), .5 * boil * (1 - v))
def home12(c, t, tod='morn12', cam=(960, 540, 1.0), dark=0.0, actors=None, front=None, rug=0.0, door=0.0, fire=0.0, pot=0.0, boil=0.0, pad=True, lamp_=0.0, glowhole=0.0, beam=0.0, bed=None, table_=True, map_=True):
    """The keeper's house: one room. rug: 0..1 pulled away; door: 0..1 the trap door in the floor opens."""
    with light12(tod, k=max(.56, OC[tod]['k'] if lamp_ < .1 else .92)):
        with Look(c, *cam, box=(-240, -60, 2160, 1140)):
            c.rectangle(-300, -100, 2520, 920); g = cairo.LinearGradient(0, 0, 0, 820); g.add_color_stop_rgb(0, *mix(Q(WALL), INK, .18)); g.add_color_stop_rgb(1, *Q(WALL)); c.set_source(g); c.fill(); [line(c, [(-300, y), (2220, y)], 4, inkk(), .13) for y in range(40, 800, 96)]
            c.rectangle(-300, 800, 2520, 420); fl8(c, 'D7A873'); [line(c, [(-300, y), (2220, y)], 4, inkk(), .20) for y in (862, 938, 1030)]; [line(c, [(q, a), (q - 14, b)], 4, inkk(), .16) for q, a, b in ((180, 800, 862), (760, 862, 938), (1300, 800, 862), (420, 938, 1030), (1580, 938, 1030), (1050, 1030, 1140))]; c.rectangle(-300, 786, 2520, 26); fs(c, WOODD, 6)
            view12(c, 1130, 230, 330, 300, tod, t, beam=beam); rr(c, 1130, 230, 330, 300, 10); c.set_source_rgb(*inkk()); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*Q('2FA7A2')); c.set_line_width(12); c.stroke(); line(c, [(1295, 236), (1295, 526)], 14, inkk()); line(c, [(1295, 236), (1295, 526)], 6, Q('2FA7A2')); rr(c, 1106, 536, 380, 26, 8); fs(c, '2FA7A2', 8)
            if map_: map12(c, t, (330, 262, .235), frame=True)
            rr(c, 700, 330, 300, 22, 6); fs(c, WOODF, 8); [(rr(c, 724 + 60 * i, 330 - h, 44, h, 8), fs(c, q, 7)) for i, (h, q) in enumerate(((66, 'E8503E'), (54, 'F2C14E'), (70, '2FA7A2'), (48, 'F9F4E8')))]; text(c, 'TEA', 746, 304, 22, Q('FFF6E6'))
            bed12(c, 40, 842, 600, bed); stove12(c, 1690, 846, 190, t, fire, pot, boil)
            # the hole in the floor
            hx, hy, hw_, hh = 780, 968, 190, 52
            if rug > .02 or door > .02:
                c.save(); c.new_path(); c.move_to(hx - hw_ + 26, hy - hh); c.line_to(hx + hw_ - 26, hy - hh); c.line_to(hx + hw_, hy + hh); c.line_to(hx - hw_, hy + hh); c.close_path(); fs(c, mix(rgb('16203E'), rgb('7FD8E8'), .55 * glowhole) if door > .4 else 'A8743F', 9)
                if door <= .4: [line(c, [(lerp(hx - hw_ + 26, hx + hw_ - 26, q), hy - hh), (lerp(hx - hw_, hx + hw_, q), hy + hh)], 5, inkk(), .5) for q in (.25, .5, .75)]; oval(c, hx + 110, hy + 14, 20, 10); c.set_source_rgb(*inkk()); c.set_line_width(7); c.stroke()
                c.restore()
                if door > .4: k = (door - .4) / .6; yy = hy - hh - 150 * k; poly(c, [(hx - hw_ + 26, hy - hh), (hx + hw_ - 26, hy - hh), (hx + hw_ - 34, yy), (hx - hw_ + 34, yy)]); fs(c, 'A8743F', 9); [line(c, [(lerp(hx - hw_ + 26, hx + hw_ - 26, q), hy - hh), (lerp(hx - hw_ + 34, hx + hw_ - 34, q), yy)], 5, inkk(), .5) for q in (.25, .5, .75)]
                if glowhole > .05: screen(c, hx, hy, 460, rgb('9FEFFF'), .30 * glowhole)
            q = rug; c.save(); c.translate(780 - 520 * q, 966 + 20 * q); c.scale(1 - .62 * q, 1); oval(c, 0, 0, 268, 72); fs(c, 'E8503E', 9); oval(c, 0, 0, 196, 50); fs(c, 'FFF1D2', 6); oval(c, 0, 0, 120, 30); fs(c, '2FA7A2', 6); c.restore()
            if table_:
                table12(c, 1020, 700, 430)
                if pad: pad12(c, 1230, 668, 200)
            if actors: actors(c)
    if lamp_ > .05: night(c, .55 * dark, ((960, 420, 1100, 1.0),)) if dark > .05 else None
    elif dark > .02: night(c, dark, ())
    if front: front(c)

# ---------------- the round room under the lamp ----------------
def paperon12(c, key, x, y, s, rot=0.0, lit=0.0, sx=None):
    """A letter that lies on the table, seen from the side, with the gaps in it. lit: how strong the light from the side is on it."""
    with At(c, x, y, s, rot, 1, s * .50):
        rr(c, -.5, -.32, 1.0, .64, .02); fill_stroke(c, mix(Q(PAPR), rgb('FFF3C8'), lit), .022, inkk()); seg, _ = layout12(key)
        for r, x0, x1, txt, stays, yy in seg: a, b, q = x0 / PW - .5, x1 / PW - .5, (yy / PH - .5) * .64 - .02; line(c, [(a, q), (b, q)], .030 if stays else .052, Q(INKW) if stays else mix(Q(INKP), rgb('FFF3C8'), .35 * lit), 1.0 if stays else .55); (line(c, [(a, q), (b, q)], .014, (.25, .2, .3), .8 * lit) if not stays and lit > .02 else None)
        if key in PRINTS and key != 'w5': px, py, ps, pa = PRINTS[key]; oval(c, px / PW - .5, (py / PH - .5) * .64, .030, .040, pa); fillc(c, Q(INKW), .75)
def watch12(c, t, cam=(960, 540, 1.0), sw=None, tod='night12', actors=None, front=None, letters=('w1', 'w2', 'w3', 'w4'), back=None, amb=.30, storm=0.0, pinned=False):
    """The round room under the lamp. sw: None no light from above, or (x of the stripe on the table 0..1, strength): it comes down the stairs and lies flat over the table."""
    s = sw[1] if sw else 0.0; k = lerp(amb, .82, s)
    with light12(tod, k=k):
        with Look(c, *cam, box=(-200, -60, 2120, 1140)):
            g = cairo.LinearGradient(-200, 0, 2120, 0); [g.add_color_stop_rgb(p, *mix(INK, Q('C9B8A0'), q)) for p, q in ((0, .25), (.28, .80), (.5, 1.0), (.72, .80), (1, .25))]; c.set_source(g); c.rectangle(-240, -100, 2400, 960); c.fill()
            for r in range(9):      # stones, bent around us
                y = 40 + 92 * r; c.new_path(); c.move_to(-200, y - 60); c.curve_to(400, y + 26, 1520, y + 26, 2120, y - 60); c.set_source_rgba(*inkk(), .28); c.set_line_width(5); c.stroke(); [line(c, [(960 + 1120 * math.sin(a), y + 6 - 66 * (1 - math.cos(a)) * 1.0), (960 + 1120 * math.sin(a), y + 92 - 66 * (1 - math.cos(a)) * 1.0)], 5, inkk(), .24) for a in ((i - 5.5 + .5 * (r % 2)) * .235 for i in range(12)) if abs(a) < 1.35]
            oval(c, 960, 860, 1180, 200); fl8(c, '9A6E4C'); c.rectangle(-240, 860, 2400, 400); fl8(c, '9A6E4C'); [c.save(), oval(c, 960, 900, 700 - 200 * 0, 130), c.restore()]; [(oval(c, 960, 880, 260 + 230 * q, 46 + 44 * q), c.set_source_rgba(*inkk(), .20), c.set_line_width(5), c.stroke()) for q in range(5)]
            view12(c, 330, 240, 230, 230, tod if not storm else 'storm12', t, round_=True); disc(c, 445, 355, 115); c.set_source_rgb(*inkk()); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(*Q('B98A5A')); c.set_line_width(18); c.stroke(); line(c, [(445, 244), (445, 466)], 9, inkk()); line(c, [(334, 355), (556, 355)], 9, inkk())
            if back: back(c)
            # the iron stairs that go up through the ceiling
            c.new_path(); c.move_to(1340, -80); c.line_to(1800, -80); c.line_to(1760, 60); c.line_to(1390, 60); c.close_path(); fill_stroke(c, mix(Q('22263E'), rgb('FFF6D0'), min(1, .25 + s)), 10, inkk())
            line(c, [(1575, -80), (1575, 880)], 40, inkk()); line(c, [(1575, -80), (1575, 880)], 22, Q('5A6488'))
            for i in range(9): a = -.9 + i * .62; y = 870 - 108 * i; w = 190 * math.cos(a); d = math.sin(a); x1 = 1575 + w; (poly(c, [(1575, y - 8), (x1, y - 8 - 14 * d), (x1 + 30 * d, y + 16 - 14 * d), (1575, y + 14)]), fs(c, '6A749A', 8)); line(c, [(x1, y - 10), (x1, y - 128)], 8, inkk())
            line(c, [(1575 + 190 * math.cos(-.9 + i * .31), 748 - 54 * i) for i in range(17)], 13, inkk())
            oval(c, 900, 900, 470, 70); fillc(c, (0, 0, .05), .28); rr(c, 850, 740, 100, 170, 10); fs(c, WOODD, 9); oval(c, 900, 906, 150, 34); fs(c, WOODD, 9); oval(c, 900, 720, 540, 118); fs(c, WOODF, 10); oval(c, 900, 712, 505, 102); c.set_source_rgba(*inkk(), .16); c.set_line_width(5); c.stroke()
            if letters and not pinned:
                for i, key in enumerate(letters): x = 900 + (-330, -110, 112, 330)[i]; q = 0 if not sw else s * max(0, 1 - abs((x - 360) / 1080 - sw[0]) * 3.0); paperon12(c, key, x, 700 + (12, -14, 14, -8)[i], 226, (-.06, .03, -.02, .05)[i], q)
            if actors: actors(c)
            if s > .01:      # the stripe that comes down the stairs, flat
                x = lerp(330, 1470, sw[0]); c.save(); c.set_operator(cairo.OPERATOR_SCREEN); g = cairo.LinearGradient(1575, 20, x, 720); g.add_color_stop_rgba(0, 1, .95, .74, .85 * s); g.add_color_stop_rgba(1, 1, .92, .66, .40 * s); poly(c, [(1480, 10), (1680, 10), (x + 130, 730), (x - 130, 730)]); c.set_source(g); c.fill(); c.restore(); screen(c, x, 716, 380, rgb('FFF0B8'), .50 * s)
    if front: front(c)

# ---------------- the lamp room ----------------
def lens12(c, x, y, s, t=0.0, on=1.0, th=None, lw=.012):
    """A big old glass lens like a beehive, s high. It turns: the round eyes in it move to the side."""
    th = th12(t) if th is None else th
    with At(c, x, y, s):
        if on > .01: glow(c, 0, 0, 1.15, rgb('FFF0BE'), .62 * on); glow(c, 0, 0, .5, (1, 1, 1), .55 * on)
        rr(c, -.24, .44, .48, .10, .02); fs(c, 'B9863C', lw); rr(c, -.30, .53, .60, .09, .02); fs(c, '8F6428', lw); B_ = lambda: sv(c, 'M-.20 .45 C-.31 .24 -.31 -.24 -.20 -.44 C-.12 -.54 .12 -.54 .20 -.44 C.31 -.24 .31 .24 .20 .45 Z')
        B_(); fill_stroke(c, mix(Q('8FB8B0'), rgb('FFF8DA'), .80 * on), lw, inkk()); c.save(); B_(); c.clip()
        if on > .01: oval(c, 0, 0, .10, .19); fillc(c, (1, 1, 1), on)
        for i in range(17):
            v = -.44 + .055 * i
            if abs(v) < .13: continue
            line(c, [(-.33, v), (0, v + (.022 if v > 0 else -.022)), (.33, v)], .016, mix(Q('5E8E92'), rgb('E8C873'), on), .75); line(c, [(-.33, v - .014), (0, v - .014 + (.022 if v > 0 else -.022)), (.33, v - .014)], .006, (1, 1, 1), .55)
        for k in range(4):
            a = th + k * math.pi / 2; q = math.sin(a - math.pi / 2)
            if math.cos(a - math.pi / 2) < .05: continue
            w = math.cos(a - math.pi / 2); xx = .29 * q; [(oval(c, xx, 0, r * w, r), c.set_source_rgba(*mix(Q('4E7E86'), rgb('D9A84A'), on), .9), c.set_line_width(.012), c.stroke()) for r in (.125, .092, .060)]; oval(c, xx, 0, .034 * w, .034); fillc(c, mix(Q('BFE6E0'), (1, 1, 1), on), .95)
        c.restore(); [curve(c, f'M{q} .45 C{q * 1.5} .24 {q * 1.5} -.24 {q} -.45', lw * 1.3, 'B9863C') for q in (-.20, -.07, .07, .20)]; sv(c, 'M-.14 -.47 C-.10 -.58 .10 -.58 .14 -.47 Z'); fs(c, 'B9863C', lw)
def switch12(c, x, y, s, off=0.0, sign=True, hot=0.0):
    """The big red switch and its sign. off: 0 up (on), 1 down (off)."""
    with At(c, x, y, s):
        rr(c, -.30, -.40, .60, .80, .06); fs(c, '8E98BC', .035); [(disc(c, a, b, .028), fs(c, '5A6488', .014)) for a in (-.23, .23) for b in (-.33, .33)]; rr(c, -.13, -.24, .26, .48, .05); fs(c, '2A2F4A', .03); yy = lerp(-.21, .21, off)
        if hot > .02: glow(c, 0, yy, .8, rgb('FF5A46'), .5 * hot)
        line(c, [(0, .0), (0, yy * 1.35)], .20, inkk()); line(c, [(0, .0), (0, yy * 1.35)], .13, Q('C9D2E4')); disc(c, 0, yy * 1.5, .150); fs(c, 'FF3E34', .035); oval(c, -.05, yy * 1.5 - .05, .05, .032, -.5); fillc(c, (1, 1, 1), .5); text(c, 'ON', .225, -.12, .085, Q('FFF6E6')); text(c, 'OFF', .230, .16, .075, Q('FFF6E6'))
        if sign: sign36(c, 0, -.92, 1.0)
def sign36(c, x, y, s, rot=.02):
    """NEVER TURN THIS OFF. Ida"""
    with At(c, x, y, s, rot): rr(c, -.62, -.36, 1.24, .74, .04); fs(c, 'FFF6E0', .032); [(disc(c, a, b, .024), fs(c, 'B9C2DA', .012)) for a in (-.55, .55) for b in (-.29, .31)]; text(c, 'NEVER', 0, -.10, .235, Q('E8404A')); text(c, 'TURN THIS OFF.', 0, .09, .140, INK if AMB[0] > .5 else inkk()); c.select_font_face(HAND); _hand12(c, 'Ida', .24, .29, .19)
def _hand12(c, s, x, y, size, col=None): c.select_font_face(HAND); c.set_font_size(size); c.set_source_rgb(*(col or Q(INKW))); c.move_to(x, y); c.show_text(s); c.new_path()
def lamp12(c, t, tod='night12', cam=(960, 540, 1.0), on=1.0, th=None, off=0.0, actors=None, front=None, outside=None, hz=640, hot=0.0, over=None, k=None, clouds=4):
    """The lamp room: glass all around, the lens in the middle, the switch on the right."""
    th = th12(t) if th is None else th
    with Look(c, *cam, box=(-160, -60, 2080, 1140)):
        c.save(); c.rectangle(-200, -100, 2320, 1300); c.clip(); sky12(c, tod, hz, t, clouds, 3); c.set_source_surface(sky_base(tod, hz), -340, 0) if False else None; w = Sea12(tod, hz, x0=-300, x1=2300, bottom=1140); w.draw(c, t); (outside(c) if outside else None); c.restore()
        if on > .02: beam12(c, 960, 470, th, 2600, .55 * on, .11, flash=.7)
        with light12(tod, k=k if k is not None else lerp(OC[tod]['k'], .92, on)):
            [(line(c, [(q, -80), (q, 860)], 34, inkk()), line(c, [(q, -80), (q, 860)], 18, Q('35406E'))) for q in (-60, 420, 1240 if False else 1330, 1980)]; [(line(c, [(-200, y), (2120, y)], 26, inkk()), line(c, [(-200, y), (2120, y)], 12, Q('35406E'))) for y in (120,)]
            c.rectangle(-200, 846, 2320, 360); fs(c, 'CDBB9C', 10); c.rectangle(-200, 846, 2320, 34); fs(c, '35406E', 9); [line(c, [(q, 880), (q + (q - 960) * .3, 1200)], 5, inkk(), .2) for q in range(-100, 2100, 190)]
            lens12(c, 960, 470, 660, t, on, th); rr(c, 720, 838, 480, 90, 14); fs(c, '6A749A', 10); rr(c, 668, 908, 584, 320, 14); fs(c, '4A5276', 10)
            line(c, [(1600, 700), (1600, 1200)], 60, inkk()); line(c, [(1600, 700), (1600, 1200)], 38, Q('5A6488')); switch12(c, 1600, 640, 250, off, hot=hot)
            if actors: actors(c)
        if over: over(c)
    if front: front(c)

# ---------------- rain on the roof, water in the floor ----------------
def cutaway12(c, t, rain=1.0, fill=.7, cam=(960, 540, 1.0), who=None, flow=1.0, lab=0.0):
    """The house cut open. fill: how full the stone tank is."""
    with light12('gray12' if rain > .3 else 'morn12', k=.96):
        with Look(c, *cam, box=(-100, -60, 2020, 1140)):
            c.rectangle(-200, -300, 2320, 304); fillc(c, '6C86A6' if rain > .3 else '5CC3F0')
            vgrad(c, [(0, '6C86A6' if rain > .3 else '5CC3F0'), (1, 'B9CCD6' if rain > .3 else 'DFF5F2')], 0, 640); c.rectangle(-200, 620, 2320, 600); g = cairo.LinearGradient(0, 620, 0, 1140); g.add_color_stop_rgb(0, *rgb('F2CB92')); g.add_color_stop_rgb(1, *rgb('B98A62')); c.set_source(g); c.fill(); R = random.Random(3); [(disc(c, R.uniform(-100, 2020), R.uniform(660, 1130), R.uniform(3, 12)), fillc(c, rgb('8A5C3A'), .30)) for _ in range(90)]; line(c, [(-200, 620), (520, 620)], 9, INK); line(c, [(1400, 620), (2120, 620)], 9, INK)
            # tank
            rr(c, 560, 690, 800, 330, 20); fs(c, '8E98B4', 11); rr(c, 600, 724, 720, 262, 10); fillc(c, '2A3558'); c.save(); rr(c, 600, 724, 720, 262, 10); c.clip(); yy = 986 - 250 * fill; P = [(600 + 24 * i, yy + 6 * math.sin(i * .7 + t * 3)) for i in range(31)]; poly(c, [(600, 1000)] + P + [(1320, 1000)]); g = cairo.LinearGradient(0, yy, 0, 986); g.add_color_stop_rgb(0, *rgb('7FE0EE')); g.add_color_stop_rgb(1, *rgb('2B8FC0')); c.set_source(g); c.fill(); line(c, P, 6, (1, 1, 1), .8); c.restore(); rr(c, 600, 724, 720, 262, 10); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); [line(c, [(600 + 90 * i + 45 * (j % 2), 1003 + 0 * j), (600 + 90 * i + 45 * (j % 2), 1018)], 4, INK, .4) for i in range(8) for j in (0,)]
            # house
            c.rectangle(560, 330, 800, 296); fs(c, WALL, 11); c.rectangle(560, 604, 800, 40); fs(c, WOODF, 9); c.rectangle(880, 604, 170, 40); fs(c, 'A8743F', 9); sv(c, 'M470 340 L640 120 L1280 120 L1450 340 Z'); fs(c, ROOF, 12); [line(c, [(640 - 57 * k, 120 + 73 * k), (1280 + 57 * k, 120 + 73 * k)], 6, INK, .28) for k in (1, 2)]; rr(c, 1110, 40, 90, 110, 8); fs(c, 'B9563E', 10)
            with At(c, 1180, 604, 1): stove12(c, 80, 0, 96, t)
            rr(c, 640, 400, 130, 110, 8); fs(c, '9FD6EC', 9); line(c, [(705, 400), (705, 510)], 7, INK); rr(c, 610, 560, 230, 46, 14); fs(c, '3F6FC0', 8); rr(c, 614, 534, 70, 40, 16); fs(c, 'FFFDF6', 7)
            if who: who(c)
            # gutter and pipe
            [(line(c, P_, 30, INK), line(c, P_, 15, rgb('8FA3C4'))) for P_ in ([(462, 346), (1458, 346)], [(1440, 346), (1440, 660), (1440, 760), (1330, 760)])]
            if rain > .05:
                for i in range(int(150 * rain)): v = (t * R.uniform(1.4, 1.9) + R.random()) % 1; x = R.uniform(-150, 2050); y1 = 620 if not 470 < x < 1450 else (340 - 220 * min(1, min(x - 470, 1450 - x) / 170)); y = -40 + (y1 + 40) * v; line(c, [(x - 8 * v, y), (x - 13 - 8 * v, y + 42)], 5, (.90, .96, 1), .75); (oval(c, x - 14, y1 + 2, 14 * (1 - (1 - v) * 9), 5), c.set_source_rgba(1, 1, 1, .7), c.set_line_width(3), c.stroke()) if v > .93 else None
                for i in range(int(16 * flow)):      # drops that run along the way
                    v = (t * .42 + i / 16) % 1; Q_ = [(1080, 118), (1290, 128), (1450, 336), (1440, 346), (1440, 760), (1330, 760), (1296, 800), (1290, 850)]; d = [0]; [d.append(d[-1] + math.hypot(b[0] - a[0], b[1] - a[1])) for a, b in zip(Q_, Q_[1:])]; q = v * d[-1]; k = max(j for j in range(len(d) - 1) if d[j] <= q); f = (q - d[k]) / (d[k + 1] - d[k]); x, y = lerp(Q_[k][0], Q_[k + 1][0], f), lerp(Q_[k][1], Q_[k + 1][1], f); disc(c, x, y, 13); fill_stroke(c, rgb('5AC8F0'), 5)
            if lab > .02:
                for w, x, y, d, q in (('ROOF', 262, 330, (508, 292), 0), ('PIPE', 1650, 470, (1470, 500), .25), ('TANK', 1600, 880, (1366, 880), .5)):
                    k = popk(lab - q, .25)
                    if k > .02: line(c, [(x + (90 if d[0] > x else -90) * k, y), d], 7, INK, min(1, k)); label12(c, w, x, y, 56, k)
def label12(c, s, x, y, size=52, k=1.0, col=PAPER, bg=INK, rot=0.0, pad=30, rim=True):
    """A word on a rounded strip."""
    if k < .02: return
    w = tw(s, size) + 2 * pad
    with At(c, x, y, k, rot): rr(c, -w / 2, -size * .72, w, size * 1.44, size * .5); fill_stroke(c, bg if isinstance(bg, tuple) else rgb(bg), 5, PAPER if rim else INK); text(c, s, 0, size * .36, size, col if isinstance(col, tuple) else rgb(col))

# ---------------- the map ----------------
FE12, NQ12, CO12 = (760, 560), (1330, 470), (120, 640)      # Far Enough, Not Quite, the coast
def _mapbase(c):
    c.set_source_rgb(*rgb('BFE4DE')); c.paint(); R = random.Random(5); [line(c, [(0, y), (W, y)], 2, rgb('6FB0B0'), .45) for y in range(60, H, 120)]; [line(c, [(x, 0), (x, H)], 2, rgb('6FB0B0'), .45) for x in range(60, W, 120)]
    for (cx, cy), n, r0 in ((FE12, 4, 90), (NQ12, 3, 52)):
        for i in range(n, 0, -1): A = [(cx + (r0 + 38 * i) * (1 + .10 * math.sin(3 * a + cx)) * math.cos(a), cy + (r0 * .72 + 32 * i) * (1 + .10 * math.sin(2 * a + 1)) * math.sin(a)) for a in (j / 40 * 2 * math.pi for j in range(40))]; poly(c, A); c.set_source_rgba(*rgb('8FD0CC'), .35); c.fill_preserve(); c.set_source_rgba(*rgb('4E9A9E'), .65); c.set_line_width(3); c.stroke()
    sv(c, 'M-40 -40 L150 -40 C240 80 120 180 190 300 C270 420 150 520 210 640 C280 760 160 860 230 1120 L-40 1120 Z'); fs(c, 'F2DDA8', 8); [curve(c, f'M{a} {b} C{a + 30} {b - 26} {a + 60} {b - 26} {a + 90} {b}', 5, 'B99A5E', .7) for a, b in ((20, 160), (40, 420), (10, 720), (50, 930))]; c.save(); c.translate(70, 420); c.rotate(-1.35); text(c, 'COAST', 0, 0, 60, rgb('8A6A3A'), track=10); c.restore()
    R2 = random.Random(9); [text(c, str(R2.randint(4, 48)), R2.uniform(330, 1860), R2.uniform(60, 1040), 26, rgb('4E9A9E')) for _ in range(46)]
    c.save(); c.translate(1660, 860); [(poly(c, [(0, 0), (math.cos(a - .28) * 42, math.sin(a - .28) * 42), (math.cos(a) * (130 if i % 2 == 0 else 78), math.sin(a) * (130 if i % 2 == 0 else 78)), (math.cos(a + .28) * 42, math.sin(a + .28) * 42)]), fs(c, ('E8503E' if i == 0 else 'FFF6E0') if i % 2 == 0 else 'F2DDA8', 5)) for i in range(8) for a in (-math.pi / 2 + i * math.pi / 4,)]; text(c, 'N', 0, -146, 52, INK); c.restore()
    line(c, [(NQ12[0] - 460, 690), (NQ12[0] - 0, 690)], 7, INK); [line(c, [(q, 674), (q, 706)], 7, INK) for q in (NQ12[0] - 460, NQ12[0])]
def tidepath12(n=60, k=1.0):
    """The way of the tide: from Far Enough past Not Quite and back again."""
    P = [(FE12[0] + 60, FE12[1] - 30), (FE12[0] + 200, FE12[1] - 190), (NQ12[0] - 60, NQ12[1] - 190), (NQ12[0] + 130, NQ12[1] - 20), (NQ12[0] + 40, NQ12[1] + 180), (FE12[0] + 260, FE12[1] + 210), (FE12[0] + 60, FE12[1] + 70)]
    return bez([P[0], (P[1], P[2], (NQ12[0] - 6, NQ12[1] - 66)), (P[3], P[4], (NQ12[0] - 120, NQ12[1] + 170)), ((NQ12[0] - 300, NQ12[1] + 250), P[5], P[6])], 24)
def upto12(P, k):
    n = clamp(k) * (len(P) - 1); i = int(n); return P[:i + 1] + ([(lerp(P[i][0], P[i + 1][0], n - i), lerp(P[i][1], P[i + 1][1], n - i))] if i + 1 < len(P) and n > i else [])
def map12(c, t, cam=None, at=None, frame=False, you=0.0, nq=1.0, tide=0.0, boat=0.0, lens=None, names=1.0, over=None, tidecol='2447C9', nqhot=0.0):
    """The sea around Far Enough. cam: (x, y, zoom) in the middle of the picture, or with frame=True its middle on the wall and its scale. tide: 0..1 a dotted way out and back; boat: 0..1 her way from the coast until Not Quite; you: a pin."""
    def draw(c):
        blit(c, once(('map12',), W, H, _mapbase, False)); x, y = FE12
        with light12('morn12', k=1.0 if not frame else max(.6, AMB[0])):
            oval(c, x, y, 92, 58); fill_stroke(c, rgb('FFE7AE'), 8); [palm12(c, x - 46 + 26 * i, y + 8, 54, .2, i + 2, t, face=(-1, 1)[i % 2], nuts=False) for i in range(2)]; tower12(c, x + 30, y + 10, 120, t, 0, beam=False, num=None, lw=.03)
            qx, qy = NQ12; sv(c, f'M{qx - 46} {qy + 24} L{qx - 28} {qy - 16} L{qx - 4} {qy - 34} L{qx + 20} {qy - 10} L{qx + 44} {qy + 24} Z'); fill_stroke(c, mix(rgb('8E94AE'), SUN, nqhot), 8)
        if names > .02: text(c, 'FAR ENOUGH', x - 4, y + 118, 58, INK); text(c, 'NOT QUITE', qx, qy + 84, 48, INK); text(c, '5 MILES', NQ12[0] - 230, 752, 44, INK)
        if tide > .01:
            P = upto12(tidepath12(), tide); c.set_dash([24, 22], -t * 40); line(c, P, 13, rgb(tidecol)); c.set_dash([])
            if len(P) > 2: (x0, y0), (x1, y1) = P[-2], P[-1]; a = math.atan2(y1 - y0, x1 - x0); poly(c, [(x1 + 34 * math.cos(a), y1 + 34 * math.sin(a)), (x1 + 26 * math.cos(a + 2.3), y1 + 26 * math.sin(a + 2.3)), (x1 + 26 * math.cos(a - 2.3), y1 + 26 * math.sin(a - 2.3))]); fillc(c, tidecol)
        if boat > .01: P = upto12(bez([(230, 880), ((620, 990), (1180, 930), (NQ12[0] + 6, NQ12[1] + 40))], 60), boat); c.set_dash([24, 20]); line(c, P, 12, EMBER); c.set_dash([]); workboat12(c, P[-1][0], P[-1][1] - 6, 150, t, face=1)
        if you > .02:
            with At(c, x - 8, y - 26, you): sv(c, 'M0 0 C-20 -52 -62 -70 -62 -116 C-62 -196 62 -196 62 -116 C62 -70 20 -52 0 0 Z'); fill_stroke(c, EMBER, 9); disc(c, 0, -118, 42); fill_stroke(c, MOON, 7); [(disc(c, q, -122, 5), fillc(c, INK)) for q in (-12, 12)]; c.new_path(); c.arc(0, -114, 14, .3, 2.84); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        if over: over(c)
    if frame:
        x, y, z = cam; c.save(); c.translate(x, y); c.scale(z, z); c.translate(-W / 2, -H / 2); rr(c, -30, -30, W + 60, H + 60, 10); fs(c, WOODF, 34); c.rectangle(0, 0, W, H); c.clip(); draw(c); c.restore(); return
    with Look(c, *(cam or (960, 540, 1.0)), box=(0, 0, W, H)): draw(c)
    if lens:
        x, y, r, z = lens; c.save(); disc(c, x, y, r); c.clip()
        with Look(c, *(cam or (960, 540, 1.0))):
            pass
        c.restore()
def workboat12(c, x, y, s, t=0.0, face=1, broken=0.0, tilt=0.0, lw=.020, lamp=0.0):
    """Ida's boat: orange, a small cabin, LIGHTS on its side."""
    with At(c, x, y, s, tilt, face):
        rr(c, -.30, -.44, .34, .30, .03); fs(c, 'FFF6E6', lw); rr(c, -.33, -.48, .40, .07, .02); fs(c, '35406E', lw); rr(c, -.24, -.39, .20, .13, .02); fs(c, '8FC8E4', lw * .8); line(c, [(-.12, -.48), (-.12, -.66)], lw * 1.2, inkk()); disc(c, -.12, -.67, .028); fs(c, 'FFD34E' if lamp > .1 else 'B9A46A', lw * .7)
        sv(c, 'M-.52 -.17 L.56 -.24 C.50 -.04 .42 .08 .26 .10 L-.38 .10 C-.48 .06 -.51 -.04 -.52 -.17 Z'); fs(c, 'FF7A2E', lw); line(c, [(-.51, -.150), (.545, -.215)], lw * 2.0, inkk()); line(c, [(-.51, -.150), (.545, -.215)], lw * .9, Q('FFF6E6')); text(c, 'LIGHTS', -.06, .035, .125, Q('FFF6E6'))
        if broken > .05: poly(c, [(.10, .12), (.13, -.02), (.20, .04), (.24, -.08), (.30, .02), (.36, -.02), (.34, .12)]); fs(c, '1A2148', lw * .8)

# ---------------- Not Quite ----------------
def rockshape12(c, x, y, s, col='6A6E8C'):
    with At(c, x, y, s): sv(c, 'M-1.0 .22 C-.92 .02 -.80 -.10 -.62 -.14 C-.50 -.30 -.34 -.36 -.14 -.38 C.06 -.44 .24 -.40 .38 -.28 C.58 -.22 .72 -.10 .82 .02 C.92 .08 1.0 .14 1.04 .22 Z'); fs(c, col, .020); [curve(c, d, .012, '161832', .30) for d in ('M-.60 -.12 C-.50 -.02 -.40 .02 -.30 .12', 'M-.12 -.36 C-.10 -.20 .02 -.10 .04 .06', 'M.38 -.26 C.36 -.12 .48 -.02 .50 .12')]; sv(c, 'M-.44 -.27 C-.30 -.36 .10 -.44 .30 -.34 C.12 -.32 -.20 -.28 -.44 -.27 Z'); fl8(c, (1, 1, 1), .16)
def far12(c, x, y, s, t, on=1.0, th=None, tod='night12', a=.6, L_=2300):
    """Far Enough on the horizon, as small as one sees it from five miles away: a dark hump, a pole, a light that turns."""
    q = mix(rgb(OC[tod]['tint']), (0, 0, 0), .25); sv(c, f'M{x - 60 * s} {y + 3} C{x - 30 * s} {y - 9 * s} {x + 30 * s} {y - 9 * s} {x + 60 * s} {y + 3} Z'); fillc(c, q); rr(c, x + 10 * s, y - 44 * s, 8 * s, 40 * s, 2); fillc(c, q); [line(c, [(x - 30 * s + 12 * s * k, y - 5 * s), (x - 32 * s + 12 * s * k, y - 24 * s)], 3 * s, q) for k in (0, 1)]
    if on > .02: beam12(c, x + 14 * s, y - 46 * s, th12(t) if th is None else th, L_, a * on, .10, flash=.55)
def rock12(c, t, tod='night12', cam=(960, 540, 1.0), who=None, on=1.0, th=None, hz=560, front=None, fx=430, boat=True, things=True, dark=0.0, clouds=3, bottles=0, farhead=0.0):
    """Not Quite: a rock with room for one, a boat that is not going anywhere, and far away the light. who(c): somebody on the rock; the flat place is at (1060, 742)."""
    with Look(c, *cam, box=(-160, -60, 2080, 1140)):
        c.save(); sky12(c, tod, hz, t, clouds, 5); w = Sea12(tod, hz, x0=-340, x1=2340, bottom=1140); far12(c, fx, hz + 2, 1.0, t, on, th, tod)
        if farhead > .01: glow(c, fx + 14, hz - 46, 46, rgb('DDE4FF'), .9 * farhead); disc(c, fx + 14, hz - 46, 6); fillc(c, rgb('F3F6FF'), farhead)
        def isl(c):
            with light12(tod):
                if boat: workboat12(c, 1500, 846, 560, t, broken=1, tilt=.20)
                rockshape12(c, 1040, 900, 430)
                if things: rr(c, 1236, 724, 120, 84, 12); fs(c, '3FA7E8', 8); rr(c, 1230, 706, 132, 30, 10); fs(c, 'FDFDFF', 8); rr(c, 770, 768, 128, 62, 8); fs(c, 'E8404A', 8); curve(c, 'M808 768 C808 736 860 736 860 768', 9, '161832'); [bottle12(c, 700 + 44 * i, 846 + 10 * (i % 2), 96, .1 * i - .1, letter=0) for i in range(bottles)]
                if who: who(c)
        w.draw(c, t, ins=((5, isl),)); c.restore()
    if dark > .01: night(c, dark, ())
    if front: front(c)

# ---------------- a telephone on the coast ----------------
def phone12(c, x, y, s, t=0.0, ring=0.0):
    """An old telephone on the wall. ring: 1 it shakes."""
    j = ring * .02 * math.sin(t * 70)
    with At(c, x, y, s, j): rr(c, -.36, -.50, .72, 1.0, .10); fs(c, 'E8404A', .035); rr(c, -.24, -.06, .48, .44, .05); fs(c, 'FFF6E6', .025); [(disc(c, -.13 + .13 * i, .05 + .11 * k, .038), fs(c, '35406E', .012)) for i in range(3) for k in range(3)]; yy = -.30 - .06 * ring * abs(math.sin(t * 35)); line(c, [(-.30, yy), (.30, yy)], .20, inkk()); line(c, [(-.30, yy), (.30, yy)], .135, Q('C22E3A')); [(oval(c, k * .32, yy + .04, .13, .16), fs(c, 'C22E3A', .03)) for k in (-1, 1)]; curve(c, 'M-.34 .36 C-.60 .60 -.30 .80 -.46 1.02 C-.60 1.20 -.34 1.30 -.42 1.46', .045, '161832')
    if ring > .05:
        for k in (-1, 1):
            for i in range(3): u = (t * 2.2 + i / 3) % 1; c.new_path(); c.arc(x, y - s * .2, s * (.62 + .5 * u), (-.55 if k > 0 else math.pi - .55), (.55 if k > 0 else math.pi + .55)); c.set_source_rgba(*SUN, ring * (1 - u)); c.set_line_width(s * .045); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def kitchen12(c, t, tod='dark12', cam=(960, 540, 1.0), ring=0.0, k=.46, actors=None, front=None, pens=1.0, days=0, moonl=1.0, chair_=True):
    """Ida's kitchen. Nobody is home. In the open drawer: pens, all of them."""
    with light12(tod, k=k):
        with Look(c, *cam, box=(-100, -40, 2020, 1120)):
            c.rectangle(-200, -100, 2320, 940); fl8(c, 'BFE0D8'); [(line(c, [(x, -100), (x, 840)], 4, inkk(), .10)) for x in range(-100, 2100, 120)]; [(c.rectangle(-200 + 80 * i, 470, 80, 80), fl8(c, 'FFFFFF' if i % 2 else 'E8604E', .45)) for i in range(30)]; c.rectangle(-200, 840, 2320, 400); fl8(c, 'D8A878'); line(c, [(-200, 840), (2120, 840)], 9, inkk())
            view12(c, 1290, 150, 400, 290, tod, t, .55); rr(c, 1290, 150, 400, 290, 10); c.set_source_rgb(*inkk()); c.set_line_width(28); c.stroke_preserve(); c.set_source_rgb(*Q('FFF6E6')); c.set_line_width(14); c.stroke(); line(c, [(1490, 156), (1490, 434)], 12, inkk())
            c.rectangle(960, 560, 1200, 290); fs(c, '4A9A94', 10); c.rectangle(930, 536, 1260, 40); fs(c, 'F2DDA8', 10)
            [(rr(c, x, 610, 250, 90, 10), fs(c, '3E8680', 8), rr(c, x + 85, 646, 80, 18, 8), fs(c, 'FFD34E', 5)) for x in (1300, 1590, 1880)]; [(rr(c, x, 716, 250, 118, 10), fs(c, '3E8680', 8)) for x in (1010, 1300, 1590, 1880)]
            rr(c, 1010, 610, 250, 90, 10); fs(c, '1E2A48', 8)      # the drawer that is open
            R = random.Random(4)
            if pens: [pen12(c, 1030 + 16 * i, 706 - R.uniform(0, 8), 118, -math.pi / 2 + R.uniform(-.34, .34) + math.pi * 0, word=False) for i in range(14)]
            poly(c, [(990, 700), (1280, 700), (1296, 800), (974, 800)]); fs(c, '4A9A94', 10); rr(c, 1096, 738, 80, 20, 8); fs(c, 'FFD34E', 5)
            rr(c, 1330, 452, 70, 86, 10); fs(c, 'FFF6E6', 8); c.new_path(); c.arc(1404, 494, 22, -1.4, 1.4); c.set_source_rgb(*inkk()); c.set_line_width(9); c.stroke(); text(c, '36', 1365, 510, 36, Q('E8404A'))
            sv(c, 'M1770 540 L1784 470 L1856 470 L1870 540 Z'); fs(c, 'E0703E', 8); [curve(c, f'M1820 474 C{1820 + d * .4} 420 {1820 + d} 420 {1820 + d * 1.2} {380 + abs(d) * .3}', 13, '3E9A5A') for d in (-80, -34, 30, 76)]
            if days is not None: calendar12(c, 820, 270, 170, days)
            phone12(c, 470, 330, 330, t, ring)
            if chair_: rr(c, 380, 700, 26, 250, 8); fs(c, WOODD, 8); rr(c, 560, 700, 26, 250, 8); fs(c, WOODD, 8); rr(c, 360, 560, 246, 40, 12); fs(c, WOODF, 8); [(rr(c, q, 590, 22, 130, 8), fs(c, WOODF, 7)) for q in (376, 472, 566)]; rr(c, 350, 706, 266, 40, 12); fs(c, WOODF, 9); sv(c, 'M548 566 C640 560 660 640 640 760 L560 760 C566 690 560 620 548 566 Z'); fs(c, 'FFC93A', 8)
            if actors: actors(c)
        if moonl > .02 and k < .6: night(c, .38, ((470, 330, 620, 1.0), (1490, 300, 520, 1.0)))
    if front: front(c)
def calendar12(c, x, y, s, days=0, word='IDA OUT'):
    """A small calendar on which days are crossed out."""
    with At(c, x, y, s):
        rr(c, -.62, -.80, 1.24, 1.62, .05); fs(c, 'FFFDF4', .045); c.rectangle(-.62, -.80, 1.24, .34); fs(c, 'E8404A', .04); text(c, word, 0, -.55, .24, Q('FFF6E6'))
        for i in range(12): a, b = -.44 + .295 * (i % 4), -.24 + .36 * (i // 4); rr(c, a - .12, b - .13, .24, .27, .03); fs(c, 'F2EFE2', .018); q = clamp(days - i); (line(c, [(a - .08 * q, b - .08 * q), (a + .08 * q, b + .09 * q)], .05, Q('E8404A')), line(c, [(a + .08 * q, b - .08 * q), (a - .08 * q, b + .09 * q)], .05, Q('E8404A'))) if q > .05 else None

# ---------------- people buy curtains ----------------
def curtains12(c, t, shut, him=None, walk=0.0):
    """A street at night. shut: fn(i) -> 0..1, how far the curtains of window i are closed (twelve windows, left to right)."""
    sky12(c, 'night12', 700, t, 0); c.rectangle(0, 700, W, 400); g = cairo.LinearGradient(0, 860, 0, H); g.add_color_stop_rgb(0, *rgb('3A4272')); g.add_color_stop_rgb(1, *rgb('232A52')); c.set_source(g); c.fill()
    with light12('night12', k=.62):
        for h in range(4):
            x = -40 + 505 * h; w = 470; y0 = 300 + (0, 60, -20, 40)[h]; c.rectangle(x, y0, w, 900 - y0); fs(c, ('E8A07A', '9AC0D8', 'F0D890', 'D8A0C0')[h], 10); sv(c, f'M{x - 26} {y0 + 6} L{x + 90} {y0 - 130} L{x + w - 90} {y0 - 130} L{x + w + 26} {y0 + 6} Z'); fs(c, ('8A4A5A', '4A5A8A', 'B0603E', '5A4A7E')[h], 10); rr(c, x + 190, 720, 96, 184, 12); fs(c, ('2FA7A2', 'E8503E', '3F6FC0', '7E68B8')[h], 9)
            for j, (a, b) in enumerate(((44, 60), (296, 60), (44, 300))):
                i = h * 3 + j; xx, yy = x + a, y0 + b; q = clamp(shut(i)); rr(c, xx, yy, 128, 140, 8); fill_stroke(c, rgb('FFE39A'), 9, inkk())
                if q < .95: folk9(c, xx + 64, yy + 150, 150, i + 3, t, mood='worry' if q > .02 else 'calm') if False else (disc(c, xx + 64, yy + 78, 30), fillc(c, rgb('7A5A6A')), rr(c, xx + 24, yy + 104, 80, 60, 24), fillc(c, rgb('7A5A6A')))
                c.save(); rr(c, xx, yy, 128, 140, 8); c.clip(); [(c.rectangle(xx if k < 0 else xx + 128 - 66 * max(.16, q), yy, 66 * max(.16, q), 142), fs(c, ('C9463C', '3F6FC0', '5A9A5A')[i % 3], 6)) for k in (-1, 1)]; [line(c, [(xx + (d if k < 0 else 128 - d) * max(.2, q), yy), (xx + (d if k < 0 else 128 - d) * max(.2, q), yy + 142)], 4, inkk(), .35) for k in (-1, 1) for d in (20, 42)]; c.restore(); rr(c, xx, yy, 128, 140, 8); c.set_source_rgb(*inkk()); c.set_line_width(9); c.stroke(); rr(c, xx - 10, yy + 140, 148, 16, 5); fs(c, 'FFF6E6', 6)
        c.rectangle(-20, 900, W + 40, 34); fs(c, '8A90B8', 8)
    if him: him(c)

# ---------------- all the stars ----------------
def allstars12(w=2600, h=760, seed=11):
    def draw(c):
        P = OC['dark12']; n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, h, w, h); R = random.Random(seed)
        for i in range(150): u = R.random(); soft(c, 260 + 2200 * u + R.uniform(-90, 90), h * (1.02 - 1.0 * u) + R.uniform(-70, 70), R.uniform(150, 360), R.uniform(50, 130), R.choice((rgb('5A6CD8'), rgb('7A5AC8'), rgb('3A8AC8'), rgb('B07AC0'))), .055, -.36)
        for i in range(2600): u = R.random(); disc(c, 260 + 2200 * u + R.gauss(0, 110), h * (1.02 - 1.0 * u) + R.gauss(0, 78), R.uniform(.7, 1.9)); fillc(c, R.choice(((1, 1, 1), (.84, .90, 1), (1, .92, .82))), R.uniform(.15, .80))
        for i in range(1100): disc(c, R.uniform(0, w), R.uniform(14, h), R.choice((1.0, 1.2, 1.6, 2.2, 3.0))); fillc(c, R.choice(((1, 1, 1), (.80, .88, 1), (1, .93, .80))), R.uniform(.25, 1.0))
        for i in range(26): x, y, r = R.uniform(0, w), R.uniform(20, h * .92), R.uniform(3.4, 5.4); glow(c, x, y, r * 5, (.8, .88, 1), .7); disc(c, x, y, r); fillc(c, (1, 1, 1))
    return once(('allstars12', w, h, seed), w, h, draw, False)
def sky_all12(c, t, hz=700, a=1.0, sea=True, refl=1.0, amp=.16, dx=0.0, only=None, wavers=(), black='02030A'):
    """Nothing but stars, over a sea that is so calm that they are in it, too. a: how many one can see by now. only: (x, y, strength): the first one."""
    c.set_source_rgb(*rgb(black)); c.paint(); S_ = allstars12(); h = 760
    if a > .003: c.save(); c.rectangle(0, 0, W, hz + 2); c.clip(); c.translate(-340 + dx, hz - h); c.set_source_surface(S_, 0, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint_with_alpha(a); c.restore()
    if sea:
        c.save(); c.rectangle(0, hz, W, H - hz); c.clip(); g = cairo.LinearGradient(0, hz, 0, H); g.add_color_stop_rgb(0, *mix(rgb(black), rgb('0C1D40'), a)); g.add_color_stop_rgb(1, *rgb('01030A')); c.set_source(g); c.paint()
        if a > .02 and refl > .02: c.save(); c.translate(-340 + dx, hz + h); c.scale(1, -1); c.set_source_surface(S_, 0, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint_with_alpha(.42 * a * refl); c.restore(); R = random.Random(3); [line(c, [(x - q, y), (x + q, y)], 2 + (y - hz) * .010, rgb('02060F'), .55) for y, x, q in ((hz + 8 + 330 * R.random() ** 1.6, R.uniform(0, W) + 24 * math.sin(t * .8 + i), R.uniform(40, 260)) for i in range(120))]
        line(c, [(0, hz), (W, hz)], 3, mix(rgb(black), rgb('3A5A9A'), a), .8); c.restore()
    if a > .3: R = random.Random(9); [(lambda x, y, k: (poly(c, [(x + math.sin(j * math.pi / 4) * (11 * k if j % 2 == 0 else 2.4 * k), y - math.cos(j * math.pi / 4) * (11 * k if j % 2 == 0 else 2.4 * k)) for j in range(8)]), fillc(c, (1, 1, 1), .9 * k * a)) if k > .05 else None)(R.uniform(30, W - 30), R.uniform(30, hz * .86), max(0, math.sin(t * R.uniform(.7, 1.6) + R.uniform(0, 6.3))) ** 4) for _ in range(26)]
    if only: x, y, q = only; glow(c, x, y, 70 * q + 1, (.86, .92, 1), .9 * q); disc(c, x, y, 5.4 * max(.01, q)); fillc(c, (1, 1, 1), q)
if __name__ == '__main__':
    import sys
    def draw(c, t):
        i = int(t); u = 1.9
        if i == 0: home12(c, u, 'dusk12')
        elif i == 1: home12(c, u, 'morn12', rug=1, door=1, glowhole=1, fire=1, pot=1, boil=1, actors=lambda c: hero(c, 1000, 960, 420, mood='shock', look=(-.8, .6), facing=-1))
        elif i == 2: watch12(c, u, sw=(.42, 1.0))
        elif i == 3: watch12(c, u)
        elif i == 4: lamp12(c, u, 'night12')
        elif i == 5: lamp12(c, u, 'dark12', on=0, off=1)
        elif i == 6: cutaway12(c, u, lab=1)
        elif i == 7: map12(c, u, you=1, tide=1.0)
        elif i == 8: map12(c, u, boat=1.0, nqhot=.5)
        elif i == 9: rock12(c, u, 'night12', who=lambda c: sida12(c, 1060, 745, 250, u, back=True), bottles=3)
        elif i == 10: kitchen12(c, u, ring=1, days=9)
        elif i == 11: curtains12(c, u, lambda i: 1 if i < 6 else 0, him=lambda c: (glow(c, 1050, 700, 420, rgb('DDE4FF'), .5), hero(c, 1050, 1010, 330, mood='sad')))
        elif i == 12: sky_all12(c, u)
        elif i == 13: rock12(c, u, 'dawn12', on=0, who=lambda c: ida12(c, 1060, 745, 260, u))
    stills(draw, range(14), sys.argv[1], 4, .32)
