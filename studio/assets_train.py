"""Set pieces for a train that dies in a tunnel and is not quite a train (night 13): a dining car by lamplight, by emergency light, in the dark and in the morning, the same car from the outside and down the aisle,
nine painted passengers who never blink, a call button, a clock, three rails, a tunnel from the front window, a ticket, a very large black cat in pieces (eyes, nose, paw, fur) and whole,
a model railroad on its table, the lamp that is its sun, the old man who built it, his magnifying glass and his eye."""
from assets import *
from assets_ice import lgrad, soft
from assets_sea import pill, cross_, tick_, shake

WARM = (.115, .070, .085)      # what is left of a colour when the light is gone
GREEN_, CREAM_, WINE, GOLD_, WOOD_, WOOD_D = rgb('2F7A5E'), rgb('F6E8CC'), rgb('9C2F48'), rgb('F2BE4A'), rgb('C98C58'), rgb('8A5438')
def lt(col, k, tint=WARM): q = rgb(col) if isinstance(col, str) else col; return mix(mix(tint, q, .13), q, clamp(k))
def inkk(k): return mix((.035, .025, .05), INK, clamp(k))
def rrect(c, x, y, w, h, r, col, lw=12, ink=INK): rr(c, x, y, w, h, r); fill_stroke(c, col, lw, ink)

# ---------- the passengers ----------
SKINS = {'lady': 'F2C09C', 'gent': 'EBC3A4', 'chef': 'C98A5E', 'tourist': 'F0B48E', 'farmer': 'D99A6C', 'post': '8A5A3C', 'granny': 'F4CDB2', 'kid': 'A9704A', 'painter': 'E9BC96'}
DRESS = {'lady': 'B4539A', 'gent': '4A4F72', 'chef': 'F4F1EA', 'tourist': '2FA7A0', 'farmer': 'D8483E', 'post': '3E62B8', 'granny': '7A6BB8', 'kid': 'F0B23C', 'painter': '6E8F5E'}
def fig(c, x, y, r, kind='lady', k=1.0, lap=5.0, gloss=1.0, tilt=0.0, seed=0, hands=True, paint=0.0):
    """A small painted person. x, y: middle of the head; r: its radius. Nothing about it ever moves. paint: how clearly one can see the brush."""
    q = lambda v: lt(v, k); ink = inkk(k); lw = r * .105; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); lw = .105; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); fs = lambda v, m=1.0: fill_stroke(c, q(v) if isinstance(v, str) else v, lw * m, ink); sk, dr = SKINS[kind], DRESS[kind]
    def body(): c.new_path(); c.move_to(-.42, .72); c.curve_to(-1.10, .90, -1.40, 1.50, -1.42, 2.3); c.line_to(-1.46, lap); c.line_to(1.46, lap); c.line_to(1.42, 2.3); c.curve_to(1.40, 1.50, 1.10, .90, .42, .72); c.close_path()
    body(); fs(dr); c.save(); body(); c.clip()
    if kind == 'gent': poly(c, [(-.34, .7), (.34, .7), (0, 2.3)]); fillc(c, q('F4F1EA')); poly(c, [(-.11, .95), (.11, .95), (.16, 2.0), (0, 2.25), (-.16, 2.0)]); fs('C9374A', .5); [line(c, [(m * .40, .75), (m * .06, 2.35)], .075, ink) for m in (-1, 1)]
    if kind == 'chef': [(c.new_path(), c.arc(m * .26, 1.7 + .55 * i, .075, 0, 2 * math.pi), fillc(c, q('3A3F5A'))) for m in (-1, 1) for i in range(5)]
    if kind == 'tourist': R = random.Random(4); [(c.new_path(), [c.line_to(px + .20 * math.cos(j * 1.2566 + i) * (1 if j % 1 == 0 else .4), py + .20 * math.sin(j * 1.2566 + i)) for j in range(5)], c.close_path(), fillc(c, q(('FFD64A', 'FF7A5A', 'F6F0E0')[i % 3]))) for i, (px, py) in enumerate([(R.uniform(-1.3, 1.3), R.uniform(1.1, 4.6)) for _ in range(22)])]
    if kind == 'farmer': [line(c, [(-1.5, 1.0 + .34 * i), (1.5, 1.0 + .34 * i)], .06, q('8E2530')) for i in range(12)]; [line(c, [(-1.4 + .34 * i, .7), (-1.4 + .34 * i, 5)], .06, q('8E2530')) for i in range(9)]; rr(c, -.62, 1.75, 1.24, 4, .1); fs('3F64A8', .7); [line(c, [(m * .50, 1.8), (m * .66, .85)], .20, q('3F64A8')) for m in (-1, 1)]; [(c.new_path(), c.arc(m * .48, 1.95, .10, 0, 2 * math.pi), fillc(c, q('F2BE4A'))) for m in (-1, 1)]
    if kind == 'post': line(c, [(-1.05, .95), (1.15, 3.2)], .30, q('B07A48')); [(c.new_path(), c.arc(.02, 1.5 + .6 * i, .085, 0, 2 * math.pi), fillc(c, q('F2BE4A'))) for i in range(4)]
    if kind == 'granny': c.new_path(); c.move_to(-1.5, 2.6); c.curve_to(-1.2, 1.0, -.5, .8, 0, 1.9); c.curve_to(.5, .8, 1.2, 1.0, 1.5, 2.6); c.line_to(1.5, .5); c.line_to(-1.5, .5); c.close_path(); fs('F0DDE8', .7)
    if kind == 'kid': [line(c, [(-1.5, 1.35 + .62 * i), (1.5, 1.35 + .62 * i)], .24, q('E8503A')) for i in range(7)]
    if kind == 'painter': rr(c, -.70, 1.45, 1.40, 4, .15); fs('E9E3D2', .7); [(c.new_path(), c.arc(px, py, .13, 0, 2 * math.pi), fillc(c, q(v))) for px, py, v in ((-.3, 2.0, 'E8503A'), (.25, 1.9, '3E8AD0'), (.1, 2.5, 'F2BE4A'), (-.35, 2.8, '4FAE6A'))]
    c.new_path(); c.move_to(-1.12, 1.35); c.curve_to(-1.25, 1.9, -1.24, 2.4, -1.24, 4.8); c.set_source_rgba(1, 1, 1, .30 * k * gloss); c.set_line_width(.13); c.stroke(); c.restore(); body(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    for m in (-1, 1): c.new_path(); c.move_to(m * .98, 1.45); c.curve_to(m * 1.06, 2.2, m * .98, 2.9, m * .52, 3.18); c.set_source_rgb(*ink); c.set_line_width(lw * .75); c.stroke(); (oval(c, m * .42, 3.24, .23, .19), fs(sk, .8)) if hands else None      # arms are only a line in the paint
    if kind == 'lady': [(c.new_path(), c.arc(.115 * i, 1.02 + .20 * math.cos(i * .33), .078, 0, 2 * math.pi), fs('FBF6EE', .45)) for i in range(-4, 5)]
    if kind == 'lady': c.new_path(); c.move_to(-1.02, .55); c.curve_to(-1.30, -.10, -1.10, -1.05, 0, -1.08); c.curve_to(1.10, -1.05, 1.30, -.10, 1.02, .55); c.curve_to(.9, .75, .7, .72, .62, .55); c.line_to(-.62, .55); c.curve_to(-.7, .72, -.9, .75, -1.02, .55); c.close_path(); fs('6B3A2E')
    if kind == 'granny': [(c.new_path(), c.arc(m * .92, .08, .30, 0, 2 * math.pi), fs('E8E8F2')) for m in (-1, 1)]; c.new_path(); c.arc(0, -1.05, .42, 0, 2 * math.pi); fs('E8E8F2')
    c.new_path(); c.arc(0, 0, .92, 0, 2 * math.pi); fs(sk); c.save(); c.new_path(); c.arc(0, 0, .90, 0, 2 * math.pi); c.clip(); c.new_path(); c.arc(-.16, -.14, .98, 0, 2 * math.pi); c.rectangle(2, -2, -4, 4); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(.35, .10, .20, .20); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.restore()
    hair = {'gent': '2E2A36', 'chef': '2E2A36', 'tourist': 'D8A24A', 'farmer': '8E4F2E', 'post': '1F1A22', 'granny': 'E8E8F2', 'kid': '241C20', 'painter': 'A8482E', 'lady': '6B3A2E'}[kind]
    if kind in ('lady', 'granny', 'kid', 'painter'): c.new_path(); c.move_to(-.93, .05); c.curve_to(-1.0, -.72, -.55, -1.02, 0, -1.02); c.curve_to(.55, -1.02, 1.0, -.72, .93, .05); c.curve_to(.72, -.40, .30, -.52, -.10, -.50); c.curve_to(-.52, -.46, -.78, -.28, -.93, .05); c.close_path(); fs(hair, .85)
    else: [(c.new_path(), c.move_to(m * .90, .26), c.curve_to(m * 1.02, -.05, m * .98, -.40, m * .78, -.58), c.line_to(m * .66, -.40), c.curve_to(m * .78, -.20, m * .80, .05, m * .74, .22), c.close_path(), fs(hair, .7)) for m in (-1, 1)]
    # the face: the same dots, the same cheeks, the same smile on every one of them
    for m in (-1, 1): oval(c, m * .52, .26, .17, .125); c.set_source_rgba(*q('F0707A'), .75); c.fill()
    if kind != 'tourist':
        for m in (-1, 1): oval(c, m * .33, -.04, .115, .150); fillc(c, inkk(k)); c.new_path(); c.arc(m * .33 - .035, -.095, .038, 0, 2 * math.pi); fillc(c, (1, 1, 1), .35 + .65 * k); c.new_path(); c.arc(m * .33, -.02, .27, math.pi * 1.25, math.pi * 1.75); c.set_source_rgb(*q(hair if kind != 'granny' else '9A98B0')); c.set_line_width(.06); c.stroke()
    c.new_path(); c.arc(0, .15, .085, .1 * math.pi, .9 * math.pi); c.set_source_rgb(*q('A5583E')); c.set_line_width(.055); c.stroke()
    c.new_path(); c.arc(0, .16, .42, .17 * math.pi, .83 * math.pi); c.set_source_rgb(*(q('C2243E') if kind in ('lady', 'granny') else inkk(k))); c.set_line_width(.105 if kind in ('lady', 'granny') else .075); c.stroke(); [(c.new_path(), c.arc(m * .37, .385, .050, 0, 2 * math.pi), fillc(c, q('A5583E'))) for m in (-1, 1)]
    if paint > .02: [line(c, [(-.70 + .02 * i, -.62 + .10 * i), (-.05 + .05 * i, -.80 + .10 * i)], .022, (1, 1, 1), .20 * paint) for i in range(4)]; line(c, [(.60, .44), (.74, .37)], .035, q('C2243E'), paint)      # the lipstick has slipped
    if kind == 'gent': [(c.new_path(), c.move_to(0, .24), c.curve_to(m * .18, .16, m * .34, .22, m * .44, .34), c.curve_to(m * .30, .38, m * .14, .36, 0, .30), c.close_path(), fillc(c, q('2E2A36'))) for m in (-1, 1)]; c.new_path(); c.move_to(-.74, -.52); c.curve_to(-.80, -1.42, .80, -1.42, .74, -.52); c.close_path(); fs('2E2A3C'); c.new_path(); c.move_to(-1.12, -.50); c.curve_to(-.6, -.68, .6, -.68, 1.12, -.50); c.curve_to(.7, -.36, -.7, -.36, -1.12, -.50); c.close_path(); fs('2E2A3C'); line(c, [(-.72, -.66), (.72, -.66)], .10, q('C9374A'))
    if kind == 'chef': [(c.new_path(), c.arc(px, py, .40, 0, 2 * math.pi), fs('FBFAF6')) for px, py in ((-.45, -1.30), (.45, -1.30), (0, -1.48))]; [(c.new_path(), c.arc(px, py, .34, 0, 2 * math.pi), fillc(c, q('FBFAF6'))) for px, py in ((-.45, -1.30), (.45, -1.30), (0, -1.45), (0, -1.2))]; rr(c, -.72, -1.12, 1.44, .58, .08); fs('FBFAF6')
    if kind == 'tourist': rr(c, -.62, -.20, .56, .36, .14); fs('1D2030', .8); rr(c, .06, -.20, .56, .36, .14); fs('1D2030', .8); line(c, [(-.1, -.1), (.1, -.1)], .09, ink); line(c, [(-.50, -.10), (-.38, .04)], .05, (1, 1, 1), .6); oval(c, 0, -.62, 1.22, .22); fs('F2DFA8'); c.new_path(); c.move_to(-.66, -.62); c.curve_to(-.62, -1.26, .62, -1.26, .66, -.62); c.close_path(); fs('F2DFA8'); line(c, [(-.64, -.74), (.64, -.74)], .12, q('E8503A')); rr(c, -.40, 1.75, .80, .56, .10); fs('2A2C3C', .8); c.new_path(); c.arc(0, 2.04, .20, 0, 2 * math.pi); fs('7FA6C8', .7)
    if kind == 'farmer': oval(c, 0, -.60, 1.30, .24); fs('E9BE62'); c.new_path(); c.move_to(-.64, -.62); c.curve_to(-.60, -1.24, .60, -1.24, .64, -.62); c.close_path(); fs('E9BE62'); line(c, [(-.62, -.72), (.62, -.72)], .11, q('8E4F2E')); hen(c, .78, 2.72, .62, k)
    if kind == 'post': c.new_path(); c.move_to(-.86, -.48); c.curve_to(-1.0, -1.16, 1.0, -1.16, .86, -.48); c.close_path(); fs('3E62B8'); c.new_path(); c.move_to(-.80, -.50); c.curve_to(-.4, -.34, .4, -.34, .80, -.50); c.curve_to(.5, -.22, -.5, -.22, -.80, -.50); c.close_path(); fs('22305E'); c.new_path(); c.arc(0, -.76, .15, 0, 2 * math.pi); fs('F2BE4A', .6)
    if kind == 'granny': [(c.new_path(), c.arc(m * .33, -.03, .25, 0, 2 * math.pi), c.set_source_rgb(*q('F2BE4A')), c.set_line_width(.065), c.stroke()) for m in (-1, 1)]; line(c, [(-.08, -.05), (.08, -.05)], .06, q('F2BE4A')); [line(c, [(m * .12, 2.95), (m * .62, 2.15)], .075, q('C9CDDC')) for m in (-1, 1)]; oval(c, 0, 3.0, .38, .26); fs('E8503A', .8)
    if kind == 'painter': c.new_path(); c.move_to(-.92, -.52); c.curve_to(-1.35, -1.10, .10, -1.45, .95, -1.02); c.curve_to(1.30, -.80, 1.0, -.55, .80, -.50); c.curve_to(.3, -.66, -.4, -.66, -.92, -.52); c.close_path(); fs('C2374A'); line(c, [(.05, -1.22), (.12, -1.40)], .11, ink); line(c, [(.62, 3.1), (1.02, 1.90)], .10, q('B07A48')); line(c, [(1.02, 1.90), (1.10, 1.66)], .17, q('F2BE4A'))
    if kind == 'kid': line(c, [(.60, 3.1), (.60, 1.9)], .07, q('FBFAF6')); c.new_path(); c.arc(.60, 1.70, .30, 0, 2 * math.pi); fs('F0707A', .8); line(c, [(.60 + .022 * i * math.cos(i * .8), 1.70 + .022 * i * math.sin(i * .8)) for i in range(11)], .06, (1, 1, 1), .8 * k)
    if kind == 'lady': c.new_path(); c.move_to(-.98, -.56); c.curve_to(-.9, -1.24, .9, -1.24, .98, -.56); c.curve_to(.5, -.76, -.5, -.76, -.98, -.56); c.close_path(); fs('E86A9A'); c.new_path(); c.move_to(-1.24, -.46); c.curve_to(-.6, -.86, .6, -.86, 1.24, -.46); c.curve_to(.7, -.62, -.7, -.62, -1.24, -.46); c.close_path(); fs('E86A9A'); [(c.new_path(), c.arc(.62 + .14 * math.cos(i * 1.2566), -.90 + .14 * math.sin(i * 1.2566), .11, 0, 2 * math.pi), fs('FBF6EE', .5)) for i in range(5)]; c.new_path(); c.arc(.62, -.90, .09, 0, 2 * math.pi); fillc(c, q('F2BE4A'))
    if gloss > .02: c.save(); c.translate(-.44, -.30); c.rotate(-.75); c.scale(1, .42); c.new_path(); c.arc(0, 0, .20, 0, 2 * math.pi); c.restore(); fillc(c, (1, 1, 1), .50 * gloss * (.25 + .75 * k))
    c.restore()
def hen(c, x, y, s, k=1.0):
    q = lambda v: lt(v, k); ink = inkk(k); c.save(); c.translate(x, y); c.scale(s, s); lw = .15; c.new_path(); c.move_to(-.9, -.35); c.curve_to(-.8, .5, .7, .6, .75, -.2); c.curve_to(.75, -.8, .35, -.95, .25, -.6); c.curve_to(.1, -.2, -.4, -.1, -.9, -.35); c.close_path(); fill_stroke(c, q('FBF6EE'), lw, ink); poly(c, [(.72, -.55), (1.02, -.45), (.70, -.36)]); fill_stroke(c, q('F2A23C'), lw * .7, ink); [(c.new_path(), c.arc(.34 + .13 * i, -.86, .10, 0, 2 * math.pi), fillc(c, q('E8503A'))) for i in range(3)]; c.new_path(); c.arc(.50, -.56, .075, 0, 2 * math.pi); fillc(c, ink); c.restore()
KINDS = ('lady', 'gent', 'chef', 'tourist', 'farmer', 'post', 'granny', 'kid', 'painter')

# ---------- the dining car ----------
def lamp_shade(c, x, y, s, on=1.0, k=1.0):
    """The little lamp on the table."""
    q = lambda v: lt(v, max(k, on)); ink = inkk(max(k, on)); glow(c, x, y - s * .62, s * 1.9, SUN_L, .75 * on) if on > .02 else None; line(c, [(x, y), (x, y - s * .42)], s * .10, ink); line(c, [(x, y), (x, y - s * .42)], s * .045, q(GOLD_)); oval(c, x, y, s * .24, s * .06); fill_stroke(c, q(GOLD_), s * .035, ink); c.new_path(); c.move_to(x - s * .15, y - s * .88); c.line_to(x + s * .15, y - s * .88); c.line_to(x + s * .32, y - s * .40); c.line_to(x - s * .32, y - s * .40); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(q('E8705A'), rgb('FFE39A'), .75 * on), s * .040, ink)
