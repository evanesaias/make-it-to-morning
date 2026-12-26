"""Petty Gods, sample Short: Arachne. python3 pgs01.py info | sheet .3,.8 | render out.mp4 [t0 t1]"""
import sys, re
from pg_kit import *
G = .07
PLAN = [('hook', .12, .25), ('girl', G, .22), ('they', G, .16), ('a1', G, .45), ('cup', G, .55), ('door', G, .18), ('o1', G, .20), ('a2', G, .40), ('grow', G, .70), ('t1', G, .75), ('race', G, .35), ('look', G, .85), ('rip', G, .45), ('touch', G, .55), ('t2', G, .55), ('now', G, .30), ('end', G, 1.1)]
L, TOTAL = timeline('pgs01', PLAN, .05); TOTAL = round(TOTAL * 30) / 30; NOW = [0]
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
def A(key, w, n=1): return [a for q, a, _ in L[key].words if norm(q) == w][n - 1]
S0, S1 = (lambda k: L[k].t0), (lambda k: L[k].t1)
def since(key, w=None, n=1): return NOW[0] - (A(key, w, n) if w else S0(key))
def on(key, w=None, n=1, d=.3, lead=.06): return ease((since(key, w, n) + lead) / d)
talk = lambda k: 'talk' if S0(k) - .03 < NOW[0] < S1(k) else None
# ---- places ----
def corner(c, t, k=1, lines_=True):
    """The corner of a room, now, at night. Yours."""
    rect(c, 0, 0, W, H, SEA); poly(c, [(0, 0), (W, 0), (W, 240), (430, 330), (0, 250)], mix(SEA, BLK, .35), 0); line(c, [(430, 330), (430, 1300)], 8, mix(SEA, BLK, .5)); line(c, [(0, 250), (430, 330), (W, 240)], 8, mix(SEA, BLK, .5))
    glow(c, 800, 1000, 620, GOLD, .28); c.save(); c.translate(60, 210); rect(c, 560, 740, 470, 620, CRM, 11); rect(c, 596, 776, 398, 548, rgb('173F63'), 9); circ(c, 860, 900, 62, CRM, 0); circ(c, 838, 888, 56, rgb('173F63'), 0); [circ(c, x, y, 5, CRM, 0) for x, y in ((650, 850), (720, 1010), (930, 1080), (680, 1180), (960, 820))]; rect(c, 780, 776, 26, 548, CRM, 8); rect(c, 596, 1036, 398, 26, CRM, 8); rect(c, 530, 1352, 530, 46, CRM, 10); c.restore()
    web(c, 430, 330, 720, k, CRM, 5, 10, -.08, 1.95, 9)
def temple(c, t, y=1330):
    rect(c, 0, 0, W, H, CLAY); glow(c, 540, 700, 760, GOLD, .45); ground(c, y)
def loom(c, x, y, s, k, cloth=None, bob=0):
    """The Greek kind: threads hang down and are kept straight by weights. k: how much cloth."""
    with At(c, x, y, s):
        [rect(c, q, -760, 34, 760, CLAY3, 9) for q in (-300, 266)]; h = 500 * k
        [ (line(c, [(-240 + 40 * i, -720), (-240 + 40 * i, -120)], 5, CRM), blob(c, [(-240 + 40 * i, -124), (-226 + 40 * i, -86), (-240 + 40 * i, -70), (-254 + 40 * i, -86)], CLAY2, 6)) for i in range(13)]
        if k > 0: rect(c, -256, -720, 512, h + 6, CRM, 9); c.save(); c.rectangle(-250, -716, 500, h); c.clip(); (cloth or plain)(c); c.restore()
        rect(c, -340, -780, 680, 42, CLAY3, 9)
        if bob: xx = 220 * math.sin(bob); poly(c, [(xx - 60, -716 + h), (xx, -734 + h), (xx + 60, -716 + h), (xx, -698 + h)], GOLD, 7)
def plain(c):
    for i in range(9): rect(c, -256, -700 + 62 * i, 512, 22, (BLUE, WINE, CLAY)[i % 3]); [poly(c, [(-250 + 50 * j, -660 + 62 * i), (-225 + 50 * j, -676 + 62 * i), (-200 + 50 * j, -660 + 62 * i)], BLK, 0) for j in range(10)] if i % 2 else None
