"""People for Long 8 (Only One Night): June from the other end of the world (curls, headphones, one boot), him in the big red parka, a polar bear who works on his tan, the pilot, forty people on a photo, and a sunflower that follows him.
Everybody stands on the same bones as our hero (`hero` in rig.py: feet, hands, lean, crouch in parts of the height), so two people can do the same steps at two ends of the world."""
from polekit import *
SKINJ, HAIRJ, HAIRJ2, PINK, PINK_D, DENIM = 'BE7F56', '3A2338', '5E3A58', 'FF6F96', 'D94A78', '3A4A86'

def feat8(c, mood='calm', look=(0, 0), blink=0.0, talk=0.0, lash=0.0, brow='2A1828', cheek='F0708A', lw=.105, mouthcol='7A2436'):
    """Eyes, brows and mouth on a head with radius 1, in the same handwriting as our hero's."""
    ink = inkk(); lx, ly = look[0] * .13, look[1] * .10; wide = mood in ('shock', 'scared')
    for s in (-1, 1): oval(c, s * .60 + lx * .6, .40 + ly * .5, .14, .09); fillc(c, Q(cheek), .55)
    for s in (-1, 1):
        px, py = s * .36 + lx, .06 + ly
        if blink > .6 or mood in ('happy', 'laugh', 'asleep'):
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(lw * .9); c.set_source_rgb(*ink); c.new_path()
            if mood in ('happy', 'laugh'): c.arc(px, py + .08, .145, math.pi * 1.1, math.pi * 1.9)
            elif mood == 'asleep': c.arc(px, py - .02, .135, math.pi * .12, math.pi * .88)
            else: c.move_to(px - .13, py + .03); c.line_to(px + .13, py + .03)
            c.stroke()
        elif wide: oval(c, px, py, .215, .255); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .6); c.stroke(); oval(c, px + lx * .6, py + ly * .8, .09, .105); fillc(c, ink)
        else: oval(c, px, py, .115, .175); fillc(c, ink); oval(c, px + .037, py - .073, .040, .043); fillc(c, (1, 1, 1))
        if mood in ('sleepy', 'flat'):
            c.save(); c.rectangle(px - .19, py - .245, .38, .24 if mood == 'sleepy' else .19); c.clip(); disc(c, 0, 0, .99); c.set_source_rgb(*FEATSKIN[0]); c.fill(); c.restore(); line(c, [(px - .17, py + (-.008 if mood == 'sleepy' else -.058)), (px + .17, py + (-.008 if mood == 'sleepy' else -.058))], lw * .75, ink)
        if lash and not (mood in ('happy', 'laugh') or blink > .6): line(c, [(px + s * .115, py - .09), (px + s * .205, py - .165)], lw * .5, ink); line(c, [(px + s * .13, py - .02), (px + s * .22, py - .06)], lw * .45, ink)
        b0, b1 = {'cross': (-.19, -.36), 'sad': (-.40, -.24), 'scared': (-.45, -.33), 'shock': (-.42, -.44), 'cold': (-.36, -.25), 'smug': (-.27, -.38), 'flat': (-.30, -.31), 'sleepy': (-.27, -.30)}.get(mood, (-.33, -.36)); line(c, [(px - s * .15, py + b0), (px + s * .16, py + b1)], lw * .82, Q(brow))
    my = .50 + ly; c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.new_path()
    if talk > .08 or mood == 'laugh':
        o = .10 + .24 * min(1, max(talk, .55 if mood == 'laugh' else 0)); w = .22 + .05 * (mood in ('laugh', 'happy')); c.move_to(lx - w, my - .07); c.curve_to(lx - w * .85, my + o, lx + w * .85, my + o, lx + w, my - .07); c.curve_to(lx + w * .5, my - .035, lx - w * .5, my - .035, lx - w, my - .07); c.close_path(); fillc(c, Q(mouthcol)); c.save(); c.new_path(); c.move_to(lx - w, my - .07); c.curve_to(lx - w * .85, my + o, lx + w * .85, my + o, lx + w, my - .07); c.close_path(); c.clip(); c.rectangle(lx - w, my - .10, 2 * w, .10); fillc(c, (1, 1, 1)); oval(c, lx, my + o * .85, w * .55, o * .38); fillc(c, Q('F08A94')); c.restore(); c.new_path(); c.move_to(lx - w, my - .07); c.curve_to(lx - w * .85, my + o, lx + w * .85, my + o, lx + w, my - .07); c.close_path(); c.set_source_rgb(*ink); c.set_line_width(lw * .62); c.stroke()
    elif mood in ('scared', 'cold'):
        c.move_to(lx - .22, my); [c.line_to(lx - .22 + .44 * i / 6, my + (.06 if i % 2 else -.02)) for i in range(1, 7)]; c.stroke()
    elif mood == 'shock': oval(c, lx, my + .04, .10, .14); fillc(c, ink)
    elif mood in ('sad', 'cross'): c.arc(lx, my + .18, .17, math.pi * 1.2, math.pi * 1.8); c.stroke()
    elif mood in ('flat', 'asleep'): c.move_to(lx - .13, my + .03); c.line_to(lx + .13, my + .03); c.stroke()
    elif mood in ('smug', 'sleepy'): c.move_to(lx - .16, my + .03); c.curve_to(lx, my + .11, lx + .14, my + .05, lx + .22, my - .07); c.stroke()
    elif mood == 'happy': c.arc(lx, my - .16, .24, math.pi * .14, math.pi * .86); c.stroke()
    else: c.arc(lx, my - .12, .18, math.pi * .2, math.pi * .8); c.stroke()
FEATSKIN = [rgb(SKINJ)]      # what an eyelid is made of

