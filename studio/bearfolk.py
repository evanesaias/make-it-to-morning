"""Who is in Long 13 besides him: a black bear who sleeps through the winter (`bear13`: rolled up in a nest, breathing, with a hotel sleep mask if one likes; `bhead13`: only her head, from near; `bwalk13`: on her feet in April, in a bathrobe), her three cubs (`cub13`: new, smaller than a can of soup; `cubw13`: in April, on four legs; `hum13`: the notes they hum),
Barb who runs the place (`barb13`, `bbarb13`), the man from the wildlife office (`branger13`), a cannon with its crew (`gun13`, `crew13`), people who work at night (`nightwork13`), hotel pillows (`pillow13`, `pile13`), a pair of slippers, a print of a foot that is not quite a foot (`print13`). Use after `import widescreen`."""
import sys
from snowinn import *
FUR, FURL, FURD, MUZ, EARIN = '43313C', '5E4650', '2C1F2A', 'D2A06C', '8E6A62'
# ---------------- pillows, slippers, prints ----------------
def pillow13(c, x, y, s, rot=0.0, col='FFFDF6', logo=True, sq=1.0, lw=.045):
    with At(c, x, y, s, rot, 1, s * sq):
        sv(c, 'M-.50 -.26 C-.36 -.34 .36 -.34 .50 -.26 C.58 -.12 .58 .12 .50 .26 C.36 .34 -.36 .34 -.50 .26 C-.58 .12 -.58 -.12 -.50 -.26 Z'); fs(c, col, lw); curve(c, 'M-.40 .17 C-.20 .23 .20 .23 .40 .17', .022, 'B9C3E4', .9); [curve(c, f'M{k * .47} -.23 C{k * .40} -.18 {k * .37} -.16 {k * .33} -.15', .020, 'B9C3E4', .9) for k in (-1, 1)]
        if logo: line(c, [(-.10, .07), (.10, -.07)], .030, Q('E8503E'), .85); line(c, [(.10, .07), (-.10, -.07)], .030, Q('2E8C7E'), .85)
def _pilepos(n=40, w=900, seed=6):
    """Forty places for forty pillows, a heap: (x, y, rot), the last one is the top one."""
    R = random.Random(seed); out = []; row = 0; left = n; k = 11
    while left > 0:
        m = min(left, max(1, k)); [out.append(((i - (m - 1) / 2) * w / 11.2 + R.uniform(-14, 14), -row * 40 + R.uniform(-8, 8), R.uniform(-.34, .34))) for i in range(m)]; left -= m; row += 1; k -= 1 if row % 2 else 2
    return out
PILE = _pilepos()
def pile13(c, x, y, n=40, s=1.0, size=150, gone=None, who=None, at=None):
    """A heap of n pillows whose foot is at (x, y). who: drawn between them, after pillow number `at`."""
    for i, (px, py, r) in enumerate(PILE[:n]):
        if at is not None and i == at and who: who(c)
        if gone and gone(i): continue
        pillow13(c, x + px * s, y + py * s, size * s, r)
    if at is None and who: who(c)
def slipper13(c, x, y, s, rot=0.0, face=1, col='E8503E'):
    with At(c, x, y, s, rot, face): sv(c, 'M-.50 .10 C-.52 -.04 -.40 -.10 -.24 -.10 C-.06 -.10 -.02 -.24 .16 -.26 C.40 -.27 .54 -.12 .52 .08 C.50 .16 -.48 .17 -.50 .10 Z'); fs(c, col, .055); curve(c, 'M-.46 .07 C-.20 .10 .20 .10 .48 .06', .05, 'FFF6E6'); disc(c, .22, -.11, .075); fs(c, 'FFF6E6', .035)
def slippers13(c, x, y, s): slipper13(c, x - s * .16, y - s * .10, s * .92); slipper13(c, x + s * .10, y + s * .06, s)
def print13(c, x, y, s, rot=0.0, side=1, col=None, a=1.0, claws=.55):
    """Five toes, a ball and a heel: a bare foot, one thinks. The claws are only small dots, and the big toe is on the wrong side."""
    q = col or mix(Q('C9A66E'), INK, .12)
    with At(c, x, y, s, rot, side):
        sv(c, 'M-.27 -.12 C-.32 -.30 .30 -.34 .30 -.10 C.31 .10 .20 .20 .17 .40 C.15 .62 -.13 .64 -.17 .42 C-.20 .22 -.24 .08 -.27 -.12 Z'); fillc(c, q, a)
        for i, (tx, ty, r) in enumerate(((-.29, -.30, .072), (-.16, -.41, .082), (.0, -.45, .088), (.16, -.42, .092), (.31, -.32, .108))):
            oval(c, tx, ty, r, r * 1.15); fillc(c, q, a)
            if claws > .05: disc(c, tx * 1.10, ty - r * 1.75, .020); fillc(c, q, a * claws)
# ---------------- the bear, asleep ----------------
def _ear(c, x, y, r, lw, rot=0.0):
    with At(c, x, y, 1, rot): disc(c, 0, 0, r); fs(c, FUR, lw); disc(c, 0, r * .14, r * .54); fl8(c, EARIN)
