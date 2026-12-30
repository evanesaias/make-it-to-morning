"""Lucy (Long 11), and him in a cave. She is from the cave rescue, she was born blind, and nobody in the film notices for four nights, although everything is in plain sight:
goggles full of mud, a lamp on her helmet that is never on, a long white stick with a red end, dots on her thermos (they say "soup") and on her helmet (they say "lucy"), and CAVE RESCUE under the mud on her back.
hlucy11: her head on the unit circle. lb11: from the waist up. lucy11: from head to toe. lsit11: sitting. himm11 / hsit11 / hb11: him, with a head that gets less and less light (phase: 1 full, .5 half, .15 a sliver, 0 none).
dots11(c, 'soup', x, y, s): real Braille (grade 1). Use after `import widescreen`."""
from cavelight import *
from leapfolk import *
SKL, HRL, HRL2, HELM, HELM_D, SUIT, SUIT_D, GLOVE, STRIPE, MUD, MUD_D = 'F8D0AE', 'CC5F2C', 'E88A4C', 'FF6FA6', 'D94C86', '8A62D0', '5E3E9C', 'F2C14E', 'E9EEF8', '8E6246', '6A4636'
BRAILLE = dict(a='1', b='12', c='14', d='145', e='15', f='124', g='1245', h='125', i='24', j='245', k='13', l='123', m='134', n='1345', o='135', p='1234', q='12345', r='1235', s='234', t='2345', u='136', v='1236', w='2456', x='1346', y='13456', z='1356')
def dots11(c, word, x, y, s, col=PAPER, a=1.0, ghost=.0, align='c', ink=None, lw=0.0):
    """Braille. s: the distance between two dots. ghost: how much one sees of the places without a dot."""
    n = len(word); wd = (n - 1) * 2.5 * s + s; x0 = x - (wd / 2 if align == 'c' else 0)
    for i, ch in enumerate(word):
        for k in range(6):
            px, py = x0 + i * 2.5 * s + (k // 3) * s, y + (k % 3 - 1) * s; on = str(k + 1) in BRAILLE.get(ch, '')
            if on:
                disc(c, px, py, s * .34); c.set_source_rgba(*(rgb(col) if isinstance(col, str) else col), a); (c.fill() if not lw else (c.fill_preserve(), c.set_source_rgba(*(ink or INK), a), c.set_line_width(lw), c.stroke()))
            elif ghost > 0: disc(c, px, py, s * .14); c.set_source_rgba(*(rgb(col) if isinstance(col, str) else col), ghost * a); c.fill()
    return wd
def _mud(c, P, col=MUD, a=1.0):
    for x, y, r in P: disc(c, x, y, r); fl8(c, col, a)
# ---------------- her head ----------------
def goggles11(c, lw, mud=1.0, look=(0, 0), up=0.0):
    """One pair, wide, full of mud. up: pushed up on the helmet."""
    dy = -.98 * up; dx = look[0] * .05
    d = f'M{-.84 + dx} {-.10 + dy} C{-.84 + dx} {-.34 + dy} {-.50 + dx} {-.36 + dy} {-.10 + dx} {-.33 + dy} C{-.03 + dx} {-.32 + dy} {.03 + dx} {-.32 + dy} {.10 + dx} {-.33 + dy} C{.50 + dx} {-.36 + dy} {.84 + dx} {-.34 + dy} {.84 + dx} {-.10 + dy} C{.86 + dx} {.24 + dy} {.62 + dx} {.40 + dy} {.36 + dx} {.36 + dy} C{.20 + dx} {.34 + dy} {.12 + dx} {.16 + dy} {dx} {.16 + dy} C{-.12 + dx} {.16 + dy} {-.20 + dx} {.34 + dy} {-.36 + dx} {.36 + dy} C{-.62 + dx} {.40 + dy} {-.86 + dx} {.24 + dy} {-.84 + dx} {-.10 + dy} Z'
    if up < .5: [line(c, [(s * .80 + dx, -.06 + dy), (s * 1.02, -.10 + dy)], .20, inkk()) for s in (-1, 1)]; [line(c, [(s * .82 + dx, -.06 + dy), (s * 1.0, -.10 + dy)], .11, Q('3B4468')) for s in (-1, 1)]
    sv(c, d); c.set_source_rgb(*inkk()); c.set_line_width(.24); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); sv(c, d); c.set_source_rgb(*Q('3B4468')); c.set_line_width(.11); c.stroke()
    sv(c, d); fl8(c, '9FC6D6'); c.save(); sv(c, d); c.clip()
    if mud > .02:
        c.push_group(); c.rectangle(-1.2, -1.6, 2.4, 2.4); fl8(c, MUD); c.set_operator(cairo.OPERATOR_DEST_OUT)
        for x, y, a, b, r in ((-.72, .22, .13, .06, .4), (.70, -.20, .12, .05, -.3), (.22, .02, .055, .035, 0), (-.30, -.24, .07, .03, .2)): oval(c, x + dx, y + dy, a * (2 - mud), b * (2 - mud), r); c.set_source_rgba(0, 0, 0, .9); c.fill()
        c.set_operator(cairo.OPERATOR_OVER); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(min(1, mud))
        for x, y, r in ((-.52, -.06, .13), (-.24, .18, .09), (.46, .10, .14), (.62, .18, .07), (.12, -.20, .07), (-.66, -.20, .06)): disc(c, x + dx, y + dy, r * mud); fl8(c, MUD_D, .55)
    line(c, [(-.66 + dx, .02 + dy), (-.50 + dx, -.20 + dy)], .06, (1, 1, 1), .55 * (1 - .75 * min(1, mud)) + .12); line(c, [(.30 + dx, .06 + dy), (.42 + dx, -.14 + dy)], .06, (1, 1, 1), .45 * (1 - .75 * min(1, mud)) + .10); c.restore()
