"""Things and rooms of Lower Pickle (Long 4): instruments, the big drum, his kitchen, fridges with the plan in crayon, the list, the map of the town, cans, radio, can openers, river and bridge, football field, doctor, and the badge in the corner that counts who is together and how much of him is still human."""
from pickletown import *
import rig as _rig
_M0 = (_rig.MOON, _rig.MOON_S, _rig.CRATER)
def zombify(v):
    """How much of the hero has turned: 0 as always, 1 a zombie. The kit's head() reads these colours."""
    v = clamp(v); _rig.MOON, _rig.MOON_S, _rig.CRATER = mix(_M0[0], rgb('A9CC92'), .92 * v), mix(_M0[1], rgb('7FA878'), .92 * v), mix(_M0[2], rgb('86AE80'), .92 * v)
HURT = [0.0]      # 1 from the bite on: a bandage on his right mitten (the one on our right)
def bandage(c, x, y, r, rot=0.0): c.save(); c.translate(x, y); c.rotate(rot); rr(c, -r * 1.02, -r * .52, r * 2.04, r * 1.04, r * .3); fill_stroke(c, Q('FFFDF6', max(.7, AMB[0])), r * .22, inkk()); [line(c, [(-r * .9, q * r), (r * .9, (q + .22) * r)], r * .10, inkk(), .45) for q in (-.26, .04)]; c.restore()
def him4(c, x, y, s, t=0.0, facing=1, hands=None, drum=False, stick=0.0, ribbon=1.0, lit=None, **k):
    """The hero, whole, with the ribbon on his pack (runstory.heropack), in the light of the scene."""
    hands = hands or ((-.15, .19), (.15, .19)); r = heropack(c, x, y, s, t, ribbon, facing, max(.55, AMB[0]) if lit is None else lit, hands=hands, **k); kk = AMB[0] if lit is None else lit
    if HURT[0] > .5 and hands[1]: bandage(c, r['shoulder'][0] + hands[1][0] * s, r['shoulder'][1] + hands[1][1] * s, s * .040)
    return r
def shade4(c, a=None, col=None):
    """The darkness of the scene over him, for close pictures: bust() draws in daylight colours."""
    a = (1 - AMB[0]) * .55 if a is None else a; wash(c, col or AMB[1], a)

