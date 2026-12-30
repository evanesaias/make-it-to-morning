"""Who else is in Long 12: Ida, who looks after thirty-six lighthouses (red bandana, gray in her curls, rolled up sleeves, a tool belt, and one thumb that is blue), a man and a woman from the Coast Guard, the captain of a ship.
`hida12`: her head, `bida12`: from the waist up, `ida12`: from head to toe, `sida12`: sitting. In the dark (night six) she is only an outline with a small flashlight: `lit=`. `torch12`: her little sun. `v12`: him in a life jacket. Use after `import widescreen`."""
from pagekit import *
SHIRT, DENIM, DENIM_D, BAND, GRAY = 'FFE7A8', '4C6FB8', '34508E', 'E8404A', 'B9BED0'
# ---------------- her head ----------------
def _curl12(c, P, col, lw): [(disc(c, x, y, r), fs(c, col, lw)) for x, y, r in P]
def hida12(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, back=False, tear=0.0, wind=0.0, **_):
    with At(c, x, y, r, tilt):
        lw = .105; w = .05 * math.sin(t * 2.3) * (1 + 3 * wind)
        _curl12(c, [(-1.02, -.10, .36), (1.02, -.10, .36), (-1.16, .34, .34), (1.16, .34, .34), (-1.0, .74, .30), (1.0, .74, .30), (-.66, -1.02, .36), (.62, -1.04, .36), (0, -1.24, .40)], HRI, lw * .9); _curl12(c, [(-1.12, .10, .15), (1.14, .60, .13), (.30, -1.34, .14)], GRAY, lw * .55)
        if back:
            hb = '5E4452'; R = random.Random(8)      # from behind: nothing but curls, a scarf and its knot
            disc(c, 0, .02, 1.0); fs(c, hb, lw)
            for a, b, q in ((-.92, .10, .34), (.92, .12, .34), (-.98, .56, .31), (.98, .58, .31), (-.70, .92, .33), (.70, .94, .33), (-.24, 1.08, .35), (.26, 1.10, .35), (-.52, .02, .36), (.0, .10, .38), (.52, .04, .36), (-.72, .46, .36), (-.26, .54, .38), (.24, .58, .38), (.72, .50, .36), (-.46, .84, .32), (.02, .88, .34), (.48, .86, .32)): disc(c, a, b, q); fs(c, hb, lw * .62); c.new_path(); c.arc(a + .02, b + .02, q * .50, 2.4, 5.6); c.set_source_rgba(*Q('8E6E7E'), .9); c.set_line_width(.055); c.stroke()
            _curl12(c, [(-.98, .56, .17), (.34, .98, .15), (.70, .30, .13)], GRAY, lw * .5)
            sv(c, 'M-1.05 -.30 C-1.0 -.98 -.5 -1.18 0 -1.18 C.5 -1.18 1.0 -.98 1.05 -.30 C.5 -.16 -.5 -.16 -1.05 -.30 Z'); fs(c, BAND, lw); [(disc(c, a, b, .058), fl8(c, 'FFF6E6')) for a, b in ((-.66, -.62), (-.3, -.86), (.1, -.70), (.46, -.92), (.72, -.52), (-.02, -1.02), (-.40, -.42), (.36, -.42))]
            for k in (-1, 1): sv(c, f'M0 -.18 C{k * .10} {.10} {k * .30} {.22 + w} {k * .34} {.62 + w} C{k * .16} {.56 + w} {k * .02} {.30} 0 -.18 Z'); fs(c, BAND, lw * .8)
            disc(c, 0, -.18, .15); fs(c, 'C22E3A', lw * .8); return
        for s in (-1, 1): oval(c, s * 1.0, .16, .16, .19); fs(c, SKI, lw * .85); disc(c, s * 1.04, .43, .075); fs(c, 'FFD34E', lw * .55)
        disc(c, 0, 0, 1); fs(c, SKI, lw); c.save(); disc(c, 0, 0, .95); c.clip(); disc(c, -.24, -.18, 1.08); c.rectangle(2, -2, -4, 4); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fl8(c, SKID, .48); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.restore()
        face10(c, mood, look, talk, blink, '2E2230', lw, cheek='D9604E', ca=.50, nose='5E3622', lash=1.0, tear=tear, mw=.27, bw=.16, by=-.24, nosebig=1.25)
        lx, ly = look[0] * .13, look[1] * .10; [curve(c, f'M{s * .40 + lx} {.44 + ly} C{s * .47 + lx} {.50 + ly} {s * .48 + lx} {.60 + ly} {s * .43 + lx} {.70 + ly}', lw * .5, SKID, .9) for s in (-1, 1)]; [curve(c, f'M{s * .60 + lx} {.17 + ly} L{s * .72 + lx} {.13 + ly}', lw * .42, SKID, .8) for s in (-1, 1)]
        _curl12(c, [(-.86, -.44, .19), (.86, -.44, .19), (-.66, -.60, .16)], HRI, lw * .8); disc(c, .70, -.56, .12); fs(c, GRAY, lw * .6)
        sv(c, 'M-1.04 -.40 C-1.02 -1.02 -.52 -1.20 0 -1.20 C.52 -1.20 1.02 -1.02 1.04 -.40 C.56 -.66 -.56 -.66 -1.04 -.40 Z'); fs(c, BAND, lw); [(disc(c, a, b, .058), fl8(c, 'FFF6E6')) for a, b in ((-.72, -.68), (-.40, -.92), (-.06, -.74), (.30, -.96), (.60, -.70), (.02, -1.08))]
        for s in (-1, 1): sv(c, f'M{.10} -1.10 C{.10 + s * .16} {-1.42 + w} {.10 + s * .48} {-1.50 + w} {.10 + s * .56} {-1.26 + w} C{.10 + s * .50} {-1.06} {.10 + s * .22} {-1.02} {.10} -1.10 Z'); fs(c, BAND, lw * .85)
        disc(c, .10, -1.12, .11); fs(c, 'C22E3A', lw * .8)
