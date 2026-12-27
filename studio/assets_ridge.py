"""Set pieces for Night 31: a ridge in Colorado under a thunderhead, a big gray dog whose fur can stand straight up (`puff`), lightning and what it does to the rock where somebody just sat, a hillside to run down, a yellow car from outside and from the front with two in it, the view out of its windshield at a mountain with one light on it,
a round timer that starts again with every thunder, the same mountain in the morning with a road and an old truck, Walt, a tailgate with coffee. The mountain has the same shape at night, in a flash and at sunrise (`mount31`)."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake
from assets_cave import soundword
from assets_poles import side26, folk26, face26
from assets_tent import tufts30, furpath30, eyes30, mug30, torso30, col_
from runstory import bow, heropack, RIB

def fd(a, b, k): return mix(rgb(a) if isinstance(a, str) else a, rgb(b) if isinstance(b, str) else b, clamp(k))
TOD31 = {
 'dusk':  dict(sky=('17142F', '3A2858', '8A4A78', 'F08C5E', 'FFD890'), cl=('241E42', '4A3764', '76507E'), far=('9A5A78', '6A4470', '46345F'), rock=('8A7C94', '55496E', '2F2A4A'), grass=('8A7A5E', '4E4656', '2A2744'), lit=.86, rain=0),
 'night': dict(sky=('060817', '0D1230', '18204C', '26326A', '3A4684'), cl=('0B0F26', '161C3E', '263060'), far=('26305E', '1A2248', '121834'), rock=('4E5A86', '2E3760', '161B38'), grass=('2C3C5A', '1C2744', '0E142C'), lit=.58, rain=1),
 'late':  dict(sky=('0E1846', '27387E', '6A62AC', 'D88A98', 'FFC896'), cl=('2A326C', '5A5698', 'B07EA8'), far=('6A62A0', '4A4884', '30346A'), rock=('7C7CA8', '4E5084', '2A2E5C'), grass=('5E7278', '3C4C66', '222C4E'), lit=.78, rain=0),
 'dawn':  dict(sky=('4A84D8', '8CB8EE', 'D6DCF2', 'FFE0B0', 'FFF2CC'), cl=('FFFFFF', 'FFF0DC', 'F2CDB8'), far=('B6B4DC', '9296CC', '7C86BE'), rock=('E6CDB0', 'B09AA2', '7C7494'), grass=('C6D468', '8CB25A', '4E8458'), lit=1.0, rain=0),
}
def pal31(a, b, k):
    """Between two times of the day."""
    if k <= 0: return TOD31[a]
    A, B = TOD31[a], TOD31[b]; return {q: (tuple(mix(rgb(x), rgb(y), k) for x, y in zip(A[q], B[q])) if isinstance(A[q], tuple) else lerp(A[q], B[q], k)) for q in A}

# ---------------- the dog ----------------
G1, G2, G3, MZ, EAR = '8790B0', 'B4BDD6', '5C6588', 'EEF0F6', '4C5476'
def fur31(c, x, y, rx, ry, n, puff, seed, col, ink, t=0.0, lw=8, rot=0.0, soft_=.13, hard=.60):
    """A patch of fur. puff: 0 it lies down, 1 every hair stands straight out."""
    j = 1 + .05 * puff * math.sin(t * 71 + seed); c.save(); c.translate(x, y); c.rotate(rot); furpath30(c, tufts30(random.Random(seed), rx, ry, n, lerp(soft_, hard, puff) * j, lean=lerp(.42, .02, puff))); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_miter_limit(3); fill_stroke(c, col, lw, ink); c.restore()
def bolt_(c, x, y, s, col=SUN, ink=INK, rot=0.0, lw=.14):
    """The little bolt on his tag."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); poly(c, [(.10, -.62), (-.40, .10), (-.08, .10), (-.20, .62), (.40, -.14), (.08, -.14), (.26, -.62)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, col_(col), lw, ink); c.restore()