def bhead13(c, x, y, r, t=0.0, tilt=0.0, sleep=1.0, mask=0.0, talk=0.0, look=(0, 0), happy=1.0, lw=.075, blink=0.0, breathe=0.0, wet=1.0):
    """Her head from the front. sleep: 1 eyes shut, 0 awake, .5 very sleepy. mask: the sleep mask of the hotel."""
    with At(c, x, y, r, tilt):
        for s in (-1, 1): _ear(c, s * .74, -.70, .31, lw)
        sv(c, 'M0 -1.0 C.62 -1.02 1.04 -.58 1.06 .02 C1.12 .40 .92 .78 .52 .90 C.20 .99 -.20 .99 -.52 .90 C-.92 .78 -1.12 .40 -1.06 .02 C-1.04 -.58 -.62 -1.02 0 -1.0 Z'); fs(c, FUR, lw)
        c.save(); sv(c, 'M0 -1.0 C.62 -1.02 1.04 -.58 1.06 .02 C1.12 .40 .92 .78 .52 .90 C.20 .99 -.20 .99 -.52 .90 C-.92 .78 -1.12 .40 -1.06 .02 C-1.04 -.58 -.62 -1.02 0 -1.0 Z'); c.clip(); oval(c, -.42, -.52, .60, .42, -.5); fl8(c, FURL, .55); oval(c, .30, .98, 1.1, .34); fl8(c, FURD, .55); c.restore()
        for s in (-1, 1): sv(c, f'M{s * 1.04} .20 L{s * 1.20} .30 L{s * 1.03} .38 L{s * 1.15} .52 L{s * .97} .56 Z'); fl8(c, FUR); curve(c, f'M{s * 1.05} .18 L{s * 1.20} .30 L{s * 1.05} .37 L{s * 1.15} .52 L{s * .97} .57', lw * .9, '161832')
        lx, ly = look[0] * .10, look[1] * .08; b = .02 * breathe
        oval(c, lx, .40 + ly + b, .50, .40); fs(c, MUZ, lw * .8); oval(c, lx - .12, .27 + ly + b, .22, .13, -.3); fl8(c, 'EBC592', .8)
        oval(c, lx, .17 + ly + b, .19, .125); fs(c, '241A26', lw * .5); oval(c, lx - .06, .13 + ly + b, .06, .035, -.3); fillc(c, (1, 1, 1), .65 * wet)
        curve(c, f'M{lx} {.29 + ly + b} L{lx} {.45 + ly + b}', lw * .62, '3A2430')
        if talk > .06: oval(c, lx, .56 + ly + b, .15 + .05 * talk, .05 + .15 * talk); fs(c, '6A1F30', lw * .6)
        else: curve(c, f'M{lx - .20} {.47 + ly + b} C{lx - .14} {.58 + ly + b} {lx - .04} {.56 + ly + b} {lx} {.45 + ly + b} C{lx + .04} {.56 + ly + b} {lx + .14} {.58 + ly + b} {lx + .20} {.47 + ly + b}', lw * .62, '3A2430')
        for s in (-1, 1):
            ex, ey = s * .44 + lx * .6, -.10 + ly * .6; oval(c, s * .70, .22, .15, .09); fl8(c, 'E07A8A', .42)
            if sleep > .8 or blink > .6: c.new_path(); c.arc(ex, ey - .05, .17, math.pi * .14, math.pi * .86); c.set_source_rgb(*mix(Q('F0D2B0'), inkk(), .10)); c.set_line_width(lw * .62); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); [line(c, [(ex + .17 * math.cos(a), ey - .05 + .17 * math.sin(a)), (ex + .24 * math.cos(a), ey - .05 + .24 * math.sin(a))], lw * .40, mix(Q('F0D2B0'), inkk(), .10)) for a in (math.pi * .5 - s * .75, math.pi * .5 - s * .35)]
            else:
                disc(c, ex, ey, .155); fillc(c, '120C16'); disc(c, ex, ey, .125); fillc(c, Q('5A3420')); disc(c, ex + lx * .3, ey, .080); fillc(c, '120C16'); disc(c, ex + .05, ey - .06, .040); fillc(c, (1, 1, 1))
                if sleep > .1: c.save(); disc(c, ex, ey, .175); c.clip(); c.rectangle(ex - .2, ey - .2, .4, .36 * sleep); fl8(c, FUR); c.restore(); line(c, [(ex - .15, ey - .19 + .36 * sleep), (ex + .15, ey - .19 + .36 * sleep)], lw * .6, inkk())
        if mask > .02:
            k = mask; curve(c, 'M-1.03 -.22 C-.6 -.34 .6 -.34 1.03 -.22', .10, 'C23A34'); sv(c, 'M-.80 -.26 C-.70 -.42 .70 -.42 .80 -.26 C.86 .00 .70 .14 .42 .13 C.22 .12 .12 .02 0 .02 C-.12 .02 -.22 .12 -.42 .13 C-.70 .14 -.86 .00 -.80 -.26 Z'); fs(c, 'E8503E', lw * .75, None); text(c, 'Z', -.44, .02, .30, Q('FFF6E6')); text(c, 'Z', .46, .02, .30, Q('FFF6E6')); curve(c, 'M-.62 -.27 C-.4 -.33 -.1 -.34 .1 -.33', .035, 'FFFFFF', .45)