def god(c, x, y, s, t=0, col=WINE, bolt=True, mood='smug', mth='smirk'):
    """Zeus, as he sees himself."""
    with At(c, x, y, s):
        blob(c, [(-120, 260), (-104, 90), (0, 60), (104, 90), (120, 260)], col, 9); blob(c, [(-98, 10), (-88, -90), (0, -122), (88, -90), (98, 10), (70, 128), (0, 176), (-70, 128)], BLK, 8); blob(c, [(-78, -20), (-62, -84), (0, -98), (62, -84), (78, -20), (56, 50), (0, 62), (-56, 50)], SKIN, 7); [eye(c, k * 34, -16, .72, (0, 0), mood, k, 1) for k in (-1, 1)]; line(c, [(0, -4), (10, 20), (0, 24)], 6); lips(c, 0, 44, .7, mth); [poly(c, [(-60 + 40 * i, -96), (-50 + 40 * i, -142), (-26 + 40 * i, -100)], GOLD, 6) for i in range(3)]
        if bolt: poly(c, [(150, -90), (90, 40), (134, 34), (104, 150), (196, 0), (150, 6), (190, -90)], GOLD, 8)
def glory(c):
    rect(c, -256, -720, 512, 520, GOLD); [poly(c, [(0, -470), (900 * math.cos(a), -470 + 900 * math.sin(a)), (900 * math.cos(a + .16), -470 + 900 * math.sin(a + .16))], mix(GOLD, CRM, .55), 0) for a in [i * .33 for i in range(20)]]; god(c, 0, -470, 1.0)
def swan(c, x, y, s, t=0):
    """A swan with a beard. Nobody was fooled."""
    with At(c, x, y, s): blob(c, [(-170, 20), (-120, -70), (20, -80), (150, -30), (220, -90), (190, 40), (80, 90), (-80, 90)], CRM, 9); [line(c, [(-30 + 50 * i, -30), (30 + 50 * i, 30), (90 + 34 * i, 10)], 7, BLK, True) for i in range(2)]; tube(c, [(-130, 0), (-190, -90), (-130, -170), (-160, -240)], 44, CRM); circ(c, -170, -262, 56, CRM, 9); blob(c, [(-222, -242), (-170, -222), (-118, -242), (-130, -170), (-170, -136), (-210, -170)], BLK, 6); [eye(c, -170 + k * 24, -276, .5, (.6, 0), 'sly', k, 1) for k in (-1, 1)]; poly(c, [(-190, -244), (-150, -244), (-170, -216)], CLAY, 6); [poly(c, [(-214 + 30 * i, -306), (-206 + 30 * i, -344), (-186 + 30 * i, -310)], GOLD, 6) for i in range(3)]
def bull(c, x, y, s, t=0):
    with At(c, x, y, s): blob(c, [(-190, -40), (-90, -100), (90, -90), (180, -40), (180, 60), (90, 90), (-120, 90), (-190, 40)], CRM, 9); [rect(c, q, 70, 38, 100, CRM, 8) for q in (-140, -60, 70, 130)]; [line(c, [(-176 + k * 40, -130), (-176 + k * 86, -160), (-176 + k * 74, -214)], 20, BLK, True) for k in (-1, 1)]; [line(c, [(-176 + k * 40, -130), (-176 + k * 86, -160), (-176 + k * 74, -214)], 9, GOLD, True) for k in (-1, 1)]; circ(c, -176, -80, 70, CRM, 9, 76); blob(c, [(-240, -70), (-176, -44), (-112, -70), (-126, 26), (-176, 66), (-226, 26)], BLK, 6); [eye(c, -176 + k * 28, -98, .55, (0, 0), 'wide', k, 1) for k in (-1, 1)]; [poly(c, [(-218 + 30 * i, -142), (-210 + 30 * i, -180), (-190 + 30 * i, -146)], GOLD, 6) for i in range(3)]
def scandal(c):
    rect(c, -256, -720, 512, 520, BLUE); rect(c, -256, -470, 512, 14, CRM); swan(c, 60, -540, .52); bull(c, 50, -330, .60)
# ---- shots ----
def s1(c, t, u, d):
    z = lerp(1.15, 1.95, ease(u)); c.save(); c.translate(lerp(500, 540, u), 700); c.scale(z, z); c.translate(-500, -690); corner(c, t); spider(c, 500, 680 + 6 * math.sin(t * 2), .62, t, 'ok', 'flat', (.2, .3), .5); c.restore(); clay(c)
def s2(c, t, u, d):
    """Same place in the picture, same ribbon, same mole."""
    temple(c, t); glow(c, 540, 640, 620, CRM, .6); z = lerp(1.9, 1.35, ease(u)); bust(c, 540, 700, z, 'arachne', 'ok', 'smile', (.1, .2), t); text(c, 'ARACHNE', 540, 300, 170, CRM, k=out_back((since('girl', 'arachne') + .06) / .25, 2)) if since('girl', 'arachne') > -.06 else None; frame(c, t)