def doghead31(c, x, y, r, t=0.0, puff=0.0, look=(0, 0), ears=0.0, mood='calm', tongue=0.0, blink=0.0, tilt=0.0, lit=1.0, talk=0.0, n=20):
    """His head from the front. ears: 0 they hang, 1 they stand up. mood: calm, shock, sad, happy, sleepy, flat."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(tilt); lw = r * .105
    for k in (-1, 1):      # ears behind the head
        a = lerp(1.05, -.35, ears) + .05 * math.sin(t * 3 + k) + puff * -.5; c.save(); c.translate(k * r * .72, -r * lerp(.42, .66, ears)); c.rotate(k * a); path(c, ('M', -r * .26, r * .10), ('C', -r * .40, -r * .42, -r * .22, -r * .98, k * r * .06, -r * 1.02), ('C', r * .24, -r * .94, r * .40, -r * .40, r * .26, r * .10), 'Z'); fill_stroke(c, q(EAR), lw, ink); c.restore()
    fur31(c, 0, 0, r * 1.02, r * .96, n, puff, 4, q(G1), ink, t, lw, 0, .15, .62)
    [line(c, [(r * a, -r * b), (r * (a * 1.12 + d), -r * (b + .20 + .25 * puff))], r * .055, q(G3), .8) for a, b, d in ((-.44, .60, -.03), (-.14, .72, .0), (.18, .72, .02), (.48, .58, .04))]
    lx, ly = look[0] * r * .10, look[1] * r * .08
    for k in (-1, 1): oval(c, k * r * .36 + lx, -r * .16 + ly, r * .32, r * .34, k * .25); fillc(c, q(G2))      # light patches round the eyes
    oval(c, lx * 1.5, r * .40 + ly, r * .50, r * .40); fill_stroke(c, q(MZ), lw * .85, ink)
    if tongue > .05: b = r * .05 * math.sin(t * 14) * tongue; path(c, ('M', lx * 1.5 - r * .15, r * .60 + ly), ('C', lx * 1.5 - r * .18, r * (.60 + .46 * tongue) + b, lx * 1.5 + r * .18, r * (.60 + .46 * tongue) + b, lx * 1.5 + r * .15, r * .60 + ly), 'Z'); fill_stroke(c, q('F2788A'), lw * .7, ink)
    my = r * .56 + ly; mx = lx * 1.5; c.set_line_cap(cairo.LINE_CAP_ROUND)
    if talk > .05 or mood == 'shock': oval(c, mx, my + r * .06, r * .13, r * (.06 + .12 * max(talk, .6 if mood == 'shock' else 0))); fill_stroke(c, q('6A1F28'), lw * .6, ink)
    else:
        up = {'happy': .12, 'sad': -.10, 'flat': 0.0}.get(mood, .05); c.new_path(); c.move_to(mx - r * .24, my - r * up); c.curve_to(mx - r * .12, my + r * up, mx - r * .03, my + r * .05, mx, my - r * .06); c.curve_to(mx + r * .03, my + r * .05, mx + r * .12, my + r * up, mx + r * .24, my - r * up); c.set_source_rgb(*ink); c.set_line_width(lw * .75); c.stroke()
    line(c, [(mx, r * .28 + ly), (mx, my - r * .06)], lw * .6, ink); oval(c, mx, r * .20 + ly, r * .19, r * .135); fillc(c, ink); oval(c, mx - r * .05, r * .155 + ly, r * .06, r * .03); fillc(c, (1, 1, 1), .7 * lit)
    for k in (-1, 1):
        px, py = k * r * .36 + lx, -r * .14 + ly
        if blink > .5 or mood == 'sleepy': c.new_path(); c.arc(px, py - r * .02, r * .13, math.pi * .12, math.pi * .88); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
        elif mood == 'happy' and blink < 0: pass
        elif mood == 'shock': oval(c, px, py, r * .22, r * .25); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .65); c.stroke(); oval(c, px + look[0] * r * .08, py + look[1] * r * .10, r * .095, r * .11); fillc(c, ink)
        else: oval(c, px, py, r * .125, r * .155); fillc(c, ink); c.new_path(); c.arc(px + r * .04, py - r * .06, r * .042, 0, 7); fillc(c, (1, 1, 1))
        dy = {'sad': -.14, 'shock': -.26, 'flat': .03}.get(mood, -.04); sl = {'sad': .12, 'shock': .06, 'flat': -.02}.get(mood, .02); line(c, [(px - k * r * .16, py + r * (dy - .22 - sl)), (px + k * r * .17, py + r * (dy - .20 + sl))], r * .115, q(MZ))
    c.restore()
def collar31(c, x, y, w, r, t=0.0, lit=1.0, sw=0.0, tag=True):
    ink = mink(lit); rr(c, x - w / 2, y - r * .13, w, r * .26, r * .12); fill_stroke(c, mt('B4632E', lit), r * .09, ink)
    if tag: a = .12 * math.sin(t * 3.1) + sw; c.save(); c.translate(x, y + r * .10); c.rotate(a); c.new_path(); c.arc(0, r * .08, r * .07, 0, 7); c.set_source_rgb(*ink); c.set_line_width(r * .05); c.stroke(); bolt_(c, 0, r * .42, r * .50, mt(SUN, lit), ink); c.restore()
def dogsit31(c, x, y, s, t=0.0, puff=0.0, lit=1.0, wag=0.0, paw=0.0, lean=0.0, tag=True, body=True, **face):
    """He sits and looks at us. x, y: the ground between his front paws; s: his height."""
    ink = mink(lit); q = lambda v: mt(v, lit); r = s * .215; lw = r * .105; b = .010 * s * math.sin(t * 2.3); hx, hy = x + lean * s * .10, y - s * .755 + b
    if body:
        c.save(); c.rectangle(x - 3 * s, y - 3 * s, 6 * s, 3.035 * s); c.clip()
        a = wag * .5 * math.sin(t * 15); c.save(); c.translate(x + s * .24, y - s * .10); c.rotate(.6 + a); fur31(c, s * .13, -s * .06, s * .17, s * .080, 13, puff, 11, q(G3), ink, t, lw, -.3); c.restore()
        fur31(c, x, y - s * .25, s * .295, s * .270, 24, puff, 7, q(G1), ink, t, lw, 0, .10, .46)
        c.restore()
        for k in (-1, 1): oval(c, x + k * s * .235, y - s * .065, s * .115, s * .070); fill_stroke(c, q(G1), lw, ink)
        fur31(c, x + lean * s * .05, y - s * .42, s * .200, s * .200, 17, puff * .8, 9, q(G2), ink, t, lw * .8, 0, .13, .40)
        for k in (-1, 1):
            up = paw if k < 0 else 0
            if up > .02: P_ = [(x + k * s * .10, y - s * .36), (x + k * s * (.20 + .08 * up), y - s * (.24 + .10 * up)), (x + k * s * (.16 + .10 * up), y - s * (.06 + .42 * up))]
            else: P_ = [(x + k * s * .092, y - s * .34), (x + k * s * .098, y - s * .05)]
            line(c, P_, s * .118, ink); line(c, P_, s * .080, q(G1)); X, Y = P_[-1]; oval(c, X, Y + s * .016, s * .072, s * .044); fill_stroke(c, q(MZ), lw * .8, ink); [line(c, [(X + d * s, Y + s * .012), (X + d * s, Y + s * .042)], lw * .5, ink) for d in (-.022, .022)]
    collar31(c, x + lean * s * .08, y - s * .575 + b, s * .30, r, t, lit, tag=tag); doghead31(c, hx, hy, r, t, puff, lit=lit, **face); return hx, hy, r
def dogrun31(c, x, y, s, ph, t=0.0, puff=0.0, lit=1.0, face=1, stretch=1.0, ears=.0, tongue=1.0, eye='o'):
    """He runs. x, y: the ground under his middle; s: nose to rump."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(face, 1); bob = s * .05 * math.sin(ph * 2 + .7); pitch = .10 * math.sin(ph * 2); lw = s * .024; hy = -s * .47 + bob
    def leg(hx, p, far, bend): a = ph + p; fx = hx + s * .24 * stretch * math.cos(a); fy = -s * .02 - s * .15 * max(0, math.sin(a)); k = joint(hx, hy + s * .10, fx, fy, s * .20, s * .22, bend); col = q(G3 if far else G1); line(c, [(hx, hy + s * .10), k, (fx, fy)], s * .115, ink); line(c, [(hx, hy + s * .10), k, (fx, fy)], s * .072, col); oval(c, fx + s * .02, fy + s * .002, s * .058, s * .034); fill_stroke(c, q(MZ if not far else G2), lw * .8, ink)
    leg(s * .22, .5, True, 1); leg(-s * .26, .2 + math.pi * .1, True, -1); c.save(); c.translate(-s * .38, hy - s * .02); c.rotate(-.5 + .25 * math.sin(ph * 2)); fur31(c, -s * .13, 0, s * .17, s * .075, 13, puff, 11, q(G3), ink, t, lw); c.restore()
    c.save(); c.translate(0, hy); c.rotate(pitch); fur31(c, 0, 0, s * .36, s * .175, 26, puff, 7, q(G1), ink, t, lw, 0, .14, .5); [line(c, [(s * a, s * b), (s * (a - .05), s * (b + .035))], s * .016, q(G3), .8) for a, b in ((-.2, -.06), (-.05, .02), (.08, -.05), (-.12, .07), (.02, .09))]; c.restore()
    leg(s * .20, 1.0, False, 1); leg(-s * .24, 1.2 + math.pi * .1, False, -1)
    X, Y = s * .40, hy - s * .17 + bob * .3; r = s * .155; c.save(); c.translate(X, Y); c.rotate(pitch * .8 + .08); fur31(c, 0, 0, r * 1.02, r * .98, 18, puff, 4, q(G1), ink, t, lw, 0, .16, .6); oval(c, r * .95, r * .26, r * .56, r * .36, .08); fill_stroke(c, q(MZ), lw * .85, ink); oval(c, r * 1.42, r * .06, r * .19, r * .15); fillc(c, ink)
    if tongue > .05: path(c, ('M', r * .74, r * .54), ('C', r * .56, r * (.80 + .1 * math.sin(ph * 2)), r * .30, r * .96, r * .16, r * .86), ('C', r * .22, r * .66, r * .44, r * .54, r * .60, r * .46), 'Z'); fill_stroke(c, q('F2788A'), lw * .6, ink)
    line(c, [(r * .62, r * .42), (r * 1.30, r * .44)], lw * .6, ink)
    if eye == 'O': oval(c, r * .30, -r * .18, r * .21, r * .24); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .6); c.stroke(); oval(c, r * .36, -r * .16, r * .09, r * .11); fillc(c, ink)
    else: oval(c, r * .32, -r * .16, r * .12, r * .15); fillc(c, ink); c.new_path(); c.arc(r * .36, -r * .22, r * .04, 0, 7); fillc(c, (1, 1, 1))
    line(c, [(r * .16, -r * .46), (r * .50, -r * .44)], r * .11, q(MZ)); c.save(); c.translate(-r * .34, -r * .46); c.rotate(lerp(-1.9 + .3 * math.sin(ph * 2), -.2, ears)); path(c, ('M', -r * .22, r * .06), ('C', -r * .36, -r * .5, -r * .18, -r * 1.0, 0, -r * 1.02), ('C', r * .24, -r * .92, r * .34, -r * .4, r * .22, r * .06), 'Z'); fill_stroke(c, q(EAR), lw, ink); c.restore(); c.restore()
    c.save(); c.translate(s * .30, hy - s * .02); c.rotate(-.55); rr(c, -s * .030, -s * .12, s * .055, s * .22, s * .025); fill_stroke(c, q('B4632E'), lw * .8, ink); c.restore(); bolt_(c, s * .355, hy + s * .11, s * .062, q(SUN), ink, .4 * math.sin(ph * 2)); c.restore()