# ---------------- what she wears ----------------
def _bib12(c, sh, hip, w):
    x0, y0 = sh; x1, y1 = hip; poly(c, [(x0 - w * .34, y0 + w * .42), (x0 + w * .34, y0 + w * .42), (x1 + w * .52, y1 - w * .04), (x1 + w * .52, y1 + w * .32), (x1 - w * .52, y1 + w * .32), (x1 - w * .52, y1 - w * .04)]); fs(c, DENIM, w * .06); [line(c, [(x0 + k * w * .28, y0 + w * .46), (x0 + k * w * .40, y0 + w * .02)], w * .15, Q(DENIM)) for k in (-1, 1)]; [(disc(c, x0 + k * w * .27, y0 + w * .50, w * .055), fl8(c, 'FFD34E')) for k in (-1, 1)]; rr(c, x0 - w * .17, y0 + w * .60, w * .34, w * .26, w * .05); c.set_source_rgba(*inkk(), .75); c.set_line_width(w * .05); c.stroke()
    line(c, [(x1 - w * .56, y1 + w * .02), (x1 + w * .56, y1 + w * .02)], w * .22, inkk()); line(c, [(x1 - w * .56, y1 + w * .02), (x1 + w * .56, y1 + w * .02)], w * .13, Q('8A5A34')); rr(c, x1 + w * .20, y1 + w * .02, w * .30, w * .34, w * .05); fs(c, '8A5A34', w * .05); line(c, [(x1 + w * .30, y1 + w * .06), (x1 + w * .30, y1 - w * .16)], w * .07, Q('C9D2E4'))
def torch12(c, x, y, s, rot=0.0, on=1.0, spread=1.0, L_=3.2):
    """Her flashlight. (x, y): where the light comes out; it points along +x."""
    with At(c, x, y, s, rot):
        if on > .02: g = cairo.LinearGradient(0, 0, L_, 0); g.add_color_stop_rgba(0, 1, .90, .55, .80 * on); g.add_color_stop_rgba(1, 1, .90, .55, 0); poly(c, [(0, -.16), (L_, -.80 * spread), (L_, .80 * spread), (0, .16)]); c.set_source(g); c.fill()
        rr(c, -.92, -.13, .66, .26, .08); fs(c, 'FFC23D', .07); sv(c, 'M-.28 -.14 L-.04 -.23 L.02 -.23 L.02 .23 L-.04 .23 L-.28 .14 Z'); fs(c, 'E08A2E', .07); rr(c, -.66, -.19, .16, .08, .03); fs(c, 'E8404A', .05)
        if on > .02: glow(c, 0, 0, 1.1, rgb('FFE08A'), .85 * on); oval(c, .02, 0, .05, .19); fillc(c, (1, 1, .9), on)