def helmet11(c, lw, back=False, lamp=0.0, tag='lucy', mud=1.0, look=(0, 0)):
    """Pink, scratched, with a lamp that is not on. The dots on its band are her name."""
    sv(c, 'M-1.12 -.30 C-1.22 -.98 -.72 -1.44 0 -1.44 C.72 -1.44 1.22 -.98 1.12 -.30 C.70 -.52 -.70 -.52 -1.12 -.30 Z'); fs(c, HELM, lw)
    c.save(); sv(c, 'M-1.12 -.30 C-1.22 -.98 -.72 -1.44 0 -1.44 C.72 -1.44 1.22 -.98 1.12 -.30 C.70 -.52 -.70 -.52 -1.12 -.30 Z'); c.clip()
    for k in (-.46, .46): curve(c, f'M{k * .45} -1.46 C{k * .95} -1.20 {k * 1.25} -.82 {k * 1.22} -.40', .16, HELM_D, .55)
    oval(c, -.58, -1.04, .24, .11, -.62); fillc(c, (1, 1, 1), .34); _mud(c, [(.88, -.56, .16), (.70, -.46, .10), (-.98, -.44, .12)], MUD, .9 * mud); c.restore()
    if back: sv(c, 'M-1.16 -.34 C-.70 -.56 .70 -.56 1.16 -.34 L1.10 -.16 C.66 -.36 -.66 -.36 -1.10 -.16 Z'); fs(c, HELM_D, lw * .9); return
    sv(c, 'M-1.20 -.32 C-.72 -.58 .72 -.58 1.20 -.32 C1.12 -.12 .62 -.32 0 -.32 C-.62 -.32 -1.12 -.12 -1.20 -.32 Z'); fs(c, HELM_D, lw * .9)
    dots11(c, tag, look[0] * .04 + .62, -.80, .055, 'FFF6E9', 1.0)
    lx = look[0] * .05 - .06; rr(c, lx - .27, -1.16, .54, .48, .13); fs(c, '4A5276', lw * .85); disc(c, lx, -.92, .17); fs(c, mix(rgb('7C86A8'), rgb('FFF3B8'), lamp), lw * .7); (line(c, [(lx - .08, -.86), (lx + .02, -1.0)], .045, (1, 1, 1), .5) if lamp < .5 else screen(c, lx, -.92, 1.2, SUN_L, .6))