def dogback31(c, x, y, r, t=0.0, lit=1.0, tilt=0.0, ears=.3):
    """His head and shoulders from behind."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = r * .105; fur31(c, x, y + r * 2.7, r * 1.25, r * 1.9, 26, 0, 7, q(G1), ink, t, lw, 0, .10); collar31(c, x, y + r * 1.02, r * 1.40, r, t, lit, tag=False); c.save(); c.translate(x, y); c.rotate(tilt); fur31(c, 0, 0, r * 1.02, r * .96, 20, 0, 4, q(G1), ink, t, lw, 0, .15)
    for k in (-1, 1): a = lerp(1.05, -.35, ears) + .05 * math.sin(t * 2.6 + k); c.save(); c.translate(k * r * .66, -r * lerp(.42, .62, ears)); c.rotate(k * a); path(c, ('M', -r * .26, r * .10), ('C', -r * .40, -r * .42, -r * .22, -r * .98, k * r * .06, -r * 1.02), ('C', r * .24, -r * .94, r * .40, -r * .40, r * .26, r * .10), 'Z'); fill_stroke(c, q(EAR), lw, ink); c.restore()
    [line(c, [(r * a, r * b), (r * (a + .05), r * (b + .24))], r * .06, q(G3), .8) for a, b in ((-.4, -.3), (.0, -.45), (.4, -.25), (-.2, .15), (.25, .2))]; c.restore()

# ---------------- weather ----------------
def bolt31(x0, y0, x1, y1, seed=1, n=6, jag=.16):
    """The way of a flash from the cloud to the ground, as points, and its side branches."""
    R = random.Random(seed); P = [(x0, y0), (x1, y1)]; L_ = math.hypot(x1 - x0, y1 - y0)
    for i in range(n): Q = [P[0]]; [Q.extend([((a[0] + b[0]) / 2 + R.uniform(-1, 1) * L_ * jag / 1.9 ** i, (a[1] + b[1]) / 2 + R.uniform(-.4, .4) * L_ * jag / 1.9 ** i), b]) for a, b in zip(P, P[1:])]; P = Q
    B = []
    for _ in range(4): i = R.randrange(len(P) // 6, len(P) * 3 // 4); a = P[i]; d = R.choice((-1, 1)); l = L_ * R.uniform(.10, .24); B.append([a] + [(a[0] + d * l * j / 5 + R.uniform(-1, 1) * l * .10, a[1] + l * .9 * j / 5 + R.uniform(-1, 1) * l * .06) for j in range(1, 6)])
    return P, B
def drawbolt31(c, pb, w=16, a=1.0, col=(1, 1, .96), halo=(.72, .80, 1)):
    if a < .02: return
    P, B = pb
    for ww, cc, al in ((w * 5.5, halo, .20), (w * 2.8, halo, .42), (w, col, 1.0)): line(c, P, ww, cc, al * a); [line(c, b, ww * .42, cc, al * a) for b in B]
def flash31(t, *times):
    """How bright the sky is: every flash hits twice and then flickers out."""
    k = 0
    for q in times:
        u = t - q
        if 0 <= u < .75: k = max(k, 1.0 if u < .05 else .35 if u < .10 else .95 if u < .16 else .8 * math.exp(-(u - .16) * 7.5) * (1 + .25 * math.sin(u * 90)))
    return clamp(k)
_r31 = {}
def sky31(tod, w=1500, h=2300, hz=1100, seed=31):
    """The sky of one time of the day with its clouds: a ceiling with lumps in it at dusk and at night, streaks before dawn, a few white ones in the morning. Cached; blit at -210, -190."""
    if ('sky', tod) in _r31: return _r31['sky', tod]
    P = TOD31[tod]; s, c = surface(w, h); R = random.Random(seed); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz, w, h)
    if tod == 'late': [(c.new_path(), c.arc(R.uniform(0, w), R.uniform(0, hz * .55), R.uniform(1.2, 3.2), 0, 7), c.set_source_rgba(1, 1, 1, R.uniform(.25, .95)), c.fill()) for _ in range(150)]
    if tod in ('dusk', 'night'):      # the ceiling: rows of heavy lumps, the lowest ones lit from below
        c.rectangle(0, 0, w, hz * .50); lgrad(c, 0, 0, 0, hz * .52, ((0, P['cl'][0]), (1, P['cl'][1]))); c.fill()
        for row in range(6):
            y = hz * (.20 + .080 * row); r0 = 150 - 13 * row
            for i in range(int(w / (r0 * 1.05)) + 2): x = i * r0 * 1.05 + R.uniform(-30, 30) - (row % 2) * r0 * .5; r = r0 * R.uniform(.72, 1.1); yy = y + R.uniform(-22, 22); g = cairo.LinearGradient(0, yy - r, 0, yy + r * .72); k = row / 5; g.add_color_stop_rgb(0, *mix(col_(P['cl'][0]), col_(P['cl'][1]), k * .6)); g.add_color_stop_rgb(.62, *mix(col_(P['cl'][0]), col_(P['cl'][1]), .35 + .5 * k)); g.add_color_stop_rgb(1, *mix(col_(P['cl'][1]), col_(P['cl'][2]), .25 + .75 * k)); oval(c, x, yy, r * 1.05, r * .70); c.set_source(g); c.fill()
    elif tod == 'late':
        for i in range(9): x, y, L_ = R.uniform(-100, w), hz * R.uniform(.40, .86), R.uniform(300, 700); [(rr(c, x + 60 * k, y + 17 * k, L_ - 110 * k, 15, 7), fillc(c, P['cl'][2] if y > hz * .6 else P['cl'][1], .55)) for k in range(3)]
    else:
        for i in range(6): x, y, r = R.uniform(0, w), hz * R.uniform(.24, .66), R.uniform(46, 92); [(oval(c, x + r * dx, y - r * dy, r * q, r * q * .72), fillc(c, P['cl'][0], .92)) for dx, dy, q in ((-1.3, 0, .7), (-.5, .35, 1.0), (.5, .25, .95), (1.3, 0, .66), (0, -.05, 1.1))]; c.rectangle(x - r * 2.1, y + r * .42, r * 4.2, r); fillc(c, mix(col_(P['sky'][1]), col_(P['sky'][2]), clamp(y / hz)), 0)
    _r31['sky', tod] = s; return s
def putsky31(c, tod, hz=1100, tod2=None, k=0.0, dx=0.0, glow_=0.0, spot_=(540, 380)):
    c.set_source_surface(sky31(tod), -210 + dx, hz - 1100); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    if tod2 and k > .01: c.set_source_surface(sky31(tod2), -210 + dx, hz - 1100); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint_with_alpha(k)
    if glow_ > .01: soft(c, spot_[0], spot_[1], 760, 420, (.78, .80, 1), .85 * glow_); wash(c, (.80, .84, 1), .30 * glow_)
def rain31(c, t, a=1.0, n=150, seed=5, ang=.22, v=2300, col=(.76, .84, 1), y1=H):
    R = random.Random(seed)
    for i in range(n): z = R.uniform(.45, 1); L_ = 90 * z; y = (R.uniform(0, 2300) + t * v * z) % 2300 - 200; x = R.uniform(-200, W + 500) - (y * ang); (line(c, [(x, y), (x - L_ * ang, y + L_)], 2.2 + 3.4 * z, col, a * .42 * z) if y < y1 else None)
def range31(c, y, amp, seed, col, x0=-300, x1=W + 300, snowy=None, dx=0.0, jag=1.0, dark=None):
    """A row of far mountains."""
    R = random.Random(seed); P = []; x = x0 - 200
    while x < x1 + 200: P.append((x + dx, y - amp * R.uniform(.25, 1) if len(P) % 2 else y - amp * R.uniform(-.05, .35))); x += R.uniform(90, 210) * jag
    poly(c, P + [(x1 + 400, y + 500), (x0 - 400, y + 500)]); fillc(c, col)
    if snowy:
        for a, b, d in zip(P, P[1:], P[2:]):
            if b[1] < a[1] and b[1] < d[1]: k = .30; poly(c, [(lerp(b[0], a[0], k), lerp(b[1], a[1], k)), b, (lerp(b[0], d[0], k), lerp(b[1], d[1], k)), (lerp(b[0], d[0], k * .45), lerp(b[1], d[1], k * 1.15) + 8), (b[0], lerp(b[1], max(a[1], d[1]), k * .75)), (lerp(b[0], a[0], k * .55), lerp(b[1], a[1], k * 1.2) + 6)]); fillc(c, snowy, .92)

# ---------------- the top of the ridge ----------------
def rock31(c, pts, P, lw=11, seed=1):
    """A boulder: outline, a light face on top, cracks."""
    ink = mink(P['lit']); poly(c, pts); c.set_line_join(cairo.LINE_JOIN_ROUND); ys = [p[1] for p in pts]; xs = [p[0] for p in pts]; lgrad(c, 0, min(ys), 0, max(ys), ((0, P['rock'][0]), (.45, P['rock'][1]), (1, P['rock'][2]))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); R = random.Random(seed); w, h = max(xs) - min(xs), max(ys) - min(ys)
    for i in range(4): x, y = min(xs) + w * R.uniform(.2, .8), min(ys) + h * R.uniform(.35, .8); line(c, [(x, y), (x + w * R.uniform(-.08, .08), y + h * .10), (x + w * R.uniform(-.12, .12), y + h * .20)], lw * .5, ink, .5)
def summit31(c, t, tod='dusk', P=None, y=1236, flag=1.0, hz=1100, burnt=0.0, far=True):
    """The highest rock of the ridge with a small flag on a stick. y: where one sits."""
    P = P or TOD31[tod]; ink = mink(P['lit'])
    if far: range31(c, hz + 10, 150, 5, P['far'][0], snowy=None); range31(c, hz + 60, 120, 8, P['far'][1]); range31(c, hz + 130, 100, 12, P['far'][2])
    poly(c, [(-300, y + 210), (-60, y + 150), (120, y + 96), (260, y + 60), (820, y + 56), (980, y + 104), (1200, y + 190), (1400, y + 260), (1400, H + 400), (-300, H + 400)]); lgrad(c, 0, y, 0, H, ((0, P['grass'][0]), (.4, P['grass'][1]), (1, P['grass'][2]))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(12); c.stroke(); R = random.Random(4)
    for i in range(70): v = R.random(); x, yy = R.uniform(-100, W + 100), y + 130 + 620 * v; k = 14 + 26 * v; line(c, [(x - k * .3, yy - k), (x, yy), (x + k * .3, yy - k * .9)], 4 + 3 * v, col_(P['grass'][0]) if i % 3 else ink, .55)
    if flag > .5:
        line(c, [(946, y + 110), (946, y - 330)], 20, ink); line(c, [(946, y + 110), (946, y - 330)], 9, mt('B98A5E', P['lit']) if burnt < .5 else ink)
        if burnt < .5: path(c, ('M', 946, y - 322), ('C', 966, y - 318, 976, y - 300, 974, y - 270), ('C', 980, y - 220, 968, y - 180, 976, y - 138), ('C', 966, y - 128, 956, y - 128, 946, y - 136), 'Z'); fill_stroke(c, mt('E4574B', P['lit']), 10, ink); line(c, [(960, y - 300), (962, y - 150)], 5, ink, .4)      # it hangs straight down: no wind
    rock31(c, [(170, y + 120), (190, y + 40), (250, y + 6), (430, y - 4), (640, y + 2), (820, y + 8), (880, y + 46), (900, y + 124), (700, y + 170), (400, y + 176)], P, 13, 3); rock31(c, [(20, y + 190), (50, y + 116), (150, y + 96), (232, y + 140), (240, y + 210), (130, y + 240)], P, 11, 5); rock31(c, [(850, y + 200), (880, y + 130), (980, y + 112), (1070, y + 150), (1100, y + 230), (960, y + 262)], P, 11, 6)
def spark31(c, x, y, s, t, seed=1, a=1.0, col=(.80, .90, 1)):
    """A small blue crackle on the tip of something."""
    R = random.Random(int(t * 24) * 7 + seed)
    if a < .05: return
    glow(c, x, y, s * 1.5, rgb('8FB8FF'), .55 * a)
    for i in range(4): an = -math.pi / 2 + R.uniform(-1.3, 1.3); P_ = [(x, y)]; [P_.append((P_[-1][0] + s * .30 * math.cos(an + R.uniform(-.9, .9)), P_[-1][1] + s * .30 * math.sin(an + R.uniform(-.9, .9)))) for _ in range(3)]; line(c, P_, s * .09, col, a)
def upribbon31(c, x, y, L_, t, w=26, lit=1.0, k=1.0, n=14):
    """An end of the red ribbon that stands straight up. k: 0 it hangs."""
    T_ = [(x + 5 * math.sin(i * .8 + t * 34) * k + (1 - k) * 8 * i / n, y - L_ * (i / n) * (2 * k - 1) if k > .5 else y + L_ * (i / n) * (1 - 2 * k)) for i in range(n + 1)]; line(c, T_, w + 14, mink(lit)); line(c, T_, w, mt(RIB, lit))

# ---------------- down the hill ----------------
SL = .20      # how steep it is
def hill31(c, t, P, v=900.0, y=1190, x0=0.0, tufts=1.0):
    """A hillside that falls to the right and runs past to the left. y: the ground in the middle of the picture."""
    ink = mink(P['lit']); c.save(); c.translate(540, y); c.rotate(math.atan(SL)); c.rectangle(-1100, 0, 2300, 1500); lgrad(c, 0, 0, 0, 900, ((0, P['grass'][0]), (.25, P['grass'][1]), (1, P['grass'][2]))); c.fill(); line(c, [(-1100, 0), (1200, 0)], 13, ink); s = (t * v + x0)
    for i in range(12): X = (i * 211 - s * .98) % 2532 - 1250; R = random.Random(i); k = R.uniform(34, 92); poly(c, [(X - k, 10), (X - k * .7, -k * .55), (X - k * .1, -k * .8), (X + k * .6, -k * .5), (X + k, 10)]); fill_stroke(c, mix(col_(P['rock'][1]), col_(P['rock'][0]), R.random()), 10, ink) if i % 3 else None
    for i in range(46): R = random.Random(100 + i); X = (i * 57 - s * 1.0) % 2622 - 1300; yy = R.uniform(24, 760); k = 16 + yy * .05; line(c, [(X - k * .3, yy - k), (X, yy), (X + k * .3, yy - k * .9)], 5 + yy * .006, col_(P['grass'][0]), .65)
    c.restore()
def onhill(x, y=1190): return y + SL * (x - 540)
def lonetree31(c, x, y, s, lit=.8, t=0.0, wind=.2):
    """One tall tree, and no other one far and wide."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(.03 * math.sin(t * 2.4) * wind); line(c, [(0, 20), (0, -s * .30)], s * .085, ink); line(c, [(0, 20), (0, -s * .30)], s * .050, mt('8A5A3C', lit)); G_ = mt('3E7A62', lit)
    for i in range(5): w, yy, h = s * (.30 - .046 * i), -s * (.16 + .155 * i), s * .27; path(c, ('M', 0, yy - h), ('C', w * .35, yy - h * .55, w * .75, yy - h * .2, w, yy), ('C', w * .6, yy + s * .035, w * .45, yy - s * .01, w * .30, yy + s * .03), ('C', 0, yy + s * .045, -w * .10, yy - s * .01, -w * .34, yy + s * .03), ('C', -w * .5, yy - s * .01, -w * .7, yy + s * .035, -w, yy), ('C', -w * .75, yy - h * .2, -w * .35, yy - h * .55, 0, yy - h), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(G_, (1, 1, 1), .04 * i), s * .020, ink)
    c.restore()
