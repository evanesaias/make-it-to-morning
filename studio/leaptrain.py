"""Set pieces for Long 10, part 1: the night train (side, front, end, tiny) and the calendar page it rides into.
The train always runs to the right. car10 and train10: from the side, (x, y) is the left end on the rail, 1.0 = a car 900 long and 300 high. nose10: from the front. mini10: a few pixels of light.
page10: a calendar page, `box10` says where day k is (days after the last one go on in the empty boxes). digit10: numbers written by a child. ticket10. Use after `import widescreen`."""
from leapfolk import *
import cv2
OC.update({
 'dep10':  dict(sky=('0A1038', '1B2458', '3E3A7E', '8A5A92'), sea=('3A3F74', '262C5C', '181D46', '0E1230'), crest='FFE0A8', k=.74, tint='141A48', st=.8),
 'shut10': dict(sky=('4E5A78', '66718E', '8590AA', 'A7AFC2'), sea=('C6CAD8', 'AEB4C6', '8D94AC', '6C7492'), crest='FFFFFF', k=.80, tint='39425E', st=0),
 'void10': dict(sky=('02030A', '03050E', '050714', '070A1A'), sea=('0A0D20', '080A1A', '060814', '04050E'), crest='FFF3C9', k=.52, tint='05071A', st=0),
 'lamp10': dict(sky=('02030A', '03050E', '050714', '070A1A'), sea=('0A0D20', '080A1A', '060814', '04050E'), crest='FFF3C9', k=.86, tint='1A1430', st=0),
 'cold10': dict(sky=('02030A', '03050E', '050714', '070A1A'), sea=('0A0D20', '080A1A', '060814', '04050E'), crest='CFE0FF', k=.62, tint='0E1A44', st=0),
 'car10':  dict(sky=('0A1038', '1B2458', '3E3A7E', '8A5A92'), sea=('3A3F74', '262C5C', '181D46', '0E1230'), crest='FFE0A8', k=.98, tint='3A2440', st=0),
 'dawn10': dict(sky=('5A86D6', 'B9A2D0', 'FFB48A', 'FFE6A0'), sea=('E8C9A0', 'C79A86', '94708A', '5C4A78'), crest='FFF6D8', k=1.0, tint='5A3A6A', st=0),
 'dusk52': dict(sky=('2A2A5C', '6A4A7E', 'C0708A', 'F2B07A'), sea=('A87A7E', '7A5A78', '4E4268', '2E2A4E'), crest='FFE0B8', k=.88, tint='342A56', st=.2),
})
CRIM, CREM, ROOF, GOLDL = 'BE3650', 'F7E8C9', '544E78', 'FFC23D'

# ---------------- the train from the side ----------------
def wheels10(c, xs, y=-34, r=33, roll=0.0):
    for x in xs: disc(c, x, y, r); fs(c, '6A6890', 9); disc(c, x, y, r * .42); fs(c, 'B9B8D4', 6); [line(c, [(x + math.cos(roll + q) * r * .44, y + math.sin(roll + q) * r * .44), (x + math.cos(roll + q) * r * .86, y + math.sin(roll + q) * r * .86)], 6, inkk(), .8) for q in (0, math.pi / 2, math.pi, 3 * math.pi / 2)]
