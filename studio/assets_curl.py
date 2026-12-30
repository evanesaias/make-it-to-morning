"""Set pieces for Night 51 (black ice on a bridge at one in the morning, and somebody sweeps in front of his car). An old truss bridge that a camera can stand on (`Street49` from assets_walk.py, `bridge51`): its deck is ice and shows everything a second time, upside down, and what lies under the ice (`rings51`) is there from the first picture on, only too dark to see. The same bridge from straight above (`deck51`), from the side (`sideb51`), from far away (`wide51`) and cut open (`cut51`). Cars in two colours, red and yellow, from behind, in front, from the side and from above (`tail51`, `front51`, `side51`, `top51`), all with a handle on the roof (`handle51`). Four old people of a curling club: `old51` (a face), `sweep51` (somebody who sweeps for his life), `skip51` (the lady who shouts). A corn broom (`broom51`), pedals (`pedal51`), a wheel on ice (`tire51`), the paper with the list (`list51`), a scoreboard (`score51`)."""
import rig
from assets_walk import *
from assets_shell import lamp46, CARY
from assets_poles import side26, face26, SKIN, HAIR, BODY26
from assets_tide import foot29
from assets_bat import barefeet48, armdark48
from assets_ridge import cab31

YEL, REDC = 'F4C22E', 'E2403A'
CAR51 = {'y': YEL, 'r': REDC}
TOD51 = {
 'night': dict(sky=(('050920', 0), ('0B1440', .45), ('1F3180', .82), ('4A66C0', 1)), hill=('2B4090', '1A2866'), wood='131F54', valley=('18266A', '060A26'), glint='6E8CF0', steel='40589E', steeld='1C2B66', steell='A9BCFA', bank=('8094E0', '2C3C8C'), road=('2B3562', '161C40'), ice=('8FA6F0', '3246A4', '131C58'), paint='D9C36A', star=1, lit=.74, refl=.42),
 'sun': dict(sky=(('5E7CD4', 0), ('BE98CA', .45), ('FFB98C', .82), ('FFE6AA', 1)), hill=('C48CB2', '9A72A4'), wood='6E4E86', valley=('8C70A0', '43366A'), glint='FFE0A8', steel='B9607A', steeld='7E405F', steell='FFE6CE', bank=('FFF0EA', 'C8A8CC'), road=('94799A', '5E4C70'), ice=('FFF3E4', 'E2EAFF', 'BFD0F8'), paint='FFE08A', star=0, lit=.98, refl=.30),
}
D51, TR51, TH51, PN51, NP51, TEE51 = 5.0, 5.7, 6.4, 6.0, 14, 62.0      # half the deck, where the trusses stand, how high, one panel, how many, where the middle of the rings is (meters)
LEN51 = PN51 * NP51
WARM51 = rgb('FFD28A')
RINGS51 = ((4.75, '2E6BD8'), (3.25, 'F6FAFF'), (1.70, 'E2364A'), (.55, 'F6FAFF'))
# ---------------- the bridge ----------------
def _back51(tod):
    T = TOD51[tod]
    def d(g):
        G = cairo.LinearGradient(0, 0, 0, 1200); [G.add_color_stop_rgb(p, *rgb(q)) for q, p in T['sky']]; g.set_source(G); g.paint(); R = random.Random(51)
        if T['star']:
            for _ in range(170): x, y, r = R.uniform(0, 1500), 1060 * R.random() ** 1.4, R.uniform(1.0, 3.1); g.new_path(); g.arc(x, y, r, 0, 7); g.set_source_rgba(1, 1, 1, R.uniform(.25, .95) * (1 - y / 1200)); g.fill()
        for j, (base, amp) in enumerate(((1150, 120), (1182, 74))):
            ph = [random.Random(j + 3 + i).uniform(0, 6) for i in range(3)]; Y = lambda x: base - amp * (.55 * math.sin(x / 190 + ph[0]) + .3 * math.sin(x / 83 + ph[1]) + .15 * math.sin(x / 31 + ph[2]) + .35 * abs(x - 750) / 750); poly(g, [(-10, 1300)] + [(x, Y(x)) for x in range(-10, 1520, 14)] + [(1520, 1300)]); fillc(g, T['hill'][j])
            [pine(g, x, Y(x) + 8, R.uniform(24, 52) * (1 + .3 * j), mix(rgb(T['hill'][j]), rgb(T['wood']), .55 + .3 * j), 7 * i + j) for i, x in enumerate(range(0, 1510, 21 + 4 * j))]
    return tex49('br' + tod, 1500, 1240, d)
def beam51(c, v, A, B, w, col, ink=None, o=.05, top=None, a=1.0):
    """A piece of steel from A to B (x, y, z in meters), w thick. top: light on its upper edge."""
    if min(A[2], B[2]) - v.z < .9: return
    (x0, y0), (x1, y1) = v.P(*A), v.P(*B); r0, r1 = w * v.k(A[2]) / 2, w * v.k(B[2]) / 2; L_ = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / L_, (x1 - x0) / L_
    def q(e0, e1): poly(c, [(x0 + nx * e0, y0 + ny * e0), (x1 + nx * e1, y1 + ny * e1), (x1 - nx * e1, y1 - ny * e1), (x0 - nx * e0, y0 - ny * e0)])
    if ink is not None: e = max(1.0, o * v.k(max(A[2], B[2]))); q(r0 + max(1.0, o * v.k(A[2])), r1 + e); fillc(c, ink, a)
    q(r0, r1); fillc(c, col, a)
    if top is not None: s = -1 if ny > 0 else 1; line(c, [(x0 + s * nx * r0 * .62, y0 + s * ny * r0 * .62), (x1 + s * nx * r1 * .62, y1 + s * ny * r1 * .62)], max(1.0, (r0 + r1) * .16), top, a * .85)
def truss51(c, v, tod='night', sgn=1, lamps=1.0, t=0.0, first=0):
    """The steel over the deck, from the far end to us. sgn -1: the same once more below the ice."""
    T = TOD51[tod]; ink = rgb('0A1032') if tod == 'night' else rgb('3A2040'); far = rgb(T['sky'][3][0]); H_ = TH51 * sgn
    for i in range(NP51, first - 1, -1):
        Z = i * PN51
        if Z - v.z < 1.0: continue
        q = clamp((Z - v.z) / 110); st = mix(rgb(T['steel']), far, .62 * q); sd = mix(rgb(T['steeld']), far, .55 * q); ik = mix(ink, far, .60 * q); tp = mix(rgb(T['steell']), far, .3 * q)
        if i < NP51:
            Z2 = min(LEN51, Z + PN51); a, b = (0, H_) if i % 2 else (H_, 0)
            for m in (-1, 1): beam51(c, v, (m * TR51, a, Z2), (m * TR51, b, Z), .22, sd, ik); beam51(c, v, (m * TR51, H_, Z2), (m * TR51, H_, Z), .34, st, ik, .06, tp if sgn > 0 else None); beam51(c, v, (m * TR51, sgn * 1.05, Z2), (m * TR51, sgn * 1.05, Z), .16, sd, ik)
        if sgn > 0: [beam51(c, v, (-TR51 * m, H_, Z), (TR51 * m, H_ - 1.15, Z), .13, sd, ik) for m in (-1, 1)]
        beam51(c, v, (-TR51, H_, Z), (TR51, H_, Z), .34, st, ik, .06, tp if sgn > 0 else None); beam51(c, v, (-TR51, H_ - sgn * 1.15, Z), (TR51, H_ - sgn * 1.15, Z), .20, sd, ik)
        for m in (-1, 1): beam51(c, v, (m * TR51, 0, Z), (m * TR51, H_, Z), .36, st, ik, .06, tp if sgn > 0 else None)
        if lamps > .02 and i % 2 == 0:
            for m in (-1, 1):
                x, y = v.P(m * (TR51 - .30), sgn * (TH51 - 1.9), Z); k = v.k(Z); f = lamps * (.94 + .06 * math.sin(t * 5 + i * 2 + m))
                if sgn > 0: spot49(c, x, y, 1.7 * k, 1.7 * k, WARM51, .80 * f); oval(c, x, y, .16 * k, .20 * k); fillc(c, 'FFF4D0', f)
                else: spot49(c, x, y, .85 * k, 3.6 * k, WARM51, .85 * f)
def ringpoly51(v, R, n=56, zc=TEE51, z0=None):
    P = [(R * math.cos(q), zc + R * math.sin(q)) for q in [2 * math.pi * i / n for i in range(n)]]; lim = v.z + .9 if z0 is None else z0; return [v.P(X, 0, max(Z, lim)) for X, Z in P]
def rings51(c, v, a=1.0, zc=TEE51):
    if a <= .004: return
    for R, col in RINGS51: poly(c, ringpoly51(v, R, zc=zc)); fillc(c, col, a)
    [line(c, [v.P(-D51, 0, z), v.P(D51, 0, z)], max(1.2, .10 * v.k(z)), rgb('E2364A'), a * .8) for z in (zc - 21, zc) if z - v.z > 1]; line(c, [v.P(0, 0, max(v.z + 1, zc - 21)), v.P(0, 0, zc + 5)], max(1.2, .06 * v.k(zc)), rgb('28365E'), a * .5)