def overhang31(c, x, y, s, P):
    """A rock with a roof, dry underneath, and no place to be."""
    ink = mink(P['lit']); poly(c, [(x - s * .1, y + s * .10), (x + s * .02, y - s * .50), (x + s * .62, y - s * .56), (x + s * .62, y + s * .30)]); fillc(c, mix(col_(P['rock'][2]), INK, .55)); rock31(c, [(x - s * .52, y - s * .52), (x - s * .40, y - s * .72), (x - s * .05, y - s * .86), (x + s * .42, y - s * .90), (x + s * .90, y - s * .72), (x + s * .95, y + s * .40), (x + s * .46, y + s * .30), (x + s * .40, y - s * .10), (x + s * .28, y - s * .38), (x - s * .10, y - s * .42), (x - s * .40, y - s * .40)], P, 14, 9)

# ---------------- the car ----------------
YC = 'F4C22E'
def cab31(c, t, him=None, dog=None, lit=.66, flash=0.0, enter=1.0, timer=None, rain=1.0, sky='night', sky2=None, sk=0.0, dome=.0, hood=True, shake_=0.0, glow_=0.0):
    """The yellow car from the front, with the two in it: he sits on the right of the picture, the dog on the left. him(c, x, y, r) and dog(c, x, y, s) draw them. timer: seconds left on the phone that stands between them. enter: 0 they are not in it yet, 1 they are."""
    L_ = clamp(lit + .30 * flash); ink = mink(L_); q = lambda v: mt(v, L_); jx = shake_ * 12 * math.sin(t * 53); c.save(); c.translate(jx, shake_ * 8 * math.sin(t * 47 + 1)); putsky31(c, sky, 760, sky2, sk, 0, flash * .9, (540, 260))
    if sky in ('night', 'dusk'): range31(c, 800, 130, 21, mix(col_(TOD31['night']['far'][1]), (.7, .75, 1), .25 * flash))
    c.rectangle(-300, 790, W + 600, H); fillc(c, mt('2A3550', L_)); (rain31(c, t, rain * .8, 90, 6) if rain > .02 else None)
    roof = lambda: path(c, ('M', 14, 1262), ('C', 40, 960, 90, 600, 176, 432), ('C', 214, 360, 330, 336, 540, 334), ('C', 750, 336, 866, 360, 904, 432), ('C', 990, 600, 1040, 960, 1066, 1262), 'Z'); roof(); fill_stroke(c, q(YC), 20, ink); glass = lambda: path(c, ('M', 74, 1240), ('C', 104, 960, 146, 640, 222, 470), ('C', 250, 420, 360, 400, 540, 398), ('C', 720, 400, 830, 420, 858, 470), ('C', 934, 640, 976, 960, 1006, 1240), 'Z')
    glass(); c.save(); c.clip(); c.set_source_rgb(*mix(rgb('0C1028'), rgb('5A4A5E'), .22 * L_ + .5 * dome)); c.paint(); rrect_(c, 318, 494, 444, 178, 44, mix(q('1C2A52'), (.86, .90, 1), .75 * flash), 14, ink)
    if rain > .02: c.save(); rr(c, 318, 494, 444, 178, 44); c.clip(); rain31(c, t + 3, .8, 60, 8); c.restore()
    for sx in (306, 774): rrect_(c, sx - 178, 660, 356, 760, 96, q('4A4470'), 16, ink); rrect_(c, sx - 92, 566, 184, 140, 56, q('544C80'), 15, ink); line(c, [(sx - 42, 690), (sx - 42, 720)], 14, ink); line(c, [(sx + 42, 690), (sx + 42, 720)], 14, ink)
    if glow_ > .01: glow(c, 540, 1080, 620, rgb('8FD0FF'), .32 * glow_)
    if dog: dog(c, 306 - 700 * (1 - enter), 1316, 630)
    if him: him(c, 776 + 700 * (1 - enter), 846, 140)
    for k in range(9): c.new_path(); c.arc(820, 1330, 232, math.pi * 1.06, math.pi * 1.94) if k == 0 else None
    c.set_source_rgb(*ink); c.set_line_width(58); c.new_path(); c.arc(790, 1352, 232, math.pi * 1.08, math.pi * 1.92); c.stroke(); c.set_source_rgb(*q('3A3F70')); c.set_line_width(30); c.new_path(); c.arc(790, 1352, 232, math.pi * 1.08, math.pi * 1.92); c.stroke()
    path(c, ('M', -20, 1300), ('C', 120, 1178, 330, 1152, 540, 1150), ('C', 750, 1152, 960, 1178, 1100, 1300), ('L', 1100, 1500), ('L', -20, 1500), 'Z'); fill_stroke(c, q('2B2F5C'), 16, ink)
    if timer is not None: phone31(c, 540, 1092, 276, timer, flash)
    poly(c, [(240, 400), (390, 400), (180, 1240), (20, 1240)]); fillc(c, (1, 1, 1), .055 + .10 * flash); poly(c, [(430, 400), (470, 400), (268, 1240), (226, 1240)]); fillc(c, (1, 1, 1), .05)
    if rain > .02: R = random.Random(9); [(oval(c, R.uniform(80, 1000), 420 + (R.uniform(0, 800) + t * R.uniform(20, 160)) % 800, R.uniform(4, 9), R.uniform(6, 14)), c.set_source_rgba(.85, .92, 1, .40), c.fill()) for _ in range(46)]
    c.restore(); glass(); c.set_source_rgb(*ink); c.set_line_width(18); c.stroke()
    if hood: hood31(c, L_)
    c.restore()