# ---------------- June ----------------
def _curls(c, back):
    """Her hair: a cloud. back: what lies behind the face, else the fringe."""
    ink = inkk(); R = random.Random(4)
    if back: B = [(1.02 * math.cos(a), -.16 + .98 * math.sin(a), .43 + .06 * R.random()) for a in [math.pi * (.86 + .1435 * i) for i in range(10)]] + [(-1.02, .42, .36), (1.02, .42, .36), (-.88, .80, .28), (.88, .80, .28), (0, -.55, .8)]
    else: B = [(-.70, -.62, .28), (-.42, -.80, .27), (-.12, -.88, .26), (.19, -.86, .27), (.48, -.76, .27), (.73, -.58, .26)]
    for col, g in ((ink, .11 if back else .075), (Q(HAIRJ), 0)): [(disc(c, x, y, r + g), fillc(c, col)) for x, y, r in B]
    for x, y, r in B[:10] if back else B: c.new_path(); c.arc(x, y, r * .56, math.pi * 1.10, math.pi * 1.62); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(.055); c.set_source_rgb(*Q(HAIRJ2)); c.stroke()
def jhead8(c, x, y, r, mood='calm', look=(0, 0), tilt=0.0, blink=0.0, talk=0.0, shades=0.0, phones=1.0, gold=0.0, back=False, hat=0.0, **_):
    """June. x, y: middle of her face; r: its radius. shades 1: sunglasses on, .5: pushed up; phones: headphones; hat: a paper party hat; gold: warm light on her face."""
    lw = .115; ink = inkk(); sk = mix(Q(SKINJ), rgb('FFC277'), .45 * gold); FEATSKIN[0] = sk
    with At(c, x, y, r, tilt):
        _curls(c, True)
        if phones > .02 and not back: c.new_path(); c.arc(0, -.18, 1.32, math.pi * 1.09, math.pi * 1.91); c.set_line_width(.30); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*ink); c.stroke(); c.new_path(); c.arc(0, -.18, 1.32, math.pi * 1.09, math.pi * 1.91); c.set_line_width(.15); c.set_source_rgb(*Q('F4F0E6')); c.stroke()
        if back:
            disc(c, 0, 0, 1); fillc(c, Q(HAIRJ)); R = random.Random(9); [(disc(c, R.uniform(-.8, .8), R.uniform(-.8, .7), R.uniform(.2, .34)), c.set_source_rgb(*Q(HAIRJ2)), c.set_line_width(.05), c.stroke()) for _ in range(0)]
            for i in range(9): a = i * .7; c.new_path(); c.arc(.5 * math.cos(a), -.1 + .5 * math.sin(a), .22, math.pi * 1.1, math.pi * 1.7); c.set_line_width(.055); c.set_source_rgb(*Q(HAIRJ2)); c.stroke()
            return
        for s in (-1, 1): disc(c, s * .97, .12, .17); fill_stroke(c, sk, lw * .8, ink)
        disc(c, 0, 0, 1); fill_stroke(c, sk, lw, ink)
        c.save(); disc(c, 0, 0, .95); c.clip(); disc(c, -.24, -.18, 1.08); c.rectangle(2, -2, -4, 4); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fillc(c, mix(sk, INK, .20), .55); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.restore()
        for s in (-1, 1): [(disc(c, s * (.50 + .09 * i) + look[0] * .08, .27 + .05 * (i % 2), .022), fillc(c, mix(sk, INK, .45))) for i in range(3)]
        feat8(c, mood, look, blink, talk, lash=1.0, lw=.105); c.new_path(); c.arc(look[0] * .15, .24 + look[1] * .1, .075, math.pi * .15, math.pi * .85); c.set_line_width(.055); c.set_source_rgb(*mix(sk, INK, .6)); c.stroke()
        _curls(c, False)
        if phones > .02:
            for s in (-1, 1): rr(c, s * 1.13 - .16, -.24, .32, .60, .15); fill_stroke(c, Q('FFC83A'), lw * .9, ink); rr(c, s * 1.02 - .075, -.18, .15, .48, .07); fill_stroke(c, Q('F4F0E6'), lw * .7, ink)
        if shades > .02:
            yy = lerp(-.62, .05, clamp(shades * 2 - 1)); line(c, [(-.92, yy - .05), (.92, yy - .05)], .09, ink)
            for s in (-1, 1): rr(c, s * .38 - .33, yy - .24, .66, .48, .20); fill_stroke(c, Q('FF8A3C'), lw * .9, ink); line(c, [(s * .38 - .16, yy + .06), (s * .38 - .02, yy - .12)], .07, (1, 1, 1), .75)
        if hat > .02:
            with At(c, .28, -1.12, hat, .22): sv(c, 'M-.42 .12 L0 -.95 L.42 .12 C.2 .22 -.2 .22 -.42 .12 Z'); fs(c, '5CCBDD', .10); [(disc(c, dx, dy, .07), fl8(c, PINK)) for dx, dy in ((-.12, -.12), (.12, -.30), (.0, -.58), (.2, .02))]; disc(c, 0, -.98, .13); fs(c, 'FFC83A', .08)
def _sweater(c, x, y, r):
    """Stripes on whatever is clipped."""
    for i in range(12): c.rectangle(x - r * 1.6, y + r * (1.62 + .62 * i), r * 3.2, r * .24); fl8(c, 'FFF3E6')
def jarm8(c, a, h, r, bend=1, col=PINK, hand=SKINJ, stripes=True):
    e = joint(*a, *h, r * 1.15, r * 1.1, bend); ink = inkk(); line(c, [a, e, h], r * .60, ink); line(c, [a, e, h], r * .40, Q(col)); d = math.atan2(h[1] - e[1], h[0] - e[0])
    if stripes:
        for (p, q, n) in ((a, e, 2), (e, h, 2)):
            an = math.atan2(q[1] - p[1], q[0] - p[0]); nx, ny = -math.sin(an) * r * .19, math.cos(an) * r * .19
            for i in range(n): v = (i + .62) / (n + .35); px, py = lerp(p[0], q[0], v), lerp(p[1], q[1], v); c.new_path(); c.move_to(px - nx, py - ny); c.line_to(px + nx, py + ny); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_line_width(r * .17); c.set_source_rgb(*Q('FFF3E6')); c.stroke()
    with At(c, h[0], h[1], r, d): oval(c, .20, 0, .24, .20); fill_stroke(c, Q(hand), .085, ink); oval(c, .16, -.20, .13, .085, -.5); fill_stroke(c, Q(hand), .075, ink); rr(c, -.16, -.25, .17, .50, .07); fill_stroke(c, Q('FFF3E6'), .075, ink)
