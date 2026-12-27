"""DL03, part d: the strip of paper, and the bills."""
from ddl03_base import *
from ddl03_a import card
from ddl03_b import policy
def s_why(c, t, u, d): sheet(c, ROSE, 'dots'); strip(c, -40, 130, W + 40, 150, 9, WOOD2, sh=.5); card(c, 1390, 500, .92, '50', True, t, .03, popin('six1', 'fifty')); card(c, 660, 520, .92, '42', False, t, -.03, popin('six1', '42')); chapter_breath(c, t)
def chapter_breath(c, t):
    k = out_back(ramp(t, .10, .50), 1.2) - ease(ramp(t, 3.5, 3.85)) * 1.3
    if .05 < t < 3.9 and k > -.2: x = 250 - 760 * (1 - k); w = width('ONE BREATH', 62) + 110; slab(c, x + 60, 90, x + 130 + w, 196, CREAM, sh=1.1, sd=8); ink(c, 'ONE BREATH', x + 165, 166, 62, NAVY, 'l'); disc(c, x, 143, 100, FOG, 22, sh=1.2); c.save(); c.new_path(); c.arc(x, 143, 92, 0, 7); c.clip(); profile(c, x - 14, 146, .30); c.restore()
def s_paper(c, t, u, d): sheet(c, LEMON, 'dots'); k = ease(ramp(t, .1, .6)); q = ease(ramp(since('six1', 'you', 1), 0, .3)); ribbon(c, 620, 470 + 500 * (1 - k), 900, t, 40, 130, CREAM, v=5); fist(c, 560, 500 + 500 * (1 - k), 1.6, sleeve=CORAL, rot=.5); label(c, 'NOW', 1500, 230, 150, NAVY, LEMON, .04) if t > .5 else None
def s_lip(c, t, u, d):
    sheet(c, FOG2, 'dots'); b = clamp((since('six2', 'blow') + .05) / .4); profile(c, 480, 470, 1.25, blow=b); lx, ly = 700, 596
    if b > 0: [line(c, [(720 + 60 * j + (t * 900 + 300 * i) % 260, 520 - 26 * i + 8 * sin(j + t * 6)) for j in range(6)], 8, WHITE, .8 * b) for i in range(3)]
    ribbon(c, lx, ly, 880, t, lerp(4, 92, b), 62, LEMON, v=12, droop=lerp(270, 10, ease(b)), rise=20 * b); fist(c, lx - 6, ly + 70, .95, sleeve=CORAL, rot=-.1)
def s_steady(c, t, u, d):
    sheet(c, FOG2, 'dots'); profile(c, 420, 500, 1.6, blow=1); [line(c, [(720 + 100 * j, 560 + 34 * (i - 1)) for j in range(int(2 + 10 * ((t * 1.2 + i * .3) % 1)))], 13, WHITE, .9) for i in range(3)]; label(c, 'STEADY', 1330, 380, 130, CREAM, NAVY, -.02) if since('six2', 'steadily') > -.6 else None
def s_flap(c, t, u, d): sheet(c, NAVY, 'dots'); ribbon(c, 160, 500, 1600, t, 150, 190, LEMON, v=12, k=1.8, sh=1.6)
def s_sec(c, t, u, d):
    sky(c, 'storm', t); sea(c, 860, t, 24, 3); a = -.10 - .50 * ease(ramp(t, .6, d)) * sin(t * 2.0 + .2); [line(c, [((x + t * 420) % 2100 - 100, y), ((x + t * 420) % 2100 + 90, y)], 10, WHITE, .75) for x, y in [(260 * i + 130 * (j % 2), 300 + 110 * j) for i in range(8) for j in range(5)] if (x + t * 420) % 2100 - 100 < 440]; eddies(c, 990, 500, 1.15, t, a, clamp(t)); section(c, 990, 500, 1.15, a)
