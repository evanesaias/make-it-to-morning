"""Dusty Disasters DL06: the Crash at Crush, 1896, held like a meeting. Timeline, helpers and set pieces: two engines, wagons, raised hands, motion cards, a valley full of hats. The frame is a boiler plate with rivets; it bursts when the boilers do."""
import sys, re
import widescreen
from dd_kit import *
import dd_kit as K
import script_ddl06 as SCR
G = .10
HOLD = dict(open1=.55, open2=.45, open3=.60, open4=1.5, one1=.70, one2=.55, one3=.50, one4=.60, one5=.65, one6=1.1, two1=.70, two2=.55, two3=.75, two4=.55, two5=.70, two6=1.0, two7=1.3, thr1=.65, thr2=.60, thr3=.60, thr4=.55, thr5=.85, thr6=.80, thr7=1.0,
 fou1=.65, fou2=.60, fou3=.70, fou4=.60, fou5=.60, fou6=1.4, fiv1=1.1, fiv2=.50, fiv3=.45, fiv4=1.1, fiv5=.55, fiv6=.20, bar1=.75, fiv7=1.0, cra1=4.3, cra2=.25, dmn1=2.9, cra3=1.6,
 aft1=.20, mil1=1.2, aft2=.55, aft3=1.5, aft4=1.0, aft5=1.1, aft6=.55, aft7=.20, dea1=.55, aft8=.90, aft9=1.5, six1=.60, six2=.75, six3=.80, six4=.90, six5=1.2, sev1=.60, sev2=.65, sev3=.80, sev4=.90, sev5=1.4, end1=.70, end2=1.0, end3=.70, end4=5.6)
GAP = dict(open1=.25, one1=.45, two1=.50, thr1=.50, fou1=.50, fiv1=.55, aft1=.5, aft4=.35, six1=.60, sev1=.55, end1=.60, bar1=.20, dmn1=.20, mil1=.25, dea1=.20)
PLAN = [(k, GAP.get(k, G), HOLD[k]) for k, _, _ in SCR.LINES]
L, TOTAL = timeline('ddl06', PLAN, .06); TOTAL = round(TOTAL * 12) / 12
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
def A(key, word, n=1):
    """When the n-th `word` of a line is spoken."""
    q = [a for w, a, _ in L[key].words if norm(w) == norm(word)]; assert len(q) >= n, (key, word, [w for w, _, _ in L[key].words]); return q[n - 1]
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
NOW = [0.0]
def since(key, word=None, n=1): return NOW[0] - (A(key, word, n) if word else S0(key))
def on(key, word=None, d=.30, n=1, lead=.08): return ease((since(key, word, n) + lead) / d)
def popin(key, word=None, d=.30, n=1, lead=.08): return max(0.001, out_back((since(key, word, n) + lead) / d, 2)) if since(key, word, n) + lead > 0 else 0
HIT = S1('cra1') + 2.2                 # the engines meet
BOOM = A('dmn1', 'exploded') + .50     # the boilers burst
class At:
    def __init__(s, c, x, y, z=1.0, rot=0, flip=False): s.a = (c, x, y, max(.01, z), rot, flip)
    def __enter__(s): c, x, y, z, r, f = s.a; c.save(); c.translate(x, y); c.rotate(r); c.scale(-z if f else z, z); return c
    def __exit__(s, *a): s.a[0].restore()
class Clip:
    def __init__(s, c, x0, y0, x1, y1): s.c, s.b = c, (x0, y0, x1 - x0, y1 - y0)
    def __enter__(s): s.c.save(); s.c.new_path(); s.c.rectangle(*s.b); s.c.clip()
    def __exit__(s, *a): s.c.restore()