def rockface(c, x0, y0, w, h, k, dx=0.0, seed=2, news=True):
    """The tunnel wall. If one looks closely, it was a newspaper once."""
    c.rectangle(x0, y0, w, h); c.set_source_rgb(*lt('6E6270', k * .55)); c.fill(); R = random.Random(seed)
    for i in range(46):
        px, py = x0 + (R.uniform(0, w * 1.6) + dx) % (w * 1.6) - w * .3, y0 + R.uniform(0, h); a = R.uniform(50, 150); n = 6; poly(c, [(px + a * math.cos(j * 6.283 / n + i) * R.uniform(.6, 1.1), py + a * .62 * math.sin(j * 6.283 / n + i) * R.uniform(.6, 1.1)) for j in range(n)]); c.set_source_rgb(*lt(mix(rgb('5A4F5E'), rgb('8A7C86'), R.random()), k * .55)); c.fill_preserve(); c.set_source_rgba(*inkk(k), .55); c.set_line_width(5); c.stroke()
    if news:
        c.save(); c.translate(x0 + (w * .72 + dx) % (w * 1.6) - w * .3, y0 + h * .30); c.rotate(.22); poly(c, [(-120, -70), (-40, -86), (60, -74), (130, -40), (112, 60), (20, 88), (-90, 70)]); c.set_source_rgb(*lt('D9D0BE', k * .60)); c.fill(); c.set_source_rgba(*inkk(k), .75); [(c.rectangle(-86, -40 + 20 * i, 80, 6), c.fill(), c.rectangle(8, -40 + 20 * i, 86, 6), c.fill()) for i in range(5)]; text(c, 'TIMES', 4, -48, 32, lt('3A3440', .6)); c.restore()
WINX = (150, 396, 780, 466)
def carriage(c, t, k=1.0, out=None, lamp=1.0, glass=.10, amber=0.0, sway=0.0, cups=True, ripple=0.0, sign=True, morning=0.0, clock_=True):
    """The dining car, looking across a table. The two seats have their heads at about (355, 830) and (735, 830); call table(...) after the people. out(c): what is behind the window."""
    q = lambda v: lt(v, k); ink = inkk(k); c.save(); c.translate(sway, 0); c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, 1300, ((0, q(mix(WOOD_, INK, .32))), (.5, q(WOOD_)), (1, q(mix(WOOD_, INK, .20))))); c.fill()
    for i in range(-3, 16): line(c, [(i * 92 - 30, -100), (i * 92 - 30, 1300)], 5, mix(q(WOOD_), ink, .35), .8)
    rrect(c, -80, 318, W + 160, 26, 8, q(GOLD_), 9, ink)      # the rack and what is on it
    for x, w, h, col in ((60, 200, 120, 'B0483A'), (300, 150, 86, '3E7C8A'), (690, 230, 104, '8A5A3C'), (940, 130, 140, 'D8A23C')): rrect(c, x, 318 - h, w, h, 14, q(col), 11, ink); rr(c, x + w * .36, 318 - h - 20, w * .28, 22, 8); c.set_source_rgb(*ink); c.set_line_width(9); c.stroke(); [line(c, [(x + w * u, 318 - h + 6), (x + w * u, 312)], 9, mix(q(col), ink, .4)) for u in (.2, .8)]
    x, y, w, h = WINX; rr(c, x - 30, y - 30, w + 60, h + 60, 66); fill_stroke(c, q(mix(WOOD_D, GOLD_, .15)), 14, ink); c.save(); rr(c, x, y, w, h, 44); c.clip(); (out(c) if out else rockface(c, x, y, w, h, k)); g = cairo.LinearGradient(x, y, x + w, y + h); [g.add_color_stop_rgba(p, 1, 1, 1, a * (.4 + .6 * k)) for p, a in ((0, glass * 1.5), (.30, .01), (.45, glass), (.62, 0), (1, glass * .4))]; c.set_source(g); c.paint(); c.restore(); rr(c, x, y, w, h, 44); c.set_source_rgb(*ink); c.set_line_width(15); c.stroke()
    if sign: rrect(c, 330, 344, 420, 54, 10, q('F6E8CC'), 7, ink); text(c, 'KEEP ALL SMALL PARTS INSIDE', 540, 381, 28.5, inkk(k))
    c.new_path(); c.move_to(-60, 2100); c.line_to(-60, 1000); c.curve_to(0, 884, 180, 868, 330, 872); c.curve_to(470, 872, 520, 900, 545, 940); c.curve_to(570, 900, 620, 872, 760, 872); c.curve_to(910, 868, 1080, 884, 1140, 1000); c.line_to(1140, 2100); c.close_path(); fill_stroke(c, q(GREEN_), 16, ink)
    for bx in (170, 355, 535, 735, 915): line(c, [(bx, 940), (bx, 1300)], 9, mix(q(GREEN_), ink, .35), .7); c.new_path(); c.arc(bx, 1010, 13, 0, 2 * math.pi); fill_stroke(c, q(GOLD_), 6, ink)
    c.restore()