def _blue12(c, x, y, r, a=1.0): disc(c, x, y, r); c.set_source_rgba(*Q(INKW), a); c.fill()
def ida12(c, x, y, s, t=0.0, feet=None, hands=None, lean=0.0, crouch=0.0, facing=1, up=0.0, torch=None, thumb=True, back=False, over2=None, **face):
    """From head to toe. torch: angle of the flashlight in the front hand, or None."""
    hands = hands or ((-.16, .19), (.17, .16))
    def over(c, sh, hip, w):
        _bib12(c, sh, hip, w) if not back else (line(c, [(sh[0] - w * .3, sh[1] + w * .05), (hip[0] + w * .3, hip[1])], w * .15, Q(DENIM)), line(c, [(sh[0] + w * .3, sh[1] + w * .05), (hip[0] - w * .3, hip[1])], w * .15, Q(DENIM)), line(c, [(hip[0] - w * .56, hip[1] + w * .02), (hip[0] + w * .56, hip[1] + w * .02)], w * .13, Q('8A5A34')))
        if over2: over2(c, sh, hip, w)
    r = body9(c, x, y, s, lambda c, x, y, r: hida12(c, x, y, r, t=t, back=back, **face), coat=SHIRT, legs=DENIM, boot='8A5A34', hand=SKI, sleeve=SKI, feet=feet, hands=hands, lean=lean, crouch=crouch, facing=facing, up=up, over=over, wide=1.12)
    sh = r['sh']; hx, hy = sh[0] + hands[1][0] * s, sh[1] + hands[1][1] * s
    for k, h in zip((-1, 1), hands): a = (sh[0] + k * s * .050, sh[1] + s * .045); b = (lerp(a[0], sh[0] + h[0] * s, .22), lerp(a[1], sh[1] + h[1] * s, .22) + s * .01); line(c, [a, b], s * .098, inkk()); line(c, [a, b], s * .066, Q(SHIRT))
    if torch is not None: torch12(c, hx + s * .10 * math.cos(torch), hy + s * .10 * math.sin(torch), s * .14, torch)
    elif thumb: _blue12(c, hx + s * .012 * facing, hy - s * .030, s * .020)
    return r
def bida12(c, x, y, r, t=0.0, hands=None, bends=(1, -1), front=(True, True), back=False, thumb=1, up_thumb=0.0, **face):
    """From the waist up. hands: offsets from the head in units of r (None: no arm). up_thumb: 0..1 she holds her front thumb up for us (it is blue)."""
    lw = r * .115; wd = 1.08; a = [(x + s * r * .84, y + r * 1.72) for s in (-1, 1)]; hands = hands or ((-1.12, 3.2), (1.12, 3.2)); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]
    def arm(i):
        h = H_[i]; arm10(c, a[i], h, r, bends[i], SKI, SKI, .40); e = joint(*a[i], *h, r * 1.15, r * 1.1, bends[i]); m = (lerp(a[i][0], e[0], .62), lerp(a[i][1], e[1], .62)); line(c, [a[i], m], r * .66, inkk()); line(c, [a[i], m], r * .46, Q(SHIRT))
        if i == 1 and up_thumb > .02: tx, ty = h; line(c, [(tx, ty), (tx - r * .06, ty - r * .52 * up_thumb)], r * .34, inkk()); line(c, [(tx, ty), (tx - r * .06, ty - r * .52 * up_thumb)], r * .20, Q(SKI)); line(c, [(tx - r * .03, ty - r * .26 * up_thumb), (tx - r * .06, ty - r * .52 * up_thumb)], r * .20, Q(INKW))
        elif i == 1 and thumb: _blue12(c, h[0] - r * .10, h[1] - r * .14, r * .11)
    [arm(i) for i in (0, 1) if H_[i] and not front[i]]
    def body(c): c.new_path(); c.move_to(x - r * 1.24 * wd, y + r * 9); c.curve_to(x - r * 1.26 * wd, y + r * 1.9, x - r * 1.04 * wd, y + r * 1.14, x, y + r * 1.02); c.curve_to(x + r * 1.04 * wd, y + r * 1.14, x + r * 1.26 * wd, y + r * 1.9, x + r * 1.24 * wd, y + r * 9); c.close_path()
    body(c); fs(c, SHIRT, lw); c.save(); body(c); c.clip()
    if not back:
        rr(c, x - r * .72, y + r * 1.86, r * 1.44, r * 8, r * .12); fs(c, DENIM, lw * .85); [(line(c, [(x + k * r * .60, y + r * 2.02), (x + k * r * .78, y + r * 1.0)], r * .40, inkk()), line(c, [(x + k * r * .60, y + r * 2.02), (x + k * r * .78, y + r * 1.0)], r * .24, Q(DENIM)), disc(c, x + k * r * .56, y + r * 2.06, r * .10), fs(c, 'FFD34E', lw * .5)) for k in (-1, 1)]; rr(c, x - r * .36, y + r * 2.36, r * .72, r * .56, r * .08); fs(c, DENIM_D, lw * .6); line(c, [(x + r * .10, y + r * 2.42), (x + r * .16, y + r * 2.14)], r * .10, Q('C9D2E4'))
    else: [line(c, [(x + k * r * .78, y + r * 1.0), (x - k * r * .5, y + r * 4.2)], r * .28, Q(DENIM)) for k in (-1, 1)]
    c.restore(); body(c); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke(); rr(c, x - r * .46, y + r * .84, r * .92, r * .30, r * .14); fs(c, SKI, lw * .8)
    hida12(c, x, y, r, t=t, back=back, **face); [arm(i) for i in (0, 1) if H_[i] and front[i]]
