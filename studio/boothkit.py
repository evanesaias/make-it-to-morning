"""Things of Long 5: the phone booth from every side, the phone with its two last buttons, the handset, the duck, the phone book, peaches, water, the scorpion who lives in the 1,
three coyotes, his car with the hood up, a search plane, a rescue helicopter and its pilot, Linda with her headset, and what a button really is: two notes. Use after `import widescreen`."""
from boothland import *
from pickleprops import tag3
WO.COATS['coy'] = ('C99A66', '7E5A44', 'F6E6CC'); WO.COATS['coy2'] = ('B98A60', '6A4A40', 'F0DCC0'); WO.COATS['coy3'] = ('DDB47E', '946A4A', 'FFF2DC')
BELL, BELL_D, STEEL, STEEL_D = '2F6FC4', '1D4488', 'CBD5E8', '8794B4'
KEYS5 = '123456789*0#'; LET5 = {'2': 'ABC', '3': 'DEF', '4': 'GHI', '5': 'JKL', '6': 'MNO', '7': 'PQRS', '8': 'TUV', '9': 'WXYZ'}
LOW5 = {k: (697, 770, 852, 941)[i // 3] for i, k in enumerate(KEYS5)}; HIGH5 = {k: (1209, 1336, 1477)[i % 3] for i, k in enumerate(KEYS5)}      # the two notes of every button (ITU-T Q.23)
YEL, BLU = rgb('FFC93A'), rgb('58C4FF')       # the low note and the high note, all through the film
GRN = rgb('6BE58A')
def ln(c, P, w, col, a=1.0): line(c, P, w, Q(col), a)
def inkline(c, P, w, col, k=1.55): line(c, P, w * k, inkk()); line(c, P, w, Q(col))

# ---------------- the phone ----------------
def key5(c, x, y, w, ch, down=0.0, lit=0.0, glowc=None, face=STEEL):
    """One metal button. x, y: its middle; w: its width; down: how far it is pressed."""
    h = w * .86; d = w * .085; yy = y + d * down
    if lit > .01: glow(c, x, y, w * 1.5, glowc or SUN_L, .8 * lit)
    rr(c, x - w / 2, y - h / 2 + d, w, h, w * .16); fillc(c, mix(Q(STEEL_D), inkk(), .5)); rr(c, x - w / 2, yy - h / 2, w, h, w * .16); g = cairo.LinearGradient(0, yy - h / 2, 0, yy + h / 2); q = Q(face); q = mix(q, glowc or SUN_L, .55 * lit); g.add_color_stop_rgb(0, *mix(q, (1, 1, 1), .45)); g.add_color_stop_rgb(.5, *q); g.add_color_stop_rgb(1, *mix(q, inkk(), .18)); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*inkk()); c.set_line_width(w * .055); c.stroke()
    lt = LET5.get(ch, ''); text(c, ch, x, yy + w * (.30 if lt else .22), w * .60, inkk()); lt and text(c, lt, x, yy - h * .24, w * .17, mix(inkk(), Q(STEEL_D), .25))
def hole5(c, x, y, w, t=0.0, eyes=0.0, look=(0, 0), seed=0, blink=0.0, glowk=0.0, sand=1.0):
    """Where a button used to be. eyes: somebody is at home."""
    h = w * .86; R = random.Random(seed); P = []; n = 18
    rr(c, x - w / 2, y - h / 2, w, h, w * .16); fillc(c, mix(Q('6A7590'), inkk(), .2))
    for i in range(n): a = 2 * math.pi * i / n; k = R.uniform(.86, 1.0); q = max(abs(math.cos(a)), abs(math.sin(a))) ** .72; P.append((x + math.cos(a) / q * w * .43 * k, y + math.sin(a) / q * h * .43 * k))
    poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*mix((.01, .01, .04), inkk(), .3)); c.fill_preserve(); c.set_source_rgb(*inkk()); c.set_line_width(w * .055); c.stroke(); c.save(); poly(c, P); c.clip(); g = cairo.LinearGradient(0, y - h / 2, 0, y + h / 2); g.add_color_stop_rgba(0, 0, 0, 0, .9); g.add_color_stop_rgba(.55, .02, .02, .06, .4); g.add_color_stop_rgba(1, .2, .2, .3, .28); c.set_source(g); c.paint()
    if sand > .01: c.new_path(); c.move_to(x - w, y + h * .30); c.curve_to(x - w * .2, y + h * .16, x + w * .2, y + h * .40, x + w, y + h * .24); c.line_to(x + w, y + h); c.line_to(x - w, y + h); c.close_path(); fillc(c, Q('C89A62'), .55 * sand)
    if glowk > .01: glow(c, x, y, w * .8, mix(YEL, GRN, .5), glowk)
    if eyes > .02:
        for k in (-1, 1):
            ex, ey = x + k * w * .135, y - h * .02
            if blink > .5: line(c, [(ex - w * .06, ey), (ex + w * .06, ey)], w * .03, (.85, .9, 1)); continue
            oval(c, ex, ey, w * .088 * eyes, w * .11 * eyes); fillc(c, (1, 1, .96)); oval(c, ex + look[0] * w * .035, ey + look[1] * w * .04, w * .042 * eyes, w * .056 * eyes); fillc(c, INK)
    c.restore()