def bear13(c, x, y, s, t=0.0, beat=0.0, mask=1.0, cubs=0, hums=0.0, robe=True, face=1, arm=0.0, pop_=(1, 1, 1), nums=None, yawn=0.0, roll=0.0, lw=.022, breath=None):
    """She lies rolled up; (x, y) is the ground under her, s: half of her length. She breathes once in a while (breath: a function of t, else slowly), beat: 0..1 her heart. cubs: how many lie at her belly. nums: how many numbers stand over the heads."""
    b = (math.sin(t * 2 * math.pi / 7.5) if breath is None else breath(t)); k = 1 + .022 * b + .006 * beat; out = {}
    with At(c, x, y, s, 0, face):
        oval(c, 0, .02, 1.12, .10); fillc(c, (.05, .02, .08), .35)
        with At(c, 0, 0, 1, 0, 1, k):
            BODY = 'M-.90 .02 C-1.06 -.26 -.96 -.64 -.62 -.84 C-.26 -1.06 .34 -1.10 .70 -.84 C1.02 -.60 1.14 -.20 .98 .02 Z'; sv(c, BODY); fs(c, FUR, lw); c.save(); sv(c, BODY); c.clip(); oval(c, -.10, -.92, .72, .24, -.05); fl8(c, FURL, .60); oval(c, .10, .06, 1.0, .20); fl8(c, FURD, .60); [curve(c, f'M{a} {q} L{a + .035} {q + .06} L{a + .075} {q + .005}', .013, FURD, .9) for a, q in ((-.30, -.74), (.05, -.80), (.34, -.62), (.62, -.70), (.12, -.54), (.76, -.46), (-.06, -.62))]; c.restore()
            [curve(c, f'M{a} {q} L{a + d * .5} {q - .055} L{a + d} {q + e}', lw * .9, '161832') or (sv(c, f'M{a} {q + .02} L{a + d * .5} {q - .045} L{a + d} {q + e + .02} Z'), fl8(c, FUR)) for a, q, d, e in ((-.42, -.935, .08, -.02), (.10, -1.030, .08, .004), (.56, -.925, .08, .05), (.93, -.50, .05, .08))]
        if robe: sv(c, f'M.34 {-1.02 * k} C.66 {-1.02 * k} 1.10 {-.70 * k} 1.10 {-.12} C1.04 .02 .74 .02 .60 -.06 C.62 -.36 .52 -.72 .34 {-1.02 * k} Z'); fs(c, 'F3EFE6', lw); curve(c, f'M.42 {-.96 * k} C.60 -.68 .70 -.36 .68 -.04', .040, '2E8C7E'); [curve(c, f'M{.80 + .10 * i} {-.76 + .16 * i} C{.86 + .07 * i} -.5 {.88 + .06 * i} -.3 {.86 + .06 * i} -.08', .014, 'C9C3D6', .9) for i in range(3)]; line(c, [(.86, -.44), (.96, -.54)], .024, Q('E8503E')); line(c, [(.96, -.44), (.86, -.54)], .024, Q('2E8C7E'))
        # hind foot, sole to us: the print from the kitchen
        oval(c, .50, -.26, .34, .28, -.2); fs(c, FUR, lw); oval(c, .44, -.34, .20, .12, -.4); fl8(c, FURL, .5)
        with At(c, .36, -.10, 1, -.32): oval(c, 0, 0, .125, .17); fs(c, FUR, lw); sv(c, 'M-.075 -.02 C-.09 -.07 .09 -.08 .085 -.02 C.085 .03 .06 .06 .05 .11 C.04 .15 -.04 .15 -.05 .11 C-.06 .06 -.07 .03 -.075 -.02 Z'); fl8(c, 'B98468'); [(oval(c, a, q, .021, .024), fl8(c, 'B98468')) for a, q in ((-.082, -.075), (-.045, -.108), (0, -.120), (.046, -.110), (.086, -.080))]
        for i in range(cubs):      # three beans in a row
            px, py, ro = ((-.13, -.115, .10), (.045, -.10, -.08), (.215, -.125, .14))[i]; q = pop_[i]
            if q > .02: cub13(c, px, py, .175 * q, t + i * 1.7, ro, hum=hums, lw=.08)
            out[i] = (x + face * s * px, y + s * py)
        # front arm round them, and the head on it
        ax = .02 * math.sin(t * .9) - .05 * arm; line(c, [(-.42, -.40), (-.62, -.16), (-.30 + ax, -.05)], .22 + lw * 2, inkk()); line(c, [(-.42, -.40), (-.62, -.16), (-.30 + ax, -.05)], .22, Q(FUR)); [(line(c, [(-.24 + ax, -.10 + .045 * i), (-.17 + ax, -.095 + .045 * i)], .030, inkk()), line(c, [(-.235 + ax, -.10 + .045 * i), (-.18 + ax, -.095 + .045 * i)], .014, Q('F0E2CE'))) for i in range(3)]
        pillow13(c, -.86, -.07, .74, .06, lw=.030); bhead13(c, -.72, -.36 - .012 * b, .335, t, -.20 + .04 * roll, 1.0, mask, talk=yawn, lw=.070, breathe=b)
        out['head'] = (x - face * s * .72, y - s * .36)
    if nums:
        for i, (px, py) in enumerate(((x - face * s * .72, y - s * .98), *[(out[j][0], out[j][1] - s * .26) for j in range(cubs)])):
            if i < nums: num13(c, i + 1, px, py, s * (.13 if i else .20))
    return out