def table(c, t, k=1.0, lamp=1.0, ripple=0.0, sway=0.0, cups=True, shake_=0.0):
    """In front of the people. His water moves when the train does; her coffee does not."""
    q = lambda v: lt(v, k); ink = inkk(k); c.save(); c.translate(sway, 0); y = 1236; poly(c, [(-120, y + 60), (60, y - 22), (W - 60, y - 22), (W + 120, y + 60), (W + 120, 2100), (-120, 2100)]); lgrad(c, 0, y, 0, 1920, ((0, q('FBF3E2')), (.10, q('F1E4CC')), (1, q('B7A48E')))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(14); c.stroke(); line(c, [(-120, y + 60), (W + 120, y + 60)], 9, mix(q('F1E4CC'), ink, .45)); [line(c, [(40 + 125 * i, y + 80), (30 + 125 * i, 2000)], 10, mix(q('E4D3B8'), ink, .18), .5) for i in range(9)]
    if cups:
        for cx, col, who in ((205, '8FD3E8', 0), (905, '5A3322', 1)):
            j = (3 * math.sin(t * 43) * shake_) if who == 0 else 0; c.save(); c.translate(cx, y + 6 + j); oval(c, 0, 14, 92, 18); fill_stroke(c, q('FFFFFF'), 8, ink); c.new_path(); c.arc(70, -36, 24, -1.6, 1.6); c.set_source_rgb(*ink); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(*q('FFFFFF')); c.set_line_width(8); c.stroke(); c.new_path(); c.move_to(-62, -74); c.curve_to(-60, 0, -36, 12, 0, 12); c.curve_to(36, 12, 60, 0, 62, -74); c.close_path(); fill_stroke(c, q('FFFFFF'), 9, ink); oval(c, 0, -74, 62, 15); fill_stroke(c, q(col), 8, ink)
            if who == 0 and ripple > .02: [(oval(c, 0, -74, 58 * ((t * 1.7 + i / 3) % 1), 13 * ((t * 1.7 + i / 3) % 1)), c.set_source_rgba(1, 1, 1, ripple * (1 - (t * 1.7 + i / 3) % 1)), c.set_line_width(5), c.stroke()) for i in range(3)]
            c.restore()
    lamp_shade(c, 548, y + 6, 210, lamp, k); c.restore()
def him13(c, x=355, y=830, r=116, t=0, hands=None, dark=0.0, **face):
    """The one who does move."""
    shaded(c, lambda c: bust(c, x, y, r, t, hands=hands or ((-1.25, 3.1), (1.25, 3.1)), **face), dark)
def shaded(c, fn, a, col=(.09, .05, .12)):
    """Draw fn(c) and put the room's darkness on it, and on nothing else."""
    c.push_group(); fn(c); g = c.pop_group(); c.set_source(g); c.paint(); c.set_source_rgba(*col, a); c.mask(g)
def eyes_dark(c, x, y, r, look=(0, 0), blink=0.0, a=1.0, wide=1.0):
    """All that is left of somebody when the lights are out."""
    for m in (-1, 1):
        px, py = x + m * r * .36, y + r * .06
        if blink > .5: line(c, [(px - r * .20, py + r * .02), (px + r * .20, py + r * .02)], r * .07, (.75, .78, .92), a)
        else: oval(c, px, py, r * .215 * wide, r * .260 * wide); fillc(c, (.96, .97, 1), a); oval(c, px + look[0] * r * .10, py + look[1] * r * .11, r * .10, r * .125); fillc(c, (.03, .02, .06), a)

# ---------- down the aisle ----------
def a3(X, up, f): return 540 + 333 * X * f, 96 + 1344 * f - 392 * up * f      # seen from high up, so that nobody hides behind a seat. X: 0 is the middle of the aisle; up: over the floor; f: 1 is the first row
ROWS = ((.40, 'kid', 'painter'), (.49, 'granny', 'gent'), (.60, 'post', 'farmer'), (.76, 'tourist', 'chef'), (1.0, None, 'lady'))      # far to near; the empty seat is his
def wallclock(c, x, y, r, k=1.0, nums=False):
    """Nine o'clock. Always."""
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, lt('FBF3E2', k), r * .16, inkk(k)); [line(c, [(x + math.cos(i * math.pi / 6) * r * .72, y + math.sin(i * math.pi / 6) * r * .72), (x + math.cos(i * math.pi / 6) * r * .84, y + math.sin(i * math.pi / 6) * r * .84)], r * (.10 if i % 3 == 0 else .05), inkk(k)) for i in range(12) if not (nums and i % 3 == 0)]; [text(c, str(q), x + r * .74 * math.sin(q * math.pi / 6), y - r * .74 * math.cos(q * math.pi / 6) + r * .088, r * .25, inkk(k)) for q in (12, 3, 6, 9)] if nums else None; line(c, [(x, y), (x, y - r * .56)], r * .085, inkk(k)); line(c, [(x, y), (x - r * .44, y)], r * .11, inkk(k)); c.new_path(); c.arc(x, y, r * .09, 0, 2 * math.pi); fillc(c, lt('C2374A', k))
def aisle(c, t, k=.5, lamps=0.0, who=True, him=None, num=0, tilt=0.0, bright=0.0):
    """Everybody at once. num: how many of them are counted; him(c, x, y, r): somebody in the empty seat. bright: daylight in the windows."""
    q = lambda v: lt(v, k); ink = inkk(k); c.save(); c.translate(540, 760); c.rotate(tilt); c.translate(-540, -760); c.rectangle(-900, -900, W + 1800, H + 1800); c.set_source_rgb(*q('D9C4A0')); c.fill(); F0, F1 = .33, 1.62
    quad = lambda A, col, lw=0: (poly(c, [a3(*a) for a in A]), fill_stroke(c, col, lw, ink) if lw else (c.set_source_rgb(*col), c.fill()))
    quad([(-1.55, 0, F0), (1.55, 0, F0), (1.55, 0, F1), (-1.55, 0, F1)], q('6A4444')); quad([(-.34, 0, F0), (.34, 0, F0), (.34, 0, F1), (-.34, 0, F1)], q(WINE)); [quad([(m * .34, 0, F0), (m * .30, 0, F0), (m * .30, 0, F1), (m * .34, 0, F1)], q(GOLD_)) for m in (-1, 1)]
    for m in (-1, 1): quad([(m * 1.55, 0, F0), (m * 1.55, 0, F1), (m * 1.55, 2.6, F1), (m * 1.55, 2.6, F0)], q(mix(WOOD_, INK, .10)), 9); [line(c, [a3(m * 1.55, u, F0), a3(m * 1.55, u, F1)], 7, q(GOLD_)) for u in (1.05, 2.2)]; [quad([(m * 1.55, 1.22, f), (m * 1.55, 2.08, f), (m * 1.55, 2.08, f * 1.17), (m * 1.55, 1.22, f * 1.17)], mix(lt('2A2A3E', k), (1, .93, .74), bright), 9) for f in (.355, .435, .53, .655, .82, 1.04, 1.32)]
    quad([(-1.55, 0, F0), (1.55, 0, F0), (1.55, 2.6, F0), (-1.55, 2.6, F0)], q(WOOD_), 7); x0, y1 = a3(-.44, 0, F0); x1, y0 = a3(.44, 1.72, F0); rrect(c, x0, y0, x1 - x0, y1 - y0, 6, q(WINE), 6, ink); rrect(c, x0 + 18, y0 + 16, x1 - x0 - 36, 74, 8, mix(lt('1A1A28', k), (1, .93, .74), bright), 5, ink); wallclock(c, 640, 336, 20, k)
    if bright > .02: lgrad(c, 0, 0, 0, 900, ((0, (1, .90, .66), .55 * bright), (1, (1, .90, .66), 0))); c.rectangle(-200, -200, W + 400, 1200); c.fill()
    order = []
    for f, L_, R_ in ROWS:
        s = 392 * f
        for m, kd in ((-1, L_), (1, R_)):
            cx = a3(m * .92, 0, f)[0]; w = s * .84; yb = a3(0, 0, f)[1]; yt = a3(0, 1.66, f)[1]; rrect(c, cx - w / 2, yt, w, yb - yt, s * .11, q(GREEN_), max(4, s * .022), ink); rrect(c, cx - w * .36, yt - s * .015, w * .72, s * .20, s * .05, q('FBF3E2'), max(3, s * .014), ink); hy = a3(0, 1.46, f)[1]; r = s * .200
            cut = a3(0, .66, f)[1]
            if (kd and who) or (him and not kd):
                c.save(); c.rectangle(-900, -900, W + 1800, 900 + cut + s * .04); c.clip(); fig(c, cx, hy, r, kd, k, 5.2) if kd else him(c, cx, hy, r); c.restore()
                if kd: order.append((cx, hy, r, s))
            rrect(c, cx - w * .48, cut, w * .96, s * .20, s * .07, mix(q(GREEN_), ink, .18), max(4, s * .02), ink)
            if kd and who: [(rrect(c, cx + d * s - s * .07, cut + s * .10, s * .14, s * .42, s * .05, mix(q(DRESS[kd]), ink, .28), max(3, s * .016), ink), rrect(c, cx + d * s - s * .09, cut + s * .48, s * .18, s * .09, s * .04, q('3A2A2A'), max(3, s * .014), ink)) for d in (-.13, .13)]
    c.restore()
    for i, (hx, hy, r, s) in enumerate(sorted(order, key=lambda p: -p[3] + (p[0] > 540) * .1)):
        if i < num: zz = out_back((num - i) / .8, 1.6) if num - i < .8 else 1; y = hy - r * 2.05; c.new_path(); c.arc(hx + r * .9, y + r * .5, r * .62 * zz, 0, 2 * math.pi); fill_stroke(c, SUN, max(4, s * .02)); text(c, str(i + 1), hx + r * .9, y + r * .5 + r * .33 * zz, r * .92 * zz, INK)

