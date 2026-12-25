"""Crooked Getaway CS02: Victor Lustig and the Eiffel Tower, told as an audit. Two trays: proven, and only said.
python3 cgs02.py info | sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1]"""
import sys
from cg_kit import *
from cg_kit import _now
G = .07
PLAN = [('hook', 0, .12), ('story', G, .10), ('piles', G, .10), ('key', G, .14), ('sheet', G, .12), ('alca', G, .16), ('tower', G, .10), ('arch', G, .10), ('fair', G, .08), ('name', G, .10), ('end', G, .16)]
L, TOTAL = timeline('cgs02', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, story, piles, key, sheet_, alca, tower, arch, fair, name, end = [L[k] for k, _, _ in PLAN]
# ---------- things ----------
def half(v): return .185 * (1 - v) ** 2.3 + .012 * (1 - v) + .006
def eiffel(c, x, y, h, col=INK, line_=PAPER, rot=0, part=None, dash=False):
    """The tower. x, y: the ground under it. part=(a, b): only the piece between these heights (0..1)."""
    c.save(); c.translate(x, y); c.rotate(rot); a, b = part or (0, 1); lw = max(2.5, h / 190); vs = lambda p, q, n=14: [p + (q - p) * i / n for i in range(n + 1)]; w = lambda v: half(v) * h
    if dash:
        p = [(-w(v), -v * h) for v in vs(0, 1, 24)] + [(w(v), -v * h) for v in vs(1, 0, 24)]; line(c, p, lw * 2, line_, dash=[lw * 7, lw * 4.5]); c.restore(); return
    def body(p, q, in_=0):
        for s in ((-1, 1) if in_ else (1,)):
            if in_: pts = [(s * w(v), -v * h) for v in vs(p, q)] + [(s * w(v) * lerp(.44, .30, (v - p) / (q - p)), -v * h) for v in vs(q, p)]
            else: pts = [(-w(v), -v * h) for v in vs(p, q)] + [(w(v), -v * h) for v in vs(q, p)]
            ink(c, pts, col, smooth=False, d=(-lw * 2, 0), lw=lw, rim=True, j=.3, tone=False, line=line_)
            n = max(2, int((q - p) * 26)); V = vs(p, q, n)
            for v0, v1 in zip(V, V[1:]):
                k0, k1 = (lerp(.44, .30, (v0 - p) / (q - p)), lerp(.44, .30, (v1 - p) / (q - p))) if in_ else (-1, -1)
                line(c, [(s * w(v0), -v0 * h), (s * w(v1) * k1, -v1 * h)], lw * .8, line_); line(c, [(s * w(v0) * k0, -v0 * h), (s * w(v1), -v1 * h)], lw * .8, line_)
    if a < .17: body(max(a, 0), min(b, .17), 1)
    if a < .17 and b >= .17: c.new_path(); c.arc(0, -.055 * h, .083 * h, math.pi, 0); c.set_source_rgb(*line_); c.set_line_width(lw * 2.2); c.stroke()
    if a < .36 and b > .17: body(max(a, .19), min(b, .36), 1)
    if b > .36: body(max(a, .38), min(b, .93))
    for v, k in ((.18, 1.18), (.37, 1.28), (.90, 2.4)):
        if a <= v <= b: slab(c, -w(v) * k, -(v + .012) * h, w(v) * k, -(v - .012) * h, col, d=(-lw, -lw), lw=lw, rim=True)
    if b >= .93: slab(c, -h * .008, -.955 * h, h * .008, -.93 * h, col, d=None, lw=lw, rim=True); line(c, [(0, -.955 * h), (0, -h)], lw * 1.4, line_)
    c.restore()
def lustig(c, x, y, s, **k): k.setdefault('eyes', 'slit'); k.setdefault('mouth', 'smile'); return person(c, x, y, s, hat='fedora', tie=RED, belt=False, **k)
def agent(c, x, y, s, **k): return person(c, x, y, s, hat='fedora', band=PAPER, coat=COAL, **k)
def tray(c, x, y, w, name_, col=INK, paper=PAPER, n=0, fall_=()):
    """An office tray with sheets in it."""
    for i in range(n): box(c, x + (i * 37 % 23) - 11, y - 40 - i * 21, w * .82, 24, RED if i == 4 else PAPER, .02 * ((i * 5) % 5 - 2), d=(0, -5), lw=5)
    slab(c, x - w / 2, y - 40, x + w / 2, y + 120, INK, d=(-12, -10), lw=8, rim=True); label(c, name_, x, y + 44, 52 if len(name_) < 9 else 46, col, paper)
def bill(c, x, y, w, rot=0, face_=True):
    """Play money: our own, and nothing like the real thing."""
    c.save(); c.translate(x, y); c.rotate(rot); h = w * .44; slab(c, -w / 2, -h / 2, w / 2, h / 2, PAPER, d=(-4, -4), lw=5); c.rectangle(-w * .45, -h * .40, w * .90, h * .80); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    if face_: put(c, 'FAKE', 0, h * .17, h * .50, RED, font='Anton'); [put(c, '100', s * w * .34, h * .30 * q + h * .09, h * .2, INK, font='Anton') for s in (-1, 1) for q in (-1, 1)]
    c.restore()
def paperpage(c, kind=0):
    rect(c, 0, 0, W, H, INK); halftone(c, ('desk', kind), lambda X, Y: .5 * np.clip(1 - np.hypot((X - 540) / 900, (Y - 700) / 1100), 0, 1), PAPER)
def proven(c, t, at_, y=1130, x=640, size=150): stamp(c, 'PROVEN', x, y, size, RED, -.10, ramp(t, at_, at_ + .13))
def file_page(c, t, title, rows, tilt=-.03):
    paperpage(c); k = out_cubic(ramp(t, 0, .22)); c.save(); c.translate(540, lerp(1700, 720, k)); c.rotate(tilt); sheet(c, 0, 0, 800, 1040); put(c, title, -350, -430, 62, INK, 'l'); rect(c, -350, -404, 350, -396, INK); [put(c, r, -350, -310 + 84 * i, 50, INK, 'l') for i, r in enumerate(rows)]; c.restore()
# ---------- the shots ----------
def s_tower(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 560, 900, core=.18, top=.85); roofs(c, 1330, 4, .3, h=(60, 150)); rect(c, 0, 1420, W, H, INK); eiffel(c, 540, 1420, 1250)
    c.save(); c.translate(700, 560); c.rotate(.10 + .16 * math.sin(t * 5) * math.exp(-t * .9)); line(c, [(-120, -60), (-30, -10), (0, 40)], 7, INK, smooth=True); ink(c, [(-40, 20), (40, 20), (150, 90), (150, 290), (-150, 290), (-150, 90)], RED, smooth=False, d=(-12, -10), lw=8); dot(c, 0, 62, 15, INK); put(c, 'SOLD', 0, 236, 124, PAPER, font='Anton'); c.restore()
    lustig(c, 210, 1760, 830, look=.6, armR=(66, 60 + 6 * math.sin(t * 4)), armL=(10, 6))
def s_says(c, t, u, d):
    """Everybody says so."""
    rect(c, 0, 0, W, H, INK); pool(c, 540, 700, 1000, core=.05, top=.6); hs = [('bowler', 0), ('lady', 1), ('cap', 0), ('top', 0), ('kepi', 0), ('lady', 1)]
    for i, (x, y) in enumerate(((210, 1240), (540, 1180), (870, 1240), (210, 1800), (560, 1740), (890, 1800))): h, dr = hs[i]; person(c, x, y + 640, 1000, hat=h, dress=bool(dr), collar=not dr, look=(-.5, 0, .5)[i % 3], eyes='dot', shadow=False, mouth='talk' if int(t * 9 + i * 1.7) % 2 else 'flat', belt=False, tash=i == 2, beard=i == 3, band=RED if i % 2 else PAPER)
    for i, (x, y) in enumerate(((230, 420), (560, 270), (850, 440))):
        k = out_back(ramp(t, .06 + .16 * i, .24 + .16 * i), 1.8)
        if k > 0: c.save(); c.translate(x, y); c.scale(k, k); ink(c, [(-170, -80), (170, -80), (180, 60), (30, 70), (-10, 150), (-30, 70), (-180, 60)], PAPER, smooth=False, d=(-10, -9), lw=7); put(c, 'HE SOLD', 0, -14, 66, INK, font='Anton'); put(c, 'IT!', 0, 52, 62, RED, font='Anton'); c.restore()
def s_receipt(c, t, u, d):
    rect(c, 0, 0, W, H, RED); halftone(c, 'rec', lambda X, Y: .6 * np.clip((Y - 500) / 1500, 0, 1), INK); k = out_cubic(ramp(t, 0, .25)); c.save(); c.translate(540, lerp(-900, 660, k)); c.rotate(.03 * math.sin(t * 3)); p = [(-290, -500)] + [(-290 + 58 * i, 500 + (24 if i % 2 else 0)) for i in range(11)] + [(290, -500)]; ink(c, p, PAPER, smooth=False, d=(-14, -10), lw=7)
    put(c, 'RECEIPT', 0, -390, 88); rect(c, -240, -360, 240, -352, INK); put(c, '1 TOWER, IRON', -240, -270, 50, INK, 'l'); [(put(c, s, -240, -160 + 110 * i, 46, INK, 'l'), rect(c, -40, -156 + 110 * i, 240, -152 + 110 * i, INK)) for i, s in enumerate(('BUYER', 'PRICE', 'DATE', 'SIGNED'))]; big(c, '?', 90, 230, 330, col=RED, drop=None, edge=PAPER, k=out_back(ramp(t, .45, .65), 2)); c.restore()
    hand(c, 850, 1090, .95, rot=-.35, pose='pinch', sleeve=INK)
def curtain(c, fn, open_=1):
    """The story is played on a little stage, because it is only told."""
    c.save(); fn(); c.restore()
    for s in (-1, 1): x0 = 540 + s * 540; x1 = 540 + s * lerp(0, 420, open_); ink(c, [(x0, -20), (x1, -20), (x1 + s * 20, 500), (x1 + s * 60, 900), (x1 + s * 10, 1352), (x0, 1352)], RED, smooth=False, d=(-14, 0), lw=8); [line(c, [(lerp(x0, x1, k), 0), (lerp(x0, x1, k) + s * 16, 700), (lerp(x0, x1, k), 1346)], 7, INK, smooth=True) for k in (.3, .62, .86)]
    ink(c, [(-20, -20), (W + 20, -20), (W + 20, 130)] + [(W + 20 - (W + 40) * i / 12, 130 + (74 if i % 2 else 0)) for i in range(1, 13)], RED, smooth=False, d=(0, -12), lw=8); slab(c, -20, 1346, W + 20, 1400, PAPER, d=(0, -14), lw=7); rect(c, 0, 1400, W, H, INK); [disc(c, 90 + 180 * i, 1400, 46, INK, 34, d=(-8, -8), lw=6) for i in range(6)]
def s_stage(c, t, u, d):
    def fn(): rect(c, 0, 0, W, H, INK); moon(c, 760, 400, 90); pool(c, 540, 1300, 900, core=.05, top=.6); roofs(c, 1230, 9, .4, h=(60, 160)); eiffel(c, 540, 1350, 950)
    curtain(c, fn, ease(ramp(t, .05, .75))); label(c, 'PARIS, 1925', 540, 1260, 70, k) if 0 else None; (label(c, 'PARIS, 1925', 540, 1240, 72, rot=-.02) if t > story.at(5) - story.t0 - .05 else None)
def s_official(c, t, u, d):
    def fn():
        rect(c, 0, 0, W, H, INK); pool(c, 540, 560, 760, core=.2, top=.85); k = ease(ramp(t, .75, 1.05)); hands = lustig(c, 540, 1700, 1180, look=.2, armL=(12, 8), armR=(20, -80)) if k < .5 else person(c, 540, 1700, 1180, hat='top', tie=RED, belt=False, look=.2, mouth='smile', shadow=False, tash=False, eyes='slit', armL=(12, 8), armR=(20, -80))
        if k >= .5: flat(c, [(400, 850), (450, 830), (690, 1260), (640, 1290)], RED); line(c, [(400, 850), (640, 1290)], 6, INK); line(c, [(450, 830), (690, 1260)], 6, INK)
        if 0 < k < 1: rays(c, 540, 700, 14, 100, 900 * math.sin(math.pi * k), PAPER)
    curtain(c, fn); label(c, 'CROOK' if t < .9 else 'GOVERNMENT MAN', 540, 1280, 64, rot=-.02)
def s_scrap(c, t, u, d):
    def fn():
        rect(c, 0, 0, W, H, INK); pool(c, 540, 700, 860, core=.1, top=.7); k = ease(ramp(t, story.at(18) - story.at(14), d)); cuts = [(0, .18), (.18, .38), (.38, .64), (.64, 1)]
        for i, (a, b) in enumerate(cuts): c.save(); m = (a + b) / 2; c.translate(540 + (-1) ** i * 90 * k * i * .8, -i * 24 * k + 90 * k); c.translate(0, 1330 - m * 1050); c.rotate((-1) ** i * .16 * k * (i > 0)); c.translate(0, m * 1050); eiffel(c, 0, 0, 1050, part=(a + .002, b)); c.restore()
        for i, v in enumerate((.18, .38, .64)): line(c, [(240, 1330 - v * 1050), (840, 1330 - v * 1050)], 7, RED, dash=[26, 18]) if k < .15 else None
    curtain(c, fn)
    for i, x in enumerate((170, 540, 910)): person(c, x, 2010 + 20 * (i % 2), 960, hat=('bowler', 'cap', 'fedora')[i], back=True, belt=False, band=PAPER)
def s_buys(c, t, u, d):
    def fn():
        rect(c, 0, 0, W, H, INK); rays(c, 540, 700, 18, 0, 1400, PAPER, turn=.1 * t, k=.35); k = ease(ramp(t, .05, .45)); hand(c, lerp(-60, 330, k), 900, .95, rot=1.15, pose='flat', sleeve=COAL); hand(c, lerp(1140, 760, k), 800, .95, rot=-1.0, pose='pinch', sleeve=INK)
        x = lerp(1120, 740, k); line(c, [(x, 800), (x - 20, 860)], 8, INK); eiffel(c, x - 20, 1190, 330); [disc(c, lerp(-60, 330, k) + a, 830 - 28 * j, 58, GOLD, 18, d=(-8, -4), lw=5) for a in (-60, 60) for j in range(4)]
    curtain(c, fn); big(c, 'DEAL!', 540, 460, 210, k=out_back(ramp(t, .4, .6), 2), rot=-.05)
def s_trays(c, t, u, d):
    paperpage(c, 1); big(c, 'THE FILE', 540, 370, 190, k=out_back(ramp(t, .05, .25), 1.6)); a, b = (ramp(t, piles.at(6) - piles.t0 - .05, piles.at(6) - piles.t0 + .2), ramp(t, piles.at(7) - piles.t0, piles.at(7) - piles.t0 + .25)); q = ramp(t, .35, .6)
    tray(c, 285, lerp(2100, 920, out_back(q, 1.1)), 440, 'PROVEN' if a > 0 else '. . .', RED); tray(c, 795, lerp(2100, 920, out_back(ramp(t, .45, .7), 1.1)), 440, 'ONLY SAID' if b > 0 else '. . .')
    [line(c, [(x, 700), (x, 800)], 16, RED) or line(c, [(x - 40, 765), (x, 805), (x + 40, 765)], 16, RED) for x, k in ((285, a), (795, b)) if k > 0]
def s_page1(c, t, u, d): file_page(c, t, 'CASE: LUSTIG', ['NEW YORK, MAY 1935', 'ARRESTED BY', 'THE SECRET SERVICE']); proven(c, t, .16, 1010, 560, 190)
def s_caught(c, t, u, d):
    rect(c, 0, 0, W, H, INK); bricks(c, 40, 60, 1040, 1300, k=.22, a=.5); k = ease(ramp(t, 0, .16)); rect(c, 0, 1500, W, 1510, PAPER)
    beam(c, 60, 1330, -.85, .62 * k, 1300); beam(c, 1020, 1330, -math.pi + .85, .62 * k, 1300); lustig(c, 540, 1560, 980, look=.1, armL=(150, 14), armR=(150, 14), mouth='o', eyes='wide', shadow=False) if k > .3 else None
    for s, x in ((1, 40), (-1, 1040)): agent(c, x, 1800, 860, look=1, flip=s < 0, armR=(60, 50), armL=(8, 6))
def locker(c, x, y, w, h, n, open_=0, inside=None):
    slab(c, x, y, x + w, y + h, COAL, d=(-10, -8), lw=6)
    if open_ > 0: rect(c, x + 14, y + 14, x + w - 14, y + h - 14, RED); (inside() if inside else None); k = open_; ink(c, [(x + 10, y + 10), (x + 10 - w * .75 * k, y - 26 * k + 10), (x + 10 - w * .75 * k, y + h + 26 * k - 10), (x + 10, y + h - 10)], INK, smooth=False, d=(-10, 0), lw=6)
    else: [line(c, [(x + w * .28, y + 40 + 22 * i), (x + w * .72, y + 40 + 22 * i)], 7, PAPER) for i in range(3)]; put(c, str(n), x + w / 2, y + h * .60, h * .16, PAPER, font='Anton'); dot(c, x + w * .84, y + h * .52, 15, PAPER); dot(c, x + w * .84, y + h * .52, 6, INK)
def key_(c, x, y, s, rot=0, col=GOLD):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ink(c, [(60, -13), (230, -13), (230, 13), (206, 13), (206, 44), (184, 44), (184, 13), (166, 13), (166, 34), (146, 34), (146, 13), (60, 13)], col, smooth=False, d=(-5, -5), lw=5); disc(c, 0, 0, 66, col, 18, d=(-10, -9), lw=6); disc(c, -8, 0, 26, INK, d=None, lw=4, rim=False); c.restore()
def s_locker(c, t, u, d):
    rect(c, 0, 0, W, H, INK); z = 1 + .12 * ease(u)
    with Cam(c, z, 540, 760):
        [locker(c, 20 + 265 * i, 70 + 470 * j, 245, 450, 210 + i + 4 * j) for i in range(4) for j in range(3)]
        lk = 20 + 265 * 1 + 245 * .84, 70 + 470 + 450 * .52; k = ease(ramp(t, .1, .55)); tw = ease(ramp(t, .65, .85)); x = lerp(980, lk[0] + 235, k); key_(c, x, lerp(1100, lk[1], k), 1.0, math.pi + .0) if 0 else None
        c.save(); c.translate(lerp(900, lk[0], k), lerp(1100, lk[1], k)); c.rotate(.5 * tw); c.scale(-1, 1); key_(c, -236, 0, 1.0); c.restore(); hand(c, lerp(900, lk[0], k) + 250, lerp(1100, lk[1], k) + 10, .8, rot=-1.0 + .3 * tw, pose='pinch', sleeve=COAL)
    label(c, 'SUBWAY LOCKERS', 540, 170, 58, rot=-.02)
def s_inside(c, t, u, d):
    rect(c, 0, 0, W, H, INK); k = ease(ramp(t, .0, .30)); [locker(c, x, 160, 190, 1060, n) for x, n in ((-70, 214), (960, 216))]
    def ins():
        c.save(); c.rectangle(154, 174, 772, 1032); c.clip(); rays(c, 540, 620, 16, 0, 900, INK, turn=.08 * t, k=.4)
        for i, x in enumerate((340, 740)): slab(c, x - 165, 330, x + 165, 640, COAL, d=(-14, -12), lw=8); c.save(); c.translate(x, 485); c.scale(-1, 1); c.rectangle(-130, -115, 260, 230); c.set_source_rgb(*PAPER); c.set_line_width(5); c.stroke(); put(c, '100', 0, 48, 130, PAPER, font='Anton'); c.restore()
        q = ramp(t, key.at(17) - key.at(13), key.at(19) - key.at(13))
        for j in range(6):
            for i, x in enumerate((330, 750)):
                if q * 12 > j * 2 + i: bill(c, x + 10 * ((j * 7) % 3 - 1), 1120 - 52 * j, 330, .03 * ((j * 5) % 3 - 1))
        c.restore()
    locker(c, 140, 160, 800, 1060, 215, max(.02, k), ins)
    if t > key.at(18) - key.at(13): big(c, '$50,000', 540, 1340, 200, k=out_back(ramp(t, key.at(18) - key.at(13), key.at(18) - key.at(13) + .2), 2), rot=-.03)
def jailwall(c, y0=0):
    slab(c, 90, -40, 990, 2200, INK, d=(-18, 0), lw=8); bricks(c, 110, 0, 970, 1900, k=.16, a=.55)
    for j in range(5):
        for i in range(3): x, y = 180 + 270 * i, 110 + 360 * j; slab(c, x, y, x + 180, y + 220, COAL, d=(-8, -8), lw=6); [line(c, [(x + 36 * q, y + 6), (x + 36 * q, y + 214)], 9, PAPER) for q in range(1, 5)]
def rope(c, x, y0, y1, sway=0):
    n = max(1, int((y1 - y0) / 130)); 
    for i in range(n): a, b = y0 + (y1 - y0) * i / n, y0 + (y1 - y0) * (i + 1) / n; sx = lambda y: x + sway * ((y - y0) / 900) ** 1.5; ink(c, [(sx(a) - 26, a + 10), (sx(a) + 26, a + 10), (sx(b) + 20 + 8 * (i % 2), b - 16), (sx(b) - 28, b - 10)], PAPER, smooth=False, d=(-10, 0), lw=5); disc(c, sx(b), b - 4, 27, PAPER, 22, d=(-6, -5), lw=5)
def s_rope(c, t, u, d):
    rect(c, 0, 0, W, H, INK); moon(c, 120, 250, 60); jailwall(c); k = ease(ramp(t, .55, 1.6)); rect(c, 456, 476, 624, 684, PAPER)
    rope(c, 540, 690, lerp(740, 1420, k), 40 * math.sin(t * 2.5)); head(c, 540, 600, 62, hat='fedora', look=.3 * math.sin(t * 3), mouth='smile'); proven(c, t, .16, 300, 540, 170)
def s_wipe(c, t, u, d):
    """Nobody looks twice at a man who cleans a window."""
    rect(c, 0, 0, W, H, INK); pool(c, 560, 520, 760, core=.1, top=.6)
    slab(c, 250, 90, 1000, 1010, PAPER, d=(-14, -12), lw=9); rect(c, 290, 130, 960, 970, INK); tint(c, [(290, 130), (960, 130), (290, 800)], PAPER, 'hatch', .3, 16); [line(c, [(x, 130), (x, 970)], 20, PAPER) for x in (457, 625, 792)]; slab(c, 190, 1010, 1060, 1064, PAPER, d=(0, -12), lw=7)
    q = math.sin(t * 9); rope(c, 860, 1064, 1500, 14 * q); a, b = lustig(c, 430, 1022, 830, look=.9, armR=(118 + 16 * q, 26), armL=(16, 20)); box(c, b[0] + 10, b[1] - 10, 130, 84, PAPER, .2 * q, lw=6); [line(c, [(620 + 60 * i, 420 + 30 * i), (690 + 60 * i, 340 + 30 * i)], 9, PAPER) for i in range(3)]
    for i, x in enumerate((170, 560, 930)): person(c, x, 2440 + 14 * math.sin(t * 3 + i), 930, hat=('bowler', 'lady', 'cap')[i], back=True, band=PAPER, belt=False, dress=i == 1, collar=i != 1)
def s_again(c, t, u, d):
    paperpage(c, 2); sheet(c, 540, 640, 760, 860, -.02); put(c, 'SEPTEMBER 1935', 540, 320, 70)
    for i in range(28):
        x, y = 250 + 97 * (i % 7), 440 + 140 * (i // 7); c.rectangle(x - 42, y - 50, 84, 110); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); put(c, str(i + 1), x, y + 24, 46)
        if i / 28 < ease(ramp(t, .05, sheet_.at(22) - sheet_.at(19))): line(c, [(x - 34, y - 40), (x + 34, y + 50)], 9, RED)
    k = ramp(t, sheet_.at(22) - sheet_.at(19), sheet_.at(22) - sheet_.at(19) + .14)
    if k > 0: [(line(c, [(x, 0), (x, lerp(0, H, k))], 62, INK), line(c, [(x, 0), (x, lerp(0, H, k))], 44, PAPER), line(c, [(x + 8, 0), (x + 8, lerp(0, H, k))], 28, INK)) for x in range(110, 1080, 172)]; big(c, 'AGAIN.', 540, 1290, 230, k=out_back(ramp(t, sheet_.at(25) - sheet_.at(19) - .1, sheet_.at(25) - sheet_.at(19) + .1), 2), rot=-.04)
def s_years20(c, t, u, d): file_page(c, t, 'SENTENCE', ['MAKING FAKE MONEY,', 'AND THE ESCAPE'], .03); big(c, '20', 540, 860, 330, col=INK, edge=PAPER, drop=None, k=out_back(ramp(t, .5, .7), 2)); put(c, 'YEARS', 540, 960, 80) if t > .55 else None; proven(c, t, .16, 1120, 560, 170)
def s_rock(c, t, u, d):
    rect(c, 0, 0, W, H, INK); a = -2.5 + 1.0 * u; beam(c, 720, 600, a, .20, 1700); beam(c, 720, 600, a + math.pi, .20, 1700)
    ink(c, [(-20, 1130), (120, 1010), (260, 990), (330, 930), (820, 930), (900, 1000), (1000, 1020), (1100, 1140), (1100, 1300), (-20, 1300)], COAL, smooth=False, d=(-14, -16), lw=7); slab(c, 330, 780, 660, 940, INK, d=(-10, -9), lw=6); [rect(c, 356 + 48 * i, 812 + 56 * j, 380 + 48 * i, 846 + 56 * j, PAPER) for i in range(6) for j in range(2)]; slab(c, 690, 640, 750, 940, INK, d=(-12, 0), lw=6); slab(c, 676, 570, 764, 640, PAPER, d=(-8, 0), lw=6); ink(c, [(670, 570), (720, 520), (770, 570)], RED, smooth=False, lw=6)
    for j in range(6): line(c, [(x, 1170 + 60 * j + 12 * math.sin(x * .02 + t * 3 + j * 2)) for x in range(0, 1100, 30)], 6, PAPER, smooth=True, a=.9 - .1 * j) if j else None
    big(c, 'ALCATRAZ', 540, 340, 230)
def s_300(c, t, u, d):
    rect(c, 0, 0, W, H, INK); rect(c, 0, 0, W, 1400, PAPER); [rect(c, 0, y, W, y + 5, INK) for y in range(140, 1400, 120)]; tint(c, [(0, 0), (W, 0), (W, 500), (0, 160)], INK, k=.3, size=14); person(c, 540, 2080, 1500, coat=COAL, hat=None, hair_='x', look=0, belt=False, collar=False, buttons=True, armL=(14, -64), armR=(14, -64), eyes='slit', mouth='smile' if u > .6 else 'flat'); slab(c, 290, 1060, 790, 1340, INK, d=(-12, -10), lw=8); put(c, 'MILLER, ROBERT V.', 540, 1126, 46, PAPER); big(c, '300', 540, 1316, 190, col=PAPER, drop=None, k=out_back(ramp(t, alca.at(6) - alca.at(4) - .05, alca.at(6) - alca.at(4) + .15), 2))
def s_lonely(c, t, u, d):
    """The proven tray is full. The tower lies in the other one."""
    paperpage(c, 1); tray(c, 285, 980, 440, 'PROVEN', RED, n=9); tray(c, 795, 980, 440, 'ONLY SAID'); k = ramp(t, .25, .60); y = lerp(-100, 936, k * k); eiffel(c, 795, y, 640, rot=.05 * math.sin(t * 9) * math.exp(-max(0, t - .6) * 4) if k >= 1 else .08); tray(c, 795, 980, 440, 'ONLY SAID')
    if t > .6: big(c, '?', 795 - 190, 420, 260, col=RED, edge=PAPER, drop=None, k=out_back(ramp(t, .75, .95), 2), rot=-.1)
def s_book(c, t, u, d):
    paperpage(c, 3); k = ease(ramp(t, .15, .8)); y = 1120
    if k > .05: c.save(); c.translate(540, y - 60); c.scale(1, k); eiffel(c, 0, 0, 800); c.restore()
    for s in (-1, 1): ink(c, [(540, y - 50), (540 + s * 440, y - 110), (540 + s * 480, y + 130), (540, y + 200)], PAPER, smooth=False, d=(-10, -8), lw=7); [line(c, [(540 + s * 70, y + 14 + 34 * i - 2), (540 + s * 400, y - 44 + 38 * i)], 7, INK, a=.75) for i in range(4)]
    line(c, [(540, y - 50), (540, y + 200)], 9); label(c, 'TOLD BY A SECRET SERVICE MAN', 540, 190, 50, rot=-.02)
def s_years(c, t, u, d):
    rect(c, 0, 0, W, H, INK); k = ease(ramp(t, .25, 1.55)); x0, x1, y = 150, 930, 760; [line(c, [(lerp(x0, x1, i / 36), y - (40 if i % 6 else 80)), (lerp(x0, x1, i / 36), y)], 6 if i % 6 else 10, PAPER) for i in range(37)]; trace(c, [(x0, y), (x1, y)], k, 20); label(c, '1925', 180, 580, 66); label(c, '1961', 890, 580, 66); put(c, 'THE SALE?', 185, 480, 40, PAPER); put(c, 'THE BOOK', 890, 480, 40, PAPER); big(c, str(int(36 * k + .01)), 540, 1230, 380); put(c, 'YEARS LATER', 540, 1330, 70, PAPER)
def s_shelves(c, t, u, d):
    """Down the shelves of an archive with one torch."""
    rect(c, 0, 0, W, H, INK); vx, vy = 540, 640; a = .12 * math.sin(t * 1.6); beam(c, 540, 1420, -math.pi / 2 + a, .62, 1250, PAPER); z = (t * .35) % .28
    for s in (-1, 1):
        for i in range(8, -1, -1):
            f0, f1 = 1 / (1 + max(0, (i - z / .28)) * .55), 1 / (1 + (i + .86 - z / .28) * .55); X = lambda f: vx + s * 620 * f; Y = lambda q, f: vy + (q - vy) * f; ink(c, [(X(f0), Y(-200, f0)), (X(f1), Y(-200, f1)), (X(f1), Y(1500, f1)), (X(f0), Y(1500, f0))], COAL, smooth=False, d=(-6, 0), lw=5)
            for q in range(5): ya = -120 + 330 * q; line(c, [(X(f0), Y(ya, f0)), (X(f1), Y(ya, f1))], 6 * f0 + 1, PAPER); [line(c, [(X(lerp(f0, f1, g)), Y(ya - 200, lerp(f0, f1, g))), (X(lerp(f0, f1, g)), Y(ya, lerp(f0, f1, g)))], 5 * f0, PAPER) for g in (.2, .42, .6, .8)]
    person(c, 540, 1800, 760, hat='bowler', back=True, belt=False, band=RED, armL=(10, 6), armR=(30, 90), walk=.4 * math.sin(t * 7))
def s_nothing(c, t, u, d):
    rect(c, 0, 0, W, H, INK); [slab(c, 60 + 330 * i, y, 370 + 330 * i, y + 230, COAL, d=(-9, -8), lw=5) for i in range(3) for y in (80, 330)]; k = ease(ramp(t, .0, .3)); y = lerp(560, 640, k); slab(c, 130, 560, 950, 760, INK, d=None, rim=True, lw=7); tint(c, [(150, 575), (930, 575), (930, 740), (150, 740)], PAPER, 'hatch', .16, 16)
    [line(c, p, 4, PAPER, smooth=True) for p in ([(150, 575), (260, 640), (330, 740)], [(150, 640), (230, 660), (300, 600)], [(150, 700), (250, 700), (380, 580)])]; sy = 650 + 12 * math.sin(t * 5); line(c, [(700, 575), (700, sy)], 4, PAPER); dot(c, 700, sy + 16, 18, RED); [line(c, [(700, sy + 14), (700 + s * 34, sy + 2 + 14 * q), (700 + s * 44, sy + 26 + 14 * q)], 5, RED) for s in (-1, 1) for q in range(3)]
    slab(c, 90, y + 120, 990, y + 540, COAL, d=(-16, -14), lw=8); slab(c, 330, y + 200, 750, y + 330, PAPER, d=None, lw=6); put(c, 'SALES, 1925', 540, y + 285, 58); line(c, [(450, y + 440), (630, y + 440)], 30, PAPER); big(c, 'NOTHING', 540, 1360, 200, col=RED, edge=PAPER, drop=None, k=out_back(ramp(t, .5, .7), 2), rot=-.04)
def s_nobuyer(c, t, u, d):
    rect(c, 0, 0, W, H, INK); bricks(c, 40, 40, 1040, 1880, k=.2, a=.5); sheet(c, 540, 680, 700, 1000, .02 + .01 * math.sin(t * 3)); put(c, 'THE BUYER', 540, 310, 92); c.save(); c.rectangle(290, 370, 500, 560); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke_preserve(); c.clip(); line(c, [(340, 940), (360, 800), (460, 730), (440, 600), (470, 500), (540, 470), (610, 500), (640, 600), (620, 730), (720, 800), (740, 940)], 10, RED, dash=[30, 20], smooth=True); c.restore(); put(c, '?', 540, 690, 170, RED, font='Anton'); put(c, 'NO TRACE', 540, 1060, 92, RED, font='Anton')
def s_scales(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 560, 860, core=.1, top=.75); a = .20 * math.cos(t * 3.2) * math.exp(-t * .9); slab(c, 518, 330, 562, 1230, PAPER, d=(-14, 0), lw=7); ink(c, [(360, 1300), (420, 1230), (660, 1230), (720, 1300)], PAPER, smooth=False, d=(-14, -10), lw=7); c.save(); c.translate(540, 350); c.rotate(a); slab(c, -350, -18, 350, 18, GOLD, d=(0, -8), lw=7); c.restore(); disc(c, 540, 350, 40, RED, lw=7)
    for s, w in ((-1, 'TRUE?'), (1, 'FALSE?')): x, y = 540 + s * 340 * math.cos(a), 350 + s * 340 * math.sin(a); line(c, [(x - 130, y + 400), (x, y), (x + 130, y + 400)], 6, PAPER); ink(c, [(x - 160, y + 400), (x + 160, y + 400), (x + 90, y + 480), (x - 90, y + 480)], INK, smooth=False, d=(-10, -8), lw=7); label(c, w, x, y + 340, 56, rot=a)
def s_shame(c, t, u, d):
    rect(c, 0, 0, W, H, INK); beam(c, 540, -60, math.pi / 2, .62, 1700); person(c, 540, 1620 + 20 * u, 1050, hat=None, hair_='x', belt=False, look=-.4, eyes='shut', mouth='frown', armL=(24, -138), armR=(24, -138), tilt=-.12); a = ramp(t, .5, .8); rect(c, 0, 1500, W, 1508, PAPER)
    if a > 0: label(c, '"TOO ASHAMED"', 540, 250, 66, RED, rot=-.03)
def s_names(c, t, u, d):
    rect(c, 0, 0, W, H, RED); rays(c, 540, 700, 22, 0, 1500, INK, turn=-.05 * t, k=.35); lustig(c, 540, 1980, 1350, look=0, armL=(8, 6), armR=(8, 6))
    for i, (s, x, y, r) in enumerate((('LUSTIG', 300, 330, -.08), ('MILLER', 780, 450, .07), ('COUNT ?', 310, 1220, .06), ('???', 780, 1250, -.07))): k = out_back(ramp(t, .1 + .28 * i, .28 + .28 * i), 2); (c.save(), c.translate(x, y), c.rotate(r), c.scale(k, k), sheet(c, 0, 0, 400, 210), rect(c, -200, -105, 200, -45, INK), put(c, 'MY NAME IS', 0, -60, 40, PAPER), put(c, s, 0, 62, 84, INK, font='Anton'), c.restore()) if k > 0 else None
def cloth(c, x, y, w, h, t):
    pts = [(x - w * .42, y), (x, y - h * .06), (x + w * .42, y), (x + w * .52, y + h)] + [(x + w * .52 - w * 1.04 * i / 8, y + h + (26 if i % 2 else -10) + 10 * math.sin(t * 6 + i)) for i in range(1, 9)]; ink(c, pts, RED, d=(-26, -14), lw=8); [line(c, [(x + k * w * .3, y + h * .12), (x + k * w * .40, y + h * .9)], 7, INK, smooth=False) for k in (-.8, -.2, .5, 1)]
def s_trick(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 640, 820, core=.15, top=.85); k = ease(ramp(t, end.at(5) - end.t0, end.at(7) - end.t0 + .1)); slab(c, 230, 1180, 850, 1250, INK, d=(0, -12), lw=7, rim=True); slab(c, 300, 1250, 780, 1700, COAL, d=(-14, 0), lw=7)
    if k < .5: eiffel(c, 540, 1180, 620)
    y = lerp(520, -760, k) if k > 0 else lerp(-760, 520, ease(ramp(t, .05, .5))); cloth(c, 540, y, 520, 660, t); hand(c, 540, y - 10, .9, rot=math.pi, pose='grip', sleeve=INK)
    if k > .6: big(c, 'GONE?', 540, 900, 250, k=out_back(ramp(k, .6, 1), 2), rot=-.04)
def s_story(c, t, u, d):
    """A tower built of nothing but talk."""
    rect(c, 0, 0, W, H, INK); pool(c, 540, 700, 900, core=.05, top=.55); r = random.Random(4); rows = 11
    for j in range(rows):
        v = j / rows; y = 1330 - 1130 * v; w = half(v) * 1130 * 2.5 + 90; n = max(1, round(w / 140)); 
        if u * 1.5 < v: break
        for i in range(n):
            if j < 3 and n > 2 and i not in (0, n - 1): continue
            x = 540 + (i - (n - 1) / 2) * 142; q = .78 * r.uniform(.9, 1.05); ink(c, [(x - 88 * q, y - 60 * q), (x + 88 * q, y - 60 * q), (x + 88 * q, y + 40 * q), (x + 12 * q, y + 44 * q), (x - 8 * q, y + 78 * q), (x - 22 * q, y + 44 * q), (x - 88 * q, y + 40 * q)], RED if (i * 3 + j) % 5 == 0 else PAPER, smooth=False, d=(-6, -5), lw=5); [rect(c, x - 60 * q, y - 34 * q + 30 * q * h, x + (52 if h == 0 else 20) * q, y - 24 * q + 30 * q * h, INK) for h in (0, 1)]
def s_works(c, t, u, d):
    """One whispers to the next, and so on."""
    rect(c, 0, 0, W, H, INK); pool(c, 540, 700, 900, core=.05, top=.6); hs = ('fedora', 'lady', 'bowler', 'cap')
    for i in range(4): x = 130 + 270 * i; h = hs[i]; on = ramp(t, .05 + .2 * i, .2 + .2 * i); person(c, x, 1780 + 26 * (i % 2), 940, hat=h, dress=h == 'lady', collar=h != 'lady', belt=False, look=.9, eyes='dot' if on < .5 else 'wide', shadow=False, mouth='talk' if on > .5 and int(t * 9 + i) % 2 else 'flat', armR=(60, 100) if on > .3 else (10, 6), band=RED if i == 0 else PAPER)
    for i in range(4):
        k = out_back(ramp(t, .10 + .2 * i, .28 + .2 * i), 2); (c.save(), c.translate(190 + 250 * i, 640 - 40 * (i % 2)), c.scale(k, k), ink(c, [(-92, -80), (92, -80), (92, 50), (10, 54), (-26, 104), (-30, 54), (-92, 50)], PAPER, smooth=False, d=(-7, -6), lw=6), eiffel(c, 0, 40, 112, col=INK, line_=INK), c.restore()) if k > 0 else None
def s_tell(c, t, u, d):
    rect(c, 0, 0, W, H, RED); rays(c, 540, 640, 20, 0, 1500, INK, turn=.12 * t, k=.35); z = 1 + .10 * ease(u)
    with Cam(c, z, 540, 700): lustig(c, 430, 2240, 1720, look=.15, armL=(8, 6), armR=(8, 6), eyes='shut' if .30 < t < .48 else 'slit')
    hand(c, 850, 700, 1.0, rot=-.12 + .05 * math.sin(t * 5), pose='point', sleeve=INK)
A = lambda l, i, b=.06: l.at(i) - b
SHOTS = [(0, s_tower), (A(hook, 6), s_says), (A(hook, 9), s_receipt), (story.t0 - .06, s_stage), (A(story, 7), s_official), (A(story, 14), s_scrap), (A(story, 23), s_buys), (piles.t0 - .06, s_trays), (key.t0 - .06, s_page1), (A(key, 4), s_caught), (A(key, 7), s_locker), (A(key, 13), s_inside),
         (sheet_.t0 - .06, s_rope), (A(sheet_, 14), s_wipe), (A(sheet_, 19), s_again), (alca.t0 - .06, s_years20), (A(alca, 3), s_rock), (A(alca, 4), s_300), (tower.t0 - .06, s_lonely), (A(tower, 3), s_book), (A(tower, 10), s_years), (arch.t0 - .06, s_shelves), (A(arch, 11), s_nothing), (A(arch, 16), s_nobuyer),
         (fair.t0 - .06, s_scales), (A(fair, 6), s_shame), (name.t0 - .06, s_names), (end.t0 - .06, s_trick), (A(end, 8), s_story), (A(end, 14), s_works), (A(end, 18), s_tell)]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, turns=dict(s_receipt='ink', s_stage='up', s_trays='ink', s_caught='left', s_rope='left', s_years20='left', s_lonely='down', s_shelves='left', s_scales='left', s_names='ink', s_trick='up', s_works='left'))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__': main(globals(), 'cgs02')