def bridge51(c, v, t=0.0, tod='night', lamps=1.0, rings=.12, end=1.0, beam=0.0, bz=0.0, bx=0.0, ice=1.0, moon_=(250, 470), truss=True, over=None, wet=True):
    """The bridge, seen by the camera v. rings: how much one sees of what is under the ice. end: the small light at the far end. beam: the light of a car that stands at bx, bz. over(c): what stands on the deck behind the nearest steel."""
    T = TOD51[tod]; hy = v.hy; c.set_source_surface(_back51(tod), -210, hy - 1180); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    if moon_ and tod == 'night': moon(c, moon_[0], moon_[1], 46)
    if tod == 'sun': sun_(c, 540, hy - 34, 74, t, 1.0)
    c.rectangle(-300, hy, 1700, 2000); lgrad(c, 0, hy, 0, hy + 620, ((0, T['valley'][0], 1), (1, T['valley'][1], 1))); c.fill(); R = random.Random(9)
    for i in range(44): y = hy + 16 + 560 * R.random() ** 1.5; w = R.uniform(30, 190) * (.4 + (y - hy) / 420); x = R.uniform(-80, 1160) + 14 * math.sin(t * .8 + i); line(c, [(x - w / 2, y), (x + w / 2, y)], 2.2 + (y - hy) * .008, rgb(T['glint']), R.uniform(.08, .34))
    zf = LEN51 + 400; quad49(c, [v.P(-60, 0, LEN51), v.P(60, 0, LEN51), v.P(60, 0, zf), v.P(-60, 0, zf)], mix(rgb(T['bank'][0]), rgb(T['valley'][0]), .45)); quad49(c, [v.P(-D51, 0, LEN51), v.P(D51, 0, LEN51), v.P(D51, 0, zf), v.P(-D51, 0, zf)], mix(rgb(T['road'][0]), rgb(T['sky'][3][0]), .35))
    zn = v.z + .95
    if zn < 0:      # the ground before the bridge
        y0 = v.P(0, 0, -.1)[1]; c.rectangle(-300, y0, 1700, 2400 - y0); lgrad(c, 0, y0, 0, y0 + 760, ((0, T['bank'][0], 1), (1, T['bank'][1], 1))); c.fill(); quad49(c, [v.P(-D51 - .2, 0, 0), v.P(D51 + .2, 0, 0), v.P(D51 + .2, 0, zn), v.P(-D51 - .2, 0, zn)], rgb(T['road'][0])); c.save(); poly(c, [v.P(-D51 - .2, 0, 0), v.P(D51 + .2, 0, 0), v.P(D51 + .2, 0, zn), v.P(-D51 - .2, 0, zn)]); lgrad(c, 0, y0, 0, y0 + 700, ((0, T['road'][0], 1), (1, T['road'][1], 1))); c.fill(); c.restore()
        [beam51(c, v, (X, 0, -.2), (X, 0, zn), .11, rgb(T['paint']), None, a=.8) for X in (-.16, .16)]; [beam51(c, v, (X, 0, -.2), (X, 0, zn), .13, rgb('E8ECFF') if tod == 'night' else rgb('FFFFFF'), None, a=.75) for X in (-D51 + .35, D51 - .35)]
    z0 = max(0.0, zn); deck = lambda: poly(c, [v.P(-D51, 0, z0), v.P(D51, 0, z0), v.P(D51, 0, LEN51), v.P(-D51, 0, LEN51)]); yf, yn = v.P(0, 0, LEN51)[1], v.P(0, 0, z0)[1]; deck(); g = cairo.LinearGradient(0, yf, 0, max(yf + 40, min(yn, yf + 900))); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in zip((0, .22, 1), T['ice'])]; c.set_source(g); c.fill()
    c.save(); deck(); c.clip(); rings51(c, v, rings)
    if truss: c.push_group(); truss51(c, v, tod, -1, lamps, t); c.pop_group_to_source(); c.paint_with_alpha(T['refl'] * (1 if wet else .4))
    if moon_ and tod == 'night': spot49(c, moon_[0] + (540 - moon_[0]) * .25, yf + 180, 60, 330, rgb('DCE6FF'), .55)
    if end > .02: x, y = v.P(0, -1.35, TEE51); k = v.k(TEE51); spot49(c, x, y, 1.3 * k, 6.5 * k, rgb('FFB24A'), .95 * end)
    if beam > .02:      # headlights on the ice
        zb = max(z0, bz); poly(c, [v.P(bx - .9, 0, zb), v.P(bx + .9, 0, zb), v.P(bx + 4.4, 0, zb + 22), v.P(bx - 4.4, 0, zb + 22)]); g = cairo.LinearGradient(0, v.P(0, 0, zb)[1], 0, v.P(0, 0, zb + 22)[1]); g.add_color_stop_rgba(0, 1, .96, .80, .50 * beam); g.add_color_stop_rgba(1, 1, .96, .80, 0); c.set_source(g); c.fill(); rings51(c, v, rings * .8)
    R = random.Random(4); [line(c, [v.P(X, 0, Z), v.P(X + dx, 0, Z + R.uniform(1.5, 5))], max(1.0, .035 * v.k(Z)), (1, 1, 1), R.uniform(.10, .34)) for X, Z, dx in [(R.uniform(-4.7, 4.7), R.uniform(0, LEN51 - 8), R.uniform(-.4, .4)) for _ in range(46)] if Z - v.z > 1.2]      # scratches of light
    c.restore(); [beam51(c, v, (m * D51, 0, LEN51), (m * D51, 0, z0), .20, mix(rgb(T['bank'][0]), (1, 1, 1), .2), None, a=.9) for m in (-1, 1)]
    if end > .02: x, y = v.P(0, 1.35, TEE51); k = v.k(TEE51); spot49(c, x, y, 5.2 * k, 5.2 * k, rgb('FF9A2E'), .75 * end); spot49(c, x, y, 2.2 * k, 2.2 * k, rgb('FFE9B0'), 1.0 * end)
    if truss: truss51(c, v, tod, 1, lamps, t)
    if over: over(c)
# ---------------- brooms and the sign ----------------
def broom51(c, x, y, L_, rot=0.0, lit=1.0, ribbon=0.0, t=0.0, flat=0.0):
    """A corn broom. x, y: where its straw ends; L_: how long; rot 0: the stick points up."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(L_, L_); c.set_line_join(cairo.LINE_JOIN_ROUND); line(c, [(0, -.24), (0, -1)], .058, ink); line(c, [(0, -.24), (0, -1)], .030, q('C98A52'))
    path(c, ('M', -.030, -.30), ('C', -.06, -.24, -.105, -.14, -.125 - flat * .05, 0), ('L', .125 + flat * .05, 0), ('C', .105, -.14, .06, -.24, .030, -.30), 'Z'); fs48(c, q('F2CF6A'), .022, ink); [line(c, [(u * .4, -.22), (u, -.015)], .010, mix(q('F2CF6A'), ink, .45)) for u in (-.085, -.045, 0, .045, .085)]; line(c, [(-.060, -.215), (.060, -.215)], .024, q('D8483E')); line(c, [(-.075, -.165), (.075, -.165)], .018, q('D8483E'))
    if ribbon > .02: c.save(); c.translate(0, -.40); c.scale(1 / L_, 1 / L_); bow(c, 0, 0, L_ * .13 * ribbon, t, .5); c.restore()
    c.restore()
def icesign51(c, x, y, s, lit=1.0, brooms=3, tilt=0.0, t=0.0, words=('BRIDGE', 'ICES', 'BEFORE', 'ROAD')):
    """The yellow sign at every bridge in America. x, y: the foot of its post; s: how high. Brooms lean at the post, and nobody says a word about them."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(tilt); line(c, [(0, 0), (0, -s * .72)], s * .050, ink); line(c, [(0, 0), (0, -s * .72)], s * .028, q('9AA6C8')); cy, r = -s * .70, s * .345; pts = [(0, cy - r), (r, cy), (0, cy + r), (-r, cy)]
    c.set_line_join(cairo.LINE_JOIN_ROUND); poly(c, pts); fill_stroke(c, q('FFC928'), s * .032, ink); poly(c, [(px * .86, cy + (py - cy) * .86) for px, py in pts]); c.set_source_rgb(*ink); c.set_line_width(s * .010); c.stroke()
    [text(c, w, 0, cy + s * dy, s * z, ink) for w, dy, z in zip(words, (-.095, -.010, .085, .170), (.082, .088, .088, .082))]; c.restore()
    for i, (dx, a) in enumerate(((-.150, .20), (.120, -.17), (.215, -.32))[:brooms]): broom51(c, x + dx * s, y + s * .012 * i, s * (.42 + .02 * i), a, lit)
# ---------------- cars, and what is on their roofs ----------------
def handle51(c, x, y, s, col, lit=1.0, way=1, k=1.0):
    """The handle on the roof. x, y: the roof; s: the size of the car; way: where the grip points."""
    if k <= .02: return
    ink = mink(lit); C_ = mix(mt(col, lit), (1, 1, 1), .22); c.save(); c.translate(x, y); c.scale(s * way, s); oval(c, 0, 0, .135, .034); fs48(c, C_, .020, ink); P = dense49([(0, .0), (0, -.075), (.022, -.118), (.085, -.138), (.215, -.150)], 6); line(c, P, .090, ink); line(c, P, .054, C_); line(c, [(p[0], p[1] - .010) for p in P[14:]], .012, (1, 1, 1), .55 * lit); c.restore()
def tail51(c, x, y, s, col='y', t=0.0, lit=.85, brake=0.0, him=False, rot=0.0, haz=0.0, handle=True, seed=3, look=0.0):
    """A car from behind. x, y: the ground; s: how wide."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .022; c.set_line_join(cairo.LINE_JOIN_ROUND); oval(c, 0, 0, .56, .05); fillc(c, (0, 0, .04), .4)
    if handle: handle51(c, -.06, -.875, 1.0, CAR51[col], lit)
    [(rr(c, m * .36 - .08, -.17, .16, .19, .04), fs48(c, q('2A2F3E'), lw, ink)) for m in (-1, 1)]; path(c, ('M', -.50, -.12), ('C', -.52, -.34, -.50, -.42, -.44, -.48), ('L', -.36, -.78), ('C', -.34, -.84, -.30, -.86, -.24, -.86), ('L', .24, -.86), ('C', .30, -.86, .34, -.84, .36, -.78), ('L', .44, -.48), ('C', .50, -.42, .52, -.34, .50, -.12), 'Z'); fs48(c, q(CAR51[col]), lw, ink); win = lambda: path(c, ('M', -.34, -.50), ('L', -.28, -.76), ('L', .28, -.76), ('L', .34, -.50), 'Z'); win(); fs48(c, q('231C42'), lw, ink)
    c.save(); win(); c.clip(); (head(c, -.12 + .02 * look, -.56, .105, face=False, lw=.013, halo=False, tilt=look * .2) if him else face26(c, -.12, -.56, .10, seed, back=True, lit=lit)); rr(c, .06, -.64, .13, .3, .03); fs48(c, q('4A3C70'), lw * .7, ink); c.restore(); line(c, [(-.40, -.45), (.40, -.45)], .012, ink, .35)
    rr(c, -.52, -.22, 1.04, .085, .03); fs48(c, q('C9C4D8'), lw, ink); rr(c, -.15, -.36, .30, .115, .02); fs48(c, q('F6F2E2'), lw * .8, ink); text(c, 'NIGHT 51', 0, -.275, .062, rgb('2A3A6A'))
    for m in (-1, 1): rr(c, m * .405 - .055, -.43, .11, .13, .03); fs48(c, mix(mix(q('8A2A34'), rgb('FF4A3A'), max(.35, brake)), rgb('FFB02E'), haz), lw * .9, ink); glow(c, m * .405, -.365, .34, mix(rgb('FF3A2A'), rgb('FFA02E'), haz), .75 * max(brake, haz, .25))
    c.restore()
def front51(c, x, y, s, col='r', t=0.0, lit=.85, beams=1.0, rot=0.0, haz=0.0, seed=9, mood='shock', look=(0, 0), him=None, handle=True, sx=1.0):
    """A car that comes toward us. him: a function(c, x, y, r) for the face behind the glass."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * sx, s); lw = .022; c.set_line_join(cairo.LINE_JOIN_ROUND); oval(c, 0, 0, .56, .05); fillc(c, (0, 0, .04), .4)
    if handle: handle51(c, .06, -.875, 1.0, CAR51[col], lit, -1)
    [(rr(c, m * .36 - .08, -.17, .16, .19, .04), fs48(c, q('2A2F3E'), lw, ink)) for m in (-1, 1)]; path(c, ('M', -.50, -.12), ('C', -.52, -.30, -.50, -.40, -.44, -.46), ('L', -.35, -.79), ('C', -.33, -.85, -.30, -.87, -.24, -.87), ('L', .24, -.87), ('C', .30, -.87, .33, -.85, .35, -.79), ('L', .44, -.46), ('C', .50, -.40, .52, -.30, .50, -.12), 'Z'); fs48(c, q(CAR51[col]), lw, ink); win = lambda: path(c, ('M', -.37, -.49), ('L', -.29, -.79), ('L', .29, -.79), ('L', .37, -.49), 'Z'); win(); fs48(c, q('2A2450'), lw, ink)
    c.save(); win(); c.clip(); (him(c, .13, -.595, .105) if him else face26(c, .13, -.595, .10, seed, False, mood, look, lit)); rr(c, -.20, -.68, .13, .3, .03); fs48(c, q('4A3C70'), lw * .7, ink); poly(c, [(-.25, -.80), (-.16, -.80), (-.28, -.48), (-.38, -.48)]); fillc(c, (1, 1, 1), .10); c.restore()
    line(c, [(-.41, -.445), (.41, -.445)], .012, ink, .35); rr(c, -.20, -.33, .40, .095, .03); fs48(c, q('2A2F3E'), lw * .8, ink); [line(c, [(u, -.32), (u, -.245)], .010, q('8A94B8')) for u in (-.12, -.04, .04, .12)]; rr(c, -.52, -.215, 1.04, .085, .03); fs48(c, q('C9C4D8'), lw, ink)
    for m in (-1, 1): c.new_path(); c.arc(m * .375, -.325, .072, 0, 7); fs48(c, mix(q('F6EFD0'), rgb('FFF8DC'), beams), lw, ink); glow(c, m * .375, -.325, .62, mix(rgb('FFF1C0'), rgb('FFA02E'), haz), .95 * max(beams, haz)) if max(beams, haz) > .02 else None
    c.restore()
