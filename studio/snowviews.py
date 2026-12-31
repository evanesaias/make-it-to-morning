"""Views and gags for Long 13: the whole mountain with the hotel at its foot, a slab that breaks, a cloud of snow that comes down, small slides on purpose and a shot across the valley (`slope13`), the big sign on its way downhill (`signride13`), the last bus (`bus13`), things that do not notice him (`faucet13`, `tub13`), stairs on a tray (`tray13`), forty beds (`beds13`),
what a heat sensor sees (`sensor13`), a moon by night and by day with a thermometer (`space13`), her heart as a line (`ecg13`), the guest list (`screen13`), a cub and a can of soup (`soup13`), a town that is snowed in (`town13`), the house next door and the law (`law13`), snow from very near with a sound that goes in (`crystals13`), two people on the phone (`split13`), people who work at night (`nightwork13`). Use after `import widescreen`."""
import sys
from inninside import *
def him13(c, x, y, s, bare=False, feet=None, hands=None, lean=0.0, crouch=0.0, facing=1, pack=False, badge=False, up=0.0, **face):
    """Him from head to toe. bare: no boots on (his feet have the colour of his head)."""
    face.setdefault('halo', False); y -= up * s
    if not bare: r = hero(c, x, y, s, feet=feet, hands=hands, lean=lean, crouch=crouch, facing=facing, pack=pack, **face)
    else:
        rr_ = s * .185; w = s * .050; hip = (x - lean * s * .10, y - s * (.32 - crouch * .16)); sh = (hip[0] + math.sin(lean) * s * .24, hip[1] - math.cos(lean) * s * .24); hd = (sh[0] + math.sin(lean) * rr_ * 1.1, sh[1] - rr_); ft = feet or ((-.08, 0), (.08, 0)); hs = hands or ((-.15, .19), (.15, .19)); sk = mix(MOON, GOLD, SUNNY[0])
        def arm(h): h = (sh[0] + h[0] * s, sh[1] + h[1] * s); a = (sh[0], sh[1] + s * .045); e = joint(*a, *h, s * .13, s * .13, facing); limb(c, [a, e, h], w * 1.75); limb(c, [a, e, h], w * .98, TEAL); c.new_path(); c.arc(*h, w * .80, 0, 2 * math.pi); fill_stroke(c, EMBER, w * .42)
        arm(hs[0])
        for fx, fy in ft:
            f = (x + fx * s, y + fy * s - s * .02); k = joint(*hip, *f, s * .165, s * .165, -facing); limb(c, [hip, k, f], w * 1.15); c.save(); c.translate(f[0] + facing * s * .012, f[1] - s * .006); c.scale(facing * s, s); sv(c, 'M-.034 -.040 C-.040 -.006 -.044 .024 -.026 .026 L.056 .026 C.078 .026 .078 -.004 .056 -.010 C.036 -.016 .026 -.026 .022 -.040 Z'); fill_stroke(c, sk, .014); [(c.new_path(), c.arc(.070 - .013 * i, .010 - .003 * i, .0115 - .0012 * i, 0, 7), fill_stroke(c, sk, .008)) for i in range(3)]; c.restore()
        limb(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)], s * .185); limb(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)], s * .142, TEAL); arm(hs[1]); head(c, hd[0], hd[1], rr_, **face); r = dict(head=hd, shoulder=sh, hip=hip, r=rr_)
    if badge: sx, sy = r['shoulder']; rr(c, sx - s * .055, sy + s * .115, s * .11, s * .048, s * .01); fill_stroke(c, PAPER, s * .012); text(c, 'NIGHT', sx, sy + s * .150, s * .032, INK)
    return r
def lantern13(c, x, y, s, t=0.0, lit=1.0):
    if lit > .02: glow(c, x, y, s * 4.2, SUN, .45 * lit * flick(t)); glow(c, x, y, s * 1.5, SUN_L, .8 * lit * flick(t))
    lantern(c, x, y, s, lit)
# ---------------- the mountain ----------------
VB = (-240, -80, 2240, 1240)
PATH = bez([(1230, 236), ((1190, 380), (1010, 440), (930, 580)), ((860, 700), (720, 780), (600, 930))], 30)
def _along(P, u): k = clamp(u) * (len(P) - 1); i = min(len(P) - 2, int(k)); f = k - i; return lerp(P[i][0], P[i + 1][0], f), lerp(P[i][1], P[i + 1][1], f)
def mini13(c, x, y, s, tod, lit=1.0, sign=1.0, load=1.0, chimney=True, bury=0.0):
    """The hotel very small, foot in the middle at (x, y)."""
    with At(c, x, y, s):
        if chimney: rr(c, .30, -.86, .08, .2, .01); fs(c, STONE, .014)
        rr(c, -.5, -.60, 1.0, .60, .01); fs(c, WOOD, .018); R = random.Random(3)
        for f in range(4):
            for q in range(7): on = lit if R.random() > .45 else 0; rr(c, -.44 + .134 * q, -.55 + .145 * f, .07, .085, .006); fill_stroke(c, mix(Q('26315E'), rgb('FFD98A'), on), .009, inkk())
        sv(c, 'M-.60 -.58 L-.34 -.76 L.34 -.76 L.60 -.58 Z'); fs(c, ROOF, .016); sv(c, 'M-.61 -.58 C-.52 -.72 -.42 -.82 -.32 -.83 C-.1 -.86 .1 -.86 .32 -.83 C.42 -.82 .52 -.72 .61 -.58 C.3 -.55 -.3 -.55 -.61 -.58 Z'); fs(c, sn(tod, 0), .014, 1)
        if sign > .02: rr(c, -.42, -1.0, .84, .13, .01); fs(c, '35406E', .012); (glow(c, 0, -.93, .6, rgb('FFC860'), .5 * sign)); text(c, 'DOWNHILL FROM HERE', 0, -.905, .078, mix(Q('B9A48C'), rgb('FFE9A8'), sign))
        if bury > .02: sv(c, f'M-.72 .06 C-.6 {-.10 - .5 * bury} -.2 {-.02 - .5 * bury} 0 {-.04 - .55 * bury} C.3 {-.02 - .5 * bury} .6 {-.10 - .45 * bury} .72 .06 Z'); fl8(c, sn(tod, 0), 1, 1)
def cloudsnow13(c, x, y, r, t, tod, n=26, seed=1, grow=1.0, flat=1.0, col=None):
    """A tumbling ball of snow dust. Edge first, so that it reads as one thing."""
    R = random.Random(seed); P_ = [(x + r * R.gauss(0, .55) + r * .06 * math.sin(t * 5 + i), y + r * flat * R.gauss(0, .38) + r * .06 * math.cos(t * 6 + i * 2), r * R.uniform(.28, .62) * (1 + .08 * math.sin(t * 7 + i * 1.3))) for i in range(n)]; [(disc(c, a, b, q + 6), fillc(c, mix(sn(tod, 2), INK, .55))) for a, b, q in P_]; [(disc(c, a, b, q), fillc(c, mix(col or sn(tod, 1), sn(tod, 2), .25))) for a, b, q in P_]; [(disc(c, a - q * .12, b - q * .16, q * .80), fillc(c, col or sn(tod, 0))) for a, b, q in P_]