def hlucy11(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, goggles=1.0, mud=1.0, back=False, lamp=0.0, helmet=1.0, brow=None, sway=0.0, **_):
    """goggles: 1 on, 0 pushed up on the helmet (then one sees her eyes: shut, and quite calm)."""
    with At(c, x, y, r, tilt):
        lw = .105
        for s in (-1, 1):      # two braids
            for i in range(4): q = .10 * math.sin(t * 2.0 + i * .5) * (.4 + sway); oval(c, s * (.94 + .055 * i) + q * i * .3, .40 + .27 * i, .20 - .018 * i, .175, s * .35); fs(c, HRL if i % 2 == 0 else HRL2, lw * .85)
            xx = s * 1.13 + q * .9; rr(c, xx - .13, 1.28, .26, .13, .05); fs(c, 'FFF6E9', lw * .7); sv(c, f'M{xx - .10} 1.40 L{xx + .10} 1.40 L{xx + .13} 1.64 L{xx} 1.56 L{xx - .13} 1.64 Z'); fs(c, HRL, lw * .8)
        if back:
            disc(c, 0, 0, 1); fs(c, HRL, lw); [curve(c, f'M{k} -.3 C{k * 1.1} .2 {k * 1.0} .5 {k * .8} .84', .06, HRL2, .8) for k in (-.55, -.18, .22, .58)]; line(c, [(0, -.2), (0, .92)], .05, mix(rgb(HRL), INK, .4)); line(c, [(-1.0, -.12), (1.0, -.12)], .17, inkk()); line(c, [(-1.0, -.12), (1.0, -.12)], .09, Q('3B4468'))
            if helmet > .5: helmet11(c, lw, True, mud=mud)
            return
        for s in (-1, 1): disc(c, s * .99, .16, .17); fs(c, SKL, lw * .85)
        disc(c, 0, 0, 1); fs(c, SKL, lw); c.save(); disc(c, 0, 0, .95); c.clip(); disc(c, -.24, -.18, 1.08); c.rectangle(2, -2, -4, 4); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fl8(c, 'E0A583', .62); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.restore()
        lx, ly = look[0] * .13, look[1] * .10; ink = inkk()
        for s in (-1, 1): oval(c, s * .62 + lx * .6, .46 + ly * .5, .15, .09); fl8(c, 'F2847C', .55); [(disc(c, s * .56 + q + lx, .36 + w + ly, .034), fl8(c, 'C27A50')) for q, w in ((-.13, .03), (.0, -.02), (.12, .05), (.03, .10))]
        if goggles < .5:      # her eyes: shut, two soft lines with lashes
            for s in (-1, 1):
                px, py = s * .37 + lx, .06 + ly; c.new_path(); c.arc(px, py - .10, .17, math.pi * .16, math.pi * .84); c.set_source_rgb(*ink); c.set_line_width(lw * .85); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); [line(c, [(px + .16 * math.cos(a), py - .10 + .17 * math.sin(a)), (px + .24 * math.cos(a), py - .10 + .27 * math.sin(a))], lw * .42, ink) for a in ((.5, 1.0) if s > 0 else (math.pi - .5, math.pi - 1.0))]
                b0, b1 = {'shock': (-.42, -.44), 'cross': (-.18, -.34), 'sad': (-.38, -.24), 'worry': (-.38, -.25)}.get(brow or mood, (-.30, -.33)); line(c, [(px - s * .15, py + b0), (px + s * .16, py + b1)], lw * .8, Q(mix(rgb(HRL), INK, .25)))
                curve(c, f'M{s * .74 + lx} {.02 + ly} C{s * .80 + lx} {.0 + ly} {s * .84 + lx} {-.03 + ly} {s * .88 + lx} {-.07 + ly}', lw * .4, 'C98A66', .8)
        sv(c, 'M-1.02 -.22 C-.98 -.62 -.6 -.66 -.2 -.60 C.20 -.66 .70 -.66 1.02 -.22 C.90 -.10 .80 -.14 .70 -.26 C.56 -.12 .42 -.14 .30 -.28 C.10 -.14 -.10 -.16 -.24 -.30 C-.42 -.12 -.62 -.14 -.74 -.28 C-.84 -.14 -.94 -.10 -1.02 -.22 Z'); fs(c, HRL, lw * .85)
        curve(c, f'M{lx * 1.4 - .08} {.27 + ly} C{lx * 1.4 - .05} {.40 + ly} {lx * 1.4 + .08} {.40 + ly} {lx * 1.4 + .11} {.29 + ly}', lw * .8, 'B0683E')
        if goggles > .5: goggles11(c, lw, mud, look)
        mouth9(c, {'worry': 'worry', 'sad': 'sad', 'cross': 'sad'}.get(mood, mood), talk, look, .62, lw, .27, gap=True)
        if helmet > .5: helmet11(c, lw, False, lamp, mud=mud, look=look)
        if goggles <= .5 and helmet > .5:
            with At(c, 0, .06, .92): goggles11(c, lw, mud, look, up=1.0)
        if helmet > .5: [curve(c, f'M{s * 1.04} -.18 C{s * 1.02} .40 {s * .74} .92 {s * .16} 1.02', lw * .62, '3B4468') for s in (-1, 1)]; rr(c, -.15, .95, .30, .12, .05); fs(c, '3B4468', lw * .5)