# ---------- small things ----------
def callpanel(c, x, y, s, k=1.0, press=0.0, smear=0.0, sh=0.0):
    """CALL DRIVER. smear: how far the button has been wiped sideways."""
    q = lambda v: lt(v, k); ink = inkk(k); c.save(); c.translate(x, y); c.scale(s, s); lw = .022; rr(c, -.50, -.72, 1.0, 1.44, .07); fill_stroke(c, q('B9BFD2'), lw * 1.3, ink); [(c.new_path(), c.arc(mx * .43, my * .65, .026, 0, 2 * math.pi), fill_stroke(c, q('8890AC'), lw * .6, ink)) for mx in (-1, 1) for my in (-1, 1)]; rr(c, -.40, -.60, .80, .30, .04); fill_stroke(c, q('C2374A'), lw, ink); text(c, 'CALL', 0, -.475, .130, q('FFFFFF')); text(c, 'DRIVER', 0, -.345, .130, q('FFFFFF')); [(oval(c, -.27 + .09 * i, -.19 + .075 * j, .017, .017), fillc(c, ink)) for i in range(7) for j in range(3)]
    c.new_path(); c.arc(0, .30, .285, 0, 2 * math.pi); fill_stroke(c, q('8890AC'), lw, ink); c.new_path(); c.arc(0, .30, .215, 0, 2 * math.pi); fill_stroke(c, q('E8283C'), lw * 1.1, ink); c.new_path(); c.arc(0, .30, .15, 3.6, 4.9); c.set_source_rgba(1, 1, 1, .55 * k); c.set_line_width(.035); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if smear > .01:
        R = random.Random(4); q1 = .215 + .20 * smear; poly(c, [(0, .095), (q1, .125 + .02 * smear), (q1 + .06 * smear, .22), (q1 + .02 * smear, .32), (q1 + .07 * smear, .41), (q1 - .02, .485), (0, .505)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fillc(c, q('E8283C'))
        for i in range(20): yy = .30 + R.uniform(-.175, .175); w = math.sqrt(max(0, .215 ** 2 - (yy - .30) ** 2)); L_ = smear * R.uniform(.45, 1.0) * .52; line(c, [(w * R.uniform(-.2, .6), yy), (w + L_, yy + .10 * L_)], R.uniform(.018, .042), q('E8283C'), .92)
        for i in range(6): yy = .16 + .052 * i + R.uniform(-.012, .012); a, b = .10 + R.uniform(0, .14), .30 + smear * R.uniform(.18, .40); line(c, [(a, yy), (lerp(a, b, .5), yy + .022), (b, yy + .032)], .009, q('F07A84'), .8)
    c.restore()
def ticket(c, x, y, s, rot=0.0, burn=0.0, k=1.0):
    q = lambda v: lt(v, k); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .022; rr(c, -.5, -.26, 1.0, .52, .04); fill_stroke(c, mix(q('F6D98A'), (.10, .08, .10), burn), lw * 1.2); [(c.new_path(), c.arc(m * .5, 0, .07, 0, 2 * math.pi), fillc(c, mix(q('F6D98A'), (.10, .08, .10), burn))) for m in (-1, 1)]; rr(c, -.42, -.19, .84, .38, .02); c.set_source_rgb(*mix(rgb('B5481F'), INK, burn)); c.set_line_width(.014); c.stroke(); text(c, 'LOOP LINE', 0, -.035, .140, INK); text(c, 'FROM HOME TO HOME', 0, .085, .072, INK); text(c, 'No. 87', 0, .165, .066, rgb('B5481F')); c.restore()
def bolt(c, x0, y0, x1, y1, seed, w=12, col=rgb('BFE6FF')):
    R = random.Random(seed); n = 7; P = [(lerp(x0, x1, i / n) + (R.uniform(-34, 34) if 0 < i < n else 0), lerp(y0, y1, i / n) + (R.uniform(-22, 22) if 0 < i < n else 0)) for i in range(n + 1)]; line(c, P, w * 2.4, rgb('5AA8FF'), .45); line(c, P, w, col); line(c, P, w * .4, (1, 1, 1))
def rails(c, t, k=.55, live=0.0, ask=None, hzy=560):
    """Three rails from above the step. live: the third one hums."""
    q = lambda v: lt(v, k); ink = inkk(k); vx = 330; c.rectangle(-200, -200, W + 400, H + 400); lgrad(c, 0, hzy - 60, 0, 1500, ((0, q('1B1620')), (.3, q('4A3F4A')), (1, q('776A70')))); c.fill(); f = lambda X, v: (vx + X * (40 + 700 * v), hzy + 1500 * v)
    R = random.Random(3); [(oval(c, *f(R.uniform(-1.3, 1.6), v), 6 + 40 * v, 4 + 24 * v, R.uniform(-.4, .4)), c.set_source_rgba(*q(('8A7D84', '5E525C', 'A39AA0')[i % 3]), .9), c.fill()) for i, v in enumerate(sorted(R.random() ** 1.5 for _ in range(330)))]
    for i in range(11): v0 = ((i + .5) / 11) ** 2.1; v1 = v0 + .010 + .060 * v0; a, b, d, e = f(-.78, v0), f(.92, v0), f(.92, v1), f(-.78, v1); poly(c, [a, b, d, e]); fill_stroke(c, q('7A4E36'), 3 + 12 * v0, ink)
    for X, w in ((-.52, .055), (.52, .055)): poly(c, [f(X - w, 0), f(X + w, 0), f(X + w, 1), f(X - w, 1)]); fill_stroke(c, q('9AA2BA'), 13, ink); line(c, [f(X - w * .2, .02), f(X - w * .2, 1)], 16, (1, 1, 1), .5 * k)
    X, w = 1.18, .085; [(poly(c, [f(X - .05, v), f(X + .05, v), f(X + .05, v + .04 + .05 * v), f(X - .05, v + .04 + .05 * v)]), fill_stroke(c, q('E9E3D2'), 3 + 10 * v, ink)) for v in (.03, .10, .22, .40, .66)]; P = [f(X - w, 0), f(X + w, 0), f(X + w, 1), f(X - w, 1)]
    if live > .02: poly(c, [f(X - w * 3.4, 0), f(X + w * 3.4, 0), f(X + w * 3.4, 1), f(X - w * 3.4, 1)]); c.set_source_rgba(.35, .75, 1, .30 * live * (.8 + .2 * math.sin(t * 40))); c.fill()
    poly(c, P); fill_stroke(c, mix(q('B8733A'), rgb('FFE27A'), live), 14, ink); line(c, [f(X - w * .2, .02), f(X - w * .2, 1)], 18, (1, 1, 1), .4 * k + .5 * live)
    if live > .02: [bolt(c, *f(X + .02, v), f(X, v)[0] + 130 * math.cos(i * 2.4 + int(t * 14)), f(X, v)[1] - 120 - 40 * math.sin(i + int(t * 14)), int(t * 14) * 7 + i, 5 + 14 * v) for i, v in enumerate((.10, .22, .38, .55))]
    return f
def warnsign(c, x, y, s, t, go=0.0, k=1.0):
    """The train on the sign does not stand still. go: how far it has driven."""
    q = lambda v: lt(v, k); c.save(); c.translate(x, y); c.scale(s, s); c.save(); c.rotate(math.pi / 4); rr(c, -.62, -.62, 1.24, 1.24, .10); fill_stroke(c, q('FFC93A'), .045); rr(c, -.55, -.55, 1.10, 1.10, .07); c.set_source_rgb(*INK); c.set_line_width(.026); c.stroke(); rr(c, -.53, -.53, 1.06, 1.06, .06); c.clip(); c.rotate(-math.pi / 4); dx = -1.6 + 3.2 * go if go > 0 else -.0
    c.translate(dx, .03 + .012 * math.sin(t * 40) * (go > 0)); rr(c, -.40, -.22, .80, .36, .10); fillc(c, INK); [(rr(c, -.31 + .20 * i, -.14, .13, .13, .02), fillc(c, q('FFC93A'))) for i in range(4)]; [(c.new_path(), c.arc(px, .17, .065, 0, 2 * math.pi), fillc(c, INK)) for px in (-.26, -.10, .10, .26)]; line(c, [(-.9, .25), (.9, .25)], .030, INK); [line(c, [(-.50 - .10 * i, -.12 + .10 * i), (-.72 - .12 * i, -.12 + .10 * i)], .030, INK) for i in range(3)] if go > 0 else None; c.restore(); c.restore()

# ---------- the tunnel ahead ----------
def tunnel(c, t, k=.35, glow_=0.0, cy=800, far=(.0, .0, .02), light=None, seed=5):
    """Through the front window: arches, sleepers, and then nothing. light: (colour, strength) of what is at the other end."""
    c.rectangle(-300, -300, W + 600, H + 600); c.set_source_rgb(*far); c.fill(); R = random.Random(seed); n = 13
    def arch(r, y): c.new_path(); c.move_to(540 - r, y + r * 1.15); c.line_to(540 - r, y); c.arc(540, y, r, math.pi, 2 * math.pi); c.line_to(540 + r, y + r * 1.15); c.close_path()
    for i in range(n):
        u = 1 - i / n; r = 60 + 1500 * u ** 2.6; kk = k * (.10 + .90 * u ** 1.4); arch(r, cy); c.set_source_rgb(*lt(mix(rgb('8A7C86'), rgb('6A5E6C'), i % 2), kk)); c.fill_preserve(); c.set_source_rgba(*inkk(.2), .9); c.set_line_width(4 + 16 * u ** 2); c.stroke()
        if i < n - 1:
            r2 = 60 + 1500 * (1 - (i + 1) / n) ** 2.6; [line(c, [(540 + r * math.cos(a), cy + r * math.sin(a)), (540 + r2 * math.cos(a), cy + r2 * math.sin(a))], 2 + 8 * u ** 2, inkk(.2), .55) for a in [math.pi + j * math.pi / 9 for j in range(10)]]
    arch(60, cy); c.set_source_rgb(*far); c.fill()
    if light: soft(c, 540, cy + 10, 420, 420, light[0], light[1])
    fy = cy + 66; poly(c, [(540 - 60, fy), (540 + 60, fy), (540 + 1700, H + 500), (540 - 1700, H + 500)]); lgrad(c, 0, fy, 0, H, ((0, far), (.25, lt('4A3F4A', k * .5)), (1, lt('776A70', k)))); c.fill()
    for i in range(10): v = ((i + .3) / 10) ** 2.2; y = fy + (H - fy + 200) * v; w = 40 + 760 * v; rr(c, 540 - w, y, 2 * w, 6 + 60 * v, 4); fill_stroke(c, lt('7A4E36', k * (.2 + .8 * v)), 2 + 9 * v, inkk(.2))
    for m in (-1, 1): poly(c, [(540 + m * 26, fy), (540 + m * 30, fy), (540 + m * 640, H + 200), (540 + m * 560, H + 200)]); c.set_source_rgb(*lt('B9C0D4', k * .9)); c.fill_preserve(); c.set_source_rgb(*inkk(.2)); c.set_line_width(5); c.stroke()
def cabframe(c, k=.5):
    """The window he looks through."""
    c.push_group(); c.rectangle(-200, -200, W + 400, H + 400); c.set_source_rgb(*lt(WOOD_D, k)); c.fill(); c.set_operator(cairo.OPERATOR_DEST_OUT); rr(c, 74, 330, W - 148, 1230, 90); c.fill(); c.set_operator(cairo.OPERATOR_OVER); g = c.pop_group(); c.set_source(g); c.paint(); rr(c, 74, 330, W - 148, 1230, 90); c.set_source_rgb(*inkk(k)); c.set_line_width(24); c.stroke(); rr(c, 92, 348, W - 184, 1194, 76); c.set_source_rgba(1, 1, 1, .10); c.set_line_width(8); c.stroke()

# ---------- the train from outside ----------
def car13(c, x, y, s, k=1.0, lit=1.0, win=None, wins=4, rot=0.0, roll=0.0, num='87', seats=True, tilt=0.0):
    """One carriage from the side. x, y: rail under its middle; s: length. win(c, i, w, h): what is in window i, drawn in window units with the middle at 0, 0. lit: light behind the glass, or one value for each window."""
    q = lambda v: lt(v, k); ink = inkk(k); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .0095; c.set_line_join(cairo.LINE_JOIN_ROUND)
    for m in (-1, 1):
        rr(c, m * .33 - .115, -.062, .23, .036, .010); fill_stroke(c, q('3A3A52'), lw * .8, ink)
        for d in (-.062, .062): wx = m * .33 + d; c.new_path(); c.arc(wx, -.036, .036, 0, 2 * math.pi); fill_stroke(c, q('5A5E7A'), lw, ink); c.new_path(); c.arc(wx, -.036, .014, 0, 2 * math.pi); fill_stroke(c, q(GOLD_), lw * .6, ink); line(c, [(wx, -.036), (wx + .030 * math.cos(roll), -.036 + .030 * math.sin(roll))], .007, ink)
    c.save(); c.translate(0, -.06); c.rotate(tilt); c.translate(0, .06)
    rr(c, -.50, -.365, 1.0, .292, .022); fill_stroke(c, q(WINE), lw * 1.3, ink); c.rectangle(-.495, -.325, .99, .150); fillc(c, q(CREAM_)); [line(c, [(-.495, yy), (.495, yy)], .0075, q(GOLD_)) for yy in (-.330, -.172)]; c.new_path(); c.move_to(-.515, -.352); c.curve_to(-.50, -.410, -.44, -.418, -.38, -.418); c.line_to(.38, -.418); c.curve_to(.44, -.418, .50, -.410, .515, -.352); c.close_path(); fill_stroke(c, q('4A4F72'), lw * 1.2, ink)
    ww, hh = .74 / wins * .80, .118
    for i in range(wins):
        wx = -.37 + .74 * (i + .5) / wins; li = lit[i] if isinstance(lit, (list, tuple)) else lit; glow(c, wx, -.250, .15, SUN_L, .55 * li) if li > .02 else None; c.save(); rr(c, wx - ww / 2, -.250 - hh / 2, ww, hh, .014); c.clip(); c.set_source_rgb(*mix(lt('241E30', k), rgb('FFDF9A'), .92 * li)); c.paint(); (c.save(), c.translate(wx, -.250), win(c, i, ww, hh), c.restore()) if win else None; c.restore(); rr(c, wx - ww / 2, -.250 - hh / 2, ww, hh, .014); c.set_source_rgb(*ink); c.set_line_width(lw * 1.1); c.stroke()
    for m in (-1, 1): rr(c, m * .435 - .034, -.318, .068, .240, .010); fill_stroke(c, q(mix(WINE, INK, .20)), lw * .9, ink); rr(c, m * .435 - .020, -.300, .040, .070, .006); fill_stroke(c, mix(lt('241E30', k), rgb('FFDF9A'), .6 * (lit[0] if isinstance(lit, (list, tuple)) else lit)), lw * .7, ink)
    text(c, 'LOOP LINE', 0, -.108, .046, q(GOLD_)); text(c, num, -.30, -.108, .040, q(GOLD_)); text(c, 'HO', .30, -.108, .040, q(GOLD_)); c.restore(); c.restore()
def loco13(c, x, y, s, k=1.0, lit=1.0, roll=0.0, beam=0.0, face=1):
    q = lambda v: lt(v, k); ink = inkk(k); c.save(); c.translate(x, y); c.scale(s * face, s); lw = .012; c.set_line_join(cairo.LINE_JOIN_ROUND)
    if beam > .02: lgrad(c, .5, 0, 2.6, 0, ((0, 'FFF3C4', .65 * beam), (1, 'FFF3C4', 0))); poly(c, [(.49, -.22), (2.6, -.60), (2.6, .10), (.49, -.16)]); c.fill()
    for wx in (-.34, -.20, .20, .34): c.new_path(); c.arc(wx, -.045, .045, 0, 2 * math.pi); fill_stroke(c, q('5A5E7A'), lw, ink); line(c, [(wx, -.045), (wx + .036 * math.cos(roll), -.045 + .036 * math.sin(roll))], .009, ink)
    c.new_path(); c.move_to(-.50, -.075); c.line_to(-.50, -.40); c.curve_to(-.49, -.44, -.46, -.45, -.42, -.45); c.line_to(.26, -.45); c.curve_to(.40, -.44, .50, -.30, .53, -.13); c.line_to(.53, -.075); c.close_path(); fill_stroke(c, q(WINE), lw * 1.2, ink); c.new_path(); c.move_to(-.495, -.20); c.line_to(.505, -.20); c.line_to(.525, -.145); c.line_to(-.495, -.145); c.close_path(); fillc(c, q(CREAM_)); poly(c, [(.12, -.395), (.27, -.395), (.385, -.265), (.12, -.265)]); fill_stroke(c, mix(lt('241E30', k), rgb('FFDF9A'), .8 * lit), lw, ink); [(rr(c, -.42 + .13 * i, -.375, .085, .10, .012), fill_stroke(c, q('4A4F72'), lw * .8, ink)) for i in range(3)]; c.new_path(); c.arc(.475, -.185, .036, 0, 2 * math.pi); fill_stroke(c, mix(q('8890AC'), rgb('FFF7D0'), max(lit, beam)), lw, ink)
    if max(lit, beam) > .02: glow(c, .475, -.185, .22, SUN_L, .8 * max(lit, beam))
    c.restore()
def tunnelwall(c, t, k=.4, dx=0.0, gy=1130, light=0.0):
    """Behind the train when it is seen from the side."""
    c.rectangle(-400, -400, W + 800, H + 800); lgrad(c, 0, 0, 0, gy, ((0, lt('3A313C', k * .4)), (.6, lt('6A5E6C', k)), (1, lt('54495A', k)))); c.fill(); R = random.Random(5); P_ = 1500
    for r_ in range(15):
        for j in range(9): x = -400 + (j * 210 + (105 if r_ % 2 else 0) + dx) % (9 * 210); y = 40 + r_ * 76; rr(c, x, y, 200, 68, 14); c.set_source_rgb(*lt(mix(rgb('6A5E6C'), rgb('8A7C86'), R.random()), k * (.5 + .5 * y / gy))); c.fill()
    for j in range(4): x = -300 + (j * 560 + dx) % (4 * 560); rr(c, x, -60, 92, gy + 60, 10); fill_stroke(c, lt('5A4F5E', k), 12, inkk(k))
    for y, col in ((250, 'A8584A'), (290, '4A7A8A')): line(c, [(-400, y), (W + 400, y)], 26, inkk(k)); line(c, [(-400, y), (W + 400, y)], 14, lt(col, k))
    c.rectangle(-400, gy, W + 800, H); lgrad(c, 0, gy, 0, H, ((0, lt('6E626A', k)), (1, lt('2A232C', k)))); c.fill(); [(rr(c, -300 + (j * 130 + dx) % (14 * 130), gy + 22, 84, 26, 5), fill_stroke(c, lt('7A4E36', k), 7, inkk(k))) for j in range(14)]; line(c, [(-400, gy + 12), (W + 400, gy + 12)], 24, inkk(k)); line(c, [(-400, gy + 10), (W + 400, gy + 10)], 12, lt('AEB6CC', k))

# ---------- the cat ----------
FURB, FURD, FURL, WHT, EYEG = rgb('2B2A38'), rgb('17161F'), rgb('4A4960'), rgb('F6F2EC'), rgb('9BFF5A')
def cat_lights(c, x, y, r, gap, lid=0.0, slit=.0, a=1.0, look=0.0):
    """Two green lights. lid: 1 is shut; slit: 0 they are only lamps, 1 one can see what they are."""
    for m in (-1, 1):
        px = x + m * gap / 2; h = max(.03, 1 - lid); glow(c, px, y, r * 4.2, EYEG, .55 * a * h); glow(c, px, y, r * 1.9, rgb('D6FFA0'), .75 * a * h)
        if h > .08:
            c.save(); c.translate(px, y); c.rotate(-m * .16 * slit); oval(c, 0, 0, r * (1 + .10 * slit), r * h * (1 - .06 * slit)); g = cairo.RadialGradient(0, 0, 0, 0, 0, r * 1.1); g.add_color_stop_rgba(0, *mix(rgb('F4FFD0'), rgb('D4FF8A'), slit), a); g.add_color_stop_rgba(1, *mix(rgb('C8FF7A'), rgb('6BD84A'), slit), a); c.set_source(g); c.fill()
            if slit > .02: c.save(); oval(c, 0, 0, r * 1.1, r * h * .94); c.clip(); oval(c, look * r * .2, 0, r * .20 * slit, r * .86); fillc(c, (.02, .02, .05), a); c.restore()
            c.restore()
        else: line(c, [(px - r * .9, y), (px, y + r * .16), (px + r * .9, y)], r * .16, EYEG, .45 * a)
def cat_nose(c, x, y, s, t=0, k=.6, sniff=0.0):
    """Right against the glass. x, y: the tip of the nose; s: width of the muzzle."""
    q = lambda v: lt(v, k); ink = inkk(k); c.save(); c.translate(x, y + 10 * sniff); c.scale(s * (1 + .02 * sniff), s * (1 + .02 * sniff)); lw = .018; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); R = random.Random(6)
    c.rectangle(-2, -2, 4, 4); fillc(c, q(FURB)); [line(c, [(px, py), (px + .05 * math.copysign(1, px) * abs(px), py - .10)], .012, q(FURL), .8) for px, py in [(R.uniform(-.95, .95), R.uniform(-.9, -.1)) for _ in range(110)]]
    for m in (-1, 1): oval(c, m * .25, .22, .31, .25, m * .12); fill_stroke(c, q(WHT), lw, ink); [(c.new_path(), c.arc(m * (.20 + .085 * i), .20 + .075 * j - .02 * i, .011, 0, 2 * math.pi), fillc(c, ink)) for i in range(3) for j in range(3)]
    for m in (-1, 1): [(c.new_path(), c.move_to(m * .30, .20 + .075 * j), c.curve_to(m * .7, .12 + .12 * j, m * 1.0, .08 + .20 * j + .01 * math.sin(t * 6 + j), m * 1.35, .10 + .30 * j), c.set_source_rgba(1, 1, 1, .25 + .6 * k), c.set_line_width(.014), c.stroke()) for j in range(3)]
    oval(c, 0, .52, .20, .10); fill_stroke(c, q(WHT), lw, ink); f = 1 + .22 * sniff; c.new_path(); c.move_to(-.17 * f, -.09); c.curve_to(-.10, -.16, .10, -.16, .17 * f, -.09); c.curve_to(.19 * f, .0, .08, .10, 0, .115); c.curve_to(-.08, .10, -.19 * f, .0, -.17 * f, -.09); c.close_path(); fill_stroke(c, q('E88A92'), lw, ink); [(oval(c, m * .095 * f, .005, .038 * f, .026 * f, m * -.5), fillc(c, q('6A2430'))) for m in (-1, 1)]; line(c, [(0, .115), (0, .24)], lw, ink); [(c.new_path(), c.move_to(0, .24), c.curve_to(m * .05, .33, m * .18, .36, m * .30, .28), c.set_source_rgb(*ink), c.set_line_width(lw), c.stroke()) for m in (-1, 1)]; oval(c, -.06, -.075, .055, .022, -.2); fillc(c, (1, 1, 1), .7 * k); c.restore()
def fog(c, x, y, r, a):
    """Breath on the glass."""
    if a > .02: [soft(c, x + dx * r, y + dy * r, r * q, r * q * .8, (.88, .93, 1), .55 * a) for dx, dy, q in ((-.42, .1, .7), (.42, .1, .7), (0, .3, .8))]
def paw(c, x, y, s, rot=0.0, k=.7, claws=.0, leg=2.6):
    """One foot of it, toes down. x, y: under the toes; s: width."""
    q = lambda v: lt(v, k); ink = inkk(k); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .045; c.set_line_join(cairo.LINE_JOIN_ROUND); c.new_path(); c.move_to(-.34, -.45); c.curve_to(-.36, -1.2, -.42, -leg * .7, -.46, -leg); c.line_to(.46, -leg); c.curve_to(.42, -leg * .7, .36, -1.2, .34, -.45); c.close_path(); fill_stroke(c, q(FURB), lw, ink); [line(c, [(px, py), (px + .02, py + .16)], .028, q(FURL), .8) for px, py in ((-.2, -1.9), (.1, -1.6), (.24, -2.1), (-.1, -1.3), (.2, -1.15), (-.26, -1.5))]
    if claws > .02: [(poly(c, [(px - .035, -.10), (px + .035, -.10), (px + .01, .06 + .10 * claws)]), fill_stroke(c, q('EDE6D6'), lw * .6, ink)) for px in (-.34, -.12, .12, .34)]
    c.new_path(); c.move_to(-.36, -.62); c.curve_to(-.62, -.52, -.64, -.06, -.40, -.02); c.curve_to(-.2, .04, .2, .04, .40, -.02); c.curve_to(.64, -.06, .62, -.52, .36, -.62); c.curve_to(.15, -.72, -.15, -.72, -.36, -.62); c.close_path(); fill_stroke(c, q(WHT), lw, ink); [line(c, [(px, -.04), (px * .92, -.26)], lw * .85, ink) for px in (-.22, 0, .22)]; c.restore()
def furwall(c, x0, y0, w, h, t, k=.6, br=0.0, seed=7):
    """Nothing but fur in the window, going up and down: long soft locks, each row lying over the one below."""
    c.save(); c.rectangle(x0, y0, w, h); c.clip(); c.rectangle(x0, y0, w, h); fillc(c, lt(FURD, k)); R = random.Random(seed); st = 74 * (1 + .05 * br); n = int(h / 74) + 3
    for r_ in range(n - 1, -1, -1):
        y = y0 - 110 + r_ * st + 12 * br; x = x0 - 90 - R.uniform(0, 60)
        while x < x0 + w + 90:
            b, L_ = R.uniform(70, 118), R.uniform(120, 176); lean = 30 + 34 * math.sin(x * .006 + r_ * .55) + R.uniform(-10, 10) + 3 * math.sin(t * 1.7 + x * .02); tip = (x + b * .5 + lean, y + L_); c.new_path(); c.move_to(x - 8, y - 30); c.curve_to(x - 4, y + L_ * .45, tip[0] - b * .36, tip[1] - L_ * .22, *tip); c.curve_to(tip[0] + b * .10, tip[1] - L_ * .30, x + b + 10, y + L_ * .40, x + b + 8, y - 30); c.close_path(); v = .14 + .34 * R.random() + .10 * (r_ % 2); lgrad(c, 0, y - 20, 0, tip[1], ((0, lt(FURD, k)), (.55, lt(mix(FURB, FURL, v), k)), (1, lt(mix(FURB, FURL, min(1, v + .30)), k)))); c.fill_preserve(); c.set_source_rgba(*inkk(k * .6), .75); c.set_line_width(4.5); c.stroke()
            for f_ in (.26, .52, .76): q = R.uniform(.70, .94); c.new_path(); c.move_to(x + b * f_, y + L_ * .22); c.curve_to(x + b * f_, y + L_ * .5, lerp(x + b * f_, tip[0], .5), y + L_ * .66, lerp(x + b * f_, tip[0], q), y + L_ * q); c.set_source_rgba(*lt(rgb('86849E'), k), .20 + .30 * R.random()); c.set_line_width(R.uniform(2.5, 5)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            x += b * R.uniform(.62, .84)
    soft(c, x0 + w * .62, y0 + h * .30 + 10 * br, w * .50, h * .26, rgb('8E8CB0'), .20 * k); lgrad(c, x0, 0, x0 + w, 0, ((0, (0, 0, .03), .50), (.3, (0, 0, .03), 0), (.7, (0, 0, .03), 0), (1, (0, 0, .03), .50))); c.rectangle(x0, y0, w, h); c.fill(); c.restore()
def cat_curl(c, x, y, s, t=0, k=1.0, ear=0.0, eye=0.0):
    """Asleep, curled up, nose to the right. x, y: under its middle; s: width."""
    q = lambda v: lt(v, k); ink = inkk(k); br = .012 * math.sin(t * 2.1); c.save(); c.translate(x, y); c.scale(s, s); lw = .014; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); soft(c, 0, .0, .56, .07, (0, 0, .04), .45)
    c.new_path(); c.move_to(-.49, -.05); c.curve_to(-.55, -.32 - br, -.28, -.47 - br, .0, -.45 - br); c.curve_to(.30, -.43 - br, .50, -.28, .49, -.08); c.curve_to(.48, .01, .38, .015, .2, .015); c.line_to(-.35, .015); c.curve_to(-.44, .015, -.48, .0, -.49, -.05); c.close_path(); fill_stroke(c, q(FURB), lw * 1.2, ink); c.new_path(); c.move_to(-.36, -.28 - br); c.curve_to(-.2, -.40 - br, .10, -.41 - br, .26, -.33 - br); c.set_source_rgba(*q(FURL), .9); c.set_line_width(.022); c.stroke(); [line(c, [(-.30 + .10 * i, -.22 - .02 * (i % 2)), (-.33 + .10 * i, -.15)], .012, q(FURL), .8) for i in range(5)]
    for w, col in ((.112, ink), (.084, q(FURB))): c.new_path(); c.move_to(-.44, -.05); c.curve_to(-.36, .03, -.05, .02, .16, -.02); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    c.new_path(); c.move_to(.13, -.02); c.line_to(.19, -.03); c.set_source_rgb(*ink); c.set_line_width(.112); c.stroke_preserve(); c.set_source_rgb(*q(WHT)); c.set_line_width(.084); c.stroke(); hx, hy = .305, -.185 + br * .4
    for m in (-1, 1): c.save(); c.translate(hx + m * .098, hy - .118); c.rotate(m * .20 + (.22 * math.sin(t * 13) * ear if m > 0 else 0)); poly(c, [(-.056, .050), (m * .012, -.088), (.056, .050)]); fill_stroke(c, q(FURB), lw, ink); poly(c, [(-.026, .040), (m * .008, -.040), (.026, .040)]); fillc(c, q('E88A92')); c.restore()
    oval(c, hx, hy, .175, .150); fill_stroke(c, q(FURB), lw * 1.1, ink); [(oval(c, hx + m * .042, hy + .068, .062, .048), fillc(c, q(WHT))) for m in (-1, 1)]; oval(c, hx, hy + .10, .045, .030); fillc(c, q(WHT)); poly(c, [(hx - .02, hy + .030), (hx + .02, hy + .030), (hx, hy + .052)]); fill_stroke(c, q('E88A92'), lw * .5, ink); [(c.new_path(), c.move_to(hx, hy + .052), c.curve_to(hx + m * .005, hy + .080, hx + m * .03, hy + .088, hx + m * .05, hy + .074), c.set_source_rgb(*ink), c.set_line_width(lw * .6), c.stroke()) for m in (-1, 1)]
    for m in (-1, 1): c.new_path(); c.arc(hx + m * .076, hy - .022, .034, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*mix(q(FURB), (1, 1, 1), .75)); c.set_line_width(lw * .9); c.stroke(); [(c.new_path(), c.move_to(hx + m * .07, hy + .06 + .018 * j), c.line_to(hx + m * .235, hy + .045 + .040 * j), c.set_source_rgba(1, 1, 1, .7), c.set_line_width(.005), c.stroke()) for j in range(3)]
    for dx in (.20, .33): oval(c, dx, -.012, .070, .036); fill_stroke(c, q(WHT), lw * .9, ink); [line(c, [(dx + .022 * m, -.004), (dx + .020 * m, -.024)], lw * .6, ink) for m in (-1, 1)]
    c.restore()

# ---------- the real world ----------
def bulbsun(c, x, y, r, t=0, on=1.0, pull=0.0, shade=True, k=1.0, cut=False):
    """The sun of the Loop Line: a hanging lamp with a chain. x, y: the bulb."""
    q = lambda v: lt(v, max(k, .75 * on)); ink = inkk(max(k, on)); sw = .10 * math.sin(t * 5) * math.exp(-0.0)
    if on > .02: glow(c, x, y, r * 7.5, rgb('FFD98A'), .50 * on); glow(c, x, y, r * 3.2, rgb('FFF0BE'), .85 * on)
    if shade: line(c, [(x, y - r * 9), (x, y - r * 1.7)], r * .20, ink); c.new_path(); c.move_to(x - r * .55, y - r * 1.75); c.line_to(x + r * .55, y - r * 1.75); c.curve_to(x + r * .9, y - r * 1.2, x + r * 2.2, y - r * .8, x + r * 2.35, y - r * .10); c.line_to(x - r * 2.35, y - r * .10); c.curve_to(x - r * 2.2, y - r * .8, x - r * .9, y - r * 1.2, x - r * .55, y - r * 1.75); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('3F7F6A'), r * .16, ink); c.new_path(); c.move_to(x - r * 1.7, y - r * .45); c.curve_to(x - r * 1.2, y - r * .9, x - r * .8, y - r * 1.2, x - r * .4, y - r * 1.45); c.set_source_rgba(1, 1, 1, .4); c.set_line_width(r * .16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, mix(q('C9CDDC'), rgb('FFF8DC'), on), r * .10 if not cut else r * .06, ink if not cut else rgb('FFE39A')); beadchain(c, x + r * 1.45, y - r * .08, r * (2.4 + .8 * pull), r * .11, sw, ink)