def side51(c, x, y, s, kind='hatch', col='y', t=0.0, lit=.85, haz=0.0, inside=.3, him=None, who=None, flip=1, handle=True, beams=0.0, seed=4, mood='shock', look=(.6, 0)):
    """A car from the side. him: his face behind the front window (a dict)."""
    top = min(p[2 * i + 2] if p[0] == 'C' else p[2] for p in BODY26[kind][0] if p != 'Z' for i in range(3 if p[0] == 'C' else 1)); last = len(BODY26[kind][1]) - 1
    def w_(g, i, b):
        if who: return who(g, i, b)
        if i == last: (head(g, b[0] + (b[2] - b[0]) * .42, b[3] - .052, .060, lw=.0085, halo=False, **him) if him is not None else face26(g, b[0] + (b[2] - b[0]) * .42, b[3] - .048, .052, seed, False, mood, look, lit))
    c.save(); c.translate(x, y); c.scale(flip, 1)
    if beams > .02: poly(c, [(s * .47, -s * .235), (s * 1.6, -s * .10), (s * 1.6, s * .06), (s * .47, -s * .20)]); g = cairo.LinearGradient(s * .47, 0, s * 1.6, 0); g.add_color_stop_rgba(0, 1, .96, .78, .55 * beams); g.add_color_stop_rgba(1, 1, .96, .78, 0); c.set_source(g); c.fill()
    if handle: handle51(c, (.40 if kind != 'van' else .36) * s - s / 2 + s * .02, top * s - s * .004, s * .62, CAR51[col], lit, -1)
    side26(c, 0, 0, s, kind, CAR51[col], lit, haz=haz, inside=inside, who=w_); glow(c, s * .465, -s * .235, s * .15, rgb('FFF1C0'), .9 * beams) if beams > .02 else None; c.restore()
def top51(c, x, y, s, rot=0.0, col='y', lit=1.0, beams=0.0, haz=0.0, him=False, handle=True):
    """A car from straight above. s: how long; rot 0: its nose is up."""
    ink = mink(lit); q = lambda v: mt(v, lit); C_ = CAR51[col]; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .032; c.set_line_join(cairo.LINE_JOIN_ROUND)
    if beams > .02:
        for m in (-1, 1): poly(c, [(m * .17, -.47), (m * .17 - .34 + m * .06, -1.7), (m * .17 + .34 + m * .06, -1.7)]); g = cairo.LinearGradient(0, -.47, 0, -1.7); g.add_color_stop_rgba(0, 1, .96, .80, .42 * beams); g.add_color_stop_rgba(1, 1, .96, .80, 0); c.set_source(g); c.fill()
    c.save(); c.translate(.03, .035); rr(c, -.255, -.5, .51, 1.0, .15); c.restore(); fillc(c, (0, 0, .08), .30); [(rr(c, m * .255 - .03, y0, .06, .17, .02), fillc(c, ink)) for m in (-1, 1) for y0 in (-.38, .23)]; rr(c, -.25, -.5, .5, 1.0, .15); fs48(c, q(C_), lw, ink); path(c, ('M', -.20, -.12), ('C', -.17, -.28, .17, -.28, .20, -.12), ('L', .165, -.04), ('L', -.165, -.04), 'Z'); fs48(c, q('24304E'), lw * .7, ink); rr(c, -.165, .27, .33, .11, .04); fs48(c, q('24304E'), lw * .7, ink); rr(c, -.175, -.05, .35, .33, .05); fillc(c, mix(q(C_), (1, 1, 1), .22))
    [(rr(c, m * .17 - .055, -.485, .11, .055, .02), fs48(c, mix(q('F6EFD0'), rgb('FFA02E'), haz), lw * .6, ink)) for m in (-1, 1)]; [(rr(c, m * .19 - .04, .455, .08, .04, .015), fs48(c, mix(q('E0453E'), rgb('FFA02E'), haz), lw * .5, ink)) for m in (-1, 1)]
    if haz > .02: [glow(c, a, b, .30, rgb('FFA02E'), .7 * haz) for a in (-.2, .2) for b in (-.46, .46)]
    if handle: H_ = mix(q(C_), (1, 1, 1), .36); c.new_path(); c.arc(0, .10, .095, 0, 7); fs48(c, H_, lw * .8, ink); P = dense49([(0, .10), (.03, .19), (.05, .27), (.03, .40)], 5); line(c, P, .118, ink); line(c, P, .064, H_)
    c.restore()