# ---------------- instruments ----------------
BR, BRD = 'F6C445', 'C98A2E'
def tube(c, P, w, col=BR): line(c, P, w * 1.0 + .022, inkk()); line(c, P, w, Q(col)); line(c, [(a - w * .18, b - w * .22) for a, b in P], w * .22, mix(Q(col), (1, 1, 1), .6), .8)
def bellmouth(c, x, y, r, rot=0.0, flat=.55, logo=False): c.save(); c.translate(x, y); c.rotate(rot); oval(c, 0, 0, r, r * flat); fill_stroke(c, Q(BR), .020, inkk()); oval(c, 0, 0, r * .74, r * .74 * flat); fillc(c, mix(Q(BRD), inkk(), .35)); c.restore()
def instr(c, kind, t=0.0, u=0.0, z=1.0, seed=0):
    """In body units, the shoulder at (0, 0). u: 0..1 where the slide is, how far the plates are apart, or the beat. Returns the two hands (from the shoulder)."""
    ink = inkk(); wb = .010 * math.sin(t * 2 + seed)
    if kind == 'sousa':
        P = [(-.02, .30), (.22, .28), (.27, .02), (.14, -.22), (-.14, -.26), (-.26, -.06), (-.20, .20), (-.02, .30)]; tube(c, bez([(0, .33), ((.34, .33), (.36, -.12), (.10, -.24)), ((-.10, -.34), (-.34, -.20), (-.26, .10)), ((-.22, .24), (-.12, .31), (0, .33))]), .062); tube(c, bez([(.10, -.22), ((.04, -.40), (-.06, -.46), (-.10, -.52))]), .050); c.save(); c.translate(-.06, -.60 + wb); oval(c, 0, 0, .27, .25); fill_stroke(c, Q(BR), .024, ink); oval(c, 0, 0, .205, .19); fillc(c, mix(Q(BRD), ink, .25)); c.restore(); pickle4(c, -.06, -.60 + wb, .095, .3); return ((-.17, .17), (.15, .10))
    if kind == 'bone':
        s = lerp(.02, .24, u); tube(c, [(-.02, -.055), (.30 + s, .055)], .020); tube(c, [(-.02, -.010), (.30 + s, .100)], .020); line(c, [(.30 + s, .055), (.32 + s, .080), (.30 + s, .100)], .030, ink); line(c, [(.30 + s, .055), (.32 + s, .080), (.30 + s, .100)], .014, Q(BR)); tube(c, [(-.02, -.075), (-.02, .01)], .016); tube(c, [(-.02, -.075), (.13, -.028)], .024); poly(c, [(.12, -.055), (.30, -.085), (.33, .055), (.12, -.002)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q(BR), .020, ink); c.save(); c.translate(.315, -.015); c.rotate(-.25); oval(c, 0, 0, .030, .078); fill_stroke(c, mix(Q(BRD), ink, .2), .018, ink); c.restore(); return ((.05, .01), (.20 + s * .9, .06))
    if kind == 'trump': tube(c, [(.02, -.045), (.24, -.030)], .022); rr(c, .07, -.050, .10, .055, .026); c.set_source_rgb(*ink); c.set_line_width(.040); c.stroke_preserve(); c.set_source_rgb(*Q(BR)); c.set_line_width(.018); c.stroke(); [line(c, [(q, -.050), (q, -.085)], .016, ink) for q in (.10, .125, .15)]; poly(c, [(.22, -.046), (.33, -.095), (.33, .035), (.22, -.014)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q(BR), .020, ink); oval(c, .33, -.030, .022, .066); fill_stroke(c, mix(Q(BRD), ink, .2), .016, ink); return ((.10, .0), (.17, -.005))
    if kind == 'clari': line(c, [(.02, -.045), (.13, .23)], .046, ink); line(c, [(.02, -.045), (.13, .23)], .024, mix(Q('2A2F42'), (1, 1, 1), .15)); poly(c, [(.10, .21), (.15, .19), (.19, .28), (.10, .31)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q('2A2F42'), .018, ink); [(c.new_path(), c.arc(.02 + .11 * q, -.045 + .275 * q, .008, 0, 2 * math.pi), fillc(c, Q(BR))) for q in (.3, .42, .56, .7, .82)]; return ((.06, .07), (.10, .15))
    if kind == 'pic': line(c, [(.01, -.050), (.23, -.028)], .040, ink); line(c, [(.01, -.050), (.23, -.028)], .020, Q('D8DDEE')); return ((.09, -.02), (.18, -.012))
    if kind == 'cymb':
        d = lerp(.03, .15, u); [(c.save(), c.translate(k * d + .02, .09 - .02 * u), c.rotate(k * .25), oval(c, 0, 0, .034, .125), c.restore(), fill_stroke(c, Q(BR), .018, ink)) for k in (-1, 1)]; return ((-d - .03, .09 - .02 * u), (d + .07, .09 - .02 * u))
    if kind == 'glock': poly(c, [(-.17, .20), (.17, .20), (.13, .30), (-.13, .30)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q('D8DDEE'), .018, ink); [(rr(c, -.145 + i * .042, .205, .030, .085 - abs(i - 3) * .006, .006), fillc(c, Q(('E8354A', 'F2A83C', 'F6E05A', '5DAF7A', '3E8FC4', '9A6FC0', 'E58AA8')[i]))) for i in range(7)]; h = .05 * u; line(c, [(.14, .10 + h), (.05, .19 + h * .6)], .012, ink); c.new_path(); c.arc(.05, .19 + h * .6, .014, 0, 2 * math.pi); fill_stroke(c, Q('E8354A'), .010, ink); return ((-.16, .22), (.14, .10 + h))
    if kind == 'tri': c.save(); c.translate(.17, .02); line(c, [(0, -.06), (-.055, .05), (.055, .05), (0, -.06)], .024, ink); line(c, [(0, -.06), (-.055, .05), (.055, .05), (0, -.06)], .010, Q('D8DDEE')); c.restore(); line(c, [(.06, .13), (.13 + .02 * u, .07)], .014, ink); return ((.06, .13), (.17, -.06))
    if kind == 'mace': line(c, [(.17, .40), (.17, -.42)], .034, ink); line(c, [(.17, .40), (.17, -.42)], .016, Q('FFFDF6')); c.new_path(); c.arc(.17, -.46, .052, 0, 2 * math.pi); fill_stroke(c, Q(BR), .018, ink); return ((-.14, .18), (.17, .02 - .06 * u))
    return None
def musician(c, x, y, s, i, t, u=0.0, z=1.0, walk=None, face=1, look=(0, 0), mood=None, **k):
    """Number i of the Marching Pickles, playing. u: see instr()."""
    p = BAND[i % 19]; kind = p.prop; H_ = []
    if kind == 'sousa':
        def behind(c): c.save(); c.scale(face, 1); instr(c, kind, t, u, z, i); c.restore()
        h = ((-.17, .17), (.15, .10)); h = h if face > 0 else ((-.15, .10), (.17, .17)); return zed(c, x, y, s, p, t, z, hands=h, seed=i, walk=walk, face=face, look=look, mood=mood, talk=.35 if u >= 0 else 0, front=lambda c: (tube(c, bez([(.0 * face, -.045), ((.10 * face, .02), (.22 * face, .05), (.27 * face, .06))]), .028)), behind=behind, **k)
    hh = instr_hands(kind, u); h = tuple((a * face, b) for a, b in hh); h = h if face > 0 else h[::-1]
    def front(c): c.save(); c.scale(face, 1); instr(c, kind, t, u, z, i); c.restore()
    return zed(c, x, y, s, p, t, z, hands=h, seed=i, walk=walk, face=face, look=look, mood=mood, front=front, **k)
def instr_hands(kind, u):
    s = lerp(.02, .24, u); d = lerp(.03, .15, u); return {'bone': ((.05, .01), (.20 + s * .9, .06)), 'trump': ((.10, .0), (.17, -.005)), 'clari': ((.06, .07), (.10, .15)), 'pic': ((.09, -.02), (.18, -.012)), 'cymb': ((-d - .03, .09 - .02 * u), (d + .07, .09 - .02 * u)), 'glock': ((-.16, .22), (.14, .10 + .05 * u)), 'tri': ((.06, .13), (.17, -.06)), 'mace': ((-.14, .18), (.17, .02 - .06 * u)), 'sousa': ((-.17, .17), (.15, .10))}[kind]
def drum4(c, x, y, r, hit=0.0, rot=0.0, lit=None, side=False, shake=0.0):
    """The big drum of the Marching Pickles. x, y: its middle. side: the shell from the front (he marches towards us)."""
    ink = inkk(); q = (lambda v: Q(v)) if lit is None else (lambda v: Q(v, lit)); c.save(); c.translate(x, y); c.rotate(rot + shake * .03); k = 1 + .035 * hit
    if side:
        w = r * .62; [None for _ in ()]; rr(c, -w, -r, 2 * w, 2 * r, r * .16); fill_stroke(c, q('1F8A52'), r * .06, ink); [(line(c, [(-w * .8, -r * .92 + i * r * .46), (w * .8, -r * .92 + i * r * .46 + (r * .30 if i % 2 else -r * .10))], r * .045, ink, .75)) for i in range(5)]
        for a in (-1, 1): rr(c, a * w - r * .13, -r * 1.05, r * .26, r * 2.10, r * .12); fill_stroke(c, q('F6C445'), r * .06, ink); oval(c, a * (w + r * .10 + r * .05 * hit), 0, r * .07, r * .86); fill_stroke(c, q('FFF8E6'), r * .045, ink)
        c.restore(); return
    c.new_path(); c.arc(0, 0, r * 1.06, 0, 2 * math.pi); fill_stroke(c, q('F6C445'), r * .06, ink); [(c.save(), c.rotate(i * math.pi / 4 + .2), rr(c, -r * .07, -r * 1.16, r * .14, r * .20, r * .03), fill_stroke(c, q('D8DDEE'), r * .04, ink), c.restore()) for i in range(8)]; c.new_path(); c.arc(0, 0, r * .90 * k, 0, 2 * math.pi); fill_stroke(c, q('FFF8E6'), r * .05, ink); c.new_path(); c.arc(0, 0, r * .90 * k, 0, 2 * math.pi); c.save(); c.clip(); c.arc(r * .3, r * .35, r * 1.0, 0, 2 * math.pi); c.rectangle(-r * 2, -r * 2, r * 4, r * 4); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fillc(c, q('E3D6C6'), .8); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.restore()
    arctext(c, 'THE MARCHING', 0, r * .10, r * .62, -.98, .98, r * .17, q('1F8A52')); text(c, 'PICKLES', 0, r * .66, r * .27, q('1F8A52'), track=r * .012); pickle4(c, 0, r * .10, r * .34, .25, hat=True, lit=lit); c.restore()
def mallet4(c, x, y, L_, rot=0.0):
    """A drum stick with a big soft head; x, y: where the hand holds it."""
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(rot); line(c, [(0, L_ * .22), (0, -L_ * .74)], L_ * .13, ink); line(c, [(0, L_ * .22), (0, -L_ * .74)], L_ * .065, Q('D9A05A')); oval(c, 0, -L_ * .86, L_ * .22, L_ * .19); fill_stroke(c, Q('FFF6E9'), L_ * .055, ink); oval(c, -L_ * .06, -L_ * .91, L_ * .07, L_ * .05); fillc(c, (1, 1, 1), .8); c.restore()
def drummer(c, x, y, s, t, beat=0.0, walk=None, facing=1, mood='calm', look=(.5, 0), lean=0.0, arm=1.0, bob=0.0, sw=None, **k):
    """Him with the drum on his belly, from the side. beat: 1 right on the hit, falling to 0 (the skin); sw: the stick, 1 on the skin, 0 raised behind his shoulder (never in front of his face); arm 0: it hangs down."""
    ph = walk; feet = None; sw = beat if sw is None else sw
    if walk is not None: st = .12; feet = ((st * math.cos(ph) * facing, -.055 * max(0, math.sin(ph))), (-st * math.cos(ph) * facing, -.055 * max(0, -math.sin(ph)))); bob = s * .016 * abs(math.sin(ph))
    up = 1 - sw; hx, hy = lerp(.095, -.235, up), lerp(.120, -.030, up) + .20 * math.sin(math.pi * up); hx = facing * lerp(-.02, hx, arm); hy = lerp(.27, hy, arm)
    r = him4(c, x, y - bob, s, t, facing, hands=((facing * .24, .10), (hx, hy)), feet=feet, lean=lean, mood=mood, look=look, ribbon=1.0, **k); sh = r['shoulder']; dx, dy, R_ = sh[0] + facing * s * .235, sh[1] + s * .155, s * .205; line(c, [(sh[0] - s * .05, sh[1] + s * .02), (dx, dy - R_ * .6)], s * .030, inkk()); line(c, [(sh[0] - s * .05, sh[1] + s * .02), (dx, dy - R_ * .6)], s * .015, Q('F6F2E8')); drum4(c, dx, dy, R_, beat, .02 * math.sin(t * 5)); head(c, r['head'][0], r['head'][1], r['r'], mood=mood, look=look, halo=False, **{a: b for a, b in k.items() if a in ('blink', 'talk', 'tilt')})
    h = (sh[0] + hx * s, sh[1] + hy * s); a = (sh[0], sh[1] + s * .045); e = joint(*a, *h, s * .13, s * .13, facing if sw * arm > .45 or arm < .5 else -facing); w = s * .050; limb(c, [a, e, h], w * 1.75); limb(c, [a, e, h], w * .98, TEAL); rot = facing * lerp(2.8, lerp(1.35, -.60, min(1, up * 1.45)), arm); mallet4(c, h[0], h[1], s * .24, rot); c.new_path(); c.arc(*h, w * .80, 0, 2 * math.pi); fill_stroke(c, EMBER, w * .42)
    if HURT[0] > .5: bandage(c, h[0], h[1], s * .040, rot)
    return r

# ---------------- hand in hand ----------------
def chain4(c, P, t=0.0, z=1.0, walk=None, face=1, ends=(None, None), look=(0, 0), mood=None, swing=1.0, extra=None):
    """People in a row who hold hands. P: [(who, x, y, s)] from left to right (a string is a key of FAM); walk: a phase, everybody a little later. ends: points the outer hands hold, or None. Their hands are drawn last."""
    N = []
    for i, (p, x, y, s) in enumerate(P): p = FAM[p] if isinstance(p, str) else p; S = s * p.h; sy = -.60 if p.kid else -.70; N.append((p, x, y, S, y + sy * S))
    J = [((a[1] + b[1]) / 2, max(a[4] + .20 * a[3], b[4] + .10 * b[3]) if abs(a[3] - b[3]) > 40 else (a[4] + b[4]) / 2 + .24 * min(a[3], b[3])) for a, b in zip(N, N[1:])]; J = [(jx, jy + 7 * swing * math.sin(t * 2.2 + i)) for i, (jx, jy) in enumerate(J)]; out = []
    for i, (p, x, y, S, syy) in enumerate(N):
        l = J[i - 1] if i else ends[0]; r = J[i] if i < len(J) else ends[1]; f = lambda q, d: ((q[0] - x) / S, (q[1] - syy) / S) if q else (d * .15, .27 if not p.kid else .20); w = None if walk is None else walk + i * 1.1
        out.append(zed(c, x, y, P[i][3], p, t, z if not isinstance(z, (list, tuple)) else z[i], hands=(f(l, -1), f(r, 1)), seed=i, walk=w, face=face, look=look if not isinstance(look, list) else look[i], mood=mood if not isinstance(mood, list) else mood[i], arms='hold'))
    for (jx, jy), a, b in zip(J, N, N[1:]):
        for (p, x, y, S, syy), k in ((a, -1), (b, 1)): c.new_path(); c.arc(jx + k * S * .012, jy, S * .036 * (1.15 if p.kid else 1), 0, 2 * math.pi); fill_stroke(c, Q(skinof(p, z if not isinstance(z, (list, tuple)) else z[0])) if p.pat != 'suit' else Q(p.top), S * .018, inkk())
    return out

# ---------------- cans, openers, soap: his list ----------------
def can4(c, x, y, s, name='SOUP', col='E2572E', dent=0.0, open_=0.0, lit=None, rot=0.0):
    """x, y: middle of its foot, s: height."""
    ink = inkk(); q = (lambda v: Q(v)) if lit is None else (lambda v: Q(v, lit)); w = s * .72; c.save(); c.translate(x, y); c.rotate(rot); c.new_path(); c.move_to(-w / 2, -s * .93); c.line_to(-w / 2 + dent * s * .12, -s * .5); c.line_to(-w / 2, -s * .06); c.curve_to(-w * .4, s * .04, w * .4, s * .04, w / 2, -s * .06); c.line_to(w / 2, -s * .93); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('D8DDEE'), s * .055, ink); c.save(); c.new_path(); c.move_to(-w / 2, -s * .80); c.line_to(-w / 2 + dent * s * .12, -s * .5); c.line_to(-w / 2, -s * .16); c.curve_to(-w * .4, -s * .07, w * .4, -s * .07, w / 2, -s * .16); c.line_to(w / 2, -s * .80); c.curve_to(w * .4, -s * .72, -w * .4, -s * .72, -w / 2, -s * .80); c.close_path(); fill_stroke(c, q(col), s * .035, ink); c.restore(); oval(c, 0, -s * .40, w * .36, s * .155); fillc(c, q('FFF6E9')); text(c, name, 0, -s * .345, s * .155 if len(name) < 5 else s * .115, q('C93A46')); oval(c, 0, -s * .93, w / 2, s * .085); fill_stroke(c, q('D8DDEE') if open_ < .5 else q('C9502E'), s * .05, ink)
    if open_ > .5: c.save(); c.translate(-w * .42, -s * 1.02); c.rotate(-1.0); oval(c, 0, 0, w * .48, s * .07); fill_stroke(c, q('D8DDEE'), s * .045, ink); c.restore()
    else: oval(c, 0, -s * .93, w * .34, s * .05); c.set_source_rgba(*ink, .4); c.set_line_width(s * .02); c.stroke()
    c.restore()
def ecan4(c, x, y, s, on=1.0, t=0.0):
    """The electric can opener."""
    ink = inkk(); rr(c, x - s * .30, y - s * 1.0, s * .60, s, s * .12); fill_stroke(c, Q('2BB5A8'), s * .05, ink); rr(c, x - s * .22, y - s * .92, s * .44, s * .30, s * .06); fill_stroke(c, Q('F6F2E8'), s * .035, ink); c.new_path(); c.arc(x + s * .02, y - s * .70, s * .075, 0, 2 * math.pi); fill_stroke(c, Q('D8DDEE'), s * .035, ink); [line(c, [(x + s * .02, y - s * .70), (x + s * .02 + math.cos(a) * s * .06, y - s * .70 + math.sin(a) * s * .06)], s * .016, ink) for a in (t * 6 * on, t * 6 * on + 2.09, t * 6 * on + 4.19)]; rr(c, x - s * .20, y - s * .36, s * .40, s * .10, s * .04); fillc(c, mix(Q('FF6438'), (1, 1, .8), .2) if on > .5 else Q('7A4A3C')); c.set_source_rgb(*ink); c.set_line_width(s * .03); c.rectangle(0, 0, 0, 0); c.new_path(); c.arc(x + s * .20, y - s * .16, s * .03, 0, 2 * math.pi); fillc(c, '6BFF9A' if on > .5 else ink)
    c.new_path(); c.move_to(x + s * .28, y - s * .14); c.curve_to(x + s * .62, y - s * .05, x + s * .40, y - s * .46, x + s * .78, y - s * .40); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*ink); c.set_line_width(s * .055); c.stroke(); rr(c, x + s * .74, y - s * .50, s * .20, s * .20, s * .05); fill_stroke(c, Q('3A4060'), s * .035, ink); [line(c, [(x + s * .94, y - s * q), (x + s * 1.04, y - s * q)], s * .035, ink) for q in (.44, .36)]
def hcan4(c, x, y, s, rot=0.0, turn=0.0, shine=0.0):
    """A can opener with a handle. The most beautiful thing in this film."""
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if shine > .02: glow(c, 0, .1, 1.5, rgb('FFE08A'), .75 * shine)
    for k in (-1, 1): line(c, [(k * .05, -.18), (k * .13, .25), (k * .10, .86)], .17, ink); line(c, [(k * .05, -.18), (k * .13, .25), (k * .10, .86)], .105, Q('E8354A', max(.8, AMB[0]))); line(c, [(k * .12 - .02, .30), (k * .10 - .02, .78)], .022, (1, 1, 1), .7)
    rr(c, -.15, -.46, .30, .42, .08); fill_stroke(c, Q('D8DDEE', max(.8, AMB[0])), .045, ink); c.new_path(); c.arc(-.02, -.44, .15, 0, 2 * math.pi); fill_stroke(c, Q('C4CADF', max(.8, AMB[0])), .045, ink); [line(c, [(-.02 + math.cos(a + turn) * .10, -.44 + math.sin(a + turn) * .10), (-.02 + math.cos(a + turn) * .17, -.44 + math.sin(a + turn) * .17)], .03, ink) for a in [i * math.pi / 5 for i in range(10)]]
    c.save(); c.translate(.10, -.24); c.rotate(turn); rr(c, -.24, -.052, .48, .104, .05); fill_stroke(c, Q('B8C0D8', max(.8, AMB[0])), .040, ink); [(c.new_path(), c.arc(k * .19, 0, .070, 0, 2 * math.pi), fill_stroke(c, Q('B8C0D8', max(.8, AMB[0])), .040, ink)) for k in (-1, 1)]; c.new_path(); c.arc(0, 0, .035, 0, 2 * math.pi); fillc(c, ink); c.restore(); c.restore()
def jug4(c, x, y, s, lab='1 GALLON'):
    ink = inkk(); c.new_path(); c.move_to(x - s * .30, y); c.line_to(x - s * .32, y - s * .52); c.curve_to(x - s * .32, y - s * .74, x - s * .12, y - s * .74, x - s * .10, y - s * .88); c.line_to(x + s * .08, y - s * .88); c.curve_to(x + s * .10, y - s * .74, x + s * .32, y - s * .74, x + s * .32, y - s * .52); c.line_to(x + s * .30, y); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(Q('BFE6FA'), Q('5CB8E8'), .35), s * .045, ink); line(c, bez([(x + s * .20, y - s * .66), ((x + s * .46, y - s * .72), (x + s * .46, y - s * .40), (x + s * .27, y - s * .36))]), s * .10, ink); line(c, bez([(x + s * .20, y - s * .66), ((x + s * .46, y - s * .72), (x + s * .46, y - s * .40), (x + s * .27, y - s * .36))]), s * .05, Q('BFE6FA')); rr(c, x - s * .12, y - s * 1.0, s * .22, s * .13, s * .03); fill_stroke(c, Q('2F6BD8'), s * .04, ink); rr(c, x - s * .29, y - s * .42, s * .50, s * .24, s * .04); fill_stroke(c, Q('FFF6E9'), s * .03, ink); text(c, lab, x - s * .04, y - s * .265, s * .098, INK); line(c, [(x - s * .20, y - s * .56), (x - s * .20, y - s * .48)], s * .04, (1, 1, 1), .8)
def lamp4(c, x, y, s, rot=0.0, on=0.0): torch3(c, x, y, s, rot, on)
def soap4(c, x, y, s, t=0.0, foam=0.0):
    ink = inkk(); rr(c, x - s * .5, y - s * .42, s, s * .42, s * .15); fill_stroke(c, Q('F7A8C4'), s * .05, ink); rr(c, x - s * .36, y - s * .34, s * .72, s * .20, s * .09); c.set_source_rgba(*mix(Q('F7A8C4'), ink, .35), .8); c.set_line_width(s * .025); c.stroke(); text(c, 'SOAP', x, y - s * .185, s * .15, mix(Q('F7A8C4'), ink, .55)); [(c.new_path(), c.arc(x + a * s, y - s * .42 - b * s - 3 * math.sin(t * 2 + i), r * s, 0, 2 * math.pi), c.set_source_rgba(1, 1, 1, .85), c.fill_preserve(), c.set_source_rgb(*ink), c.set_line_width(s * .022), c.stroke()) for i, (a, b, r) in enumerate(((-.36, .10, .10), (-.22, .24, .07), (.34, .14, .12), (.46, .32, .06), (.12, .10, .08)))]
def towel4(c, x, y, s):
    ink = inkk(); [(rr(c, x - s * .5, y - s * (.16 * (i + 1)), s, s * .17, s * .07), fill_stroke(c, Q(('7AC4E8', 'FFF6E9', '7AC4E8')[i]), s * .04, ink)) for i in range(3)]; [line(c, [(x + s * q, y - s * .47), (x + s * q, y - s * .02)], s * .03, Q('E8354A'), .8) for q in (.28, .36)]
def radio4(c, x, y, s, t=0.0, on=1.0, crank=0.0):
    """A radio with a crank. x, y: middle of its foot."""
    ink = inkk(); line(c, [(x + s * .36, y - s * .62), (x + s * .62, y - s * 1.22)], s * .045, ink); line(c, [(x + s * .36, y - s * .62), (x + s * .62, y - s * 1.22)], s * .018, Q('D8DDEE')); rr(c, x - s * .55, y - s * .66, s * 1.10, s * .66, s * .10); fill_stroke(c, Q('E8B03C'), s * .045, ink); c.new_path(); c.arc(x - s * .26, y - s * .32, s * .21, 0, 2 * math.pi); fill_stroke(c, Q('3A4060'), s * .035, ink); [(c.new_path(), c.arc(x - s * .26, y - s * .32, s * q, 0, 2 * math.pi), c.set_source_rgba(*Q('8E9AC8'), .8), c.set_line_width(s * .015), c.stroke()) for q in (.06, .11, .16)]; rr(c, x + s * .04, y - s * .55, s * .42, s * .20, s * .03); fill_stroke(c, mix(Q('3A4060'), rgb('9BFFC4'), .75 * on), s * .03, ink); line(c, [(x + s * (.12 + .26 * (.5 + .1 * math.sin(t * 2))), y - s * .53), (x + s * (.12 + .26 * (.5 + .1 * math.sin(t * 2))), y - s * .37)], s * .02, rgb('E8354A')); [(c.new_path(), c.arc(x + s * q, y - s * .18, s * .065, 0, 2 * math.pi), fill_stroke(c, Q('F6F2E8'), s * .03, ink)) for q in (.12, .30)]
    a = crank; cx, cy = x + s * .55, y - s * .24; line(c, [(cx, cy), (cx + s * .20 * math.cos(a), cy + s * .20 * math.sin(a))], s * .07, ink); line(c, [(cx, cy), (cx + s * .20 * math.cos(a), cy + s * .20 * math.sin(a))], s * .03, Q('D8DDEE')); c.new_path(); c.arc(cx + s * .20 * math.cos(a), cy + s * .20 * math.sin(a), s * .055, 0, 2 * math.pi); fill_stroke(c, Q('E8354A'), s * .03, ink)
def whistle4(c, x, y, s, rot=0.0): whistle3(c, x, y, s, rot)
def carrot4(c, x, y, s, rot=0.0, bite=0.0):
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(rot); [line(c, [(0, -s * .34), (q * s * .22, -s * .78)], s * .09, ink) for q in (-1, 0, 1)]; [line(c, [(0, -s * .34), (q * s * .22, -s * .78)], s * .05, Q('5DAF4A')) for q in (-1, 0, 1)]; c.new_path(); c.move_to(-s * .17, -s * .34); c.curve_to(-s * .16, 0, -s * .06, s * .40, 0, s * .62); c.curve_to(s * .06, s * .40, s * .16, 0, s * .17, -s * .34); c.curve_to(s * .08, -s * .44, -s * .08, -s * .44, -s * .17, -s * .34); c.close_path(); fill_stroke(c, Q('FF8A2E'), s * .045, ink); [line(c, [(-s * .10, q * s), (0, q * s + s * .02)], s * .022, mix(Q('FF8A2E'), ink, .5)) for q in (-.18, .02, .20)]; c.restore()
def slipper4(c, x, y, s, rot=0.0, col='8A5A3C'): c.save(); c.translate(x, y); c.rotate(rot); rr(c, -s * .5, -s * .14, s, s * .16, s * .08); fill_stroke(c, Q('F4EFE6'), s * .05, inkk()); c.new_path(); c.move_to(-s * .04, -s * .10); c.curve_to(0, -s * .46, s * .50, -s * .40, s * .50, -s * .06); c.close_path(); fill_stroke(c, Q(col), s * .05, inkk()); c.new_path(); c.arc(s * .20, -s * .36, s * .09, 0, 2 * math.pi); fill_stroke(c, Q('FFFDF6'), s * .04, inkk()); c.restore()
def trike4(c, x, y, s, rot=0.0):
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(rot); [(c.new_path(), c.arc(a * s, -r * s, r * s, 0, 2 * math.pi), c.set_source_rgb(*ink), c.set_line_width(s * .09), c.stroke_preserve(), c.set_source_rgba(*Q('F6F2E8'), .25), c.fill(), [line(c, [(a * s, -r * s), (a * s + math.cos(q) * r * s, -r * s + math.sin(q) * r * s)], s * .018, Q('D8DDEE')) for q in [i * math.pi / 4 for i in range(8)]]) for a, r in ((.42, .27), (-.42, .17))]; P = [(-.42, -.17), (-.10, -.44), (.30, -.62), (.42, -.27)]; line(c, [(a * s, b * s) for a, b in P], s * .12, ink); line(c, [(a * s, b * s) for a, b in P], s * .065, Q('E8354A')); line(c, [(.30 * s, -.60 * s), (.24 * s, -.86 * s)], s * .10, ink); line(c, [(.10 * s, -.88 * s), (.40 * s, -.84 * s)], s * .10, ink); line(c, [(.10 * s, -.88 * s), (.40 * s, -.84 * s)], s * .045, Q('F6F2E8')); rr(c, -.32 * s, -.58 * s, .30 * s, .10 * s, s * .05); fill_stroke(c, Q('2F6BD8'), s * .045, ink); c.restore()

# ---------------- paper: the plans on the fridges, the list, the note ----------------
def magnet4(c, x, y, r, kind=0):
    ink = inkk()
    if kind == 0: c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, Q('E8354A'), r * .26, ink); c.new_path(); c.arc(x - r * .3, y - r * .3, r * .26, 0, 2 * math.pi); fillc(c, (1, 1, 1), .8)
    elif kind == 1: pickle4(c, x, y, r * 1.5, .5)
    elif kind == 2: sunbadge(c, x, y + r * .4, r * 1.3, Q('F6A83C'))
    else: heart_(c, x, y, r * 2.4, Q('F07AA8'), .1)