def beadchain(c, x, y, L_, b, sw=0.0, ink=INK, col=GOLD_):
    n = max(3, int(L_ / (b * 2.1))); P = [(x + math.sin(sw * i / n * 1.6) * L_ * i / n, y + L_ * i / n) for i in range(n + 1)]
    for p in P: c.new_path(); c.arc(*p, b, 0, 2 * math.pi); fill_stroke(c, col, b * .7, ink)
    c.new_path(); c.arc(P[-1][0], P[-1][1] + b * 2.4, b * 2.3, 0, 2 * math.pi); fill_stroke(c, EMBER, b * .9, ink)
SKIN_, CARD = rgb('EDB58E'), rgb('C98A3A')
def maker(c, x, y, r, t=0, look=(0, 0), talk=0.0, blink=0.0, hands=None, smile=1.0, tilt=0.0, lens=None, wide=0.0, bends=(1, -1)):
    """The old man: striped cap, round glasses, white moustache, a cardigan with paint on it."""
    lw = r * .10; ink = INK; c.save(); c.new_path(); c.move_to(x - r * 1.75, y + r * 7); c.curve_to(x - r * 1.85, y + r * 1.9, x - r * 1.35, y + r * 1.22, x, y + r * 1.05); c.curve_to(x + r * 1.35, y + r * 1.22, x + r * 1.85, y + r * 1.9, x + r * 1.75, y + r * 7); c.close_path(); fill_stroke(c, CARD, lw, ink); poly(c, [(x - r * .46, y + r * 1.0), (x + r * .46, y + r * 1.0), (x, y + r * 2.7)]); fill_stroke(c, rgb('F4EFE4'), lw * .8, ink); [line(c, [(x + m * r * .50, y + r * 1.08), (x + m * r * .06, y + r * 2.8)], r * .20, mix(CARD, INK, .35)) for m in (-1, 1)]; [(c.new_path(), c.arc(x + r * .02, y + r * (3.1 + .7 * i), r * .10, 0, 2 * math.pi), fill_stroke(c, WOOD_D, lw * .6, ink)) for i in range(4)]; [(c.new_path(), c.arc(x + px * r, y + py * r, r * pr, 0, 2 * math.pi), fillc(c, v)) for px, py, pr, v in ((-1.0, 2.3, .10, 'E8503A'), (-.8, 2.6, .07, '3E8AD0'), (1.05, 2.1, .08, '4FAE6A'))]
    c.save(); c.translate(x, y); c.rotate(tilt); c.translate(-x, -y)
    for m in (-1, 1): oval(c, x + m * r * .98, y + r * .10, r * .20, r * .28); fill_stroke(c, SKIN_, lw * .9, ink); oval(c, x + m * r * .95, y + r * .46, r * .22, r * .20); fill_stroke(c, rgb('F2F2F6'), lw * .8, ink)
    c.new_path(); c.move_to(x - r * .95, y - r * .1); c.curve_to(x - r * 1.0, y - r * 1.15, x + r * 1.0, y - r * 1.15, x + r * .95, y - r * .1); c.curve_to(x + r * 1.0, y + r * .75, x + r * .52, y + r * 1.12, x, y + r * 1.12); c.curve_to(x - r * .52, y + r * 1.12, x - r * 1.0, y + r * .75, x - r * .95, y - r * .1); c.close_path(); fill_stroke(c, SKIN_, lw, ink); [(oval(c, x + m * r * .58, y + r * .40, r * .17, r * .11), c.set_source_rgba(*rgb('E8705A'), .55), c.fill()) for m in (-1, 1)]
    lx, ly = look[0] * r * .10, look[1] * r * .09
    if talk > .08: oval(c, x, y + r * .80, r * .17, r * (.05 + .13 * talk)); fill_stroke(c, rgb('6A2430'), lw * .6, ink)
    c.new_path(); c.move_to(x, y + r * .46); c.curve_to(x + r * .22, y + r * .36, x + r * .55, y + r * .48, x + r * .72, y + r * .80); c.curve_to(x + r * .45, y + r * .82, x + r * .18, y + r * .78, x, y + r * .66); c.curve_to(x - r * .18, y + r * .78, x - r * .45, y + r * .82, x - r * .72, y + r * .80); c.curve_to(x - r * .55, y + r * .48, x - r * .22, y + r * .36, x, y + r * .46); c.close_path(); fill_stroke(c, rgb('FAFAFC'), lw * .85, ink)
    oval(c, x + lx * .6, y + r * .30, r * .20, r * .17); fill_stroke(c, mix(SKIN_, rgb('E8705A'), .30), lw * .75, ink)
    for m in (-1, 1):
        ex, ey = x + m * r * .37, y - r * .04
        if blink > .5: c.new_path(); c.arc(ex, ey - r * .02, r * .13, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*ink); c.set_line_width(lw * .7); c.stroke()
        else: c.new_path(); c.arc(ex + lx, ey + ly, r * (.095 + .02 * wide), 0, 2 * math.pi); fillc(c, ink); c.new_path(); c.arc(ex + lx + r * .03, ey + ly - r * .035, r * .03, 0, 2 * math.pi); fillc(c, (1, 1, 1))
        c.new_path(); c.arc(ex, ey, r * .29, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .22); c.fill_preserve(); c.set_source_rgb(*GOLD_); c.set_line_width(lw * 1.3); c.stroke_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .35); c.stroke(); line(c, [(ex - r * .20, y - r * (.42 + .10 * wide) - m * 0), (ex + r * .20, y - r * (.42 + .10 * wide))], r * .17, ink); line(c, [(ex - r * .20, y - r * (.42 + .10 * wide)), (ex + r * .20, y - r * (.42 + .10 * wide))], r * .09, rgb('FAFAFC'))
    line(c, [(x - r * .09, y - r * .06), (x + r * .09, y - r * .06)], lw * .8, GOLD_)
    c.new_path(); c.move_to(x - r * .98, y - r * .52); c.curve_to(x - r * 1.15, y - r * 1.55, x + r * 1.15, y - r * 1.55, x + r * .98, y - r * .52); c.close_path(); fill_stroke(c, rgb('E8ECF6'), lw, ink); c.save(); c.new_path(); c.move_to(x - r * .98, y - r * .52); c.curve_to(x - r * 1.15, y - r * 1.55, x + r * 1.15, y - r * 1.55, x + r * .98, y - r * .52); c.close_path(); c.clip(); [line(c, [(x + r * (-.95 + .24 * i), y - r * 1.5), (x + r * (-1.02 + .255 * i), y - r * .4)], r * .085, rgb('4A6FB8')) for i in range(9)]; c.restore(); c.new_path(); c.move_to(x - r * 1.08, y - r * .50); c.curve_to(x - r * .5, y - r * .80, x + r * .5, y - r * .80, x + r * 1.08, y - r * .50); c.curve_to(x + r * .62, y - r * .36, x - r * .62, y - r * .36, x - r * 1.08, y - r * .50); c.close_path(); fill_stroke(c, rgb('4A6FB8'), lw * .9, ink); c.restore()
    for h, m, bd in zip(hands or (), (-1, 1), bends):
        if h: a = (x + m * r * 1.45, y + r * 2.1); hh = (x + h[0] * r, y + h[1] * r); e = joint(*a, *hh, r * 1.9, r * 1.8, bd); line(c, [a, e, hh], r * .82, ink); line(c, [a, e, hh], r * .62, CARD); c.new_path(); c.arc(*hh, r * .34, 0, 2 * math.pi); fill_stroke(c, SKIN_, lw, ink)
    c.restore()