# ---------------- the club ----------------
def plaid51(c, shape, a, b, step, lw, lit, box, ink=None, rot=0.0):
    """Fill a shape with a lumberjack's pattern."""
    ink = ink or mink(lit); A_, B_ = mt(a, lit), mt(b, lit); shape(); fillc(c, A_); c.save(); shape(); c.clip(); x0, y0, x1, y1 = box; c.translate((x0 + x1) / 2, (y0 + y1) / 2); c.rotate(rot); w, h = x1 - x0, y1 - y0; n, m = int(w / step) + 2, int(h / step) + 2
    for i in range(-n, n + 1): c.rectangle(i * step, -h, step * .46, h * 2); fillc(c, B_, .55)
    for i in range(-m, m + 1): c.rectangle(-w, i * step, w * 2, step * .46); fillc(c, B_, .55)
    for i in range(-n, n + 1): line(c, [(i * step + step * .73, -h), (i * step + step * .73, h)], step * .05, mix(A_, (1, 1, 1), .5), .6)
    for i in range(-m, m + 1): line(c, [(-w, i * step + step * .73), (w, i * step + step * .73)], step * .05, mix(A_, (1, 1, 1), .5), .6)
    c.restore(); shape(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
CLUB51 = {      # skin, hair, jacket (two colours), trousers, hat
 'edna': dict(skin='F3CBA8', hair='F4F3F8', coat=('2F7F74', '173E4A'), pants='3A3F70', hat='tam', glasses=True, bun=True, lips='C8405A'),
 'earl': dict(skin='F0BE98', hair='F1F1F6', coat=('C43C30', '3C1A20'), pants='3C4878', hat='ear', stache=True),
 'dot': dict(skin='9C6444', hair='F6F3EE', coat=('3E8E5C', '1C3E3C'), pants='5A3A5E', hat='knit', glasses=True, curls=True, lips='B8405A'),
 'walt': dict(skin='6E4530', hair='E6E6EE', coat=('D89030', '6A3A20'), pants='33406A', hat='flat', beard=True),
 'june': dict(skin='FBDCC2', hair='D9D4E6', coat=('7A58B0', '34245E'), pants='3A3F62', hat='scarf', lips='C8405A'),
}
def old51(c, x, y, r, who='edna', t=0.0, look=(0, 0), mood='calm', talk=0.0, blink=0.0, lit=1.0, tilt=0.0, hat=True):
    """An old face, seen from the front. mood: calm, work (teeth together), yell, proud, happy, stern, wow."""
    P = CLUB51[who]; ink = mink(lit); q = lambda v: mt(v, lit); S_, H_ = q(P['skin']), q(P['hair']); lw = r * .105; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); lw = .105; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if P.get('bun'): c.new_path(); c.arc(-.98, -.42, .42, 0, 7); fs48(c, H_, lw, ink); c.new_path(); c.arc(-1.0, -.42, .20, .4, 4.6); st48(c, mix(H_, ink, .35), .05)
    if P.get('curls'): c.new_path(); [(c.new_sub_path(), c.arc(m * (1.0 + .04 * i), -.24 + .34 * i, .30, 0, 7)) for m in (-1, 1) for i in range(3)]; c.set_source_rgb(*ink); c.set_line_width(lw * 2); c.stroke(); c.new_path(); [(c.new_sub_path(), c.arc(m * (1.0 + .04 * i), -.24 + .34 * i, .30, 0, 7)) for m in (-1, 1) for i in range(3)]; fillc(c, H_)
    elif not P.get('hat') == 'scarf': [(oval(c, m * .96, -.02, .22, .42), fs48(c, H_, lw, ink)) for m in (-1, 1)]
    [(c.new_path(), c.arc(m * .99, .12, .17, 0, 7), fs48(c, S_, lw * .8, ink)) for m in (-1, 1)] if P.get('hat') != 'scarf' else None
    c.new_path(); c.arc(0, 0, 1, 0, 7); fs48(c, S_, lw, ink); lx, ly = look[0] * .15, look[1] * .12; dk = mix(S_, ink, .28)
    [(oval(c, m * .60 + lx * .6, .36 + ly * .5, .18, .11), fillc(c, 'F0566A', .40)) for m in (-1, 1)]; [(c.new_path(), c.arc(m * .40 + lx, .22 + ly, .20, math.pi * .22, math.pi * .78), st48(c, dk, .035)) for m in (-1, 1)]; [line(c, [(-.24 + lx, -.56 + .09 * i + ly), (.24 + lx, -.56 + .09 * i + ly)], .030, dk, .8) for i in (0, 1)]; [line(c, [(m * .78 + lx * .5, .02), (m * .90 + lx * .5, -.04 + .08 * k)], .028, dk, .8) for m in (-1, 1) for k in (0, 1)]
    yell = mood == 'yell'; my = .60 + ly; tk = max(talk, .9 if yell else 0)
    if P.get('beard'): path(c, ('M', -.94, .16), ('C', -.98, 1.0, -.5, 1.42, 0, 1.42), ('C', .5, 1.42, .98, 1.0, .94, .16), ('C', .66, .50, .42, .36, 0, .38), ('C', -.42, .36, -.66, .50, -.94, .16), 'Z'); fs48(c, H_, lw, ink)
    if tk > .08: oval(c, lx, my + .04, .16 + .10 * tk, .05 + .24 * tk); fs48(c, '5A1C2C', lw * .6, ink); (rr(c, lx - .13, my - .16 * tk, .26, .09, .03), fillc(c, (1, 1, 1))) if tk > .4 else None; (oval(c, lx, my + .20 * tk, .12, .07), fillc(c, 'E0647A')) if tk > .5 else None
    elif mood == 'work': rr(c, lx - .24, my - .09, .48, .18, .07); fs48(c, (1, 1, 1), lw * .7, ink); [line(c, [(lx + u, my - .09), (lx + u, my + .09)], .028, ink) for u in (-.10, .02, .13)]
    elif mood in ('proud', 'happy'): c.new_path(); c.arc(lx, my - .20, .30, math.pi * .16, math.pi * .84); st48(c, ink, lw * .85); (line(c, [(lx - .30, my - .06), (lx - .34, my - .12)], .05, ink), line(c, [(lx + .30, my - .06), (lx + .34, my - .12)], .05, ink))
    elif mood == 'wow': oval(c, lx, my, .10, .14); fs48(c, '5A1C2C', lw * .6, ink)
    elif mood == 'stern': c.new_path(); c.arc(lx, my + .28, .26, math.pi * 1.22, math.pi * 1.78); st48(c, ink, lw * .85)
    else: line(c, [(lx - .18, my), (lx + .18, my + .02)], lw * .8, ink)
    if P.get('lips') and tk < .1 and mood in ('calm', 'stern'): oval(c, lx, my + .01, .13, .055); fillc(c, P['lips'], .8)
    if P.get('stache'): path(c, ('M', lx, .34 + ly), ('C', lx - .24, .26, lx - .54, .36, lx - .62, .62 + ly), ('C', lx - .40, .54, lx - .20, .60, lx, .50 + ly), ('C', lx + .20, .60, lx + .40, .54, lx + .62, .62 + ly), ('C', lx + .54, .36, lx + .24, .26, lx, .34 + ly), 'Z'); fs48(c, H_, lw * .7, ink)
    oval(c, lx * 1.3, .24 + ly, .15, .125); fs48(c, mix(S_, rgb('E8705A'), .32), lw * .6, ink)
    for m in (-1, 1):
        ex, ey = m * .38 + lx, .02 + ly; b_ = {'yell': .20, 'work': .20, 'stern': .16, 'proud': -.05, 'happy': -.08, 'wow': -.16}.get(mood, 0)
        if blink > .5 or mood == 'happy' or (mood == 'work' and who != 'dot'): c.new_path(); c.arc(ex, ey + .07, .14, math.pi * 1.12, math.pi * 1.88); st48(c, ink, .075)
        elif mood in ('wow', 'yell'): c.new_path(); c.arc(ex, ey, .20, 0, 7); fs48(c, (1, 1, 1), .055, ink); c.new_path(); c.arc(ex + look[0] * .05, ey + look[1] * .05, .085, 0, 7); fillc(c, ink)
        else: oval(c, ex, ey, .095, .13); fillc(c, ink); c.new_path(); c.arc(ex + .03, ey - .05, .035, 0, 7); fillc(c, (1, 1, 1))
        line(c, [(ex - m * .20, ey - .30 + b_), (ex + m * .20, ey - .34 - b_ * .35)], .105, ink); line(c, [(ex - m * .20, ey - .30 + b_), (ex + m * .20, ey - .34 - b_ * .35)], .060, H_)
    if P.get('glasses'): [(c.new_path(), c.arc(m * .38 + lx, .03 + ly, .275, 0, 7), c.set_source_rgba(1, 1, 1, .16), c.fill_preserve(), c.set_source_rgb(*ink), c.set_line_width(.062), c.stroke()) for m in (-1, 1)]; line(c, [(-.11 + lx, .0 + ly), (.11 + lx, .0 + ly)], .06, ink); [line(c, [(m * .65 + lx, .0 + ly), (m * .96, .02)], .05, ink) for m in (-1, 1)]
    if hat: hat51(c, P['hat'], P, lit, t)
    c.restore()
def hat51(c, kind, P, lit, t=0.0):
    ink = mink(lit); q = lambda v: mt(v, lit); lw = .105
    if kind == 'tam':
        top = lambda: path(c, ('M', -.86, -.52), ('C', -1.62, -.66, -1.50, -1.34, -.62, -1.40), ('C', -.2, -1.52, .5, -1.52, .84, -1.36), ('C', 1.52, -1.22, 1.48, -.62, .86, -.52), 'Z'); plaid51(c, top, 'C8342E', '1E3A5E', .34, lw, lit, (-1.6, -1.6, 1.6, -.4), rot=.12); band = lambda: path(c, ('M', -.90, -.36), ('C', -.60, -.62, .60, -.62, .90, -.36), ('L', .92, -.58), ('C', .60, -.84, -.60, -.84, -.92, -.58), 'Z'); band(); fs48(c, q('1E3A5E'), lw, ink); [line(c, [(u, -.62 - .13 * (1 - u * u)), (u + .10, -.47 - .13 * (1 - u * u))], .055, q('F4F6FF')) for u in (-.72, -.48, -.24, 0, .24, .48, .70)]; c.new_path(); c.arc(-.06 + .03 * math.sin(t * 7), -1.52, .26, 0, 7); fs48(c, q('FFD25A'), lw, ink)
    elif kind == 'ear':
        [(rr(c, m * 1.04 - .24, -.42, .48, .98, .20), fs48(c, q('6E4630'), lw, ink), rr(c, m * 1.04 - .13, -.28, .26, .72, .12), fillc(c, q('D9B48A'))) for m in (-1, 1)]; crown = lambda: path(c, ('M', -1.02, -.40), ('C', -1.08, -1.30, -.55, -1.52, 0, -1.52), ('C', .55, -1.52, 1.08, -1.30, 1.02, -.40), 'Z'); plaid51(c, crown, P['coat'][0], P['coat'][1], .32, lw, lit, (-1.1, -1.6, 1.1, -.3)); rr(c, -.94, -.98, 1.88, .50, .20); fs48(c, q('D9B48A'), lw, ink)
    elif kind == 'knit':
        path(c, ('M', -1.03, -.30), ('C', -1.10, -1.25, -.55, -1.48, 0, -1.48), ('C', .55, -1.48, 1.10, -1.25, 1.03, -.30), 'Z'); fs48(c, q('E8643C'), lw, ink); [line(c, [(-.86 + .06 * i, -1.0 + .02 * i), (-.70 + .06 * i, -1.16)], .06, q('FFE9B8')) for i in range(0, 25, 3)]; rr(c, -1.08, -.58, 2.16, .34, .14); fs48(c, q('FFE9B8'), lw, ink); [line(c, [(u, -.52), (u, -.30)], .04, mix(q('FFE9B8'), ink, .3)) for u in (-.8, -.53, -.26, 0, .26, .53, .8)]; c.new_path(); c.arc(.05 * math.sin(t * 8), -1.60, .28, 0, 7); fs48(c, q('FFE9B8'), lw, ink)
    elif kind == 'flat': path(c, ('M', -1.02, -.36), ('C', -1.16, -1.02, -.50, -1.28, .05, -1.24), ('C', .70, -1.22, 1.14, -.92, 1.02, -.42), ('C', 1.30, -.34, 1.42, -.24, 1.40, -.16), ('C', .80, -.40, -.30, -.52, -1.02, -.36), 'Z'); fs48(c, q('5E6A8E'), lw, ink); c.new_path(); c.arc(.02, -1.24, .08, 0, 7); fs48(c, q('5E6A8E'), lw * .7, ink)
    elif kind == 'scarf': path(c, ('M', -.76, .92), ('C', -1.36, .30, -1.22, -1.20, 0, -1.22), ('C', 1.22, -1.20, 1.36, .30, .76, .92), ('C', 1.04, .20, .92, -.62, 0, -.66), ('C', -.92, -.62, -1.04, .20, -.76, .92), 'Z'); fs48(c, q('E8B23C'), lw, ink); [(c.new_path(), c.arc(1.05 * math.cos(a), -.10 + 1.02 * math.sin(a), .06, 0, 7), fillc(c, q('D8485A'))) for a in (3.3, 3.75, 4.25, 4.71, 5.2, 5.65, 6.1)]; path(c, ('M', 0, 1.02), ('L', -.26, 1.34), ('L', .02, 1.22), ('L', .26, 1.36), 'Z'); fs48(c, q('E8B23C'), lw * .8, ink)