def s3(c, t, u, d):
    temple(c, t); [ (rect(c, x, 300, 60, 1040, CLAY3, 9), [circ(c, x + 30 + a, 330 + b, 130, rgb('4C9A5B'), 9) for a, b in ((-90, 0), (80, -40), (0, 90))]) for x in (40, 960)]
    k = [out_back((t - .15 - .18 * i) / .3, 1.6) for i in range(4)]; [face(c, x, lerp(y + 400, y, clamp(q, 0, 1.2)), .66, 'nymph', 'wide', 'o', (lk, .6), t + i, .1 * lk) for i, (x, y, lk, q) in enumerate(zip((150, 330, 760, 930), (640, 500, 500, 640), (.8, .4, -.4, -.8), k)) if q > .02]
    loom(c, 540, 1330, .92, .35 + .3 * u, plain, t * 7); body(c, 540, 1480, .74, 'arachne', 'shut', 'smile', (0, .4), t, L=(370 + 40 * math.sin(t * 9), 900 + 30 * math.cos(t * 9)), R=(710 - 40 * math.sin(t * 9 + 1), 900 + 30 * math.cos(t * 9 + 1))); frame(c, t)
def s4(c, t, u, d):
    """Her hands."""
    rect(c, 0, 0, W, H, BLUE); [line(c, [(60 + 64 * i, 0), (60 + 64 * i, H)], 7, CRM) for i in range(16)]; h = 700 + 160 * u
    c.save(); c.rectangle(0, 0, W, h); c.clip()
    for j in range(12): y = h - 86 * (j + 1); rect(c, 0, y, W, 86, (WINE, CLAY, GOLD, CRM)[j % 4], 7); [poly(c, [(-40 + 108 * i, y + 78), (14 + 108 * i, y + 12), (68 + 108 * i, y + 78)], (CRM, BLK, WINE, BLUE)[j % 4], 0) for i in range(11)]
    c.restore(); a = t * 10; x1, x2 = 300 + 190 * math.sin(a), 780 + 190 * math.sin(a + 1.1); line(c, [(x1, h + 40), ((x1 + x2) / 2, h + 130), (x2, h + 40)], 11, RIB, True); [arm(c, sx, 1900, hx, h + 90 + 34 * math.cos(a + q), CRM, 88, None, -1 if sx < 500 else 1) for sx, hx, q, b in ((60, x1, 0, .5), (1020, x2, 1.1, -.5))]; frame(c, t)
def bubble(c, x, y, w, h, tip, col=CRM): blob(c, [(x - w / 2, y), (x - w * .36, y - h / 2), (x + w * .36, y - h / 2), (x + w / 2, y), (x + w * .36, y + h / 2), (x - w * .36, y + h / 2)], col, 10); poly(c, [(x - 40, y + h / 2 - 16), (x + 40, y + h / 2 - 16), tip], col, 0); line(c, [(x - 42, y + h / 2 - 6), tip, (x + 42, y + h / 2 - 6)], 10)
def s5(c, t, u, d):
    temple(c, t); glow(c, 540, 800, 700, CRM, .4); [body(c, x, 1480, .92, 'nymph', 'ok', 'talk' if i == 0 else 'smile', (lk, 0), t + i, L=(x - 130, 1150), R=(x + 150, 960 + 24 * math.sin(t * 8))) for i, (x, lk) in enumerate(((270, .6), (820, -.6)))]
    if since('they', 'athena') > -.3: q = out_back((since('they', 'athena') + .3) / .25, 1.6); 
    if since('they', 'athena') > -.3:
        with At(c, 560, 400, q): bubble(c, 0, 0, 600, 330, (-210, 240)); face(c, -150, 40, .50, 'athena', 'smug', 'smirk', (0, 0), 1); text(c, '100%', 130, 20, 88, WINE, None)
    frame(c, t)
def s6(c, t, u, d):
    k = since('a1', 'im') > -.08; rect(c, 0, 0, W, H, CLAY)
    if k: rect(c, 0, 0, W, H, RIB); [poly(c, [(540, 800), (540 + 2000 * math.cos(a + t * .15), 800 + 2000 * math.sin(a + t * .15)), (540 + 2000 * math.cos(a + .2 + t * .15), 800 + 2000 * math.sin(a + .2 + t * .15))], mix(RIB, CLAY, .5), 0) for a in [i * .4488 for i in range(14)]]
    else: glow(c, 540, 800, 800, GOLD, .5)
    z = 1.75 + (.22 * out_back(clamp(since('a1', 'im') / .25), 1.8) if k else 0); bust(c, 540, 800, z, 'arachne', 'smug' if k else 'ok', talk('a1') or 'smirk', (0, 0), t, .06 if k else -.05, L=(330, 1420) if not k else (400, 1330), R=(750, 1420) if not k else (690, 1330))
    if S1('a1') < NOW[0]: [face(c, x, 1370, .55, 'nymph', 'wide', 'o', (lk, -.8), t, 0) for x, lk in ((150, .6), (930, -.6))]
    frame(c, t)