def pad5(c, x, y, w, t=0.0, have='29', press=None, lit=None, eyes=0.0, look=(0, 0), blink=0.0, plate=True, lines=None, one=0.0, detail=1.0):
    """The keypad, twelve places, the middle at x, y; w: the width of the plate. have: the buttons that are left; press: {'9': 1.0}; lit: {'9': 1.0}; eyes: in the hole of the 1.
    lines: (row 0..3 or None, how strong, column 0..2 or None, how strong): the low note comes in from the left, the high one from above; one: the hole of the 1 lights up."""
    press, lit = press or {}, lit or {}; g = w * .285; kw = w * .235; h = w * 1.24
    if plate:
        rr(c, x - w / 2, y - h / 2, w, h, w * .07); gr = cairo.LinearGradient(x - w / 2, y - h / 2, x + w / 2, y + h / 2); q = Q('9AA7C6'); gr.add_color_stop_rgb(0, *mix(q, (1, 1, 1), .28)); gr.add_color_stop_rgb(.5, *q); gr.add_color_stop_rgb(1, *mix(q, inkk(), .22)); c.set_source(gr); c.fill_preserve(); c.set_source_rgb(*inkk()); c.set_line_width(w * .022); c.stroke()
        if detail > .5:
            R = random.Random(5); [line(c, [(a, b), (a + R.uniform(-.10, .14) * w, b + R.uniform(-.05, .05) * w)], w * .003, mix(q, (1, 1, 1), .6), .5) for a, b in [(x + R.uniform(-.46, .36) * w, y + R.uniform(-.46, .46) * h) for _ in range(30)]]
            for a in (-1, 1):
                for b in (-1, 1): sx, sy = x + a * w * .455, y + b * h * .463; c.new_path(); c.arc(sx, sy, w * .021, 0, 2 * math.pi); fill_stroke(c, mix(q, (1, 1, 1), .4), w * .007, inkk()); line(c, [(sx - w * .012, sy - w * .006), (sx + w * .012, sy + w * .006)], w * .006, inkk())
    for i, ch in enumerate(KEYS5):
        kx, ky = x + (i % 3 - 1) * g, y + (i // 3 - 1.5) * g * .98
        if ch in have: key5(c, kx, ky, kw, ch, press.get(ch, 0), lit.get(ch, 0))
        else: hole5(c, kx, ky, kw, t, eyes if ch == '1' else 0, look, 3 + i, blink, one if ch == '1' else 0)
    if lines:
        r, a, cl, b = lines
        if r is not None and a > .01: yy = y + (r - 1.5) * g * .98; note5(c, [(x - w * 1.02, yy), (x + w * .56, yy)], t, 7.0, YEL, a, w * .034, w * .022)
        if cl is not None and b > .01: xx = x + (cl - 1) * g; note5(c, [(xx, y - w * 1.06), (xx, y + w * .70)], t, 11.0, BLU, b, w * .030, w * .022)
def note5(c, P, t, f=8.0, col=YEL, a=1.0, amp=14.0, w=10.0, ink=True, k=1.0, taper=True):
    """A note one can see: a wave that runs along the line from P[0] to P[1]. f: how many waves; k: how much of it is already there."""
    (x0, y0), (x1, y1) = P; L_ = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L_, (y1 - y0) / L_; n = max(24, int(f * 14)); Q_ = []
    for i in range(int(n * clamp(k)) + 1): v = i / n; e = min(1, v * 6, (1 - v) * 6) if taper else 1; s = math.sin(2 * math.pi * f * v - t * 26) * amp * e; Q_.append((x0 + ux * L_ * v - uy * s, y0 + uy * L_ * v + ux * s))
    if len(Q_) < 2: return
    if ink: line(c, Q_, w * 1.9, INK, .8 * a)
    line(c, Q_, w * 3.4, col, .22 * a); line(c, Q_, w, col, a); line(c, Q_, w * .34, mix(col, (1, 1, 1), .7), a)
def handset5(c, x, y, s, rot=0.0, flip=1, col='2A2D4C'):
    """The receiver; x, y: the middle of the grip, s: its length. Upright: the ear on top, both cups to the right."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * flip, s); c.set_line_join(cairo.LINE_JOIN_ROUND); q = Q(col); ink = inkk()
    c.new_path(); c.move_to(-.07, -.40); c.curve_to(-.17, -.18, -.17, .18, -.07, .40); c.line_to(.07, .40); c.curve_to(-.01, .16, -.01, -.16, .07, -.40); c.close_path(); fill_stroke(c, q, .035, ink)
    for k in (-1, 1): c.save(); c.translate(.03, k * .41); c.rotate(k * -.20); rr(c, -.13, -.095, .24, .19, .08); fill_stroke(c, q, .035, ink); rr(c, .08, -.125, .085, .25, .04); fill_stroke(c, mix(q, (1, 1, 1), .14), .032, ink); c.restore()
    c.new_path(); c.move_to(-.105, -.26); c.curve_to(-.145, -.10, -.145, .10, -.105, .26); c.set_source_rgba(1, 1, 1, .30 * (.4 + .6 * AMB[0])); c.set_line_width(.022); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
def cord5(c, P, w=9, ribbon=None, t=0.0):
    """The armoured cord along the points P. ribbon: 0..1, where on it the red ribbon is tied."""
    line(c, P, w * 1.8, inkk()); line(c, P, w, Q('A8B2CC')); line(c, P, w * .34, mix(Q('A8B2CC'), (1, 1, 1), .5), .8); c.save(); c.new_path(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_source_rgba(*inkk(), .42); c.set_line_width(w); c.set_dash([w * .28, w * .55]); c.set_line_cap(cairo.LINE_CAP_BUTT); c.stroke(); c.restore()
    if ribbon is not None: i = int(clamp(ribbon) * (len(P) - 1)); bow5(c, P[i][0], P[i][1], w * 6.4, t, .35, max(.6, AMB[0]))
def bow5(c, x, y, s, t=0.0, wind=.5, lit=1.0): c.save(); c.translate(x, y); c.scale(s / 100, s / 100); bow(c, 0, 0, 100, t, wind, lit); c.restore()      # the red ribbon in any unit
def hang5(a, b, sag=.3, n=18): return [(lerp(a[0], b[0], i / n), lerp(a[1], b[1], i / n) + sag * math.sin(math.pi * i / n)) for i in range(n + 1)]
def phone5(c, x, y, s, t=0.0, hand='hook', have='29', press=None, lit=None, eyes=0.0, look=(0, 0), blink=0.0, detail=1.0, ring=0.0, ribbon=None, to=None, sticker=True):
    """The pay phone from the front; x, y: its middle, s: its height. hand: 'hook' the receiver hangs on it, 'off' somebody has it (to: the end of the cord in the same units), 'hang' it dangles."""
    c.save(); c.translate(x + ring * s * .012 * math.sin(t * 95), y); c.rotate(ring * .010 * math.sin(t * 83)); c.scale(s, s); ink = inkk(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rr(c, -.34, -.50, .68, 1.0, .07); fill_stroke(c, Q('3A4468'), .024, ink); rr(c, -.295, -.455, .59, .91, .05); g = cairo.LinearGradient(-.3, -.45, .3, .45); q = Q('B4C0DA'); g.add_color_stop_rgb(0, *mix(q, (1, 1, 1), .35)); g.add_color_stop_rgb(.55, *q); g.add_color_stop_rgb(1, *mix(q, ink, .20)); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(.015); c.stroke()
    rr(c, .03, -.415, .225, .095, .02); fill_stroke(c, Q('7D8AAC'), .011, ink); rr(c, .165, -.392, .055, .05, .012); fill_stroke(c, Q('55608A'), .008, ink); line(c, [(.192, -.385), (.192, -.350)], .010, ink); text(c, '25c', .092, -.350, .055, Q(PAPER))
    if sticker: rr(c, .03, -.300, .225, .060, .012); fillc(c, Q('E8354A')); text(c, '911 IS FREE', .1425, -.258, .036, Q(PAPER))
    pad5(c, .1425, -.045, .275, t, have, press, lit, eyes, look, blink, detail=0 if detail < 1.5 else 1)
    rr(c, .045, .225, .17, .13, .02); fill_stroke(c, Q('7D8AAC'), .013, ink); rr(c, .07, .25, .12, .075, .012); fill_stroke(c, mix(Q('55608A'), ink, .4), .009, ink); c.new_path(); c.arc(-.16, .37, .034, 0, 2 * math.pi); fill_stroke(c, Q('7D8AAC'), .011, ink); line(c, [(-.172, .37), (-.148, .37)], .010, ink)
    
    rr(c, -.222, -.335, .125, .055, .02); fill_stroke(c, mix(Q('55608A'), ink, .3), .012, ink); [line(c, [(-.232 + .145 * k, -.27), (-.232 + .145 * k, -.225)], .022, ink) for k in (0, 1)]
    root = (-.16, .205)
    if hand == 'hook': P = [root, (-.19, .30), (-.30, .28), (-.335, .16), (-.29, .06), (-.20, .10), (-.165, .06)]; cord5(c, bezl(P), .017, ribbon, t); handset5(c, -.16, -.115, .40, 0, 1)
    elif hand == 'hang': sw = .055 * math.sin(t * 2.3); cord5(c, bezl([root, (-.15, .33), (-.17 + sw * .4, .55), (-.16 + sw, .80)]), .017, ribbon, t); handset5(c, -.15 + sw, 1.0, .40, math.pi + sw * 1.4, 1)
    elif to: cord5(c, hang5(root, to, .22), .017, ribbon, t)
    c.restore()
def bezl(P, n=7):
    """A soft line through the points."""
    out = []
    for i in range(len(P) - 1):
        a, b, d, e = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for j in range(n): v = j / n; out.append(tuple(.5 * (2 * b[k] + (d[k] - a[k]) * v + (2 * a[k] - 5 * b[k] + 4 * d[k] - e[k]) * v * v + (3 * b[k] - a[k] - 3 * d[k] + e[k]) * v ** 3) for k in (0, 1)))
    return out + [P[-1]]

# ---------------- things people left here ----------------
def duck5(c, x, y, s, t=0.0, face=1, squeeze=0.0, tilt=0.0, look=0.0):
    """A rubber duck. x, y: under it; s: its height."""
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(face * s * (1 + .18 * squeeze), s * (1 - .22 * squeeze)); c.set_line_join(cairo.LINE_JOIN_ROUND); f = lambda col, k=1: fill_stroke(c, Q(col), .040 * k, ink)
    c.new_path(); c.move_to(-.56, -.42); c.curve_to(-.66, -.30, -.58, .0, -.18, .0); c.line_to(.16, .0); c.curve_to(.50, .0, .52, -.34, .34, -.42); c.curve_to(.10, -.50, -.22, -.30, -.40, -.36); c.curve_to(-.46, -.38, -.50, -.44, -.56, -.42); c.close_path(); f('FFCB2E'); c.new_path(); c.move_to(-.26, -.22); c.curve_to(-.10, -.34, .10, -.30, .14, -.20); c.curve_to(.06, -.08, -.18, -.08, -.26, -.22); c.close_path(); f('F0AE1E', .8)
    c.new_path(); c.arc(.14, -.68, .27, 0, 2 * math.pi); f('FFCB2E'); c.new_path(); c.move_to(.37, -.74); c.curve_to(.50, -.80, .62, -.72, .60, -.66); c.curve_to(.62, -.58, .48, -.54, .36, -.58); c.close_path(); f('FF7A2E', .85); line(c, [(.40, -.66), (.58, -.665)], .025, ink); oval(c, .22, -.74, .045, .062); fillc(c, INK); c.arc(.236, -.762, .018, 0, 2 * math.pi); fillc(c, (1, 1, 1)); oval(c, .02, -.84, .09, .045, -.5); fillc(c, (1, 1, 1), .45); c.restore()
def book5(c, x, y, s, t=0.0, open_=0.0, flat=True, rot=0.0):
    """The phone book. s: its width; flat: it lies there."""
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if flat: rr(c, -.5, -.21, 1.0, .20, .03); fill_stroke(c, Q('FFF1C9'), .024, ink); [line(c, [(-.46, -.175 + i * .030), (.49, -.175 + i * .030)], .006, Q('C9A65A'), .8) for i in range(5)]; rr(c, -.52, -.245, 1.04, .055, .02); fill_stroke(c, Q('FFC93A'), .022, ink); rr(c, -.52, -.030, 1.04, .040, .015); fill_stroke(c, Q('E0A020'), .020, ink); rr(c, -.525, -.24, .055, .245, .02); fill_stroke(c, Q('FFC93A'), .020, ink)
    else: rr(c, -.42, -.55, .84, 1.10, .03); fill_stroke(c, Q('FFC93A'), .026, ink); rr(c, .36, -.53, .07, 1.06, .02); fillc(c, Q('FFF1C9')); rr(c, -.34, -.40, .64, .26, .02); fill_stroke(c, Q('FFF6E0'), .014, ink); text(c, 'PHONE', -.02, -.275, .12, INK); text(c, 'BOOK', -.02, -.175, .12, INK); text(c, '1994', -.02, .42, .13, Q('8A5A10')); handset5(c, -.02, .12, .40, .8)
    c.restore()
def page5(c, x, y, w, h, seed=0, rot=0.0, names=True, head_=None):
    """A yellow page full of names and numbers."""
    R = random.Random(seed); c.save(); c.translate(x, y); c.rotate(rot); c.rectangle(-w / 2, -h / 2, w, h); fill_stroke(c, Q('FFE08A'), w * .012, inkk())
    N = ('ABBOTT', 'ADAMS', 'AIKEN', 'ALDER', 'AMOS', 'ANDES', 'ARCHER', 'ASH', 'AVERY', 'BAKER', 'BALL', 'BANKS', 'BARLOW', 'BASS', 'BELL', 'BENNET', 'BIRD', 'BLAKE', 'BOND', 'BOOTH')
    if names:
        cw = w / 2.15; n = int(h / (w * .052)) - 3; text(c, head_ or 'A', -w * .44, -h / 2 + w * .075, w * .066, Q(INK), align='l')
        for k in (0, 1):
            for i in range(n): xx = -w * .45 + k * w * .47; yy = -h / 2 + w * (.125 + .052 * i); text(c, N[(i + k * 7 + seed * 3) % len(N)] + ' ' + R.choice('ABCDEFGHJKLM'), xx, yy, w * .029, Q('4A3A1A'), align='l'); line(c, [(xx + w * .20, yy - w * .006), (xx + w * .29, yy - w * .006)], w * .003, Q('9A7A2A')); text(c, f'555 01{R.randint(10, 99)}', xx + w * .425, yy, w * .029, Q('4A3A1A'), align='r')
    c.restore()
def peach5(c, x, y, s, open_=0.0):
    """A can of peaches, s: its height. open_: the lid is off."""
    ink = inkk(); w = s * .74; c.save(); c.translate(x, y); rr(c, -w / 2, -s, w, s, s * .06); fill_stroke(c, Q('C6D0E4'), s * .05, ink); c.rectangle(-w / 2 + s * .02, -s * .84, w - s * .04, s * .68); fillc(c, Q('FF9A4E')); c.rectangle(-w / 2 + s * .02, -s * .84, w - s * .04, s * .11); fillc(c, Q('FFF1D6')); c.new_path(); c.arc(0, -s * .42, s * .19, 0, 2 * math.pi); fill_stroke(c, Q('FFC05E'), s * .030, ink); c.new_path(); c.arc(-s * .05, -s * .45, s * .10, 2.2, 4.2); c.set_source_rgb(*Q('FF7A4E')); c.set_line_width(s * .04); c.stroke(); poly(c, [(0, -s * .60), (s * .13, -s * .72), (s * .16, -s * .58)]); fill_stroke(c, Q('5CC46A'), s * .022, ink); text(c, 'PEACHES', 0, -s * .20 + s * .03, s * .125, Q(PAPER), stroke=s * .020)
    oval(c, 0, -s, w / 2, s * .075); fill_stroke(c, Q('E4EAF6') if open_ < .5 else Q('FFB04E'), s * .040, ink); c.restore()
def lid5(c, x, y, r, rot=0.0, flash=0.0, tilt=1.0):
    """The lid of the can: a round mirror."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(1, tilt); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); g = cairo.LinearGradient(-r, -r, r, r); q = Q('DCE4F2'); [g.add_color_stop_rgb(p, *mix(q, (1, 1, 1) if k > 0 else inkk(), abs(k))) for p, k in ((0, .7), (.35, 0), (.5, .9), (.62, -.15), (1, .4))]; c.set_source(g); c.fill_preserve(); c.set_source_rgb(*inkk()); c.set_line_width(r * .10); c.stroke(); [(c.new_path(), c.arc(0, 0, r * q_, 0, 2 * math.pi), c.set_source_rgba(*inkk(), .25), c.set_line_width(r * .03), c.stroke()) for q_ in (.78, .6)]; c.restore()
    if flash > .01: starflash(c, x, y, r * 6 * flash, flash)
def starflash(c, x, y, s, a=1.0, col=(1, 1, .92), rot=0.0):
    glow(c, x, y, s * .9, col, .8 * a); c.save(); c.translate(x, y); c.rotate(rot); c.new_path()
    for i in range(8): q = i * math.pi / 4; r = s * (1 if i % 2 == 0 else .16); r *= 1 if i % 4 == 0 else .72; c.line_to(math.cos(q) * r, math.sin(q) * r)
    c.close_path(); fillc(c, col, a); c.restore()
def water5(c, x, y, s, full=1.0, note=True, rot=0.0, lab='WATER'):
    """A bottle of water, s: its height."""
    ink = inkk(); w = s * .34; c.save(); c.translate(x, y); c.rotate(rot); body = lambda: (c.new_path(), c.move_to(-w / 2, -s * .03), c.curve_to(-w / 2, 0, w / 2, 0, w / 2, -s * .03), c.line_to(w / 2, -s * .62), c.curve_to(w / 2, -s * .74, w * .20, -s * .78, w * .18, -s * .86), c.line_to(-w * .18, -s * .86), c.curve_to(-w * .20, -s * .78, -w / 2, -s * .74, -w / 2, -s * .62), c.close_path())
    body(); fillc(c, mix(Q('DFF3FF'), (1, 1, 1), .3), .55); c.save(); body(); c.clip(); c.rectangle(-w, -s * (.02 + .72 * full), w * 2, s); fillc(c, Q('6CC4F4'), .85); c.restore(); rr(c, -w / 2, -s * .52, w, s * .22, s * .01); fillc(c, Q(BELL)); text(c, lab, 0, -s * .375, w * .25, Q(PAPER)); body(); c.set_source_rgb(*ink); c.set_line_width(s * .035); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); rr(c, -w * .24, -s * .985, w * .48, s * .13, s * .02); fill_stroke(c, Q('F4F7FF'), s * .030, ink); line(c, [(-w * .32, -s * .20), (-w * .32, -s * .60)], s * .022, (1, 1, 1), .7); c.restore()