def magnifier(c, x, y, R0, inside=None, rot=.75, hand=True, a=.12):
    """His lens. inside(c): what one sees in it."""
    dx, dy = math.sin(rot), math.cos(rot); hx, hy = x + dx * R0 * 2.05, y + dy * R0 * 2.05; line(c, [(x + dx * R0 * 1.02, y + dy * R0 * 1.02), (hx, hy)], R0 * .27, INK); line(c, [(x + dx * R0 * 1.02, y + dy * R0 * 1.02), (hx, hy)], R0 * .17, WOOD_D)
    if inside: c.save(); c.new_path(); c.arc(x, y, R0, 0, 2 * math.pi); c.clip(); inside(c); c.restore()
    c.save(); c.new_path(); c.arc(x, y, R0, 0, 2 * math.pi); c.clip(); g = cairo.RadialGradient(x, y, R0 * .6, x, y, R0); g.add_color_stop_rgba(0, 0, .02, .08, 0); g.add_color_stop_rgba(1, 0, .02, .08, .38); c.set_source(g); c.paint(); c.new_path(); c.arc(x - R0 * .1, y - R0 * .1, R0 * .80, 3.5, 4.7); c.set_source_rgba(1, 1, 1, .55); c.set_line_width(R0 * .055); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
    for w, col in ((R0 * .17, INK), (R0 * .105, GOLD_)): c.new_path(); c.arc(x, y, R0 * 1.03, 0, 2 * math.pi); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    if hand: bighand(c, hx - dx * R0 * .25, hy - dy * R0 * .25, R0 * .62, rot)