def slope13(c, t, tod='storm13', cam=(960, 560, 1.0), crack=0.0, u=None, shot=None, small=None, sign=1.0, lit=1.0, load=1.0, houses=False, front=None, snowfall=.7, over=None, gun=False, bury=.35, arrow=0.0, chimney=True, k=None):
    """crack: 0..1 a line opens under the top; u: 0..1.2 how far the big cloud has come; shot: seconds since the cannon; small: 0..1 the small slides on purpose; arrow: 0..1 a dashed line that shows the way."""
    with light13(tod, k=k):
        with Look(c, *cam, box=VB):
            sky13(c, tod, 900, t, 3, 5)
            c.save(); c.new_path(); c.move_to(-260, 1300); [c.line_to(*p) for p in ((-260, 560), (120, 470), (470, 560), (760, 480), (1000, 600), (1700, 560), (2260, 380), (2260, 1300))]; c.close_path(); fillc(c, mix(sn(tod, 2), skyc(tod, 2), .5)); c.restore()
            M_ = [(-260, 900), (60, 800), (330, 640), (520, 560), (700, 380), (900, 250), (1060, 190), (1210, 96), (1330, 70), (1470, 150), (1640, 210), (1830, 380), (2040, 500), (2260, 640), (2260, 1300), (-260, 1300)]; c.new_path(); c.move_to(*M_[0]); [c.line_to(*p) for p in M_[1:]]; c.close_path(); g = cairo.LinearGradient(1200, 80, 700, 1100); g.add_color_stop_rgb(0, *sn(tod, 0)); g.add_color_stop_rgb(1, *mix(sn(tod, 1), sn(tod, 2), .35)); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*inkk()); c.set_line_width(9); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
            for P_, col in (([(1330, 74), (1470, 152), (1640, 212), (1830, 382), (2040, 502), (2260, 642), (2260, 1200), (1700, 1100), (1500, 760), (1560, 560), (1400, 420), (1430, 260)], 2), ([(1210, 98), (1330, 72), (1400, 200), (1340, 330), (1420, 470), (1300, 520), (1250, 330)], 1)): poly(c, P_); fillc(c, sn(tod, col), .55)
            for P_ in ([(700, 384), (780, 330), (830, 420), (770, 470)], [(1560, 200), (1630, 214), (1700, 320), (1610, 330)], [(1450, 480), (1540, 520), (1500, 620), (1420, 570)], [(420, 620), (500, 574), (540, 650), (470, 690)]): poly(c, P_); fs(c, mix(rgb('6A6488'), skyc(tod, 1), .3), 7)
            if load > .05: sv(c, 'M1040 196 C1100 140 1180 86 1250 74 C1300 60 1370 60 1420 104 C1480 150 1440 236 1360 262 C1270 296 1160 300 1080 272 C1020 250 1010 226 1040 196 Z'); fl8(c, sn(tod, 0), .9, 1); curve(c, 'M1066 262 C1160 300 1290 296 1372 256', 6, 'FFFFFF', .7, 1)
            if crack > .01: P_ = [(1040, 252), (1092, 226), (1140, 250), (1196, 222), (1250, 246), (1306, 214), (1366, 238), (1412, 206)]; m = max(2, int(crack * 8)); line(c, P_[:m], 20 * min(1, crack * 2), mix(sn(tod, 3), INK, .5)); line(c, [(a, b + 3) for a, b in P_[:m]], 8 * min(1, crack * 2), INK)
            R = random.Random(9); [pine13(c, x, y, R.uniform(74, 120), tod, i, 1.0) for i, (x, y) in enumerate(sorted([(R.uniform(-200, 380), R.uniform(850, 1030)) for _ in range(12)] + [(R.uniform(860, 2200), R.uniform(880, 1050)) for _ in range(26)], key=lambda p: p[1]))]
            drift13(c, 1010, tod, 16, -260, 2260, 3, 0, 0, 40)
            if houses: [(rr(c, x - 50, 952 - h, 100, h, 4), fs(c, q, 7), poly(c, [(x - 66, 956 - h), (x, 906 - h), (x + 66, 956 - h)]), fs(c, sn(tod, 0), 7, 1), rr(c, x - 14, 968 - h, 28, 26, 3), fill_stroke(c, mix(Q('26315E'), rgb('FFD98A'), lit), 5, inkk())) for x, h, q in ((250, 60, '9A4A3E'), (820, 64, '3E7A6A'), (960, 56, '8A6A44'))]
            mini13(c, 560, 1006, 330, tod, lit, sign, load, chimney, bury); drift13(c, 1052, tod, 14, -260, 2260, 7, 1, 0, 40)
            line(c, [(-260, 1130), (500, 1120), (1200, 1136), (2260, 1110)], 54, mix(sn(tod, 2), INK, .25)); line(c, [(-260, 1130), (500, 1120), (1200, 1136), (2260, 1110)], 5, sn(tod, 0), .5)
            if gun: gun13(c, 1890, 1090, 150, t, -1, .62, shot, tod, True)
            if arrow > .01: P_ = PATH[:max(2, int(arrow * len(PATH)))]; line(c, P_, 30, INK, .85); c.set_dash([34, 26]); line(c, P_, 15, EMBER); c.set_dash([]); a, b = P_[-1], P_[-2]; an = math.atan2(a[1] - b[1], a[0] - b[0]); [line(c, [a, (a[0] - 60 * math.cos(an + q), a[1] - 60 * math.sin(an + q))], w, col) for w, col in ((32, INK), (16, EMBER)) for q in (-.6, .6)]
            if u is not None and u > 0:
                n = 9
                for i in range(n):
                    v = u * (.16 + .84 * i / (n - 1))
                    if v <= 0: continue
                    x, y = _along(PATH, min(1, v)); x -= max(0, v - 1) * 500; r = 46 + 190 * min(1.3, v) * (.55 + .45 * i / (n - 1)); cloudsnow13(c, x + 26 * math.sin(i * 2.2), y - r * .22, r, t, tod, 16, i + 3)
            if shot is not None and shot > .28:
                q = shot - .28; a = clamp(q / .06) * (1 - ease((q - .9) / 1.2)); [(disc(c, 1236 + 120 * out_cubic(q / 1.2) * R_.uniform(-1, 1), 206 + 90 * out_cubic(q / 1.2) * R_.uniform(-1, .5), (16 + 60 * out_cubic(q / .8)) * R_.uniform(.6, 1.2)), fillc(c, (1, 1, 1), .85 * a)) for R_ in [random.Random(2)] for _ in range(14)]
            if small is not None and small > .01:
                for j, (dx, w_, ph) in enumerate(((-60, .30, 0), (70, .26, .12), (10, .34, .22))):
                    v = clamp((small - ph) / (1 - ph)) * .62; [cloudsnow13(c, _along(PATH, v * (.3 + .7 * i / 3))[0] + dx, _along(PATH, v * (.3 + .7 * i / 3))[1] - 10, 20 + 70 * w_ * (i + 1) * min(1, v * 3), t, tod, 9, 20 + j * 4 + i) for i in range(4)] if v > .01 else None
            if front: front(c)
        fall13(c, t, snowfall, 1.0, 1.0, (0, 1))
        if over: over(c)