def cbox(c, x, y, w, h, col, seed=0): cr(c, [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)], 6, col, seed, 2.4)
def stick4(c, x, y, s, col, hair='6B4226', seed=0, kid=False, smile=True, round_=False):
    """A person the way a child draws one. round_: him, with a cap."""
    r = s * .17; cy = y - s + r; cr(c, [(x + math.cos(a) * r, cy + math.sin(a) * r) for a in [i * math.pi / 9 for i in range(19)]], 6, '3A3A4A' if not round_ else '6A7AC8', seed, 1.4)
    if round_: cr(c, [(x - r * 1.1, cy - r * .35), (x - r * .7, cy - r * 1.05), (x + r * .5, cy - r * 1.1), (x + r * 1.0, cy - r * .4), (x + r * 1.9, cy - r * .30), (x - r * 1.1, cy - r * .35)], 7, 'F0642E', seed + 1, 1.5); crfill(c, x - r * .9, cy - r * 1.0, r * 1.8, r * .62, 'F0642E', 6, seed)
    else: [cr(c, [(x + q * r, cy - r * .8), (x + q * r * 1.35, cy - r * 1.5)], 6, hair, seed + j, 1.4) for j, q in enumerate((-.7, -.3, .1, .5, .8))]
    [(c.new_path(), c.arc(x + k * r * .36, cy - r * .1, 3.4, 0, 2 * math.pi), fillc(c, '2A2A3A')) for k in (-1, 1)]; (cr(c, [(x - r * .42, cy + r * .30), (x, cy + r * .58), (x + r * .42, cy + r * .30)], 4, 'C93A46', seed, .8) if smile else None)
    crfill(c, x - s * .10, cy + r * 1.1, s * .20, s * .32, col, 8, seed); [cr(c, [(x + k * s * .08, y - s * .36), (x + k * s * .10, y)], 7, col, seed + 3 + k, 1.4) for k in (-1, 1)]; [cr(c, [(x + k * s * .08, cy + r * 1.4), (x + k * s * .25, cy + r * 1.9)], 7, col, seed + 6 + k, 1.4) for k in (-1, 1)]