# ---------------- what she wears ----------------
def _rope11(c, x0, y0, x1, y1, w):
    """A rope across her."""
    for k in (-.55, 0, .55): nx, ny = -(y1 - y0), x1 - x0; d = math.hypot(nx, ny) + 1e-6; q = k * w / d; line(c, [(x0 + nx * q, y0 + ny * q), (x1 + nx * q, y1 + ny * q)], w * .66, inkk()); line(c, [(x0 + nx * q, y0 + ny * q), (x1 + nx * q, y1 + ny * q)], w * .40, Q('FFE9A8'))
def _suit11(c, sh, hip, w):
    x0, y0 = sh; x1, y1 = hip; line(c, [(x1 - w * .46, y1 + w * .02), (x1 + w * .46, y1 + w * .02)], w * .17, Q(STRIPE)); _rope11(c, x0 + w * .40, y0 + w * .16, x1 - w * .42, y1 + w * .02, w * .16)
def stick11(c, x, y, L_, rot=0.0, w=11, grip=1.0):
    """The long white stick with the red end. (x, y): her hand; L_: how far it goes down from there."""
    with At(c, x, y, 1, rot):
        line(c, [(0, -L_ * .10), (0, L_)], w * 1.9, inkk()); line(c, [(0, 0), (0, L_ * .74)], w, Q('F7F9FF')); line(c, [(0, L_ * .76), (0, L_ * .95)], w, Q('F0384A')); line(c, [(0, L_ * .95), (0, L_)], w, Q('F7F9FF')); line(c, [(0, -L_ * .10), (0, L_ * .06)], w * 1.35, Q('2E3350')); disc(c, 0, L_ + w * .4, w * .95); fs(c, 'F7F9FF', w * .45)
def lucy11(c, x, y, s, t=0.0, feet=None, hands=None, lean=0.0, crouch=0.0, facing=1, up=0.0, stick=None, over2=None, behind=None, glove=True, **face):
    """From head to toe. stick: angle of the stick in the front hand, or None."""
    hands = hands or ((-.15, .19), (.17, .10)); r = {}
    def over(c, sh, hip, w):
        _suit11(c, sh, hip, w)
        if over2: over2(c, sh, hip, w)
    if stick is not None:
        hip = (x - lean * s * .10, y - up * s - s * (.32 - crouch * .16)); sh = (hip[0] + math.sin(lean) * s * .24, hip[1] - math.cos(lean) * s * .24); hx, hy = sh[0] + hands[1][0] * s, sh[1] + hands[1][1] * s; L_ = max(s * .2, (y - hy) / max(.3, math.cos(stick))); stick11(c, hx, hy, L_ - s * .01, -stick, s * .020)
    return body9(c, x, y, s, lambda c, x, y, r: hlucy11(c, x, y, r, t=t, look=face.get('look', (.5 * facing, 0)), **{k: v for k, v in face.items() if k != 'look'}), coat=SUIT, legs=SUIT_D, boot='FFD34E', hand=GLOVE if glove else SKL, feet=feet, hands=hands, lean=lean, crouch=crouch, facing=facing, up=up, over=over, behind=behind, wide=1.06)
def lwalk11(c, x, y, s, t, v=1.0, face=1, sweep=True, **k):
    """She walks. The stick goes from side to side and touches the ground with every step (TAP: when sin(p) turns)."""
    p = t * 7.0 * v; return lucy11(c, x, y, s, t, feet=((.12 * math.cos(p) * face, -.05 * max(0, math.sin(p))), (-.12 * math.cos(p) * face, -.05 * max(0, -math.sin(p)))), hands=((-.12 * face, .18 + .01 * math.sin(p)), (.17 * face, .12)), facing=face, stick=face * (.42 + (.16 * math.sin(p) if sweep else 0)), sway=.6, **k)