def s_grip(c, t, u, d):
    sky(c, 'storm', t); sea(c, 860, t, 24, 3); k = [.16, .32, .52]
    for i, x in enumerate((360, 960, 1560)): q = out_back((t - .35 * i) / .3, 1.4) if t > .35 * i else 0; (section(c, x, 470, .58 * q, -k[i]), arrow(c, x - 250, 560 + 90 * k[i], 130 + 330 * k[i], 60 + 130 * k[i], LEMON, -k[i] * .9)) if q > .05 else None
def s_blowing(c, t, u, d): sky(c, 'storm', t); shore(c, 800); sea(c, 800, t, 28, 3); bridge(c, 330, 1590, 600, t, tw=lerp(130, 270, u), ph=.10 + t / 5, scale=1.15, tower=370); gust(c, t, 80, 740, 5, 700, .85, curl=False)
def s_band(c, t, u, d):
    sky(c, 'storm', t); gust(c, t, 100, 900, 4, 1300, .4); k = ease(ramp(since('six4', 'slipped'), -.35, .25)); x = 960 + 330 * k + (1 + 3 * u) * 1.6 * sin(t * 23)
    strip(c, -60, 410, 1980, 410, 190, STEEL, sh=1.4); [line(c, [(-60, 340 + 28 * i), (1980, 340 + 28 * i)], 5, shade(STEEL, .16)) for i in range(6)]
    for e in (-1, 1): strip(c, x + e * 60, 500, 960 + e * 420 + 90 * k, 960, 26, IRON, sh=.8)
    if k > 0: [line(c, [(900 + 330 * k * .8 - 40 * i, 330 + 30 * i), (820 + 330 * k * .4 - 40 * i, 330 + 30 * i)], 7, WHITE, .8) for i in range(6)]
    slab(c, x - 120, 292, x + 120, 530, CORAL, sh=1.3, sd=3); [disc(c, x + a, b, 20, IRON, 8, sh=.5) for a in (-84, 84) for b in (326, 496)]; label(c, 'CLACK', x, 180, 110, LEMON, NAVY, -.04) if k > .9 else label(c, 'THE MIDDLE OF THE BRIDGE', 960, 180, 76, CREAM, NAVY, -.01) if since('six4', 'middle') > -.1 else None
def s_gal2(c, t, u, d): sky(c, 'fog', t); shore(c, 800); sea(c, 800, t); bridge(c, 330, 1590, 600, t, amp=36, nodes=6, scale=1.1, tower=370); label(c, 'GALLOP', 960, 180, 110, CREAM, PINE, -.02)
def s_tw2(c, t, u, d): sky(c, 'storm', t); shore(c, 800); sea(c, 800, t, 26, 3); bridge(c, 330, 1590, 600, t, tw=250, ph=.12 + t / 5, scale=1.1, tower=370); label(c, 'TWIST', 960, 180, 110, CORAL, CREAM, .02)
def s_never2(c, t, u, d): sheet(c, INDIGO, 'dots'); gauge(c, 960, 470, 340, 120 * ease(ramp(t, .1, .9)) , shake=1, t=t); k = since('six5', 'blew') > -.2; (strip(c, 520, 800, 1400, 140, 70, RED, sh=1.4) if k else None)
def s_two(c, t, u, d):
    k = since('six5', 'weaker') > -.2; e = ramp(since('six5', 'weaker'), -.2, .2)
    for i, (x0, m, v) in enumerate(((0, 'fog', 50), (960, 'storm', 42))):
        c.save(); c.rectangle(x0, 0, 960, H); c.clip(); 
        if True:
            sky(c, m, t); c.translate(x0 - (0 if i == 0 else 0), 0); shore(c, 800, gap=(250, 700), trees=False); sea(c, 800, t, 20, 2); bridge(c, 200, 760, 620, t, amp=30 if i == 0 else 0, nodes=4, tw=0 if i == 0 else 190 * e, ph=.1 + t / 5, tower=260, scale=.9); gauge(c, 480, 200, 120, v, shake=1, t=t)
        c.restore()
    slab(c, 940, -40, 980, H + 40, LEMON, sh=1, sd=1); label(c, 'ALL DAY', 480, 850, 80, CREAM, PINE); (label(c, 'ONE HOUR', 1440, 850, 80, CREAM, RED) if since('six5', 'hour') > -.4 else None)