def bighand(c, x, y, s, rot=.75):
    """Four fingers and a thumb round a handle."""
    c.save(); c.translate(x, y); c.rotate(-rot); lw = s * .09; line(c, [(s * .2, s * .5), (s * 1.0, s * 3.4)], s * 1.55, INK); line(c, [(s * .2, s * .5), (s * 1.0, s * 3.4)], s * 1.36, CARD); rr(c, -s * .55, -s * .55, s * 1.25, s * 1.45, s * .40); fill_stroke(c, SKIN_, lw)
    for i in range(4): rr(c, -s * .70, -s * .60 + i * s * .36, s * .78, s * .34, s * .17); fill_stroke(c, SKIN_, lw * .85)
    c.save(); c.translate(s * .30, -s * .52); c.rotate(-.5); rr(c, -s * .18, -s * .52, s * .36, s * .80, s * .18); fill_stroke(c, SKIN_, lw * .85); rr(c, -s * .10, -s * .48, s * .20, s * .22, s * .08); fill_stroke(c, rgb('F8D8C2'), lw * .5); c.restore(); c.restore()
def giant_eye(c, x, y, r, t=0, look=(0, 0), lid=0.0, ring=True, k=1.0):
    """The eye of somebody very large, behind his lens."""
    c.save(); c.translate(x, y); c.scale(r, r); lw = .035; c.rectangle(-4, -4, 8, 8); fillc(c, SKIN_); [(c.new_path(), c.arc(0, .10, 1.32 + .20 * i, .15 * math.pi, .85 * math.pi), c.set_source_rgba(*mix(SKIN_, rgb('8A4A3A'), .55), .8), c.set_line_width(.035), c.stroke()) for i in range(3)]; [(c.new_path(), c.arc(0, .30, 1.42 + .24 * i, 1.2 * math.pi, 1.8 * math.pi), c.set_source_rgba(*mix(SKIN_, rgb('8A4A3A'), .55), .7), c.set_line_width(.035), c.stroke()) for i in range(2)]
    def sh(o=1.0): c.new_path(); c.move_to(-1.18, .06); c.curve_to(-.7, -.92 * o, .7, -.92 * o, 1.18, .06); c.curve_to(.7, .74, -.7, .74, -1.18, .06); c.close_path()
    o = 1 - lid; sh(o); fill_stroke(c, (.98, .97, .95), lw * 1.6); c.save(); sh(o); c.clip(); [line(c, [(m * 1.1, .06), (m * .78, -.06 + .12 * j)], .014, rgb('E08A8A'), .8) for m in (-1, 1) for j in range(3)]; ix, iy = look[0] * .26, look[1] * .20 - .02; c.new_path(); c.arc(ix, iy, .56, 0, 2 * math.pi); fill_stroke(c, rgb('4E9AC4'), lw * 1.3); [line(c, [(ix + .26 * math.cos(i * .3), iy + .26 * math.sin(i * .3)), (ix + (.48 + .04 * (i % 2)) * math.cos(i * .3), iy + (.48 + .04 * (i % 2)) * math.sin(i * .3))], .022, rgb('A9DCF0') if i % 2 else rgb('2C6A92'), .9) for i in range(21)]; c.new_path(); c.arc(ix, iy, .25 + .02 * math.sin(t * 3), 0, 2 * math.pi); fillc(c, (.03, .03, .08)); rr(c, ix + .08, iy - .40, .24, .20, .04); fillc(c, (1, 1, 1), .92); c.new_path(); c.arc(ix - .20, iy + .22, .06, 0, 2 * math.pi); fillc(c, (1, 1, 1), .7); lgrad(c, 0, -.8, 0, -.1, ((0, (.2, .05, .1), .45), (1, (.2, .05, .1), 0))); c.rectangle(-2, -2, 4, 4); c.fill(); c.restore()
    c.new_path(); c.move_to(-1.24, .04); c.curve_to(-.7, -.98 * o, .7, -.98 * o, 1.24, .04); c.set_source_rgb(*INK); c.set_line_width(.075); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); [line(c, [(u * 1.05, (-.70 + .66 * u * u) * o), (u * 1.28, (-.98 + .78 * u * u) * o)], .038, INK) for u in (-.8, -.5, -.2, .2, .5, .8)]; [line(c, [(-1.15 + .20 * i, -1.36 - .20 * math.sin(math.pi * i / 11)), (-1.02 + .21 * i, -1.62 - .22 * math.sin(math.pi * i / 11))], .15, INK) for i in range(12)]; [line(c, [(-1.15 + .20 * i, -1.36 - .20 * math.sin(math.pi * i / 11)), (-1.02 + .21 * i, -1.62 - .22 * math.sin(math.pi * i / 11))], .09, rgb('FAFAFC')) for i in range(12)]; c.restore()