def s7(c, t, u, d):
    """Olympus. A cup goes down."""
    rect(c, 0, 0, W, H, rgb('F6C89A')); glow(c, 540, 560, 800, CRM, .9); [column(c, x, 230, 1300, 120) for x in (110, 970)]; [circ(c, x + 14 * math.sin(t + x), y, r, CRM, 0) for x, y, r in ((60, 1400, 190), (330, 1470, 220), (640, 1450, 230), (930, 1420, 210), (500, 1650, 330), (100, 1700, 300), (980, 1700, 300))]
    dn = ease(ramp(since('cup', 'puts'), -.05, .55)); done = since('cup', 'cup') > .12; body(c, 520, 1420, 1.0, 'athena', 'angry' if done else ('ok' if dn < .3 else 'sly'), 'flat', (0, .1), t, R=(lerp(640, 760, dn), lerp(860, 1130, dn)), L=(380, 1130)); hx, hy = lerp(640, 760, dn), lerp(860, 1130, dn); rect(c, 640, 1180, 330, 36, CLAY3, 9); poly(c, [(hx - 66, hy - 70), (hx + 66, hy - 70), (hx + 40, hy + 14), (hx - 40, hy + 14)], BLK, 8); rect(c, hx - 60, hy - 50, 120, 14, CLAY); rect(c, hx - 34, hy + 14, 68, 32, BLK, 6)
    owl(c, 250, 1190, 1.25, t, 'wide' if done else 'ok')
    if done: [line(c, [(hx - 20 + 14 * i, hy - 66), (hx - 30 + 26 * i, hy - 30), (hx - 14 + 20 * i, hy)], 5, CRM) for i in (0, 1, 2)]
    frame(c, t)
def house(c, t): rect(c, 0, 0, W, H, SEA); [circ(c, x, y, 5, CRM, 0) for x, y in ((90, 220), (260, 330), (830, 200), (980, 380), (560, 170), (140, 470))]; circ(c, 860, 330, 84, CRM, 0); ground(c, 1330)
def s8(c, t, u, d):
    house(c, t); rect(c, 560, 430, 520, 900, CRM, 11); poly(c, [(510, 440), (820, 230), (1130, 440)], CLAY2, 11); rect(c, 690, 640, 300, 690, CLAY3, 11); [line(c, [(690 + 100 * i, 650), (690 + 100 * i, 1320)], 5) for i in (1, 2)]; circ(c, 730, 1000, 16, GOLD, 7)
    kn = [A('door', 'knocks') + q for q in (-.02, .20, .42)]; h = max(math.exp(-abs(NOW[0] - q) * 22) for q in kn); old(c, 350, 1345, 1.0, t, R=(570 + 70 * h, 920), look=(.7, 0)); [line(c, [(666 - 14 * i, 850 - 40 * i), (640 - 26 * i, 820 - 52 * i)], 10, CRM) for i in range(3)] if h > .3 else None; frame(c, t, SEA, CLAY)
def old(c, x, y, s, t, mood='ok', mth='smile', R=None, look=(0, 0), tilt=.10):
    """The old lady, and somebody in a very small shawl."""
    line(c, [(x - 170 * s, y - 470 * s), (x - 190 * s, y)], 28 * s); line(c, [(x - 170 * s, y - 470 * s), (x - 190 * s, y)], 12 * s, CLAY); body(c, x, y, s * .92, 'old', mood, mth, look, t, L=(x - 172 * s, y - 440 * s), R=R, tilt=tilt, h=470); owl(c, x + 190 * s, y + 4 * s, .80 * s, t, 'ok', True)
def s9(c, t, u, d):
    rect(c, 0, 0, W, H, VIO); glow(c, 540, 800, 800, GREY, .55); bust(c, 540, 800, 1.7 + .1 * u, 'old', 'ok' if since('o1', 'she') < 0 else 'sly', talk('o1') or 'smile', (0, 0), t, .05 * math.sin(t * 2)); owl(c, 920, 1400, 1.5, t, 'ok', True); frame(c, t, GREY)
def s10(c, t, u, d):
    rect(c, 0, 0, W, H, CLAY); glow(c, 540, 800, 800, GOLD, .5); loom(c, 830, 1330, .8, .6, plain); q = .5 + .5 * math.sin(t * 7); bust(c, 500, 800, 1.6 + .1 * u, 'arachne', 'smug', talk('a2') or 'smirk', (.1, 0), t, -.07, L=(150, 1010 - 40 * q)); frame(c, t)