def num13(c, n, x, y, r, k=1.0, col='FFC23D'):
    if k > .02:
        with At(c, x, y, r * k): disc(c, 0, .08, 1); fillc(c, (0, 0, .05), .35); disc(c, 0, 0, 1); fill_stroke(c, rgb(col), .18, INK); text(c, str(n), 0, .47, 1.35, INK)
# ---------------- cubs ----------------
def cub13(c, x, y, s, t=0.0, rot=0.0, hum=0.0, lw=.055, yawn=0.0, face=1, blanket=False):
    """Hours old: a bean with ears, blind, s long. hum: 0..1 it hums."""
    b = math.sin(t * 2.6) * .025; w = .012 * math.sin(t * 38) * hum
    with At(c, x, y, s, rot, face, s * (1 + b)):
        oval(c, .40, .18, .10, .06, .3); fs(c, '8A6670', lw * .8); oval(c, .10, .24, .10, .055, -.1); fs(c, '8A6670', lw * .8); sv(c, 'M-.10 -.27 C.24 -.36 .54 -.20 .54 .06 C.54 .26 .30 .30 0 .28 Z'); fs(c, '7A5763', lw); oval(c, .22, -.18, .20, .07, .2); fl8(c, '96727C', .8)
        for s_ in (-1, 1): disc(c, -.24 + s_ * .17, -.27, .085); fs(c, '7A5763', lw * .8)
        disc(c, -.24 + w, -.04, .27); fs(c, '7A5763', lw); oval(c, -.33 + w, .055, .145, .11); fs(c, 'E3B59A', lw * .7); oval(c, -.37 + w, -.005, .052, .036); fillc(c, '2A1C28'); [(c.new_path(), c.arc(-.24 + s_ * .11 + w, -.085, .055, math.pi * .12, math.pi * .88), c.set_source_rgb(*Q('F2D8C8')), c.set_line_width(lw * .62), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for s_ in (-1, 1)]
        if yawn > .05: oval(c, -.35, .115, .045 + .02 * yawn, .02 + .06 * yawn); fs(c, '7A2A3A', lw * .5)
        else: c.new_path(); c.arc(-.36 + w, .075, .045, math.pi * .15, math.pi * .85); c.set_source_rgb(*Q('5A3440')); c.set_line_width(lw * .55); c.stroke()
        oval(c, -.12, .20, .09, .055, .3); fs(c, '8A6670', lw * .8)
def hum13(c, x, y, t, t0, t1, size=54, col='FFE08A', seed=0, n=3):
    """The hum as small notes that rise."""
    if not t0 <= t < t1 + 1.0: return
    for i in range(n * 4):
        a = t0 + i * .42 + seed * .13
        if a > t1 or not a <= t < a + 1.4: continue
        u = (t - a) / 1.4; px = x + 60 * math.sin(i * 2.4 + seed) + 22 * math.sin(u * 5 + i); py = y - 150 * u; k = min(1, u * 6) * (1 - ease((u - .6) / .4)); text(c, 'mm', px, py, size * (.8 + .3 * u), mix(rgb(col), INK, 1 - k) if k < .1 else rgb(col), stroke=size * .10) if k > .15 else None
def cubw13(c, x, y, s, t=0.0, face=1, walk=1.0, carry=None, ph=0.0, look=0.0, sit=False):
    """Three months later: a ball of black wool on four legs, s high."""
    p = t * 9 * walk + ph; lw = .042; bob = .02 * abs(math.sin(p))
    with At(c, x, y, s, 0, face):
        for i, (lx, k) in enumerate(((-.34, .5), (.22, .5), (-.22, 0), (.34, 0))): a = .10 * math.sin(p + (0 if i in (0, 3) else math.pi)) * (1 if walk else 0); line(c, [(lx, -.34), (lx + a, -.07)], .17 + lw * 2, inkk()); line(c, [(lx, -.34), (lx + a, -.07)], .17, mix(Q(FUR), inkk(), k * .5)); oval(c, lx + a + .02, -.05, .10, .06); fs(c, FURL, lw * .8)
        oval(c, -.02, -.46 - bob, .52, .30); fs(c, FUR, lw); oval(c, -.12, -.60 - bob, .30, .11, -.1); fl8(c, FURL, .6)
        with At(c, .44, -.70 - bob, 1, .06 * math.sin(p) + look): bhead13(c, 0, 0, .32, t, 0, 0, lw=.085, look=(.7, .1), blink=bl_(t, ph))
        if carry: carry(c, .66, -.46 - bob)
def bl_(t, s=0.0): return 1.0 if (t + s) % 3.3 < .12 else 0.0
def bwalk13(c, x, y, s, t=0.0, face=1, walk=1.0, robe=True, mask=True, sleep=.45, yawn=0.0, slipper=True):
    """She, on four legs, s high at the shoulder, half asleep, in a bathrobe of the hotel."""
    p = t * 3.6 * walk; lw = .020; bob = .015 * math.sin(p * 2)
    with At(c, x, y, s, 0, face):
        oval(c, 0, .01, .95, .06); fillc(c, (.05, .02, .08), .25)
        def leg(lx, ph, k, sl=False):
            a = .13 * math.sin(p + ph) * (1 if walk else 0); up = .05 * max(0, math.cos(p + ph)) * (1 if walk else 0); line(c, [(lx, -.46), (lx + a * .5, -.24), (lx + a, -.08 - up)], .21 + lw * 2, inkk()); line(c, [(lx, -.46), (lx + a * .5, -.24), (lx + a, -.08 - up)], .21, mix(Q(FUR), inkk(), k)); oval(c, lx + a + .04, -.06 - up, .145, .068); fs(c, FUR, lw)
            if sl: slipper13(c, lx + a + .05, -.065 - up, .36, 0, 1)
            else: [line(c, [(lx + a + .12 + .03 * i, -.055 - up + .012 * i), (lx + a + .175 + .02 * i, -.045 - up + .014 * i)], .016, Q('F0E2CE')) for i in range(2)]
        leg(-.52, 0, .4); leg(.44, math.pi, .4)
        sv(c, f'M-.84 {-.40 + bob} C-1.00 -.86 -.62 -1.12 -.20 -1.08 C.10 -1.12 .44 -1.14 .66 -.92 C.86 -.70 .74 -.36 .50 -.32 C.10 -.24 -.50 -.24 -.84 {-.40 + bob} Z'); fs(c, FUR, lw); oval(c, -.92, -.66, .085, .07); fs(c, FUR, lw)
        if robe: sv(c, f'M-.90 {-.50 + bob} C-.98 -.92 -.62 -1.17 -.20 -1.13 C.06 -1.16 .30 -1.16 .42 -1.10 C.34 -.86 .34 -.60 .44 -.36 C.10 -.26 -.50 -.26 -.94 -.30 C-.93 -.40 -.92 -.44 -.90 {-.50 + bob} Z'); fs(c, 'F3EFE6', lw); curve(c, 'M.40 -1.09 C.32 -.86 .32 -.60 .42 -.37', .045, '2E8C7E'); curve(c, f'M-.92 -.33 C-.50 -.29 .10 -.29 .42 -.38', .030, '2E8C7E'); [curve(c, f'M{-.62 + .24 * i} -1.0 C{-.66 + .24 * i} -.8 {-.62 + .24 * i} -.6 {-.66 + .24 * i} -.42', .014, 'C9C3D6', .9) for i in range(4)]; line(c, [(-.30, -.74), (-.12, -.92)], .036, Q('E8503E')); line(c, [(-.12, -.74), (-.30, -.92)], .036, Q('2E8C7E'))
        leg(-.34, math.pi, 0, slipper); leg(.58, 0, 0)
        with At(c, .92, -.96 + bob, 1, .10 + .03 * math.sin(p)):
            bhead13(c, 0, 0, .33, t, 0, sleep, talk=yawn, lw=.066, look=(.6, .15), blink=bl_(t))
            if mask: curve(c, 'M-.34 -.20 C-.2 -.30 .2 -.30 .34 -.20', .035, 'C23A34'); sv(c, 'M-.27 -.31 C-.22 -.37 .22 -.37 .27 -.31 C.29 -.22 .22 -.18 .14 -.18 C.08 -.18 .04 -.21 0 -.21 C-.04 -.21 -.08 -.18 -.14 -.18 C-.22 -.18 -.29 -.22 -.27 -.31 Z'); fs(c, 'E8503E', lw)

# ---------------- people ----------------
SKB13, SKR13, HAIRB = 'E7AE8C', '9A6240', 'C9502E'
def hbarb13(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, hat=1.0, **_):
    """Barb: a hat with a pompom that she knitted herself, red curls, a scar of too many winters in every line of her face."""
    with At(c, x, y, r, tilt):
        lw = .105
        for s in (-1, 1): [(disc(c, s * a, b, q), fs(c, HAIRB, lw * .9)) for a, b, q in ((1.00, .10, .30), (1.10, .48, .30), (.96, .82, .26))]
        disc(c, 0, 0, 1); fs(c, SKB13, lw); face10(c, mood, look, talk, blink, '8A3A22', lw, cheek='E86A5A', ca=.60, lash=1.0, nose='A8603E', by=-.25, bw=.17, mw=.28); lx = look[0] * .13; [(curve(c, f'M{s * .60 + lx} .20 L{s * .74 + lx} .15', lw * .42, 'B87A5A', .9), curve(c, f'M{s * .60 + lx} .28 L{s * .75 + lx} .28', lw * .42, 'B87A5A', .9)) for s in (-1, 1)]
        if hat: w = .03 * math.sin(t * 5); sv(c, 'M-1.10 -.34 C-1.14 -1.00 -.62 -1.44 0 -1.44 C.62 -1.44 1.14 -1.00 1.10 -.34 Z'); fs(c, '2E8C7E', lw); c.save(); sv(c, 'M-1.10 -.34 C-1.14 -1.00 -.62 -1.44 0 -1.44 C.62 -1.44 1.14 -1.00 1.10 -.34 Z'); c.clip(); [(poly(c, [(-1.2 + .3 * i, -.80), (-1.05 + .3 * i, -1.02), (-.9 + .3 * i, -.80), (-1.05 + .3 * i, -.58)]), fl8(c, 'FFF6E6')) for i in range(9)]; c.restore(); rr(c, -1.20, -.52, 2.40, .32, .15); fs(c, 'FFC23D', lw); [line(c, [(q, -.46), (q, -.27)], lw * .4, inkk(), .4) for q in (-.9, -.6, -.3, 0, .3, .6, .9)]; disc(c, w, -1.56, .27); fs(c, 'FFC23D', lw); [curve(c, f'M{w} -1.56 L{w + .2 * math.cos(a)} {-1.56 + .2 * math.sin(a)}', .04, 'D9912E') for a in (.4, 1.6, 2.8, 4.0, 5.2)]
def bust13(c, x, y, r, headf, coat, hand, t=0.0, hands=None, bends=(1, -1), front=(True, True), wd=1.08, over=None, sleeve=None):
    """From the waist up, for anybody. hands: offsets from the head in units of r (None: no arm)."""
    lw = r * .115; a = [(x + s * r * .80 * wd, y + r * 1.72) for s in (-1, 1)]; hands = hands or ((-1.05 * wd, 3.2), (1.05 * wd, 3.2)); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]; [arm10(c, a[i], H_[i], r, bends[i], sleeve or coat, hand, .42) for i in (0, 1) if H_[i] and not front[i]]
    def body(): c.new_path(); c.move_to(x - r * 1.22 * wd, y + r * 9); c.curve_to(x - r * 1.26 * wd, y + r * 1.9, x - r * 1.04 * wd, y + r * 1.14, x, y + r * 1.02); c.curve_to(x + r * 1.04 * wd, y + r * 1.14, x + r * 1.26 * wd, y + r * 1.9, x + r * 1.22 * wd, y + r * 9); c.close_path()
    body(); fs(c, coat, lw)
    if over: c.save(); body(); c.clip(); over(c); c.restore(); body(); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke()
    headf(c, x, y, r); [arm10(c, a[i], H_[i], r, bends[i], sleeve or coat, hand, .42) for i in (0, 1) if H_[i] and front[i]]
