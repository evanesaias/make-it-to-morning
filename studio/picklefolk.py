"""The people of Lower Pickle (Long 4): a hundred townspeople who can be zombies (z = 1), people (z = 0) or anything in between, so that they can wake up in front of the camera.
Families are easy to tell by their clothes: that is how the viewer solves the story before the hero does. Use after `import widescreen`."""
from raftkit import *
from runstory import *
import rig

# ---------------- light in town: sky from top to horizon, k = daylight on things, tint = colour of the dark ----------------
OC.update({
 'one':   dict(sky=('0A0A2C', '1D1A54', '43378A', '9470B4'), sea=('43378A', '2A2468', '181542', '0A0A24'), crest='E6CCF4', k=.66, tint='15123E', st=.9),
 'dayz':  dict(sky=('5FB0E4', 'A2D8EE', 'DDF0E2', 'FFF2CC'), sea=('B8E8E4', '4CBAC6', '1C84A8', '0C4C80'), crest='FFFDF0', k=1.0, tint='3A4A6A', st=0),
 'twoz':  dict(sky=('03101A', '0A2A3A', '1C5660', '5C9C86'), sea=('2C6A6A', '164048', '0A2630', '04141C'), crest='CFF2DC', k=.62, tint='06222C', st=.7),
 'three': dict(sky=('050A2C', '12215E', '2E4E9C', '7C98CE'), sea=('3C5CA4', '1E3474', '0E1C4C', '060C2A'), crest='D4E2FF', k=.68, tint='0B1544', st=1),
 'four':  dict(sky=('120720', '34134A', '6C2C70', 'BA6A82'), sea=('7A3A74', '481C54', '260E36', '10061C'), crest='FFC9D0', k=.66, tint='1E0B34', st=.6),
 'dusk4': dict(sky=('2B2C74', '8C4C98', 'F2846C', 'FFCE82'), sea=('F0A08E', '96589A', '4A387E', '1E1B52'), crest='FFE4BE', k=.94, tint='3C2054', st=.12),
 'march': dict(sky=('050818', '0F1A46', '28407F', '5874B4'), sea=('34508C', '1C2F62', '0E1A3E', '060B20'), crest='CFDCFF', k=.74, tint='0C1540', st=1),
 'mist':  dict(sky=('040A12', '0C2030', '20485A', '5A8C94'), sea=('6A9AA0', '305C68', '12303C', '06161E'), crest='D2EEEA', k=.62, tint='0A2430', st=.35),
 'pre':   dict(sky=('10133E', '3A3476', '905690', 'F69A7E'), sea=('C07C8A', '6A4A84', '342A60', '14123A'), crest='FFD6BE', k=.80, tint='241C52', st=.3),
 'rise':  dict(sky=('6C9CE0', 'D2AACC', 'FFC592', 'FFF2C0'), sea=('FFE6A8', 'F59E90', 'A0689E', '4C4490'), crest='FFFBE4', k=1.0, tint='5A3A6E', st=0),
 'late4': dict(sky=('5C74C4', 'C98CAE', 'FFB884', 'FFE8AC'), sea=('FFE0BC', 'D49CA6', '8A6C9E', '454684'), crest='FFF4DA', k=1.0, tint='4A3A6E', st=0),
})

# ---------------- crayon ----------------
def grain(seed=1, s=512, lo=.0):
    """Paper grain: where the wax does not reach."""
    def draw(c):
        a = np.random.default_rng(seed).normal(0, 1, (s // 2, s // 2)); a = cv2.GaussianBlur(np.tile(a, (2, 2)), (0, 0), .9)[:s // 2, :s // 2]; a = (a - a.mean()) / a.std(); v = np.clip(.86 + .42 * a, lo, 1); v = cv2.resize(v, (s, s), interpolation=cv2.INTER_LINEAR)
        d = np.zeros((s, s, 4), np.uint8); d[..., 3] = (v * 255).astype(np.uint8); buf = bytearray(d.tobytes()); im = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, s, s, s * 4); c.set_source_surface(im); c.paint()
    return once(('grain4', seed, s), s, s, draw)
def waxed(c, fn, a=1.0, seed=1, scale=1.0):
    """Whatever fn draws comes out as wax crayon."""
    c.push_group(); fn(c); g = c.pop_group(); p = cairo.SurfacePattern(grain(seed)); p.set_extend(cairo.EXTEND_REPEAT); m = cairo.Matrix(xx=1 / scale, yy=1 / scale); p.set_matrix(m); c.set_source(g); c.mask(p)
    if a > .85: c.set_source(g); c.paint_with_alpha(.30)
def wob(P, amp=2.5, seed=0, step=16):
    """A line the way a seven year old draws it."""
    R = random.Random(seed); out = [];
    for (ax, ay), (bx, by) in zip(P, P[1:]):
        n = max(1, int(math.hypot(bx - ax, by - ay) / step)); out += [(lerp(ax, bx, i / n) + R.gauss(0, amp), lerp(ay, by, i / n) + R.gauss(0, amp)) for i in range(n)]
    return out + [P[-1]]
def cr(c, P, w, col, seed=0, amp=2.2, close=False):
    """One crayon line."""
    line(c, wob(list(P) + ([P[0]] if close else []), amp, seed), w, rgb(col) if isinstance(col, str) else col)
def crfill(c, x, y, w, h, col, lw=11, seed=0, slant=.5, gap=1.25):
    """Scribbled to and fro inside a box (clip first for other shapes)."""
    R = random.Random(seed); n = int(w / (lw * gap)); P = []
    for i in range(n + 1): xx = x + w * i / max(1, n); P += [(xx + R.gauss(0, 2) + slant * h * .2, y + R.gauss(0, 3)), (xx + R.gauss(0, 2) - slant * h * .2, y + h + R.gauss(0, 3))]
    line(c, P, lw, rgb(col) if isinstance(col, str) else col)
def crtext(c, s, x, y, size, col, align='c', seed=0, wild=1.0, font='Schoolbell', bold=1.0):
    """Letters by a child: every one a little different."""
    R = random.Random(seed + len(s)); c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size); adv = [c.text_extents(q)[4] + size * .02 for q in s]; w = sum(adv); x0 = x - (w / 2 if align == 'c' else w if align == 'r' else 0); q = rgb(col) if isinstance(col, str) else col
    for ch, a in zip(s, adv):
        c.save(); c.translate(x0 + a / 2, y + R.gauss(0, size * .018 * wild)); c.rotate(R.gauss(0, .05 * wild)); k = 1 + R.gauss(0, .035 * wild); c.scale(k, k); c.new_path(); c.move_to(-a / 2, 0); c.text_path(ch); c.set_source_rgb(*q); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(size * .045 * bold); c.stroke(); c.restore(); x0 += a
    return w