def lb11(c, x, y, r, t=0.0, hands=None, bends=(1, -1), front=(True, True), glove=True, back=False, clean=0.0, blanket=None, rope=True, **face):
    """From the waist up. hands: offsets from the head in units of r (None: no arm). back: from behind, with CAVE RESCUE under the mud (clean: 1, washed off)."""
    lw = r * .115; a = [(x + s * r * .82, y + r * 1.74) for s in (-1, 1)]; hands = hands or ((-1.1, 3.2), (1.1, 3.2)); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]; hd = GLOVE if glove else SKL
    [arm10(c, a[i], H_[i], r, bends[i], SUIT, hd, .42) for i in (0, 1) if H_[i] and not front[i]]
    def body(c): c.new_path(); c.move_to(x - r * 1.26, y + r * 9); c.curve_to(x - r * 1.30, y + r * 1.9, x - r * 1.08, y + r * 1.14, x, y + r * 1.02); c.curve_to(x + r * 1.08, y + r * 1.14, x + r * 1.30, y + r * 1.9, x + r * 1.26, y + r * 9); c.close_path()
    body(c); fs(c, SUIT, lw); c.save(); body(c); c.clip()
    [(c.rectangle(x - r * 1.4, y + r * q, r * 2.8, r * .30), fl8(c, STRIPE)) for q in (2.62, 4.2)]
    if back:
        text(c, 'CAVE', x, y + r * 2.02, r * .56, Q('FFF6E9')); text(c, 'RESCUE', x, y + r * 2.50, r * .46, Q('FFF6E9'))
        if clean < .99: _mud(c, [(x + dx * r, y + dy * r, q * r * (1 - clean) ** .5) for dx, dy, q in ((-.55, 1.72, .30), (-.20, 1.90, .26), (.18, 1.70, .30), (.05, 2.06, .24), (.52, 1.96, .20), (-.86, 2.36, .30), (-.42, 2.44, .30), (.0, 2.30, .26), (.34, 2.48, .30), (.80, 2.30, .24), (-.70, 2.78, .2), (.2, 2.76, .22), (.9, 2.7, .16))], MUD)
    elif rope: _rope11(c, x + r * .98, y + r * 1.34, x - r * 1.05, y + r * 3.5, r * .20)
    if not back: line(c, [(x, y + r * 1.2), (x, y + r * 9)], r * .055, mix(Q(SUIT), INK, .5)); _mud(c, [(x - r * .8, y + r * 1.8, r * .17), (x - r * .62, y + r * 1.96, r * .10), (x + r * .7, y + r * 3.1, r * .2)], MUD, .9 * (1 - clean))
    c.restore(); body(c); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke(); rr(c, x - r * .60, y + r * .88, r * 1.2, r * .38, r * .18); fs(c, SUIT_D, lw * .8)
    hlucy11(c, x, y, r, t=t, back=back, **face)
    [arm10(c, a[i], H_[i], r, bends[i], SUIT, hd, .42) for i in (0, 1) if H_[i] and front[i]]
def lsit11(c, x, y, s, t=0.0, hands=None, stick=None, rope=True, glove=True, **face):
    """Sitting on the ground, facing us. (x, y): the ground under her; s: how high she sits. hands: offsets from the head in head sizes; default: on her knees."""
    r = s * .27; lw = r * .115; hy = y - s + r * 1.34; top = hy + r * 1.0
    if stick is not None: stick11(c, x + s * .42, y - s * .30, s * .30 / math.cos(stick), -stick, r * .13) if stick < 1.2 else [line(c, [(x - s * .62, y + s * .02), (x + s * .72, y + s * .05)], r * .24, inkk()), line(c, [(x - s * .62, y + s * .02), (x + s * .40, y + s * .04)], r * .13, Q('F7F9FF')), line(c, [(x + s * .42, y + s * .04), (x + s * .64, y + s * .047)], r * .13, Q('F0384A')), line(c, [(x + s * .65, y + s * .047), (x + s * .72, y + s * .05)], r * .13, Q('F7F9FF'))]
    c.new_path(); c.move_to(x - s * .24, y - s * .02); c.curve_to(x - s * .31, y - s * .22, x - s * .28, top + r * .1, x, top - r * .02); c.curve_to(x + s * .28, top + r * .1, x + s * .31, y - s * .22, x + s * .24, y - s * .02); c.close_path(); fs(c, SUIT, lw); (_rope11(c, x + s * .22, top + r * .42, x - s * .22, y - s * .20, r * .19) if rope else None)
    for k in (1, -1):
        a, b, d = (x + k * s * .10, y - s * .08), (x + k * s * .43, y - s * .11), (x - k * s * .10, y - s * .015); line(c, [a, b, d], s * .150, inkk()); line(c, [a, b, d], s * .104, Q(SUIT_D)); c.save(); c.translate(d[0] - k * s * .03, d[1]); rr(c, -s * .10, -s * .05, s * .20, s * .095, s * .04); fs(c, 'FFD34E', lw * .8); c.restore()
    H_ = [(x + h[0] * r, hy + h[1] * r) if h else None for h in (hands or ((-1.34, 2.30), (1.34, 2.30)))]
    rr(c, x - r * .60, hy + r * .84, r * 1.20, r * .38, r * .18); fs(c, SUIT_D, lw * .9); hlucy11(c, x, hy, r, t=t, **face)
    for k, h in zip((-1, 1), H_):
        if h: arm10(c, (x + k * s * .215, top + r * .56), h, r * .86, k * (-1 if h[1] > hy + r * .8 else -1), SUIT, GLOVE if glove else SKL, .42)
    return dict(head=(x, hy), r=r)