def bbarb13(c, x, y, r, t=0.0, hands=None, bends=(1, -1), front=(True, True), **face):
    def over(c): line(c, [(x, y + r * 1.3), (x, y + r * 9)], r * .09, inkk(), .9); [line(c, [(x - r * 1.4, y + r * (1.9 + .62 * i)), (x + r * 1.4, y + r * (1.9 + .62 * i))], r * .05, inkk(), .28) for i in range(8)]; rr(c, x + r * .30, y + r * 1.72, r * .62, r * .26, r * .05); fs(c, 'FFF6E6', r * .06); text(c, 'BARB', x + r * .61, y + r * 1.91, r * .20, INK)
    bust13(c, x, y, r, lambda c, x, y, r: (rr(c, x - r * .66, y + r * .84, r * 1.32, r * .44, r * .2), fs(c, 'E8503E', r * .10), hbarb13(c, x, y, r, t=t, **face)), 'E8503E', '2E8C7E', t, hands, bends, front, 1.14, over)
def barb13(c, x, y, s, t=0.0, feet=None, hands=None, lean=0.0, crouch=0.0, facing=1, **face): return body9(c, x, y, s, lambda c, x, y, r: hbarb13(c, x, y, r, t=t, **face), coat='E8503E', legs='34406E', boot='7A4A30', hand='2E8C7E', feet=feet, hands=hands, lean=lean, crouch=crouch, facing=facing, wide=1.14, over=lambda c, sh, hip, w: [line(c, [(lerp(sh[0], hip[0], q) - w * .5, lerp(sh[1] + w * .3, hip[1] + w * .3, q)), (lerp(sh[0], hip[0], q) + w * .5, lerp(sh[1] + w * .3, hip[1] + w * .3, q))], w * .05, inkk(), .4) for q in (.1, .4, .7)])
def hranger13(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, **_):
    with At(c, x, y, r, tilt):
        lw = .105; [(oval(c, s * 1.0, .14, .16, .19), fs(c, SKR13, lw * .85)) for s in (-1, 1)]; disc(c, 0, 0, 1); fs(c, SKR13, lw); face10(c, mood, look, talk, blink, '2A2028', lw, cheek='C9603E', ca=.40, nose='6A3E28', my=.64); lx = look[0] * .13; sv(c, f'M{lx - .42} .46 C{lx - .30} .30 {lx - .10} .32 {lx} .38 C{lx + .10} .32 {lx + .30} .30 {lx + .42} .46 C{lx + .24} .52 {lx + .10} .50 {lx} .46 C{lx - .10} .50 {lx - .24} .52 {lx - .42} .46 Z'); fs(c, '2A2028', lw * .6)
        oval(c, 0, -.56, 1.52, .20); fs(c, '8A6A44', lw); sv(c, 'M-.86 -.62 C-.90 -1.20 -.62 -1.40 -.36 -1.38 C-.20 -1.36 -.12 -1.26 0 -1.26 C.12 -1.26 .20 -1.36 .36 -1.38 C.62 -1.40 .90 -1.20 .86 -.62 C.5 -.50 -.5 -.50 -.86 -.62 Z'); fs(c, '9C7A50', lw); curve(c, 'M-.86 -.68 C-.5 -.56 .5 -.56 .86 -.68', .16, '4A3626'); disc(c, 0, -.68, .10); fs(c, 'FFC23D', lw * .5)