def note_(c, x, y, w, words, rot=0.0, col='FFF6D8', size=.13, tape=True, font='Schoolbell', ink_=None):
    """A handwritten note: words = lines."""
    h = w * (.20 + .165 * len(words)) * (size / .13); c.save(); c.translate(x, y); c.rotate(rot); c.rectangle(-w / 2 + w * .02, -h / 2 + w * .03, w, h); fillc(c, (0, 0, 0), .22); c.rectangle(-w / 2, -h / 2, w, h); fill_stroke(c, Q(col), w * .016, inkk()); [text(c, q, 0, -h / 2 + w * size * (1.15 + 1.16 * i), w * size, Q(ink_ or '2B3A8C'), font, stroke=w * .003, stroke_col=Q(ink_ or '2B3A8C')) for i, q in enumerate(words)]
    if tape: c.save(); c.translate(0, -h / 2); c.rotate(.06); c.rectangle(-w * .13, -w * .035, w * .26, w * .07); fillc(c, Q('E6EEF8'), .8); c.restore()
    c.restore()

# ---------------- the booth ----------------
def crack5(c, x, y, r, seed=0, col=(1, 1, 1), a=.75, hole=True):
    """A star in the glass."""
    R = random.Random(seed); n = 9; A_ = [2 * math.pi * i / n + R.uniform(-.25, .25) for i in range(n)]; E = [r * R.uniform(.45, 1.0) for _ in A_]
    for q, e in zip(A_, E): line(c, [(x, y), (x + math.cos(q) * e * .5 + R.uniform(-.05, .05) * r, y + math.sin(q) * e * .5), (x + math.cos(q) * e, y + math.sin(q) * e)], r * .035, col, a)
    for k in (.28, .52): line(c, [(x + math.cos(q) * min(e, r * k * R.uniform(.9, 1.15)), y + math.sin(q) * min(e, r * k)) for q, e in zip(A_ + A_[:1], E + E[:1])], r * .022, col, a * .7)
    if hole: c.new_path(); c.arc(x, y, r * .085, 0, 2 * math.pi); fillc(c, inkk())