def pic4(c, kind, x, y, s, seed=0):
    """Small crayon pictures. x, y: middle of the ground line, s: size."""
    if kind == 'mailbox': cr(c, [(x, y), (x, y - s * .5)], 11, '8A5A3C', seed); crfill(c, x - s * .34, y - s * .86, s * .68, s * .34, 'D83A46', 11, seed); cr(c, [(x - s * .36, y - s * .5), (x - s * .36, y - s * .8), (x - s * .2, y - s * .92), (x + s * .36, y - s * .92), (x + s * .36, y - s * .5), (x - s * .36, y - s * .5)], 7, '7A1E34', seed); cr(c, [(x + s * .18, y - s * .74), (x + s * .18, y - s * 1.10), (x + s * .32, y - s * 1.10), (x + s * .32, y - s * 1.0), (x + s * .18, y - s * 1.0)], 7, 'F2A82E', seed)
    elif kind == 'library': crfill(c, x - s * .46, y - s * .56, s * .92, s * .50, 'E8C88A', 11, seed); cr(c, [(x - s * .56, y - s * .60), (x, y - s * 1.0), (x + s * .56, y - s * .60), (x - s * .56, y - s * .60)], 8, '7A5AB0', seed); [cr(c, [(x + q * s, y - s * .58), (x + q * s, y - s * .04)], 9, '7A5AB0', seed + i) for i, q in enumerate((-.40, -.18, .18, .40))]; cr(c, [(x - s * .6, y), (x + s * .6, y)], 9, '7A5AB0', seed); crtext(c, 'BOOKS', x, y - s * .66, s * .20, '7A5AB0', seed=seed)
    elif kind == 'flag': cr(c, [(x - s * .1, y), (x - s * .1, y - s * 1.05)], 9, '6A7A9A', seed); crfill(c, x - s * .06, y - s * 1.02, s * .52, s * .34, '4EA84A', 10, seed)
    elif kind == 'pond': [crfill(c, x - s * .55, y - s * .34, s * 1.1, s * .30, '4AA8E0', 11, seed)]; cr(c, [(x - s * .1, y - s * .42), (x - s * .02, y - s * .56), (x + s * .12, y - s * .54), (x + s * .08, y - s * .42), (x + s * .3, y - s * .42), (x + s * .22, y - s * .30), (x - s * .02, y - s * .30), (x - s * .1, y - s * .42)], 7, 'F2B62E', seed)
    elif kind == 'slide': cr(c, [(x - s * .40, y), (x - s * .30, y - s * .86)], 9, '3E8FC4', seed); cr(c, [(x - s * .16, y), (x - s * .20, y - s * .86)], 9, '3E8FC4', seed); [cr(c, [(x - s * .38 + q * s * .02, y - s * .17 * q), (x - s * .17, y - s * .17 * q)], 6, 'F2B62E', seed + q) for q in range(1, 5)]; cr(c, [(x - s * .20, y - s * .84), (x + s * .10, y - s * .60), (x + s * .34, y - s * .16), (x + s * .58, y - s * .08)], 14, 'E8354A', seed)
    elif kind == 'bench': [cr(c, [(x - s * .5, y - s * q), (x + s * .5, y - s * q)], 11, 'A86A3C', seed) for q in (.30, .44, .58)]; [cr(c, [(x + k * s * .38, y), (x + k * s * .38, y - s * .60)], 9, '4A5A7A', seed) for k in (-1, 1)]
    elif kind == 'cat': cr(c, [(x + math.cos(a) * s * .22, y - s * .42 + math.sin(a) * s * .18) for a in [i * math.pi / 8 for i in range(17)]], 7, '6A7088', seed, 1.4); [cr(c, [(x + k * s * .18, y - s * .52), (x + k * s * .20, y - s * .76), (x + k * s * .04, y - s * .60)], 7, '6A7088', seed) for k in (-1, 1)]; crfill(c, x - s * .20, y - s * .26, s * .40, s * .24, '8E93A8', 9, seed); [(c.new_path(), c.arc(x + k * s * .08, y - s * .44, 3.6, 0, 2 * math.pi), fillc(c, '2A2A3A')) for k in (-1, 1)]; cr(c, [(x - s * .06, y - s * .34), (x, y - s * .37), (x + s * .06, y - s * .34)], 4, '2A2A3A', seed, .6)
    elif kind == 'couch': crfill(c, x - s * .5, y - s * .44, s, s * .36, '2BB5A8', 12, seed); cr(c, [(x - s * .58, y - s * .06), (x - s * .58, y - s * .44), (x - s * .44, y - s * .44), (x - s * .44, y - s * .72), (x + s * .44, y - s * .72), (x + s * .44, y - s * .44), (x + s * .58, y - s * .44), (x + s * .58, y - s * .06), (x - s * .58, y - s * .06)], 8, '14756C', seed)
    elif kind == 'hedge': crfill(c, x - s * .6, y - s * .62, s * 1.2, s * .60, '4EA84A', 13, seed); cr(c, [(x - s * .62, y), (x - s * .62, y - s * .62)] + [(x - s * .62 + i * s * .155, y - s * (.62 + .08 * (i % 2))) for i in range(9)] + [(x + s * .62, y)], 8, '2A7A3A', seed)
    elif kind == 'house': cr(c, [(x - s * .4, y), (x - s * .4, y - s * .5), (x, y - s * .9), (x + s * .4, y - s * .5), (x + s * .4, y), (x - s * .4, y)], 8, 'F0A82E', seed); crfill(c, x - s * .1, y - s * .28, s * .2, s * .28, 'E8582E', 8, seed)