def branger13(c, x, y, r, t=0.0, hands=None, bends=(1, -1), front=(True, True), **face):
    def over(c): line(c, [(x, y + r * 1.3), (x, y + r * 9)], r * .06, inkk(), .8); [(disc(c, x + r * .02, y + r * (1.8 + .6 * i), r * .06), fl8(c, 'FFF6E6')) for i in range(5)]; [(rr(c, x + k * r * .62 - r * .30, y + r * 1.95, r * .60, r * .52, r * .06), c.set_source_rgba(*inkk(), .6), c.set_line_width(r * .06), c.stroke()) for k in (-1, 1)]; disc(c, x - r * .60, y + r * 1.72, r * .17); fs(c, '4E8A4A', r * .06); text(c, 'W', x - r * .60, y + r * 1.79, r * .20, PAPER)
    bust13(c, x, y, r, lambda c, x, y, r: (poly(c, [(x - r * .5, y + r * 1.0), (x, y + r * 1.42), (x + r * .5, y + r * 1.0)]), fs(c, 'D9C79A', r * .09), hranger13(c, x, y, r, t=t, **face)), 'C9B27E', SKR13, t, hands, bends, front, 1.10, over)
def hcrew13(c, x, y, r, kind=0, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, muffs=1.0, **_):
    sk, hat, hc = (('F0C2A0', 'FF8A3C', '5A3A2A'), ('A8714C', '3F6FC0', '2A2028'))[kind]
    with At(c, x, y, r, tilt):
        lw = .105; disc(c, 0, 0, 1); fs(c, sk, lw); face10(c, mood, look, talk, blink, hc, lw, cheek='E07A5A', ca=.5); sv(c, 'M-1.08 -.28 C-1.12 -.98 -.60 -1.32 0 -1.32 C.60 -1.32 1.12 -.98 1.08 -.28 Z'); fs(c, hat, lw); rr(c, -1.16, -.44, 2.32, .26, .12); fs(c, mix(rgb(hat), INK, .2), lw)
        if muffs > .05: curve(c, 'M-1.12 .02 C-1.36 -1.70 1.36 -1.70 1.12 .02', .20, '161832'); curve(c, 'M-1.12 .02 C-1.36 -1.70 1.36 -1.70 1.12 .02', .10, 'FFC23D'); [(oval(c, s * 1.14, .12, .30, .42), fs(c, 'FFC23D', lw), oval(c, s * 1.18, .12, .16, .26), fs(c, 'D9912E', lw * .7)) for s in (-1, 1)]