def booth5(c, x, y, s, t=0.0, lamp=0.0, who=None, hand='hook', ring=0.0, front=None, things='bd', to=None, ribbon=None, shadow=None, eyes=0.0, tilt=0.0, spill=1.0, flick=0.0, extra=None, door=1.0, sign=None, face=-1):
    """The booth, seen from the side where the door is open. x, y: the ground under its middle; s: its height. Everything inside is drawn in units of its height, the ground at y = 0; he stands at x = .03.
    lamp: 0 dark, 1 the bulb is on; who(c), front(c): somebody inside and in front; things: b phone book, d duck, w water, p peaches; shadow: (dx, dy, how dark), in units of its height; to: where the cord ends when somebody has the receiver."""
    lamp = lamp * (1 - flick * (.5 + .5 * math.sin(t * 57)) * (.5 + .5 * math.sin(t * 23))); ink = inkk(); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); al, ad = Q(STEEL), Q(STEEL_D); warm = rgb('FFD98A'); w2 = .245; PX = -.150
    if shadow: dx, dy, a = shadow; poly(c, [(-.31, .0), (-.29 + dx, dy), (.29 + dx, dy), (.31, .0)]); fillc(c, mix(rgb('3A1E3A'), AMB[1], .4), a)
    else: oval(c, .0, .005, .44, .045); fillc(c, (.01, .01, .05), .38)
    if lamp > .01 and spill: c.save(); c.translate(0, .02); c.scale(1, .24); glow(c, 0, 0, 1.55, warm, .75 * lamp * spill); c.restore(); glow(c, 0, -.55, 1.25, warm, .38 * lamp * spill)
    rr(c, -.33, -.035, .66, .055, .012); fill_stroke(c, Q('A9A6B0'), .012, ink)
    # inside: the back wall
    c.save(); c.rectangle(-w2, -.87, 2 * w2, .84); c.clip(); c.rectangle(-.3, -.26, .6, .24); fillc(c, mix(Q(BELL_D), ink, .18)); c.rectangle(-.3, -.87, .6, .61); fillc(c, mix(Q('8FC4EA'), al, .3), .20 if lamp < .5 else .10)
    if lamp > .01: g = cairo.RadialGradient(0, -.80, .02, 0, -.62, .66); g.add_color_stop_rgba(0, 1, .95, .76, .90 * lamp); g.add_color_stop_rgba(.5, 1, .84, .52, .60 * lamp); g.add_color_stop_rgba(1, 1, .70, .36, .34 * lamp); c.set_source(g); c.paint()
    for k, a in ((-.33, .10), (-.12, .16), (.16, .08)): poly(c, [(k, -.26), (k + .09, -.26), (k + .30, -.87), (k + .21, -.87)]); fillc(c, (1, 1, 1), a * (.45 + .55 * AMB[0]))
    line(c, [(0, -.87), (0, -.03)], .030, ink); line(c, [(0, -.87), (0, -.03)], .017, ad); line(c, [(-.3, -.26), (.3, -.26)], .034, ink); line(c, [(-.3, -.26), (.3, -.26)], .020, ad); line(c, [(-.3, -.565), (.3, -.565)], .024, ink); line(c, [(-.3, -.565), (.3, -.565)], .012, ad); crack5(c, .115, -.72, .085, 4); crack5(c, -.185, -.33, .05, 7, hole=False); c.restore()
    # the lamp
    line(c, [(0, -.875), (0, -.845)], .016, ink); c.new_path(); c.arc(0, -.838, .052, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, ad, .012, ink); c.new_path(); c.arc(0, -.828, .024, 0, 2 * math.pi); fill_stroke(c, mix(Q('8C94AC'), rgb('FFF6D0'), lamp), .009, ink)
    if lamp > .01: glow(c, 0, -.82, .30, (1, .95, .75), .95 * lamp)
    # phone, shelf and what lies on it
    kk = AMB[0]; AMB[0] = max(kk, .92 * lamp); phone5(c, PX, -.625, .215, t, 'off' if hand in ('off', 'none') else hand, detail=1, ring=ring, ribbon=ribbon, to=((to[0] - PX) / .215, (to[1] + .625) / .215) if to else None, eyes=eyes); rr(c, -w2, -.470, .185, .020, .006); fill_stroke(c, al, .010, ink)
    if 'b' in things: book5(c, -.168, -.470, .115, t)
    if 'd' in things: duck5(c, -.085, -.470, .052, t, face)
    if 'w' in things: water5(c, -.088, -.470, .12)
    if 'p' in things: peach5(c, -.088, -.470, .065)
    if extra: extra(c)
    if who: who(c)
    AMB[0] = kk
    # frame and folded door
    if door > .5:
        c.save(); c.translate(.155, 0)
        for i, (dx, w) in enumerate(((0, .036), (.036, .034))):
            rr(c, dx, -.86, w, .825, .008); c.set_source_rgba(*mix(al, (1, 1, 1), .1), .16 + .10 * i); c.fill(); rr(c, dx + .003, -.265, w - .006, .225, .006); fillc(c, Q(BELL) if i else Q(BELL_D)); rr(c, dx, -.86, w, .825, .008); c.set_source_rgb(*ink); c.set_line_width(.024); c.stroke_preserve(); c.set_source_rgb(*(al if i else ad)); c.set_line_width(.011); c.stroke(); line(c, [(dx, -.265), (dx + w, -.265)], .020, ink); line(c, [(dx, -.265), (dx + w, -.265)], .009, al)
        rr(c, .029, -.50, .013, .075, .006); fill_stroke(c, Q('F4F7FF'), .008, ink); c.restore()
    for k in (-1, 1): rr(c, k * (w2 + .004) - .020, -.885, .040, .865, .008); fill_stroke(c, al, .013, ink); line(c, [(k * (w2 + .004) + .008, -.86), (k * (w2 + .004) + .008, -.05)], .006, mix(al, ink, .28))
    sg = lamp if sign is None else sign; rr(c, -.290, -1.0, .580, .135, .022); g = cairo.LinearGradient(0, -1.0, 0, -.865); a_, b_ = mix(Q(BELL), rgb('F2F8FF'), .92 * sg), mix(Q(BELL_D), rgb('CFE4FF'), .90 * sg); g.add_color_stop_rgb(0, *a_); g.add_color_stop_rgb(1, *b_); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(.016); c.stroke(); text(c, 'PHONE', .038, -.896, .104, mix(Q('F4F8FF'), rgb('1F57A8'), sg), track=.008); handset5(c, -.198, -.932, .088, -.75, 1, 'F4F8FF' if sg < .5 else '1F57A8'); rr(c, -.268, -1.018, .536, .022, .008); fill_stroke(c, al, .010, ink)
    if front: front(c)
    c.restore()
def wire5(c, x, y, s, t=0.0, y1=None):
    """The one wire: out of the back of the booth and straight down into the sand."""
    P = bezl([(x + .262 * s, y - .30 * s), (x + .33 * s, y - .28 * s), (x + .375 * s, y - .16 * s), (x + .38 * s, y + .03 * s)]); line(c, P, .030 * s, inkk()); line(c, P, .016 * s, Q('39406A')); oval(c, x + .38 * s, y + .035 * s, .055 * s, .014 * s); fillc(c, Q('5A4A50'), .8)