# ---------------- him: a moon that gets less and less ----------------
FACEPH = .80      # with more light than this the dark part does not reach his face
FULLMOOD = dict(worry='sad', wide='shock', grin='happy')      # what rig.head calls the moods that only face11 knows
def _fm(f): return {**f, 'mood': FULLMOOD.get(f.get('mood', 'calm'), f.get('mood', 'calm'))}
def phase11(c, x, y, r, ph, tilt=0.0, dark=(.075, .080, .19), a=.93, soft_=True):
    """The dark part of his head, drawn over it. ph: 1 full moon, .5 half, 0 new moon. The light stays on his left."""
    if ph > .995: return
    with At(c, x, y, r, tilt):
        c.save(); disc(c, 0, 0, 1.0); c.clip(); k = 1 - 2 * ph      # the edge of the light is half an ellipse: k -1 full, 0 half, 1 none
        c.new_path(); c.arc(0, 0, 1.05, -math.pi / 2, math.pi / 2); c.save(); c.scale(max(1e-3, abs(k)), 1); (c.arc(0, 0, 1.05, math.pi / 2, 3 * math.pi / 2) if k > 0 else c.arc_negative(0, 0, 1.05, math.pi / 2, -math.pi / 2)); c.restore(); c.close_path(); c.set_source_rgba(*dark, a); c.fill(); c.restore()
def moonhead11(c, x, y, r, ph=1.0, glow_=1.0, tilt=0.0, **face):
    """His head at this phase. The face stays readable in the dark part: eyes and mouth are drawn again over it."""
    if glow_ > .01 and ph > .01: glow(c, x, y, r * (2.2 + 2.0 * ph), rgb('C9D6FF'), .42 * ph ** .6 * glow_, .3)
    face.setdefault('halo', False); head(c, x, y, r, tilt=tilt, **_fm(face))
    if ph < .995: phase11(c, x, y, r, ph, tilt); (face11(c, x, y, r, tilt=tilt, a=1.0, lit=ph, **{k: v for k, v in face.items() if k != 'halo'}) if ph < FACEPH else None); capdark11(c, x, y, r, tilt, 1 - ph)
def capdark11(c, x, y, r, tilt, k):
    if k < .02: return
    with At(c, x, y, r, tilt): c.push_group(); cap(c, 1.0, .115); c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(.05, .045, .13, .72 * k); c.paint(); g = c.pop_group(); c.set_source(g); c.paint()