def signride13(c, t, u, d, tod='av13'):
    """The sign from the roof goes down the hill, lights on, and gets small."""
    v = clamp(u / d); k = ease(v)
    with light13(tod):
        sky13(c, tod, 560, t, 2, 4); drift13(c, 520, tod, 40, -200, 2160, 3, 2, 0, 40, 900, .5)
        for i, (y0, y1) in enumerate(((300, 860), (420, 1050), (560, 1240))): c.new_path(); c.move_to(-100, y0); c.curve_to(500, y0 + 60, 1300, y1 - 220, 2060, y1); c.line_to(2060, 1300); c.line_to(-100, 1300); c.close_path(); g = cairo.LinearGradient(0, y0, 0, y1 + 200); g.add_color_stop_rgb(0, *sn(tod, 0 if i else 1)); g.add_color_stop_rgb(1, *sn(tod, 1 if i else 2)); c.set_source(g); c.fill()
        [pine13(c, x, y, h, tod, s) for x, y, h, s in ((180, 470, 250, 1), (1720, 1010, 330, 2), (1880, 930, 280, 3), (60, 640, 330, 4))]
        def at(q): q = clamp(q); return lerp(60, 1560, q), 360 + 560 * q ** 1.25 - 40 * math.sin(q * 9) * (1 - q), lerp(1.06, .20, q ** .8)
        P_ = [at(k * i / 24) for i in range(25)]; [line(c, [(a[0], a[1] + 60 * a[2]), (b[0], b[1] + 60 * b[2])], 70 * a[2], sn(tod, 2), .8) for a, b in zip(P_, P_[1:])]
        x, y, s = at(k); R = random.Random(int(t * 20)); [(disc(c, x - R.uniform(0, 420) * s, y + 80 * s - R.uniform(0, 190) * s, R.uniform(10, 46) * s), fillc(c, (1, 1, 1), .75)) for _ in range(34)]; sign13(c, x + 10, y, 900 * s, t, 1.0, rot=.30 + .05 * math.sin(t * 13), posts=False, snowy=.0, broken=.35, tod=tod)
        [(disc(c, x + R.uniform(-420, 420) * s, y + 110 * s - R.uniform(0, 60) * s, R.uniform(8, 30) * s), fillc(c, (1, 1, 1), .85)) for _ in range(22)]
# ---------------- the last bus ----------------
def bus13(c, x, y, s, t=0.0, face=1, barb=None, lights=1.0, spin=1.0, tod='dusk13', words='DOWNHILL FROM HERE'):
    """The shuttle of the hotel from the side, everybody in it, skis on the roof. s: its length. barb(c, x, y, r): who leans out."""
    with At(c, x, y + 2 * math.sin(t * 17), s, 0, face):
        lw = .010; glow(c, .56, -.13, .34, SUN_L, .7 * lights); [(line(c, [(-.40 + .05 * i, -.425 - .012 * (i % 2)), (.26 + .04 * i, -.425 - .012 * (i % 2))], .020, inkk()), line(c, [(-.40 + .05 * i, -.425 - .012 * (i % 2)), (.26 + .04 * i, -.425 - .012 * (i % 2))], .009, Q(('E8503E', '2E8C7E', '3F6FC0')[i]))) for i in range(3)]
        sv(c, 'M-.50 -.07 L-.50 -.36 C-.50 -.40 -.48 -.41 -.45 -.41 L.38 -.41 C.45 -.41 .48 -.38 .50 -.30 L.53 -.20 C.54 -.18 .54 -.10 .53 -.07 Z'); fs(c, 'FFC23D', lw); c.rectangle(-.498, -.195, 1.026, .035); fl8(c, 'E8503E'); sv(c, 'M-.50 -.38 C-.4 -.435 .3 -.435 .42 -.40 L.38 -.41 L-.45 -.41 Z'); fl8(c, sn(tod, 0), 1, 1)
        for i in range(5):
            wx = -.44 + .165 * i; rr(c, wx, -.355, .14, .125, .012); fill_stroke(c, mix(Q('26315E'), rgb('FFD98A'), .75), lw, inkk()); c.save(); rr(c, wx, -.355, .14, .125, .012); c.clip()
            if i != 3 or barb is None: hcrew13(c, 0, 0, 0) if False else None; k_ = i % 2; q = .05; cx, cy = wx + .07, -.262 + .004 * math.sin(t * 9 + i); disc(c, cx, cy, q); fs(c, ('F0C2A0', 'A8714C', 'E7AE8C', 'F2D2B4', '8A5A3C')[i], .008); sv(c, f'M{cx - .053} {cy - .012} C{cx - .05} {cy - .07} {cx + .05} {cy - .07} {cx + .053} {cy - .012} Z'); fs(c, ('E8503E', '3F6FC0', '2E8C7E', '9A6FD0', 'FF8A3C')[i], .008); [(disc(c, cx + e * .017, cy + .008, .006), fillc(c, inkk())) for e in (-1, 1)]; c.new_path(); c.arc(cx, cy + .016, .014, .4, 2.7); c.set_source_rgb(*inkk()); c.set_line_width(.005); c.stroke()
            c.restore()
        rr(c, .39, -.355, .075, .285, .010); fs(c, 'F2F6FF', lw); rr(c, .402, -.34, .05, .13, .006); fill_stroke(c, mix(Q('26315E'), rgb('FFD98A'), .6), lw * .8, inkk()); text(c, words, -.06, -.110, .040, Q('8A3A22'))
        for wx in (-.31, .30): disc(c, wx, -.06, .072); fs(c, '2A2C3E', lw); disc(c, wx, -.06, .036); fs(c, 'C9D2E4', lw * .8); a = t * 9 * spin; line(c, [(wx - .03 * math.cos(a), -.06 - .03 * math.sin(a)), (wx + .03 * math.cos(a), -.06 + .03 * math.sin(a))], .008, inkk())
        disc(c, .525, -.145, .024); fill_stroke(c, mix(Q('8E97C4'), rgb('FFF3B8'), lights), lw * .8, inkk()); disc(c, -.497, -.15, .016); fill_stroke(c, rgb('FF4A4A'), lw * .6, inkk())
    if barb: bx, by = x + face * s * (-.44 + .165 * 3 + .07), y - s * .295; c.save(); c.rectangle(bx - s * .4, by - s * .4, s * .8, s * .4 + s * .072); c.clip(); barb(c, bx, by, s * .046); c.restore()
# ---------------- things that do not notice him ----------------
def faucet13(c, t, u, wave=0.0, tod='warm13', on=0.0):
    """A faucet with an eye, very near. His mittens are under it, and nothing comes."""
    with light13(tod):
        c.rectangle(0, 0, W, H); fl8(c, 'CFE4E0'); [line(c, [(x, 0), (x, 760)], 5, Q('A9CBC6'), .9) for x in range(60, 1920, 150)]; [line(c, [(0, y), (W, y)], 5, Q('A9CBC6'), .9) for y in range(70, 760, 150)]; rr(c, -60, 740, 2040, 420, 40); fs(c, 'F6F8FF', 14); oval(c, 960, 850, 640, 120); fs(c, 'DCE6F2', 12); oval(c, 960, 872, 560, 86); fl8(c, 'BFD0E4'); oval(c, 960, 900, 46, 14); fl8(c, '5A6488')
        sv(c, 'M880 780 L880 380 C880 180 1220 180 1220 380 L1220 452 L1120 452 L1120 396 C1120 312 980 312 980 396 L980 780 Z'); fs(c, 'C9D6EA', 14); curve(c, 'M912 740 L912 384 C916 262 1010 226 1080 232', 16, 'FFFFFF', .8); rr(c, 1106, 440, 128, 34, 10); fs(c, '8A96B4', 11); rr(c, 894, 470, 72, 108, 20); fs(c, '2A2C3E', 10); disc(c, 930, 508, 17); fillc(c, 'FF4A4A'); glow(c, 930, 508, 90, rgb('FF4A4A'), .5 + .3 * math.sin(t * 6)); rr(c, 852, 760, 156, 32, 12); fs(c, 'A9B6CE', 11)
        if on > .02: line(c, [(1170, 474), (1170, 860)], 46 * on, rgb('8FD3F5')); line(c, [(1160, 474), (1160, 860)], 10 * on, (1, 1, 1), .7)
    dx = 60 * math.sin(t * 9) * wave; [arm3(c, (1170 + k * 620, 1180), (1170 + k * 420, 900), (1170 + k * 92 + dx, 690 + 14 * math.sin(t * 8 + k) * wave), 190) for k in (-1, 1)]