def boothtop5(c, x, y, s, rot=0.0, lamp=0.0):
    """The booth from straight above: a square roof with the four signs. s: its side."""
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(rot); (glow(c, 0, 0, s * 2.6, rgb('FFD98A'), .7 * lamp) if lamp > .01 else None); rr(c, -s * .56, -s * .56, s * 1.12, s * 1.12, s * .05); fill_stroke(c, Q('A9A6B0'), s * .03, ink); rr(c, -s * .5, -s * .5, s, s, s * .06); fill_stroke(c, mix(Q(BELL), rgb('F2F8FF'), .8 * lamp), s * .045, ink); rr(c, -s * .38, -s * .38, s * .76, s * .76, s * .04); fill_stroke(c, Q(STEEL), s * .03, ink); [line(c, [(-s * .30, q * s), (s * .30, q * s)], s * .022, Q(STEEL_D)) for q in (-.22, -.11, 0, .11, .22)]; c.restore()

# ---------------- him ----------------
def lit5(k=None): return max(.60, AMB[0]) if k is None else k
def him5(c, x, y, s, t=0.0, facing=1, hands=None, phone=None, ribbon=1.0, **k):
    """The hero, whole. phone: 'l' or 'r', the receiver at that side of his head. Works in pixels and in the units of the booth (s under 10)."""
    if s < 10:
        q = s / 1000; c.save(); c.translate(x, y); c.scale(q, q); r = him5(c, 0, 0, 1000, t, facing, hands, phone, ribbon, **k); c.restore(); return dict(head=(x + r['head'][0] * q, y + r['head'][1] * q), shoulder=(x + r['shoulder'][0] * q, y + r['shoulder'][1] * q), hip=(x + r['hip'][0] * q, y + r['hip'][1] * q), r=r['r'] * q)
    if phone: d = -1 if phone == 'l' else 1; h = (d * .150, -.150); hands = (h, (hands or ((0, 0), (.15, .19)))[1]) if d < 0 else ((hands or ((-.15, .19), 0))[0], h)
    r = heropack(c, x, y, s, t, ribbon, facing, lit5(), hands=hands or ((-.15, .19), (.15, .19)), **k)
    if phone: hx, hy = r['shoulder'][0] + h[0] * s, r['shoulder'][1] + h[1] * s; handset5(c, hx - d * s * .008, hy - s * .035, s * .25, d * -.18, -d); c.new_path(); c.arc(hx, hy - s * .02, s * .042, 0, 2 * math.pi); fill_stroke(c, EMBER, s * .021)
    return r
def talker5(c, x, y, r, t=0.0, side=-1, other=None, far=0.0, bends=(1, -1), shiver=0.0, stuffed=0.0, cord=None, ribbon=None, rot=0.0, **face):
    """Him from the waist up with the receiver at his ear. side: -1 on our left; far: 0 at the ear, 1 held away from him; other: his other hand, from the head in units of r; cord: a point the cord runs to."""
    face.setdefault('look', (side * .3, 0)); hx, hy = lerp(side * 1.20, side * 2.05, far), lerp(.26, .42, far); hands = [None, None]; i = 0 if side < 0 else 1; hands[1 - i] = other or (-side * 1.05, 3.1); bust(c, x, y, r, t, hands=tuple(hands), bends=bends, shiver=shiver, **face)
    if stuffed > .01: stuff5(c, x, y, r, stuffed)
    X, Y = x + hx * r, y + hy * r
    if cord: cord5(c, hang5((X - side * r * .10, Y + r * .72), cord, r * .5), r * .085, ribbon, t)
    handset5(c, X, Y, r * 1.62, side * (-.16 + .5 * far) + rot, -side); a = (x + side * r * .82, y + r * 1.75); sleeve(c, a, (X + side * r * .06, Y + r * .10), r, side)
def stuff5(c, x, y, r, k=1.0, lw=None):
    """The phone book in his jacket: A to K on the left, L to Z on the right."""
    for s in (-1, 1):
        for i in range(int(5 * k + .5)): c.save(); c.translate(x + s * r * (.36 + .16 * (i % 3)), y + r * (1.36 + .30 * i)); c.rotate(s * (.35 + .22 * math.sin(i * 2.1))); poly(c, [(-r * .20, 0), (r * .22, -r * .05), (r * .30, r * .26), (-r * .14, r * .34)]); fill_stroke(c, rgb('FFE08A'), r * .05); [line(c, [(-r * .10, r * q), (r * .18, r * (q - .02))], r * .022, rgb('9A7A2A')) for q in (.07, .14, .21)]; c.restore()

# ---------------- scorpion ----------------
def scorp5(c, x, y, s, t=0.0, face=1, glow_=0.0, pen=False, walk=0.0, blink=0.0, look=(0, 0), claws=0.0, rot=0.0):
    """The tenant of the 1, from the side. s: his length; glow_: 1 in the light of the moon; pen: what he has kept."""
    ink = inkk(); body = mix(Q('C98A4A'), rgb('4CF2D6'), glow_); dk = mix(Q('8A5634'), rgb('1FA8A8'), glow_); c.save(); c.translate(x, y); c.rotate(rot); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); (glow(c, 0, -.16, .95, rgb('38F0D0'), .62 * glow_) if glow_ > .01 else None); w = .030
    for i in range(4): p = walk * 9 + i * 1.7; bx = -.16 + .095 * i; fx = bx + .05 * math.cos(p) + (.05 if i > 1 else -.05); line(c, [(bx, -.12), (bx + (.05 if i > 1 else -.05), -.21), (fx + (.05 if i > 1 else -.06), -.02 * max(0, math.sin(p)))], .050, ink); line(c, [(bx, -.12), (bx + (.05 if i > 1 else -.05), -.21), (fx + (.05 if i > 1 else -.06), -.02 * max(0, math.sin(p)))], .026, dk)
    T_ = [(-.26, -.17), (-.40, -.24), (-.49, -.38), (-.46, -.54), (-.34, -.63)]; q = .02 * math.sin(t * 3)
    for i, (a, b) in enumerate(T_): c.new_path(); c.arc(a + q * i, b, .072 - .006 * i, 0, 2 * math.pi); fill_stroke(c, body if i % 2 == 0 else mix(body, dk, .3), w, ink)
    a, b = -.22 + q * 5, -.64; c.new_path(); c.arc(a, b, .062, 0, 2 * math.pi); fill_stroke(c, body, w, ink); c.new_path(); c.move_to(a + .03, b - .05); c.curve_to(a + .12, b - .05, a + .14, b + .03, a + .10, b + .08); c.curve_to(a + .09, b + .03, a + .06, b + .02, a + .02, b + .03); c.close_path(); fill_stroke(c, dk, w * .8, ink)
    c.new_path(); c.move_to(-.32, -.15); c.curve_to(-.30, -.31, .12, -.33, .24, -.24); c.curve_to(.33, -.18, .30, -.07, .20, -.06); c.curve_to(.02, -.03, -.30, -.04, -.32, -.15); c.close_path(); fill_stroke(c, body, w, ink); [line(c, [(q_, -.285 + .02 * abs(i - 1)), (q_ - .01, -.075)], .014, ink, .45) for i, q_ in enumerate((-.16, -.03, .09))]
    for k, dy in ((0, .04), (1, 0)):
        e = (.40 + .03 * k, -.24 - dy - .04 * claws); h = (.52, -.34 - .05 * k - .06 * claws + .012 * math.sin(t * 5 + k)); line(c, [(.21, -.16), e, h], .062, ink); line(c, [(.21, -.16), e, h], .034, dk); c.save(); c.translate(*h); c.rotate(-.7 - .2 * k)
        if pen and k == 1: c.save(); c.rotate(.9); rr(c, -.30, -.025, .60, .050, .02); fill_stroke(c, Q(BELL), .018, ink); poly(c, [(.30, -.022), (.38, 0), (.30, .022)]); fill_stroke(c, Q(PAPER), .014, ink); rr(c, -.32, -.028, .10, .056, .02); fill_stroke(c, Q(PAPER), .014, ink); c.restore()
        o = .42 + .16 * math.sin(t * 4 + k * 2) * (.4 + claws); c.new_path(); c.move_to(.045, 0); c.curve_to(.02, -.06, .03, -.115, .10, -.125); c.curve_to(.17, -.13, .235, -.09, .250, -.045 - .06 * o); c.line_to(.120, .004); c.line_to(.235, .055 + .05 * o); c.curve_to(.20, .105, .13, .125, .085, .110); c.curve_to(.02, .09, .02, .045, .045, 0); c.close_path(); fill_stroke(c, body, .026, ink); c.restore()
    for k in (0, 1):
        ex = .145 + .105 * k; line(c, [(ex, -.25), (ex, -.31)], .034, ink)
        if blink > .5: line(c, [(ex - .04, -.34), (ex + .04, -.34)], .022, ink); continue
        c.new_path(); c.arc(ex, -.34, .052, 0, 2 * math.pi); fill_stroke(c, (1, 1, .97), .020, ink); c.new_path(); c.arc(ex + .017 * look[0] + .008, -.34 + .017 * look[1], .024, 0, 2 * math.pi); fillc(c, INK)
    c.new_path(); c.arc(.225, -.165, .040, .3, 2.4); c.set_source_rgb(*ink); c.set_line_width(.018); c.stroke(); c.restore()