def hood31(c, L_):
    ink = mink(L_); q = lambda v: mt(v, L_); path(c, ('M', -60, 1330), ('C', 180, 1244, 360, 1232, 540, 1232), ('C', 720, 1232, 900, 1244, 1140, 1330), ('L', 1160, 1720), ('L', -80, 1720), 'Z'); fill_stroke(c, q(YC), 20, ink); path(c, ('M', 210, 1290), ('C', 250, 1400, 262, 1560, 262, 1700)); c.set_source_rgba(*ink, .30); c.set_line_width(11); c.stroke(); path(c, ('M', 870, 1290), ('C', 830, 1400, 818, 1560, 818, 1700)); c.stroke()
    for k in (-1, 1): line(c, [(540 + k * 50, 1246), (540 + k * 330, 1200)], 20, ink); line(c, [(540 + k * 60, 1238), (540 + k * 330, 1190)], 8, q('8A90A8'))
    rrect_(c, -100, 1700, 1280, 420, 60, q('D9A520'), 20, ink)
    for k in (-1, 1): c.new_path(); c.arc(540 + k * 380, 1790, 92, 0, 7); fill_stroke(c, q('F6EFD0'), 20, ink)
    rrect_(c, 352, 1750, 376, 140, 24, q('2B2F5C'), 16, ink)