def win10(c, x, y, w, h, lit=1.0, who=None, curtain=False, table=False, lw=9, t=0.0, frost=0.0):
    """One window. who: a function (c, x, y, s) that draws somebody inside (clipped)."""
    rr(c, x, y, w, h, 14); fs(c, '2A3364', lw); c.save(); rr(c, x + 3, y + 3, w - 6, h - 6, 11); c.clip()
    if lit > .02: c.rectangle(x, y, w, h); fillc(c, 'FFD98A', lit * (.95 + .02 * math.sin(t * 3 + x))); c.rectangle(x, y + h * .72, w, h); fillc(c, 'F0A85C', .45 * lit)
    if table: line(c, [(x + w * .2, y + h * .82), (x + w * .8, y + h * .82)], 8, rgb('FFF6E9'), max(.3, lit)); disc(c, x + w * .5, y + h * .55, h * .13); fillc(c, 'FFF3C9', lit)
    if who: who(c, x + w / 2, y + h, h)
    if curtain: [(sv(c, f'M{x + (0 if k < 0 else w)} {y} L{x + w / 2 + k * w * .16} {y} C{x + w / 2 + k * w * .20} {y + h * .5} {x + w / 2 + k * w * .34} {y + h * .8} {x + w / 2 + k * w * .40} {y + h} L{x + (0 if k < 0 else w)} {y + h} Z'), fillc(c, Q('9A3A56'), .92)) for k in (-1, 1)]
    if frost > .02: c.rectangle(x, y, w, h); g = cairo.RadialGradient(x + w / 2, y + h / 2, h * (.55 - .4 * frost), x + w / 2, y + h / 2, h * .75); g.add_color_stop_rgba(0, .85, .93, 1, 0); g.add_color_stop_rgba(1, .85, .93, 1, .9 * min(1, frost * 1.4)); c.set_source(g); c.fill()
    line(c, [(x + w * .12, y + h * .5), (x + w * .34, y + h * .12)], 7, (1, 1, 1), .22); c.restore(); rr(c, x, y, w, h, 14); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke()
def shadowhead10(k=0, col='7A3A2E'):
    """A dark head behind a lit window, so that a train is never empty."""
    def f(c, x, y, h): disc(c, x + (k % 3 - 1) * h * .10, y - h * .44, h * .19); fillc(c, Q(col), .85); sv(c, f'M{x - h * .34} {y} C{x - h * .30} {y - h * .28} {x + h * .30} {y - h * .28} {x + h * .34} {y} Z'); fillc(c, Q(col), .85)
    return f
def body10(c, L_=900, lw=11, left=16, right=16):
    """The shell that all cars share: skirt, cream band, gold lines, dark roof."""
    rr(c, 26, -96, L_ - 52, 48, 8); fs(c, '3A3860', lw); rr(c, 0, -292, L_, 214, 26); fs(c, CRIM, lw); c.save(); rr(c, 0, -292, L_, 214, 26); c.clip(); c.rectangle(0, -238, L_, 102); fl8(c, CREM); c.rectangle(0, -300, L_, 34); fl8(c, ROOF); [(c.rectangle(0, y, L_, 7), fl8(c, GOLDL)) for y in (-246, -136, -106)]; c.rectangle(0, -300, L_, 12); fillc(c, (1, 1, 1), .16); c.restore(); rr(c, 0, -292, L_, 214, 26); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke()