def s11(c, t, u, d):
    """She grows."""
    k = ease(clamp((since('grow', 'starts') + .1) / 1.5)); b = since('grow', 'grow') > .22; house(c, t); sh = 6 * k * math.sin(t * 50); glow(c, 540, 800, 900 * k + 10, GOLD, .7 * k)
    if not b: old(c, 540 + sh, 1345 + 120 * k, .9 + 1.0 * k, t, 'sly', 'smile', look=(0, .2), tilt=.10 * (1 - k)); body(c, 130, 1420, .5, 'arachne', 'ok' if k < .4 else 'wide', 'smirk' if k < .4 else 'o', (.8, -.6 * k), t)
    else:
        q = since('grow', 'grow') - .22; [poly(c, [(540, 760), (540 + 2200 * math.cos(a + t * .3), 760 + 2200 * math.sin(a + t * .3)), (540 + 2200 * math.cos(a + .16 + t * .3), 760 + 2200 * math.sin(a + .16 + t * .3))], GOLD, 0) for a in [i * .393 for i in range(16)]]; athena_big(c, t, out_back(q / .3, 1.4), 'smug', 'flat'); r = random.Random(3); [blob(c, [(x + a, y + b_) for a, b_ in ((-50, 0), (0, -30), (50, 6), (4, 34))], GREY, 7) for x, y in [(540 + (1 + q * 3) * r.uniform(-260, 260), 800 + (1 + q * 3) * r.uniform(-260, 260)) for _ in range(12)]] if q < .5 else None; body(c, 130, 1420, .5, 'arachne', 'wide', 'o', (.8, -1), t)
    frame(c, t, GOLD if b else SEA, BLK if b else CLAY)
def athena_big(c, t, k=1, mood='smug', mth='flat', look=(-.5, .8)): body(c, 600, 1700, 1.55 * k, 'athena', mood, mth, look, t, L=(330, 1130), R=(890, 1130)); owl(c, 900, 1420, 1.2 * k, t, 'ok')
def s12(c, t, u, d):
    rect(c, 0, 0, W, H, CLAY2); [poly(c, [(600, 640), (600 + 2200 * math.cos(a + t * .2), 640 + 2200 * math.sin(a + t * .2)), (600 + 2200 * math.cos(a + .16 + t * .2), 640 + 2200 * math.sin(a + .16 + t * .2))], GOLD, 0) for a in [i * .393 for i in range(16)]]; athena_big(c, t, 1 + .06 * u, 'smug', talk('t1') or 'smirk'); body(c, 130, 1420, .5, 'arachne', 'wide' if t < .7 else 'angry', 'o' if t < .7 else 'flat', (.8, -1), t); frame(c, t, GOLD)
def s13(c, t, u, d):
    """Two looms."""
    rect(c, 0, 0, W, 716, BLUE); rect(c, 0, 716, W, H, CLAY); a = t * 11
    c.save(); c.rectangle(0, 96, W, 616); c.clip(); glow(c, 300, 400, 600, GOLD, .4); loom(c, 760, 740, .72, .1 + .5 * u, glory, a); body(c, 330, 900, .74, 'athena', 'sly', 'flat', (.8, 0), t, R=(610 + 50 * math.sin(a), 400), L=(560 + 50 * math.sin(a + 1), 520)); c.restore()
    c.save(); c.rectangle(0, 720, W, 640); c.clip(); glow(c, 760, 1040, 600, CRM, .4); loom(c, 320, 1360, .72, .1 + .5 * u, scandal, a + 1); body(c, 760, 1500, .74, 'arachne', 'smug', 'smirk', (-.8, 0), t, L=(470 + 50 * math.sin(a + 2), 1010), R=(530 + 50 * math.sin(a + 3), 1130)); c.restore(); rect(c, 0, 700, W, 30, BLK); ground(c, 1360); frame(c, t)
    if since('race', 'one') > -.05 and since('race', 'athena') < -.1: text(c, 'GODDESS', 250, 160, 84, GOLD, k=on('race', 'one')); text(c, 'GIRL', 860, 800, 96, CRM, k=on('race', 'one', 2)) if since('race', 'one', 2) > -.05 else None
def cloth_(c, fn, t, u, bg):
    rect(c, 0, 0, W, H, bg); glow(c, 540, 720, 900, CRM, .4); z = 1.72 + .10 * u; c.save(); c.translate(540, 760); c.scale(z, z); c.translate(0, 460); rect(c, -262, -728, 524, 536, BLK); c.rectangle(-250, -716, 500, 512); c.clip(); fn(c); c.restore(); w = 1.72 + .10 * u; [line(c, [(540 + (-240 + 40 * i) * w, 760 + 256 * w), (540 + (-240 + 40 * i) * w, 760 + 256 * w + 90)], 9, CRM) for i in range(13)]
def s14(c, t, u, d): cloth_(c, glory, t, u, BLUE); [star(c, x, y, 46 + 20 * math.sin(t * 7 + x), CRM) for x, y in ((230, 480), (860, 560), (250, 1010), (880, 960))]; frame(c, t)
def star(c, x, y, r, col): poly(c, [(x + (r if i % 2 == 0 else r * .2) * math.cos(i * math.pi / 4), y + (r if i % 2 == 0 else r * .2) * math.sin(i * math.pi / 4)) for i in range(8)], col, 5)
def s15(c, t, u, d):
    rect(c, 0, 0, W, H, CLAY); q = since('race', 'doing')
    if q < .9: k = ease(q / .4); rect(c, 0, 0, W, H, BLUE); swan(c, 560 + 14 * math.sin(t * 3), 960, 1.75, t); [face(c, x, 330, .5, 'nymph', 'wide', 'o', (lk, .8), t) for x, lk in ((820, -.3), (960, -.6))]
    else: rect(c, 0, 0, W, H, WINE); bull(c, 600 + 10 * math.sin(t * 3), 820, 1.8, t); owl(c, 860, 1420, 1.7, t, 'wide', False, ease((since('race', 'youd') + .1) / .25))
    frame(c, t)