def jbust8(c, x, y, r, t=0.0, hands=None, bends=(1, -1), front=(True, True), coat=False, **face):
    """June from the waist up. hands: from the middle of her face, in units of r (None: no arm there)."""
    lw = r * .115; a = ((x - r * .86, y + r * 1.78), (x + r * .86, y + r * 1.78)); hands = hands or ((-1.0, 3.2), (1.0, 3.2)); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]; col = 'F4E9D8' if coat else PINK
    for i in (0, 1):
        if H_[i] and not front[i]: jarm8(c, a[i], H_[i], r, bends[i], col, stripes=not coat)
    def body(): c.new_path(); c.move_to(x - r * 1.20, y + r * 9); c.curve_to(x - r * 1.24, y + r * 1.9, x - r * 1.02, y + r * 1.18, x, y + r * 1.04); c.curve_to(x + r * 1.02, y + r * 1.18, x + r * 1.24, y + r * 1.9, x + r * 1.20, y + r * 9); c.close_path()
    body(); fs(c, col, lw); c.save(); body(); c.clip(); _sweater(c, x, y, r) if not coat else None
    for s in (-1, 1): c.new_path(); c.move_to(x + s * r * .40, y + r * 1.0); c.line_to(x + s * r * .56, y + r * 2.7); c.set_line_width(r * .36); c.set_source_rgb(*inkk()); c.stroke_preserve(); c.set_line_width(r * .22); c.set_source_rgb(*Q(DENIM)); c.stroke()
    rr(c, x - r * .80, y + r * 2.55, r * 1.6, r * 8, r * .16); fs(c, DENIM, lw * .8); [(disc(c, x + s * r * .56, y + r * 2.80, r * .13), fs(c, 'FFC83A', lw * .5)) for s in (-1, 1)]; rr(c, x - r * .32, y + r * 3.05, r * .64, r * .55, r * .08); fs(c, '4C5EA4', lw * .6); c.restore(); body(); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke()
    rr(c, x - r * .58, y + r * .86, r * 1.16, r * .40, r * .19); fs(c, 'FFF3E6', lw * .9); jhead8(c, x, y, r, **face)
    for i in (0, 1):
        if H_[i] and front[i]: jarm8(c, a[i], H_[i], r, bends[i], col, stripes=not coat)
def jboot8(c, x, y, s, facing=1, boot=True):
    """A pink boot, or a striped sock: the bear has the other one."""
    with At(c, x, y, s, 0, facing):
        if boot: sv(c, 'M-.36 -.62 L.20 -.62 L.24 -.30 C.42 -.28 .56 -.20 .58 -.02 L-.38 -.02 Z'); fs(c, PINK_D, .13); rr(c, -.42, -.72, .68, .20, .08); fs(c, 'FFF3E6', .11); rr(c, -.42, -.06, 1.02, .12, .05); fs(c, 'F4F0E6', .09)
        else: sv(c, 'M-.30 -.62 L.16 -.62 L.18 -.26 C.40 -.24 .50 -.14 .48 .0 L-.32 .0 Z'); fs(c, 'FFF3E6', .13); c.save(); sv(c, 'M-.30 -.62 L.16 -.62 L.18 -.26 C.40 -.24 .50 -.14 .48 .0 L-.32 .0 Z'); c.clip(); [(c.rectangle(-.5, -.52 + .22 * i, 1.2, .10), fl8(c, '2BB5A8')) for i in range(3)]; c.restore()
def june8(c, x, y, s, t=0.0, feet=None, hands=None, lean=0.0, crouch=0.0, facing=1, boots=(True, True), bends=None, **face):
    """June from head to toe, on the bones of `hero`: feet from the ground point, hands from the shoulders, in parts of her height s. boots: (behind, front)."""
    r = s * .170; w = s * .050; hip = (x - lean * s * .10, y - s * (0.32 - crouch * 0.16)); sh = (hip[0] + math.sin(lean) * s * .24, hip[1] - math.cos(lean) * s * .24); hd = (sh[0] + math.sin(lean) * r * 1.15, sh[1] - r * 1.04); feet = feet or ((-.08, 0), (.08, 0)); hands = hands or ((-.15, .19), (.15, .19)); ink = inkk(); B = bends or (facing, facing)
    def arm(h, b):
        h = (sh[0] + h[0] * s, sh[1] + h[1] * s); a = (sh[0], sh[1] + s * .045); e = joint(*a, *h, s * .13, s * .13, b); line(c, [a, e, h], w * 1.75, ink); line(c, [a, e, h], w * .98, Q(PINK)); mx, my = (a[0] + e[0]) / 2, (a[1] + e[1]) / 2; line(c, [(lerp(a[0], e[0], .6), lerp(a[1], e[1], .6)), (lerp(a[0], e[0], .78), lerp(a[1], e[1], .78))], w * .98, Q('FFF3E6')); disc(c, *h, w * .74); fill_stroke(c, Q(SKINJ), w * .42, ink)
    arm(hands[0], B[0])
    for i, (fx, fy) in enumerate(feet): f = (x + fx * s, y + fy * s - s * .035); k = joint(*hip, *f, s * .165, s * .165, -facing); line(c, [hip, k, f], w * 1.95, ink); line(c, [hip, k, f], w * 1.15, Q(DENIM)); jboot8(c, x + fx * s, y + fy * s, s * .105, facing, boots[i])
    A_, B_ = (hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055); line(c, [A_, B_], s * .185, ink); line(c, [A_, B_], s * .142, Q(PINK)); C_ = (lerp(A_[0], B_[0], .62), lerp(A_[1], B_[1], .62)); line(c, [(lerp(A_[0], B_[0], .74), lerp(A_[1], B_[1], .74)), (lerp(A_[0], B_[0], .80), lerp(A_[1], B_[1], .80))], s * .142, Q('FFF3E6')); line(c, [A_, (lerp(A_[0], B_[0], .42), lerp(A_[1], B_[1], .42))], s * .142, Q(DENIM))
    arm(hands[1], B[1]); jhead8(c, hd[0], hd[1], r, **face); return dict(head=hd, shoulder=sh, hip=hip, r=r)