# ---------------- the people ----------------
SKN = ('F6CFAE', 'E3AE86', 'B97C56', '8A5638', 'FBDDC4', '6B422C', 'D79A72')
ZG, ZD = rgb('9CC48A'), rgb('6E8E7C')
class Who:
    """What somebody looks like. top: colour of the shirt; pat: 'plaid', 'stripes', 'bowl', 'band', 'robe', 'suit' (onesie), 'vest', 'apron', 'dots', None."""
    def __init__(s, skin=0, hair='short', hc='4A2F2A', top='3E8FC4', pat=None, pants='3A4468', shoe='slip', sc='E8C98A', kid=False, h=1.0, glasses=False, beard=None, hat=None, prop=None, c2='F4EFE6', wide=1.0, nose=1.0, leaf=True, old=False, name=''):
        s.__dict__.update(locals()); del s.__dict__['s']
PLAID = dict(top='C93A46', pat='plaid', pants='C93A46', c2='F4C45A')
FAM = dict(
 dad=Who(1, 'balding', '5A3A2A', h=1.0, beard='tache', shoe='slip', sc='8A5A3C', name='DAD', wide=1.12, **PLAID), mom=Who(1, 'bob', '8A4A2A', h=.94, sc='F2A0B8', name='MOM', **PLAID), ben=Who(1, 'spiky', '5A3A2A', kid=True, h=.72, sc='5CA8D8', name='BEN', **PLAID),
 lily=Who(1, 'tails', '8A4A2A', kid=True, h=.62, sc='B98AE0', name='LILY', **PLAID), tim=Who(1, 'tuft', '6B4226', kid=True, h=.46, sc='F2D25A', name='TIM', **PLAID),
 **{f'bowl{i}': Who(sk, hr, hc, top='22A7A0', pat='bowl', pants='2B3052', shoe='bowl', sc='E8E4EC', c2='FFE6B4', h=h, glasses=g, beard=b, wide=w, prop='ball' if i == 0 else None) for i, (sk, hr, hc, h, g, b, w) in enumerate(((3, 'short', '1E1A24', 1.02, False, 'tache', 1.15), (0, 'curls', 'C98A3C', .92, True, None, 1.0), (4, 'bald', '6B4226', .96, False, 'full', 1.25), (2, 'bun', '1E1A24', .90, False, None, 1.0), (6, 'balding', '9C9AA8', .94, True, None, 1.1)))},
 twin1=Who(4, 'none', 'C98A3C', top='F07AA8', pat='suit', pants='F07AA8', sc='F07AA8', c2='FFE3EE', kid=True, h=.56, shoe='foot'), twin2=Who(4, 'none', 'C98A3C', top='F07AA8', pat='suit', pants='F07AA8', sc='F07AA8', c2='FFE3EE', kid=True, h=.56, shoe='foot'),
 pike=Who(0, 'rollers', 'D8DCE8', top='B79AE0', pat='robe', pants='B79AE0', c2='F4EFE6', h=.82, glasses=True, old=True, sc='F2A0B8'),
 gary=Who(4, 'strand', 'B4632E', top='D9B98A', pat='vest', pants='7A6248', c2='4E9A5A', shoe='clog', sc='4E9A5A', h=1.08, glasses=True, wide=.86, nose=1.5, name='GARY'),
)
BANDC = dict(top='1F8A52', pat='band', pants='F4F1E6', c2='F6C445', shoe='boot', sc='2A2F42', hat='shako')
BAND = [Who(sk, hr, hc, h=h, glasses=g, prop=p, wide=w, beard=b, **BANDC) for sk, hr, hc, h, g, p, w, b in (
 (3, 'short', '1E1A24', 1.02, False, 'sousa', 1.2, None), (0, 'bob', 'C98A3C', .92, True, 'clari', 1.0, None), (2, 'bun', '1E1A24', .94, False, 'trump', 1.0, None), (4, 'curls', 'B4532E', .98, False, 'bone', 1.0, None), (6, 'short', '3A2A2A', 1.0, True, 'bone', 1.05, 'tache'), (1, 'bob', '3A2A2A', .90, False, 'pic', 1.0, None),
 (5, 'short', '1E1A24', 1.0, False, 'trump', 1.0, None), (0, 'balding', '9C9AA8', .96, True, 'cymb', 1.15, 'tache'), (3, 'bun', '1E1A24', .92, True, 'glock', 1.0, None), (4, 'short', 'E8D9A8', .98, False, 'sousa', 1.1, None), (2, 'curls', '1E1A24', .95, False, 'clari', 1.0, None), (1, 'short', '6B4226', 1.0, False, 'trump', 1.0, None),
 (6, 'bob', '1E1A24', .93, True, 'pic', 1.0, None), (0, 'curls', '6B4226', .97, False, 'clari', 1.0, None), (5, 'bun', '1E1A24', .95, False, 'bone', 1.0, None), (4, 'bob', 'B4532E', .91, False, 'trump', 1.0, None), (2, 'short', '1E1A24', 1.03, False, 'sousa', 1.2, 'full'), (1, 'bun', '8A4A2A', .92, True, 'tri', 1.0, None), (0, 'short', 'C98A3C', 1.05, False, 'mace', 1.0, 'tache'))]