def car10(c, kind, x, y, s=1.0, t=0.0, lit=1.0, roll=0.0, who=None, open_=0.0, word=None, frost=0.0, seed=0):
    """kind: 'coach', 'sleep', 'diner', 'bag', 'obs' (the end, round, red lamps on its left side). who: {window number: draw}. lit: a number or a function of the window number. open_: the door on the right."""
    li = lit if callable(lit) else (lambda i: lit); who = who or {}
    with At(c, x, y, s):
        wheels10(c, (120, 200, 700, 780), roll=roll)
        if kind == 'obs':
            sv(c, 'M900 -292 L150 -292 C40 -288 6 -210 4 -150 C4 -110 14 -84 40 -78 L900 -78 Z'); fs(c, CRIM, 11); c.save(); sv(c, 'M900 -292 L150 -292 C40 -288 6 -210 4 -150 C4 -110 14 -84 40 -78 L900 -78 Z'); c.clip(); c.rectangle(0, -238, 900, 102); fl8(c, CREM); c.rectangle(0, -300, 900, 34); fl8(c, ROOF); [(c.rectangle(0, q, 900, 7), fl8(c, GOLDL)) for q in (-246, -136, -106)]; c.restore(); sv(c, 'M900 -292 L150 -292 C40 -288 6 -210 4 -150 C4 -110 14 -84 40 -78 L900 -78 Z'); c.set_source_rgb(*inkk()); c.set_line_width(11); c.stroke(); rr(c, 60, -96, 814, 42, 8); fs(c, '3A3860', 9)
            sv(c, 'M44 -216 C54 -226 64 -230 80 -230 L150 -230 L150 -146 L34 -146 C34 -176 36 -200 44 -216 Z'); fs(c, '2A3364', 9); sv(c, 'M48 -212 C58 -222 66 -226 80 -226 L146 -226 L146 -150 L38 -150 C38 -176 40 -198 48 -212 Z'); fillc(c, 'FFD98A', .95 * li(0)); [win10(c, 176 + 104 * i, -230, 84, 86, li(i + 1), who.get(i + 1, shadowhead10(i + seed) if (i + seed) % 3 == 1 else None), t=t, frost=frost) for i in range(6)]
            for q in (-262, -112): glow(c, 12, q, 54, rgb('FF3B3B'), .75); disc(c, 14, q, 13); fs(c, 'FF5A4A', 6)
        else:
            body10(c)
            if kind == 'coach': [win10(c, 40 + 100 * i, -230, 80, 86, li(i), who.get(i, shadowhead10(i + seed) if (i + seed) % 3 != 2 else None), t=t, frost=frost) for i in range(7)]
            elif kind == 'sleep': [win10(c, 44 + 146 * i, -228, 96, 80, li(i), who.get(i), curtain=(i + seed) % 2 == 0, t=t, frost=frost) for i in range(5)]
            elif kind == 'diner': [win10(c, 36 + 140 * i, -232, 118, 90, li(i), who.get(i), table=True, t=t, frost=frost) for i in range(5)]
            elif kind == 'bag': rr(c, 270, -244, 260, 160, 8); fs(c, '8E2A40', 9); [line(c, [(270 + 52 * i, -240), (270 + 52 * i, -90)], 5, inkk(), .3) for i in range(1, 5)]; win10(c, 90, -222, 90, 60, li(0), None, t=t, frost=frost); win10(c, 640, -222, 90, 60, li(1), None, t=t, frost=frost)
            if kind != 'bag':      # the door
                rr(c, 768, -244, 96, 166, 10); fs(c, '8E2A40' if open_ < .5 else 'FFD98A', 9)
                if open_ < .5: rr(c, 786, -228, 60, 66, 9); fs(c, 'FFD98A' if li(9) > .5 else '2A3364', 7); disc(c, 852, -140, 7); fs(c, GOLDL, 4)
        if word: w = tw(word, 34); text(c, word, 400, -148 if kind == 'bag' else -108, 46, Q('FFF6E9'))
def loco10(c, x, y, s=1.0, t=0.0, beam=1.0, lit=1.0, roll=0.0, num='29', who=None, dark=False):
    """The engine, nose to the right. It is 940 long."""
    with At(c, x, y, s):
        wheels10(c, (120, 210, 300, 620, 710, 800), -36, 35, roll); rr(c, 30, -100, 830, 48, 8); fs(c, '3A3860', 11); B = 'M0 -78 L0 -266 C0 -284 10 -292 26 -292 L560 -292 C612 -290 640 -270 662 -238 L692 -204 C760 -196 842 -186 878 -154 C902 -132 902 -98 890 -78 Z'
        sv(c, B); fs(c, CRIM, 11); c.save(); sv(c, B); c.clip(); sv(c, 'M0 -238 L560 -238 C640 -236 690 -190 760 -172 C820 -158 880 -150 920 -146 L920 -120 C860 -124 780 -132 720 -150 C660 -168 620 -140 540 -136 L0 -136 Z'); fl8(c, CREM); c.rectangle(0, -300, 566, 34); fl8(c, ROOF); [(sv(c, d), c.set_source_rgb(*Q(GOLDL)), c.set_line_width(7), c.stroke()) for d in ('M0 -243 L560 -243 C644 -240 694 -196 762 -178 C822 -164 880 -156 920 -152', 'M0 -132 L540 -132 C622 -136 662 -164 720 -146 C780 -128 860 -120 920 -116', 'M0 -104 L920 -104')]; c.restore(); sv(c, B); c.set_source_rgb(*inkk()); c.set_line_width(11); c.stroke()
        sv(c, 'M584 -262 C610 -260 626 -250 642 -230 L660 -206 L584 -206 Z'); fs(c, 'FFD98A' if lit > .5 else '2A3364', 9); rr(c, 500, -262, 64, 58, 8); fs(c, 'FFD98A' if lit > .5 else '2A3364', 9)
        if who: c.save(); rr(c, 500, -262, 64, 58, 8); c.clip(); who(c, 532, -204, 58); c.restore()
        rr(c, 440, -244, 40, 166, 8); fs(c, '8E2A40', 8); [(disc(c, 90 + 84 * i, -188, 24), fs(c, '2A3364' if lit < .5 else 'FFC86A', 8)) for i in range(4)]; [line(c, [(60 + 26 * i, -286), (76 + 26 * i, -272)], 6, inkk(), .6) for i in range(14)]
        text(c, num, 740, -116 + 24, 46, Q('FFF6E9')); rr(c, 868, -96, 40, 26, 6); fs(c, '6A6890', 7); disc(c, 868, -166, 21); fs(c, 'FFF6D8' if beam > .3 else '8A8AA8', 9); disc(c, 330, -306, 12); fs(c, 'B9B8D4', 6); rr(c, 322, -306, 60, 14, 6); fs(c, 'B9B8D4', 6)
        if beam > .02: g = cairo.LinearGradient(880, 0, 1900, 0); g.add_color_stop_rgba(0, 1, .95, .75, .55 * beam); g.add_color_stop_rgba(1, 1, .95, .75, 0); poly(c, [(878, -176), (1900, -420), (1900, 60), (878, -156)]); c.set_source(g); c.fill(); glow(c, 872, -166, 130, rgb('FFF3C9'), .9 * beam)