def jlie8(c, x, y, s, t=0.0, quilt='FF9FB6', face_=1, up=0.0, arms=None, **face):
    """June in bed: head on the pillow, the rest under the quilt. x, y: the pillow end of the mattress top; s: head radius."""
    br = 1 + .02 * math.sin(t * 1.8)
    with At(c, x, y, s, 0, face_):
        rr(c, -1.6, -.95, 2.5, 1.0, .40); fs(c, 'FFFFFF', .10); jhead8(c, .1, -1.05 - up, 1.0, **face); sv(c, f'M.7 .05 C.8 {-1.5 * br:.3f} 2.0 {-1.75 * br:.3f} 3.4 {-1.35 * br:.3f} C5.4 {-1.0 * br:.3f} 7.2 -1.25 8.0 -1.0 C8.3 -.8 8.3 -.2 8.2 .05 Z'); fs(c, quilt, .11)
        for i in range(5): curve(c, f'M{1.7 + i * 1.3:.2f} -1.25 C{1.5 + i * 1.3:.2f} -.8 {1.6 + i * 1.3:.2f} -.4 {1.5 + i * 1.3:.2f} 0', .07, 'FFFFFF', .5)

# ---------------- him, dressed for a hundred below ----------------
RED8, RED8D, FURC = 'D8343C', 'A8222E', 'E9D3B0'
def fur8(c, r0, r1, seed=1, col=FURC, a0=0.0, a1=2 * math.pi, n=34):
    """A ring of fur round (0, 0)."""
    R = random.Random(seed); P = []
    for i in range(n * 2 + 1): a = lerp(a0, a1, i / (n * 2)); q = r1 * (R.uniform(.97, 1.10) if i % 2 else R.uniform(.86, .93)); P.append((q * math.cos(a), q * math.sin(a)))
    c.new_path(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); fs(c, col, .085); disc(c, 0, 0, r0 * 1.10); fl8(c, mix(rgb(col), INK, .35))
def rhead8(c, x, y, r, frost=0.0, hood=1.0, muff=0.0, **face):
    """His head in the hood. frost: on the brim and the fur; muff: scarf over mouth and nose."""
    with At(c, x, y, r):
        if hood > .5: sv(c, 'M-1.52 1.25 C-1.85 .2 -1.62 -1.75 0 -1.78 C1.62 -1.75 1.85 .2 1.52 1.25 Z'); fs(c, RED8, .13); fur8(c, 1.16, 1.47);
    face.setdefault('halo', False); head(c, x, y, r, **face)
    with At(c, x, y, r, face.get('tilt', 0)):
        if muff > .02: c.save(); disc(c, 0, 0, 1.03); c.clip(); c.rectangle(-1.2, .30, 2.4, 1.0); fs(c, '2F6FD0', .10); [curve(c, f'M-1.1 {.50 + .2 * i:.2f} C-.4 {.62 + .2 * i:.2f} .4 {.62 + .2 * i:.2f} 1.1 {.50 + .2 * i:.2f}', .05, '8FC0FF', .8) for i in range(3)]; c.restore()
        if frost > .02:
            R = random.Random(3)
            for i in range(24): a = R.uniform(0, 6.28); q = R.uniform(1.12, 1.5) if hood > .5 else R.uniform(.9, 1.1); disc(c, q * math.cos(a), q * math.sin(a), R.uniform(.03, .075)); fillc(c, (1, 1, 1), .9 * frost)
            for i in range(7): px = .28 + .19 * i; py = -.30 + .05 * abs(i - 3) * .3; sv(c, f'M{px - .035:.3f} {py:.3f} L{px + .035:.3f} {py:.3f} L{px:.3f} {py + .11 + .06 * (i % 3):.3f} Z'); fillc(c, (.92, .97, 1), frost)
def rarm8(c, a, h, r, bend=1):
    e = joint(*a, *h, r * 1.2, r * 1.15, bend); ink = inkk(); line(c, [a, e, h], r * .92, ink); line(c, [a, e, h], r * .70, Q(RED8)); d = math.atan2(h[1] - e[1], h[0] - e[0])
    with At(c, h[0], h[1], r, d): oval(c, .24, 0, .34, .30); fill_stroke(c, Q('27356F'), .10, ink); oval(c, .16, -.28, .17, .12, -.5); fill_stroke(c, Q('27356F'), .09, ink); rr(c, -.24, -.38, .24, .76, .10); fill_stroke(c, Q(FURC), .085, ink)
def rbust8(c, x, y, r, t=0.0, hands=None, bends=(1, -1), front=(True, True), shiver=0.0, hood=1.0, **face):
    """Him in the parka, waist up."""
    x += shiver * r * .022 * math.sin(t * 58); y += shiver * r * .012 * math.sin(t * 47 + 1); lw = r * .115; a = ((x - r * 1.10, y + r * 1.95), (x + r * 1.10, y + r * 1.95)); hands = hands or ((-1.2, 3.4), (1.2, 3.4)); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]
    for i in (0, 1):
        if H_[i] and not front[i]: rarm8(c, a[i], H_[i], r, bends[i])
    c.new_path(); c.move_to(x - r * 1.66, y + r * 9); c.curve_to(x - r * 1.74, y + r * 1.9, x - r * 1.30, y + r * 1.12, x, y + r * 1.0); c.curve_to(x + r * 1.30, y + r * 1.12, x + r * 1.74, y + r * 1.9, x + r * 1.66, y + r * 9); c.close_path(); fs(c, RED8, lw); ln(c, [(x, y + r * 1.4), (x, y + r * 9)], r * .11, inkk(), 1, 1); ln(c, [(x - r * 1.62, y + r * 3.3), (x + r * 1.62, y + r * 3.3)], r * .06, RED8D)
    for s in (-1, 1): rr(c, x + s * r * .86 - r * .40, y + r * 3.65, r * .80, r * .66, r * .12); fs(c, RED8D, lw * .7); rr(c, x + s * r * .86 - r * .44, y + r * 3.55, r * .88, r * .24, r * .08); fs(c, RED8, lw * .7)
    rr(c, x - r * 1.02, y + r * 2.20, r * .62, r * .42, r * .06); fs(c, 'FFF6E4', lw * .6); disc(c, x - r * .71, y + r * 2.41, r * .13); fl8(c, SUN)      # the patch: a sunrise, like on his cap
    rhead8(c, x, y, r, hood=hood, **face)
    for i in (0, 1):
        if H_[i] and front[i]: rarm8(c, a[i], H_[i], r, bends[i])