def light(c, x, y, r, col=rgb('FFE9A8'), a=.6): g = cairo.RadialGradient(x, y, 4, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
def dim(c, a, col=(.08, .09, .14)): c.set_source_rgba(*col, a); c.rectangle(0, 0, W, H); c.fill()
def flat(c, pts, col, a=1): c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgba(*col, a); c.fill()
def tag(c, s, x, y, size, paper=CREAM, col=NAVY, rot=0, k=1.0, **o):
    if k > .02:
        with At(c, x, y, min(1.15, k), rot): label(c, s, 0, 0, size, paper, col, **o)
sin, cos, pi = math.sin, math.cos, math.pi

# ---------- colours ----------
GREEN, GREEN2, RED, RED2 = rgb('2F7D57'), rgb('1F5A3E'), rgb('CC3A2C'), rgb('93281F'); IRON, IRON2, STEEL, RUST = rgb('38454C'), rgb('262F36'), rgb('97A3A8'), rgb('B4562E')
SKY, SKY2, GRASS, GRASS2, GRASS3, EARTH = rgb('CFE3DC'), rgb('A9CFC9'), rgb('D9BE6B'), rgb('C4A24E'), rgb('A58A41'), rgb('A8763F'); WOOD, WOOD2, WOOD3 = rgb('B98654'), rgb('8A5E37'), rgb('5E3D23')
SAGE, SAGE2, PLUM, BLUE, ROSE, TEAL, LEMON, SMOKE = rgb('9DB09A'), rgb('7C937D'), rgb('6F4560'), rgb('4A7FA5'), rgb('E3A08F'), rgb('2E7C7A'), rgb('F6D54A'), rgb('E9E4D8')

# ---------- the frame: a boiler plate with rivets, that bursts ----------
_plates = {}
def _plate(kind):
    if kind in _plates: return _plates[kind]
    s, x = surface(W, H, True); burst = kind; r = random.Random(3); m = 40
    def ring(m, amp, col, sh, seed):
        g = random.Random(seed); n = 22; P = [(lerp(m, W - m, i / n), m) for i in range(n)] + [(W - m, lerp(m, H - m, i / 12)) for i in range(12)] + [(lerp(W - m, m, i / n), H - m) for i in range(n)] + [(m, lerp(H - m, m, i / 12)) for i in range(12)]; Q = []
        for a, b in P:
            j = amp * g.uniform(-1, 1); e = 0
            if burst: e = 30 * g.uniform(-1, 1) * (1 if b < H * .55 else .35)
            Q.append((a + (j + e) * (1 if a in (m, W - m) else 0), b + (j + e) * (1 if b in (m, H - m) else 0)))
        def path(): x.new_path(); x.rectangle(-60, -60, W + 120, H + 120); x.move_to(*Q[0]); [x.line_to(*p) for p in Q[1:]]; x.close_path()
        x.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        for a, k in SHADOW + [(.08, 2.3)]: x.save(); x.translate(8 * sh * k, 12 * sh * k); path(); x.set_source_rgba(.06, .04, .03, a); x.fill(); x.restore()
        path(); x.set_source_rgb(*col); x.fill(); x.set_line_width(3); x.new_path(); x.move_to(*Q[0]); [x.line_to(*p) for p in Q[1:]]; x.close_path(); x.set_source_rgba(1, 1, 1, .20); x.stroke()
    ring(54, 3, RUST, 1.5, 4); ring(38, 2, IRON, 1.2, 5)
    if burst: [cut(x, p, RUST, sh=.8, sd=2) for p in ([(1180, -20), (1236, -20), (1216, 60), (1250, 118), (1196, 70)], [(420, -20), (460, -20), (452, 44), (424, 92), (418, 40)], [(W + 20, 330), (W + 20, 372), (W - 60, 366), (W - 104, 392), (W - 52, 338)])]
    R = [(lerp(30, W - 30, i / 30), 19) for i in range(31)] + [(lerp(30, W - 30, i / 30), H - 19) for i in range(31)] + [(19, lerp(19, H - 19, i / 17)) for i in range(1, 17)] + [(W - 19, lerp(19, H - 19, i / 17)) for i in range(1, 17)]
    for i, (a, b) in enumerate(R):
        if burst and (r.random() < (.62 if b < H * .6 else .22)): dot(x, a, b, 7, INKY); continue
        dot(x, a + 2, b + 3, 9, (0, 0, 0), .35); dot(x, a, b, 9, shade(IRON, -.18)); dot(x, a - 2.5, b - 3, 3.5, shade(IRON, -.55))
    s.flush(); _plates[kind] = s; return s
def stage_plate(c, **k): c.set_source_surface(_plate(NOW[0] >= BOOM)); c.paint()
K.stage = stage_plate; FRAME = {}

# ---------- engines and wagons ----------
def wheel(c, x, y, r, col, ph, spokes=10, rim=INKY):
    disc(c, x, y, r, rim, 26, sh=.6); disc(c, x, y, r * .84, shade(col, .1), 24, sh=0, edge=0)
    disc(c, x, y, r * .72, shade(rim, -.05), 22, sh=0, edge=0); [line(c, [(x, y), (x + cos(ph + 2 * pi * i / spokes) * r * .78, y + sin(ph + 2 * pi * i / spokes) * r * .78)], r * .11, col) for i in range(spokes)]; disc(c, x, y, r * .22, col, 10, sh=.2)
def wagon(c, x, y, ad, col, flip=False, w=300, people=0, t=0):
    """A box car with an advertisement. x is its middle, y the rail."""
    [disc(c, x + a, y - 24, 24, INKY, 14, sh=.4) or disc(c, x + a, y - 24, 9, STEEL, 9, sh=0) for a in (-w * .36, -w * .22, w * .22, w * .36)]; slab(c, x - w * .5 - 12, y - 58, x + w * .5 + 12, y - 42, IRON2, sh=.4, sd=2)
    if people:
        for i in range(people): X = x - w * .42 + w * .84 * (i + .5) / people; speck(c, X, y - 232 - 3 * abs(sin(t * 5 + i)), 17, i * 7 + int(abs(ad.__hash__()) % 5), body=True)
    slab(c, x - w * .5, y - 205, x + w * .5, y - 56, col, sh=.9, sd=3); slab(c, x - w * .5 - 8, y - 218, x + w * .5 + 8, y - 200, shade(col, .3), sh=.5, sd=4)
    if ad:
        q = min(62, 62 * (w - 52) / width(ad, 62)); slab(c, x - w * .44, y - 178, x + w * .44, y - 84, CREAM, sh=.3, sd=5); c.save(); c.translate(x, y - 131 + q * .38); c.scale(-1 if flip else 1, 1); ink(c, ad, 0, 0, q, shade(col, .25)); c.restore()
ADS = ('CIRCUS', 'STATE FAIR', 'HOTEL', 'CIRCUS', 'EXCURSIONS', 'HOTEL')
def loco(c, x, y, s, kind='g', ph=0.0, t=0, left=False, cars=0, smoke=1.0, v=0.0, crew=0, rot=0, ads=ADS, trim=True, num=True, tender=True, light_=False, plain=None, riders=0, lamp=0):
    """One of the two engines, seen from the side. x: under the middle of the engine, y: the rail. ph: how far the wheels have turned. v: how far the smoke blows back (0 to 1)."""
    A_, B_ = plain or ((GREEN, RED) if kind == 'g' else (RED, GREEN)); D_ = shade(A_, .25)
    with At(c, x, y, s, rot, left):
        if smoke:
            for i in range(9):
                q = (t * (.35 + .5 * v) + i / 9) % 1; r = (22 + 66 * q) * min(1.0, .4 + smoke * .6); a = 1 if q < .8 else (1 - q) / .2
                disc(c, 285 - 560 * q * v * (.4 + .6 * q) + 14 * sin(i * 2.1 + q * 5), -352 - 190 * q ** .8 * (1.2 - .7 * v), max(3, r * a), shade(SMOKE, .05 + .12 * (i % 3)), 13, sh=.5, sd=i)
        for i in range(cars): wagon(c, -770 - 330 * i, 0, ads[i % len(ads)], (A_, PLUM, MUST, TEAL, RUST, BLUE)[i % 6] if plain is None else (WOOD2, PLUM, TEAL)[i % 3], left, people=riders, t=t + i)
        if cars or tender: line(c, [(-600, -48), (-250, -48)], 12, INKY)
        if tender:
            [disc(c, a, -32, 32, INKY, 16, sh=.4) or disc(c, a, -32, 20, B_, 12, sh=0, edge=0) or disc(c, a, -32, 7, INKY, 8, sh=0, edge=0) for a in (-545, -472, -392, -320)]; cut(c, [(-580, -210), (-540, -236), (-480, -222), (-430, -244), (-360, -224), (-300, -210)], INKY, sh=.4, sd=1); slab(c, -585, -205, -292, -62, A_, sh=.9, sd=2); slab(c, -570, -190, -307, -78, D_, sh=0, edge=0, sd=3); slab(c, -562, -182, -315, -86, A_, sh=0, edge=0, sd=4)
        if num and tender: c.save(); c.translate(-438, -101); c.scale(-1 if left else 1, 1); ink(c, '999' if kind == 'g' else '1001', 0, 0, 84, CREAM); c.restore()
        # the back of the running gear
        slab(c, -262, -92, 330, -70, IRON2, sh=.6, sd=5)
        if crew:
            for i in range(crew):
                face(c, -196 + 40 * i - 20 * (crew - 1), -262, 34, SKINS[(1, 0)[i % 2]], hair='short', haircol=BROWN, hat='cap', hatcol=BLUE if i else NAVY, look=(.7, 0), mouth='flat')
        cab = [(-272, -88), (-272, -322), (-120, -322), (-120, -88)]; c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        slab(c, -272, -210, -116, -84, A_, sh=.8, sd=6); [slab(c, a, -322, b, -200, A_, sh=.5, sd=7) for a, b in ((-272, -248), (-140, -116))]; slab(c, -272, -326, -116, -302, A_, sh=.4, sd=8); c.restore()
        cut(c, [(-304, -318), (-286, -350), (-108, -350), (-90, -318)], D_, sh=.9, sd=9)
        # boiler
        slab(c, -124, -238, 262, -108, A_, sh=1.0, sd=10); slab(c, -124, -238, 262, -214, shade(A_, -.22), sh=0, edge=0, sd=11); slab(c, -124, -134, 262, -108, D_, sh=0, edge=0, sd=11)
        if trim: [slab(c, a, -240, a + 14, -106, B_, sh=.2, sd=12) for a in (-104, 20, 146)]
        slab(c, 250, -246, 334, -100, IRON2, sh=.7, sd=13)
        cut(c, [(262, -240), (262, -318), (240, -352), (252, -372), (324, -372), (336, -352), (312, -318), (312, -240)], IRON2, sh=.8, sd=14); slab(c, 238, -362, 338, -348, B_, sh=.3, sd=15)
        for a, w in ((-52, 58), (92, 50)): cut(c, [(a - w * .6, -236), (a - w * .5, -272), (a - w * .28, -292), (a + w * .28, -292), (a + w * .5, -272), (a + w * .6, -236)], MUST, sh=.6, sd=16); slab(c, a - w * .7, -246, a + w * .7, -232, shade(MUST, .2), sh=.3, sd=17)
        cut(c, [(186, -240), (180, -262), (190, -282), (204, -282), (214, -262), (208, -240)], MUST, sh=.5, sd=18)
        slab(c, 318, -296, 366, -246, MUST, sh=.6, sd=19); disc(c, 366, -271, 20, LEMON if lamp or light_ else CREAM, 12, sh=.3)
        cut(c, [(330, -80), (452, -8), (330, -8)], B_, sh=.8, sd=20); [line(c, [(338, -72 + 15 * i), (440 - 16 * (3 - i), -12)], 5, D_, .7) for i in range(4)]; slab(c, 316, -104, 344, -62, RED2 if kind == 'r' else GREEN2, sh=.4, sd=21)
        # wheels
        for a in (196, 276): wheel(c, a, -37, 37, B_, ph * 2.1, 6)
        for a in (-150, 30): wheel(c, a, -80, 80, B_, ph, 12)
        slab(c, 196, -112, 296, -64, IRON, sh=.7, sd=22); slab(c, 196, -112, 296, -100, STEEL, sh=0, edge=0, sd=23); px, py = cos(ph) * 40, sin(ph) * 40; strip(c, -150 + px, -80 + py, 30 + px, -80 + py, 15, STEEL, sh=.5); strip(c, 30 + px, -80 + py, 196 + px * .5, -88, 14, STEEL, sh=.5); [pin(c, a + px, -80 + py, 8) for a in (-150, 30)]
def rail(c, y, x0=-60, x1=None, z=1.0, ties=True, off=0.0):
    """Track seen from the side."""
    x1 = x1 or W + 60; g = 74 * z; slab(c, x0, y + 14 * z, x1, y + 46 * z, shade(EARTH, -.12), sh=.4, sd=2)
    if ties: [slab(c, a, y + 8 * z, a + 40 * z, y + 26 * z, WOOD3, sh=.4, sd=int(i) % 5) for i in range(int((x1 - x0) / g) + 2) for a in (x0 + i * g + (off % g) - g,) if x0 <= a <= x1 - 20]
    slab(c, x0, y, x1, y + 11 * z, STEEL, sh=.6, jit=.6, sd=3)

# ---------- people ----------
WHO = dict(crush=dict(coat=MUST, legs=rgb('8A6A2E'), shirt=WHITE, tie=TEAL, hair='side', haircol=rgb('5A3A22'), tash=True, skin=SKINS[0]), hanr=dict(coat=rgb('4F6272'), legs=rgb('3A4854'), shirt=ROSE, hair='rim', haircol=rgb('D8D2C6'), beard=True, hat='flat', hatcol=rgb('6B5A48'), skin=SKINS[4]),
 eng=dict(coat=NAVY, legs=IRON, shirt=WHITE, tie=RED, hair='short', haircol=BROWN, hat='bowler', hatcol=INKY, tash=True, skin=SKINS[0]), boss=dict(coat=PLUM, legs=IRON2, shirt=WHITE, tie=MUST, hair='rim', haircol=rgb('8C6A4A'), glasses=True, skin=SKINS[4]), fit=dict(coat=rgb('7D8F5A'), legs=rgb('5B6A44'), shirt=CREAM, hair='curls', haircol=rgb('A4532A'), skin=SKINS[1]), eng2=dict(coat=TEAL, legs=IRON, shirt=WHITE, tie=CREAM, hair='side', haircol=rgb('C08A3E'), skin=SKINS[0]), eng3=dict(coat=rgb('8A3A32'), legs=IRON2, shirt=WHITE, tie=NAVY, hair='short', haircol=INKY, beard=True, skin=SKINS[1]), eng4=dict(coat=rgb('A98A5C'), legs=BROWN, shirt=WHITE, tie=GREEN, hair='rim', haircol=rgb('B9B2A6'), hat='bowler', hatcol=BROWN, glasses=True, skin=SKINS[0]),
 barnes=dict(coat=BLUE, legs=rgb('3C688A'), shirt=CREAM, hair='short', haircol=rgb('6B3F20'), hat='cap', hatcol=NAVY, skin=SKINS[0]), stan=dict(coat=rgb('5C6670'), legs=rgb('474F58'), shirt=ROSE, hair='short', haircol=rgb('8F8B84'), hat='cap', hatcol=INKY, tash=True, skin=SKINS[1]), deane=dict(coat=rgb('6E8C86'), legs=IRON, shirt=WHITE, tie=RUST, hair='short', haircol=rgb('3A2A20'), tash=True, skin=SKINS[0]), bro1=dict(coat=RUST, legs=BROWN, shirt=WHITE, hair='short', haircol=rgb('3A2A20'), skin=SKINS[0]), bro2=dict(coat=SAGE2, legs=BROWN, shirt=WHITE, hair='side', haircol=rgb('4A3526'), skin=SKINS[0]),
 cop=dict(coat=NAVY, legs=NAVY, hair='short', haircol=BROWN, tash=True, skin=SKINS[0], badge=MUST), press=dict(coat=rgb('9A7E58'), legs=BROWN, shirt=WHITE, tie=PLUM, hair='short', haircol=rgb('6B4328'), glasses=True, skin=SKINS[1]), lady=dict(coat=ROSE, legs=ROSE, hair='bun', haircol=rgb('6B4328'), skin=SKINS[0]), lady2=dict(coat=TEAL, legs=TEAL, hair='bun', haircol=INKY, skin=SKINS[2]), man2=dict(coat=rgb('7A6A4E'), legs=BROWN, shirt=CREAM, hair='curls', haircol=INKY, skin=SKINS[3]), kid=dict(coat=LEMON, legs=NAVY, hair='side', haircol=rgb('B0763A'), skin=SKINS[0]), millie=dict(coat=RED, legs=RED, hair='side', haircol=rgb('9A5A2A'), skin=SKINS[0]), old=dict(coat=rgb('7C6A9A'), legs=rgb('7C6A9A'), hair='curls', haircol=rgb('EDEAE2'), glasses=True, skin=SKINS[4]), rep79=dict(coat=rgb('B8743A'), legs=BROWN, shirt=CREAM, tie=GREEN, hair='long', haircol=rgb('5A3A22'), skin=SKINS[1]), jop=dict(coat=IRON2, legs=IRON2, shirt=WHITE, tie=RED, hair='short', haircol=INKY, skin=SKINS[3]))
def stetson(c, x, y, r, col=WHITE, rot=0, band=BROWN):
    with At(c, x, y, r / 100, rot): cut(c, [(-78, -70), (-70, -150), (-40, -176), (0, -160), (40, -176), (70, -150), (78, -70)], col, sh=.6, sd=2); box(c, 0, -88, 152, 22, band, sh=0, edge=0); cut(c, [(-160, -92), (-120, -70), (0, -58), (120, -70), (160, -92), (130, -52), (0, -40), (-130, -52)], shade(col, .06), sh=.6, sd=3)
def bonnet(c, x, y, r, col=CREAM): cut(c, [(x - r * 1.35, y - r * .55), (x - r * .8, y - r * 1.35), (x + r * .8, y - r * 1.35), (x + r * 1.35, y - r * .55), (x + r * .8, y - r * .75), (x - r * .8, y - r * .75)], col, sh=.5, sd=4); disc(c, x + r * .55, y - r * 1.15, r * .3, RED, 8, sh=.3)
def man(c, name, x, y, s, hat=None, **k):
    """Somebody who stands and looks at us. hat: the colour of a Texas hat."""
    o = dict(WHO[name]); o.update(k); lean = o.get('lean', 0); q = s / 1000; r = doll(c, x, y, s, **o)
    if o['hair'] == 'bun' and not o.get('legless') or name in ('millie', 'old'):
        with At(c, x, y, q, lean): cut(c, [(-122, -330), (122, -330), (196, -20), (-196, -20)], shade(o['coat'], .10), sh=.7, sd=3)
    if hat: stetson(c, x + .79 * s * sin(lean), y - .79 * s * cos(lean), 118 * q, hat, lean + (o.get('tilt') or 0))
    return r
def talkm(t, a='flat', on_=True): return a if not on_ or int(t * 8) % 3 == 0 else 'talk'
HATS = (WHITE, SAND, BROWN, INKY, CREAM, rgb('C9A15E'))
def speck(c, x, y, r, i, body=False, back=False):
    """Somebody far away: a head, a hat, shoulders."""
    g = random.Random(i * 31 + 7); sk = SKINS[g.randrange(5)]; co = (NAVY, RED, TEAL, PLUM, MUST, WHITE, BLUE, RUST, SAGE2)[g.randrange(9)]
    if body: cut(c, [(x - r * 1.15, y + r * 3), (x - r, y + r * .9), (x + r, y + r * .9), (x + r * 1.15, y + r * 3)], co, sh=.4, sd=i % 7)
    disc(c, x, y, r * .78, sk, 9, sh=.3); h = HATS[g.randrange(6)]
    if g.random() < .68: slab(c, x - r * .62, y - r * 1.35, x + r * .62, y - r * .45, h, sh=.3, sd=1); slab(c, x - r * 1.35, y - r * .62, x + r * 1.35, y - r * .36, shade(h, .08), sh=.3, sd=2)
    else: disc(c, x, y - r * .5, r * .95, (CREAM, ROSE, LEMON, WHITE)[i % 4], 9, ry=r * .55, sh=.3)
def mass(c, y0, y1, r0, r1, rows, t, seed=1, fill_=1.0, x0=-20, x1=1940, jump=0.0, hole=None):
    """A hillside of people: row behind row, bigger as they come closer. fill_: how many of the places are taken."""
    g = random.Random(seed); k = 0
    for j in range(rows):
        u = j / max(1, rows - 1); y = lerp(y0, y1, u ** 1.15); r = lerp(r0, r1, u); n = int((x1 - x0) / (r * 2.5))
        for i in range(n):
            k += 1; q, X = g.random(), x0 + (x1 - x0) * (i + .5 + .5 * (j % 2) + g.uniform(-.2, .2)) / n
            if q < fill_ and not (hole and hole(X, y)): speck(c, X, y - jump * r * abs(sin(t * 7 + k * 1.7)) + r * .12 * sin(t * 2 + k), r, k + seed * 1000, body=True)
def crowd(c, y, r, n, t, seed=1, x0=-20, x1=1940, jump=0.0, look=(0, .3), names=('press', 'lady', 'man2', 'lady2', 'eng3', 'kid', 'eng2', 'fit'), mouth='smile', back=False):
    """People in a row, seen down to the shoulders, near enough for faces."""
    g = random.Random(seed)
    for i in range(n):
        k = names[g.randrange(len(names))]; o = {a: b for a, b in WHO[k].items() if a in ('hair', 'haircol', 'tash', 'beard', 'glasses')}; x = lerp(x0, x1, (i + .5) / n) + g.uniform(-9, 9); yy = y + g.uniform(-10, 10) - jump * r * .5 * abs(sin(t * 7 + i * 1.9)); q = WHO[k]['coat']
        cut(c, [(x - r * 1.5, yy + r * 5), (x - r * 1.25, yy + r * 1.35), (x + r * 1.25, yy + r * 1.35), (x + r * 1.5, yy + r * 5)], q, sh=.6, sd=i); face(c, x, yy, r, WHO[k]['skin'], look=look, mouth=mouth, back=back, **o); z = g.random(); h = HATS[g.randrange(6)]
        if o['hair'] == 'bun': bonnet(c, x, yy, r, (CREAM, ROSE, LEMON)[i % 3])
        elif z < .75: stetson(c, x, yy, r, h, .04 * sin(i), RED if i % 3 else NAVY)

# ---------- hands that vote ----------
SLEEVE = (NAVY, PLUM, TEAL, rgb('8A3A32'), rgb('A98A5C'), IRON, rgb('7D8F5A'), RUST, BLUE)
def palm(c, x, y, s, skin, rot=0, left=False, spread=1.0):
    """An open hand, flat, fingers up. y is the wrist."""
    with At(c, x, y, s, rot, left):
        for a, l, bx in ((-.24, 92, -34), (-.07, 108, -12), (.08, 104, 12), (.24, 84, 34)): a *= spread; strip(c, bx, -92, bx + l * sin(a), -92 - l * cos(a), 25, skin, 20, sh=.35)
        strip(c, 34, -40, 92, -98, 28, skin, 21, sh=.35); cut(c, [(-40, 6), (-50, -60), (-46, -104), (46, -104), (52, -58), (38, 6)], skin, sh=.5, sd=3)
def arm(c, x, y, s, k, i=0, sleeve=None, skin=None, rot=0.0):
    """An arm that goes up from the bottom of the picture. k: 0 down, 1 up. y: where the wrist is when it is up."""
    if k <= .01: return
    sl = sleeve or SLEEVE[i % 9]; sk = skin or SKINS[(i * 3) % 5]; yy = lerp(H + 260 * s, y, k)
    with At(c, x, yy, s, rot): palm(c, 0, -20, 1.0, sk, 0, i % 2 == 0); slab(c, -44, -36, 44, 18, WHITE, sh=.4, sd=1); cut(c, [(-54, 4), (54, 4), (74, 900), (-74, 900)], sl, sh=.8, sd=i % 7)
def gavel(c, x, y, s, u):
    """The chairman's hammer. u: seconds since the blow (negative: before it)."""
    a = -.95 * (1 - ease((u + .16) / .14)) if u < 0 else -.30 * abs(sin(u * 14)) * math.exp(-u * 9); a = a if u > -.6 else -.95 * ease((u + 1.0) / .4)
    with At(c, x, y, s): cut(c, [(-150, 0), (150, 0), (132, 40), (-132, 40)], WOOD3, sh=1, sd=1)
    with At(c, x + 330 * s, y - 40 * s, s, a if u < .9 else 0): strip(c, 0, 0, -330, -34, 26, WOOD, 32, sh=.8); box(c, -332, -46, 92, 84, WOOD2, sh=.9, sd=2); [box(c, -332, -46 + e * 32, 104, 14, MUST, sh=.2, sd=3) for e in (-1, 1)]
def vote(c, t, key, n=11, against=0, n_=1, word='CARRIED', bg=SAGE, extra=None, y=590, plus=None):
    """All those in favour: a room full of hands. key: the line that says it."""
    room(c, bg); extra() if extra else None; a = since(key, 'favour') - .02
    for i in range(n):
        x = 130 + (W - 260) * (i + .5) / n; g = random.Random(i + n); k = out_back((a - g.uniform(0, .34)) / .34, 1.2) if a - g.uniform(0, .34) > 0 else 0; arm(c, x, y + 60 * sin(i * 2.1) + 5 * sin(t * 4 + i), .92, max(0, k), i, rot=.05 * sin(i * 1.7 + t))
    w = since(key, 'carried') if any(norm(q[0]) == 'carried' for q in L[key].words) else -9
    if w > -.05: k = popin(key, 'carried', .22); letters_(c, word, 960, 250, 250, RED if word != 'CARRIED' else CREAM, k, -.03)
    if plus: plus(w)
def letters_(c, s, x, y, size, col, k, rot=0):
    if k > .02:
        with At(c, x, y, min(1.2, k), rot): letters(c, s, 0, size * .36, size, col, sh=1.2)
def room(c, wall=SAGE, floor=True):
    """The meeting room: panelled wall."""
    sheet(c, wall); [slab(c, 90 + 300 * i, 120, 330 + 300 * i, 560, shade(wall, -.12), sh=.3, sd=i) or slab(c, 112 + 300 * i, 142, 308 + 300 * i, 538, wall, sh=-.3, edge=0, sd=i) for i in range(6)]; slab(c, -60, 610, W + 60, 640, shade(wall, .25), sh=.6, sd=8); slab(c, -60, 636, W + 60, H + 60, shade(wall, .14), sh=.2, sd=9)
MOTIONS = {1: ('TO WRECK TWO TRAINS', RED), 2: ('THE BOILERS WILL HOLD', IRON), 3: ('TO BUILD A TOWN', TEAL), 4: ('THIS LINE IS SAFE', PLUM), 5: ('GO', GREEN), 6: ("IT WAS MR CRUSH'S FAULT", RUST), 7: ('WE HAVE LEARNED SOMETHING', NAVY)}
def motion(c, n, x=960, y=430, z=1.0, k=1.0, k2=1.0, rot=-.01, strike=0.0):
    """The paper that a motion is written on."""
    txt, col = MOTIONS[n]
    if k <= .02: return
    with At(c, x, y, z * min(1.1, k), rot):
        box(c, 0, 20, 1360, 480, CREAM, sh=1.6, sd=n); [line(c, [(-620, 150 + 50 * i), (620, 150 + 50 * i)], 3, shade(CREAM, .18)) for i in range(2)]; box(c, 0, -210, 520, 150, col, sh=1, sd=n + 3); ink(c, f'MOTION {n}', 0, -172, 104, CREAM); pin(c, -620, -180, 13); pin(c, 620, -180, 13)
        if k2 > .02: q = min(210 if n != 5 else 300, 210 * 1230 / width(txt, 210)) if n != 5 else 300; c.save(); c.scale(min(1.1, k2), min(1.1, k2)); ink(c, txt, 0, 60 + q * .40, q, NAVY); c.restore()
        if strike > 0: line(c, [(-600, 210), (lerp(-600, 600, strike), lerp(210, -60, strike))], 26, RED)
def table(c, y=700, cloth=GREEN2): slab(c, 60, y, W - 60, H + 60, cloth, sh=1.6, sd=2); slab(c, 30, y - 26, W - 30, y + 26, shade(cloth, -.10), sh=1, sd=3); [flat(c, [(60 + 90 * i, y + 26), (105 + 90 * i, y + 26), (82 + 90 * i, y + 70)], MUST) for i in range(20)]
def boiler(c, x, y, s, t=0, p=0.0, shake=0.0, eyes=False):
    """Just the boiler, standing on end like a guest. p: pressure, 0 to 1."""
    j = shake * 4 * sin(t * 40)
    with At(c, x + j, y, s):
        slab(c, -120, -400, 120, 0, IRON, sh=1.2, sd=1); [slab(c, -128, b, 128, b + 22, IRON2, sh=.4, sd=2) for b in (-404, -210, -24)]; cut(c, [(-120, -400), (-86, -462), (86, -462), (120, -400)], IRON, sh=.8, sd=3); slab(c, -26, -510, 26, -455, MUST, sh=.6, sd=4)
        [dot(c, -104 + 26 * i, b + 11, 6, STEEL) for i in range(9) for b in (-404, -210, -24)]; disc(c, 0, -306, 62, MUST, 20, sh=.7); disc(c, 0, -306, 50, CREAM, 20, sh=0); [line(c, [(38 * cos(a), -306 + 38 * sin(a)), (47 * cos(a), -306 + 47 * sin(a))], 5, RED if i > 5 else NAVY) for i in range(9) for a in (pi * (.75 + 1.5 * i / 8),)]; a = pi * (.75 + 1.5 * p) + .04 * sin(t * 17) * (1 + shake); line(c, [(0, -306), (36 * cos(a), -306 + 36 * sin(a))], 8, RED); dot(c, 0, -306, 8, NAVY)
        if p > .5: [disc(c, 60 * sin(i * 2 + t) * q + 0, -520 - 130 * q, 12 + 34 * q * (1 if q < .8 else (1 - q) / .2), WHITE, 11, sh=.4, sd=i) for i in range(4) for q in ((t * .8 + i / 4) % 1,)]

# ---------- places ----------
def sky(c, mood='day', t=0, clouds=True, sun=True):
    a, sc = dict(day=(SKY, LEMON), dawn=(rgb('F3CDAE'), rgb('F49A56')), late=(rgb('F3DDA4'), rgb('F2A23C')), dusk=(rgb('B98BA0'), rgb('E8795A')), night=(rgb('2C3A5E'), CREAM), dim=(rgb('8E8FA3'), None), smoke=(rgb('D8C7A8'), None))[mood]; sheet(c, a, 'dots' if mood in ('dawn', 'late') else None)
    if mood == 'night': [dot(c, (i * 397) % 1900, 60 + (i * 211) % 460, 2.5 + i % 3, CREAM, .5 + .4 * sin(t * 2 + i)) for i in range(46)]
    if sun and sc: x, y = dict(day=(1580, 180), dawn=(960, 560), late=(1500, 330), dusk=(400, 560), night=(1560, 210))[mood]; [strip(c, x, y, x + 1600 * cos(q), y + 1600 * sin(q), 20, mix(a, sc, .16), 150, sh=0, edge=0) for q in [2 * pi * i / 16 + t * .03 for i in range(16)]] if mood in ('dawn', 'late') else None; disc(c, x, y, 74, sc, 22, sh=1)
    if clouds and mood in ('day', 'late'): [cloud(c, x + 12 * sin(t * .4 + x), y, s, WHITE if mood == 'day' else CREAM) for x, y, s in ((330, 220, .8), (1010, 170, .62))]
def tint(mood, col): return dict(day=col, dawn=mix(col, rgb('E89A66'), .28), late=mix(col, rgb('F0A84A'), .20), dusk=mix(col, rgb('5A3F62'), .45), night=mix(col, rgb('1C2748'), .72), dim=mix(col, rgb('6A6A80'), .45), smoke=mix(col, rgb('B09A78'), .35))[mood]
def valley(c, t, mood='day', y=720, people=0.0, track=True, front=True, jump=0, clouds=True, sky_=True, off=0.0):
    """The shallow valley: hills on three sides, a meadow, the new track. people: how full the far hill is."""
    if sky_: sky(c, mood, t, clouds)
    T_ = lambda q: tint(mood, q); ridge(c, y - 330, T_(SAGE), 34, 1100, .8, sd=2); ridge(c, y - 235, T_(GRASS3), 40, 1500, 2.2, sd=3); ridge(c, y - 150, T_(GRASS2), 20, 1300, .3, sd=5)
    if people: mass(c, y - 175, y - 62, 9, 14, 6, t, 3, people, jump=jump)
    ridge(c, y - 40, T_(GRASS), 6, 900, 1, sd=4)
    if track: rail(c, y, off=off)
    if front: ridge(c, y + 92, T_(shade(GRASS, .10)), 12, 800, 2, sd=6)
def mesq(c, x, y, s, t=0, col=rgb('6F8A55')):
    """A mesquite tree: crooked, low, thin leaves."""
    with At(c, x, y, s, .01 * sin(t)):
        for p in ([(-24, 0), (20, 0), (6, -120), (40, -230), (14, -236), (-18, -128)], [(-8, -110), (10, -120), (-90, -250), (-112, -240)], [(12, -170), (26, -186), (130, -270), (120, -286)]): cut(c, p, WOOD3, sh=.6, sd=2)
        [disc(c, a, b, r, shade(col, .06 * (i % 3)), 13, ry=r * .62, sh=.6, sd=i) for i, (a, b, r) in enumerate(((-130, -270, 96), (-30, -320, 110), (90, -330, 104), (160, -270, 84), (20, -270, 80)))]
def grandstand(c, x, y, s, t=0, full=True):
    with At(c, x, y, s): [strip(c, a, 0, a, -330, 16, WOOD2, sh=.6) for a in (-250, 0, 250)]; [(slab(c, -270, -60 - 62 * j, 270, -36 - 62 * j, shade(WOOD, .08 * j), sh=.6, sd=j), [speck(c, -235 + 52 * i + 12 * (j % 2), -100 - 62 * j, 17, i + 10 * j, body=False) for i in range(10)] if full else None) for j in (3, 2, 1, 0)]; cut(c, [(-300, -330), (-270, -380), (270, -380), (300, -330)], RED, sh=1, sd=7, tex='lines')
def bandstand(c, x, y, s): 
    with At(c, x, y, s): slab(c, -150, -60, 150, 0, WHITE, sh=.8, sd=1); [strip(c, a, -60, a, -240, 14, TEAL, sh=.5) for a in (-130, -45, 45, 130)]; cut(c, [(-180, -236), (0, -350), (180, -236)], TEAL, sh=1, sd=2); disc(c, 0, -356, 15, MUST, 10, sh=.4); [speck(c, a, -110, 20, i + 60, body=True) for i, a in enumerate((-84, 0, 84))]
def telegraph(c, x, y, s, nm='TELEGRAPH'):
    with At(c, x, y, s): slab(c, -110, -170, 110, 0, WOOD, sh=1, sd=1, tex='lines'); cut(c, [(-140, -166), (0, -250), (140, -166)], WOOD3, sh=.8, sd=2); slab(c, -30, -110, 30, 0, NAVY, sh=-.2, edge=0, sd=3); label(c, nm, 0, -140, 36, CREAM, NAVY, sh=.4, pad=14); strip(c, 176, 0, 176, -330, 14, WOOD3, sh=.6); strip(c, 126, -300, 226, -300, 10, WOOD3, sh=.4)
def wellp(c, x, y, s, t=0):
    with At(c, x, y, s): [strip(c, a, 0, a * .3, -260, 14, WOOD2, sh=.5) for a in (-90, 90)]; strip(c, -58, -110, 58, -110, 10, WOOD2, sh=.3); disc(c, 0, -262, 20, IRON, 10, sh=.4); line(c, [(0, -250), (0, -40 + 14 * sin(t * 5))], 6, IRON); box(c, 0, -40 + 14 * sin(t * 5), 40, 44, STEEL, sh=.5); slab(c, -70, -26, 70, 0, EARTH, sh=.7, sd=2)
def tent(c, x, y, s, t=0, open_=True):
    with At(c, x, y, s):
        [(strip(c, a, -400, a, -520, 10, WOOD3, sh=.4), cut(c, [(a, -520), (a + 80, -504 + 7 * sin(t * 5 + a)), (a, -478)], RED, sh=.5, sd=2)) for a in (-190, 190)]; cut(c, [(-520, -210), (-420, -250), (-190, -420), (0, -372), (190, -420), (420, -250), (520, -210)], CREAM, sh=1.2, sd=3); [cut(c, [(a, -212), (a + 80, -212), (b + 20, -388), (b, -388)], RED, sh=.1, edge=0, sd=4) for a, b in ((-470, -205), (-300, -175), (-130, -40), (50, 20), (220, 160), (390, 190))]
        slab(c, -490, -214, 490, 0, SAND, sh=.8, sd=5); [slab(c, a, -214, a + 70, 0, RED, sh=0, edge=0, sd=6) for a in (-490, -350, 280, 420)]; [cut(c, [(-520 + 80 * i, -216), (-440 + 80 * i, -216), (-480 + 80 * i, -170)], MUST if i % 2 else CREAM, sh=.4, sd=7) for i in range(13)]
        if open_: cut(c, [(-190, 0), (-150, -190), (150, -190), (190, 0)], BROWN, sh=-.3, sd=8)
def stand(c, x, y, s, t=0, col=LEMON, sign='LEMONADE', keeper=0):
    with At(c, x, y, s): [strip(c, a, 0, a, -300, 14, WOOD2, sh=.5) for a in (-130, 130)]; speck(c, 0, -190, 34, keeper + 80, body=True); slab(c, -150, -130, 150, 0, col, sh=1, sd=1); label(c, sign, 0, -66, 54, WHITE, RED2, sh=.4, pad=14); [(cut(c, [(-174 + 58 * i, -300), (-116 + 58 * i, -300), (-112 + 58 * i, -236), (-145 + 58 * i, -218), (-178 + 58 * i, -236)], (WHITE, col)[i % 2], sh=.5, sd=i)) for i in range(6)]; [cut(c, [(a - 13, -168), (a + 13, -168), (a + 10, -130), (a - 10, -130)], LEMON if col != LEMON else ROSE, sh=.4, sd=2) for a in (-90, -56, 80)]
def jail(c, x, y, s, inside=True, t=0):
    with At(c, x, y, s):
        slab(c, -230, -340, 230, 0, WOOD, sh=1.2, sd=1, tex='lines'); cut(c, [(-270, -330), (-230, -400), (230, -400), (270, -330)], WOOD3, sh=1, sd=2); slab(c, -150, -250, 60, -90, INKY, sh=-.4, edge=0, sd=3)
        if inside: face(c, -48, -160 + 3 * sin(t * 2), 54, SKINS[0], hair='side', haircol=BROWN, tash=True, mouth='frown', brow=-1)
        [strip(c, a, -256, a, -84, 13, STEEL, sh=.5) for a in range(-140, 61, 38)]; slab(c, 100, -260, 200, 0, WOOD2, sh=.5, sd=4); disc(c, 122, -130, 10, MUST, 9, sh=.3); label(c, 'JAIL', 0, -300, 66, CREAM, NAVY, sh=.6)
def station(c, x, y, s, k=1.0, text=1.0):
    """The sign of the town."""
    with At(c, x, y, s): [strip(c, a, 0, a, -430, 26, WOOD3, sh=.8) for a in (-330, 330)]; c.save(); c.translate(0, -400); c.scale(1, max(.02, k)); c.translate(0, 0 if k > .05 else -9000); slab(c, -440, -130, 440, 130, WHITE, sh=1.4, sd=1); slab(c, -418, -108, 418, 108, NAVY, sh=0, edge=0, sd=2); slab(c, -406, -96, 406, 96, WHITE, sh=0, edge=0, sd=3); c.scale(max(.01, min(1.1, text)), max(.01, min(1.1, text))); ink(c, 'CRUSH, TEXAS', 0, 58, 150, NAVY) if text > .05 else None; c.restore()
def horse(c, x, y, s, t, col=WHITE, rider=True, walk=1.0, hat=True, armR=(20, 20), left=False):
    """A horse from the side, with Mr Crush on it. Gives back his raised hand."""
    with At(c, x, y - 6 * s * abs(sin(t * 5)) * walk, s, 0, left):
        dk = shade(col, .22 if sum(col) > 1 else -.2)
        for X, p, d in ((-150, 0, 1), (120, 1.6, 1), (-118, 3.1, 0), (152, 4.7, 0)): a = .42 * sin(t * 5 + p) * walk; kx, ky = X + 110 * sin(a), -230 + 110 * cos(a); b = a - .35 * max(0, cos(t * 5 + p)) * walk; m = dk if d else col; strip(c, X, -250, kx, ky, 46, m, 32, sh=.4); fx, fy = kx + 112 * sin(b), ky + 112 * cos(b); strip(c, kx, ky, fx, fy, 30, m, 22, sh=.4); box(c, fx + 6, fy + 2, 38, 20, INKY, sh=.3)
        cut(c, [(-196, -330), (-250, -300), (-262 + 14 * sin(t * 3), -160), (-226, -170), (-196, -270)], dk, sh=.6, sd=2); cut(c, [(-214, -330), (-150, -362), (60, -346), (150, -372), (206, -310), (190, -230), (120, -204), (-120, -210), (-200, -236)], col, sh=1.1, sd=3)
        cut(c, [(110, -330), (176, -480), (226, -520), (300, -500), (366, -420), (352, -384), (276, -412), (236, -400), (206, -270)], col, sh=.9, sd=4); cut(c, [(196, -500), (206, -550), (232, -512)], col, sh=.4, sd=5); cut(c, [(106, -336), (160, -480), (208, -530), (196, -470), (164, -390), (140, -320)], dk, sh=.5, sd=6); dot(c, 272, -462, 8, INKY); dot(c, 350, -406, 6, dk); line(c, [(296, -494), (286, -404)], 7, BROWN); line(c, [(290, -420), (90, -400)], 6, BROWN)
        cut(c, [(-60, -356), (70, -354), (84, -282), (-66, -282)], RED2, sh=.5, sd=7); r = None
        if rider: r = man(c, 'crush', 0, -160, 560, hat=WHITE if hat else None, legless=True, armR=armR, armL=(34, 60), look=(.6, 0)); strip(c, 10, -350, 40, -230, 50, WHO['crush']['legs'], 40, sh=.6); cut(c, [(20, -236), (66, -236), (96, -200), (20, -200)], INKY, sh=.4, sd=8)
def photo(c, x, y, s, t=0, cloth=True, flash=0.0, left=False):
    """A big camera on three legs."""
    with At(c, x, y, s, 0, left): [strip(c, 0, -330, a, 0, 16, WOOD2, 12, sh=.6) for a in (-130, 20, 130)]; cut(c, [(-40, -470), (70, -480), (70, -330), (-40, -340)], RUST, sh=.7, sd=1); [line(c, [(-20 + 22 * i, -468), (-20 + 22 * i, -342)], 4, RED2) for i in range(4)]; slab(c, -90, -490, -36, -320, WOOD, sh=.8, sd=2); slab(c, 66, -462, 96, -350, WOOD, sh=.6, sd=3); slab(c, 94, -430, 134, -382, MUST, sh=.5, sd=4); cut(c, [(-60, -500), (-250, -470), (-290, -250), (-60, -300)], INKY, sh=.8, sd=5) if cloth else None
def bolt(c, x, y, s, rot): 
    with At(c, x, y, s, rot): slab(c, -12, -40, 12, 50, STEEL, sh=.6, sd=1); [line(c, [(-12, a), (12, a + 5)], 3, IRON) for a in (6, 18, 30, 42)]; box(c, 0, -46, 48, 26, STEEL, sh=.5)
def halfwheel(c, x, y, s, rot, col=GREEN):
    with At(c, x, y, s, rot): P = [(cos(a) * 100, sin(a) * 100) for a in [pi + pi * i / 12 for i in range(13)]]; cut(c, P + [(84, 0), (70, -8)] + [(p * .76, q * .76) for p, q in P[::-1]] + [(-70, -8)], INKY, sh=.8, sd=1); [strip(c, 0, -6, 78 * cos(a), 78 * sin(a), 13, col, sh=.4) for a in [pi + pi * i / 6 for i in range(1, 6)]]; cut(c, [(-30, 0), (-18, -26), (18, -26), (30, 0)], col, sh=.4, sd=2)
def shard(c, x, y, s, rot, col, i=0):
    with At(c, x, y, s, rot): g = random.Random(i); cut(c, [(g.uniform(-70, -30), g.uniform(-40, 0)), (g.uniform(-20, 20), g.uniform(-60, -30)), (g.uniform(40, 80), g.uniform(-30, 10)), (g.uniform(10, 50), g.uniform(20, 50)), (g.uniform(-50, -10), g.uniform(20, 44))], col, sh=.7, sd=i)
def rod(c, x, y, s, rot, col=STEEL):
    with At(c, x, y, s, rot): strip(c, -120, 0, 120, 0, 22, col, sh=.7); [disc(c, a, 0, 24, col, 11, sh=.5) or disc(c, a, 0, 10, INKY, 8, sh=0) for a in (-120, 120)]
def piece(c, i, x, y, s, rot):
    k = i % 6
    if k == 0: halfwheel(c, x, y, s, rot, (GREEN, RED)[i // 6 % 2])
    elif k == 1: bolt(c, x, y, s * .9, rot)
    elif k == 2: shard(c, x, y, s, rot, (GREEN, RED)[i // 6 % 2], i)
    elif k == 3: rod(c, x, y, s * .8, rot)
    elif k == 4: shard(c, x, y, s * .8, rot, IRON, i)
    else: shard(c, x, y, s * .9, rot, WOOD, i)
def iron(c, a, t=0, n=34, x0=960, y0=690, seed=4, z=1.0, hang=False, spread=1.0):
    """Everything that was a boiler, in the air. a: seconds since the bang."""
    g = random.Random(seed)
    for i in range(n):
        an = g.uniform(-pi * .97, -pi * .03); v = g.uniform(420, 1350) * spread; zz = g.uniform(.45, 1.25) * z; sp = g.uniform(-5, 5)
        if hang: x, y, r = x0 + cos(an) * v * .95, y0 + sin(an) * v * .52 + 10 * sin(t * 1.1 + i), sp + t * sp * .12
        else: q = 1 - math.exp(-a * 1.9); x, y, r = x0 + cos(an) * v * q, y0 + sin(an) * v * .82 * q + 300 * max(0, a - .6) ** 2, sp * (1 + a)
        if -160 < x < W + 160 and -200 < y < 1040: piece(c, i, x, y, zz, r)
def steam(c, x, y, r, t, n=16, seed=2, col=WHITE, a=1.0):
    g = random.Random(seed); P = [(g.uniform(0, 2 * pi), g.uniform(.1, 1), g.uniform(.5, 1)) for _ in range(n)]
    if a < 1: c.push_group()
    for i, (q, d, z) in enumerate(P): disc(c, x + cos(q) * d * r * 1.25, y + sin(q) * d * r * .8, r * .42 * z * (1 + .05 * sin(t * 3 + i)), shade(col, .05 * (i % 4)), 14, sh=.6, sd=i)
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
def wreck(c, x, y, s, t=0, smoke=True):
    """What was left: two engines pushed into each other."""
    with At(c, x, y, s):
        if smoke: [disc(c, -40 + 90 * i + 50 * sin(q * 4 + i), -260 - 330 * q, (30 + 70 * q) * (1 if q < .8 else (1 - q) / .2) + 2, shade(SMOKE, .15 + .1 * (i % 3)), 13, sh=.4, sd=i) for i in range(6) for q in ((t * .22 + i / 6) % 1,)]
        for i, (a, b, z, r, col) in enumerate(((-330, -60, 2.2, .2, WOOD), (320, -70, 2.3, -.3, WOOD2), (-190, -110, 2.4, -.4, GREEN), (200, -120, 2.5, .5, RED), (0, -90, 2.6, .1, IRON), (-80, -190, 2.0, .9, IRON2), (100, -200, 1.9, -.8, GREEN2), (10, -260, 1.6, .3, RED2), (-260, -20, 1.8, 0, IRON), (270, -20, 1.8, .4, WOOD3))): shard(c, a, b, z, r, col, i + 3)
        halfwheel(c, -120, -60, 1.0, -.5, RED); halfwheel(c, 150, -40, 1.05, .6, GREEN); rod(c, -20, -150, 1.2, -.6); rod(c, 60, -90, 1.1, .5); cut(c, [(-60, -250), (-30, -340), (6, -330), (20, -240)], IRON2, sh=.8, sd=6); [bolt(c, a, -16, .8, r) for a, r in ((-420, 1.2), (400, -1.0), (440, .5))]
def paperpage(c, x, y, w, h, title=None, rot=0, k=1.0, lines=9, sd=1, pic=None):
    """A newspaper with a made-up kind of page: only big words that we chose, no name of a real paper."""
    if k <= .02: return
    with At(c, x, y, min(1.12, k), rot):
        box(c, 0, 0, w, h, rgb('F3E8CD'), sh=1.2, sd=sd); y0 = -h * .40
        if title: q = min(h * .20, h * .20 * (w * .86) / width(title, h * .20)); ink(c, title, 0, y0 + q * .8, q, NAVY); y0 += q * 1.15
        line(c, [(-w * .43, y0), (w * .43, y0)], 4, NAVY); y0 += 24
        for col in range(3):
            X = -w * .43 + col * w * .295; g = random.Random(sd * 7 + col)
            for i in range(lines):
                Y = y0 + i * (h * .46 - y0) / lines
                if pic and col == 1 and i < lines * .6: continue
                line(c, [(X, Y), (X + w * .26 * g.uniform(.75, 1), Y)], 6, shade(rgb('F3E8CD'), .34))
        if pic: c.save(); c.translate(0, y0 + h * .16); pic(c); c.restore()

FOLD = dict(armL=(24, -112), armR=(24, -122))        # crossed arms: somebody who has said what he thinks
TX = [(-103.04, 36.5), (-100, 36.5), (-100, 34.56), (-99.2, 34.3), (-98.1, 34.1), (-97.2, 33.8), (-96.4, 33.8), (-95.5, 33.9), (-94.5, 33.6), (-94.04, 33.0), (-94.04, 31.9), (-93.55, 31.2), (-93.7, 30.1), (-94.7, 29.4), (-95.9, 28.6), (-97.2, 27.6), (-97.4, 26.9), (-97.15, 25.95), (-98.2, 26.06), (-99.1, 26.4), (-99.5, 27.5), (-100.3, 28.3), (-100.8, 29.3), (-101.4, 29.77), (-102.3, 29.87), (-102.8, 29.3), (-103.2, 28.98), (-104.0, 29.3), (-104.5, 29.65), (-104.9, 30.6), (-106.0, 31.4), (-106.6, 31.8), (-106.6, 32.0), (-103.06, 32.0)]
def tx(lon, lat, x=960, y=520, z=74): return x + (lon + 99.6) * z * .86, y - (lat - 31.3) * z
def texas(c, x=960, y=520, z=74, col=rgb('E9D9A8')): cut(c, [tx(a, b, x, y, z) for a, b in TX], col, sh=1.2, sd=3, jit=1.5)