CONSIST = ('obs', 'sleep', 'coach', 'diner', 'bag')
def train10(c, x, y, s=1.0, t=0.0, v=0.0, lit=1.0, beam=1.0, cars=CONSIST, bob=1.0, who=None, frost=0.0, num='29', loco=True, gap=16):
    """The whole train. x: where the engine's nose is (its front end); the cars hang to the left. v: speed for wheels and bobbing. who: {car: {window: draw}}. lit: number or function (car, window)."""
    roll = t * v; L_ = 940 * s; x0 = x - L_; k = 0
    li = lit if callable(lit) else (lambda a, b: lit)
    for i, kind in enumerate(reversed(cars)):
        xc = x0 - (900 + gap) * s * (i + 1); j = len(cars) - 1 - i
        if xc > W + 60 or xc + 900 * s < -60: continue
        line(c, [(xc + 890 * s, y - 80 * s), (xc + (916 + gap) * s, y - 80 * s)], 22 * s, inkk()); rr(c, xc + 888 * s, y - 280 * s, (24 + gap) * s, 196 * s, 6); fs(c, '2E2A44', 8 * s); car10(c, kind, xc, y + bob * v * .35 * math.sin(t * 9 + i * 1.7), s, t, (lambda b, j=j: li(j, b)), roll, (who or {}).get(kind), frost=frost, seed=i, word='MORNING' if kind == 'bag' else None)
    if loco: loco10(c, x0, y + bob * v * .3 * math.sin(t * 9 + 5), s, t, beam, 1 if li(9, 0) > .5 else 0, roll, num)