def tub13(c, t, dark=0.0, tod='warm13', duck=True):
    """A bathtub with feet, a mountain of foam, and him."""
    with light13(tod):
        c.rectangle(0, 0, W, H); fl8(c, 'C7DDE9'); [(rr(c, 74 + 148 * q, 30 + 148 * r, 140, 140, 8), fl8(c, 'D9EAF2' if (q + r) % 2 else 'BAD3E2')) for q in range(-1, 13) for r in range(5)]; c.rectangle(0, 770, W, 400); fl8(c, '7E8CAE'); c.rectangle(0, 758, W, 18); fs(c, '5E6C92', 6)
        rr(c, 1500, 180, 250, 330, 14); fs(c, 'E8C79A', 11); rr(c, 1522, 202, 206, 286, 8); fl8(c, 'A9D3E6'); line(c, [(1552, 440), (1650, 240)], 14, (1, 1, 1), .4); line(c, [(960, 0), (960, 60)], 10, inkk()); oval(c, 960, 84, 120, 40); fill_stroke(c, mix(Q('8A8E9E'), rgb('FFF3C4'), 1 - dark), 10, inkk()); (glow(c, 960, 96, 640, rgb('FFE9B0'), .5 * (1 - dark)) if dark < .95 else None)
        [(sv(c, f'M{x - 34} 880 C{x - 50} 940 {x - 60} 960 {x - 30} 966 L{x + 34} 966 C{x + 50} 950 {x + 30} 930 {x + 30} 880 Z'), fs(c, 'F2C14E', 9)) for x in (520, 1400)]
        sv(c, 'M330 560 C340 800 440 900 620 906 L1300 906 C1480 900 1580 800 1590 560 Z'); fs(c, 'F6F8FF', 14); line(c, [(410, 640), (450, 770), (540, 846)], 14, (1, 1, 1), .8); rr(c, 296, 530, 1328, 56, 28); fs(c, 'FFFFFF', 13)
    if dark > .05: wash(c, (.03, .04, .14), .88 * dark)
    head(c, 960, 330 + 5 * math.sin(t * 2), 128, 'smug' if dark < .3 else 'shock', look=(0, -.2) if dark < .3 else (.8 * math.sin(t * 5), -.3), halo=dark > .3)
    R = random.Random(4); P_ = [(960 + 520 * R.uniform(-1, 1), 520 + 34 * R.uniform(-1, 1) - 60 * (1 - abs(i / 30 - .5) * 2), R.uniform(44, 92)) for i in range(30)]; k = 1 - .86 * dark; [(disc(c, a, b + 4 * math.sin(t * 2 + i), q), fill_stroke(c, mix((.05, .07, .2), (1, 1, 1), k), 7, mix((.02, .02, .08), rgb('9FB6DA'), k))) for i, (a, b, q) in enumerate(P_)]; [(disc(c, a, b + 4 * math.sin(t * 2 + i), q - 5), fillc(c, mix((.05, .07, .2), (1, 1, 1), k))) for i, (a, b, q) in enumerate(P_)]
    if duck: x, y = 1290 + 12 * math.sin(t * 1.4), 468 + 6 * math.sin(t * 2); D = lambda q: mix((.05, .07, .2), rgb(q), max(.14, k)); sv(c, f'M{x - 74} {y} C{x - 80} {y + 60} {x + 70} {y + 64} {x + 74} {y - 8} C{x + 90} {y - 40} {x + 40} {y - 20} {x + 6} {y - 18} C{x - 20} {y - 18} {x - 60} {y - 30} {x - 74} {y} Z'); fill_stroke(c, D('FFD34E'), 9, mix((.02, .02, .08), INK, max(.2, k))); disc(c, x - 44, y - 44, 42); fill_stroke(c, D('FFD34E'), 9, mix((.02, .02, .08), INK, max(.2, k))); poly(c, [(x - 82, y - 52), (x - 120, y - 40), (x - 82, y - 26)]); fill_stroke(c, D('FF7A2E'), 7, mix((.02, .02, .08), INK, max(.2, k))); disc(c, x - 54, y - 54, 7); fillc(c, INK)
def tray13(c, t, u, d, tod='warm13'):
    """Down the big stairs on a silver tray."""
    with light13(tod):
        c.set_source_rgb(*Q(WALLU)); c.paint(); [line(c, [(x - 9, y), (x + 9, y)], 4, Q('D6BD8E')) or line(c, [(x, y - 9), (x, y + 9)], 4, Q('D6BD8E')) for x in range(40, 1920, 110) for y in range(40, 900, 110)]
        off = (u * 900) % 160
        with Look(c, 960, 540, 1.0, 0):
            for i in range(-4, 18): x, y = 2300 - 160 * i - off, 1500 - 100 * i - off * .625; c.rectangle(x - 160, y, 172, 1200); fs(c, WAIN, 9); rr(c, x - 172, y - 18, 186, 34, 10); fs(c, CARP, 9)
            for i in range(-4, 18): x, y = 2300 - 160 * i - off, 1500 - 100 * i - off * .625; line(c, [(x - 80, y), (x - 80, y - 330)], 24, inkk()); line(c, [(x - 80, y), (x - 80, y - 330)], 11, Q('E8C79A'))
            line(c, [(-300, -580 + 246), (2300, 1050 + 246 - 50)], 46, inkk()); line(c, [(-300, -580 + 246), (2300, 1050 + 246 - 50)], 24, Q(WAIND))
    b = 16 * abs(math.sin(t * 16)); x, y = 900 + 40 * math.sin(t * 3), 640 - b
    with At(c, x, y, 1, .54): oval(c, 0, 34, 300, 44); fill_stroke(c, rgb('C9D6EA'), 13); oval(c, 0, 26, 230, 24); fillc(c, (1, 1, 1), .5); sit(c, 0, 30, 380, t, hug=0.0, mood='laugh', talk=.8, look=(.6, .2))
    [line(c, [(x - 420 - 90 * i, y - 330 + 70 * i), (x - 250 - 60 * i, y - 224 + 70 * i)], 13, (1, 1, 1), .75) for i in range(4)]