def red8(c, x, y, s, feet=None, hands=None, lean=0.0, crouch=0.0, facing=1, bends=None, lan=None, lanlit=1.0, back=False, **face):
    """Him in the parka from head to toe, on the bones of `hero`. lan: 0 or 1, the hand that carries the lantern. White boots, too big, like everybody's down there."""
    r = s * .165; w = s * .060; hip = (x - lean * s * .10, y - s * (.29 - crouch * .15)); sh = (hip[0] + math.sin(lean) * s * .25, hip[1] - math.cos(lean) * s * .25); hd = (sh[0] + math.sin(lean) * r * 1.1, sh[1] - r * .98); feet = feet or ((-.09, 0), (.09, 0)); hands = hands or ((-.20, .20), (.20, .20)); ink = inkk(); B = bends or (facing, facing)
    def arm(i):
        h = (sh[0] + hands[i][0] * s, sh[1] + hands[i][1] * s); a = (sh[0] + (-.05, .05)[i] * s, sh[1] + s * .055); e = joint(*a, *h, s * .14, s * .14, B[i])
        if lan == i: glow(c, h[0], h[1] + s * .14, s * .75, rgb('FFC25A'), .55 * lanlit); lantern(c, h[0], h[1] + s * .135, s * .22, lanlit); bow(c, h[0], h[1] + s * .035, s * .07, 0, .2, .9)
        line(c, [a, e, h], w * 2.1, ink); line(c, [a, e, h], w * 1.35, Q(RED8)); disc(c, *h, w * .92); fill_stroke(c, Q('27356F'), w * .40, ink)
    arm(0)
    for fx, fy in feet:
        f = (x + fx * s, y + fy * s - s * .04); k = joint(*hip, *f, s * .15, s * .15, -facing); line(c, [hip, k, f], w * 2.0, ink); line(c, [hip, k, f], w * 1.2, Q('27356F'))
        with At(c, x + fx * s, y + fy * s, s * .13, 0, facing): sv(c, 'M-.42 -.62 L.22 -.62 L.24 -.36 C.50 -.34 .66 -.24 .66 -.02 L-.44 -.02 Z'); fs(c, 'F4F6FA', .11); ln(c, [(-.40, -.16), (.62, -.16)], .05, 'B4BED2')
    q = lean * .4; c.save(); c.translate(*hip); c.rotate(q); c.new_path(); c.move_to(-s * .155, s * .055); c.curve_to(-s * .175, -s * .10, -s * .15, -s * .26, 0, -s * .275); c.curve_to(s * .15, -s * .26, s * .175, -s * .10, s * .155, s * .055); c.close_path(); fs(c, RED8, w * .42); ln(c, [(-s * .15, -s * .02), (s * .15, -s * .02)], w * .22, RED8D); c.restore()
    if back:
        with At(c, hd[0], hd[1], r): sv(c, 'M-1.52 1.0 C-1.75 .2 -1.52 -1.6 0 -1.62 C1.52 -1.6 1.75 .2 1.52 1.0 C1.0 1.4 -1.0 1.4 -1.52 1.0 Z'); fs(c, RED8, .13); curve(c, 'M0 -1.6 C-.05 -.6 .05 .4 0 1.25', .07, RED8D)
    else: rhead8(c, hd[0], hd[1], r, **face)
    arm(1); return dict(head=hd, shoulder=sh, hip=hip, r=r)