def sweep51(c, x, y, s, who='earl', ph=0.0, face=1, lit=.92, mood='work', t=0.0, look=(.5, .6), hard=1.0, slide=0.0):
    """Somebody who sweeps for his life. x, y: the ice under the hips; s: how tall when standing; ph: where the broom is; face: where it goes."""
    P = CLUB51[who]; ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(face * s, s); lw = .020; c.set_line_join(cairo.LINE_JOIN_ROUND); bob = .012 * math.sin(ph * 2) * hard; hip = (-.05, -.40 + bob); a_ = .98 + .05 * math.sin(ph); sh = (hip[0] + .30 * math.sin(a_), hip[1] - .30 * math.cos(a_)); sw = .085 * math.sin(ph) * hard
    oval(c, .05, 0, .42, .035); fillc(c, (0, 0, .05), .35); B = (.56 + sw, 0); Tp = (.02 + sw * .35, -.70 + .02 * math.cos(ph)); at_ = lambda u: (lerp(Tp[0], B[0], u), lerp(Tp[1], B[1], u))
    def leg(f, k): kn = joint(*hip, *f, .215, .215, k); line(c, [hip, kn, f], .118, ink); line(c, [hip, kn, f], .082, q(P['pants'])); rr(c, f[0] - .045, f[1] - .050, .125, .058, .026); fs48(c, q('2E2A3E'), lw * .8, ink); line(c, [(f[0] - .04, f[1] + .004), (f[0] + .08, f[1] + .004)], .012, q('E8ECFF'))
    def arm(h, col, w=.088): S_ = (sh[0] + .02, sh[1] + .035); e = joint(*S_, *h, .155, .150, -1); line(c, [S_, e, h], w + .034, ink); line(c, [S_, e, h], w, col); c.new_path(); c.arc(*h, .046, 0, 7); fs48(c, q('F2E2C2'), lw * .8, ink)
    leg((-.30 - .03 * slide, -.012), 1); h1, h2 = at_(.20), at_(.50); arm(h2, mix(q(P['coat'][0]), ink, .22)); leg((.20 + .03 * slide, -.012), 1)
    d = math.atan2(B[1] - Tp[1], B[0] - Tp[0]); c.save(); c.translate(*B); c.rotate(d + math.pi / 2 - math.pi); c.rotate(math.pi) if False else None; c.restore(); broom51(c, B[0], B[1], math.hypot(B[0] - Tp[0], B[1] - Tp[1]), d - math.pi / 2, lit, flat=abs(math.sin(ph)) * hard)
    nx, ny = math.cos(a_), math.sin(a_); w0, w1 = .115, .105; body = lambda: path(c, ('M', hip[0] - nx * w0, hip[1] - ny * w0 * .9), ('C', hip[0] - nx * w0 * 1.3 + .05, hip[1] - ny * w0 * 1.3 - .08, sh[0] - nx * w1 * 1.1 - .04, sh[1] - ny * w1 * 1.15, sh[0] - nx * w1 * .55 + .03, sh[1] - ny * w1 * .72), ('C', sh[0] + .09, sh[1] - .03, sh[0] + .08, sh[1] + .08, sh[0] + nx * w1 * .7, sh[1] + ny * w1 * .9), ('L', hip[0] + nx * w0, hip[1] + ny * w0), ('C', hip[0] + nx * w0 * .6 - .06, hip[1] + ny * w0 + .02, hip[0] - .09, hip[1] + .05, hip[0] - nx * w0, hip[1] - ny * w0 * .9), 'Z'); plaid51(c, body, P['coat'][0], P['coat'][1], .062, lw, lit, (-.4, -.9, .5, -.2), rot=a_)
    hx, hy = sh[0] + .125, sh[1] - .070 + bob; c.save(); c.translate(hx, hy); c.scale(face, 1); old51(c, 0, 0, .118, who, t, (look[0] * face, look[1]), mood, lit=lit, tilt=.10 * face + .03 * math.sin(ph)); c.restore(); arm(h1, q(P['coat'][0])); c.restore()
def skip51(c, x, y, r, t=0.0, look=(0, 0), mood='calm', talk=0.0, blink=0.0, lit=1.0, tilt=0.0, hands=(None, None), bends=(1, -1), body=True, who='edna'):
    """The lady who shouts, from the waist up. On her cardigan there are two round stones with handles, for whoever looks. hands: from the middle of the face, in r."""
    P = CLUB51[who]; ink = mink(lit); q = lambda v: mt(v, lit); lw = r * .105; cr, cd = q('F6E8CC'), q('2F7F74'); a = ((x - r * .92, y + r * 1.80), (x + r * .92, y + r * 1.80)); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in hands]
    if body:
        shp = lambda: path(c, ('M', x - r * 1.36, y + r * 9), ('C', x - r * 1.40, y + r * 1.95, x - r * 1.14, y + r * 1.26, x - r * .44, y + r * 1.10), ('L', x + r * .44, y + r * 1.10), ('C', x + r * 1.14, y + r * 1.26, x + r * 1.40, y + r * 1.95, x + r * 1.36, y + r * 9), 'Z'); knit_ = who == 'edna'; shp(); fs48(c, cr, lw, ink) if knit_ else plaid51(c, shp, P['coat'][0], P['coat'][1], r * .52, lw, lit, (x - r * 1.5, y + r, x + r * 1.5, y + r * 9)); c.save(); shp(); c.clip()
        for y0, col in ((1.42, cd), (1.62, q('C8342E')), (3.75, cd), (3.95, q('C8342E'))) if knit_ else (): line(c, [(x + r * (-1.6 + .16 * i), y + r * (y0 + .11 * (i % 2))) for i in range(21)], r * .075, col)
        for m in (-1, 1) if knit_ else ():      # the two stones
            X, Y = x + m * r * .72, y + r * 2.72; oval(c, X, Y, r * .36, r * .21); fs48(c, q('8C94AE'), lw * .55, ink); line(c, [(X - r * .33, Y), (X + r * .33, Y)], r * .07, q('E8ECFF')); line(c, [(X, Y - r * .18), (X, Y - r * .36), (X + m * r * .22, Y - r * .40)], r * .10, q('E2403A') if m < 0 else q('F4C22E'))
        c.restore(); line(c, [(x, y + r * 1.3), (x, y + r * 9)], r * .06, mix(cr, ink, .55)); [(c.new_path(), c.arc(x, y + r * v, r * .085, 0, 7), fs48(c, q('C8342E'), lw * .5, ink)) for v in (1.95, 2.75, 3.55)]
    rr(c, x - r * .56, y + r * .86, r * 1.12, r * .44, r * .20); fs48(c, cd, lw * .9, ink); [line(c, [(x + r * u, y + r * .94), (x + r * u, y + r * 1.22)], r * .05, mix(cd, ink, .35)) for u in (-.36, -.18, 0, .18, .36)]
    old51(c, x, y, r, who, t, look, mood, talk, blink, lit, tilt)
    for i in (0, 1):
        if H_[i]: e = joint(*a[i], *H_[i], r * 1.15, r * 1.10, bends[i]); line(c, [a[i], e, H_[i]], r * .62, ink); line(c, [a[i], e, H_[i]], r * .42, cr); line(c, [(lerp(e[0], H_[i][0], .66), lerp(e[1], H_[i][1], .66)), (lerp(e[0], H_[i][0], .82), lerp(e[1], H_[i][1], .82))], r * .44, cd); c.new_path(); c.arc(*H_[i], r * .25, 0, 7); fs48(c, q('C8342E'), lw * .85, ink)
def glide51(c, x, y, s, t=0.0, face=1, lit=.92, mood='calm', talk=0.0, arm=(.30, -.02), look=(.7, 0), who='edna', broom=True):
    """The lady on the ice: she stands on one shoe and lets herself be carried along. arm: where her free hand points, from her shoulder."""
    P = CLUB51[who]; ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(face * s, s); lw = .020; c.set_line_join(cairo.LINE_JOIN_ROUND); oval(c, .02, 0, .30, .030); fillc(c, (0, 0, .05), .35); sh = (.02, -.66); cr = q('F6E8CC'); b_ = .006 * math.sin(t * 5)
    line(c, [(-.02, -.30), (-.16, -.16), (-.26, -.10)], .100, ink); line(c, [(-.02, -.30), (-.16, -.16), (-.26, -.10)], .066, q(P['pants'])); rr(c, -.33, -.115, .11, .052, .02); fs48(c, q('2E2A3E'), lw * .8, ink); line(c, [(.02, -.30), (.05, -.15), (.03, -.03)], .100, ink); line(c, [(.02, -.30), (.05, -.15), (.03, -.03)], .066, q(P['pants'])); rr(c, -.015, -.050, .125, .054, .024); fs48(c, q('2E2A3E'), lw * .8, ink)
    if broom: broom51(c, -.30, -.02, .82, .40, lit); S_ = (sh[0] - .06, sh[1] + .03); H_ = (-.145, -.40); e = joint(*S_, *H_, .15, .15, 1); line(c, [S_, e, H_], .112, ink); line(c, [S_, e, H_], .080, mix(cr, ink, .18)); c.new_path(); c.arc(*H_, .044, 0, 7); fs48(c, q('C8342E'), lw * .8, ink)
    path(c, ('M', -.105, -.665), ('C', -.17, -.50, -.17, -.36, -.15, -.27), ('L', .15, -.27), ('C', .17, -.36, .16, -.52, .115, -.665), ('C', .06, -.72, -.05, -.72, -.105, -.665), 'Z'); fs48(c, cr, lw, ink); [line(c, [(-.145 + .029 * i, v + .018 * (i % 2)) for i in range(11)], .015, q(k)) for v, k in ((-.60, '2F7F74'), (-.55, 'C8342E'), (-.36, '2F7F74'))]; oval(c, .04, -.455, .062, .036); fs48(c, q('8C94AE'), lw * .5, ink); line(c, [(.04, -.485), (.04, -.515), (.08, -.522)], .018, q('E2403A'))
    c.save(); c.translate(.035, -.835 + b_); c.scale(face, 1); old51(c, 0, 0, .125, who, t, (look[0] * face, look[1]), mood, talk, lit=lit, tilt=.04 * face); c.restore(); S_ = (sh[0] + .05, sh[1] + .03); H_ = (S_[0] + arm[0], S_[1] + arm[1]); e = joint(*S_, *H_, .16, .16, 1); line(c, [S_, e, H_], .112, ink); line(c, [S_, e, H_], .080, cr); c.new_path(); c.arc(*H_, .046, 0, 7); fs48(c, q('C8342E'), lw * .8, ink); c.restore()
# ---------------- in the car ----------------
def wheelarm51(c, x, y, a, R, lit=.9, side=1):
    """One arm in his jacket that holds the wheel at the angle a."""
    hx, hy = x + R * math.sin(a), y - R * math.cos(a); ink = mink(lit); A = [(x + side * 520, y + 560), (x + side * 330, y + 230), (hx, hy)]; line(c, A, 132, ink); line(c, A, 100, mt(TEAL, lit)); d = math.atan2(hy - (y + 230), hx - (x + side * 330)); c.save(); c.translate(hx, hy); c.rotate(d); rr(c, -96, -56, 44, 112, 14); fs48(c, mt(PAPER, lit), 13, ink); oval(c, 0, 0, 62, 56); fs48(c, mt(EMBER, lit), 14, ink); [line(c, [(18, v), (50, v)], 6, mix(mt(EMBER, lit), ink, .45)) for v in (-18, 6)]; c.restore()