def screen(c, t, fps=8, amp=300, per=3.33, k=1.0):
    slab(c, 420, 110, 1500, 800, IRON, sh=1.6, sd=1); c.save(); c.rectangle(456, 146, 1008, 618); c.clip(); q = math.floor(t * fps) / fps; c.translate(456 - 60, 146 - 60); c.scale(.59, .72); g = rgb('B9B5AC'); sheet(c, g); sea(c, 800, q, 14, 1, (rgb('8F8C86'), rgb('75726D'), rgb('5B5954'))); bridge(c, 330, 1590, 600, q, tw=amp, ph=q / per, col=rgb('8C8982'), scale=1.4, tower=370); c.restore(); r = random.Random(int(t * 12)); [line(c, [(r.uniform(470, 1450), 150), (r.uniform(470, 1450) * 0 + r.uniform(470, 1450), 760)], 2, WHITE, .25) for _ in range(2)]
def s_film(c, t, u, d): sheet(c, rgb('2B2631'), 'dots'); screen(c, t); [slab(c, 40 + 380 * i, 960 - 24 * (i % 2), 370 + 380 * i, 1140, CORAL, sh=1, sd=i) for i in range(5)]
def s_book(c, t, u, d):
    sheet(c, rgb('C7D6B4'), 'grid'); cut(c, [(260, 170), (950, 210), (950, 850), (240, 800)], CREAM, sh=1.4, sd=1); cut(c, [(970, 210), (1660, 170), (1680, 800), (970, 850)], WHITE, sh=1.4, sd=2); ink(c, 'PHYSICS', 600, 330, 120, NAVY); [line(c, [(330, 420 + 56 * i), (850 - 90 * (i % 3 == 2), 424 + 56 * i)], 7, BROWN, .35) for i in range(7)]
    c.save(); c.rectangle(1040, 270, 560, 330); c.clip(); c.translate(1040, 180); c.scale(.30, .42); sheet(c, rgb('C9C4B8')); sea(c, 800, 0, 14, 1, (rgb('8F8C86'), rgb('75726D'), rgb('5B5954'))); bridge(c, 330, 1590, 600, 0, tw=240, ph=.22, col=rgb('8C8982'), scale=1.8, tower=370); c.restore(); (label(c, 'RESONANCE', 1320, 700, 96, LEMON, NAVY, -.02) if since('six6', 'resonance') > -.1 else None)
def s_swing(c, t, u, d):
    sky(c, 'sun', t); grounds(c, 860); a = .55 * sin(t * 2.4 - .6); [strip(c, 1040 + e * 300, 870, 1040 + e * 230, 130, 28, WOOD2, sh=.8) for e in (-1, 1)]; strip(c, 790, 130, 1290, 130, 34, WOOD, sh=.9)
    with At(c, 1040, 140, 1, a): [strip(c, e * 70, 0, e * 70, 560, 9, IRON, sh=.4) for e in (-1, 1)]; slab(c, -110, 556, 110, 584, CORAL, sh=.8); who(c, 'lady', 0, 700, 440, armL=(150, 10), armR=(150, 10), mouth='smile', legless=True); [strip(c, e * 26, 560, e * 30 + 70 * cos(a), 660, 38, CORAL, 30, sh=.4) for e in (-1, 1)]
    k = clamp(-cos(t * 2.4 - .6)); who(c, 'gent', 480, 1000, 720, armR=(70 + 22 * (sin(t * 2.4 - .6) < -.3), 10), armL=(20, 10), lean=.06 + .05 * k, mouth='flat')