def townie(i):
    """Somebody else from town. The same number is always the same person."""
    R = random.Random(i * 7919 + 3); sk = R.randrange(7); dark = sk in (2, 3, 5); hc = R.choice(('1E1A24', '3A2A2A', '9C9AA8') if dark else ('4A2F2A', '6B4226', 'C98A3C', 'B4532E', 'E8D9A8', '9C9AA8')); kid = R.random() < .18
    return Who(sk, R.choice(('short', 'spiky', 'tails', 'curls') if kid else ('short', 'bob', 'curls', 'bun', 'balding', 'short', 'rollers')), hc, top=R.choice(('E8674F', '3E8FC4', 'F2B63C', '5DAF7A', '9A6FC0', 'F4EFE6', '46526E', 'E58AA8', '2E8C8C')), pat=R.choice((None, 'stripes', 'plaid', 'dots', 'robe', 'apron', None)), pants=R.choice(('3A4468', '5A4A6A', '7A6248', '46526E', '8A9AB8')), sc=R.choice(('E8C98A', '8A5A3C', 'F2A0B8', '5CA8D8', '2A2F42')), c2=R.choice(('F4EFE6', 'F4C45A', '2A2F42', 'FFD0DC')), kid=kid, h=R.uniform(.58, .74) if kid else R.uniform(.88, 1.04), glasses=R.random() < .3, beard=R.choice((None, None, 'tache', 'full')) if not kid else None, wide=R.uniform(.92, 1.2), hat=R.choice((None,) * 6 + ('beret', 'chef', 'night')))