def beds13(c, t, u, tod='warm13'):
    """Forty beds in a row, and he takes every one."""
    with light13(tod):
        c.rectangle(0, 0, W, 760); fl8(c, 'C9DDD0'); [line(c, [(x, 0), (x, 760)], 12, Q('AFC8BC'), .8) for x in range(20, 1920, 90)]; c.rectangle(0, 760, W, 400); fl8(c, 'A66E44'); off = u * 760
        for i in range(8):
            x = 200 + 520 * i - off; hop = max(0, 1 - abs((x + 40) - 960) / 230) * abs(math.sin(t * 7)); rr(c, x - 220, 520, 34, 330, 12); fs(c, WAIND, 10); rr(c, x + 180, 620, 30, 230, 10); fs(c, WAIND, 10); rr(c, x - 206, 740, 400, 60, 10); fs(c, WAIN, 10); sv(c, f'M{x - 200} 750 L{x - 200} 690 C{x - 100} {676 + 40 * hop} {x + 80} {676 + 40 * hop} {x + 186} 690 L{x + 186} 750 Z'); fs(c, 'FFFDF6', 10); rr(c, x - 60, 684 + 20 * hop, 246, 74, 14); fs(c, ('E8503E', '3F6FC0', '2E8C7E', 'FFC23D')[i % 4], 9); pillow13(c, x - 140, 676, 124, -.08)
    j = abs(math.sin(t * 7)); y = 670 - 330 * j; him13(c, 930, y, 400, mood='laugh', talk=.8, hands=((-.27, -.12 - .1 * j), (.27, -.12 - .1 * j)), feet=((-.12, -.10 * j), (.12, -.16 * j)))
# ---------------- what the sensor sees ----------------
def sensor13(c, t, draw, label='', warm=None, seen=0, a=1.0, title='SENSOR'):
    """draw(c) paints any scene; the sensor makes it blue, because nothing in it is warm. warm(c): something that is."""
    draw(c)
    if a < .02: return
    c.save(); c.set_operator(cairo.OPERATOR_HSL_COLOR); c.set_source_rgba(.12, .26, .86, a); c.paint(); c.set_operator(cairo.OPERATOR_MULTIPLY); c.set_source_rgba(.42, .50, .92, a); c.paint(); c.restore()
    if warm: c.push_group(); warm(c); c.save(); c.set_operator(cairo.OPERATOR_HSL_COLOR); c.set_source_rgba(1, .42, .05, .95); c.paint(); c.restore(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
    [line(c, [(0, y), (W, y)], 2, (0, 0, .1), .22 * a) for y in range(0, H, 7)]; col = rgb('7FE0F2') if not seen else rgb('FFC23D'); m = 130
    for x, y, sx, sy in ((m, m, 1, 1), (W - m, m, -1, 1), (m, H - 230, 1, -1), (W - m, H - 230, -1, -1)): line(c, [(x + 90 * sx, y), (x, y), (x, y + 90 * sy)], 9, col, a)
    if label: w = tw(label, 58) + 70; rr(c, 960 - w / 2, 150, w, 88, 18); c.set_source_rgba(.03, .05, .18, .85 * a); c.fill_preserve(); c.set_source_rgba(*col, a); c.set_line_width(5); c.stroke(); text(c, label, 960, 214, 58, col)
def space13(c, t, day=0.0, deg=None, moonk=1.0):
    """A real moon, half in the sun or not at all, and how warm it is there."""
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *mix(rgb('02040F'), rgb('16204E'), day * .6)); g.add_color_stop_rgb(1, *mix(rgb('0C1440'), rgb('5A3A6E'), day * .7)); c.set_source(g); c.paint(); R = random.Random(4); [(disc(c, R.uniform(0, W), R.uniform(0, H), R.choice((1.4, 1.8, 2.6, 3.4))), fillc(c, (1, 1, .96), R.uniform(.3, .95) * (1 - .5 * day))) for _ in range(190)]
    if day > .02: glow(c, 2020, 470, 1500, rgb('FFC25A'), .75 * day); disc(c, 2040, 470, 260); fillc(c, 'FFF3C4', day)
    x, y, r = 760, 470, 330; glow(c, x, y, r * 2.0, mix(rgb('8FA6F0'), rgb('FFC25A'), day), .35); disc(c, x, y, r); fillc(c, mix(rgb('5A668E'), rgb('FFE394'), day)); c.save(); disc(c, x, y, r); c.clip(); R = random.Random(7)
    for a, b, q in ((-.34, -.42, .20), (.30, -.30, .15), (-.12, .22, .24), (.44, .30, .13), (-.62, .14, .12), (.08, -.68, .10), (.10, .66, .15), (-.44, .62, .11), (.70, -.06, .10)): disc(c, x + a * r, y + b * r, q * r); fillc(c, mix(rgb('47527A'), rgb('F2B95A'), day)); c.new_path(); c.arc(x + a * r, y + b * r, q * r * .86, .1, 2.7); c.set_source_rgba(1, 1, 1, .18 + .35 * day); c.set_line_width(q * r * .14); c.stroke()
    if day < .99: disc(c, x - 90 + 500 * day * -1, y, r * 1.10); c.rectangle(x + 900, y - 900, -1800, 1800); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fillc(c, (.02, .03, .12), .34); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.restore(); disc(c, x, y, r); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
    if deg is not None:
        tx, y0, y1 = 1330, 170, 760; f = clamp((deg + 260) / 540); rr(c, tx - 40, y0, 80, y1 - y0, 40); fill_stroke(c, PAPER, 13); col = mix(rgb('3F7BFF'), rgb('FF5A2E'), clamp((deg + 210) / 460)); disc(c, tx, y1 + 28, 78); fill_stroke(c, col, 13); yy = lerp(y1 - 10, y0 + 36, f); rr(c, tx - 20, yy, 40, y1 + 20 - yy, 18); fillc(c, col); [line(c, [(tx + 46, lerp(y1 - 10, y0 + 36, (q + 260) / 540)), (tx + 74, lerp(y1 - 10, y0 + 36, (q + 260) / 540))], 7, PAPER, .8) for q in (-200, -100, 0, 100, 200)]; s = f'{int(round(deg))}°'.replace('-', '−'); text(c, s, 1440, yy + 42, 150, col if deg > 0 else rgb('9FC4FF'), stroke=16, align='l')
def ecg13(c, t, beats, x=250, y=560, w=1420, amp=190, sec=9.0, col='FF6A6A', a=1.0, now=.80, lw=13):
    """Her heart as a line that runs along; every tooth is a real beat of the film."""
    P_ = []; px = w / sec
    for i in range(0, int(w) + 1, 5):
        tt = t + (i - w * now) / px; v = 0.0
        if tt <= t:
            for b in beats:
                q = tt - b
                if -.25 < q < .6: v += -.16 * math.exp(-((q + .10) / .05) ** 2) + 1.0 * math.exp(-(q / .028) ** 2) - .34 * math.exp(-((q - .07) / .035) ** 2) - .22 * math.exp(-((q - .30) / .07) ** 2)
        P_.append((x + i, y - amp * v))
    k = int(w * now / 5); line(c, P_[:k + 1], lw + 12, INK, a); line(c, P_[:k + 1], lw, rgb(col), a); p = P_[k]; glow(c, *p, 90, rgb(col), .8 * a); disc(c, *p, 16); fillc(c, (1, 1, 1), a); return p