def mmss(s): s = int(math.ceil(max(0, s) - 1e-6)); return f'{s // 60}:{s % 60:02d}'
def tcol(s): return mix(rgb('49D27C'), mix(SUN, rgb('FF6438'), clamp((s - 900) / 900)), clamp(s / 900))
def phone31(c, x, y, w, secs, flash=0.0, rot=0.0):
    """The phone, lying on its side, with the time that is left."""
    c.save(); c.translate(x, y); c.rotate(rot); h = w * .52; rr(c, -w / 2, -h / 2, w, h, w * .09); fill_stroke(c, rgb('2B2F5C'), w * .045); rr(c, -w * .44, -h * .40, w * .88, h * .80, w * .05); fillc(c, mix(rgb('0B0E26'), (1, 1, 1), .3 * flash)); text(c, mmss(secs), 0, h * .24, w * .335, tcol(secs)); c.restore()
def dial31(c, t, secs, x=540, y=700, R_=330, a=1.0, sub=None, shake_=0.0):
    """The time that is left, as large as it goes: a ring that empties and the digits in it."""
    x += shake_ * 14 * math.sin(t * 60); k = clamp(secs / 1800); col = tcol(secs); c.new_path(); c.arc(x, y, R_ + 56, 0, 7); fill_stroke(c, rgb('171B3E'), 20); c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path(); c.arc(x, y, R_, 0, 7); c.set_source_rgba(1, 1, 1, .12); c.set_line_width(46); c.stroke()
    if k > .002: c.new_path(); c.arc_negative(x, y, R_, -math.pi / 2, -math.pi / 2 - 2 * math.pi * min(k, .9999)); c.set_source_rgb(*col); c.set_line_width(46); c.stroke(); an = -math.pi / 2 - 2 * math.pi * min(k, .9999); c.new_path(); c.arc(x + R_ * math.cos(an), y + R_ * math.sin(an), 30, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()
    for i in range(30): an = -math.pi / 2 - 2 * math.pi * i / 30; line(c, [(x + (R_ - 52) * math.cos(an), y + (R_ - 52) * math.sin(an)), (x + (R_ - (80 if i % 5 == 0 else 66)) * math.cos(an), y + (R_ - (80 if i % 5 == 0 else 66)) * math.sin(an))], 7, (1, 1, 1), .35 if i / 30 < k else .10)
    text(c, mmss(secs), x, y + R_ * .19, R_ * .60, PAPER, stroke=R_ * .035); bolt_(c, x, y - R_ * .46, R_ * .19, SUN); (text(c, sub, x, y + R_ * .48, R_ * .15, col) if sub else None)

# ---------------- the mountain ----------------
MTN = [(-420, 90), (-160, -60), (60, -190), (190, -300), (320, -392), (420, -520), (500, -600), (560, -616), (612, -590), (676, -470), (760, -400), (842, -286), (960, -238), (1110, -130), (1500, 90)]
TRK = (884, -258)      # where the truck stands
def mount31(c, t, P, hz=1010, light=0.0, truck=0.0, flash=0.0, road=0.0, sunny=0.0, near=True, who=None):
    """The mountain with the ridge they came from. light: somebody up there has a lamp; truck: how well one sees what it stands in."""
    A = [(x, hz + y) for x, y in MTN]; ink = mink(P['lit']); base, dk, lt = mix(col_(P['far'][1]), (.72, .78, 1), .42 * flash), mix(col_(P['far'][2]), (.4, .46, .8), .30 * flash), mix(col_(P['far'][0]), (.86, .90, 1), .55 * flash); poly(c, A + [(1500, hz + 300), (-420, hz + 300)]); fillc(c, base); S = lambda *p: [(x, hz + y) for x, y in p]
    poly(c, S((560, -616), (612, -590), (676, -470), (760, -400), (842, -286), (960, -238), (1110, -130), (1500, 90), (1100, 90), (900, -60), (760, -150), (690, -260), (600, -420))); fillc(c, dk); poly(c, S((560, -616), (500, -600), (420, -520), (320, -392), (250, -330), (330, -300), (420, -360), (470, -300), (540, -420))); fillc(c, lt, .8); poly(c, S((60, -190), (190, -300), (240, -250), (190, -150), (90, -90), (-40, -60))); fillc(c, lt, .55)
    if sunny > .02: poly(c, S((560, -616), (500, -600), (420, -520), (380, -470), (430, -462), (470, -500), (520, -470), (556, -520), (590, -500), (612, -560), (612, -590))); fillc(c, (1, .98, .90), .95 * sunny)      # a last patch of snow
    line(c, A, 8, ink, .85); tx, ty = TRK[0], hz + TRK[1]
    if road > .02: Q = [(tx - 60, ty + 10), (tx + 40, ty + 26), (tx + 130, ty + 84), (tx + 20, ty + 124), (tx - 130, ty + 150), (tx - 40, ty + 196), (tx + 110, ty + 230), (tx - 60, ty + 290), (tx - 250, ty + 350)]; line(c, Q, 26, ink, .35 * road); line(c, Q, 17, mix(rgb('E8D2AE'), col_(P['far'][1]), .15), road)
    if truck > .02: c.save(); c.push_group(); side26(c, tx, ty + 6, 120, 'pickup', '3E8F9E', lit=max(.35, P['lit'] * (.6 + .4 * flash)), inside=light, who=who, t=t); c.pop_group_to_source(); c.paint_with_alpha(clamp(truck)); c.restore()
    if light > .02: far_light(c, tx + 14, ty - 44, .62, t, light)
def out31(c, t, tod='night', tod2=None, k=0.0, light=0.0, truck=0.0, flash=0.0, rain=1.0, him=None, dog=None, timer=None, wipe=0.0, dx=0.0, sunny=0.0, lit=None):
    """What the two see: the windshield from inside, and the mountain behind it. He sits on the left, the dog on the right."""
    P = pal31(tod, tod2 or tod, k); L_ = clamp((lit if lit is not None else P['lit']) + .25 * flash); ink = mink(L_); putsky31(c, tod, 1010, tod2, k, dx, flash, (420, 300)); mount31(c, t, P, 1010, light, truck, flash, sunny, sunny); c.rectangle(-300, 1090, W + 600, H); fillc(c, mix(col_(P['grass'][1]), (.7, .76, 1), .25 * flash)); c.new_path(); c.move_to(-300, 1100); [c.line_to(x, 1084 + 14 * math.sin(x / 90)) for x in range(-300, W + 301, 30)]; c.line_to(W + 300, 1200); c.line_to(-300, 1200); c.close_path(); fillc(c, mix(col_(P['grass'][0]), (.7, .76, 1), .25 * flash))
    if rain > .02: rain31(c, t, rain * .75, 110, 12, y1=1180); R = random.Random(9); [(oval(c, R.uniform(20, 1060), 300 + (R.uniform(0, 860) + t * R.uniform(20, 170)) % 860, R.uniform(4, 10), R.uniform(6, 16)), c.set_source_rgba(.85, .92, 1, .46 * rain), c.fill()) for _ in range(60)]
    q = lambda v: mt(v, L_); path(c, ('M', -40, -40), ('L', 150, -40), ('C', 90, 300, 30, 760, 4, 1160), ('L', -40, 1200), 'Z'); fill_stroke(c, q('3E3A66'), 16, ink); path(c, ('M', 1120, -40), ('L', 930, -40), ('C', 990, 300, 1050, 760, 1076, 1160), ('L', 1120, 1200), 'Z'); fill_stroke(c, q('3E3A66'), 16, ink); c.rectangle(-40, -40, 1160, 84); fillc(c, q('3E3A66')); line(c, [(150, 44), (930, 44)], 16, ink)
    path(c, ('M', -60, 1240), ('C', 180, 1130, 360, 1116, 540, 1114), ('C', 720, 1116, 900, 1130, 1140, 1240), ('L', 1140, H + 60), ('L', -60, H + 60), 'Z'); fill_stroke(c, q('2B2F5C'), 18, ink); (phone31(c, 540, 1146, 250, timer, flash) if timer is not None else None); c.new_path(); c.arc(286, 1452, 250, math.pi * 1.05, math.pi * 1.95); c.set_source_rgb(*ink); c.set_line_width(62); c.stroke(); c.new_path(); c.arc(286, 1452, 250, math.pi * 1.05, math.pi * 1.95); c.set_source_rgb(*q('3A3F70')); c.set_line_width(34); c.stroke()
    if him: him(c, 290, 1010, 132, L_)
    if dog: dog(c, 806, 1016, 130, L_)

# ---------------- the morning ----------------
def meadow31(c, t, hz=900, truck=1.0, sun=(170, 0), near=1.0, road=1.0, flowers=1.0, who=None, k=1.0):
    """The same mountain in the sun, with the road down from the truck, and a meadow full of flowers."""
    P = TOD31['dawn']; ink = mink(1); putsky31(c, 'dawn', hz + 60); sx, sy = sun[0], hz - 330 + sun[1]; rays(c, sx, sy, t, .12 * k, 16, SUN_L, 1700); sun_(c, sx, sy, 58, t, k); mount31(c, t, P, hz, 0, truck, 0, road, 1.0, who=who); c.new_path(); c.move_to(-300, hz + 44); [c.line_to(x, hz + 40 + 16 * math.sin(x / 130)) for x in range(-300, W + 301, 30)]; c.line_to(W + 300, H + 300); c.line_to(-300, H + 300); c.close_path(); lgrad(c, 0, hz, 0, H, ((0, P['grass'][0]), (.35, P['grass'][1]), (1, P['grass'][2]))); c.fill(); R = random.Random(7)
    for i in range(90): v = R.random() ** 1.3; x, y = R.uniform(-120, W + 120), hz + 80 + (H - hz) * v; q = 12 + 34 * v; sw = 3 * math.sin(t * 2 + x * .01); line(c, [(x - q * .3 + sw, y - q), (x, y), (x + q * .3 + sw, y - q * .9)], 3 + 4 * v, mix(rgb('E8F08A'), col_(P['grass'][1]), .4), .8)
    for i in range(int(60 * flowers)): v = R.random() ** 1.2; x, y = R.uniform(-60, W + 60), hz + 110 + (H - hz - 60) * v; q = 5 + 13 * v; sw = 3 * math.sin(t * 2 + x * .01); col = rgb(('FFF6E9', '9A78E0', 'FFC23D', 'F2578A')[i % 4]); line(c, [(x, y), (x + sw, y - q * 2.6)], 2 + 3 * v, rgb('4E8458')); [(c.new_path(), c.arc(x + sw + q * .7 * math.cos(b), y - q * 2.6 + q * .7 * math.sin(b), q * .52, 0, 7), fillc(c, col)) for b in (0, 1.26, 2.51, 3.77, 5.03)]; c.new_path(); c.arc(x + sw, y - q * 2.6, q * .42, 0, 7); fillc(c, SUN if i % 4 != 2 else rgb('B4632E'))
def waltface31(c, x, y, r, t=0.0, look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, lit=1.0, happy=1.0):
    """Walt: a wide straw hat, a white moustache, and he has not slept either."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = r * .115; c.save(); c.translate(x, y); c.rotate(tilt); c.set_line_join(cairo.LINE_JOIN_ROUND); [(c.new_path(), c.arc(k * r * .99, r * .08, r * .20, 0, 7), fill_stroke(c, q('E9A884'), r * .10, ink)) for k in (-1, 1)]; [(path(c, ('M', k * r * .92, -r * .36), ('C', k * r * 1.16, -r * .10, k * r * 1.12, r * .30, k * r * .92, r * .40), ('L', k * r * .84, -r * .2), 'Z'), fill_stroke(c, q('F4F1EA'), r * .08, ink)) for k in (-1, 1)]
    c.new_path(); c.arc(0, 0, r, 0, 7); fill_stroke(c, q('F0B994'), lw, ink); [(c.new_path(), c.arc(k * r * .52 + look[0] * r * .06, r * .30, r * .22, 0, 7), fillc(c, q('F0808A'), .35)) for k in (-1, 1)]
    if talk > .06: oval(c, look[0] * r * .1, r * .66, r * .17, r * (.05 + .15 * talk)); fill_stroke(c, q('6A1F28'), r * .06, ink)
    elif happy > .5: c.new_path(); c.arc(look[0] * r * .1, r * .48, r * .28, math.pi * .2, math.pi * .8); c.set_source_rgb(*ink); c.set_line_width(r * .075); c.stroke()
    ox, oy = look[0] * r * .10, look[1] * r * .05; path(c, ('M', ox, r * .34 + oy), ('C', ox - r * .26, r * .24 + oy, ox - r * .66, r * .34 + oy, ox - r * .78, r * .66 + oy), ('C', ox - r * .48, r * .62 + oy, ox - r * .16, r * .62 + oy, ox, r * .50 + oy), ('C', ox + r * .16, r * .62 + oy, ox + r * .48, r * .62 + oy, ox + r * .78, r * .66 + oy), ('C', ox + r * .66, r * .34 + oy, ox + r * .26, r * .24 + oy, ox, r * .34 + oy), 'Z'); fill_stroke(c, q('F8F6F0'), r * .085, ink); oval(c, look[0] * r * .16, r * .24 + oy, r * .19, r * .17); fill_stroke(c, q('E58F72'), r * .08, ink)
    if blink > .5: [(c.new_path(), c.arc((k * .36 + look[0] * .13) * r, r * .02, r * .13, math.pi * 1.1, math.pi * 1.9), c.set_source_rgb(*ink), c.set_line_width(r * .08), c.stroke()) for k in (-1, 1)]
    else: eyes30(c, r, look, 0, 0, .36, -.02, ink)
    [line(c, [(k * r * .20 + ox, -r * .30), (k * r * .54 + ox, -r * .27)], r * .12, q('F8F6F0')) for k in (-1, 1)]; [line(c, [(k * r * .60, r * .02 + j * r * .11), (k * r * .74, -r * .03 + j * r * .14)], r * .035, ink, .4) for k in (-1, 1) for j in (0, 1)]
    path(c, ('M', -r * .84, -r * .52), ('C', -r * .92, -r * 1.36, -r * .52, -r * 1.62, 0, -r * 1.44), ('C', r * .52, -r * 1.62, r * .92, -r * 1.36, r * .84, -r * .52), 'Z'); fill_stroke(c, q('E2C07A'), lw, ink); line(c, [(-r * .82, -r * .70), (r * .82, -r * .70)], r * .20, q('8A5A3C')); path(c, ('M', -r * 1.72, -r * .50), ('C', -r * 1.0, -r * .84, r * 1.0, -r * .84, r * 1.72, -r * .50), ('C', r * 1.1, -r * .26, -r * 1.1, -r * .26, -r * 1.72, -r * .50), 'Z'); fill_stroke(c, q('EACB88'), lw, ink); c.restore()
def walt31(c, x, y, r, t=0.0, hands=None, bends=(1, -1), lit=1.0, front=(True, True), **f):
    ink = mink(lit); q = lambda v: mt(v, lit); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in (hands or (None, None))]; torso30(c, x, y, r, 'C8463E', lit, 'E8DCC8')
    c.save(); path(c, ('M', x - r * 1.30, y + r * 9), ('C', x - r * 1.34, y + r * 1.9, x - r * 1.10, y + r * 1.12, x, y + r * .98), ('C', x + r * 1.10, y + r * 1.12, x + r * 1.34, y + r * 1.9, x + r * 1.30, y + r * 9), 'Z'); c.clip(); [line(c, [(x - r * 1.4, y + r * (1.6 + .62 * i)), (x + r * 1.4, y + r * (1.6 + .62 * i))], r * .11, ink, .28) for i in range(12)]; [line(c, [(x + r * (-1.05 + .52 * i), y + r), (x + r * (-1.05 + .52 * i), y + r * 9)], r * .11, ink, .28) for i in range(5)]; [line(c, [(x + k * r * .52, y + r * 1.1), (x + k * r * .60, y + r * 9)], r * .22, q('5A6488')) for k in (-1, 1)]; c.restore()
    rr(c, x - r * .58, y + r * .82, r * 1.16, r * .36, r * .18); fill_stroke(c, q('E8DCC8'), r * .09, ink); waltface31(c, x, y, r, t, lit=lit, **f)
    for i in (0, 1):
        if H_[i]: sleeve(c, (x + (-1, 1)[i] * r * .96, y + r * 1.75), H_[i], r, bends[i], q('C8463E'), q('F0B994'))
def waltfar31(c, x, y, s, t=0.0, hands=None, feet=None, lean=0.0, facing=1, crouch=0.0):
    """Walt, whole and far away."""
    r = folk26(c, x, y, s, seed=8, shirt='C8463E', pants='5A6488', lean=lean, facing=facing, feet=feet, hands=hands, hat=lambda c, X, Y, R_, l: None); X, Y = r['head']; waltface31(c, X, Y, r['r'] * 1.12, t, look=(.5 * facing, 0)); return r
def legs31(c, x, y, r, pants='3A3F70', boot=None, t=0.0, sw=1.0, ribbon=False):
    """Two legs that hang down, from the edge at x, y."""
    for k in (-1, 1): a = .10 * math.sin(t * 1.9 + k) * sw; A_, B_ = (x + k * r * .46, y - r * .10), (x + k * r * .50 + r * a, y + r * 1.75); line(c, [A_, B_], r * .62, INK); line(c, [A_, B_], r * .40, col_(pants)); rr(c, B_[0] - r * .34, B_[1] - r * .16, r * .68, r * .52, r * .20); fill_stroke(c, col_(boot or 'C88462'), r * .10); line(c, [(B_[0] - r * .30, B_[1] + r * .30), (B_[0] + r * .30, B_[1] + r * .30)], r * .12, rgb('6A5A5E')); (bow(c, B_[0], B_[1] + r * .02, r * .40, t, .2) if ribbon and k > 0 else line(c, [(B_[0] - r * .14, B_[1]), (B_[0] + r * .14, B_[1] + r * .06)], r * .06, SUN) if ribbon else None)
def trunk31(c, x, y, s, t=0.0):
    """The back of the yellow car with its door up, a place for three. x, y: the ground under its middle; s: its width. Whoever sits, sits at y - .40 s."""
    ink = INK; q = lambda v: col_(v); c.save(); c.translate(x, y); oval(c, 0, 0, s * .60, s * .045); fillc(c, (0, 0, .05), .25)
    for k in (-1, 1): rrect_(c, k * s * .38 - s * .085, -s * .14, s * .17, s * .16, s * .05, q('2A2F42'), s * .016)
    path(c, ('M', -s * .50, -s * .10), ('C', -s * .53, -s * .40, -s * .50, -s * .62, -s * .42, -s * .84), ('C', -s * .38, -s * .92, s * .38, -s * .92, s * .42, -s * .84), ('C', s * .50, -s * .62, s * .53, -s * .40, s * .50, -s * .10), 'Z'); fill_stroke(c, q(YC), s * .018); rrect_(c, -s * .40, -s * .85, s * .80, s * .50, s * .06, q('3A3458'), s * .018)
    path(c, ('M', -s * .42, -s * .84), ('C', -s * .44, -s * 1.02, -s * .40, -s * 1.16, -s * .34, -s * 1.20), ('L', s * .34, -s * 1.20), ('C', s * .40, -s * 1.16, s * .44, -s * 1.02, s * .42, -s * .84), 'Z'); fill_stroke(c, q('D9A520'), s * .018); rrect_(c, -s * .30, -s * 1.14, s * .60, s * .19, s * .04, q('9CC8E8'), s * .014); rrect_(c, -s * .54, -s * .22, s * 1.08, s * .12, s * .05, q('5A6080'), s * .018); rrect_(c, -s * .11, -s * .335, s * .22, s * .09, s * .012, q(PAPER), s * .012)
    for k in (-1, 1): rrect_(c, k * s * .455 - s * .035, -s * .52, s * .07, s * .19, s * .025, q('E0453E'), s * .014)
    c.restore()