def sida12(c, x, y, s, t=0.0, hands=None, torch=None, back=False, letter=None, **face):
    """Sitting on a rock, facing us or (back) looking out. (x, y): the rock under her; s: how high she sits."""
    r = s * .27; lw = r * .115; hy = y - s + r * 1.34; top = hy + r * 1.0
    c.new_path(); c.move_to(x - s * .25, y - s * .02); c.curve_to(x - s * .33, y - s * .22, x - s * .30, top + r * .1, x, top - r * .02); c.curve_to(x + s * .30, top + r * .1, x + s * .33, y - s * .22, x + s * .25, y - s * .02); c.close_path(); fs(c, SHIRT, lw)
    if back: [line(c, [(x + k * s * .17, top + r * .2), (x - k * s * .14, y - s * .16)], r * .22, Q(DENIM)) for k in (-1, 1)]; rr(c, x - s * .27, y - s * .20, s * .54, s * .20, s * .05); fs(c, DENIM, lw)
    else:
        rr(c, x - r * .50, top + r * .50, r * 1.0, r * 1.4, r * .1); fs(c, DENIM, lw * .8); [line(c, [(x + k * r * .42, top + r * .6), (x + k * r * .60, top + r * .10)], r * .22, Q(DENIM)) for k in (-1, 1)]
        for k in (1, -1): a_, b_, d_ = (x + k * s * .10, y - s * .08), (x + k * s * .40, y - s * .13), (x + k * s * .26, y + s * .16); line(c, [a_, b_, d_], s * .155, inkk()); line(c, [a_, b_, d_], s * .108, Q(DENIM)); c.save(); c.translate(d_[0] + k * s * .03, d_[1]); rr(c, -s * .10, -s * .05, s * .20, s * .10, s * .04); fs(c, '8A5A34', lw * .8); c.restore()
    hida12(c, x, hy, r, t=t, back=back, **face); H_ = [(x + h[0] * r, hy + h[1] * r) if h else None for h in (hands or ((-1.0, 2.35), (1.0, 2.35)))]
    if letter: letter(c, x, hy, r)
    for k, h in zip((-1, 1), H_):
        if h: sh_ = (x + k * s * .22, top + r * .56); arm10(c, sh_, h, r * .86, k * -1, SKI, SKI, .40); line(c, [sh_, (lerp(sh_[0], h[0], .2) + k * r * .06, lerp(sh_[1], h[1], .2) + r * .10)], r * .52, inkk()); line(c, [sh_, (lerp(sh_[0], h[0], .2) + k * r * .06, lerp(sh_[1], h[1], .2) + r * .10)], r * .36, Q(SHIRT))
    if torch is not None: torch12(c, H_[1][0] + r * .5 * math.cos(torch), H_[1][1] + r * .5 * math.sin(torch), r * .8, torch)
    else: _blue12(c, H_[1][0] - r * .06, H_[1][1] - r * .14, r * .11)
    return dict(head=(x, hy), r=r)