_lay = {}
def brushtree(c, x, y, s, col='3E8F55', k=1.0):
    """A tree of the kind that comes in bags of twenty."""
    q = lambda v: lt(v, k); line(c, [(x, y), (x, y - s * .2)], s * .10, q('7A4E36')); [(oval(c, x, y - s * (.26 + .20 * i), s * (.30 - .062 * i), s * .13), fill_stroke(c, mix(q(col), (1, 1, 1), .05 * i), s * .035, inkk(k))) for i in range(4)]
def mountain13(c, x, y, s, k=1.0, mouth=True, dark=0.0):
    """Chicken wire, newspaper and paint. x, y: ground under its middle; s: width. The tunnel mouth is on the right."""
    q = lambda v: lt(v, k); ink = inkk(k); c.save(); c.translate(x, y); c.scale(s, s); lw = .011; c.set_line_join(cairo.LINE_JOIN_ROUND); P = [(-.56, 0), (-.50, -.16), (-.40, -.24), (-.34, -.42), (-.22, -.50), (-.12, -.70), (0, -.76), (.09, -.68), (.18, -.52), (.30, -.44), (.38, -.28), (.50, -.20), (.56, 0)]; poly(c, P); fill_stroke(c, q('8E8478'), lw * 1.4, ink)
    for A, v in ((((-.12, -.70), (0, -.76), (.02, -.40), (-.10, -.30)), 'A89C8C'), (((-.34, -.42), (-.22, -.50), (-.18, -.20), (-.32, -.12)), 'A89C8C'), (((.09, -.68), (.18, -.52), (.16, -.30), (.05, -.36)), '7A7066'), (((.30, -.44), (.38, -.28), (.34, -.12), (.24, -.22)), '7A7066'), (((-.50, -.16), (-.40, -.24), (-.36, 0), (-.50, 0)), '9A8F80')): poly(c, A); fillc(c, q(v), .9)
    poly(c, [(-.22, -.50), (-.12, -.70), (0, -.76), (.09, -.68), (.18, -.52), (.11, -.55), (.05, -.49), (-.02, -.57), (-.09, -.50), (-.15, -.54)]); fill_stroke(c, q('FBFBFF'), lw, ink)
    for px, py, v in ((-.44, -.02, 0), (-.30, -.10, 1), (-.02, -.12, 0), (-.17, -.03, 1), (-.38, -.20, 1), (.10, -.24, 0), (.02, -.02, 1)): brushtree(c, px, py, .13, '3E8F55' if v else '2F7A4E', k)
    if mouth: rr(c, .19, -.20, .21, .26, .10); fill_stroke(c, q('B7AEA2'), lw * 1.2, ink); c.save(); rr(c, .218, -.172, .154, .24, .077); c.clip(); c.set_source_rgb(*mix((.03, .02, .05), (1, .9, .6), dark)); c.paint(); c.restore(); rr(c, .218, -.172, .154, .24, .077); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    c.restore()
def basement(c, k=1.0):
    """Behind the table: shelves, paint, boxes."""
    if ('b', round(k, 2)) not in _lay:
        s, q_ = surface(1500, 1500); lgrad(q_, 0, 0, 0, 1500, ((0, lt('4F6E8E', k)), (1, lt('6E8CA6', k)))); q_.paint(); R = random.Random(2)
        for y in (330, 640): rrect(q_, 0, y, 1500, 30, 6, lt(WOOD_, k), 10, inkk(k))
        x = 30
        while x < 1450:
            w = R.uniform(54, 100); col = R.choice(('E8503A', '3E8AD0', 'F2BE4A', '4FAE6A', 'B4539A', 'F6E8CC', '2FA7A0')); h = R.uniform(70, 110); rrect(q_, x, 330 - h, w, h, 12, lt('E9EEF6', k), 8, inkk(k)); q_.rectangle(x + 8, 330 - h * .62, w - 16, h * .62 - 6); fillc(q_, lt(col, k)); rrect(q_, x + 5, 330 - h - 16, w - 10, 20, 5, lt('8890AC', k), 7, inkk(k)); x += w + R.uniform(10, 34)
        x = 20
        while x < 1450:
            w = R.uniform(150, 260); h = R.uniform(90, 190); col = R.choice(('C2374A', '3E62B8', '2F7A5E', 'D8A23C')); rrect(q_, x, 640 - h, w, h, 8, lt(col, k), 10, inkk(k)); rrect(q_, x + w * .16, 640 - h * .72, w * .68, h * .40, 5, lt('F6E8CC', k), 6, inkk(k)); text(q_, R.choice(('CARS', 'TREES', 'PEOPLE', 'TRACK', 'SNOW', 'PEOPLE')), x + w / 2, 640 - h * .44, min(44, w * .20), inkk(k)); x += w + R.uniform(8, 26)
        for i in range(7): bx = 90 + 34 * i; line(q_, [(bx, 330), (bx - 10 + 4 * i, 232 - 9 * (i % 3))], 11, inkk(k)); line(q_, [(bx, 330), (bx - 10 + 4 * i, 232 - 9 * (i % 3))], 5, lt(WOOD_, k))
        _lay[('b', round(k, 2))] = s
    return _lay[('b', round(k, 2))]
def layout13(c, t, go=0.0, k=1.0, cat=True, on=1.0, ear=0.0, hisface=None):
    """The whole Loop Line on its table, with the mountain, the tunnel, the cat and the station. go: how far the train has come out."""
    q = lambda v: lt(v, k); ink = inkk(k); yt = 1010; c.new_path(); c.move_to(-140, 1330); c.line_to(-140, yt + 40); c.curve_to(120, yt - 60, 960, yt - 60, W + 140, yt + 40); c.line_to(W + 140, 1330); c.close_path(); lgrad(c, 0, yt - 40, 0, 1330, ((0, q('9CCB6A')), (1, q('5FA04E')))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(13); c.stroke(); R = random.Random(8); [(oval(c, R.uniform(-60, W + 60), R.uniform(yt + 20, 1310), R.uniform(4, 12), R.uniform(2, 5)), fillc(c, q(('7FB85A', 'B9DC7E', '4E8A44')[i % 3]), .8)) for i in range(120)]
    oval(c, 900, 1118, 118, 26); fill_stroke(c, q('5FB4DC'), 9, ink); oval(c, 880, 1112, 50, 8); fillc(c, (1, 1, 1), .5)
    for w, col in ((64, q('A89C8C')), (44, q('8A7E72'))): c.new_path(); c.save(); c.translate(540, 1176); c.scale(1, .185); c.arc(0, 0, 520, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    for i in range(64): a = i * 2 * math.pi / 64; x, y = 540 + 520 * math.cos(a), 1176 + 96 * math.sin(a); line(c, [(x - 16 * math.cos(a), y - 9), (x + 16 * math.cos(a), y + 9)], 7, q('7A4E36'))
    for d in (-9, 9): c.new_path(); c.save(); c.translate(540, 1176 + d); c.scale(1, .185); c.arc(0, 0, 520, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*q('D9DEEC')); c.set_line_width(5); c.stroke()
    mountain13(c, 330, 1216, 640, k); [brushtree(c, x, y, s, v, k) for x, y, s, v in ((700, 1068, 88, '3E8F55'), (770, 1050, 74, '2F7A4E'), (980, 1056, 82, '3E8F55'), (1040, 1090, 96, '2F7A4E'), (620, 1290, 92, '3E8F55'), (1010, 1300, 104, '3E8F55'))]
    hx, hy = 850, 1090; rrect(c, hx - 66, hy - 70, 132, 70, 4, q('F6E8CC'), 8, ink); poly(c, [(hx - 84, hy - 66), (hx - 50, hy - 122), (hx + 50, hy - 122), (hx + 84, hy - 66)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('C2374A'), 8, ink); rrect(c, hx - 44, hy - 58, 88, 30, 4, q('2F7A5E'), 5, ink); text(c, 'HOME', hx, hy - 34, 27, q('FFFFFF')); rrect(c, hx - 14, hy - 24, 28, 24, 2, q(WOOD_D), 5, ink)
    c.save(); c.rectangle(512 - 34, 900, 2000, 600); c.clip(); L_ = 214
    for i in range(3, -1, -1):
        d = go - i * (L_ + 8) - 60; x = 500 + d; y = 1262 - 26 * ramp(x, 760, 1180) ** 1.4
        if x > 330: (loco13(c, x, y, L_ * .92, k, on, t * 14, .5 * on) if i == 0 else car13(c, x, y, L_, k, on, (lambda c, j, w, h: head(c, 0, h * .12, h * .36, sun=1, halo=False, mood='happy') if j == 1 else None) if i == 1 else None, 4, roll=t * 14))
    c.restore(); mountain_front(c, k)
    if cat: cat_curl(c, 120, 1296, 520, t, k, ear)
def mountain_front(c, k):
    """The stones round the tunnel mouth, in front of the train while it comes out."""
    ink = inkk(k); [rrect(c, x, y, w, h, 7, lt('B7AEA2', k), 7, ink) for x, y, w, h in ((440, 1112, 44, 40), (434, 1152, 48, 44), (440, 1196, 44, 40), (432, 1236, 52, 44))]