def nose10(c, x, y, s=1.0, t=0.0, beam=1.0, lit=1.0, num='29', halo=1.0, who=None):
    """The engine from the front; (x, y): the middle between the rails; 1.0 = 620 high."""
    with At(c, x, y, s):
        [(rr(c, k * 200 - 34, -70, 68, 74, 12), fs(c, '4A4870', 11)) for k in (-1, 1)]; sv(c, 'M-250 -60 L-300 -20 L300 -20 L250 -60 Z'); fs(c, '6A6890', 11); B = 'M-262 -64 C-280 -240 -270 -420 -236 -520 C-214 -588 -130 -612 0 -612 C130 -612 214 -588 236 -520 C270 -420 280 -240 262 -64 Z'
        sv(c, B); fs(c, CRIM, 14); c.save(); sv(c, B); c.clip(); sv(c, 'M-300 -400 C-160 -350 -70 -250 0 -176 C70 -250 160 -350 300 -400 L300 -640 L-300 -640 Z'); fl8(c, CREM); sv(c, 'M-300 -556 L300 -556 L300 -640 L-300 -640 Z'); fl8(c, ROOF); [(sv(c, d), c.set_source_rgb(*Q(GOLDL)), c.set_line_width(12), c.stroke()) for d in ('M-300 -392 C-160 -342 -70 -242 0 -168 C70 -242 160 -342 300 -392', 'M-300 -556 L300 -556')]; c.restore(); sv(c, B); c.set_source_rgb(*inkk()); c.set_line_width(14); c.stroke()
        for k in (-1, 1): sv(c, f'M{k * 16} -536 L{k * 190} -524 C{k * 206} -490 {k * 206} -452 {k * 200} -430 L{k * 16} -442 Z'); fs(c, 'FFD98A' if lit > .5 else '2A3364', 12); (c.save(), sv(c, f'M{k * 16} -536 L{k * 190} -524 C{k * 206} -490 {k * 206} -452 {k * 200} -430 L{k * 16} -442 Z'), c.clip(), who(c, k), c.restore()) if who else None; rr(c, k * 178 - 52, -262, 104, 62, 10); fs(c, '23264A', 9); text(c, num, k * 178, -214, 50, Q('FFF6E9'))
        disc(c, 0, -330, 62); fs(c, '6A6890', 13); disc(c, 0, -330, 44); fs(c, 'FFF6D8' if beam > .3 else '8A8AA8', 9); rr(c, -52, -128, 104, 62, 12); fs(c, '4A4870', 11); disc(c, 0, -96, 15); fs(c, 'B9B8D4', 7)
        if beam > .02: glow(c, 0, -330, 420 * halo, rgb('FFF3C9'), .85 * beam); glow(c, 0, -330, 130, (1, 1, .94), .95 * beam)
def mini10(c, x, y, s, t=0.0, n=5, beam=1.0, a=1.0, lit=1.0, glow_=1.0):
    """The whole train as a few points of light, on a calendar. x: its nose; s: how high a window is."""
    for i in range(n): rr(c, x - (i + 1) * s * 2.5, y - s, s * 2.1, s, s * .3); fillc(c, 'FFD98A' if i else 'FFF3C9', a * lit * (.94 + .06 * math.sin(t * 7 + i)))
    glow(c, x - n * s * 1.25, y - s * .5, s * n * 1.7, SUN, .34 * a * lit * glow_)
    if beam > .02: glow(c, x + s * .3, y - s * .5, s * 4.6, rgb('FFF3C9'), .8 * a * beam); disc(c, x, y - s * .5, s * .55); fillc(c, (1, 1, .92), a * beam)