def s16(c, t, u, d):
    """Looking for a mistake."""
    q = since('look', 'thread') ; rect(c, 0, 0, W, H, BLUE); x = 540 + 120 * math.sin(t * 1.7); [rect(c, 0, 96 + 96 * j, W, 96, (WINE, CLAY, GOLD, CRM)[j % 4], 6) for j in range(16)]; [line(c, [(40 + 50 * i, 96), (40 + 50 * i, H)], 4, BLK, a=.45) for i in range(22)]
    if q < -.1: body(c, 560, 2060, 1.75, 'athena', 'sly', 'flat', (-.9 * math.cos(t * 2.5), .5), t, L=(260, 1240), R=(860, 1260), tilt=-.10)
    else:
        z = 3.4; glow(c, 540, 800, 700, BLK, .5); [eye(c, 540 + k * 235, 800, 5.2, (math.sin(t * 6), .1), 'wide', k, 1, GOLD) for k in (-1, 1)]; [line(c, [(0, 560 + 130 * i), (W, 560 + 130 * i)], 7, (RIB, CRM)[i % 2]) for i in range(5)]
    frame(c, t)
def s17(c, t, u, d):
    k = since('look', 'one') > .05; rect(c, 0, 0, W, H, CLAY2); glow(c, 700, 700, 800, GOLD, .3); sh = 5 * math.sin(t * 55) * k; tw = (.9 if k and math.sin(t * 24) > 0 else 1); bust(c, 700 + sh, 830, 1.5, 'athena', 'angry' if k else 'ok', 'grit' if k else 'flat', (-.6, .3), t, .03 * sh / 5); body(c, 220, 1440, .72, 'arachne', 'smug', 'smirk', (.7, -.5), t, L=(176, 1200), R=(264, 1200)); 
    if since('look', 'there') > -.05: text(c, 'PERFECT', 540, 300, 190, CRM, k=out_back((since('look', 'one') + .1) / .22, 2.2), rot=-.04) if since('look', 'one') > -.1 else None
    frame(c, t)
def s18(c, t, u, d):
    k = since('rip', 'rips') > -.05; 
    if not k: rect(c, 0, 0, W, H, GOLD); athena_big(c, t, 1.0, 'angry', 'grit', (0, .3)); frame(c, t, GOLD); return
    q = since('rip', 'rips') + .05; o = 30 + 520 * out_cubic(q / 1.2); rect(c, 0, 0, W, H, BLK); glow(c, 540, 800, 800, RIB, .6); r = random.Random(5); jag = [(40 * (-1) ** i + r.uniform(-14, 14), 96 + 110 * i) for i in range(16)]
    for k_ in (-1, 1):
        c.save(); c.translate(540 + k_ * o * .55, 0); c.rotate(k_ * .10 * ease(q / 1.2)); p = [(k_ * 900, 96)] + jag + [(k_ * 900, 1840)]; c.new_path(); c.move_to(*p[0]); [c.line_to(*a) for a in p[1:]]; c.close_path(); c.save(); c.clip(); c.translate(0, 1510); c.scale(2.2, 2.2); c.translate(0, -90); scandal(c); c.restore(); line(c, jag, 14, CRM); [line(c, [(a, b), (a - k_ * r.uniform(40, 110), b + r.uniform(-20, 40))], 6, (RIB, CRM, GOLD)[i % 3]) for i, (a, b) in enumerate(jag)]; arm(c, k_ * 640, 1500, k_ * 90, 640, BLUE, 80, None, k_); c.restore()
    text(c, 'RRRIP', 540, 300, 230, CRM, RIB, k=out_back(q / .2, 2), rot=-.05) if q < .9 else None; frame(c, t)
def s19(c, t, u, d):
    """One finger."""
    rect(c, 0, 0, W, H, VIO); k = ease(clamp((since('touch', 'touches') + .35) / .5)); glow(c, 470, 640, 800, GOLD, .15 + .7 * k * (since('touch', 'touches') > .1)); bust(c, 440, 830, 1.55, 'arachne', 'wide', 'o', (.7, -.7), t); hx, hy = lerp(980, 560, k), lerp(280, 680, k); line(c, [(1180, 100), (hx + 60, hy - 60)], 150); line(c, [(1180, 100), (hx + 60, hy - 60)], 122, SKIN); line(c, [(hx + 60, hy - 60), (hx, hy)], 60); line(c, [(hx + 60, hy - 60), (hx, hy)], 40, SKIN); star(c, hx, hy, 90 + 30 * math.sin(t * 14), GOLD) if k > .95 else None; frame(c, t, VIO, GOLD)