def sheet4(c, x, y, w, who='millers', rot=0.0, mag=0, k=1.0, extra=None, printed=True):
    """The plan on somebody's fridge: homework, printed lines with crayon in them. x, y: the middle, w: width; it is 1.28 times as high."""
    if k < .02: return
    h = 1.28 * w; key = ('sheet4', who, printed)
    def draw(c):
        c.scale(1000 / 1000, 1); rr(c, 20, 20, 960, 1240, 14); fillc(c, 'FFFBEF'); [line(c, [(60, 250 + i * 62), (940, 250 + i * 62)], 2, rgb('9CC4E8'), .35) for i in range(16)]
        if who in ('millers', 'bowl', 'twins', 'end'):
            waxed(c, lambda c: crtext(c, 'OUR PLAN', 500, 165, 150, 'D83A46' if who != 'twins' else 'E0509A', seed=3)); a, b, la, lb, nm = {'millers': ('mailbox', 'library', 'THE MAILBOX', 'THE LIBRARY', ()), 'bowl': ('flag', 'pond', 'THE FLAGPOLE', 'THE POND', ()), 'twins': ('slide', None, 'THE BIG SLIDE', '', ()), 'end': ('hedge', None, 'THE HEDGE', '', ())}[who]
            def f(c):
                crtext(c, '1', 90, 420, 130, '2F6BD8', seed=1); pic4(c, a, 270, 480, 210, 2); crtext(c, la, 690, 420, 88 if len(la) < 12 else 76, '2A4A9A', seed=4)
                if b: crtext(c, '2', 90, 720, 130, '2F6BD8', seed=2); pic4(c, b, 270, 760, 210, 5); crtext(c, lb, 690, 710, 88 if len(lb) < 12 else 76, '2A4A9A', seed=5)
                if who == 'millers': [stick4(c, 150 + i * 178, 1130, q, 'D83A46', hr, 20 + i) for i, (q, hr) in enumerate(((290, '5A3A2A'), (270, '8A4A2A'), (215, '5A3A2A'), (190, '8A4A2A'), (150, '6B4226')))]; [crtext(c, n, 150 + i * 178, 1200, 62, '2A8A4A', seed=30 + i) for i, n in enumerate(('DAD', 'MOM', 'BEN', 'LILY', 'TIM'))]
                if who == 'bowl': [stick4(c, 150 + i * 178, 1130, 250 + 14 * (i % 2), '22A7A0', hr, 40 + i) for i, hr in enumerate(('1E1A24', 'C98A3C', '6B4226', '1E1A24', '9C9AA8'))]
                if who == 'twins': [stick4(c, 330 + i * 300, 1080, 330, 'F07AA8', 'C98A3C', 50) for i in range(2)]; [crtext(c, n, 330 + i * 300, 1180, 80, 'E0509A', seed=60) for i, n in enumerate(('ANNA', 'ANNA'))] if False else [crtext(c, n, 330 + i * 300, 1180, 80, 'E0509A', seed=60) for i, n in enumerate(('ME', 'ME TOO'))]
            waxed(c, f)
        else:      # one place, one name: Mrs. Pike, him, Gary
            pl, pic, wn, wp, col = {'pike': ('THE PARK BENCH', 'bench', 'WALTER', 'cat', '7A5AB0'), 'him': ('THE COUCH', 'couch', 'ME', 'me', 'E8582E'), 'gary': ('THE HEDGE', 'hedge', 'THE GUY', 'me', '2A7A3A')}[who]; c.select_font_face('Lilita One'); text(c, 'IF SOMETHING HAPPENS, WE MEET', 500, 130, 58, rgb('5A6A8A')); text(c, 'WHERE?', 76, 290, 72, rgb('5A6A8A'), align='l'); text(c, 'WHO?', 76, 800, 72, rgb('5A6A8A'), align='l'); [(rr(c, 70, yy, 860, 340, 18), c.set_source_rgba(*rgb('5A6A8A'), .55), c.set_line_width(6), c.stroke()) for yy in (330, 840)]
            def f(c):
                pic4(c, pic, 232, 602, 190 if pic == 'hedge' else 215, 7); crtext(c, pl, 660, 535, 92 if len(pl) < 11 else 70, col, seed=8)
                if wp == 'cat': pic4(c, 'cat', 250, 1120, 300, 9); crtext(c, wn, 645, 1040, 118, col, seed=10)
                elif who == 'him': stick4(c, 250, 1160, 300, '2BB5A8', seed=11, round_=True); crtext(c, 'ME', 645, 1060, 180, col, seed=12)
                else: stick4(c, 240, 1160, 300, '2BB5A8', seed=13, round_=True); crtext(c, 'THE GUY', 650, 990, 116, col, seed=14); crtext(c, 'NEXT DOOR', 650, 1110, 104, col, seed=15)
            waxed(c, f)
        rr(c, 20, 20, 960, 1240, 14); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke()
    s = once(key, 1000, 1280, draw); c.save(); c.translate(x, y); c.rotate(rot); z = w / 1000 * k; rr(c, -500 * z + 10 * z + 9, -640 * z + 14 * z + 11, 1000 * z - 20 * z, 1280 * z - 24 * z, 12 * z); fillc(c, (0, 0, 0), .25); c.scale(z, z); c.set_source_surface(s, -500, -640); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore(); a = (1 - AMB[0])
    if a > .02: c.save(); c.translate(x, y); c.rotate(rot); rr(c, -490 * z, -630 * z, 980 * z, 1260 * z, 14 * z); fillc(c, AMB[1], a * .62); c.restore()
    if extra: c.save(); c.translate(x, y); c.rotate(rot); c.scale(z, z); c.translate(-500, -640); extra(c); c.restore()
    if mag is not None: magnet4(c, x + math.sin(rot) * h * .49 * k, y - math.cos(rot) * h * .488 * k, w * .040 * k, mag)
RULE = (('WATER', '1 gallon per person per day'), ('FOOD', 'that you do not have to cook'), ('FLASHLIGHT + RADIO', 'and batteries'), ('WHISTLE', 'to call for help'), ('SOAP, TOWEL', 'wash your hands'))
def rules4(c, x, y, w, rot=0.0, checks=0.0, k=1.0, t=0.0):
    """The list: a printed page with a red stamp. No emblem of any agency."""
    if k < .02: return
    h = 1.30 * w; c.save(); c.translate(x, y); c.rotate(rot); z = w / 1000 * k; c.scale(z, z); c.translate(-500, -650); rr(c, 12, 16, 990, 1296, 16); fillc(c, (0, 0, 0), .25); rr(c, 0, 0, 1000, 1300, 16); fill_stroke(c, rgb('FFFBEF'), 14, INK); c.rectangle(8, 8, 984, 214); fillc(c, '1E2F6A'); text(c, 'ZOMBIE RULES', 500, 122, 122, rgb('FFE79A'), track=4); text(c, 'CDC, 2011. REAL.', 500, 190, 52, PAPER, track=3)
    for i, (a, b) in enumerate(RULE):
        yy = 330 + i * 196; rr(c, 60, yy - 66, 96, 96, 16); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); text(c, a, 200, yy + 2, 84 if len(a) < 14 else 70, INK, align='l'); text(c, b, 200, yy + 58, 48, rgb('5A6A8A'), align='l'); q = clamp(checks - i)
        if q > 0: tick(c, 108, yy - 24, 74, q)
    c.restore()
def goner4(c, x, y, w, t=0.0, which=0, k=1.0, scroll=0.0):
    """The text itself, close: which 0: the line with GONER marked, 1: further down, PATIENTS."""
    ink = INK; c.save(); c.translate(x, y); z = w / 1500; c.scale(z, z); rr(c, -750 + 14, -400 + 18, 1500, 800, 24); fillc(c, (0, 0, 0), .28); rr(c, -750, -400, 1500, 800, 24); fill_stroke(c, rgb('FFFBEF'), 15, ink); c.save(); rr(c, -742, -392, 1484, 784, 20); c.clip()
    def para(yy, seed, n=3): R = random.Random(seed); [(rr(c, -660, yy + i * 54, 1320 * (R.uniform(.82, 1) if i < n - 1 else R.uniform(.3, .6)), 20, 10), fillc(c, 'B8C0D4', .8)) for i in range(n)]
    c.translate(0, -scroll); para(-350, 1, 2); text(c, 'First aid supplies', -660, -160, 74, rgb('2F6BD8'), align='l'); text(c, '(although', -660, -50, 82, ink, align='l'); mk = ease(clamp(k)) if which == 0 else 1; x0 = -660 + tw('(although ', 82)
    if mk > .01: rr(c, x0 - 12, -128, (tw("you're a goner", 82) + 24) * mk, 108, 18); fillc(c, 'FFD23D')
    text(c, "you're a goner", x0, -50, 82, ink, align='l'); text(c, 'if a zombie bites you, you can use', -660, 60, 82, ink, align='l'); text(c, 'these supplies to treat basic cuts', -660, 166, 82, ink, align='l'); text(c, 'and lacerations ...', -660, 272, 82, ink, align='l'); para(340, 5, 2); para(470, 6, 4); para(740, 7, 3); text(c, 'Never fear', -660, 990, 74, rgb('2F6BD8'), align='l'); para(1040, 8, 2); text(c, '... and how', -660, 1230, 88, ink, align='l'); x1 = -660 + tw('... and how ', 88); mk = ease(clamp(k)) if which == 1 else 0
    if mk > .01: rr(c, x1 - 12, 1146, (tw('patients', 88) + 24) * mk, 114, 18); fillc(c, '8CF0B0')
    text(c, 'patients', x1, 1230, 88, ink, align='l'); text(c, 'can best be treated.', -660, 1340, 88, ink, align='l'); para(1410, 9, 3); c.restore(); c.restore()
def note4(c, x, y, w, rot=0.0, k=1.0):
    if k < .02: return
    c.save(); c.translate(x, y); c.rotate(rot); z = w / 1000 * k; c.scale(z, z); rr(c, -490, -340, 1000, 700, 10); fillc(c, (0, 0, 0), .25); rr(c, -500, -350, 1000, 700, 10); fill_stroke(c, rgb('FFF3A8'), 14, INK); g = lambda c: (crtext(c, 'GONE TO THE', 0, -170, 140, '2A4A9A', seed=1), crtext(c, 'FOOTBALL FIELD', 0, -10, 128, 'D83A46', seed=2), crtext(c, 'ALL 101 OF US', 0, 160, 132, '2A4A9A', seed=3), crtext(c, 'PLEASE BRING DOCTORS', 0, 285, 76, '2A8A4A', seed=4)); waxed(c, g); [(c.save(), c.translate(a, b), c.rotate(d), c.rectangle(-80, -28, 160, 56), fillc(c, 'DDE6F0', .85), c.restore()) for a, b, d in ((-470, -330, -.7), (470, -330, .7))]; c.restore()

# ---------------- kitchens ----------------
KIT = dict(his=dict(wall='E8D2A8', cab='3FA79C', top='F4EFE6', floor='C98A5A', fr='F2F0E8', cur='E2572E'), miller=dict(wall='B8CCE8', cab='F4F1E8', top='8A5A4A', floor='7A8AB8', fr='F7E2B0', cur='C93A46'), gary=dict(wall='D8E8B8', cab='8A6A4A', top='F4EFE6', floor='A8784E', fr='CFE8E0', cur='E8B03C'),
           bowl=dict(wall='F2DCC0', cab='5F86B0', top='F4EFE6', floor='B07A5A', fr='E87A5E', cur='3F8A4C'))      # the bowling team lives here