def crew13(c, x, y, s, kind=0, t=0.0, **k): fk = {q: k.pop(q) for q in ('mood', 'look', 'blink', 'talk', 'muffs') if q in k}; return body9(c, x, y, s, lambda c, x, y, r: hcrew13(c, x, y, r, kind, t=t, **fk), coat=('FF8A3C', '3F6FC0')[kind], legs='2B2F5C', boot='4A2B2A', hand='2A2C48', wide=1.12, over=lambda c, sh, hip, w: line(c, [(lerp(sh[0], hip[0], .5) - w * .5, lerp(sh[1], hip[1], .7)), (lerp(sh[0], hip[0], .5) + w * .5, lerp(sh[1], hip[1], .7))], w * .16, rgb('E8F08A')), **k)
def gun13(c, x, y, s, t=0.0, face=1, lift=.42, fire=None, tod='last13', snowy=1.0, lw=.016):
    """The cannon that is not for war any more: an old howitzer, two big wheels, a long barrel, a shield. fire: seconds since the shot."""
    rec = 0.0 if fire is None or fire < 0 else .16 * math.exp(-fire * 5) * (1 if fire > .02 else fire / .02)
    with At(c, x, y, s, 0, face):
        oval(c, 0, .02, .9, .05); fillc(c, (.05, .04, .12), .25)
        line(c, [(-.10, -.30), (-.92, -.02)], .11, inkk()); line(c, [(-.10, -.30), (-.92, -.02)], .065, Q('5E7A54')); poly(c, [(-1.02, -.10), (-.88, -.13), (-.86, .02), (-1.0, .05)]); fs(c, '4A6244', lw)
        with At(c, -.02, -.42, 1, -lift):
            rr(c, -.46 - rec, -.085, .74, .17, .03); fs(c, '5E7A54', lw); rr(c, .24 - rec, -.058, .92, .116, .02); fs(c, '6E8C62', lw); rr(c, 1.12 - rec, -.076, .10, .152, .02); fs(c, '4A6244', lw); rr(c, -.20, .070, .74, .075, .03); fs(c, '4A6244', lw); [line(c, [(q - rec, -.06), (q - rec, .06)], .014, inkk(), .6) for q in (.44, .70, .94)]
            if fire is not None and 0 <= fire < .9:
                u = fire; q = max(0, 1 - u / .22)
                if q > .02: glow(c, 1.30, 0, 1.5 * q + .2, rgb('FFD27A'), .95 * q); poly(c, [(1.24, 0)] + [(1.24 + (.95 if i % 2 else .42) * math.cos(a) * (.6 + .4 * q), (.72 if i % 2 else .30) * math.sin(a)) for i, a in enumerate(np.linspace(-1.1, 1.1, 11))]); fill_stroke(c, rgb('FFE08A'), .03, rgb('FF7A2E'))
                for i in range(9): R = random.Random(i); v = out_cubic(u / .9); disc(c, 1.26 + (.2 + .75 * v) * R.uniform(.3, 1.2), R.uniform(-.34, .34) * v - .10 * v, (.06 + .20 * v) * R.uniform(.7, 1.3)); fillc(c, mix((1, 1, 1), skyc(tod, 2), .25), .85 * (1 - u / .9))
        poly(c, [(.02, -.86), (.20, -.78), (.17, -.16), (-.02, -.14)]); fs(c, '6E8C62', lw); line(c, [(.06, -.62), (.15, -.60)], .03, inkk())
        disc(c, -.02, -.27, .285); fs(c, '2A2C3E', lw * 1.2); disc(c, -.02, -.27, .20); fs(c, '6E8C62', lw); [line(c, [(-.02 + .06 * math.cos(a), -.27 + .06 * math.sin(a)), (-.02 + .19 * math.cos(a), -.27 + .19 * math.sin(a))], .026, inkk()) for a in np.linspace(0, 5.236, 6)]; disc(c, -.02, -.27, .062); fs(c, 'B9C0DC', lw)
        if snowy: sv(c, 'M-.27 -.42 C-.20 -.60 .14 -.60 .21 -.44 C.10 -.50 -.10 -.52 -.27 -.42 Z'); fs(c, sn(tod, 0), lw * .7, 1)