# ---------------- the bear ----------------
def bear8(c, x, y, s, t=0.0, pose='sit', shades=0.0, prop=None, look=(0, 0), mood='calm', lw=.020, talk=0.0):
    """A polar bear with opinions. pose: sit (facing us), tan (on a deck chair, reflector under the chin), walk, sleep, wave. prop: 'boot' (June's, as a hat), 'curtain'. x, y: ground; s: his height when he sits."""
    with At(c, x, y, s):
        ink = inkk(); F, D = 'FBFAF4', 'D5DDE8'
        def hd8(hx, hy, k=1.0, rot=0.0, snore=False):
            with At(c, hx, hy, k, rot):
                for e in (-1, 1): disc(c, e * .150, -.135, .056); fs(c, F, lw); disc(c, e * .150, -.135, .028); fl8(c, 'B9C4D6')
                sv(c, 'M0 -.195 C.13 -.195 .195 -.09 .19 .02 C.185 .11 .11 .165 0 .165 C-.11 .165 -.185 .11 -.19 .02 C-.195 -.09 -.13 -.195 0 -.195 Z'); fs(c, F, lw); oval(c, 0, .070, .095, .072); fl8(c, 'FFFFFF'); oval(c, 0, .030, .036, .025); fillc(c, ink)
                if talk > .1: oval(c, 0, .105, .028, .010 + .03 * talk); fillc(c, Q('8E2F3A'))
                else: curve(c, 'M-.035 .092 C-.018 .108 .0 .108 0 .085 C0 .108 .018 .108 .035 .092', .010, ink, 1, 1)
                for e in (-1, 1):
                    if snore: curve(c, f'M{e * .075 - .022} -.045 C{e * .075 - .01} -.03 {e * .075 + .01} -.03 {e * .075 + .022} -.045', .012, ink, 1, 1)
                    else: disc(c, e * .075 + look[0] * .012, -.045 + look[1] * .01, .0155); fillc(c, ink)
                if shades > .02: line(c, [(-.17, -.055), (.17, -.055)], .016, ink); [(rr(c, e * .078 - .062, -.098, .124, .085, .034), fs(c, '27305E', lw * .7), line(c, [(e * .078 - .03, -.045), (e * .078 - .005, -.08)], .012, (1, 1, 1), .8)) for e in (-1, 1)]
                if prop == 'boot':
                    with At(c, .02, -.155, .27, -.25): jboot8(c, 0, 0, 1.0)
        if pose in ('sit', 'wave'):
            for e in (-1, 1): oval(c, e * .21, -.055, .125, .062); fs(c, D, lw)
            sv(c, 'M-.29 -.02 C-.36 -.30 -.24 -.62 0 -.64 C.24 -.62 .36 -.30 .29 -.02 Z'); fs(c, F, lw); oval(c, 0, -.22, .17, .17); fl8(c, 'FFFFFF')
            for e in (-1, 1): oval(c, e * .20, -.040, .085, .075); fs(c, F, lw); oval(c, e * .20, -.036, .040, .036); fl8(c, 'A9B4C8')
            wv = .3 * math.sin(t * 7) if pose == 'wave' else 0
            for e in (-1, 1):
                if pose == 'wave' and e == 1: ln(c, [(.24, -.46), (.40, -.60), (.44 + .08 * wv, -.80)], .150, ink, 1, 1); ln(c, [(.24, -.46), (.40, -.60), (.44 + .08 * wv, -.80)], .112, F)
                else: ln(c, [(e * .25, -.46), (e * .33, -.30), (e * .22, -.18)], .150, ink, 1, 1); ln(c, [(e * .25, -.46), (e * .33, -.30), (e * .22, -.18)], .112, F)
            hd8(0, -.74, 1.15)
        elif pose == 'tan':      # a deck chair in the sun
            ln(c, [(-.42, 0), (.30, -.40)], .030, ink, 1, 1); ln(c, [(-.42, 0), (.30, -.40)], .014, 'D9A066'); ln(c, [(.42, 0), (-.10, -.22)], .030, ink, 1, 1); ln(c, [(.42, 0), (-.10, -.22)], .014, 'D9A066'); sv(c, 'M-.55 -.16 C-.30 -.10 -.05 -.14 .10 -.28 L.40 -.72 L.47 -.68 L.18 -.22 C0 -.02 -.30 -.02 -.56 -.08 Z'); fs(c, '5CCBDD', lw)
            sv(c, 'M-.62 -.26 C-.40 -.36 -.18 -.42 .02 -.50 C.16 -.62 .34 -.66 .40 -.52 C.42 -.36 .22 -.18 .02 -.13 C-.20 -.10 -.46 -.12 -.62 -.16 Z'); fs(c, F, lw); oval(c, -.64, -.23, .055, .085); fs(c, F, lw); oval(c, -.66, -.23, .025, .04); fl8(c, 'A9B4C8')
            hd8(.36, -.70, 1.0, .25); sv(c, 'M.02 -.46 L.30 -.40 L.34 -.52 L.10 -.62 Z'); fs(c, 'E9F1FF', lw); ln(c, [(.18, -.50), (.20, -.41)], .012, ink, .5, 1); ln(c, [(.22, -.30), (.10, -.40), (.12, -.46)], .110, ink, 1, 1); ln(c, [(.22, -.30), (.10, -.40), (.12, -.46)], .078, F)
        elif pose == 'sleep':
            br = 1 + .03 * math.sin(t * 1.6); sv(c, f'M-.62 0 C-.70 {-.34 * br:.3f} -.30 {-.50 * br:.3f} .06 {-.44 * br:.3f} C.40 {-.40 * br:.3f} .62 -.24 .60 0 Z'); fs(c, F, lw); hd8(.46, -.13, 1.0, .1, True); oval(c, .20, -.03, .13, .05); fs(c, F, lw)
        else:                    # walk, to the right
            ph = t * 4.2
            for k, hx in ((0, -.30), (math.pi, .22)): f = hx + .10 * math.cos(ph + k + 1.6); ln(c, [(hx, -.30), (f, -.05 - .05 * max(0, math.sin(ph + k + 1.6)))], .150, ink, 1, 1); ln(c, [(hx, -.30), (f, -.05 - .05 * max(0, math.sin(ph + k + 1.6)))], .112, D)
            sv(c, 'M-.46 -.34 C-.48 -.56 -.24 -.64 0 -.62 C.20 -.62 .34 -.66 .46 -.60 C.60 -.52 .56 -.38 .42 -.34 C.30 -.22 -.30 -.18 -.46 -.34 Z'); fs(c, F, lw)
            for k, hx in ((math.pi, -.34), (0, .30)): f = hx + .10 * math.cos(ph + k); ln(c, [(hx, -.32), (f, -.05 - .05 * max(0, math.sin(ph + k)))], .160, ink, 1, 1); ln(c, [(hx, -.32), (f, -.05 - .05 * max(0, math.sin(ph + k)))], .120, F)
            sv(c, 'M-.44 -.42 L-.30 -.24 L.26 -.24 L.40 -.40 C.2 -.5 -.2 -.5 -.44 -.42 Z'); fl8(c, F); hd8(.60, -.56 + .015 * math.sin(ph * 2), .92, .1)