def s20(c, t, u, d):
    """Hair, hands."""
    b = clamp((since('touch', 'hair') + .1) / 1.1); f = since('touch', 'fingers'); rect(c, 0, 0, W, H, VIO); glow(c, 540, 820, 800, GOLD, .35)
    if f < -.25:
        bust(c, 540, 830, 1.55, 'arachne', 'sad', 'sad', (0, .5), t, 0, b); r = random.Random(2)
        for i in range(16): q = clamp(b * 1.6 - r.uniform(0, .5)); x, y = 540 + r.uniform(-230, 230), 620 + r.uniform(-60, 120) + 900 * q * q; line(c, [(x, y), (x + 26 * math.sin(t * 5 + i), y + 60), (x + 8, y + 130)], 12, BLK, True) if q > .02 else None
    else:
        k = ease(clamp((f + .2) / 1.0)); 
        for m in (-1, 1):
            x0, y0 = 540 + m * 210, 1330; line(c, [(540 + m * 300, 1900), (x0, y0)], 120); line(c, [(540 + m * 300, 1900), (x0, y0)], 94, SKIN); circ(c, x0, y0, 92, SKIN, 10)
            for i in range(4): a = -math.pi / 2 + m * (-.62 + .42 * i); l = lerp(120, 560 + 60 * (i in (1, 2)), k); j = .5 * k * (1 if i > 1 else -1) * m; p = [(x0 + 60 * math.cos(a), y0 + 60 * math.sin(a)), (x0 + l * .55 * math.cos(a - j), y0 + l * .55 * math.sin(a - j)), (x0 + l * math.cos(a + .1 * math.sin(t * 9 + i)), y0 + l * math.sin(a + .1 * math.sin(t * 9 + i)))]; line(c, p, lerp(66, 46, k), BLK, True); line(c, p, lerp(46, 24, k), mix(SKIN, CLAY, k), True)
    frame(c, t, VIO, GOLD)
def s21(c, t, u, d):
    """An empty dress, and a ribbon that moves."""
    rect(c, 0, 0, W, H, VIO); glow(c, 540, 1050, 700, GOLD, .4); ground(c, 1330); k = ease(clamp((since('touch', 'dress') + .1) / .8)); h = lerp(560, 130, k); s = 1.2; e = since('touch', 'something')
    blob(c, [(540 - lerp(100, 300, k), 1340 - h * s), (540 - 40, 1340 - (h + 26 * (1 - k)) * s), (540 + 40, 1340 - (h - 26 * k) * s), (540 + lerp(100, 300, k), 1340 - h * s * .9), (540 + lerp(190, 390, k), 1350), (540 - lerp(190, 390, k), 1350)], CRM, 11); [line(c, [(540 + a * lerp(70, 220, k), 1340 - h * s * .8), (540 + a * lerp(140, 330, k), 1330)], 6, mix(CRM, BLK, .5), True) for a in (-1, -.4, .3, .9)]; line(c, [(540 - lerp(170, 370, k), 1300), (540 + lerp(170, 370, k), 1300)], 26, BLUE)
    if e > -.1: q = ease(clamp((e + .1) / 1.1)); spider(c, 540, lerp(1290, 1105, q), .60, t, 'sad', 'sad', (0, .4), 1)
    else: ribbon(c, 540, 1340 - h * s - 40, 1.2, .1, t)
    frame(c, t, VIO, GOLD)
def s22(c, t, u, d):
    rect(c, 0, 0, W, H, CLAY2); glow(c, 540, 500, 900, GOLD, .5); bust(c, 540, 600 + 20 * u, 1.75, 'athena', 'smug', talk('t2') or 'smirk', (0, 1), t, 0, 0, scales=False); glow(c, 540, 1190, 330, CRM, .95); line(c, [(-40, 1560), (330, 1330)], 150); line(c, [(-40, 1560), (330, 1330)], 124, SKIN); blob(c, [(260, 1300), (380, 1270), (640, 1272), (800, 1240), (820, 1290), (700, 1370), (400, 1400), (280, 1390)], SKIN, 11); spider(c, 545, 1205, .52, t, 'wide', 'flat', (0, -1), .4); frame(c, t, GOLD)