def dash51(c, t, turn=0.0, lit=.62, hands=True, hood=1.0, y0=1120, clock_='1:14'):
    """What one sees from the driver's seat: a yellow hood, the dashboard, the wheel and his own hands. turn: how far the wheel is turned."""
    ink = mink(lit); q = lambda v: mt(v, lit); h = lambda: path(c, ('M', -60, y0 + 190), ('C', 120, y0 + 60, 330, y0, 540, y0), ('C', 750, y0, 960, y0 + 60, 1140, y0 + 190), ('L', 1140, 2000), ('L', -60, 2000), 'Z'); h(); lgrad(c, 0, y0, 0, y0 + 260, ((0, mix(q(YEL), (1, 1, 1), .18), 1), (1, mix(q(YEL), ink, .35), 1))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(17); c.stroke(); [(path(c, ('M', 540 + m * 260, y0 + 30), ('C', 540 + m * 270, y0 + 90, 540 + m * 290, y0 + 150, 540 + m * 320, y0 + 240)), c.set_source_rgba(*ink, .35), c.set_line_width(10), c.stroke()) for m in (-1, 1)]
    path(c, ('M', -60, y0 + 330), ('C', 200, y0 + 220, 880, y0 + 220, 1140, y0 + 330), ('L', 1140, 2000), ('L', -60, 2000), 'Z'); fs48(c, q('2B2F5C'), 17, ink); 
    X, Y, R = 540, y0 + 560, 330; c.save(); c.translate(X, Y); c.rotate(turn); [(c.new_path(), c.arc(0, 0, R, 0, 7), c.set_source_rgb(*k), c.set_line_width(w), c.stroke()) for w, k in ((78, ink), (46, q('3E4478')))]; [(line(c, [(0, 0), (R * math.cos(a), R * math.sin(a))], w, k)) for a in (.35, math.pi - .35) for w, k in ((76, ink), (46, q('3E4478')))]; oval(c, 0, 0, 92, 78); fs48(c, q('4A5088'), 14, ink); c.restore()
    rr(c, 440, y0 + 318, 200, 84, 20); fs48(c, '0B1030', 10, ink); text(c, clock_, 540, y0 + 382, 62, rgb('7CF0C0'))
    if hands: wheelarm51(c, X, Y, -.86 + turn, R, lit + .2, -1); wheelarm51(c, X, Y, .86 + turn, R, lit + .2, 1)
def frame51(c, lit=.6, a=1.0):
    """The edges of the windshield."""
    ink = mink(lit); q = mt('2B2F5C', lit)
    for m in (-1, 1): X = lambda v: 540 + m * v; path(c, ('M', X(700), -40), ('L', X(420), -40), ('C', X(500), 300, X(560), 800, X(590), 1300), ('L', X(700), 1300), 'Z'); fs48(c, q, 16, ink)
    path(c, ('M', -40, -60), ('L', 1120, -60), ('L', 1120, 96), ('C', 800, 122, 280, 122, -40, 96), 'Z'); fs48(c, q, 16, ink)
def pedal51(c, x, y, s, word, down=0.0, lit=.95, foot=None, t=0.0, col=None):
    """A pedal from the side, on its arm. down: how far it is pressed. foot: (dx, dy, tilt) of his shoe, from where it stands on the pedal."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .030; a = .52 - .22 * down; hx, hy = x + s * .26, y - s * 1.05; px, py = x + s * .10 * down, y + s * .10 * down; line(c, [(hx, hy), (px + s * .16, py - s * .42), (px + s * .06, py)], s * .135, ink); line(c, [(hx, hy), (px + s * .16, py - s * .42), (px + s * .06, py)], s * .085, q('8E98BE')); c.new_path(); c.arc(hx, hy, s * .09, 0, 7); fs48(c, q('6E78A4'), lw, ink)
    c.save(); c.translate(px, py); c.rotate(-math.pi / 2 + a); rr(c, -s * .30, -s * .075, s * .60, s * .15, s * .05); fs48(c, q(col or '4A5080'), lw, ink); [line(c, [(u * s, -s * .075), (u * s, s * .02)], s * .024, q('A8B2DA')) for u in (-.20, -.10, 0, .10, .20)]; c.restore()
    if foot:
        dx, dy, tl = foot; c.save(); c.translate(px + dx * s, py + dy * s); c.rotate(tl); L_ = s * .92
        for w, k in ((s * .42, ink), (s * .34, q('2A2F4E'))): line(c, [(-L_ * .72, -s * .14), (-L_ * 1.02, -s * .92), (-L_ * 1.3, -s * 2.4)], w, k)
        path(c, ('M', -L_ * .98, s * .06), ('C', -L_ * 1.02, -s * .30, -L_ * .72, -s * .40, -L_ * .50, -s * .30), ('C', -L_ * .30, -s * .20, -L_ * .10, -s * .22, 0, -s * .10), ('C', s * .05, -s * .02, s * .03, s * .08, -s * .04, s * .08), 'Z'); fs48(c, q(EMBER), lw * 1.1, ink); path(c, ('M', -L_ * 1.0, s * .04), ('L', -s * .02, s * .06), ('L', -s * .02, s * .15), ('L', -L_ * 1.0, s * .15), 'Z'); fs48(c, q('F4EAD8'), lw * .9, ink); [line(c, [(-L_ * (.56 - .11 * i), -s * (.27 - .035 * i)), (-L_ * (.50 - .11 * i), -s * (.14 - .02 * i))], s * .030, q(PAPER)) for i in range(3)]; c.restore()
    if word: text(c, word, x + s * .30, y + s * .80, s * .30, PAPER, stroke=s * .05)
def footwell51(c, lit=.6):
    lgrad(c, 0, 200, 0, 1500, ((0, mt('1C2148', lit), 1), (.7, mt('343C74', lit), 1), (1, mt('232850', lit), 1))); c.paint(); path(c, ('M', -20, 1180), ('L', 760, 1150), ('L', 1100, 860), ('L', 1100, 2000), ('L', -20, 2000), 'Z'); fs48(c, mt('454E8C', lit), 14, mink(lit)); R = random.Random(3); [(oval(c, R.uniform(0, 1080), R.uniform(1230, 1900), R.uniform(3, 8), 3), fillc(c, mt('5E68A8', lit), .8)) for _ in range(60)]
# ---------------- a wheel on ice ----------------
def tire51(c, t, roll=0.0, dash=0.0, lit=.9):
    """Close to the ground: a wheel and its mirror image, and dashed lines for the water that ought to be there."""
    T = TOD51['night']; put = _back51('night'); c.set_source_surface(put, -210, 1020 - 1180); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); ink = mink(lit); q = lambda v: mt(v, lit); Y = 1120; c.rectangle(-300, Y - 100, 1700, 1100); lgrad(c, 0, Y - 100, 0, Y + 560, ((0, T['ice'][0], 1), (.35, T['ice'][1], 1), (1, T['ice'][2], 1))); c.fill()
    def car(g):
        path(g, ('M', -300, Y - 1120), ('L', 1000, Y - 1120), ('C', 1060, Y - 760, 1040, Y - 420, 1010, Y - 230), ('L', 890, Y - 200), ('C', 880, Y - 540, 700, Y - 690, 510, Y - 690), ('C', 310, Y - 690, 130, Y - 540, 120, Y - 200), ('L', -300, Y - 200), 'Z'); fs48(g, q(YEL), 20, ink); path(g, ('M', -300, Y - 420), ('L', 80, Y - 420), ('L', 70, Y - 200), ('L', -300, Y - 200), 'Z'); fillc(g, mix(q(YEL), ink, .28)); g.new_path(); g.arc(505, Y - 292, 292, 0, 7); fs48(g, '1C2036', 22, ink)
        g.save(); g.translate(505, Y - 292); g.rotate(roll); [line(g, [(262 * math.cos(a), 262 * math.sin(a)), (290 * math.cos(a + .05), 290 * math.sin(a + .05))], 15, rgb('3A4066')) for a in [i * math.pi / 13 for i in range(26)]]; g.new_path(); g.arc(0, 0, 168, 0, 7); fs48(g, q('C2CBD8'), 18, ink); [(line(g, [(0, 0), (150 * math.cos(a), 150 * math.sin(a))], 44, ink), line(g, [(0, 0), (150 * math.cos(a), 150 * math.sin(a))], 24, q('8E98B4'))) for a in [i * 2 * math.pi / 5 for i in range(5)]]; g.new_path(); g.arc(0, 0, 44, 0, 7); fs48(g, q('EEF2FF'), 14, ink); g.restore()
        rr(g, 960, Y - 560, 130, 150, 30); fs48(g, mix(q('F6EFD0'), (1, 1, 1), .4), 18, ink)
    c.save(); c.rectangle(-300, Y, 1700, 900); c.clip(); c.push_group(); c.translate(0, 2 * Y); c.scale(1, -1); car(c); c.pop_group_to_source(); c.paint_with_alpha(.46); R = random.Random(5); [line(c, [(x, y), (x + R.uniform(90, 340), y)], R.uniform(3, 8), (1, 1, 1), R.uniform(.15, .55)) for x, y in [((R.uniform(-300, 1300) - t * 900) % 1700 - 400, R.uniform(Y + 14, Y + 420)) for _ in range(20)]]; c.restore(); car(c); spot49(c, 1060, Y - 480, 420, 420, rgb('FFF1C0'), .8)
    if dash > .02:      # the water that is not there
        c.save(); c.set_dash([26, 22], -t * 90); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for m, x0 in ((-1, 300), (1, 720)):
            for i, (w, h) in enumerate(((150, 170), (250, 280), (340, 210))): c.new_path(); c.move_to(x0, Y - 6); c.curve_to(x0 + m * w * .35, Y - h * 1.5, x0 + m * w * .8, Y - h * 1.2, x0 + m * w, Y - 10); c.set_source_rgba(*INK, .8 * dash); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgba(1, 1, 1, dash); c.set_line_width(9); c.stroke()
        c.set_dash([]); c.restore()
# ---------------- from above ----------------
CAR_Y51 = 250      # how long a car is in this picture
STONES51 = ((540, 800, .42, 'y'), (316, 892, .95, 'r'), (398, 662, -1.05, 'y'), (758, 890, -2.5, 'r'), (684, 640, 2.2, 'y'), (590, 1046, 1.45, 'r'), (330, 1560, -.38, 'y'), (756, 1600, 2.85, 'r'))      # where the cars stand at sunrise, in the order in which they came: his is the first one, on the button. Three yellow ones are nearer to it than any red one, so yellow gets three points
def deck51(c, t=0.0, tod='night', cy=800, rings=.12, dy=0.0, a_=1.0, near=True):
    """The bridge from straight above. The middle of the rings lies at 540, cy. dy: how far the camera has moved along."""
    T = TOD51[tod]; c.save(); c.translate(0, dy); X0, X1 = 150, 930; nt = tod == 'night'; c.rectangle(-900, -3600, 3000, 7400); c.set_source_rgb(*rgb(T['valley'][0] if nt else 'A48AB8')); c.fill(); R = random.Random(12); [line(c, [(x, y), (x + R.uniform(20, 90), y)], R.uniform(3, 7), rgb(T['glint']), R.uniform(.10, .40)) for x, y in [((R.uniform(-900, 2100) + 9 * math.sin(t + i)), R.uniform(-3500, 3700)) for i in range(420)] if x < X0 - 100 or x > X1 + 10]
    c.rectangle(X0, -3600, X1 - X0, 7400); lgrad(c, X0, 0, X1, 0, ((0, '2C3C90' if nt else 'D8E4FF', 1), (.5, '3C52B0' if nt else 'F4F8FF', 1), (1, '27367F' if nt else 'CBDAFB', 1))); c.fill(); c.save(); c.rectangle(X0, -3600, X1 - X0, 7400); c.clip()
    if rings > .004: [(c.new_path(), c.arc(540, cy, R_, 0, 7), fillc(c, col, rings)) for R_, col in ((372, '2E6BD8'), (254, 'F6FAFF'), (134, 'E2364A'), (46, 'F6FAFF'))]; line(c, [(X0, cy), (X1, cy)], 7, rgb('28365E'), rings * .75); line(c, [(540, cy - 372), (540, 3700)], 7, rgb('28365E'), rings * .75); line(c, [(X0, cy + 1560), (X1, cy + 1560)], 24, rgb('E2364A'), rings)
    R = random.Random(8); [(c.new_path(), c.arc(R.uniform(X0, X1), R.uniform(-1400, 3400), R.uniform(2, 5), 0, 7), fillc(c, (1, 1, 1), .16 if nt else .75)) for _ in range(620)]; [line(c, [(x, y), (x + R.uniform(-26, 26), y + R.uniform(120, 420))], R.uniform(2, 5), (1, 1, 1), R.uniform(.05, .18) * (1 if nt else 2.4)) for x, y in [(R.uniform(X0, X1), R.uniform(-1400, 3300)) for _ in range(60)]]; c.restore()
    st, sd, ik = rgb(T['steel']), rgb(T['steeld']), rgb('0A1032') if nt else rgb('3A2040')
    for m, X in ((-1, X0 - 34), (1, X1 + 34)):
        line(c, [(X, -3600), (X, 3700)], 74, ik); line(c, [(X, -3600), (X, 3700)], 54, st); line(c, [(X - 14, -3600), (X - 14, 3700)], 9, rgb(T['steell']), .8); [(c.new_path(), c.arc(X, y, 15, 0, 7), fs48(c, sd, 6, ik)) for y in range(-3500, 3700, 140)]
    if nt: [spot49(c, X, y, 210, 210, WARM51, .42) for X in (X0 + 6, X1 - 6) for y in range(-3180, 3700, 840)]
    c.restore()
# ---------------- from the side ----------------
def sideb51(c, t, cam=0.0, tod='night', y=1190, moon_=True, lamps=1.0, gap=460, front=True, over=None, rings=0.0):
    """The bridge from the side. y: where the wheels stand; cam: how far the camera has moved along. over(c): what stands on the ice."""
    T = TOD51[tod]; nt = tod == 'night'; c.set_source_surface(_back51(tod), -210 - (cam * .03) % 200, 980 - 1180); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); (moon(c, 210, 420, 50) if moon_ and nt else None); (sun_(c, 540, 930, 80, t, 1.0) if not nt else None)
    c.rectangle(-300, 980, 1700, 1000); lgrad(c, 0, 980, 0, 1700, ((0, T['valley'][0], 1), (1, T['valley'][1], 1))); c.fill(); st, sd, ik, tp = rgb(T['steel']), rgb(T['steeld']), rgb('0A1032') if nt else rgb('3A2040'), rgb(T['steell']); st2, sd2 = mix(st, rgb(T['sky'][2][0]), .30), mix(sd, rgb(T['sky'][2][0]), .30); y1, yt = y - 74, 470
    def bar(A, B, w, col, hi=None): line(c, [A, B], w + 13, ik); line(c, [A, B], w, col); (line(c, [(A[0], A[1] - w * .28), (B[0], B[1] - w * .28)], w * .16, hi, .8) if hi else None)
    n0 = int(cam // gap) - 2
    for i in range(n0, n0 + 6): x = i * gap - cam; a, b = (y1, yt) if i % 2 else (yt, y1); bar((x, a), (x + gap, b), 22, sd2)
    bar((-300, yt), (1400, yt), 36, st2, tp)
    for i in range(n0, n0 + 6):
        x = i * gap - cam; bar((x, y1), (x, yt), 34, st2)
        if i % 2 == 0 and lamps > .02: spot49(c, x, yt + 190, 190, 190, WARM51, .8 * lamps); oval(c, x, yt + 190, 18, 24); fillc(c, 'FFF4D0', lamps)
    bar((-300, y1 - 92), (1400, y1 - 92), 14, sd2)
    dk = lambda: c.rectangle(-300, y1, 1700, 150); dk(); lgrad(c, 0, y1, 0, y1 + 150, ((0, T['ice'][0], 1), (1, T['ice'][1], 1))); c.fill()
    if rings > .01: c.save(); dk(); c.clip(); [(oval(c, 1500 - cam, y1 + 60, w, w * .16), fillc(c, col, rings)) for w, col in ((900, '2E6BD8'), (620, 'F6FAFF'), (330, 'E2364A'), (110, 'F6FAFF'))]; c.restore()
    c.save(); dk(); c.clip(); R = random.Random(6); [line(c, [(x, yy), (x + R.uniform(60, 260), yy)], R.uniform(3, 6), (1, 1, 1), R.uniform(.12, .45)) for x, yy in [((R.uniform(0, 1900) - cam) % 1900 - 400, R.uniform(y1 + 12, y1 + 140)) for _ in range(20)]]; c.restore()
    if over: over(c)
    c.rectangle(-300, y1 + 150, 1700, 86); fs48(c, st, 14, ik); line(c, [(-300, y1 + 168), (1400, y1 + 168)], 9, tp, .8); [(c.new_path(), c.arc((i * 92 - cam) % 1840 - 380, y1 + 200, 10, 0, 7), fillc(c, sd)) for i in range(20)]
    c.rectangle(-300, y1 + 243, 1700, 1000); lgrad(c, 0, y1 + 243, 0, y1 + 760, ((0, T['valley'][0], 1), (1, T['valley'][1], 1))); c.fill(); R = random.Random(16); [line(c, [(x - w, yy), (x + w, yy)], 4 + (yy - y1) * .004, rgb(T['glint']), R.uniform(.10, .42)) for x, yy, w in [((R.uniform(0, 1500) - cam * .25) % 1500 - 200, R.uniform(y1 + 262, y1 + 880), R.uniform(20, 110)) for _ in range(44)]]
def wide51(c, t, x=0.0, tod='night', y=1090, light=1.0, extra=None):
    """The whole bridge from far away, over a river that shows it again. x: 0 to 1, where his car is."""
    T = TOD51[tod]; nt = tod == 'night'; c.set_source_surface(_back51(tod), -210, y + 40 - 1180); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); (moon(c, 800, 420, 62) if nt else None); ik, st = rgb('0A1032') if nt else rgb('3A2040'), rgb(T['steel']); W0 = y + 210
    def span(g):
        for x0, x1 in ((-120, 330), (330, 780), (780, 1230)):
            for i in range(9): u = x0 + (x1 - x0) * i / 9; w = (x1 - x0) / 9; hh = lambda v: 150 - 70 * ((v - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2; line(g, [(u, y - hh(u)), (u + w, y - hh(u + w))], 9, st); line(g, [(u, y), (u, y - hh(u))], 5, st); line(g, [(u, y if i % 2 else y - hh(u)), (u + w, y - hh(u + w) if i % 2 else y)], 4, st, .9)
        g.rectangle(-140, y - 8, 1400, 20); fillc(g, mix(st, (1, 1, 1), .25)); [(poly(g, [(X - 22, y + 12), (X + 22, y + 12), (X + 34, W0 + 20), (X - 34, W0 + 20)]), fillc(g, mix(st, ik, .45))) for X in (330, 780)]
        [spot49(g, X, y - 70, 34, 34, WARM51, .8) for X in range(-60, 1200, 150)]
    c.rectangle(-300, W0, 1700, 1200); lgrad(c, 0, W0, 0, W0 + 640, ((0, T['valley'][0], 1), (1, T['valley'][1], 1))); c.fill(); c.save(); c.rectangle(-300, W0, 1700, 900); c.clip(); c.push_group(); c.translate(0, 2 * W0); c.scale(1, -1); span(c); c.pop_group_to_source(); c.paint_with_alpha(.32); (spot49(c, 800, W0 + 330, 90, 420, rgb('DCE6FF'), .7) if nt else None); R = random.Random(3); [line(c, [(a - w, b), (a + w, b)], 4, rgb(T['glint']), R.uniform(.1, .5)) for a, b, w in [(R.uniform(0, 1080) + 12 * math.sin(t + i), R.uniform(W0 + 14, W0 + 560), R.uniform(16, 80)) for i in range(50)]]; c.restore(); span(c)
    X = lerp(-60, 1140, x); spot49(c, X + 54, y - 18, 130, 44, rgb('FFF1C0'), .9 * light); side51(c, X, y - 6, 74, 'hatch', 'y', t, .95, handle=True); Z = 880; spot49(c, Z, y - 26, 76, 76, rgb('FF9A2E'), .9 * light); spot49(c, Z, y - 26, 30, 30, rgb('FFE9B0'), light)
    if extra: extra(c)
# ---------------- why a bridge freezes first ----------------
def cut51(c, t, u, cold=1.0, warm=1.0, ice=1.0, car=None, day=0.0):
    """The road and the bridge, cut through. Left the ground, which is still warm; right only air."""
    lgrad(c, 0, 0, 0, 1300, ((0, '0C1444', 1), (.6, '24388E', 1), (1, '3A56B8', 1))); c.paint(); Y = 860; X = 500; path(c, ('M', -40, Y + 40), ('L', X + 20, Y + 40), ('C', X - 10, Y + 160, X + 30, Y + 300, X - 40, Y + 420), ('C', X - 70, Y + 620, X - 40, Y + 900, X - 60, 2000), ('L', -40, 2000), 'Z'); lgrad(c, 0, Y, 0, Y + 700, ((0, 'A8653C', 1), (1, '5E3426', 1))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(15); c.stroke(); R = random.Random(5); [(oval(c, R.uniform(20, X - 90), R.uniform(Y + 110, Y + 800), R.uniform(10, 26), R.uniform(7, 16)), fillc(c, '7E4A30')) for _ in range(26)]
    rr(c, X + 40, Y + 86, 700, 70, 6); fs48(c, '4A5EAA', 13); [line(c, [(X + 70 + 110 * i, Y + 156), (X + 125 + 110 * i, Y + 250), (X + 180 + 110 * i, Y + 156)], 20, INK) or line(c, [(X + 70 + 110 * i, Y + 156), (X + 125 + 110 * i, Y + 250), (X + 180 + 110 * i, Y + 156)], 9, rgb('6E86D6')) for i in range(6)]; line(c, [(X + 40, Y + 252), (1140, Y + 252)], 24, INK); line(c, [(X + 40, Y + 252), (1140, Y + 252)], 12, rgb('6E86D6'))
    rr(c, -60, Y, 1240, 86, 8); fs48(c, '39406E', 15); [line(c, [(x, Y + 20), (x + 60, Y + 20)], 9, rgb('F2D25A')) for x in range(-20, 480, 110)]
    if ice > .02: w = 640 * ice; c.save(); c.rectangle(X + 30, Y - 60, w, 100); c.clip(); path(c, ('M', X + 30, Y - 2), ('C', X + 200, Y - 30, X + 420, Y - 18, 1160, Y - 24), ('L', 1160, Y + 16), ('L', X + 30, Y + 16), 'Z'); fs48(c, 'CFE6FF', 11); c.restore()
    for i in range(4):      # the ground gives warmth back
        k = (t * .55 + i * .25) % 1; x = 90 + 105 * i; yy = lerp(Y + 330, Y + 130, k); a = math.sin(math.pi * k) * warm; P = [(x + 14 * math.sin(v * 2.2 + t * 4), yy + 26 * v) for v in range(5)]; line(c, P, 22, INK, a); line(c, P, 11, rgb('FF9A3E'), a); poly(c, [(P[0][0] - 24, P[0][1] + 6), (P[0][0], P[0][1] - 30), (P[0][0] + 24, P[0][1] + 6)]); fs48(c, 'FF9A3E', 7) if a > .5 else None
    for m, y0 in ((1, Y - 330), (-1, Y + 560)):      # and here there is cold air on both sides
        for i in range(4):
            k = (t * .7 + i * .25) % 1; x = X + 130 + 128 * i; yy = y0 + m * 190 * k; a = math.sin(math.pi * k) * cold
            if a > .04: line(c, [(x, yy - m * 74), (x, yy)], 26, INK, a); line(c, [(x, yy - m * 74), (x, yy)], 13, rgb('8FDCFF'), a); poly(c, [(x - 30, yy - m * 6), (x, yy + m * 34), (x + 30, yy - m * 6)]); c.set_source_rgba(*INK, a); c.set_line_width(14); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); fillc(c, '8FDCFF', a)
    [(text(c, a, x, y, 50, rgb(k), stroke=11), None) for a, x, y, k, on_ in (('WARM GROUND', 236, Y + 420, 'FFC08A', warm), ('COLD AIR', X + 330, Y - 370, 'BFEBFF', cold), ('COLD AIR', X + 330, Y + 640, 'BFEBFF', cold)) if on_ > .3]
    if car is not None: side51(c, car, Y - (6 if car < X else 26 * min(1, ice + .2)), 320, 'hatch', 'y', t, 1.0, him=dict(mood='happy' if car < X else 'shock', look=(.7, 0)), beams=.8)
def score51(c, x, y, s, red=2, yel=3, lit=1.0, t=0.0, k=1.0):
    """A scoreboard for two teams of cars."""
    if k <= .02: return
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s * k, s * k); rr(c, -1.0, -.36, 2.0, .72, .06); fs48(c, q('7A4E30'), .035, ink); [line(c, [(-.94, v), (.94, v)], .012, q('5E3A24')) for v in (-.13, .10)]
    for i, (n, col, v) in enumerate((('RED', REDC, red), ('YELLOW', YEL, yel))): Y = -.155 + .31 * i; rr(c, -.90, Y - .12, 1.10, .24, .04); fs48(c, q(col), .024, ink); text(c, n, -.35, Y + .070, .20, q('FFFFFF') if i == 0 else ink); rr(c, .34, Y - .125, .34, .25, .03); fs48(c, q('FFF8E4'), .022, ink); text(c, str(v), .51, Y + .080, .24, ink); line(c, [(.42, Y - .125), (.42, Y - .165)], .018, ink); line(c, [(.60, Y - .125), (.60, Y - .165)], .018, ink)
    c.restore()
def list51(c, x, y, s, k=(1, 1, 1), hl=-1, t=0.0, rot=-.02, head_=(1.0, 1.0), stamp=9.0):
    """The government's list for a car in winter. k: how far each line is written; head_: the same for the two lines at the top; stamp: seconds since the stamp came down."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.save(); c.translate(.03, .04); rr(c, -.5, -.64, 1.0, 1.30, .03); c.restore(); fillc(c, (0, 0, .06), .35); rr(c, -.5, -.64, 1.0, 1.30, .03); fs48(c, 'FFF9EA', .022); rr(c, -.14, -.71, .28, .11, .03); fs48(c, 'AEB6CE', .020); n = lambda w, q: w[:int(clamp(q) * len(w) + .5)]; text(c, n('KEEP IN YOUR CAR', head_[0]), -.40, -.44, .104, INK, align='l'); text(c, n('IN WINTER', head_[1]), -.205, -.325, .104, rgb('3E6BD0'), align='l'); line(c, [(-.42, -.275), (.42, -.275)], .010, rgb('3E6BD0'))
    for i, w in enumerate(('A SHOVEL', 'A BLANKET', 'A BROOM')):
        Y = -.10 + .22 * i
        if hl == i: rr(c, -.45, Y - .125, .90, .185, .03); fillc(c, 'FFE27A', min(1, k[i] * 2))
        rr(c, -.40, Y - .075, .10, .10, .015); fs48(c, 'FFFFFF', .012); text(c, n(w, k[i] * 1.5), -.24, Y + .015, .125, INK, align='l'); tick_(c, -.345, Y - .030, .062, max(0, k[i] - .45) * .5) if k[i] > .45 else None
    if stamp > 0: z = 1 + 1.6 * (1 - clamp(stamp / .10)) ** 2; c.save(); c.translate(.17, .535); c.rotate(-.07); c.scale(z, z); rr(c, -.27, -.072, .54, .144, .03); c.set_source_rgba(.85, .20, .24, .92); c.set_line_width(.017); c.stroke(); text(c, 'NHTSA.GOV', 0, .036, .098, rgb('D8343E')); c.restore()
    c.restore()
def shovel51(c, x, y, s, rot=0.0, lit=1.0):
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); line(c, [(0, .12), (0, -.44)], .085, ink); line(c, [(0, .12), (0, -.44)], .045, q('C98A52')); path(c, ('M', -.10, -.44), ('L', .10, -.44), ('C', .16, -.44, .16, -.60, .08, -.60), ('L', -.08, -.60), ('C', -.16, -.60, -.16, -.44, -.10, -.44), 'Z'); c.set_source_rgb(*ink); c.set_line_width(.095); c.stroke_preserve(); c.set_source_rgb(*q('E8643C')); c.set_line_width(.05); c.stroke(); path(c, ('M', -.24, .08), ('L', .24, .08), ('C', .27, .30, .25, .48, .20, .58), ('L', -.20, .58), ('C', -.25, .48, -.27, .30, -.24, .08), 'Z'); fs48(c, q('4E9ADE'), .035, ink); [line(c, [(u, .18), (u, .48)], .020, mix(q('4E9ADE'), ink, .3)) for u in (-.11, 0, .11)]; c.restore()
def blanket51(c, x, y, s, lit=1.0):
    ink = mink(lit)
    for i in (2, 1, 0): b = lambda: rr(c, x - s * .46, y - s * .16 - s * .19 * i, s * .92, s * .22, s * .09); plaid51(c, b, 'D8483E', '6A1C2C', s * .17, s * .030, lit, (x - s * .5, y - s * .7, x + s * .5, y + s * .2))