def face11(c, x, y, r, mood='calm', look=(0, 0), tilt=0.0, blink=0.0, talk=0.0, a=1.0, big=1.0, sweat=0.0, white=(.97, .98, 1.0), t=0.0, lit=0.0, **_):
    """Only his eyes and his mouth, light on dark, the way one sees somebody in the dark."""
    if a < .01: return
    c.push_group()
    with At(c, x, y, r, tilt):
        lx, ly = look[0] * .13, look[1] * .10; wide = mood in ('scared', 'shock', 'wide'); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for s in (-1, 1):
            px, py = s * .36 + lx, .06 + ly
            if blink > .6: line(c, [(px - .14, py + .03), (px + .14, py + .03)], .075, white)
            elif mood in ('happy', 'laugh'): c.new_path(); c.arc(px, py + .08, .15, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*(INK if s < 0 and lit > .42 else white)); c.set_line_width(.085); c.stroke()
            else:
                rx, ry = ((.225, .265) if wide else (.175, .215)); rx, ry = rx * big, ry * big; oval(c, px, py, rx, ry); fillc(c, white); q = .100 if wide else .108; oval(c, px + lx * .75, py + ly * .9, q * big, q * 1.2 * big); fillc(c, (.03, .03, .10)); disc(c, px + lx * .75 + .035, py + ly * .9 - .045, .030); fillc(c, white)
                if mood in ('tired', 'smug'): sun_ = s < 0 and lit > .36; c.save(); oval(c, px, py, rx * 1.04, ry * 1.04); c.clip(); c.rectangle(px - .3, py - .32, .6, .30); c.set_source_rgb(*(MOON if sun_ else (.075, .08, .19))); c.fill(); c.restore(); line(c, [(px - .19, py - .03), (px + .19, py - .03)], .06, INK if sun_ else white)
            if mood in ('scared', 'sad', 'worry', 'shock', 'wide'): line(c, [(px - s * .16, py - .44 * big), (px + s * .15, py - .32 * big)], .06, white, .85)
        my = .50 + ly
        if talk > .08: oval(c, lx, my, .14, .05 + .12 * min(1, talk)); fillc(c, white)
        elif mood in ('scared',): poly(c, [(lx - .22 + .44 * i / 6, my + (.06 if i % 2 else -.02)) for i in range(7)], False); c.set_source_rgb(*white); c.set_line_width(.07); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        elif mood in ('sad', 'worry'): c.new_path(); c.arc(lx, my + .18, .17, math.pi * 1.2, math.pi * 1.8); c.set_source_rgb(*white); c.set_line_width(.07); c.stroke()
        elif mood in ('shock', 'wide'): oval(c, lx, my + .04, .09, .12); fillc(c, white)
        elif mood in ('smug', 'tired'): c.new_path(); c.move_to(lx - .17, my + .02); c.curve_to(lx, my + .10, lx + .15, my + .05, lx + .24, my - .08); c.set_source_rgb(*white); c.set_line_width(.07); c.stroke()
        elif mood == 'grin': c.new_path(); c.move_to(lx - .30, my - .10); c.curve_to(lx - .22, my + .14, lx + .22, my + .14, lx + .30, my - .10); c.close_path(); c.set_source_rgb(*INK); c.set_line_width(.09); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); fillc(c, white); [line(c, [(lx - .20 + .10 * i, my - .10), (lx - .17 + .085 * i, my + .07)], .022, (.03, .03, .10)) for i in range(5)]
        else: c.new_path(); c.arc(lx, my - .12, .18, math.pi * .2, math.pi * .8); c.set_source_rgb(*white); c.set_line_width(.07); c.stroke()
        if sweat > .02: q = (t * .7) % 1; sv(c, f'M-.74 {-.10 + .5 * q} C-.62 {.06 + .5 * q} -.66 {.16 + .5 * q} -.74 {.16 + .5 * q} C-.82 {.16 + .5 * q} -.86 {.06 + .5 * q} -.74 {-.10 + .5 * q} Z'); fillc(c, (.62, .80, 1.0), sweat * (1 - q))
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(min(1, a))
def him11(c, x, y, s, ph=1.0, t=0.0, facing=1, lantern_=None, glow_=1.0, **k):
    """Our hero from head to toe, his head at phase ph. lantern_: brightness of the lantern in his front hand, None: no lantern."""
    face = {q: k.pop(q) for q in list(k) if q in ('mood', 'look', 'tilt', 'blink', 'talk')}; hands = k.get('hands')
    r = hero(c, x, y, s, facing=facing, halo=False, **k, **_fm(face)); hd, q = r['head'], r['r']
    if ph < .995: phase11(c, hd[0], hd[1], q, ph); (face11(c, hd[0], hd[1], q, lit=ph, **face) if ph < FACEPH else None); capdark11(c, hd[0], hd[1], q, face.get('tilt', 0), 1 - ph)
    if glow_ > .01 and ph > .01: glow(c, hd[0], hd[1], q * (1.6 + 1.9 * ph), rgb('C9D6FF'), .30 * ph ** .6 * glow_)
    if lantern_ is not None: h = (hands or ((-.15, .19), (.15, .19)))[1]; lantern(c, r['shoulder'][0] + h[0] * s, r['shoulder'][1] + h[1] * s + s * .075, s * .15, lantern_)
    return r
def hwalk11(c, x, y, s, t, ph=1.0, v=1.0, face=1, arms=None, **k):
    p = t * 7.0 * v; return him11(c, x, y, s, ph, t, facing=face, feet=((.13 * math.cos(p) * face, -.05 * max(0, math.sin(p))), (-.13 * math.cos(p) * face, -.05 * max(0, -math.sin(p)))), hands=arms or ((-.13 * face, .18 + .02 * math.sin(p)), (.16 * face, .13 - .02 * math.sin(p))), **k)
def hsit11(c, x, y, s, t=0.0, ph=1.0, hug=1.0, glow_=1.0, cross=False, **face):
    """He sits."""
    r = sit(c, x, y, s, t, hug=hug, cross=cross, **_fm(face)); hd, q = r['head'], r['r']; f = {k: v for k, v in face.items() if k in ('mood', 'look', 'tilt', 'blink', 'talk')}
    if ph < .995: phase11(c, hd[0], hd[1], q, ph, f.get('tilt', 0)); (face11(c, hd[0], hd[1], q, lit=ph, **f) if ph < FACEPH else None); capdark11(c, hd[0], hd[1], q, f.get('tilt', 0), 1 - ph)
    if glow_ > .01 and ph > .01: glow(c, hd[0], hd[1], q * (1.6 + 1.9 * ph), rgb('C9D6FF'), .30 * ph ** .6 * glow_)
    return r