def s_threw(c, t, u, d):
    sheet(c, rgb('C7D6B4'), 'grid'); slab(c, 1180, 560, 1560, 960, STEEL, sh=1.3, sd=2); [line(c, [(1210 + 40 * i, 590), (1220 + 38 * i, 950)], 5, shade(STEEL, .2)) for i in range(9)]; k = clamp((since('six6', 'threw') + .1) / .6); x = lerp(560, 1370, k); y = lerp(420, 640, k) - 420 * sin(pi * k) * (k < 1); 
    if k < 1:
        with At(c, x, y, lerp(1, .5, k), -.02 + 5 * k): label(c, 'RESONANCE', 0, 0, 120, LEMON, NAVY)
    slab(c, 1160, 545, 1580, 590, shade(STEEL, .1), sh=.8, sd=3); who(c, 'prof', 300, 1080, 760, armR=(lerp(60, 110, k), 10), look=(1, 0), mouth='flat')
def s_didnt(c, t, u, d): s_flap2(c, t)
def s_flap2(c, t): sheet(c, PINE, 'dots'); [line(c, [((x + t * 700) % 2200 - 200, y), ((x + t * 700) % 2200 + 160, y)], 12, WHITE, .8) for x, y in [(330 * i + 160 * (j % 2), 230 + 130 * j) for i in range(7) for j in range(5)]]; ribbon(c, 420, 490, 1050, t, 120, 150, LEMON, v=10, sh=1.5)
def s_fast(c, t, u, d):
    sheet(c, rgb('2B2631'), 'dots'); screen(c, t, 24, 320, 3.33); 
    if since('six7', 'sixteen') > -.1: label(c, '16', 210, 380, 150, CREAM, NAVY, -.03); label(c, 'FILMED', 210, 240, 70, LEMON, NAVY, -.03)
    if since('six7', 'twentyfour' if any(norm(w) == 'twentyfour' for w, _, _ in L['six7'].words) else 'twenty') > -.1: label(c, '24', 1710, 380, 150, CREAM, RED, .03); label(c, 'SHOWN', 1710, 240, 70, CORAL, CREAM, .03)
def s_slow(c, t, u, d): sky(c, 'storm', t); shore(c, 800); sea(c, 800, t, 26, 3); bridge(c, 330, 1590, 600, t, tw=270, ph=t / 5 - .02, scale=1.15, tower=370); gust(c, t, 80, 740, 7, 1200, .6); k = since('six7', 'five'); (clock5(c, 960, 210, k) if k > -.3 else None)
def clock5(c, x, y, k):
    disc(c, x, y, 118, IRON, 26, sh=1.2); disc(c, x, y, 100, CREAM, 26, sh=0, edge=0); a = clamp(k / 5) * 2 * pi; c.new_path(); c.move_to(x, y); c.arc(x, y, 90, -pi / 2, -pi / 2 + max(.01, a)); c.close_path(); c.set_source_rgb(*LEMON); c.fill(); ink(c, str(min(5, int(k) + 1)), x, y + 34, 96, NAVY)