def heartsign13(c, x, y, s, beat=0.0, col='E8354A'):
    with At(c, x, y, s * (1 + .16 * beat)): sv(c, 'M0 .46 C-.70 .02 -.62 -.52 -.26 -.52 C-.10 -.52 -.02 -.42 0 -.32 C.02 -.42 .10 -.52 .26 -.52 C.62 -.52 .70 .02 0 .46 Z'); fs(c, col, .08, 1); curve(c, 'M-.36 -.26 C-.34 -.36 -.28 -.40 -.22 -.40', .07, 'FFFFFF', .8, 1)
def soup13(c, x, y, s, rot=0.0):
    with At(c, x, y, s, rot): rr(c, -.30, -.84, .60, .84, .05); fs(c, 'E8503E', .035); c.rectangle(-.30, -.60, .60, .36); fl8(c, 'FFF6E6'); [(oval(c, 0, q, .30, .06), fs(c, 'C9D6EA', .035)) for q in (-.84, 0)]; oval(c, 0, -.84, .23, .040); c.set_source_rgba(*inkk(), .5); c.set_line_width(.018); c.stroke(); text(c, 'SOUP', 0, -.36, .21, Q('E8503E')); rr(c, -.29, -.62, .58, .02, .01); fl8(c, 'F2C14E'); rr(c, -.29, -.24, .58, .02, .01); fl8(c, 'F2C14E')
def screen13(c, t, rows, hot=None, show=99.0, me=None, title='WHO IS HERE', scan=True):
    """The guest list on the computer. rows: (number, room, since). show: how many rows have come already."""
    c.set_source_rgb(*rgb('0C1230')); c.paint(); rr(c, 90, 60, 1740, 850, 46); fill_stroke(c, rgb('10204A'), 16); rr(c, 120, 90, 1680, 790, 30); c.set_source_rgba(.37, .89, .96, .25); c.set_line_width(4); c.stroke(); col = rgb('7FE0F2'); text(c, title, 190, 206, 74, col, align='l'); line(c, [(190, 244), (1730, 244)], 5, col, .6); [text(c, q, x, 306, 38, mix(col, INK, .35), align='l') for q, x in (('NO.', 200), ('ROOM', 380), ('SINCE', 1160))]
    for i, (n, room, since_) in enumerate(rows):
        k = clamp(show - i)
        if k < .02: continue
        y = 400 + 116 * i; h = hot == i
        if h: rr(c, 170, y - 74, 1580, 104, 18); fillc(c, 'FFC23D', .95)
        [text(c, q, x, y, 66, INK if h else mix(rgb('10204A'), PAPER, k), align='l') for q, x in ((n, 210), (room, 380), (since_, 1160))]
    if scan: yy = (t * 260) % 1000; c.rectangle(100, yy, 1720, 60); c.set_source_rgba(.5, .9, 1, .04); c.fill()
    if me: me(c)
# ---------------- the neighbours, the law, the town ----------------
def cottage13(c, x, y, s, tod, wall='9A4A3E', who=None, lit=1.0, snow_=.5, door=True, shut=False):
    with At(c, x, y, s):
        rr(c, .18, -1.32, .16, .36, .02); fs(c, STONE, .022); rr(c, -.52, -.72, 1.04, .72, .02); fs(c, wall, .026); poly(c, [(-.66, -.70), (0, -1.22), (.66, -.70)]); fs(c, ROOF, .026); sv(c, 'M-.70 -.70 C-.5 -.98 -.2 -1.24 0 -1.30 C.2 -1.24 .5 -.98 .70 -.70 C.5 -.80 .3 -.94 0 -1.12 C-.3 -.94 -.5 -.80 -.70 -.70 Z'); fs(c, sn(tod, 0), .022, 1)
        rr(c, -.42, -.58, .40, .36, .03); fill_stroke(c, mix(Q('26315E'), rgb('FFD98A'), lit), .024, inkk())
        if who: c.save(); rr(c, -.42, -.58, .40, .36, .03); c.clip(); who(c); c.restore(); rr(c, -.42, -.58, .40, .36, .03); c.set_source_rgb(*inkk()); c.set_line_width(.024); c.stroke()
        rr(c, .10, -.50, .28, .50, .02); fs(c, '35406E', .024); disc(c, .33, -.25, .02); fl8(c, 'F2C14E')
        if snow_ > .02: sv(c, f'M-.80 .04 C-.6 {-.12 - .5 * snow_} -.3 {-.06 - .5 * snow_} 0 {-.10 - .5 * snow_} C.3 {-.05 - .5 * snow_} .6 {-.14 - .45 * snow_} .80 .04 Z'); fl8(c, sn(tod, 0), 1, 1)
def town13(c, t, tod='grey13', front=None):
    """A town at the end of a road that is closed. Somebody waves from every window."""
    with light13(tod):
        sky13(c, tod, 640, t, 4); drift13(c, 520, tod, 60, -100, 2020, 2, 2, 0, 40, 900, .7); drift13(c, 640, tod, 40, -100, 2020, 4, 1, 0, 40)
        wave = lambda i, sk, hat: (lambda c: (line(c, [(-.12, -.22), (-.08 + .05 * math.sin(t * 7 + i), -.50)], .06, inkk()), line(c, [(-.12, -.22), (-.08 + .05 * math.sin(t * 7 + i), -.50)], .036, Q(sk)), disc(c, -.24, -.36, .11), fs(c, sk, .02), sv(c, 'M-.36 -.38 C-.35 -.50 -.13 -.50 -.12 -.38 Z'), fs(c, hat, .02), [(disc(c, -.24 + e * .035, -.35, .012), fillc(c, inkk())) for e in (-1, 1)]))
        for i, (x, y, s, w, sk, hat, h) in enumerate(((330, 700, 270, '3E7A6A', 'F0C2A0', 'E8503E', .62), (1010, 690, 250, '8A6A44', 'A8714C', '3F6FC0', .70), (1590, 710, 280, '9A4A3E', 'E7AE8C', 'FFC23D', .60), (660, 860, 330, 'C98A44', '8A5A3C', '9A6FD0', .50), (1300, 880, 340, '4A6AA6', 'F2D2B4', '2E8C7E', .46))): cottage13(c, x, y, s, tod, w, wave(i, sk, hat), 1.0, h)
        drift13(c, 890, tod, 34, -100, 2020, 6, 0, 0, 40)
        rr(c, 150, 720, 20, 240, 4); fs(c, '8A93B4', 7); rr(c, 20, 640, 290, 130, 12); fs(c, 'E8503E', 9); text(c, 'ROAD', 165, 698, 56, PAPER); text(c, 'CLOSED', 165, 750, 50, PAPER)
        if front: front(c)
    fall13(c, t, .7, .8)
def crystals13(c, t, wave=None, dim=1.0):
    """Snow from very near: stars with a lot of air between them. wave: seconds since a sound went in from the left."""
    g = cairo.LinearGradient(0, 0, W, H); g.add_color_stop_rgb(0, *rgb('2C478F')); g.add_color_stop_rgb(1, *rgb('0E1C4C')); c.set_source(g); c.paint(); R = random.Random(11)
    if wave is not None:
        for i in range(12):
            r = 90 + 520 * (wave - i * .20)
            if r > 90: a = clamp(1 - (r - 260) / 980) ** 1.4; c.new_path(); c.arc(-60, 500, r, -1.0, 1.0); c.set_source_rgba(1, .80, .36, a); c.set_line_width(26 * a + 3); c.stroke()
    for i in range(46):
        x, y, s, rot = R.uniform(-40, W + 40), R.uniform(-40, H + 40), R.uniform(54, 130), R.uniform(0, 1) + .05 * math.sin(t * .7 + i); x = max(x, 420 + R.uniform(-200, 100)) if wave is not None and x < 420 else x; near = R.random()
        with At(c, x, y, s, rot):
            for k in range(6):
                a = k * math.pi / 3; ca, sa = math.cos(a), math.sin(a); col = mix(rgb('8FB2F0'), (1, 1, 1), .35 + .65 * near); line(c, [(0, 0), (ca, sa)], .15, INK, .55); line(c, [(0, 0), (ca, sa)], .085, col)
                for q, L_ in ((.45, .30), (.72, .22)): [line(c, [(ca * q, sa * q), (ca * q + L_ * math.cos(a + e), sa * q + L_ * math.sin(a + e))], .065, col) for e in (-.9, .9)]