# ---------------- coyotes ----------------
C5 = ({'coat': 'coy', 'big': 1.34, 'seed': 1}, {'coat': 'coy2', 'big': 1.22, 'seed': 5}, {'coat': 'coy3', 'big': 1.55, 'seed': 9})      # the father, the mother, and the small one with the ears
SZ5 = (1.0, .93, .66)
def cl5(k=None): return clamp((AMB[0] - .30) / .62) if k is None else k
def coysit5(c, x, y, s, i=0, t=0.0, howl=0.0, face=1, tilt=0.0, eyes=0.0, lit=None, **k): q = C5[i]; WO.wolf_sit(c, x, y, s * SZ5[i], t, howl, face, q['coat'], cl5(lit), eyes, big=q['big'], seed=q['seed'], tilt=tilt, **k)
def coyfront5(c, x, y, s, i=0, t=0.0, lit=None, **k): q = C5[i]; WO.wolf_front(c, x, y, s * SZ5[i], t, q['coat'], cl5(lit), seed=q['seed'], big=q['big'], **k)
def coytrot5(c, x, y, s, i=0, ph=0.0, face=1, lit=None, **k): q = C5[i]; WO.wolf_trot(c, x, y, s * SZ5[i], ph, face, q['coat'], cl5(lit), big=q['big'], **k)
def coyface5(c, x, y, r, i=0, lit=None, **k): q = C5[i]; WO.wolf_face(c, x, y, r, coat=q['coat'], lit=cl5(lit), big=q['big'], **k)
def eyes5(c, x, y, s, t=0.0, seed=0, a=1.0):
    """Two eyes in the dark."""
    b = math.sin(t * .9 + seed * 2.3) > .97; [((glow(c, x + k * s, y, s * 1.5, WO.AMBER, .6 * a), oval(c, x + k * s, y, s * .30, s * .36), fillc(c, 'FFE993', a), oval(c, x + k * s, y, s * .10, s * .24), fillc(c, INK, a)) if not b else None) for k in (-1, 1)]

# ---------------- car, plane, helicopter ----------------
CARY = 'F6C22E'
def car5(c, x, y, s, t=0.0, hood=0.0, door=0.0, lights=0.0, who=None, roll=0.0, dust=0.0, face=1, note=False, trunk=0.0, smoke_=0.0, shadow=True):
    """His old yellow car from the side, facing right. x, y: the ground under its middle; s: its length. hood: 1 is all the way up."""
    ink = inkk(); c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); w = .013; bob = .003 * math.sin(roll * 3)
    if shadow: oval(c, 0, .0, .54, .035); fillc(c, (.05, .03, .08), .36)
    if lights > .01: g = cairo.LinearGradient(.49, 0, 1.5, 0); g.add_color_stop_rgba(0, 1, .94, .66, .55 * lights); g.add_color_stop_rgba(1, 1, .9, .6, 0); poly(c, [(.49, -.165), (1.5, -.36), (1.5, .04), (.49, -.12)]); c.set_source(g); c.fill()
    if smoke_ > .01: smoke(c, .33, -.24, .10, t, .6 * smoke_, .3, (.92, .92, .95), 7)
    c.translate(0, bob)
    if hood > .02: c.save(); c.translate(.205, -.238); c.rotate(-1.12 * hood); c.new_path(); c.move_to(0, -.012); c.curve_to(.10, -.022, .20, -.015, .265, .012); c.line_to(.265, .034); c.line_to(0, .020); c.close_path(); fill_stroke(c, Q(CARY), w, ink); c.restore(); line(c, [(.30, -.215), (.262, -.36)], .009, ink); rr(c, .235, -.235, .20, .05, .01); fillc(c, mix(Q('3A3F5A'), ink, .3)); [(rr(c, .25 + .055 * i, -.262, .040, .045, .008), fill_stroke(c, Q('8E98B8' if i % 2 else 'B7583E'), .008, ink)) for i in range(3)]
    c.new_path(); c.move_to(-.48, -.085); c.curve_to(-.50, -.16, -.485, -.215, -.45, -.230); c.curve_to(-.40, -.244, -.36, -.243, -.33, -.246); c.curve_to(-.29, -.33, -.24, -.385, -.17, -.392); c.line_to(.03, -.392); c.curve_to(.10, -.388, .155, -.31, .20, -.246)
    if hood > .02: c.line_to(.225, -.205); c.line_to(.455, -.190)
    else: c.curve_to(.30, -.240, .42, -.228, .462, -.200)
    c.curve_to(.495, -.18, .497, -.12, .485, -.085); c.close_path(); fill_stroke(c, Q(CARY), w, ink); c.save(); c.rectangle(-.6, -.135, 1.2, .06); c.clip(); c.new_path(); c.rectangle(-.482, -.135, .966, .052); fillc(c, mix(Q(CARY), ink, .24)); c.restore(); line(c, [(-.478, -.135), (.487, -.135)], .008, ink, .5)
    gl = mix(Q('BFE6F6'), ink, .10)
    for P in (((-.285, -.250), (-.225, -.352), (-.095, -.358), (-.095, -.250)), ((-.065, -.250), (-.065, -.358), (.025, -.358), (.128, -.250))): poly(c, P); fill_stroke(c, gl, w, ink)
    if who: c.save(); poly(c, [(-.065, -.250), (-.065, -.358), (.025, -.358), (.128, -.250)]); c.clip(); who(c); c.restore()
    line(c, [(-.080, -.245), (-.080, -.105)], .009, ink); line(c, [(.155, -.235), (.150, -.105)], .009, ink); rr(c, -.050, -.222, .055, .016, .008); fillc(c, ink); rr(c, .452, -.190, .038, .050, .015); fill_stroke(c, mix(Q('C8D0E4'), rgb('FFF3B8'), lights), .010, ink); rr(c, -.488, -.205, .028, .055, .012); fill_stroke(c, Q('E8354A'), .009, ink); rr(c, .445, -.108, .058, .026, .010); fill_stroke(c, Q(STEEL), .010, ink); rr(c, -.503, -.108, .058, .026, .010); fill_stroke(c, Q(STEEL), .010, ink)
    c.new_path(); c.move_to(-.40, -.20); c.curve_to(-.30, -.17, -.28, -.18, -.20, -.16); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(.012); c.stroke()
    if note: c.save(); c.translate(.115, -.300); c.rotate(.72); rr(c, -.034, -.030, .068, .060, .004); fill_stroke(c, Q('FFF6D8'), .007, ink); [line(c, [(-.022, q), (.022, q)], .005, Q('2B3A8C')) for q in (-.012, .002, .016)]; c.restore()
    for wx in (-.305, .305): c.save(); c.translate(wx, -.078 - bob); c.new_path(); c.arc(0, 0, .098, math.pi, 2 * math.pi); fillc(c, ink); c.new_path(); c.arc(0, 0, .078, 0, 2 * math.pi); fill_stroke(c, Q('2E3150'), .010, ink); c.rotate(roll); c.new_path(); c.arc(0, 0, .040, 0, 2 * math.pi); fill_stroke(c, Q('D7DEEE'), .009, ink); [line(c, [(0, 0), (.030 * math.cos(a), .030 * math.sin(a))], .007, ink, .6) for a in (0, 2.1, 4.2)]; c.restore()
    c.restore()