# ---------------- the Coast Guard, a captain ----------------
def hguard12(c, x, y, r, kind=0, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, **_):
    sk_, hc = (('F0C39C', '7A4A2E'), ('C98A62', '2A2030'), ('F6D2B4', 'C9A24A'))[kind % 3]
    with At(c, x, y, r, tilt):
        lw = .105; [(oval(c, s * .98, .16, .16, .19), fs(c, sk_, lw * .85)) for s in (-1, 1)]; disc(c, 0, 0, 1); fs(c, sk_, lw); face10(c, mood, look, talk, blink, hc, lw, nose='A0603E')
        sv(c, 'M-1.10 -.16 C-1.22 -.96 -.70 -1.40 0 -1.40 C.70 -1.40 1.22 -.96 1.10 -.16 C.96 -.34 .84 -.44 .60 -.46 L-.60 -.46 C-.84 -.44 -.96 -.34 -1.10 -.16 Z'); fs(c, 'FDFDFF', lw); sv(c, 'M.20 -1.40 L.52 -1.32 L.30 -.46 L.0 -.46 Z'); fl8(c, 'FF6A2E'); sv(c, 'M.58 -1.29 L.68 -1.24 L.46 -.46 L.37 -.46 Z'); fl8(c, '2F62C4'); sv(c, 'M-1.10 -.16 C-1.22 -.96 -.70 -1.40 0 -1.40 C.70 -1.40 1.22 -.96 1.10 -.16 C.96 -.34 .84 -.44 .60 -.46 L-.60 -.46 C-.84 -.44 -.96 -.34 -1.10 -.16 Z'); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke()
        [curve(c, f'M{s * 1.02} -.10 C{s * 1.0} .44 {s * .74} .94 {s * .16} 1.02', lw * .62, '35406E') for s in (-1, 1)]
def bguard12(c, x, y, r, kind=0, t=0.0, hands=None, bends=(1, -1), front=(True, True), **face):
    lw = r * .115; a = [(x + s * r * .84, y + r * 1.72) for s in (-1, 1)]; hands = hands or ((-1.12, 3.2), (1.12, 3.2)); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]; [arm10(c, a[i], H_[i], r, bends[i], '35508E', '2A2F4A', .42) for i in (0, 1) if H_[i] and not front[i]]
    c.new_path(); c.move_to(x - r * 1.28, y + r * 9); c.curve_to(x - r * 1.32, y + r * 1.9, x - r * 1.08, y + r * 1.14, x, y + r * 1.02); c.curve_to(x + r * 1.08, y + r * 1.14, x + r * 1.32, y + r * 1.9, x + r * 1.28, y + r * 9); c.close_path(); fs(c, '35508E', lw)
    for s in (-1, 1): sv(c, f'M{x + s * r * .10} {y + r * 1.30} C{x + s * r * .40} {y + r * 1.02} {x + s * r * .84} {y + r * 1.10} {x + s * r * 1.02} {y + r * 1.42} L{x + s * r * 1.06} {y + r * 5.2} L{x + s * r * .08} {y + r * 5.2} Z'); fs(c, 'FF7A2E', lw)
    [(c.rectangle(x - r * 1.05, y + r * q, r * 2.1, r * .26), fl8(c, 'F2F6FF'), c.rectangle(x - r * 1.05, y + r * q, r * 2.1, r * .26), c.set_source_rgb(*inkk()), c.set_line_width(lw * .45), c.stroke()) for q in (2.2, 3.3)]; rr(c, x - r * .56, y + r * .86, r * 1.12, r * .36, r * .16); fs(c, '2A3E74', lw * .8); hguard12(c, x, y, r, kind, t=t, **face); [arm10(c, a[i], H_[i], r, bends[i], '35508E', '2A2F4A', .42) for i in (0, 1) if H_[i] and front[i]]
def guard12(c, x, y, s, kind=0, t=0.0, **k):
    face = {q: k.pop(q) for q in list(k) if q in ('mood', 'look', 'tilt', 'blink', 'talk')}
    def over(c, sh, hip, w): poly(c, [(sh[0] - w * .52, sh[1] + w * .12), (sh[0] + w * .52, sh[1] + w * .12), (hip[0] + w * .56, hip[1] - w * .05), (hip[0] - w * .56, hip[1] - w * .05)]); fs(c, 'FF7A2E', w * .06); line(c, [(sh[0], sh[1] + w * .12), (hip[0], hip[1] - w * .05)], w * .06, inkk()); line(c, [(lerp(sh[0], hip[0], .55) - w * .50, lerp(sh[1], hip[1], .55)), (lerp(sh[0], hip[0], .55) + w * .50, lerp(sh[1], hip[1], .55))], w * .14, Q('F2F6FF'))
    return body9(c, x, y, s, lambda c, x, y, r: hguard12(c, x, y, r, kind, t=t, **face), coat='35508E', legs='2A3E74', boot='22263E', hand='2A2F4A', over=over, wide=1.12, **k)