def split13(c, left, right, u=9.0, slant=90):
    """Two places in one picture, with a slanted line between them."""
    k = ease(u / .28); x = lerp(W + 200, 960, k); left(c); c.save(); poly(c, [(x + slant, -10), (W + 300, -10), (W + 300, H + 10), (x - slant, H + 10)]); c.clip(); right(c); c.restore(); line(c, [(x + slant, -20), (x - slant, H + 20)], 34, INK); line(c, [(x + slant, -20), (x - slant, H + 20)], 14, PAPER)
def office13(c, t, tod='dim13', **k):
    """The wildlife office at eight in the morning in a storm: a map with pins, a moose on the wall made of cardboard, a mug."""
    with light13(tod, k=.86):
        c.rectangle(0, 0, W, H); fl8(c, '7E9A7A'); [line(c, [(x, 0), (x, H)], 9, Q('6E8A6C'), .8) for x in range(30, 1920, 86)]; rr(c, 1290, 110, 470, 330, 10); fs(c, 'EADFC2', 11); [curve(c, f'M1300 {150 + 44 * i} C1400 {120 + 50 * i} 1560 {190 + 40 * i} 1750 {150 + 44 * i}', 4, 'A8B88A') for i in range(7)]; [(disc(c, a, b, 11), fs(c, 'E8503E', 5)) for a, b in ((1380, 200), (1500, 300), (1620, 220), (1690, 360), (1440, 380))]; c.rectangle(0, 900, W, 300); fs(c, '8A5A34', 12)
def nightwork13(c, t, i, u=0.0, d=1.4):
    """Somebody who is awake so that somebody else can sleep. 0: a hospital, 1: a bakery, 2: a snowplow, 3: a door that is closed very softly."""
    if i == 0:
        with light13('dim13', k=.62):
            c.rectangle(0, 0, W, H); fl8(c, '8FA6C8'); c.rectangle(0, 830, W, 300); fl8(c, '6A7CA0'); rr(c, 1250, 120, 330, 380, 8); fillc(c, rgb('0C1640')); [(disc(c, 1290 + 60 * q, 170 + 50 * ((q * 3) % 5), 3), fillc(c, (1, 1, 1), .8)) for q in range(5)]; rr(c, 1250, 120, 330, 380, 8); c.set_source_rgb(*inkk()); c.set_line_width(22); c.stroke(); line(c, [(1700, 830), (1700, 220)], 13, inkk()); rr(c, 1660, 230, 80, 120, 16); fs(c, 'BFE6FF', 8); line(c, [(1700, 350), (1690, 520), (1400, 640)], 5, Q('E3F1FF'))
            rr(c, 760, 640, 860, 90, 14); fs(c, 'F6F8FF', 11); [line(c, [(q, 730), (q, 850)], 18, inkk()) for q in (800, 1580)]; pillow13(c, 1500, 610, 210, -.1, logo=False); disc(c, 1452, 566, 62); fs(c, 'E3AE86', 10); [(c.new_path(), c.arc(1430 + 34 * e, 566, 13, .4, 2.8), c.set_source_rgb(*inkk()), c.set_line_width(6), c.stroke()) for e in (0, 1)]; sv(c, 'M1396 548 C1400 496 1500 494 1510 552 C1480 530 1430 526 1396 548 Z'); fs(c, '3B2A3A', 8); sv(c, 'M780 640 C840 560 1240 560 1400 620 L1400 700 L780 700 Z'); fs(c, '7FC4B8', 11)
            def hn(c, x, y, r):
                with At(c, x, y, r): lw = .105; [(disc(c, a, b, q), fs(c, '2A2028', lw)) for a, b, q in ((.80, -.62, .42),)]; disc(c, 0, 0, 1); fs(c, '9A6240', lw); face10(c, 'soft', (.7, .3), 0, 0, '2A2028', lw, lash=1.0, nose='6A3E28'); sv(c, 'M-1.03 .02 C-1.10 -.82 -.60 -1.16 0 -1.14 C.60 -1.16 1.10 -.82 1.03 .02 C.80 -.50 .40 -.60 0 -.60 C-.40 -.60 -.80 -.50 -1.03 .02 Z'); fs(c, '2A2028', lw)
            body9(c, 620, 900, 640, hn, coat='4FA8A0', legs='4FA8A0', boot='F6F8FF', hand='9A6240', hands=((-.10, .20), (.26, .12)), lean=.06)
            glow(c, 850, 560, 420, rgb('FFE9B0'), .40)
        night(c, .34, ((900, 560, 640, 1.0),))
    elif i == 1:
        with light13('warm13', k=.92):
            c.rectangle(0, 0, W, H); fl8(c, 'C98A5A'); [(rr(c, -40 + 180 * q + 90 * (r % 2), 40 + 92 * r, 168, 80, 8), fl8(c, 'D69A68' if (q + r) % 2 else 'BE7E50')) for q in range(12) for r in range(9)]; sv(c, 'M1180 760 L1180 420 C1180 240 1680 240 1680 420 L1680 760 Z'); fs(c, '3A2430', 14); [flame(c, 1290 + 100 * q, 740, 170, t, .95, q) for q in range(4)]; glow(c, 1430, 640, 760, rgb('FF9A4A'), .6); rr(c, 100, 110, 300, 250, 8); fillc(c, rgb('0C1640')); disc(c, 190, 200, 34); fillc(c, 'EEF1FF'); rr(c, 100, 110, 300, 250, 8); c.set_source_rgb(*inkk()); c.set_line_width(20); c.stroke(); c.rectangle(0, 880, W, 300); fs(c, '8A5534', 12); [(oval(c, 210 + 118 * q, 860 - 14 * (q % 2), 62, 38), fs(c, 'E8B060', 8)) for q in range(5)]
            def hk(c, x, y, r):
                with At(c, x, y, r): lw = .105; ears10(c, 'F2C7A2'); disc(c, 0, 0, 1); fs(c, 'F2C7A2', lw); face10(c, 'soft', (.4, .2), 0, 0, '6A5A50', lw); sv(c, 'M-.44 .40 C-.2 .28 .2 .28 .44 .40 C.3 .56 -.3 .56 -.44 .40 Z'); fs(c, 'D9D4CC', lw * .7); sv(c, 'M-1.0 -.46 C-1.5 -.8 -1.2 -1.6 -.6 -1.5 C-.3 -1.9 .4 -1.9 .6 -1.5 C1.2 -1.6 1.5 -.8 1.0 -.46 Z'); fs(c, 'FFFFFF', lw)
            bust13(c, 820, 420, 138, hk, 'F6F2EA', 'F2C7A2', t, ((-1.5, 2.6), (1.5, 2.6)), over=None); rr(c, 560, 760, 520, 34, 8); fs(c, '5A6488', 10); [(oval(c, 640 + 122 * q, 742, 70, 40), fs(c, 'E8B060', 8), line(c, [(610 + 122 * q, 728), (668 + 122 * q, 744)], 6, Q('B97A3A'))) for q in range(4)]
    elif i == 2:
        c.save(); sky13(c, 'deep13', 560, t, 2); drift13(c, 560, 'deep13', 40, -100, 2020, 2, 1); poly(c, [(820, 560), (1100, 560), (1700, 1100), (220, 1100)]); fillc(c, '3A4470'); plow_front(c, 960, 940, 900, t); c.restore(); fall13(c, t, 1.0, .5)
    else:      # nobody says who that is
        with light13('dim13', k=.60):
            c.rectangle(0, 0, W, H); fl8(c, '6A78B0'); [text(c, '✦' if False else '*', x, y, 70, Q('8A98CC')) for x in range(80, 1920, 210) for y in range(110, 800, 170)]; c.rectangle(0, 830, W, 300); fl8(c, '6A5266'); rr(c, 230, 130, 360, 380, 10); fillc(c, rgb('0C1A56')); moon8(c, 420, 300, 74); [(disc(c, 260 + 70 * q, 170 + 60 * ((q * 2) % 5), 3), fillc(c, (1, 1, 1), .9)) for q in range(5)]; rr(c, 230, 130, 360, 380, 10); c.set_source_rgb(*inkk()); c.set_line_width(24); c.stroke(); line(c, [(410, 136), (410, 506)], 12, inkk()); poly(c, [(250, 520), (580, 520), (1000, 1080), (420, 1080)]); fillc(c, (.75, .84, 1), .16)
            rr(c, 200, 690, 760, 130, 16); fs(c, '4A6AB0', 11); rr(c, 180, 470, 40, 380, 12); fs(c, WAIND, 10); rr(c, 940, 560, 36, 290, 12); fs(c, WAIND, 10); pillow13(c, 330, 672, 220, -.06, logo=False); sv(c, 'M380 700 C420 590 520 580 600 640 C720 620 860 640 940 700 L940 760 L380 760 Z'); fs(c, 'E8B24A', 11); [curve(c, f'M{470 + 130 * q} 650 C{480 + 130 * q} 690 {470 + 130 * q} 720 {480 + 130 * q} 756', 6, 'C9902E') for q in range(4)]
            with At(c, 196, 462, 74, -.35): cap(c, 1, .115)      # an orange cap on the bedpost
            rr(c, 1010, 690, 190, 150, 8); fs(c, WAIN, 9); rr(c, 1040, 640, 130, 52, 8); fs(c, '35406E', 8); [(disc(c, 1076 + 58 * q, 666, 13), fs(c, 'C9D2E4', 5)) for q in (0, 1)]
            k = ease(clamp(u / d)); dx = 1500; g = cairo.LinearGradient(dx - 190, 0, dx + 190, 0); g.add_color_stop_rgb(0, *rgb('FFD98A')); g.add_color_stop_rgb(1, *rgb('E8A04A')); rr(c, dx - 190, 150, 380, 700, 6); c.set_source(g); c.fill(); poly(c, [(dx - 180, 850), (dx + 180, 850), (dx + 60, 1090), (dx - 520, 1090)]); c.set_source_rgba(1, .85, .5, .30 * (1 - .8 * k)); c.fill()
            s_ = (.10, .07, .16); sv(c, f'M{dx - 78} 850 C{dx - 96} 640 {dx - 92} 500 {dx - 70} 450 C{dx - 40} 400 {dx + 50} 400 {dx + 84} 450 C{dx + 110} 520 {dx + 106} 660 {dx + 92} 850 Z'); fillc(c, s_); disc(c, dx + 6, 342, 70); fillc(c, s_); disc(c, dx + 52, 288, 40); fillc(c, s_); line(c, [(dx + 80, 480), (dx + 128, 590), (dx + 176, 560)], 34, s_); rr(c, dx - 134, 560, 58, 84, 10); fillc(c, s_); line(c, [(dx - 80, 480), (dx - 108, 590)], 32, s_)      # her back, her hair in a knot, a bag for the night
            wd_ = 380 * k * .80; poly(c, [(dx + 190 - wd_, 150 - 10 * k), (dx + 190, 150), (dx + 190, 850), (dx + 190 - wd_, 850 + 20 * k)]); fs(c, '8A5534', 12); rr(c, dx - 206, 134, 412, 730, 8); c.set_source_rgb(*inkk()); c.set_line_width(20); c.stroke()