# ---------------- pilot, and forty people ----------------
def pilot8(c, x, y, r, t=0.0, shades=0.0, hands=None, bends=(1, -1), front=(True, True), **face):
    """The pilot: moustache, headset, flight jacket."""
    lw = r * .115; a = ((x - r * .95, y + r * 1.85), (x + r * .95, y + r * 1.85)); hands = hands or (None, None); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]; ink = inkk(); sk = 'F0B98E'
    def arm(i): e = joint(*a[i], *H_[i], r * 1.2, r * 1.15, bends[i]); line(c, [a[i], e, H_[i]], r * .70, ink); line(c, [a[i], e, H_[i]], r * .50, Q('7A5A3C')); disc(c, *H_[i], r * .30); fill_stroke(c, Q(sk), lw * .8, ink)
    for i in (0, 1): arm(i) if H_[i] and not front[i] else None
    c.new_path(); c.move_to(x - r * 1.32, y + r * 9); c.curve_to(x - r * 1.38, y + r * 1.9, x - r * 1.10, y + r * 1.16, x, y + r * 1.02); c.curve_to(x + r * 1.10, y + r * 1.16, x + r * 1.38, y + r * 1.9, x + r * 1.32, y + r * 9); c.close_path(); fs(c, '7A5A3C', lw); ln(c, [(x, y + r * 1.4), (x, y + r * 9)], r * .10, ink, 1, 1)
    sv(c, f'M{x - r * .95:.1f} {y + r * 1.15:.1f} C{x - r * .5:.1f} {y + r * 1.9:.1f} {x + r * .5:.1f} {y + r * 1.9:.1f} {x + r * .95:.1f} {y + r * 1.15:.1f} C{x + r * .5:.1f} {y + r * .85:.1f} {x - r * .5:.1f} {y + r * .85:.1f} {x - r * .95:.1f} {y + r * 1.15:.1f} Z'); fs(c, 'F0E2C4', lw)
    FEATSKIN[0] = Q(sk)
    with At(c, x, y, r, face.pop('tilt', 0)):
        for s in (-1, 1): disc(c, s * .98, .1, .17); fill_stroke(c, Q(sk), .09, ink)
        disc(c, 0, 0, 1); fill_stroke(c, Q(sk), .115, ink); feat8(c, brow='6A4A30', **{k: v for k, v in face.items() if k in ('mood', 'look', 'blink', 'talk')})
        lx = face.get('look', (0, 0))[0] * .1; sv(c, f'M{lx:.3f} .33 C{lx + .16:.3f} .22 {lx + .42:.3f} .28 {lx + .55:.3f} .46 C{lx + .36:.3f} .52 {lx + .14:.3f} .50 {lx:.3f} .42 C{lx - .14:.3f} .50 {lx - .36:.3f} .52 {lx - .55:.3f} .46 C{lx - .42:.3f} .28 {lx - .16:.3f} .22 {lx:.3f} .33 Z'); fs(c, '6A4A30', .07)
        sv(c, 'M-1.04 -.12 C-1.12 -.95 -.6 -1.28 0 -1.28 C.6 -1.28 1.12 -.95 1.04 -.12 C.7 -.42 -.7 -.42 -1.04 -.12 Z'); fs(c, '27356F', .11); sv(c, 'M-1.10 -.10 C-.6 -.44 .6 -.44 1.10 -.10 C.95 .04 .5 -.12 0 -.12 C-.5 -.12 -.95 .04 -1.10 -.10 Z'); fs(c, '1C2650', .09); text(c, 'FLY', 0, -.62, .36, Q('FFC23D'))
        c.new_path(); c.arc(0, -.05, 1.24, math.pi * 1.06, math.pi * 1.94); c.set_line_width(.17); c.set_source_rgb(*ink); c.stroke(); c.new_path(); c.arc(0, -.05, 1.24, math.pi * 1.06, math.pi * 1.94); c.set_line_width(.08); c.set_source_rgb(*Q('8C94B4')); c.stroke()
        for s in (-1, 1): rr(c, s * 1.10 - .15, -.22, .30, .56, .13); fill_stroke(c, Q('6FC48A'), .09, ink)
        if shades > .02: yy = lerp(-.75, .05, shades); line(c, [(-.9, yy - .04), (.9, yy - .04)], .08, ink); [(rr(c, s * .38 - .32, yy - .2, .64, .44, .18), fill_stroke(c, Q('1C2036'), .09, ink), line(c, [(s * .38 - .14, yy + .08), (s * .38, yy - .10)], .06, (1, .9, .6), .9)) for s in (-1, 1)]
    for i in (0, 1): arm(i) if H_[i] and front[i] else None
def crowd8(c, x, y, w, n=40, seed=2, rows=4, t=0.0):
    """Forty people in red parkas on one photo; x, y: middle of the front row; w: width."""
    R = random.Random(seed); per = n // rows; SK = ('F0B98E', 'BE7F56', 'E2A070', '8E5C40', 'F6CDA8', 'C98A5B'); HC = ('3A2338', '6A4A30', 'D9A24A', '2A2438', 'B4512E', 'C9C4D0')
    for j in range(rows):
        for i in range(per):
            px = x + (i - (per - 1) / 2) * w / per + (w / per * .5 if j % 2 else 0) - w / per * .25; py = y - (rows - 1 - j) * w * .062; r = w / per * .30
            c.new_path(); c.move_to(px - r * 1.55, py + r * 3.4); c.curve_to(px - r * 1.6, py + r * .9, px - r, py + r * .7, px, py + r * .7); c.curve_to(px + r, py + r * .7, px + r * 1.6, py + r * .9, px + r * 1.55, py + r * 3.4); c.close_path(); fs(c, RED8, r * .16); disc(c, px, py, r); fs(c, R.choice(SK), r * .16); k = R.randrange(3)
            c.new_path(); c.arc(px, py, r * 1.03, math.pi * 1.02, math.pi * 1.98); c.close_path(); fs(c, R.choice(HC) if k else R.choice(('4F8FE0', 'FFC23D', '6FC48A')), r * .14)
            for s in (-1, 1): disc(c, px + s * r * .36, py + r * .10, r * .12); fillc(c, INK)
            c.new_path(); c.arc(px, py + r * .30, r * .30, math.pi * .15, math.pi * .85); c.set_line_width(r * .13); c.set_source_rgb(*INK); c.stroke()