def captain12(c, x, y, r, t=0.0, mood='calm', look=(0, 0), hands=None, bends=(1, -1), front=(True, True), talk=0.0, blink=0.0, tilt=0.0):
    """The captain of the freighter: a white beard, a dark coat, a cap."""
    lw = r * .115; a = [(x + s * r * .84, y + r * 1.72) for s in (-1, 1)]; hands = hands or ((-1.12, 3.2), (1.12, 3.2)); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]; [arm10(c, a[i], H_[i], r, bends[i], '2C3764', 'E9B994', .42) for i in (0, 1) if H_[i] and not front[i]]
    c.new_path(); c.move_to(x - r * 1.28, y + r * 9); c.curve_to(x - r * 1.32, y + r * 1.9, x - r * 1.08, y + r * 1.14, x, y + r * 1.02); c.curve_to(x + r * 1.08, y + r * 1.14, x + r * 1.32, y + r * 1.9, x + r * 1.28, y + r * 9); c.close_path(); fs(c, '2C3764', lw); [(disc(c, x + k * r * .32, y + r * (2.0 + .6 * i), r * .09), fs(c, 'FFC93A', lw * .5)) for k in (-1, 1) for i in range(4)]
    with At(c, x, y, r, tilt):
        q = .105; [(oval(c, s * .98, .10, .16, .19), fs(c, 'E9B994', q * .85)) for s in (-1, 1)]; disc(c, 0, 0, 1); fs(c, 'E9B994', q); sv(c, 'M-1.0 .06 C-1.06 .80 -.60 1.40 0 1.42 C.60 1.40 1.06 .80 1.0 .06 C.84 .30 .60 .30 .44 .34 C.20 .22 -.20 .22 -.44 .34 C-.60 .30 -.84 .30 -1.0 .06 Z'); fs(c, 'F1F3FA', q); face10(c, mood, look, talk, blink, 'D9DDE8', q, my=.62, nose='B8704E', nosebig=1.6, by=-.20)
        sv(c, 'M-1.14 -.44 C-1.30 -.96 -.90 -1.34 0 -1.34 C.90 -1.34 1.30 -.96 1.14 -.44 C.60 -.66 -.60 -.66 -1.14 -.44 Z'); fs(c, 'F9FAFF', q); sv(c, 'M-1.08 -.42 C-.62 -.66 .62 -.66 1.08 -.42 L1.05 -.68 C.60 -.90 -.60 -.90 -1.05 -.68 Z'); fs(c, '2C3764', q * .85); sv(c, 'M-.92 -.46 C-.50 -.64 .50 -.64 .92 -.46 C.80 -.18 .40 -.22 0 -.22 C-.40 -.22 -.80 -.18 -.92 -.46 Z'); fs(c, '1E2444', q); disc(c, 0, -.94, .16); fs(c, 'FFC93A', q * .7)
    [arm10(c, a[i], H_[i], r, bends[i], '2C3764', 'E9B994', .42) for i in (0, 1) if H_[i] and front[i]]