# ---------------- the calendar ----------------
PAGE_, PLINE, PNUM = 'FBF3E2', 'C9BBA6', '3A3558'
HEAD10, ROWH = 1.02, .80                      # height of the head and of a row, in boxes
def box10(k, first=1, w=1400):
    """The middle of day k on a page whose left upper corner is (0, 0) and that is w wide."""
    q = w / 7; i = first + k - 1; return (i % 7 + .5) * q, (HEAD10 + (i // 7 + .5) * ROWH) * q
def pageh10(w, rows=5): return (HEAD10 + rows * ROWH + .12) * w / 7
def page10(c, x, y, w, t=0.0, month='FEBRUARY', year='2027', first=1, n=28, rows=5, xs=0, dark=0.0, fill=None, extra=None, nums=True, ghost=0, hand=None, shadow=True, hole=True, red=False, k=1.0, lines=1.0):
    """A page of a wall calendar. fill: {day: draw(c, w, h)} paints a box (its own little world, clipped, origin in the middle of the box). xs: how many days are crossed out. ghost: days after the last one, written by a child ({29: how far 0..1} in hand). extra(c, q) draws on top (q: the size of a box)."""
    q = w / 7; h = pageh10(w, rows); lw = q * .026; ink = mix(PN(PNUM, dark), (0, 0, 0), 0)
    with At(c, x, y):
        if shadow: rr(c, q * .06, q * .10, w, h, q * .06); fillc(c, (0, 0, 0), .28)
        rr(c, 0, 0, w, h, q * .05); fillc(c, PN(PAGE_, dark)); c.save(); rr(c, 0, 0, w, h, q * .05); c.clip(); c.rectangle(0, 0, w, q * .72); fillc(c, PN('E8503A' if not red else 'B8344A', dark)); text(c, month, q * .30, q * .54, q * .50, PN('FFF6E9', dark), align='l'); text(c, year, w - q * .30, q * .52, q * .40, PN('FFD98A', dark), align='r')
        for i, d in enumerate('SMTWTFS'): text(c, d, (i + .5) * q, q * .95, q * .21, PN('A5846E', dark))
        for d, f in (fill or {}).items(): bx, by = box10(d, first, w); c.save(); c.rectangle(bx - q / 2, by - q * ROWH / 2, q, q * ROWH); c.clip(); c.translate(bx, by); f(c, q, q * ROWH); c.restore()
        for i in range(rows + 1): line(c, [(0, (HEAD10 + i * ROWH) * q), (w, (HEAD10 + i * ROWH) * q)], lw, PN(PLINE, dark), lines)
        for i in range(1, 7): line(c, [(i * q, HEAD10 * q), (i * q, (HEAD10 + rows * ROWH) * q)], lw, PN(PLINE, dark), lines)
        c.restore()
        if nums:
            for d in range(1, n + 1): bx, by = box10(d, first, w); text(c, str(d), bx - q * .40, by - q * .10, q * .26, PN(PNUM if (first + d - 1) % 7 else 'D9434A', dark), align='l')
        for d in range(1, xs + 1): bx, by = box10(d, first, w); a = q * .20; [line(c, [(bx - a, by - a * .7 * m), (bx + a, by + a * .7 * m)], q * .035, PN('E8503A', dark), .8) for m in (-1, 1)]
        for d, sh in (hand or {}).items(): bx, by = box10(d, first, w); num10(c, str(d), bx - q * .40, by - q * .33, q * .27, sh, PN('5A5A7A', dark))
        rr(c, 0, 0, w, h, q * .05); c.set_source_rgb(*mix(INK, (0, 0, 0), dark * .5)); c.set_line_width(max(3, q * .045)); c.stroke()
        if hole: disc(c, w / 2, h - q * .055, q * .035); fillc(c, INK, .8)
        if extra: extra(c, q)
def PN(col, d): q = rgb(col) if isinstance(col, str) else col; return mix(q, mix(q, rgb('10143C'), .80), d)
DIG = {'0': [[(.5, .02), (.16, .2), (.10, .55), (.26, .92), (.55, .98), (.86, .74), (.86, .32), (.64, .04), (.46, .03)]], '1': [[(.24, .24), (.52, .02), (.50, .98)]], '2': [[(.14, .26), (.30, .05), (.62, .02), (.82, .22), (.70, .50), (.36, .76), (.12, .97), (.52, .93), (.90, .97)]], '3': [[(.16, .10), (.50, .00), (.80, .16), (.68, .40), (.38, .47)], [(.38, .47), (.76, .52), (.88, .74), (.66, .95), (.34, .99), (.10, .84)]],
       '4': [[(.62, .02), (.12, .62), (.90, .60)], [(.66, .36), (.64, .98)]], '5': [[(.80, .04), (.26, .06), (.20, .44)], [(.20, .44), (.58, .38), (.86, .60), (.74, .88), (.42, .99), (.12, .86)]], '8': [[(.52, .48), (.22, .26), (.36, .04), (.66, .04), (.76, .24), (.48, .50), (.20, .74), (.34, .98), (.70, .97), (.82, .74), (.52, .48)]], '6': [[(.74, .06), (.34, .30), (.16, .68), (.40, .98), (.76, .86), (.72, .56), (.36, .54), (.20, .74)]], '7': [[(.14, .06), (.82, .04), (.40, .98)]], '9': [[(.82, .24), (.52, .02), (.18, .20), (.22, .48), (.54, .54), (.82, .26)], [(.82, .26), (.78, .66), (.58, .98)]]}
def smooth10(P, n=7):
    """A soft line through the points."""
    out = []
    for i in range(len(P) - 1):
        a, b, d, e = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for j in range(n): u = j / n; out.append(tuple(.5 * (2 * b[m] + (d[m] - a[m]) * u + (2 * a[m] - 5 * b[m] + 4 * d[m] - e[m]) * u * u + (3 * b[m] - a[m] - 3 * d[m] + e[m]) * u ** 3) for m in (0, 1)))
    return out + [P[-1]]
def partial10(P, u):
    """The first part of a line (u 0..1) and its end."""
    if u >= 1: return P
    d = [0.0]; [d.append(d[-1] + math.hypot(b[0] - a[0], b[1] - a[1])) for a, b in zip(P, P[1:])]; m = d[-1] * max(0, u); out = [P[0]]
    for i in range(1, len(P)):
        if d[i] <= m: out.append(P[i]); continue
        v = (m - d[i - 1]) / max(1e-6, d[i] - d[i - 1]); out.append(tuple(lerp(P[i - 1][j], P[i][j], v) for j in (0, 1))); break
    return out
def num10(c, s, x, y, h, show=1.0, col=(.3, .3, .45), w=.11, a=1.0):
    """A number in pencil by somebody who is six. (x, y): left upper corner; h: height. Returns the place of the pencil point."""
    S = [(i, st) for i, ch in enumerate(s) for st in DIG[ch]]; tip = None; n = len(S)
    for j, (i, st) in enumerate(S):
        v = clamp(show * n - j)
        if v <= 0: break
        P = partial10(smooth10([(x + (i * .74 + p[0] * .62) * h, y + p[1] * h) for p in st]), v); line(c, P, h * w, col, a); line(c, [(p[0] + h * .012, p[1] - h * .012) for p in P], h * w * .35, mix(col, (1, 1, 1), .35), a * .6); tip = P[-1]
    return tip
def pencil10(c, x, y, s, rot=.55, col='FFC23D', lead='3A3F5A'):
    """A pencil whose point is at (x, y); s: its length."""
    with At(c, x, y, s, rot): sv(c, 'M0 0 L-.045 -.16 L.045 -.16 Z'); fs(c, 'F2D9B4', .012); sv(c, 'M0 0 L-.016 -.055 L.016 -.055 Z'); fl8(c, lead); c.rectangle(-.045, -.86, .09, .70); fs(c, col, .012); c.rectangle(-.016, -.86, .032, .70); fl8(c, mix(rgb(col), (1, 1, 1), .35), .6); c.rectangle(-.048, -.92, .096, .07); fs(c, 'C9CDDC', .012); rr(c, -.045, -1.0, .09, .09, .03); fs(c, 'F08AA0', .012)

# ---------------- letters of Gus: his S is the wrong way round ----------------
def gustext10(c, s, x, y, size, col, align='c', seed=3, shake=0.0, show=99.0, t=0.0, a=1.0, w=.052, wild=1.0, stroke=None, hl=0.0):
    """Handwriting. Every S is turned round. shake: how much the hand trembles (0 a boy, 1 a man of 83). show: how many letters are there, with parts. hl: the S lights up. Returns where the pencil is."""
    R = random.Random(seed); c.select_font_face('Schoolbell', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size); adv = [c.text_extents(q)[4] + size * .035 for q in s]; W_ = sum(adv); x0 = x - (W_ / 2 if align == 'c' else W_ if align == 'r' else 0); q = rgb(col) if isinstance(col, str) else col; tip = None
    for i, (ch, ad) in enumerate(zip(s, adv)):
        dy, ro, k = R.gauss(0, size * .020 * wild), R.gauss(0, .055 * wild), 1 + R.gauss(0, .035 * wild); u = clamp(show - i)
        if u <= 0: break
        if ch != ' ':
            c.save(); c.translate(x0 + ad / 2, y + dy); c.rotate(ro); c.scale(k * (-1 if ch == 'S' else 1), k); c.new_path(); c.move_to(-ad / 2 + size * .017, 0); c.text_path(ch); P = c.copy_path_flat(); c.new_path()
            for cmd, pts in P:
                if cmd in (0, 1):
                    px, py = pts
                    if shake > 0: px += shake * size * .0105 * (math.sin(py * 46 / size + i * 2.1) + .6 * math.sin(py * 91 / size + px * 30 / size + i)); py += shake * size * .0085 * (math.sin(px * 52 / size + i * 1.3) + .6 * math.sin(px * 97 / size + i * 2.7))
                    (c.move_to if cmd == 0 else c.line_to)(px, py)
                else: c.close_path()
            if u < 1: Pth = c.copy_path(); c.save(); c.new_path(); c.rectangle(-ad, -size * 1.2, ad * 2 * 1.0, size * 1.6 * u); c.clip(); c.new_path(); c.append_path(Pth)
            cc = mix(q, SUN, hl) if ch == 'S' else q
            if stroke: c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(size * (w + stroke)); c.set_source_rgba(*INK, a); c.stroke_preserve()
            c.set_source_rgba(*cc, a); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(size * w); c.stroke()
            if u < 1: c.restore()
            c.restore(); tip = (x0 + ad * (.35 + .3 * math.sin(u * 9)), y + dy - size * (.72 - .72 * u))
        elif tip: tip = (x0 + ad * u, tip[1])
        x0 += ad
    return tip
def ticket10(c, x, y, s, rot=0.0, hl=0.0, h1=0.0, h2=0.0, small=True, sig=0.0):
    """His ticket, written by hand. s: its width. hl: every S lights up; h1, h2: the line with the 28th, with the 29th; sig: the last line."""
    with At(c, x, y, s / 1000, rot):
        rr(c, -492, -302, 1000, 620, 26); fillc(c, (0, 0, 0), .25); P = 'M-500 -310 L500 -310 L500 -40 C470 -40 470 40 500 40 L500 310 L-500 310 L-500 40 C-470 40 -470 -40 -500 -40 Z'; sv(c, P); fs(c, 'FFF3D2', 15); c.rectangle(-474, -284, 948, 116); fl8(c, 'E8503A'); text(c, 'NIGHT TRAIN', -440, -200, 84, Q('FFF6E9'), align='l'); text(c, '$4', 440, -200, 84, Q('FFD98A'), align='r')
        for k, yy, hh in ((0, 0, h1), (1, 130, h2)):
            if hh > .01: rr(c, -466, yy - 92, 932, 118, 20); fillc(c, SUN, .55 * hh)
        gustext10(c, 'LEAVES', -440, 0, 92, Q('3A3F6A'), 'l', 5, .75, hl=hl); gustext10(c, 'FEB 28', 440, 0, 108, Q('3A3F6A'), 'r', 8, .75); gustext10(c, 'ARRIVES', -440, 130, 92, Q('3A3F6A'), 'l', 11, .75, hl=hl); gustext10(c, 'FEB 29', 440, 130, 108, Q('D9333F'), 'r', 14, .75)
        line(c, [(-440, 168), (440, 168)], 5, Q('C9BBA6'))
        if small: gustext10(c, 'TO: MORNING', -440, 246, 66, Q('3A3F6A'), 'l', 17, .75); gustext10(c, 'PLEASE BRING A LIGHT', 440, 240, 46, mix(Q('6A6E90'), Q('D9333F'), sig), 'r', 21, .75, hl=max(hl, 0))
if __name__ == '__main__':
    import sys
    def draw(c, t):
        i = int(t); vgrad(c, ((0, '0A1038'), (.6, '3E3A7E'), (1, '1B2458')))
        if i == 0:
            with light_('dep10'): train10(c, 1800, 420, .62, t); train10(c, 1500, 900, 1.0, t, cars=('obs', 'diner'))
        if i == 1:
            with light_('dep10', .95): nose10(c, 480, 980, 1.25, t); car10(c, 'obs', 880, 560, 1.05, t); car10(c, 'diner', 880, 960, 1.05, t)
        if i == 2: c.rectangle(0, 0, W, H); fillc(c, 'D8C8B0'); page10(c, 260, 60, 1400, t, fill={28: lambda c, w, h: (c.rectangle(-w, -h, 2 * w, 2 * h), fillc(c, '1B2458'))}, extra=lambda c, q: mini10(c, *[a + b for a, b in zip(box10(30, 1, 1400), (40, 20))], 12, t), hand={29: 1, 30: .6}, xs=27)
        if i == 3: c.rectangle(0, 0, W, H); fillc(c, '6A4A3A'); ticket10(c, 960, 540, 1500, -.04, hl=.8, h2=1)
    stills(draw, [.2, 1.2, 2.2, 3.2], sys.argv[1], 2, .5)