def bare51(c, x, y, s, t, on=1.0, face=-1, lit=1.0):
    """Somebody in a long coat, barefoot on the ice, with a lantern. He looks at the cars that come."""
    K, G = (.05, .07, .19), rgb('FFE2A0'); oval(c, x, y, s * .30, s * .035); fillc(c, (0, 0, .05), .4); [(oval(c, x + m * s * .078, y - s * .010, s * .060, s * .027), fs48(c, mix(rgb('FFD9A8'), K, .20), s * .008, K)) for m in (-1, 1)]; path(c, ('M', x - s * .09, y - s * .78), ('C', x - s * .18, y - s * .74, x - s * .17, y - s * .5, x - s * .21, y - s * .06), ('L', x + s * .21, y - s * .06), ('C', x + s * .17, y - s * .5, x + s * .18, y - s * .74, x + s * .09, y - s * .78), 'Z'); fs48(c, K, s * .013, G); line(c, [(x, y - s * .74), (x, y - s * .07)], s * .010, G, .5); hx, hy = x + face * s * .06, y - s * .90; A = [(x + face * s * .10, y - s * .70), (x + face * s * .26, y - s * .74), (hx + face * s * .02, hy + s * .02)]; line(c, A, s * .085, G); line(c, A, s * .068, K); f = on * (.92 + .08 * noise(t * 1.7)); spot49(c, hx, hy, s * .62, s * .62, rgb('FF9A2E'), .75 * f); spot49(c, hx, hy, s * .30, s * .30, PORCH, f); lamp46(c, hx, hy + s * .11, s * .20, t, on * .55); return hx, hy