FX, FY, FW, FH = 1640, 930, 330, 660      # the fridge: middle of its foot, width, height
def kitchen_still(kind):
    P = KIT[kind]
    def draw(c):
        ink = inkk(); c.rectangle(0, 0, 2300, 1080); fillc(c, Q(P['wall'])); [(c.rectangle(i * 92, 0, 46, 860), fillc(c, mix(Q(P['wall']), (1, 1, 1), .22), .55)) for i in range(26)]
        c.rectangle(0, 850, 2300, 260); fillc(c, Q(P['floor'])); line(c, [(0, 850), (2300, 850)], 9, ink); [line(c, [(i * 210 - 60, 852), (i * 210 - 190, 1090)], 5, ink, .35) for i in range(13)]; line(c, [(0, 950), (2300, 950)], 5, ink, .35); c.rectangle(0, 826, 2300, 26); fill_stroke(c, Q('F6F2E8'), 6, ink)
        # upper cabinets left and right of the window
        for x0, w in ((60, 330), (1050, 330)): rr(c, x0, 90, w, 290, 10); fill_stroke(c, Q(P['cab']), 10, ink); line(c, [(x0 + w / 2, 94), (x0 + w / 2, 376)], 6, ink); [(rr(c, x0 + 22 + k * w / 2, 116, w / 2 - 44, 238, 8), c.set_source_rgba(*ink, .28), c.set_line_width(5), c.stroke()) for k in (0, 1)]; [(c.new_path(), c.arc(x0 + w / 2 + k * 20, 330, 8, 0, 2 * math.pi), fill_stroke(c, Q('F6C445'), 5, ink)) for k in (-1, 1)]
        # lower cabinets, worktop, sink
        rr(c, 40, 590, 1370, 270, 6); fill_stroke(c, Q(P['cab']), 10, ink); [(rr(c, 64 + i * 224, 676, 196, 162, 8), c.set_source_rgba(*ink, .28), c.set_line_width(5), c.stroke(), rr(c, 64 + i * 224, 606, 196, 52, 8), c.set_source_rgba(*ink, .28), c.stroke(), c.new_path(), c.arc(162 + i * 224, 632, 8, 0, 2 * math.pi), fill_stroke(c, Q('F6C445'), 5, ink)) for i in range(6)]; rr(c, 20, 556, 1410, 44, 8); fill_stroke(c, Q(P['top']), 10, ink)
        rr(c, 560, 562, 320, 26, 8); fill_stroke(c, Q('9AA6C4'), 7, ink); line(c, bez([(720, 556), ((720, 440), (800, 440), (800, 500))]), 26, ink); line(c, bez([(720, 556), ((720, 440), (800, 440), (800, 500))]), 13, Q('D8DDEE'))
        # fridge
        rr(c, FX - FW / 2, FY - FH, FW, FH, 26); fill_stroke(c, Q(P['fr']), 12, ink); line(c, [(FX - FW / 2, FY - FH * .70), (FX + FW / 2, FY - FH * .70)], 9, ink); [(rr(c, FX - FW / 2 + 22, yy, 20, hh, 9), fill_stroke(c, Q('D8DDEE'), 6, ink)) for yy, hh in ((FY - FH * .92, 110), (FY - FH * .64, 150))]; rr(c, FX - FW / 2 + 8, FY - 22, FW - 16, 18, 4); fillc(c, ink)
        # window frame with a hole
        wx, wy, ww, wh = KW; c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.rectangle(wx, wy, ww, wh); c.fill(); c.restore(); c.rectangle(wx, wy, ww, wh); c.set_source_rgb(*ink); c.set_line_width(30); c.stroke_preserve(); c.set_source_rgb(*Q('F6F2E8')); c.set_line_width(15); c.stroke(); line(c, [(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], 15, ink); line(c, [(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], 7, Q('F6F2E8')); rr(c, wx - 34, wy + wh, ww + 68, 26, 6); fill_stroke(c, Q('F6F2E8'), 8, ink)
        for k in (-1, 1): xm = wx + ww / 2 + k * ww * .56; c.new_path(); c.move_to(xm - k * 6, wy - 34); c.line_to(xm - k * 150, wy - 34); c.curve_to(xm - k * 130, wy + 130, xm - k * 60, wy + 220, xm - k * 30, wy + 300); c.line_to(xm + k * 16, wy + 300); c.close_path(); fill_stroke(c, Q(P['cur']), 9, ink)
        rr(c, wx - 60, wy - 48, ww + 120, 26, 10); fill_stroke(c, Q('8A5A4A'), 8, ink)
        if kind == 'gary': [plant4(c, x, 556, 150 * z, col, i) for i, (x, z, col) in enumerate(((130, 1.1, 'E86A9A'), (280, .9, 'F2C445'), (1010, 1, 'B98AE0'), (1160, 1.2, 'E86A9A'), (1310, .9, 'FF9A5A')))]; [plant4(c, x, 88, 120, col, 20 + i) for i, (x, col) in enumerate(((130, 'F2C445'), (300, 'E86A9A'), (1130, 'FF9A5A'), (1300, 'B98AE0')))]; plant4(c, FX - 60, FY - FH - 2, 130, 'E86A9A', 31); plant4(c, FX + 80, FY - FH - 2, 110, 'F2C445', 32); plant4(c, 2040, 1010, 400, 'E86A9A', 33)
        if kind == 'miller': [(rr(c, 90 + i * 62, 500, 48, 56, 6), fill_stroke(c, Q(('E8354A', 'F2A83C', '5DAF7A', '3E8FC4')[i]), 6, ink)) for i in range(4)]; rr(c, 1100, 470, 170, 86, 14); fill_stroke(c, Q('D8DDEE'), 8, ink); [line(c, [(1128 + i * 60, 474), (1168 + i * 60, 474)], 9, ink) for i in range(2)]
    return once(('kit4', kind, tuple(round(q, 3) for q in AMB[1]), round(AMB[0], 2)), 2300, 1080, draw)
KW = (500, 120, 440, 330)      # the window over the sink: x, y, width, height
def kitchen4(c, t, kind='his', x=960, y=540, z=1.0, rot=0.0, outside=None, actors=None, front=None, sheet=None, dark=.0, holes=(), sheets=(), dx=0, dy=0, tod='one', fridge_=True, warm_=0.0):
    """A kitchen. outside(c): what one sees through the window, drawn in picture coordinates 1920x1080 and shrunk; dark + holes: like night() in mountain.py (the light of a lamp); sheet: whose plan hangs on the fridge."""
    with Look(c, x, y, z, rot, dx, dy, box=(0, 0, 2300, 1080)):
        wx, wy, ww, wh = KW; c.save(); c.rectangle(wx - 4, wy - 4, ww + 8, wh + 8); c.clip()
        if outside: c.save(); c.translate(wx + ww / 2, wy + wh / 2); q = max(ww / W, wh / H) * 1.06; c.scale(q, q); c.translate(-W / 2, -H / 2); outside(c); c.restore()
        else: grad(c, 0, wy, 0, wy + wh, ((0, OC[tod]['sky'][1]), (1, OC[tod]['sky'][3]))); c.paint(); (c.save(), c.translate(wx + ww / 2, wy + wh), c.scale(.42, .42), blit(c, far4(tod), -1500, -560), c.restore())
        c.restore(); c.rectangle(-40, -40, 2380, 48); fillc(c, Q(KIT[kind]['wall'])); c.rectangle(-40, 1070, 2380, 60); fillc(c, Q(KIT[kind]['floor'])); blit(c, kitchen_still(kind), 0, 0)
        if sheet: sheet4(c, FX + 14, FY - FH * .38, 236, sheet, .03, {'his': 2, 'miller': 0, 'gary': 1, 'bowl': 3}[kind])
        for s_ in sheets: s_(c)
        if actors: actors(c)
        if dark: night(c, dark, holes, (.02, .02, .09))
        if front: front(c)
def counter4(c, t, kind='his', items=None, y=760):
    """The worktop from the front, close: a wall and a wide plank for things to stand on (their feet at y)."""
    P = KIT[kind]; c.rectangle(-300, -100, W + 600, H + 200); fillc(c, Q(P['wall'])); [(c.rectangle(-300 + i * 150, -100, 75, y + 80), fillc(c, mix(Q(P['wall']), (1, 1, 1), .22), .5)) for i in range(18)]; c.rectangle(-300, y - 30, W + 600, 170); fill_stroke(c, Q(P['top']), 12, inkk()); c.rectangle(-300, y + 140, W + 600, 400); fill_stroke(c, Q(P['cab']), 12, inkk())
    if items: items(c)

# ---------------- the map of the town ----------------
MP = dict(home=(560, 640), miller=(470, 610), gary=(650, 640), library=(1010, 300), flag=(1180, 520), pond=(330, 330), slide=(780, 250), bench=(560, 300), park=(860, 430), school=(1210, 280), old=(1320, 700), field=(1660, 330), stone=(1330, 170), street=(760, 690))
def map4(c, t, k1=0.0, k2=0.0, dots=0.0, x=960, y=540, z=1.0, rot=0.0, labels=1.0, cross=0.0, only=None, dx=0, extra=None, linked=0.0, chase=0.0):
    """Lower Pickle, drawn on the back of something. k1: the short way (over the old bridge), k2: the long one, dots: how many people have been found (0..1)."""
    def draw(c):
        c.rectangle(0, 0, 2100, 1240); fillc(c, 'F2E4C2'); R = random.Random(3); [(c.new_path(), c.arc(R.uniform(0, 2100), R.uniform(0, 1240), R.uniform(40, 160), 0, 2 * math.pi), fillc(c, 'E8D4A8', .25)) for _ in range(30)]; [line(c, [(q, 0), (q, 1240)], 3, rgb('D8C49A'), .8) for q in (700, 1400)]; line(c, [(0, 620), (2100, 620)], 3, rgb('D8C49A'), .8)
        c.translate(90, 80); river = bez([(1500, -100), ((1420, 120), (1300, 200), (1380, 380)), ((1440, 520), (1340, 640), (1300, 760)), ((1260, 900), (1340, 1000), (1320, 1200))]); line(c, river, 96, rgb('3E6A9A')); line(c, river, 80, rgb('7AC4E8')); [line(c, [(a, b), (a + 26, b + 40)], 5, (1, 1, 1), .6) for a, b in river[::7]]
        for P, w in (([(180, 700), (1240, 700)], 34), ([(180, 470), (1240, 450)], 28), ([(420, 180), (420, 960)], 28), ([(1090, 200), (1090, 960)], 30), ([(740, 420), (740, 900)], 24)): line(c, P, w, rgb('C9A87A')); line(c, P, w - 10, rgb('FFF6E0'))
        waxed(c, lambda c: (crfill(c, 640, 330, 330, 190, '9BCB6A', 14, 2), crfill(c, 1540, 250, 250, 170, '9BCB6A', 14, 3)))
        R = random.Random(5)
        for i in range(44): a, b = R.uniform(200, 1230), R.choice((590, 780, 560, 810, 880)); (rr(c, a, b, 34, 28, 3), fill_stroke(c, rgb(R.choice(('E8A08A', 'A8C8D8', 'E8D08A', 'C9B0E0'))), 5, INK), poly(c, [(a - 5, b), (a + 17, b - 20), (a + 39, b)]), fill_stroke(c, rgb('8A5A4A'), 5, INK))
        rr(c, 1550, 262, 230, 146, 6); c.set_source_rgb(*rgb('FFFFFF')); c.set_line_width(7); c.stroke(); line(c, [(1665, 262), (1665, 408)], 5, (1, 1, 1)); waxed(c, lambda c: (pic4(c, 'library', 1010, 330, 120, 1), pic4(c, 'flag', 1170, 540, 110, 2), pic4(c, 'pond', 330, 360, 150, 3), pic4(c, 'slide', 740, 290, 120, 4), pic4(c, 'house', 560, 680, 90, 5), pic4(c, 'mailbox', 480, 690, 70, 6)))
        for (a, b), col in (((1330, 700), 'A8713C'), ((1385, 330), '9AA0B0')): c.save(); c.translate(a, b); c.rotate(.05); [(c.rectangle(-80 + i * 32, -26, 26, 52), fill_stroke(c, rgb(col), 5, INK)) for i in range(5)]; c.restore()
        c.save(); c.translate(830, 440); c.scale(.17, .17); stand4(c, 0, 200, 560, 0); c.restore()
    s = once('map4', 2100, 1240, draw, False)
    with Look(c, x + 90, y + 80, z, rot, dx, box=(0, 0, 2100, 1240)):
        blit(c, s); c.save(); c.translate(90, 80)
        if labels > .02: [tag3(c, a, b, d, 30, labels, INK, PAPER, .0, 6) for a, b, d in (('LIBRARY', 1010, 360), ('POND', 330, 396), ('PARK', 830, 536), ('YOU', 560, 726), ('FOOTBALL FIELD', 1665, 446), ('OLD BRIDGE', 1330, 772), ('STONE BRIDGE', 1392, 270))] if only is None else [tag3(c, a, b, d, 36, labels, INK, PAPER, .0, 7) for a, b, d in only]
        if chase > 0: dotted(c, [(1010, 390), (1010, 460), (1090, 455), (1090, 700), (740, 700), (500, 700)], 13, 'E8354A', chase)
        if k1 > 0: dotted(c, W1, 15, 'E8354A', k1, (30, 20))
        if k2 > 0: dotted(c, W2, 15, '2F6BD8', k2, (30, 20))
        if cross > .02: crossmark(c, 1330, 700, 60, cross)
        if dots > 0:
            R = random.Random(7); n = int(dots * 80); [(lambda a, b, on: (c.new_path(), c.arc(a, b, 13, 0, 2 * math.pi), fill_stroke(c, rgb('FFC23D' if on else '8FB48A'), 5, INK)))(R.uniform(210, 1220), R.choice((640, 735, 850, 500, 420, 250)) + R.uniform(-16, 16), i < n) for i in range(80)]
        if extra: extra(c)
        c.restore()
W1 = [(830, 500), (830, 455), (1090, 455), (1090, 700), (1330, 700), (1500, 660), (1620, 440)]
W2 = [(830, 500), (830, 455), (1090, 455), (1090, 210), (1240, 230), (1385, 330), (1500, 330), (1580, 340)]

# ---------------- the river, the old bridge ----------------
def river4(c, t, tod='mist', x=960, y=540, z=1.0, broken=1.0, ribbon=1.0, back=None, mid=None, front=None, haze=.7, dx=0, dy=0, mo=(420, 180, 60, .8), sun=None, bow_=None, wind=.8):
    """The bank with the old wooden bridge that starts on the right and ends in the air. back(c): on the far bank; mid(c): on this bank behind the posts; front(c)."""
    back4(c, t, tod, 560, (x - 960) * .6, (), mo, sun)
    with Look(c, x, y, z, 0, dx, dy, box=(-400, -200, 2320, 1100)):
        with light_(tod):
            ink = inkk(); c.new_path(); c.move_to(-400, 560); [c.line_to(q, 556 + 9 * math.sin(q * .008)) for q in range(-400, 2341, 40)]; c.line_to(2340, 700); c.line_to(-400, 700); c.close_path(); fillc(c, Q('3F6A4A')); [tpine4(c, q, 566 + 6 * math.sin(q), 150 + 60 * math.sin(q * 1.7)) for q in range(-380, 2330, 118)]
            if back: back(c)
            grad(c, 0, 610, 0, 900, ((0, Q('8FC4D8')), (.5, Q('3E7A9A')), (1, Q('1E4A6A')))); c.rectangle(-400, 610, 2740, 640); c.fill(); [line(c, [((q * 137 + t * v * 60) % 2800 - 420, 630 + (q * 53) % 250), ((q * 137 + t * v * 60) % 2800 - 420 + 60 + (q * 31) % 110, 630 + (q * 53) % 250)], 4 + (q % 3), mix(Q('8FC4D8'), (1, 1, 1), .5), .5) for q in range(34) for v in (1 + (q % 3) * .4,)]
            # the bridge: two rows of posts, planks that stop
            by = 690
            for i in range(9):
                bx = 1130 + i * 150
                if i in (3, 4, 5) and broken > .5: continue
                [(line(c, [(bx + k, by - 6), (bx + k, by + 170)], 34, ink), line(c, [(bx + k, by - 6), (bx + k, by + 170)], 19, Q('7A5236'))) for k in (0,)]; line(c, [(bx, by - 6), (bx, by - 118)], 28, ink); line(c, [(bx, by - 6), (bx, by - 118)], 14, Q('8A6040'))
            for a, b in (((1030, 1500), (1870, 2400)) if broken > .5 else ((1030, 2400),)):
                for yy in (by - 100, by - 58): line(c, [(a + 100, yy), (b - 40, yy + (18 if b < 1700 else 0))], 24, ink); line(c, [(a + 100, yy), (b - 40, yy + (18 if b < 1700 else 0))], 12, Q('9A6E48'))
                n = int((b - a) / 44); [(c.save(), c.translate(a + 22 + j * 44, by + (24 * ease((j - n + 3) / 3) if b < 1700 and j > n - 4 else 0)), c.rotate(.14 * ease((j - n + 3) / 3) if b < 1700 else (-.16 * ease((2 - j) / 2) if a > 1700 else 0)), rr(c, -20, -14, 40, 32, 4), fill_stroke(c, Q(('9A6E48', '8A6040', 'A87A52')[j % 3]), 6, ink), c.restore()) for j in range(n)]
            if broken > .5: [(c.save(), c.translate(1560 + q * 90 + 14 * math.sin(t * .8 + q), 850 + 22 * q % 40 + 5 * math.sin(t + q)), c.rotate(.3 - q * .5 + .06 * math.sin(t * 1.1 + q)), rr(c, -80, -14, 160, 30, 5), fill_stroke(c, Q('8A6040'), 7, ink), c.restore()) for q in range(3)]
            c.new_path(); c.move_to(-400, 700); c.curve_to(200, 670, 700, 680, 1040, 676); c.curve_to(1130, 690, 1150, 760, 1060, 830); c.curve_to(980, 900, 1100, 1000, 1160, 1200); c.line_to(-400, 1200); c.close_path(); grad(c, 0, 670, 0, 1100, ((0, Q('7FB05A')), (1, Q('3F7A3C')))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(10); c.stroke(); poly(c, [(1040, 690), (1060, 720), (600, 860), (260, 1200), (-200, 1200), (420, 850), (900, 700)]); fillc(c, Q('C9B49A')); c.set_source_rgba(*ink, .5); c.set_line_width(5); c.stroke(); R = random.Random(4); [leaf4(c, R.uniform(-380, 1040), R.uniform(730, 1080), R.uniform(8, 16), R.uniform(0, 6), R.choice(LEAF), .13) for _ in range(36)]
            if mid: mid(c)
            for bx in (1070,): [(line(c, [(bx + k, 800 - 40 * (k > 0) + 20), (bx + k, 560 - 24 * (k > 0))], 44, ink), line(c, [(bx + k, 800 - 40 * (k > 0) + 20), (bx + k, 560 - 24 * (k > 0))], 25, Q('8A6040')), rr(c, bx + k - 28, 536 - 24 * (k > 0), 56, 26, 6), fill_stroke(c, Q('A87A52'), 8, ink)) for k in (96, -62)]
            if ribbon > .01: ribbon4(c, (1012, 650), (1162, 616), t, ribbon, wind)
            if front: front(c)
        if haze: haze4(c, t, 690, 190, OC[tod]['crest'], haze * .55, 3, 9)
def ribbon4(c, a, b, t, k=1.0, wind=.8, w=1.0):
    """The red ribbon across the way, with its bow in the middle."""
    q = max(.72, AMB[0]); ink = inkk(); P = [(lerp(a[0], b[0], i / 14), lerp(a[1], b[1], i / 14) + 16 * w * math.sin(math.pi * i / 14) + 5 * w * math.sin(t * 5 + i * .8) * math.sin(math.pi * i / 14) * wind) for i in range(15)]; P = P[:max(2, int(15 * k))]; line(c, P, 21 * w, ink); line(c, P, 12 * w, Q('F0283C', q)); (bow(c, P[7][0], P[7][1], 92 * w, t, wind, q, ink) if k > .55 and len(P) > 7 else None)
def tpine4(c, x, y, h): ink = inkk(); [(poly(c, [(x - h * w, y - h * a), (x, y - h * b), (x + h * w, y - h * a)]), fillc(c, mix(Q('2E5A44'), Q(OC['mist']['sky'][3]), .10))) for w, a, b in ((.24, .06, .55), (.19, .32, .78), (.13, .58, 1.0))]

# ---------------- the football field ----------------
def field4(c, t, tod='rise', z=1.0, x=960, y=540, mid=None, front=None, sun=None, mo=None, clouds=(), score=('101', '0'), goal=True, dx=0, dy=0, leaves=0, lights=0.0, back=None):
    """The football field of the Marching Pickles, seen from the side, with the board. mid(c): people on the grass (feet from 760 to 900)."""
    back4(c, t, tod, 620, 0, clouds, mo, sun)
    with Look(c, x, y, z, 0, dx, dy, box=(-420, -160, 2340, 1200)):
        with light_(tod):
            ink = inkk(); fs = lambda q, k=9: (c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, Q(q), k, ink))
            for i in range(5): c.rectangle(-300 + i * 0, 520 + i * 22, 760, 24); fillc(c, Q(('A8B0C8', '98A0BA')[i % 2])); line(c, [(-300, 520 + i * 22), (460, 520 + i * 22)], 5, ink, .7)
            [line(c, [(q, 510), (q, 640)], 9, ink) for q in (-290, -40, 210, 455)]
            [(line(c, [(q, 420), (q, 640)], 22, ink), line(c, [(q, 420), (q, 640)], 11, Q('8A94B0'))) for q in (1520, 1880)]; rr(c, 1440, 196, 520, 250, 14); fs('1F5A3A', 11); text(c, 'HOME OF THE PICKLES', 1700, 250, 40, Q('FFE79A', max(.85, AMB[0]))); [(rr(c, q, 296, 170, 118, 10), fillc(c, Q('0E2A1C')), text(c, v, q + 85, 392, 104, mix(Q('FFC23D'), rgb('FFC23D'), .6)), text(c, n, q + 85, 288, 30, Q('FFFDF6', max(.85, AMB[0])))) for q, v, n in ((1482, score[0], 'HOME'), (1748, score[1], 'GUESTS'))]
            if back: back(c)
            grad(c, 0, 620, 0, 1100, ((0, Q('8FCB62')), (1, Q('4A9A46')))); c.rectangle(-420, 620, 2800, 620); c.fill(); line(c, [(-420, 620), (2380, 620)], 8, ink)
            for i in range(-6, 14, 2): poly(c, [(960 + (i - 4) * 130, 624), (960 + (i - 3) * 130, 624), (960 + (i - 3) * 330, 1240), (960 + (i - 4) * 330, 1240)]); fillc(c, Q('A8DC78'), .28)
            [line(c, [(960 + (i - 4) * 130, 626), (960 + (i - 4) * 330, 1240)], 8, Q('FFFDF6'), .85) for i in range(-6, 15)]; line(c, [(-420, 660), (2380, 660)], 7, Q('FFFDF6'), .85)
            if goal: [(line(c, P, 30, ink), line(c, P, 16, Q('F6C445'))) for P in ([(960, 660), (960, 470)], [(780, 470), (1140, 470)], [(780, 470), (780, 170)], [(1140, 470), (1140, 170)])]
            if mid: mid(c)
            if front: front(c)
        if leaves:
            with light_(tod): leaves4(c, t, leaves)

# ---------------- the doctor ----------------
def doctor4(c, x, y, r, t=0.0, talk=0.0, look=(0, 0), mood='smile', blink=0.0, hands=None, board=True, tilt=0.0):
    """From the chest up: a doctor who has seen a lot this week."""
    k = AMB[0]; torso(c, x, y, r, 'F6F9FF', 1.32, skin='8A5A44', deco=lambda c: (poly(c, [(x - r * .52, y + r * .9), (x, y + r * 2.5), (x + r * .52, y + r * .9)]), fill_stroke(c, rgb('2BB5A8'), r * .09), line(c, [(x, y + r * 2.5), (x, y + r * 9)], r * .08, INK), rr(c, x + r * .58, y + r * 2.0, r * .54, r * .50, r * .06), fill_stroke(c, rgb('F6F9FF'), r * .07), line(c, [(x + r * .70, y + r * 1.80), (x + r * .70, y + r * 2.2)], r * .10, rgb('2F6BD8')), line(c, [(x + r * .86, y + r * 1.84), (x + r * .86, y + r * 2.2)], r * .10, rgb('E8354A'))))
    folk(c, x, y, r, '8A5A44', '221A22', 'bob', glasses=1.05, mood=mood, look=look, talk=talk, blink=blink, wide=.95, tilt=tilt, old=.25); [line(c, bez([(x + s * r * .46, y + r * 1.0), ((x + s * r * .62, y + r * 1.5), (x + s * r * .40, y + r * 1.9), (x + s * r * .16, y + r * 2.2))]), r * .13, INK) for s in (-1, 1)]; [line(c, bez([(x + s * r * .46, y + r * 1.0), ((x + s * r * .62, y + r * 1.5), (x + s * r * .40, y + r * 1.9), (x + s * r * .16, y + r * 2.2))]), r * .055, rgb('8A94B0')) for s in (-1, 1)]; c.new_path(); c.arc(x + r * .02, y + r * 2.36, r * .17, 0, 2 * math.pi); fill_stroke(c, rgb('D8DDEE'), r * .07)
    if board: c.save(); c.translate(x - r * 1.35, y + r * 2.25); c.rotate(-.12); rr(c, -r * .72, -r * .95, r * 1.44, r * 1.9, r * .08); fill_stroke(c, rgb('B5794E'), r * .09); rr(c, -r * .60, -r * .78, r * 1.20, r * 1.62, r * .03); fillc(c, 'FFFBEF'); [line(c, [(-r * .46, -r * .5 + i * r * .26), (r * (.44 if i % 2 else .2), -r * .5 + i * r * .26)], r * .055, rgb('9AA6C4')) for i in range(5)]; rr(c, -r * .22, -r * 1.05, r * .44, r * .22, r * .06); fill_stroke(c, rgb('D8DDEE'), r * .06); c.restore(); c.new_path(); c.arc(x - r * .72, y + r * 2.55, r * .30, 0, 2 * math.pi); fill_stroke(c, rgb('8A5A44'), r * .10)
def heli4(c, x, y, s, t=0.0, face=1, down=0.0):
    """The helicopter with the doctors: white, with a green stripe and no emblem."""
    ink = INK; c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); [line(c, [(q, .20), (q - .03, .36)], .035, ink) for q in (-.12, .20)]; line(c, [(-.30, .37), (.36, .37)], .040, ink); c.new_path(); c.move_to(-.20, -.06); c.line_to(-.92, -.10); c.line_to(-.98, -.30); c.line_to(-.88, -.30); c.line_to(-.80, -.16); c.line_to(-.18, -.22); c.close_path(); fill_stroke(c, rgb('F6F9FF'), .030, ink); c.new_path(); c.move_to(-.30, .10); c.curve_to(-.34, -.20, -.10, -.28, .10, -.28); c.curve_to(.36, -.28, .52, -.10, .52, .06); c.curve_to(.52, .20, .36, .24, .10, .24); c.curve_to(-.12, .24, -.28, .24, -.30, .10); c.close_path(); fill_stroke(c, rgb('F6F9FF'), .034, ink); c.save(); c.clip() if False else None; c.restore(); rr(c, -.27, .06, .74, .07, .02); fillc(c, '2BB5A8'); c.new_path(); c.move_to(.20, -.24); c.curve_to(.38, -.22, .48, -.08, .48, .03); c.line_to(.20, .03); c.close_path(); fill_stroke(c, rgb('8FD0F0'), .024, ink); rr(c, -.08, -.20, .20, .22, .03); fill_stroke(c, rgb('8FD0F0'), .024, ink); line(c, [(.08, -.28), (.08, -.38)], .05, ink); w = .92 * abs(math.cos(t * 29)) + .10; line(c, [(.08 - w, -.39), (.08 + w, -.39)], .030, ink, .9); line(c, [(.08 - .96, -.39), (.08 + .96, -.39)], .018, ink, .25); a = t * 23; line(c, [(-.93 - .13 * math.cos(a), -.28 - .13 * math.sin(a)), (-.93 + .13 * math.cos(a), -.28 + .13 * math.sin(a))], .024, ink, .85); c.restore()

# ---------------- the badge in the corner ----------------
def hands_icon(c, x, y, s, col, a=1.0): [(c.new_path(), c.arc(x + k * s * .34, y - s * .30, s * .15, 0, 2 * math.pi), fillc(c, col, a), line(c, [(x + k * s * .34, y - s * .06), (x + k * s * .34, y + s * .20)], s * .20, col, a), line(c, [(x + k * s * .34, y - s * .02), (x, y + s * .16)], s * .09, col, a)) for k in (-1, 1)]
def zed_icon(c, x, y, r):
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, '9CC48A'); [(c.new_path(), c.arc(x + k * r * .36, y - r * .12, r * .26, 0, 2 * math.pi), fillc(c, 'FFFFFF'), c.new_path(), c.arc(x + k * r * .36, y - r * .06, r * .10, 0, 2 * math.pi), fillc(c, INK)) for k in (-1, 1)]; rr(c, x - r * .36, y + r * .34, r * .72, r * .22, r * .1); fillc(c, INK)
def chip4(c, x1, n, t, a=1.0, mode='zombies', bump=0.0, total=100):
    """Right corner. mode 'zombies': 100 of them; 'together': how many have found somebody. Returns its left edge."""
    if a <= .01: return x1
    lab = 'ZOMBIES' if mode == 'zombies' else ('PEOPLE' if mode == 'people' else 'TOGETHER'); num = f'{n}' if mode != 'together' else f'{n}'; tail = '' if mode != 'together' else f' / {total}'; w1, w2, w3 = tw(lab, 34), tw(num, 44), tw(tail, 34); w = 74 + w1 + 18 + w2 + w3 + 32; x0 = x1 - w; c.push_group(); rr(c, x0, 34, w, 68, 34); c.set_source_rgba(*INK, .82); c.fill()
    if bump > .01: rr(c, x0, 34, w, 68, 34); c.set_source_rgba(*SUN, .55 * bump); c.fill()
    (zed_icon(c, x0 + 42, 68, 20) if mode == 'zombies' else hands_icon(c, x0 + 42, 70, 46, SUN if mode == 'together' else rgb('8CF0B0'))); text(c, lab, x0 + 74, 80, 34, PAPER, align='l'); z = 1 + .22 * bump
    with Cam(c, z, x0 + 74 + w1 + 18 + w2 / 2, 68): text(c, num, x0 + 74 + w1 + 18, 84, 44, SUN if mode != 'people' else rgb('8CF0B0'), align='l')
    if tail: text(c, tail, x0 + 74 + w1 + 18 + w2, 80, 34, PAPER, align='l')
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a); return x0
def human4(c, x1, v, t, a=1.0):
    """How much of him is still human, 100 to 0."""
    if a <= .01: return
    v = clamp(v, 0, 100); lab, num = 'HUMAN', f'{int(round(v))}%'; w1 = tw(lab, 34); w = 32 + w1 + 16 + 170 + 14 + 96 + 22; x0 = x1 - w; low = v < 25; c.push_group(); rr(c, x0, 34, w, 68, 34); c.set_source_rgba(*INK, .82); c.fill(); text(c, lab, x0 + 32, 80, 34, PAPER, align='l'); bx = x0 + 32 + w1 + 16; rr(c, bx, 54, 170, 28, 14); c.set_source_rgba(1, 1, 1, .16); c.fill(); q = v / 100; col = mix(rgb('7FC46A'), rgb('FFC23D'), ease(q)) if not (low and v > .6 and int(t * 3) % 2) else rgb('E8354A')
    if q > .01: rr(c, bx, 54, max(28 * min(1, q * 8), 170 * q), 28, 14); fillc(c, col)
    text(c, num, bx + 184, 82, 40, col, align='l'); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def tag3(c, s, x, y, size, k=1.0, col=INK, bg=PAPER, rot=0.0, lw=11):
    """A word on a paper label."""
    if k <= .02: return
    w = tw(s, size) + size * .9
    with Cam(c, k, x, y, rot=rot): rr(c, x - w / 2, y - size * .72, w, size * 1.44, size * .36); fill_stroke(c, bg if not isinstance(bg, str) else rgb(bg), lw); text(c, s, x, y + size * .35, size, col if not isinstance(col, str) else rgb(col))