def s_better(c, t, u, d): sky(c, 'storm', t); sea(c, 560, t, 30, 3); r = Road(t, tw=.66, ph=.30 + t / 5); r.draw(c, .08); gust(c, t, 80, 600, 6, 1300, .5)
# ---- the bills ----
def s_zero(c, t, u, d): sky(c, 'fog', t); shore(c, 800); bridge(c, 330, 1590, 560, 0, scale=1.15, tower=340, gone=.97); sea(c, 800, t, 5, .2); chapter(c, t, 0, 'THE BILLS', 42); [sheetp(c, 700 + 260 * i + 40 * sin(t * 2 + i), -200 + 1000 * clamp((t - 1.3 - .2 * i) / 1.6), 170, 230, .3 * sin(t * 2.4 + i), (CREAM, WHITE, LEMON, CREAM)[i], sd=i, lines=4) for i in range(4) if t > 1.3 + .2 * i]
def s_22(c, t, u, d):
    sheet(c, rgb('B9C4AE'), 'lines'); n = int(clamp((t - .2) / 1.7) * 22 + .01)
    for i in range(22):
        if i < n: x, y = 240 + 144 * (i % 11), 300 + 330 * (i // 11); face(c, x, y, 54, SKINS[(i * 2) % 5], hair=('short', 'side', 'rim', 'curls')[i % 4], haircol=(BROWN, INKY, rgb('9A9286'))[i % 3], glasses=i % 5 == 1, tash=i % 4 == 2, mouth='frown', brow=-.5); cut(c, [(x - 72, y + 150), (x - 62, y + 74), (x + 62, y + 74), (x + 72, y + 150)], (NAVY, IRON, TWEED, PINE)[i % 4], sh=.5, sd=i)
def s_surp(c, t, u, d):
    sheet(c, rgb('B9C4AE'), 'lines'); k = since('sev2', 'surprised') > -.2; desk(c, 860); who(c, 'boss', 960, 1130, 900, hair='rim', haircol=rgb('9A9286'), tash=True, armR=(96, 90) if k else (30, 100), armL=(16, 0), mouth='gasp' if k else 'flat', brow=-1.2 if k else 0); (policy(c, 1520, 440, .8, .06), None) if k else None; (label(c, 'WE HAVE A WHAT?', 470, 300, 80, CREAM, NAVY, -.04) if since('sev2', 'hear') > -.4 else None)
def s_hols(c, t, u, d):
    sky(c, 'sun', t); disc(c, 1500, 300, 100, LEMON, 24, sh=.6); ridge(c, 700, PINE, 60, 700, 1, sd=2); [tree(c, 120 + 210 * i, 740, 1.2, PINE2, WOOD2, 1) for i in range(9)]; sea(c, 860, t, 8, .4); k = since('sev3', 'news') > -.2; [strip(c, 640 + 330 * e, 960, 640 + 60 * e, 640, 18, WOOD, sh=.6) for e in (-1, 1)]; slab(c, 420, 830, 1180, 900, WOOD2, sh=1); who(c, 'agent', 800, 930, 640, coat=CORAL, stripe=None, tie=None, hat='flat', hatcol=LEMON, legless=True, armL=(60, 60), armR=(60, 60), mouth='gasp' if k else 'smile', brow=-1 if k else 0, look=(0, .7)); slab(c, 640, 630, 960, 830, WHITE, sh=1, sd=4); ink(c, 'BRIDGE', 800, 712, 76, NAVY); ink(c, 'GONE', 800, 800, 84, RED)
def s_jail(c, t, u, d):
    sheet(c, rgb('9AA0A6'), 'lines'); who(c, 'agent', 885, 1100, 860, coat=CREAM, stripe='lines', shirt=None, tie=None, mouth='frown', brow=-1, armL=(150, 10), armR=(150, 10)); [slab(c, 200 + 190 * i, -60, 240 + 190 * i, H + 60, IRON, sh=1.4, sd=i) for i in range(9)]; slab(c, -60, 130, W + 60, 170, IRON, sh=1); label(c, '15 YEARS', 440, 330, 100, CREAM, RED, -.03) if since('sev3', 'fifteen') > -.1 else None; label(c, 'SERVED 2', 1480, 330, 100, LEMON, NAVY, .03) if since('sev3', 'served') > -.1 else None
def s_longer(c, t, u, d):
    sheet(c, rgb('EAC8A0'), 'dots'); a = out_cubic(ramp(t, .1, .8)); b = out_cubic(ramp(t, .6, 1.0)); ink(c, 'PRISON', 200, 330, 90, NAVY, 'l'); slab(c, 200, 370, 200 + 1500 * a, 480, IRON, sh=1, sd=1); ink(c, 'BRIDGE', 200, 640, 90, NAVY, 'l'); slab(c, 200, 680, 200 + 1500 * 129 / 730 * b, 790, BR, sh=1, sd=2); (label(c, '2 YEARS', 1500, 425, 70, CREAM, NAVY) if a > .95 else None); (label(c, '129 DAYS', 740, 735, 70, CREAM, NAVY) if b > .95 else None)
def s_cover(c, t, u, d): sky(c, 'fog', t); grounds(c, 860); k = ramp(t, .9, d - .7); billboard(c, 960, 480, 1.08, k); x = lerp(420, 1500, k); strip(c, x - 60, 1010, x - 60, 250, 16, WOOD2, sh=.6); strip(c, x + 60, 1010, x + 60, 250, 16, WOOD2, sh=.6); [strip(c, x - 60, 960 - 90 * i, x + 60, 960 - 90 * i, 13, WOOD2, sh=.4) for i in range(8)]; who(c, 'work2', x, 850, 520, armL=(150 + 14 * sin(t * 9), 10), armR=(140, 20), back=True, shirt=None)
def s_ask(c, t, u, d):
    sheet(c, rgb('CFC6D6'), 'lines'); desk(c, 830); who(c, 'coat', 420, 1100, 860, armR=(62, 40), look=(.8, .6), mouth='frown', brow=-.8); sheetp(c, 1240, 520, 640, 720, .03, WHITE, 1.4, sd=2, lines=6); [box(c, 1610, 270 + 8 * i, 220, 250, shade(CREAM, .06 * (3 - i)), .02 * i + (.2 * sin(t * 9) if i == 3 else 0), sh=.7, sd=i) for i in range(4)]; ink(c, ('DEC', 'JAN', 'FEB', 'MAR', 'APR', 'MAY')[min(5, int(max(0, t - .5) * 2.6))], 1610, 330, 90, RED); ink(c, 'MY CAR', 1240, 300, 90, NAVY)
def s_form(c, t, u, d):
    desk(c, -60, WOOD); sheetp(c, 960, 500, 1300, 860, -.01, CREAM, 1.5, sd=3); ink(c, 'PAID', 960, 220, 110, NAVY); line(c, [(400, 260), (1520, 260)], 6, NAVY)
    for w, a, b, y in (('four', 'CAR', '$450.00', 400), ('three', 'CONTENTS', '$364.40', 560)):
        if since('sev5', w) > -.1: ink(c, a, 420, y, 92, NAVY, 'l'); ink(c, b, 1500, y, 92, PINE, 'r')
def s_line(c, t, u, d): sheet(c, CREAM, 'lines'); z = 1 + .04 * u; c.translate(960 * (1 - z), 500 * (1 - z)); c.scale(z, z); ink(c, 'CONTENTS', 260, 330, 150, mix(NAVY, CREAM, .45), 'l'); line(c, [(260, 660), (1660, 660)], 9, BROWN, .6, [6, 22]); disc(c, 1500, 790, 84, LEMON, 24, sh=1); disc(c, 1500, 700, 20, STEEL, 12, sh=.5); ink(c, 'TUBBY', 1500, 804, 46, BROWN)
def s_moi(c, t, u, d): sky(c, 'dusk', t, False); slab(c, -60, 850, W + 60, H + 60, WOOD, sh=1, sd=2); disc(c, 1420, 330, 90, rgb('FFE3B0'), 24, sh=.3); blueprint(c, 1330, 770, 800, 250, -.04).restore(); who(c, 'mois', 620, 1080, 900, look=(.7, .7), mouth='flat', brow=-1.1)
def s_loss(c, t, u, d): sky(c, 'dusk', t, False); cut(c, [(480, 1140), (560, 860), (780, 750), (1140, 750), (1360, 860), (1440, 1140)], INDIGO, sh=1.4, sd=1); cut(c, [(860, 750), (960, 900), (1060, 750)], WHITE, sh=.3); cut(c, [(940, 800), (980, 800), (994, 1000), (960, 1040), (926, 1000)], RED, sh=.4); face(c, 960, 460, 250, WHO['mois']['skin'], hair='rim', haircol=WHO['mois']['haircol'], tash=True, glasses=True, brow=-1.2, look=(-.2, .5), mouth='talk' if int(t * 7) % 2 and t < S1('moi1') - S0('moi1') else 'flat')
def s_blame(c, t, u, d): sheet(c, rgb('6E8791'), 'lines'); desk(c, 800); [who(c, 'boss', x, 1130, 800, coat=q, tie=v, hair=h, haircol=g, glasses=i != 1, tash=i == 2, look=(0, .3), armR=(30, 100), armL=(30, 100), mouth='flat', brow=-.7, skin=SKINS[(0, 4, 1)[i]]) for i, (x, q, v, h, g) in enumerate(((430, NAVY, LEMON, 'rim', rgb('B9B2A6')), (960, TWEED, RED, 'curls', rgb('8E8A84')), (1490, IRON, PINE, 'side', BROWN)))]; desk(c, 830)
def s_thinnest(c, t, u, d):
    sheet(c, rgb('EAC8A0'), 'dots'); 
    for i, (h, l, q) in enumerate(((66, 1100, TWEED), (46, 1320, rgb('C98A5A')), (30, 1180, SLATE), (13, 1400, BR))):
        k = out_cubic((since('sev8', 'all') + .05 - .62 * i) / .5) if i < 3 else out_cubic((since('sev8', 'his') + .1) / .4)
        if k > 0: y = 220 + 185 * i; x0 = 260 - 1900 * (1 - k); slab(c, x0, y, x0 + l, y + h, q, sh=1.2, sd=i); [strip(c, x0 + l * e, y - 110, x0 + l * e, y + h + 20, 20, shade(q, .15), sh=.6) for e in (.2, .8)]; P = [(x0 + l * (.2 + .6 * j / 20), y - 14 - 90 * (2 * j / 20 - 1) ** 2) for j in range(21)]; line(c, P, 6, shade(q, .2))
SHOTS_d = [(S0('six1') - .4, s_why), (A('six1', 'this') - .1, s_paper), (S0('six2') - .1, s_lip), (A('six2', 'but') - .1, s_steady), (A('six2', 'the', 2) - .1, s_flap), (S0('six3') - .1, s_sec), (A('six3', 'every') - .2, s_grip), (A('six3', 'the', 3) - .1, s_blowing), (S0('six4') - .1, s_band), (A('six4', 'until') - .1, s_gal2), (A('six4', 'now') - .1, s_tw2), (S0('six5') - .1, s_never2), (A('six5', 'a') - .1, s_two), (S0('six6') - .1, s_film), (A('six6', 'for') - .1, s_book), (A('six6', 'the', 2) - .1, s_swing), (A('six6', 'later') - .1, s_threw), (A('six6', 'the', 3) - .1, s_didnt), (S0('six7') - .1, s_fast), (A('six7', 'that') - .1, s_slow), (A('six7', 'im') - .1, s_better),
 (S0('sev1') - .4, s_zero), (S0('sev2') - .1, s_22), (A('sev2', 'one') - .1, s_surp), (S0('sev3') - .1, s_hols), (A('sev3', 'he') - .1, s_jail), (A('sev3', 'which') - .1, s_longer), (S0('sev4') - .1, s_cover), (S0('sev5') - .1, s_ask), (A('sev5', 'he') - .1, s_form), (A('sev5', 'there') - .25, s_line), (S0('sev6') - .1, s_moi), (S0('moi1') - .1, s_loss), (S0('sev8') - .1, s_blame), (A('sev8', 'all') - .1, s_thinnest)]
SLIDES_d = dict(s_why=(-1, 0), s_zero=(-1, 0), s_flap=(1, 0), s_cover=(0, 1))