if __name__ == '__main__':
    from L13_base import cells13
    def draw(c, t):
        i = int(t); u = 1.0
        if i == 0: slope13(c, u, 'storm13', crack=1)
        elif i == 1: slope13(c, u, 'storm13', u=.55, sign=1)
        elif i == 2: slope13(c, u, 'storm13', u=1.1)
        elif i == 3: signride13(c, u, 1.3, 3)
        elif i == 4: sky13(c, 'dusk13', 700, u); drift13(c, 800, 'dusk13'); bus13(c, 960, 900, 1500, u, barb=lambda c, x, y, r: bbarb13(c, x, y, r, u, mood='cross'))
        elif i == 5: faucet13(c, u, 0)
        elif i == 6: tub13(c, u)
        elif i == 7: tub13(c, u, 1)
        elif i == 8: tray13(c, u, .4, 2)
        elif i == 9: beds13(c, 1.13, .5)
        elif i == 10: sensor13(c, u, lambda c: lobby13(c, u, 'warm13', (1700, 540, 1), words13(('NIGHT 3       ',) * 4), actors=lambda c: him13(c, 1800, 900, 420)), 'NOBODY')
        elif i == 11: sensor13(c, u, lambda c: den13(c, u, bear=False), '4 GUESTS', warm=lambda c: bear13(c, 1010, 880, 560, u, cubs=3), seen=1)
        elif i == 12: space13(c, u, 0, -208)
        elif i == 13: space13(c, u, 1, 250)
        elif i == 14: town13(c, u)
        elif i == 15: crystals13(c, u, 1.4)
        elif i < 20: nightwork13(c, u, i - 16, .8)
        elif i == 20: slope13(c, u, 'last13', shot=.6, small=.5, gun=True, houses=True)
        elif i == 21: screen13(c, u, (('1', 'BOILER ROOM', 'NOVEMBER 9'), ('2', 'BOILER ROOM', '2:00 AM'), ('3', 'BOILER ROOM', '2:05 AM'), ('4', 'BOILER ROOM', '2:07 AM')), hot=0)
        elif i == 22: c.set_source_rgb(.2, .1, .15); c.paint(); ecg13(c, 20.0, [5, 12.5, 19.5]); heartsign13(c, 300, 250, 200); soup13(c, 1200, 900, 400); him13(c, 700, 950, 500, bare=True); him13(c, 960, 950, 500, badge=True)
        elif i == 23: split13(c, lambda c: office13(c, u), lambda c: lobby13(c, u, 'dim13', (1200, 400, 1.2), words13(('NIGHT 3       ',) * 4)))
    stills(draw, range(24), 'out/snowviews.jpg', 6, .333)