def cartop5(c, x, y, s, rot=0.0, hood=1.0, a=1.0):
    """His car from the plane."""
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); oval(c, .05, .06, .52, .27); fillc(c, (.10, .05, .08), .32); rr(c, -.5, -.21, 1.0, .42, .13); fill_stroke(c, Q(CARY), .030, ink); rr(c, -.20, -.17, .38, .34, .06); fill_stroke(c, mix(Q(CARY), (1, 1, 1), .25), .020, ink); rr(c, .16, -.16, .09, .32, .03); fill_stroke(c, Q('BFE6F6'), .020, ink); rr(c, -.29, -.15, .08, .30, .03); fill_stroke(c, Q('BFE6F6'), .020, ink); (None if hood < .5 else (rr(c, .27, -.17, .19, .34, .04), fill_stroke(c, mix(Q('3A3F5A'), ink, .2), .020, ink), rr(c, .20, -.18, .06, .36, .02), fill_stroke(c, mix(Q(CARY), (1, 1, 1), .4), .016, ink))); c.restore()
def plane5(c, x, y, s, t=0.0, face=1, tilt=0.0, a=1.0):
    """A small search plane with the wing on top. s: its length."""
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = max(.020, 2.0 / s); f = lambda col, k=1: fill_stroke(c, Q(col), lw * k, ink)
    [(line(c, [(q, .06), (q + .01, .15)], .018, ink), c.new_path(), c.arc(q + .01, .165, .032, 0, 2 * math.pi), fillc(c, ink)) for q in (.02, .30)]; c.new_path(); c.move_to(-.50, -.05); c.curve_to(-.30, -.07, -.10, -.11, .02, -.13); c.curve_to(.14, -.15, .22, -.12, .28, -.05); c.curve_to(.40, -.04, .46, -.01, .46, .03); c.curve_to(.44, .08, .30, .09, .10, .085); c.curve_to(-.14, .07, -.36, .01, -.50, -.01); c.close_path(); f('FFFFFF'); c.save(); c.rectangle(-.5, -.005, 1, .030); c.clip(); c.rectangle(-.36, -.02, .80, .06); fillc(c, Q('F0503C')); c.restore(); c.new_path(); c.move_to(.05, -.05); c.line_to(.07, -.115); c.curve_to(.15, -.125, .20, -.10, .25, -.045); c.close_path(); f('8FD0F0', .8); c.new_path(); c.move_to(-.50, -.04); c.line_to(-.56, -.20); c.line_to(-.46, -.20); c.line_to(-.36, -.05); c.close_path(); f('F0503C'); rr(c, -.57, -.055, .15, .022, .01); f('FFFFFF', .8); rr(c, -.08, -.165, .32, .034, .016); f('F0503C'); line(c, [(.10, -.14), (.14, .03)], .012, ink); w = .15 * abs(math.cos(t * 31)) + .02; line(c, [(.475, .02 - w), (.475, .02 + w)], .016, ink, .7); c.new_path(); c.arc(.465, .02, .022, 0, 2 * math.pi); fillc(c, ink); c.restore()
def heli5(c, x, y, s, t=0.0, face=1, tilt=0.0, light=0.0, who=None, down=0.0):
    """The rescue helicopter: white and orange. s: its length."""
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .013; f = lambda col, k=1: fill_stroke(c, Q(col), lw * k, ink)
    if light > .01: g = cairo.LinearGradient(.2, .12, .4, 1.4); g.add_color_stop_rgba(0, 1, .97, .8, .7 * light); g.add_color_stop_rgba(1, 1, .95, .7, 0); poly(c, [(.18, .14), (.22, .14), (.72, 1.4), (.0, 1.4)]); c.set_source(g); c.fill()
    [line(c, [(q, .11), (q + .02 * k, .185)], .016, ink) for q, k in ((-.06, -1), (.20, 1))]; line(c, bez([(-.20, .19), ((-.10, .19), (.2, .19), (.32, .19)), ((.36, .19), (.38, .175), (.385, .155))]), .018, ink)
    c.new_path(); c.move_to(-.10, -.045); c.curve_to(-.30, -.055, -.48, -.060, -.56, -.058); c.line_to(-.585, -.17); c.line_to(-.535, -.17); c.line_to(-.49, -.085); c.curve_to(-.36, -.105, -.22, -.125, -.08, -.135); c.close_path(); f('FF7A33'); c.new_path(); c.move_to(-.14, .06); c.curve_to(-.17, -.10, -.06, -.155, .06, -.155); c.curve_to(.22, -.155, .335, -.06, .345, .035); c.curve_to(.35, .10, .28, .125, .12, .125); c.curve_to(-.02, .125, -.12, .12, -.14, .06); c.close_path(); f('FFFFFF')
    c.save(); c.new_path(); c.move_to(-.14, .06); c.curve_to(-.17, -.10, -.06, -.155, .06, -.155); c.curve_to(.22, -.155, .335, -.06, .345, .035); c.curve_to(.35, .10, .28, .125, .12, .125); c.curve_to(-.02, .125, -.12, .12, -.14, .06); c.close_path(); c.clip(); c.rectangle(-.2, .045, .6, .040); fillc(c, Q('FF7A33')); c.save(); c.translate(.02, 0); c.scale(face, 1); text(c, 'RESCUE', 0, .078, .036, Q(PAPER)); c.restore(); c.restore()
    c.new_path(); c.move_to(.155, -.128); c.curve_to(.25, -.105, .31, -.04, .322, .030); c.line_to(.165, .030); c.close_path(); f('9ED8F2'); rr(c, -.005, -.115, .125, .135, .02); f('9ED8F2')
    if who: c.save(); rr(c, -.005, -.115, .125, .135, .02); c.clip(); who(c); c.restore(); rr(c, -.005, -.115, .125, .135, .02); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    rr(c, -.03, -.20, .13, .05, .015); f('C8D0E4'); line(c, [(.035, -.20), (.035, -.235)], .022, ink); w = .56 * abs(math.cos(t * 27)) + .06; line(c, [(.035 - .62, -.240), (.035 + .62, -.240)], .010, ink, .28); line(c, [(.035 - w, -.240), (.035 + w, -.240)], .016, ink, .9); a = t * 25; [line(c, [(-.56, -.115), (-.56 + .085 * math.cos(a + q), -.115 + .085 * math.sin(a + q))], .013, ink, .85) for q in (0, math.pi)]; c.restore()