if __name__ == '__main__':
    def draw(c, t):
        i = int(t); u = 1.0; c.set_source_rgb(*rgb(('6A4A50', '6A4A50', '8FB6E0', 'E9DCC4', '2C3560', 'F0E6D2')[i])); c.paint()
        with light13('den13' if i < 2 else 'warm13'):
            if i == 0: bear13(c, 1000, 900, 640, u, cubs=3, mask=1.0, nums=4, hums=1)
            elif i == 1: bhead13(c, 420, 520, 300, u, mask=0); bhead13(c, 1130, 520, 300, u, mask=1); cub13(c, 1640, 420, 420, u, hum=1); cub13(c, 1640, 760, 300, u, yawn=1)
            elif i == 2: bwalk13(c, 700, 900, 560, u); [cubw13(c, 1300 + 210 * k, 900, 190, u, ph=k) for k in range(3)]
            elif i == 3: bbarb13(c, 300, 420, 170, u, mood='cross', hands=((-1.4, 2.6), (1.5, .6))); barb13(c, 760, 960, 620, u, mood='calm'); branger13(c, 1160, 420, 170, u, mood='worry'); crew13(c, 1560, 960, 560, 0, u); crew13(c, 1790, 960, 540, 1, u)
            elif i == 4: gun13(c, 700, 900, 620, u); gun13(c, 1500, 900, 420, u, fire=.08)
            elif i == 5: pile13(c, 480, 900, 40, 1.0); slippers13(c, 1200, 850, 260); print13(c, 1550, 420, 420, .2); print13(c, 1550, 820, 260, -.2, -1); pillow13(c, 1150, 400, 420)
    stills(draw, range(6), 'out/bearfolk.jpg', 3, .5)