def toes51(c, x, y, r, lit=.95, wig=0.0, skin=None):
    """A bare foot from the side, toes to the left, and one can count them. x, y: the tip of the big toe on the ground; r: about half the height."""
    ink = mink(lit); q = mt(skin or 'E9EDFF', lit); sh_ = mt('BFC8F0', lit); lw = r * .13; c.save(); c.translate(x, y); c.scale(r, r); lw = .13; c.set_line_join(cairo.LINE_JOIN_ROUND); path(c, ('M', .62, -.06), ('C', .60, -.62, 1.10, -.98, 1.62, -1.30), ('C', 1.84, -1.46, 1.92, -1.9, 1.92, -2.6), ('L', 2.86, -2.6), ('C', 2.86, -1.8, 2.98, -1.2, 3.02, -.62), ('C', 3.04, -.10, 2.86, .0, 2.5, .0), ('C', 2.1, .0, 1.9, -.16, 1.55, -.14), ('C', 1.2, -.12, 1.0, 0, .62, -.06), 'Z'); fs48(c, q, lw, ink); c.new_path(); c.arc(2.48, -1.42, .17, 2.2, 5.6); st48(c, sh_, .09)
    for i in (4, 3, 2, 1, 0): R_ = (.30, .215, .20, .185, .17)[i]; X = (.30, .60, .84, 1.05, 1.24)[i]; Y = (-.28, -.46, -.55, -.62, -.68)[i] - .10 * max(0, math.sin(wig * 9 + i * 1.2)) * (wig > 0); oval(c, X, Y, R_ * 1.18, R_, -.10); fs48(c, q, .10, ink)
    oval(c, .10, -.36 - .10 * max(0, math.sin(wig * 9)) * (wig > 0), .10, .085, -.5); fs48(c, mt('FFFFFF', lit), .045, ink); c.restore()