# ---------------- people ----------------
def linda5(c, x, y, r, t=0.0, look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, mood='tired', hands=None, job='old', headset=True, tear=0.0):
    """Linda, from the chest up: brown curls with a little silver, green glasses, a cardigan (old job) or a dark shirt with a badge (new job). mood: tired, soft, happy, stunned."""
    SK, HC, HL = rgb('E8B48C'), rgb('8A4A34'), rgb('C9B8B0'); lw = r * .10; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k)
    for a, b, q in ((-1.02, .10, .42), (-1.10, -.42, .40), (-.80, -.86, .42), (-.30, -1.14, .40), (.28, -1.14, .40), (.80, -.86, .42), (1.10, -.42, .40), (1.02, .10, .42), (-.86, .56, .36), (.86, .56, .36)): c.new_path(); c.arc(x + a * r, y + b * r, q * r, 0, 2 * math.pi); fs(HC)
    torso(c, x, y, r, '7A5AA8' if job == 'old' else '27365E', 1.34, skin='E8B48C', deco=(lambda c: (poly(c, [(x - r * .50, y + r * .9), (x, y + r * 2.7), (x + r * .50, y + r * .9)]), fill_stroke(c, rgb('FFE9C8'), r * .08), [(c.new_path(), c.arc(x, y + r * (2.95 + .55 * i), r * .085, 0, 2 * math.pi), fill_stroke(c, SUN, r * .05)) for i in range(4)], line(c, [(x, y + r * 2.7), (x, y + r * 9)], r * .06, INK))) if job == 'old' else (lambda c: (poly(c, [(x - r * .46, y + r * .95), (x - r * .05, y + r * 1.75), (x - r * .62, y + r * 1.75)]), fill_stroke(c, rgb('3A4C80'), r * .07), poly(c, [(x + r * .46, y + r * .95), (x + r * .05, y + r * 1.75), (x + r * .62, y + r * 1.75)]), fill_stroke(c, rgb('3A4C80'), r * .07), line(c, [(x, y + r * 1.75), (x, y + r * 9)], r * .06, INK), rr(c, x + r * .42, y + r * 2.05, r * .52, r * .34, r * .05), fill_stroke(c, SUN, r * .06), text(c, '911', x + r * .68, y + r * 2.31, r * .26, INK))))
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); f = lambda col, k=1.0: fill_stroke(c, col, .10 * k)
    c.new_path(); c.move_to(-.92, -.20); c.curve_to(-1.0, .55, -.56, 1.02, 0, 1.02); c.curve_to(.56, 1.02, 1.0, .55, .92, -.20); c.curve_to(.84, -1.02, -.84, -1.02, -.92, -.20); c.close_path(); f(SK)
    for a, b, q in ((-.78, -.62, .33), (-.36, -.86, .34), (.12, -.90, .33), (.56, -.76, .33), (.86, -.44, .28), (-.96, -.24, .24)): c.new_path(); c.arc(a, b, q, 0, 2 * math.pi); f(HC, .9)
    c.new_path(); c.arc(-.36, -.88, .20, 3.5, 5.6); c.set_source_rgb(*HL); c.set_line_width(.07); c.stroke(); c.new_path(); c.arc(-.02, -.92, .17, 3.6, 5.4); c.stroke()
    lx, ly = look[0] * .10, look[1] * .08; h = {'stunned': 1.35, 'soft': 1.0, 'happy': 1.0}.get(mood, .86)
    for k in (-1, 1):
        oval(c, k * .56 + lx * .5, .44, .16, .10); fillc(c, 'F08A72', .55); px, py = k * .37 + lx, .04 + ly
        if blink > .5 or mood == 'happy': c.new_path(); c.arc(px, py + .06, .13, math.pi * 1.12, math.pi * 1.88) if mood == 'happy' else c.arc(px, py - .06, .13, math.pi * .12, math.pi * .88); c.set_source_rgb(*INK); c.set_line_width(.085); c.stroke()
        else:
            oval(c, px, py, .088, .118 * h); fillc(c, INK); c.arc(px + .03, py - .045, .032, 0, 2 * math.pi); fillc(c, (1, 1, 1))
            if mood == 'tired': c.save(); c.rectangle(px - .16, py - .20, .32, .16); fillc(c, SK); c.restore(); line(c, [(px - .13, py - .040), (px + .13, py - .040)], .055, INK); c.new_path(); c.arc(px, py + .10, .13, math.pi * .2, math.pi * .8); c.set_source_rgb(*rgb('B07A78')); c.set_line_width(.045); c.stroke()
        b = {'tired': -.055, 'soft': -.075, 'stunned': -.02, 'happy': .02}.get(mood, 0); up = {'stunned': -.10, 'happy': -.03}.get(mood, 0); line(c, [(px - k * .15, py - .30 + b + up), (px + k * .15, py - .30 - b * .5 + up)], .06, mix(HC, INK, .3))
        rr(c, k * .37 - .245 + lx * .3, -.165, .49, .42, .17); c.set_source_rgba(.75, .95, 1, .18); c.fill_preserve(); c.set_source_rgb(*rgb('2FA88C')); c.set_line_width(.062); c.stroke()
        if tear > .02: ty = .22 + .34 * tear; oval(c, k * .40 + lx, ty, .045, .070); fillc(c, 'A8E4FF', .95)
    line(c, [(-.13 + lx * .3, .02), (.13 + lx * .3, .02)], .06, rgb('2FA88C')); c.new_path(); c.move_to(lx - .02, .16); c.curve_to(lx + .10, .28, lx + .06, .36, lx - .04, .34); c.set_source_rgb(*mix(SK, INK, .55)); c.set_line_width(.055); c.stroke()
    my = .64 + ly; c.set_source_rgb(*INK)
    if talk > .08: oval(c, lx, my, .15, .035 + .125 * min(1, talk)); fillc(c, '7A2A34'); c.new_path(); c.save(); c.translate(lx, my); c.scale(.15, .035 + .125 * min(1, talk)); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*INK); c.set_line_width(.05); c.stroke()
    elif mood == 'stunned': oval(c, lx, my, .075, .10); fillc(c, '7A2A34')
    elif mood in ('soft', 'happy'): c.new_path(); c.arc(lx, my - .13, .20 if mood == 'soft' else .25, math.pi * .20, math.pi * .80); c.set_line_width(.075); c.stroke()
    else: c.new_path(); c.move_to(lx - .17, my + .01); c.curve_to(lx - .05, my - .03, lx + .08, my - .02, lx + .17, my + .04); c.set_line_width(.075); c.stroke()
    if headset: c.new_path(); c.arc(0, -.12, 1.05, math.pi * 1.04, math.pi * 1.96); c.set_source_rgb(*INK); c.set_line_width(.19); c.stroke(); c.new_path(); c.arc(0, -.12, 1.05, math.pi * 1.04, math.pi * 1.96); c.set_source_rgb(*rgb('4A5270')); c.set_line_width(.09); c.stroke(); [(rr(c, k * 1.02 - .13, -.16, .26, .46, .11), f(rgb('4A5270'), .9)) for k in (-1, 1)]; B = bez([(-1.02, .24), ((-.96, .70), (-.62, .86), (-.30, .80))]); line(c, B, .115, INK); line(c, B, .050, rgb('8E98B8')); oval(c, -.27, .79, .10, .075); f(rgb('2B2F4C'), .7)
    c.restore()
def pilot5(c, x, y, r, t=0.0, look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, mood='smile'):
    """The man from the helicopter: a white helmet, a dark visor pushed up, a grey moustache, an orange suit."""
    torso(c, x, y, r, 'FF7A33', 1.42, skin='A8684A', deco=lambda c: (line(c, [(x, y + r * 1.1), (x, y + r * 9)], r * .10, INK), line(c, [(x, y + r * 1.1), (x, y + r * 9)], r * .045, rgb('E8EDF8')), rr(c, x + r * .42, y + r * 2.0, r * .62, r * .34, r * .05), fill_stroke(c, rgb('FFF6E9'), r * .06), text(c, 'RESCUE', x + r * .73, y + r * 2.23, r * .16, INK), [line(c, [(x + k * r * .95, y + r * 1.3), (x + k * r * 1.02, y + r * 9)], r * .16, rgb('27365E')) for k in (-1, 1)]))
    folk(c, x, y, r, 'A8684A', 'D8D8E4', 'bald', brow=.5, mood=mood, look=look, talk=talk, blink=blink, tilt=tilt, old=.3); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); f = lambda col, k=1.0: fill_stroke(c, rgb(col), .10 * k)
    c.new_path(); c.move_to(-1.12, .22); c.curve_to(-1.34, -.80, -.80, -1.42, 0, -1.42); c.curve_to(.80, -1.42, 1.34, -.80, 1.12, .22); c.curve_to(1.02, .34, .88, .30, .86, .14); c.curve_to(.90, -.40, .60, -.62, 0, -.62); c.curve_to(-.60, -.62, -.90, -.40, -.86, .14); c.curve_to(-.88, .30, -1.02, .34, -1.12, .22); c.close_path(); f('F6F8FF'); c.new_path(); c.move_to(-.86, -.66); c.curve_to(-.70, -1.16, .70, -1.16, .86, -.66); c.curve_to(.50, -.84, -.50, -.84, -.86, -.66); c.close_path(); f('2B3352'); line(c, [(-.50, -.93), (-.10, -1.0)], .05, (1, 1, 1), .5); poly(c, [(-.10, -1.40), (.10, -1.40), (.13, -1.10), (-.13, -1.10)]); fillc(c, 'FF7A33'); lx, ly = look[0] * .10, look[1] * .08
    c.new_path(); c.move_to(lx, .36 + ly); c.curve_to(lx + .22, .30 + ly, lx + .48, .40 + ly, lx + .52, .60 + ly); c.curve_to(lx + .30, .56 + ly, lx + .10, .58 + ly, lx, .50 + ly); c.curve_to(lx - .10, .58 + ly, lx - .30, .56 + ly, lx - .52, .60 + ly); c.curve_to(lx - .48, .40 + ly, lx - .22, .30 + ly, lx, .36 + ly); c.close_path(); f('D8D8E4', .75); line(c, bez([(.98, .30), ((.90, .74), (.60, .82), (.34, .76))]), .10, INK); line(c, bez([(.98, .30), ((.90, .74), (.60, .82), (.34, .76))]), .045, rgb('8E98B8')); oval(c, .32, .75, .09, .065); f('2B2F4C', .6); c.restore()