# ---------------- him with a life jacket ----------------
def v12(c, x, y, s, vest=1.0, **k):
    """Our hero from head to toe in a life jacket, without his pack."""
    face = {q: k.pop(q) for q in list(k) if q in ('mood', 'look', 'tilt', 'blink', 'talk')}; k.setdefault('pack', False); lean, crouch = k.get('lean', 0.0), k.get('crouch', 0.0); hands = k.get('hands') or ((-.15, .19), (.15, .19)); facing = k.get('facing', 1)
    r = hero(c, x, y, s, halo=False, **k, **face); sh, hip = r['shoulder'], r['hip']; w = s * .17
    def J(): c.new_path(); poly(c, [(sh[0] - w * .60, sh[1] + w * .16), (sh[0] + w * .60, sh[1] + w * .16), (hip[0] + w * .62, hip[1] - w * .02), (hip[0] - w * .62, hip[1] - w * .02)])
    J(); fs(c, 'FFB02E', w * .10); line(c, [(sh[0], sh[1] + w * .2), (hip[0], hip[1] - w * .04)], w * .08, inkk()); [line(c, [(lerp(sh[0], hip[0], q) - w * .56, lerp(sh[1] + w * .16, hip[1], q)), (lerp(sh[0], hip[0], q) + w * .56, lerp(sh[1] + w * .16, hip[1], q))], w * .11, Q('35406E')) for q in (.34, .74)]
    h = (sh[0] + hands[1][0] * s, sh[1] + hands[1][1] * s); a = (sh[0] + s * .02 * facing, sh[1] + s * .045); e = joint(*a, *h, s * .13, s * .13, facing); ww = s * .05; limb(c, [a, e, h], ww * 1.75); limb(c, [a, e, h], ww * .98, Q(TEAL)); disc(c, *h, ww * .80); fs(c, EMBER, ww * .42); head(c, r['head'][0], r['head'][1], r['r'], halo=False, **face); return r
def bv12(c, x, y, r, t=0.0, **k):
    """The same from the waist up."""
    hands = k.pop('hands', None) or ((-1.0, 3.2), (1.0, 3.2)); bends = k.pop('bends', (1, -1)); face = k; bust(c, x, y, r, t, hands=(None, None), pack=False, halo=False, **face)
    for s in (-1, 1): sv(c, f'M{x + s * r * .12} {y + r * 1.36} C{x + s * r * .30} {y + r * 1.06} {x + s * r * .86} {y + r * 1.10} {x + s * r * 1.02} {y + r * 1.40} L{x + s * r * 1.10} {y + r * 9} L{x + s * r * .07} {y + r * 9} Z'); fs(c, 'FFB02E', r * .115)
    [(rr(c, x - r * 1.04, y + r * q, r * 2.08, r * .20, r * .06), fs(c, '35406E', r * .07), rr(c, x - r * .20, y + r * (q - .05), r * .40, r * .30, r * .06), fs(c, 'FFF6E6', r * .06)) for q in (2.1, 3.0)]; head(c, x, y, r, halo=False, **face); a = ((x - r * .82, y + r * 1.75), (x + r * .82, y + r * 1.75)); [sleeve(c, a[i], (x + hands[i][0] * r, y + hands[i][1] * r), r, bends[i]) for i in (0, 1) if hands[i]]
if __name__ == '__main__':
    import sys
    def draw(c, t):
        i = int(t); u = 1.3; c.set_source_rgb(*rgb(('7FCBE0', '7FCBE0', 'FBF6E8', '101A48')[i])); c.paint()
        if i == 0: bida12(c, 260, 300, 135, u); bida12(c, 740, 300, 135, u, mood='happy', talk=.6, look=(.5, 0)); bida12(c, 1220, 300, 135, u, mood='soft', hands=((-1.1, 3.2), (1.5, 1.3)), up_thumb=1); bida12(c, 1700, 300, 135, u, back=True); [ida12(c, 260 + 330 * k, 1060, 380, u, torch=(None, -.4, None, None)[k], mood=('calm', 'happy', 'flat', 'smug')[k], hands=(None, ((-.15, .19), (.26, -.04)), None, ((-.12, .10), (.02, .12)))[k]) for k in range(4)]; sida12(c, 1600, 1000, 360, u)
        elif i == 1: bguard12(c, 300, 300, 130, 0, u); bguard12(c, 760, 300, 130, 1, u, mood='happy'); captain12(c, 1220, 300, 130, u); bv12(c, 1680, 300, 130, u, mood='shock'); guard12(c, 260, 1050, 380, 0, u); guard12(c, 560, 1050, 380, 1, u); v12(c, 860, 1050, 380, mood='calm'); sida12(c, 1250, 960, 360, u, back=True); torch12(c, 1500, 900, 160, -.3)
        elif i == 2: page12(c, 'w4', 860, 540, 1.0, rubseg=lambda k: (1, 0, .6, 0, 0, 0, 0)[k] if k < 7 else 0); thumb12(c, 900, 400, 120, -.35)
        elif i == 3:
            with light12('dark12'): ida12(c, 700, 1000, 700, u, torch=-.4, hands=((-.15, .19), (.28, -.05)), mood='calm'); sida12(c, 1400, 980, 600, u, back=True)
    stills(draw, range(4), sys.argv[1], 2, .5)