# ---------------- the sunflower ----------------
def fhead8(c, x, y, r, d=0.0, t=0.0, bloom=1.0, droop=0.0, up=0.0, glow_=0.0, lw=.075):
    """The flower's face. d: where it looks, -1 left, 0 at us, 1 right; bloom 0 bud .. 1 open."""
    a = clamp(d, -1, 1) * 1.05; sx = max(.34, math.cos(a)); off = math.sin(a); ink = inkk()
    with At(c, x, y, r, off * .10 + droop * .5):
        n = 17
        for ring, (L_, col) in enumerate(((1.0, 'F2A31E'), (.90, 'FFC83A'))):
            for i in range(n):
                b = 2 * math.pi * (i + .5 * ring) / n; wob = .03 * math.sin(t * 2.2 + i * 1.7); q = (.52 + (.48 + wob) * bloom) * L_; ca, sa = math.cos(b), math.sin(b); tip = (ca * q * sx * 1.02 - off * .10, sa * q); w = .135 * (.45 + .55 * bloom); base = .40; l_ = ((ca * base - sa * w) * sx, sa * base + ca * w); r_ = ((ca * base + sa * w) * sx, sa * base - ca * w); m1 = ((ca * (base + q) * .52 - sa * w * 1.15) * sx, sa * (base + q) * .52 + ca * w * 1.15); m2 = ((ca * (base + q) * .52 + sa * w * 1.15) * sx, sa * (base + q) * .52 - ca * w * 1.15)
                c.new_path(); c.move_to(*l_); c.curve_to(*m1, *tip, *tip); c.curve_to(*tip, *m2, *r_); c.close_path(); fs(c, mix(rgb(col), rgb('FFE07A'), .5 * glow_), lw * .8)
        c.save(); c.translate(off * .13, 0); c.scale(sx, 1); disc(c, 0, 0, .47); c.restore(); fs(c, '7A4426', lw); c.save(); c.translate(off * .17, 0); c.scale(sx, 1); disc(c, 0, 0, .33); c.restore(); fl8(c, '5A2E1C')
        R = random.Random(6)
        for i in range(26): q = .42 * math.sqrt(R.random()); b = i * 2.4; oval(c, off * .16 + q * math.cos(b) * sx, q * math.sin(b), .026 * sx + .006, .026); fl8(c, 'B9743C')
def flower8(c, x, y, s, grow=1.0, d=0.0, t=0.0, can=True, tie=None, droop=0.0, bloom=None, ribbon=0.0, glow_=0.0, lw=.016, word='SOUP', wind=0.0):
    """A sunflower in a soup can. x, y: where the can stands; s: height of the whole thing when it is grown. grow 0..1; d: where it looks; tie: a point (in the picture) the ribbon runs to; ribbon: a bow on the can.
    Returns where the ribbon is tied to the stem."""
    g = clamp(grow); H_ = .30 + .58 * ease(g); bend = d * (.10 * ease((g - .25) / .5)) + .03 * math.sin(t * 1.3) + wind * .08; ty = -.20 - H_ * (1 - .25 * droop); hx, hy = bend + droop * .16, ty + droop * .10; b = clamp((g - .45) / .4) if bloom is None else bloom; knot = (lerp(0, bend, .45), -.20 - H_ * .52)
    with At(c, x, y, s):
        ink = inkk()
        if g > .02:
            for w, q in ((.052, ink), (.028, Q('5FA84A'))): c.new_path(); c.move_to(0, -.18); c.curve_to(0, -.20 - H_ * .4, bend * .5, -.20 - H_ * .75, hx, hy); c.set_line_width(w * (.6 + .4 * g)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*q); c.stroke()
            for k, (v, L_) in enumerate(((.30, .20), (.48, .18), (.68, .13))):
                if g < .12 + .22 * k: continue
                kk = ease((g - .12 - .22 * k) / .2); e = -1 if k % 2 else 1; px, py = lerp(0, bend, v) * .8, -.20 - H_ * v; dr = .05 * droop + .008 * math.sin(t * 1.7 + k)
                with At(c, px, py, L_ * kk, e * (.10 + dr * 4), e): sv(c, 'M0 0 C.18 -.52 .72 -.62 1.05 -.18 C.82 .22 .30 .30 0 0 Z'); fs(c, '6FBF58', lw / max(.05, L_ * kk)); curve(c, 'M.05 -.02 C.35 -.18 .65 -.24 .95 -.18', .05, '3F7A38')
            if g > .35:
                with At(c, hx, hy, .20 * ease((g - .35) / .5) + .02, 0): fhead8(c, 0, -.12, 1.0, d, t, b, droop, 0, glow_)
            else: disc(c, hx, hy, .030); fs(c, '8FD06A', lw * .7)
        if can:
            rr(c, -.115, -.225, .23, .225, .022); fs(c, 'D9DEEA', lw); c.save(); rr(c, -.115, -.225, .23, .225, .022); c.clip(); c.rectangle(-.2, -.185, .4, .145); fl8(c, 'E23B3B'); c.rectangle(-.2, -.112, .4, .072); fl8(c, 'FFF6E4'); c.restore(); rr(c, -.115, -.225, .23, .225, .022); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); text(c, word, 0, -.126, .050, Q('FFF6E4', max(.7, AMB[0]))); disc(c, 0, -.075, .020); fl8(c, 'E23B3B')
            if g > .02: oval(c, 0, -.222, .100, .018); fl8(c, '8FC4E8');
    kx, ky = x + knot[0] * s, y + knot[1] * s
    if tie: P = sagline((kx, ky), tie, 6 + .04 * abs(tie[0] - kx)); line(c, P, s * .030, inkk()); line(c, P, s * .018, Q('F0283C', max(.75, AMB[0]))); bow(c, kx, ky, s * .10, t, .15, max(.8, AMB[0]))
    elif ribbon > .02: bow(c, x, y - s * .185, s * .22 * ribbon, t, .15, max(.8, AMB[0]))
    return kx, ky