def skinof(p, z): return mix(rgb(SKN[p.skin]), mix(ZG, rgb(SKN[p.skin]), .30 if p.skin in (2, 3, 5) else .10), .86 * z)
def head4(c, x, y, r, p, z=1.0, look=(0, 0), tilt=0.0, blink=0.0, talk=0.0, mood=None, t=0.0, chew=0.0, seed=0, back=False, hair_leaf=True):
    """A head. mood None: a zombie stares, a person smiles. Moods: happy, sad, sorry, shock, sleep, calm."""
    S = Q(skinof(p, z)); D = mix(S, Q('3A5A50') if z > .5 else Q('7A3A2E'), .34); HC = Q(mix(rgb(p.hc), ZD, .22 * z)); ink = inkk(); lw = .125; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r * (p.wide ** .5), r); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    st = p.hair; suit = p.pat == 'suit'
    if suit: [(c.new_path(), c.arc(k * .74, -.86, .34, 0, 2 * math.pi), fs(Q(p.top)), c.new_path(), c.arc(k * .74, -.86, .15, 0, 2 * math.pi), fillc(c, Q(p.c2))) for k in (-1, 1)]; c.new_path(); c.arc(0, 0, 1.20, 0, 2 * math.pi); fs(Q(p.top))
    if st == 'bob': c.new_path(); c.move_to(-1.0, .9); c.curve_to(-1.42, -.2, -1.02, -1.28, 0, -1.28); c.curve_to(1.02, -1.28, 1.42, -.2, 1.0, .9); c.close_path(); fs(HC)
    if st == 'tails': [(c.save(), c.translate(k * 1.02, -.30), c.rotate(k * (.5 + .06 * math.sin(t * 2))), oval(c, 0, .42, .24, .56), c.restore(), fs(HC)) for k in (-1, 1)]
    if st == 'bun': c.new_path(); c.arc(0, -1.22, .40, 0, 2 * math.pi); fs(HC)
    if st in ('curls', 'rollers'): [(c.new_path(), c.arc(.98 * math.cos(b), -.12 + .98 * math.sin(b), .36, 0, 2 * math.pi), fs(HC)) for b in [math.pi * (.98 + .173 * i) for i in range(7)]]
    if back:
        c.new_path(); c.arc(0, 0, 1.0, 0, 2 * math.pi); fs(HC if st not in ('bald', 'balding', 'none') else S)
        if st == 'balding': c.new_path(); c.move_to(-1, .1); c.curve_to(-.9, .9, .9, .9, 1, .1); c.curve_to(.6, .35, -.6, .35, -1, .1); c.close_path(); fs(HC, .8)
        if p.hat: hat4(c, p, 0, back=True)
        c.restore(); return
    if not suit: [(c.new_path(), c.arc(k * .99, .12, .20, 0, 2 * math.pi), fs(S, .85)) for k in (-1, 1)]
    c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); fs(S)
    if p.beard == 'full': c.new_path(); c.move_to(-.99, .10); c.curve_to(-1.05, .95, -.5, 1.26, 0, 1.26); c.curve_to(.5, 1.26, 1.05, .95, .99, .10); c.curve_to(.7, .40, .5, .34, .30, .36); c.curve_to(.1, .28, -.1, .28, -.30, .36); c.curve_to(-.5, .34, -.7, .40, -.99, .10); c.close_path(); fs(HC, .9)
    if st == 'short': c.new_path(); c.move_to(-1.02, .02); c.curve_to(-1.14, -.82, -.62, -1.22, 0, -1.20); c.curve_to(.62, -1.22, 1.14, -.82, 1.02, .02); c.curve_to(.84, -.44, .44, -.56, .10, -.54); c.curve_to(-.30, -.52, -.80, -.46, -1.02, .02); c.close_path(); fs(HC)
    elif st in ('bob', 'curls', 'tails', 'bun'): c.new_path(); c.move_to(-1.03, .12); c.curve_to(-1.16, -.82, -.6, -1.22, 0, -1.18); c.curve_to(.6, -1.22, 1.16, -.82, 1.03, .12); c.curve_to(.84, -.30, .55, -.56, .26, -.64); c.curve_to(-.2, -.40, -.75, -.32, -1.03, .12); c.close_path(); fs(HC)
    elif st == 'spiky': poly(c, [(-1.0, -.10), (-1.16, -.62), (-.78, -.70), (-.72, -1.22), (-.30, -.98), (.04, -1.44), (.30, -1.0), (.74, -1.24), (.78, -.70), (1.16, -.58), (1.0, -.10), (.62, -.50), (.2, -.60), (-.3, -.58), (-.66, -.46)]); fs(HC)
    elif st == 'balding': [(c.new_path(), c.move_to(k * .72, -.74), c.curve_to(k * 1.10, -.66, k * 1.22, -.2, k * 1.02, .10), c.curve_to(k * .92, -.14, k * .90, -.42, k * .72, -.74), c.close_path(), fs(HC, .9)) for k in (-1, 1)]; [line(c, [(-.34 + q * .22, -.98), (-.22 + q * .26, -1.18 - .06 * q)], .06, HC) for q in range(3)]
    elif st == 'tuft': c.new_path(); c.move_to(-.30, -.92); c.curve_to(-.34, -1.42, .04, -1.36, -.02, -1.10); c.curve_to(.10, -1.52, .46, -1.36, .28, -.92); c.close_path(); fs(HC, .9)
    elif st == 'strand': [(c.new_path(), c.move_to(k * .80, -.62), c.curve_to(k * 1.12, -.5, k * 1.20, -.1, k * 1.02, .14), c.curve_to(k * .92, -.1, k * .92, -.36, k * .80, -.62), c.close_path(), fs(HC, .9)) for k in (-1, 1)]; [(c.new_path(), c.move_to(-.80, -.62 - q * .10), c.curve_to(-.3, -1.24 - q * .10, .3, -1.18 - q * .06, .66, -.80 - q * .02), c.set_source_rgb(*ink), c.set_line_width(.20), c.stroke_preserve(), c.set_source_rgb(*HC), c.set_line_width(.10), c.stroke()) for q in (0, 1)]
    elif st == 'rollers': [(rr(c, -.24 + q * .56, -1.20 + abs(q) * .16, .48, .40, .12), fs(Q('F07AA8' if q else '7AC4E8'), .8), line(c, [(-.12 + q * .56, -1.02 + abs(q) * .16), (.12 + q * .56, -1.02 + abs(q) * .16)], .05, ink, .7)) for q in (-1, 0, 1)]
    if p.hat: hat4(c, p, 1)
    lx, ly = look[0] * .15, look[1] * .11; zz = z > .45 and mood not in ('happy', 'calm', 'smile'); my = .52 + ly
    for k in (-1, 1): oval(c, k * .64 + lx * .5, .36 + ly * .5, .15, .10); fillc(c, Q('F0808A'), .42 * (1 - z) + (.10 if mood == 'sorry' else 0))
    for k in (-1, 1):
        px, py = k * .37 + lx, .02 + ly; c.set_source_rgb(*ink)
        if blink > .5 or mood == 'sleep': c.new_path(); c.arc(px, py - .02, .17, math.pi * .15, math.pi * .85); c.set_line_width(lw * .9); c.stroke()
        elif mood == 'happy': c.new_path(); c.arc(px, py + .10, .17, math.pi * 1.12, math.pi * 1.88); c.set_line_width(lw); c.stroke()
        elif zz or mood == 'shock':
            e = (.27 if k < 0 else .235) * (1.10 if mood == 'shock' else 1)
            if zz and mood != 'shock': c.new_path(); c.arc(px, py + .13, e * 1.04, math.pi * .10, math.pi * .90); c.set_source_rgba(*mix(D, Q('6A4A8A'), .45), .75); c.set_line_width(.10); c.stroke()
            oval(c, px, py, e, e * 1.02); c.set_source_rgb(*Q((1, 1, .93), max(.72, AMB[0]))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(.075); c.stroke(); c.new_path(); c.arc(px + lx * .62 + (0 if mood == 'shock' else -k * .02), py + ly * .55 + .02, .085 if mood != 'shock' else .07, 0, 2 * math.pi); fillc(c, ink)
            if mood != 'shock':
                d = {'sorry': .30, None: .52}.get(mood, .52); c.save(); oval(c, px, py, e * 1.06, e * 1.08); c.clip(); c.new_path(); y1 = py - e * 1.1 + 2 * e * d * .92
                if mood == 'sorry': poly(c, [(px - .4, py - .5), (px + .4, py - .5), (px + .4, y1 + k * .11), (px - .4, y1 - k * .11)])
                else: c.rectangle(px - .4, py - .5, .8, y1 - py + .5)
                c.set_source_rgb(*mix(S, D, .30)); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(.075); c.stroke(); c.restore(); oval(c, px, py, e, e * 1.02); c.set_source_rgb(*ink); c.set_line_width(.075); c.stroke()
        else: oval(c, px, py, .105, .15); fillc(c, ink); c.new_path(); c.arc(px + .035, py - .06, .04, 0, 2 * math.pi); fillc(c, (1, 1, 1))
        b = {'sorry': -.13, 'sad': -.11, 'shock': -.06, 'happy': -.03}.get(mood, .03 if zz else -.02); up = -.40 if (zz or mood == 'shock') else -.28; line(c, [(px - k * .17, py + up + b), (px + k * .17, py + up - b)], lw * .85, mix(HC, ink, .45)) if not suit else None
        if p.glasses: c.new_path(); c.arc(px, py, .32, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .16); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(.075); c.stroke(); line(c, [(px + k * .32, py - .02), (k * .97, .0)], .06, ink)
    if p.glasses: line(c, [(-.07 + lx, ly - .02), (.07 + lx, ly - .02)], .07, ink)
    n = p.nose; c.new_path(); c.move_to(lx * 1.4 - .03, .10 + ly); c.curve_to(lx * 1.4 + .20 * n, .22 + .06 * n + ly, lx * 1.4 + .15 * n, .34 + .06 * n + ly, lx * 1.4 - .08, .32 + .04 * n + ly); c.set_source_rgb(*mix(S, ink, .62)); c.set_line_width(lw * .8); c.stroke()
    my += .05 * (n - 1) * 1.4 + (.05 if p.beard == 'tache' else 0)
    if p.old: [line(c, [(k * .68 + lx, .06 + j * .09), (k * .84 + lx, .02 + j * .12)], .035, D) for k in (-1, 1) for j in (0, 1)]
    if chew: k = math.sin(t * 9); oval(c, lx + .16 * k, my + .04, .24 - .05 * abs(k), .10 + .04 * abs(k)); fillc(c, Q('5A2430')); c.set_source_rgb(*ink); c.set_line_width(lw * .7); c.stroke()
    elif talk > .08: oval(c, lx, my + .03, .19, .05 + .15 * min(1, talk)); fillc(c, Q('5A2430')); c.set_source_rgb(*ink); c.set_line_width(lw * .7); c.stroke()
    elif mood == 'happy': c.new_path(); c.arc(lx, my - .16, .32, math.pi * .10, math.pi * .90); c.close_path(); fs(Q('8E2F3A'), .75)
    elif mood in ('sorry', 'sad'): c.new_path(); c.arc(lx, my + .24, .22, math.pi * 1.2, math.pi * 1.8); c.set_source_rgb(*ink); c.set_line_width(lw * .9); c.stroke()
    elif mood == 'shock': oval(c, lx, my + .06, .12, .17); fillc(c, ink)
    elif mood == 'sleep': c.new_path(); c.arc(lx, my - .10, .16, math.pi * .2, math.pi * .8); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    elif zz:      # a mouth that hangs open a little, with one good tooth
        c.new_path(); c.move_to(lx - .30, my - .03); c.curve_to(lx - .12, my - .09, lx + .12, my - .02, lx + .28, my - .08); c.curve_to(lx + .30, my + .17, lx - .20, my + .22, lx - .30, my - .03); c.close_path(); fs(Q('4A2436'), .75); i = -1 if seed % 2 else 1; c.rectangle(lx + i * .12 - .055, my - .05, .11, .11); fillc(c, Q('FFF6E0', max(.8, AMB[0])))
    else: c.new_path(); c.arc(lx, my - .16, .23, math.pi * .2, math.pi * .8); c.set_source_rgb(*ink); c.set_line_width(lw * .9); c.stroke()
    if p.beard == 'tache': c.new_path(); c.move_to(lx, .36 + ly); c.curve_to(lx + .22, .28 + ly, lx + .48, .40 + ly, lx + .50, .60 + ly); c.curve_to(lx + .28, .54 + ly, lx + .12, .52 + ly, lx, .50 + ly); c.curve_to(lx - .12, .52 + ly, lx - .28, .54 + ly, lx - .50, .60 + ly); c.curve_to(lx - .48, .40 + ly, lx - .22, .28 + ly, lx, .36 + ly); c.close_path(); fs(HC, .8)
    if p.leaf and z > .35 and hair_leaf and not p.hat: leaf4(c, (.46 if seed % 3 else -.5), -1.02 if not suit else -1.2, .34, .6 + seed, ('E8632E', 'F2A83C', 'C9403A')[seed % 3])
    c.restore()
def leaf4(c, x, y, s, rot, col, lw=.16):
    """A maple leaf that fell on something."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.new_path(); P = [(0, -1), (.22, -.5), (.62, -.62), (.52, -.12), (1, .12), (.5, .34), (.56, .72), (.1, .5), (0, .9), (-.1, .5), (-.56, .72), (-.5, .34), (-1, .12), (-.52, -.12), (-.62, -.62), (-.22, -.5)]; [c.line_to(*q) for q in P]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); (fill_stroke(c, Q(col), lw, inkk()) if lw else fillc(c, Q(col))); line(c, [(0, .9), (0, -.4)], .08, inkk(), .55); c.restore()
def hat4(c, p, front=1, back=False):
    ink = inkk(); lw = .125
    if p.hat == 'shako':
        g, gold = Q(p.top), Q(p.c2); poly(c, [(-.84, -.52), (-.96, -1.86), (.96, -1.86), (.84, -.52)]); fill_stroke(c, g, lw, ink); oval(c, 0, -1.86, .96, .16); fill_stroke(c, mix(g, ink, .25), lw * .8, ink); c.new_path(); c.move_to(-.10, -1.9); c.curve_to(-.42, -2.5, -.10, -3.0, .10, -3.02); c.curve_to(.36, -2.8, .34, -2.3, .12, -1.9); c.close_path(); fill_stroke(c, gold, lw, ink); line(c, [(-.88, -.92), (0, -.70), (.88, -.92)], .16, ink); line(c, [(-.88, -.92), (0, -.70), (.88, -.92)], .08, gold)
        if not back: c.new_path(); c.save(); c.translate(0, -1.28); c.rotate(.5); c.scale(.20, .34); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fill_stroke(c, Q('9BD35A'), lw * .8, ink); c.new_path(); c.move_to(-.98, -.46); c.curve_to(-.6, -.78, .6, -.78, .98, -.46); c.curve_to(.6, -.30, -.6, -.30, -.98, -.46); c.close_path(); fill_stroke(c, Q('2A2F42'), lw, ink)
    elif p.hat == 'chef': [(c.new_path(), c.arc(q, -1.42 - .12 * (q == 0), .46, 0, 2 * math.pi), fill_stroke(c, Q('FFFDF6'), lw, ink)) for q in (-.48, .48, 0)]; rr(c, -.80, -1.30, 1.6, .62, .1); fill_stroke(c, Q('FFFDF6'), lw, ink)
    elif p.hat == 'garrison': poly(c, [(-1.02, -.46), (-.72, -1.22), (.62, -1.42), (1.04, -.58)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q('6A7A4A'), lw, ink); line(c, [(-.98, -.60), (1.00, -.74)], .07, ink, .5); c.new_path(); c.arc(.62, -.98, .10, 0, 2 * math.pi); fill_stroke(c, Q('F6C445'), lw * .6, ink)
    elif p.hat == 'beret': c.new_path(); c.move_to(-1.06, -.50); c.curve_to(-1.3, -1.3, .9, -1.6, 1.16, -.62); c.curve_to(.5, -.74, -.5, -.72, -1.06, -.50); c.close_path(); fill_stroke(c, Q('8A3A5A'), lw, ink); line(c, [(.1, -1.26), (.16, -1.46)], .10, ink)
    elif p.hat == 'night': c.new_path(); c.move_to(-1.0, -.44); c.curve_to(-1.0, -1.2, -.2, -1.6, .5, -1.5); c.curve_to(1.2, -1.4, 1.5, -.9, 1.52, -.3); c.curve_to(1.2, -.8, 1.0, -.84, 1.0, -.44); c.curve_to(.4, -.66, -.4, -.66, -1.0, -.44); c.close_path(); fill_stroke(c, Q('6A8AD8'), lw, ink); c.new_path(); c.arc(1.52, -.22, .20, 0, 2 * math.pi); fill_stroke(c, Q('FFFDF6'), lw * .8, ink)
def pattern4(c, p, col):
    """The pattern on a shirt; coordinates in body units (clip is set)."""
    q = p.pat
    if q == 'plaid':
        for i in range(-5, 6): c.rectangle(i * .056 - .010, -.8, .022, .9); fillc(c, mix(col, inkk(), .42), .62)
        for i in range(18): c.rectangle(-.4, -.8 + i * .056, .8, .022); fillc(c, mix(col, inkk(), .42), .62)
        for i in range(-5, 6): c.rectangle(i * .056 + .022, -.8, .006, .9); fillc(c, Q(p.c2), .9)
        for i in range(18): c.rectangle(-.4, -.8 + i * .056 + .032, .8, .006); fillc(c, Q(p.c2), .9)
    elif q == 'stripes': [(c.rectangle(-.4, -.8 + i * .066, .8, .030), fillc(c, Q(p.c2))) for i in range(14)]
    elif q == 'dots': [(c.new_path(), c.arc(-.2 + (i % 6) * .08 + (i // 6 % 2) * .04, -.76 + (i // 6) * .06, .013, 0, 2 * math.pi), fillc(c, Q(p.c2))) for i in range(60)]
    elif q == 'bowl': c.rectangle(-.4, -.8, .33, .9); fillc(c, Q(p.c2)); c.rectangle(.09, -.8, .4, .9); fillc(c, Q(p.c2), 0); [(c.new_path(), c.arc(-.0 + .008, -.62 + i * .07, .008, 0, 2 * math.pi), fillc(c, inkk())) for i in range(4)]
    elif q == 'suit': oval(c, 0, -.44, .085, .15); fillc(c, Q(p.c2))
    elif q == 'vest': c.new_path(); c.move_to(-.15, -.80); c.line_to(0, -.56); c.line_to(.15, -.80); c.line_to(.4, -.8); c.line_to(.4, .1); c.line_to(-.4, .1); c.line_to(-.4, -.8); c.close_path(); fill_stroke(c, Q(p.c2), .020, inkk()); [line(c, [(-.16 + i * .064, -.40), (-.128 + i * .064, -.37), (-.096 + i * .064, -.40)], .012, Q('BFE39A')) for i in range(5)]
    elif q == 'robe': poly(c, [(-.06, -.8), (0, -.58), (.06, -.8)]); fillc(c, Q(p.c2)); line(c, [(0, -.58), (0, .1)], .014, inkk(), .8); c.rectangle(-.4, -.47, .8, .036); fillc(c, Q(p.c2))
    elif q == 'apron': rr(c, -.085, -.64, .17, .5, .03); fill_stroke(c, Q('FFFDF6'), .016, inkk())
    elif q == 'band': line(c, [(-.16, -.74), (.13, -.42)], .042, inkk()); line(c, [(-.16, -.74), (.13, -.42)], .028, Q('FFFDF6')); [(c.new_path(), c.arc(-.045 + .09 * (i % 2), -.63 + .06 * (i // 2), .011, 0, 2 * math.pi), fillc(c, Q(p.c2))) for i in range(6)]; c.rectangle(-.4, -.425, .8, .030); fillc(c, Q(p.c2))
def shoes4(c, p, x, y, face=1, lift=0.0):
    ink = inkk(); c.save(); c.translate(x, y)
    if p.shoe == 'boot': rr(c, -.030, -.10, .062, .10, .02); fill_stroke(c, Q(p.sc), .018, ink)
    rr(c, -.042 + face * .016, -.044, .094, .050, .022); fill_stroke(c, Q(p.sc), .018, ink)
    if p.shoe == 'slip': c.new_path(); c.arc(face * .036, -.040, .017, 0, 2 * math.pi); fill_stroke(c, Q('FFFDF6'), .010, ink)
    if p.shoe == 'bowl': rr(c, -.02 + face * .012, -.044, .040, .024, .006); fillc(c, Q('E8354A'))
    if p.shoe == 'clog': [(c.new_path(), c.arc(-.010 + face * .014 + q * .018, -.026, .005, 0, 2 * math.pi), fillc(c, ink)) for q in range(3)]
    c.restore()
def zed(c, x, y, s, p, t=0.0, z=1.0, feet=None, hands=None, lean=0.0, look=(0, 0), tilt=0.0, face=1, mood=None, blink=0.0, talk=0.0, chew=0.0, seed=0, behind=None, front=None, walk=None, arms='hang', back=False, bob=0.0, headless=False):
    """A whole person. x, y: the ground between the feet, s: what a grown-up of height 1 measures. walk: phase of the step (None stands). arms: 'hang', 'reach' (the classic), or give hands in body units from the shoulder.
    behind(c), front(c): things in body units (shoulder at 0, -.70), under or over the body. Returns the points hands, head and shoulder in picture coordinates."""
    S = s * p.h; kid = p.kid; ink = inkk(); r = (.185 if kid else .138); hy = -.36 if kid else -.42; sy = -.60 if kid else -.70; L_ = (.36 if kid else .42) / 2 + .012; w = .050 * (1.15 if kid else 1); skn = Q(skinof(p, z)); top, pants = Q(p.top), Q(p.pants); sway = .012 * math.sin(t * 1.3 + seed * 1.7) if walk is None else 0; ln = lean + sway
    if walk is not None and feet is None: a = walk; st = .11 * (1 if not kid else .9); feet = ((st * math.cos(a) * face, -.05 * max(0, math.sin(a))), (-st * math.cos(a) * face, -.05 * max(0, -math.sin(a)))); bob += .012 * abs(math.sin(a))
    feet = feet or ((-.075, 0), (.075, 0)); hx = -ln * .06; hip = (hx, hy - bob); sh = (hx + math.sin(ln) * (hip[1] - sy + 0) * 1.0, sy - bob); hd = (sh[0] + math.sin(ln) * r * 1.2, sh[1] - r * (1.02 if kid else 1.12))
    if hands is None: g = .010 * math.sin(t * 1.1 + seed); hands = (((-.150, .27 + g), (.150, .27 - g)) if not kid else ((-.15, .20 + g), (.15, .20 - g))) if arms == 'hang' else ((face * .25, .06 + g * 1.5), (face * .30, .02 - g * 1.5))
    out = {}; c.save(); c.translate(x, y); c.scale(S, S); c.set_line_join(cairo.LINE_JOIN_ROUND); sw = .19 * p.wide
    def sleeve4(P, col, band=None):
        line(c, P, w * 1.70, ink); line(c, P, w * 1.02, col)
        if band: c.save(); c.set_dash([.020, .036]); line(c, P, w * 1.02, band, .55); c.restore(); c.set_dash([])
    def arm(i):
        if hands[i] is None: return
        h = (sh[0] + hands[i][0], sh[1] + hands[i][1]); a = (sh[0] + (-1, 1)[i] * sw * .30, sh[1] + .045); al = min(.170, math.hypot(h[0] - a[0], h[1] - a[1]) * .5 * 1.035 + .001); e = joint(*a, *h, al, al, (1, -1)[i] if arms == 'hang' else face); sleeve4([a, e, h], top, mix(top, ink, .5) if p.pat == 'plaid' else (Q(p.c2) if p.pat == 'stripes' else None)); c.new_path(); c.arc(*h, w * .72, 0, 2 * math.pi); fill_stroke(c, skn if p.pat != 'suit' else top, w * .38, ink); out[i] = (x + h[0] * S, y + h[1] * S)
    if behind: c.save(); c.translate(sh[0], sh[1]); behind(c); c.restore()
    skirt = p.pat == 'robe'
    for fx, fy in feet:
        f = (fx, fy - .02); hq = (hip[0] + math.copysign(.022, fx) * (walk is None), hip[1]); ll = min(L_ + .01, math.hypot(f[0] - hq[0], f[1] - hq[1]) * .5 * 1.012 + .001) if walk is None else L_; k = joint(*hq, *f, ll, ll, -face); sleeve4([hq, k, f], pants if not skirt else skn, mix(pants, ink, .5) if p.pat == 'plaid' else None)
        if p.pat == 'band': line(c, [hq, k, f], .010, Q(p.top))
        shoes4(c, p, f[0], f[1] + .02, face)
    if back or not front: pass
    body = lambda: (c.new_path(), c.move_to(sh[0] - sw * .5, sh[1] + .10), c.curve_to(sh[0] - sw * .5, sh[1] - .005, sh[0] - sw * .2, sh[1] - .012, sh[0], sh[1] - .012), c.curve_to(sh[0] + sw * .2, sh[1] - .012, sh[0] + sw * .5, sh[1] - .005, sh[0] + sw * .5, sh[1] + .10), c.line_to(hip[0] + sw * (.60 if not skirt else .78), hip[1] + (.035 if not skirt else .27)), c.curve_to(hip[0] + sw * .3, hip[1] + (.055 if not skirt else .30), hip[0] - sw * .3, hip[1] + (.055 if not skirt else .30), hip[0] - sw * (.60 if not skirt else .78), hip[1] + (.035 if not skirt else .27)), c.close_path())
    body(); fill_stroke(c, top, .034, ink); c.save(); body(); c.clip(); c.translate(sh[0], sh[1] + .70); pattern4(c, p, top); c.restore(); body(); c.set_source_rgb(*ink); c.set_line_width(.026); c.stroke()
    if not headless: c.save(); c.restore(); head4(c, hd[0], hd[1], r, p, z, look, tilt + ln * .5, blink, talk, mood, t, chew, seed, back)
    if front: c.save(); c.translate(sh[0], sh[1]); front(c); c.restore()
    arm(0); arm(1); c.restore(); out['head'] = (x + hd[0] * S, y + hd[1] * S); out['r'] = r * S; out['sh'] = (x + sh[0] * S, y + sh[1] * S); return out