def hb11(c, x, y, r, t=0.0, ph=1.0, glow_=1.0, hands=None, bends=(1, -1), front=(True, True), pack=True, shiver=0.0, **face):
    """From the waist up."""
    if glow_ > .01 and ph > .01: glow(c, x, y, r * (1.8 + 1.8 * ph), rgb('C9D6FF'), .40 * ph ** .6 * glow_, .25)
    back_ = [h if h and not front[i] else None for i, h in enumerate(hands or ((-1.0, 3.2), (1.0, 3.2)))]; fr = [h if h and front[i] else None for i, h in enumerate(hands or ((-1.0, 3.2), (1.0, 3.2)))]
    f = {k: v for k, v in face.items() if k in ('mood', 'look', 'tilt', 'blink', 'talk', 'spark')}; bust(c, x, y, r, t, hands=hands, bends=bends, front=front, pack=pack, shiver=shiver, halo=False, **_fm(f))
    if ph < .995:
        sx = shiver * r * .022 * math.sin(t * 58); sy = shiver * r * .012 * math.sin(t * 47 + 1); phase11(c, x + sx, y + sy, r, ph, f.get('tilt', 0)); (face11(c, x + sx, y + sy, r, sweat=face.get('sweat', 0), t=t, lit=ph, **{k: v for k, v in f.items() if k != 'spark'}) if ph < FACEPH else None); capdark11(c, x + sx, y + sy, r, f.get('tilt', 0), 1 - ph); a = ((x - r * .82, y + r * 1.75), (x + r * .82, y + r * 1.75))
        for i in (0, 1):
            if fr[i] and fr[i][1] < 1.3: sleeve(c, a[i], (x + fr[i][0] * r, y + fr[i][1] * r), r, bends[i])
def helmet_him11(c, x, y, r, tilt=0.0, col='FFC23D', lamp=0.0, dots='ow'):
    """The helmet she gives him in the end, over his cap."""
    with At(c, x, y, r, tilt):
        d = 'M-1.12 -.28 C-1.22 -1.00 -.72 -1.52 0 -1.52 C.72 -1.52 1.22 -1.00 1.12 -.28 C.70 -.50 -.70 -.50 -1.12 -.28 Z'; sv(c, d); fs(c, col, .105); c.save(); sv(c, d); c.clip(); oval(c, -.58, -1.08, .24, .11, -.62); fillc(c, (1, 1, 1), .40); [curve(c, f'M{k * .45} -1.54 C{k * .95} -1.26 {k * 1.25} -.86 {k * 1.22} -.40', .14, mix(rgb(col), INK, .25), .5) for k in (-.46, .46)]; c.restore()
        sv(c, 'M-1.20 -.30 C-.72 -.56 .72 -.56 1.20 -.30 C1.12 -.10 .62 -.30 0 -.30 C-.62 -.30 -1.12 -.10 -1.20 -.30 Z'); fs(c, mix(rgb(col), INK, .18), .095); dots11(c, dots, .0, -.92, .085, INK)
if __name__ == '__main__':
    import sys
    def draw(c, t):
        i = int(t); c.set_source_rgb(*rgb(('C98F6B', '1B1430')[i % 2])); c.paint(); u = 1.3
        if i == 0:
            lb11(c, 250, 330, 135, u, talk=.0); lb11(c, 700, 330, 135, u, talk=.7, mood='happy', look=(-.6, 0)); lb11(c, 1150, 330, 135, u, goggles=0, mood='calm'); lb11(c, 1620, 330, 135, u, back=True)
            lucy11(c, 180, 1050, 400, u, stick=.4); lwalk11(c, 520, 1050, 400, u); lsit11(c, 900, 1040, 330, u, stick=1.5); lsit11(c, 1300, 1040, 330, u, goggles=0, mood='happy'); him11(c, 1600, 1050, 400, 1.0, u, lantern_=1.0); him11(c, 1800, 1050, 400, .5, u)
        else:
            for j, ph in enumerate((1, .72, .5, .25, .08, 0)): hb11(c, 180 + 310 * j, 300, 110, u, ph, mood='calm', look=(.3, 0))
            for j, m in enumerate(('scared', 'happy', 'worry', 'grin', 'wide', 'smug')): face11(c, 180 + 310 * j, 720, 110, mood=m, t=u, sweat=1)
            hsit11(c, 300, 1050, 260, u, .5); hsit11(c, 700, 1050, 260, u, 0, mood='scared'); dots11(c, 'soup', 1200, 980, 30, ghost=.4); helmet_him11(c, 1650, 980, 80)
    stills(draw, (0, 1), sys.argv[1], 1, .5)