def s23(c, t, u, d):
    """Down through the centuries on one thread."""
    k = ease(u); y = k * 3 * 1130; c.save(); c.translate(0, -y); rect(c, 0, -200, W, 8000, SEA)
    def row(j, fn): c.save(); c.translate(0, 1130 * j); fn(); c.restore()
    def f0(): rect(c, 0, -100, W, 1240, CLAY); [column(c, x, 500, 1080, 90) for x in (150, 400, 650, 900)]; poly(c, [(60, 500), (540, 290), (1000, 500)], CRM, 11); rect(c, 0, 1080, W, 60, BLK)
    def f1(): rect(c, 0, 10, W, 1120, WINE); [rect(c, x, 420 if i % 2 else 540, 220, 700, GREY, 11) for i, x in enumerate((60, 300, 540, 800))]; [rect(c, x + 24 + 62 * j, 384 if i % 2 else 504, 40, 44, GREY, 8) for i, x in enumerate((60, 300, 540, 800)) for j in range(3)]; [rect(c, x, 700, 40, 90, GOLD, 8) for x in (150, 390, 640, 890)]; rect(c, 0, 1080, W, 60, BLK)
    def f2(): rect(c, 0, 10, W, 1120, BLUE); [rect(c, x, 1100 - h, 190, h, BLK, 0) for x, h in ((20, 700), (230, 520), (440, 820), (660, 600), (870, 740))]; [rect(c, x + 24 + 52 * i, 1130 - h + 70 * j, 26, 36, GOLD, 0) for x, h in ((20, 700), (230, 520), (440, 820), (660, 600), (870, 740)) for i in range(3) for j in range(int(h / 80)) if (i * 3 + j * 5 + x) % 4]; rect(c, 0, 1080, W, 60, BLK)
    row(0, f0); row(1, f1); row(2, f2); c.translate(0, 3 * 1130); corner(c, t, .75 + .25 * k); c.restore(); x = 540 + 60 * math.sin(t * 2.6) - 40 * ease((u - .8) / .2); line(c, [(540, -20), (x, 700)], 6, CRM, True); spider(c, x, 760, .5, t, 'ok', 'flat', (0, .6), .8, True); frame(c, t, CLAY)
def s24(c, t, u, d):
    corner(c, t); spider(c, 395 + 60 * math.sin(t * 1.6), 690 + 90 * math.cos(t * 1.6), .55, t, 'shut' if t < 0 else 'ok', 'flat', (math.sin(t * 1.6), .3), 1.2); clay(c)
def s25(c, t, u, d):
    """She looks at us, exactly where the film began."""
    k = ease(clamp((since('end', 'mistake') + .5) / .6)); f = ease(clamp((t - (d - .5)) / .5)); z = lerp(1.6, 1.15, ease(u)); c.save(); c.translate(500, 700); c.scale(z, z); c.translate(-500, -690); corner(c, t); spider(c, 500, 680 + 6 * math.sin(t * 2), .62, t, 'smug' if k > .5 and f < .5 else 'ok', 'smirk' if k > .5 and f < .5 else 'flat', (.2, .3), .5); star(c, 760, 560, 44 * math.sin(math.pi * clamp((since('end', 'mistake') - .5) / .5)) + .1, CRM) if 0 < since('end', 'mistake') - .5 < .5 else None; c.restore(); clay(c)
SHOTS = [(0, s1), (S0('girl') - .08, s2), (A('girl', 'and') - .06, s3), (A('girl', 'just') - .1, s4), (S0('they') - .08, s5), (S0('a1') - .08, s6), (S0('cup') - .10, s7), (S0('door') - .10, s8), (S0('o1') - .08, s9), (S0('a2') - .08, s10), (S0('grow') - .10, s11), (S0('t1') - .10, s12), (S0('race') - .10, s13), (A('race', 'athena') - .10, s14), (A('race', 'arachne') - .10, s15), (S0('look') - .10, s16), (A('look', 'there') - .25, s17), (S0('rip') - .10, s18), (S0('touch') - .10, s19), (A('touch', 'her') - .10, s20), (A('touch', 'her', 3) - .10, s21), (S0('t2') - .10, s22), (S0('now') - .12, s23), (S0('end') - .10, s25)]
SHOTS = [(round(a * 30) / 30, f) for a, f in SHOTS]; STARTS = [a for a, _ in SHOTS] + [TOTAL]; CH = captions(L)
def draw(c, t):
    NOW[0] = t; i = max(k for k, a in enumerate(STARTS[:-1]) if a <= t + 1e-4); a, b = STARTS[i], STARTS[i + 1]; c.save(); SHOTS[i][1](c, t - a, clamp((t - a) / (b - a)), b - a); c.restore(); draw_caps(c, CH, t)
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'info': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]; print(TOTAL)
    if m == 'sheet': w = [float(x) for x in sys.argv[2].split(',')]; stills(draw, [a + (b - a) * q for a, b in zip(STARTS, STARTS[1:]) for q in w], 'out/_pg.jpg', 6, .30)
    if m == 'at': stills(draw, [float(x) for x in sys.argv[2:]], 'out/_pg.jpg', 6, .30)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
