"""Long 3, first part: the opening and night one (the boat, the jump, the card, the bell)."""
from L3_base import *

# ---------------- opening ----------------
def s_raft0(c, t, u, d):
    """The first picture is the cover: his face in the door of a small tent on a very large sea. Then the camera backs off."""
    k = ease(u / d); w0 = Water('star', 470); y = w0.at(7, 1120, t)
    with Look(c, lerp(1122, 1010, k), lerp(y - 80, 520, k), lerp(2.35, 1.0, k), box=SBOX):
        sea3(c, t, 'star', 470, [raft_on(7, 1120, 520, t, look=(-.7 + .5 * math.sin(u * 2), -.1), mood='scared', him=dict(shiver=.6))], glit=(430, .7, .55))
    vignette(c, .46)
def s_same(c, t, u, d):
    """The moon stands on the horizon. Something black slides in front of it."""
    k = ease(u / d)
    with Look(c, CX, 540, 1.0 + .05 * k):
        sea3(c, t, 'two', 560, [ship_on(1, lerp(60, 470, ease((u + .2) / d)), 470, t, 0, rag=1, name=False, ring=False, sink=.03, own=.0), raft_on(8, 1470, 760, t, look=(-1.2, -.1), mood='scared', tk=.7)], moon=(500, 380, 210, 1.0), glit=(500, .8, .8))
    vignette(c, .5)
def s_nolights(c, t, u, d):
    with Look(c, CX, 540, 1.0 + .10 * u / d): sea3(c, t, 'two', 640, [bow_on(5, 960, 1150, t, .12, own=.08)], moon=(1500, 230, 74, .35))
    fogs(c, t, .10, 500, 900, 4, '8E9CE0'); vignette(c, .6)
def s_noengine(c, t, u, d):
    """Under her: nothing turns."""
    with light_('two', .30, .10):
        deep(c, t, 'two', 0, rays=.35, motes=50)
        with Look(c, CX, 540, 1.0 + .06 * u / d):
            c.new_path(); c.move_to(-300, -40); c.line_to(2300, -40); c.line_to(2300, 210); c.curve_to(1700, 420, 900, 470, 420, 430); c.curve_to(300, 400, 260, 300, -300, 260); c.close_path(); fsq(c, '7A2A48', 14); line(c, [(-300, 120), (2300, 60)], 40, Q('E8445A'))
            line(c, [(700, 440), (520, 610)], 56, inkk()); line(c, [(700, 440), (520, 610)], 34, Q('8E9AC8'))
            for a in (.5, .5 + 2 * math.pi / 3, .5 + 4 * math.pi / 3): c.save(); c.translate(508, 622); c.rotate(a); oval(c, 0, -86, 34, 86, .15); fsq(c, 'D9A04A', 12); c.restore()
            c.arc(508, 622, 34, 0, 2 * math.pi); fsq(c, 'F2B63C', 12)
            for i in range(4): P = [(560 + i * 34, 520 + 20 * i)]; [P.append((P[-1][0] + 22 * math.sin(t * 1.2 + i + j * .7), P[-1][1] + 46)) for j in range(5)]; line(c, P, 18, inkk()); line(c, P, 9, Q('3F8F63'))
    vignette(c, .6)
def wheelnight(c, t, tod, rot, z=1.0, k=.26, own=.10, x=960):
    """Her wheel, close, with nobody behind it."""
    with Look(c, CX, 540, z):
        with light_(tod): sky3(c, tod, 560, t); Water(tod, 560, amp=1.1).draw(c, t)
        with light_(tod, k, own):
            a = .02 * math.sin(t * 1.2); c.save(); c.translate(960, 1000); c.rotate(a); c.translate(-960, -1000); rr(c, -200, 860, 2320, 400, 30); fsq(c, WOODC, 16); [line(c, [(-200, yy), (2120, yy)], 6, inkk(), .6) for yy in (930, 1000)]; line(c, [(-200, 640), (2120, 640)], 26, inkk()); line(c, [(-200, 640), (2120, 640)], 12, Q('E6ECF8')); [(line(c, [(xx, 640), (xx, 870)], 24, inkk()), line(c, [(xx, 640), (xx, 870)], 11, Q('E6ECF8'))) for xx in (140, 1780)]
            rr(c, x - 60, 560, 120, 330, 26); fsq(c, WOODC, 14); wheel3(c, x, 510, 262, rot); c.restore()
def s_nobody(c, t, u, d): wheelnight(c, t, 'two', -.9 + 1.5 * u + .3 * math.sin(u * 3), 1.0 + .08 * u / d); vignette(c, .6)
def s_closer(c, t, u, d):
    """Night after night in two seconds: the sky jumps, the raft stays, the ship grows."""
    T_ = [0, A('h2', 9) - S0('h2') + .02, A('h2', 11) - S0('h2') + .16, A('h2', 14) - S0('h2')]; base = u + (t - u) - S0('h2') if False else t - S0('h2'); i = max(0, min(3, sum(base >= q for q in T_) - 1)); tod = ('star', 'two', 'glow', 'six')[i]; s = (230, 420, 760, 1330)[i]; since = base - T_[i]; tt = t + i * 5
    with Look(c, CX, 540, 1.0 + .035 * (1 - out_cubic(since / .3)) + .02 * u):
        sea3(c, tt, tod, 520, [bow_on((1, 2, 3, 5)[i], (520, 500, 480, 470)[i], s, tt, .06, own=.05, win=(1 if i > 1 else 0, 0)), raft_on(8, 1420, 560, tt, look=(-1.2, -.3), mood=('calm', 'calm', 'scared', 'shock')[i])], moon=(1180 - i * 60, 200 + i * 14, 62, .2 + .2 * i))
    wash(c, (.85, .9, 1), .35 * (1 - ease(since / .16)) if i else 0); vignette(c, .5)
def s_talk(c, t, u, d):
    k = ease(u / d); T0 = A('h3', 6)
    with Look(c, CX, 560, 1.0 + .10 * k):
        w = sea3(c, t, 'fog', 540, [bow_on(4, 720, 1050, t, .10, own=.06, win=(1, 0)), raft_on(9, 1510, 560, t, look=(-1.2, -.6), mood='scared')])
        fogs(c, t, .55, 380, 1000, 8); soundrings(c, 660, 300, t, [(T0 + i * .30, .8) for i in range(4)], 60, 900, 1.3, rgb('E6F6F0'), 9, .8)
    vignette(c, .5, (.03, .06, .08))
def titlewords(c, t, y=300, z=1.0, a=1.0):
    tt = L['title'].t0 - .06; k = pop(t, tt, .26)
    if k <= 0: return
    g = cairo.LinearGradient(0, y + 10, 0, y + 175)
    for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438')): g.add_color_stop_rgb(q, *rgb(col))
    with Cam(c, max(.02, k) * z, CX, y, rot=-.02 * (1 - ease((t - tt) / .3))): text(c, 'CAN YOU MAKE IT TO', CX, y - 84, 112, PAPER, stroke=17, track=2); text(c, 'MORNING?', CX, y + 118, 226, source=g, stroke=25, track=3)
def s_title(c, t, u, d):
    """The words, his little raft, and then a very large bow that slides in from the left."""
    ta = A('title', 6) - .25; k = ease((t - ta) / 1.7); hum = 14 * k * math.sin(t * 9) * math.exp(-max(0, t - ta - 1.2) * 2)
    with Look(c, CX, 540, 1.0, dy=0):
        sea3(c, t, 'two', 620, [bow_on(4, lerp(-420, 360, k), 1500, t, .10, own=.05, win=(.9 * k, 0)), raft_on(8, 1290, 470, t, look=(-1.2 * k, -.8 * k), mood='calm' if k < .3 else 'shock')], moon=(1640, 210, 70, .45), glit=(1640, .5, .4))
    grad(c, 0, 0, 0, 560, ((0, (.03, .03, .14), .62), (1, (.03, .03, .14), 0))); c.paint(); titlewords(c, t, 300); fade_out(c, u, d, .28); vignette(c, .45)

# ---------------- night one: the boat ----------------
def nightword(c, u, x=560, y=250, col=PAPER, sub=None): k = out_back(u / .25, 1.5); (text(c, 'NIGHT', x, y, 150 * max(.02, k), col, stroke=20, track=10))
def card1(c, t, u, d):
    with light_('gold'):
        w = Water('gold', 430); sky3(c, 'gold', 430, t, [(980, 330, 520, 60, 3, 5), (120, 250, 380, 46, 5, 3)]); sun3(c, 560, 404, 74); w.draw(c, t, [(4, lambda c: penelope(c, 1400, w.at(4, 1400, t) + 18, 430, t, .03 * math.sin(t), who=helm(t, 'happy')))])
    waternumber(c, 1, 560, 480, 580, t, u / .55, (1, .97, .82), soft_=rgb('FFD58C')); nightword(c, u); vignette(c, .4); fade_in(c, u, .28)
def s_boat(c, t, u, d):
    k = ease(u / d); w = Water('gold', 600, amp=.8); wave = .06 * math.sin(t * 5) if u > 1.2 else 0
    with Look(c, lerp(700, 960, k), 540, lerp(1.16, 1.0, k), box=SBOX):
        with light_('gold'):
            sky3(c, 'gold', 600, t, [(60, 380, 560, 70, 3, 9), (1300, 300, 480, 56, 7, 7), (900, 470, 420, 44, 9, 5)]); sun3(c, 1560, 560, 90); w.draw(c, t, [(5, lambda c: penelope(c, lerp(840, 980, k), w.at(5, 960, t) + 36, 900, t, w.tilt(5, 960, t) * .5, who=helm(t, 'happy', (.4, .1), hands=((.10, .10), (.17 if u < 1.2 else .16, .08 if u < 1.2 else -.17 + wave)))))], over=lambda c, i: path_of_light(c, w, 1560, t, .7, .8) if i == 7 else None)
    vignette(c, .34)
def s_fridge(c, t, u, d):
    """The door opens. He shuts it with his foot. The door opens."""
    a, b, e = A('n1a', 14) - S0('n1a') - (t - u - S0('n1a')), A('n1a', 15) - (t - u) - .05, A('n1a', 17) - (t - u) + .02; o = ease((u - .15) / .28) if u < b else (1 - ease((u - b - .10) / .14) if u < e else ease((u - e) / .30)); kick = math.exp(-((u - b - .16) / .13) ** 2)
    with light_('gold', 1): cabin3(c, t, 1030, 700, 1.72, fr=o, actors=lambda c: herov(c, 1330, 962, 520, feet=((-.08, 0), (.08 - .42 * kick, -.10 * kick)), hands=((-.14, .19), (.16, .19)), facing=-1, lean=.10 * kick, mood='calm' if u < b else ('smug' if u < e + .10 else 'tired'), look=(-.9, .8)))
    vignette(c, .3)
def s_name(c, t, u, d):
    k = pop(t, A('n1a', 20) + .10, .3, 2.2)
    with light_('gold'):
        with Look(c, CX, 540, 1.0 + .05 * u / d):
            sky3(c, 'gold', 300, t); w = Water('gold', 300, bottom=1100); w.draw(c, t, upto=6); penelope(c, 1750, 880 + 8 * math.sin(t * 1.2), 3300, t, .012 * math.sin(t * 1.1), bell=.4 * math.sin(t * 3)); w.draw(c, t, start=9)
    if k > 0: c.save(); c.translate(1250, 330 - 60 * (u - .6)); c.scale(k, k); heart_(c, 0, 0, 150, rgb('FF5A7A'), .15 + .06 * math.sin(t * 6)); c.restore()
    vignette(c, .32)
def s_days(c, t, u, d):
    k = ease((u - .15) / 1.2)
    with Chart(c, t, 1010, 540, 1.02 + .03 * u / d):
        dotted(c, [(460, 640), (820, 560), (1240, 640), (1760, 570)], 11, 'E8445A', k); miniship(c, 460, 610 + 6 * math.sin(t * 2), 150, INK, 1, 0, False)
        for i in range(3): q = pop(t, S0('n1b') + .30 + i * .24, .2, 2); (sun3(c, 780 + i * 240, 420, 46 * q, 'FFC23D', 'FFE9A8', .55), text(c, str(i + 1), 780 + i * 240, 437, 50 * q, INK)) if q > .02 else None
    tag3(c, '3 DAYS TO LAND', 1000, 780, 74, pop(t, A('n1b', 3), .22)); vignette(c, .3)
def s_shelf(c, t, u, d):
    """A book, eleven cans, and what one looks at longest."""
    T1, T2 = A('n1b', 9) - (t - u) - .15, A('n1b', 14) - (t - u) - .25; k1, k2 = ease((u - T1) / .5), ease((u - T2) / .55); x = lerp(lerp(1700, 800, k1), 1130, k2); y = lerp(lerp(640, 330, k1), 300, k2); z = lerp(lerp(1.7, 2.0, k1), 2.7 + .10 * ease((u - T2 - .5) / 1.5), k2); big = pop(t, A('n1b', 16), .25, 2)
    def book_(c): c.save(); c.translate(1760, 592); c.rotate(-.07); poly(c, [(-96, 0), (0, 18), (96, 0), (96, -30), (0, -12), (-96, -30)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fsq(c, 'FFF6E4', 11); line(c, [(0, -12), (0, 18)], 7, inkk()); c.restore()
    with light_('gold', 1): cabin3(c, t, x, y, z, front=book_, sway=1.3)
    if u > T1 + .25 and u < T2: n = int(clamp((u - T1 - .25) / .8) * 11); tag3(c, f'{max(1, n)}', 1520, 260, 120, 1 + .04 * math.sin(t * 20))
    if big > 0: tag3(c, 'VERY BIG', 1480, 300, 84, big, EMBER, PAPER, .05)
    vignette(c, .3)
def boatstorm(c, t, tod, x=960, s=880, hz=560, amp=2.2, sharp=.6, tilt=0.0, rain=0.0, who=None, foam=.6, z=1.0, cy=540, rag=0.0, row=6, lamp=0.0, **k):
    w = Water(tod, hz, amp=amp, sharp=sharp, speed=1.7, foam=foam)
    with Look(c, x, cy, z, .015 * math.sin(t * 2.2), box=(-240, 0, W + 240, H)):
        with light_(tod): sky3(c, tod, hz, t, [(-200, 210, 900, 110, 2, 60), (700, 160, 1100, 130, 4, 44), (1500, 260, 800, 90, 8, 70)] if tod != 'black' else (), 0); w.draw(c, t, [(row, lambda c: penelope(c, x, w.at(row, x, t) + s * .05, s, t, tilt + w.tilt(row, x, t) * .9, rag=rag, wind=1.8, who=who, bell=bellwild(t), wrot=.3 * math.sin(t * 3), **k))])
    if rain: rainy(c, t, rain, .55, 170, speed=3000)
def bellwild(t): return .9 * math.sin(t * 5.3)
def s_windy(c, t, u, d): boatstorm(c, t, 'gale', 980, 860, tilt=.10 + .03 * math.sin(t * 2), amp=1.6, sharp=.35, foam=.45, who=helm(t, 'scared', (.6, -.4), lean=-.12), z=1.02 + .04 * u / d); [line(c, [(x, y), (x + 260, y - 10)], 5, (1, 1, 1), .35) for x, y in (((-300 + (t * 2100 + i * 530) % 2600), 160 + i * 92) for i in range(7))]; vignette(c, .42)
def s_dark(c, t, u, d):
    fl = max(0, math.sin(u * 60)) * math.exp(-((u - .75) / .10) ** 2); boatstorm(c, t, 'black', 940, 820, tilt=.05 * math.sin(t * 1.7), rain=.5, who=helm(t, 'scared', (0, .3)), z=1.05 + .05 * u / d); wash(c, (.75, .82, 1), .45 * fl); vignette(c, .55)
def s_bang(c, t, u, d):
    """The bang comes out of the cabin door behind him."""
    q = t - T_BANG; sh = shake(t, T_BANG, 26, 5, 52) if q > 0 else 0
    with Look(c, CX + sh, 540 + sh * .6, 1.05 + (.05 * math.exp(-q * 5) if q > 0 else 0), .012 * math.sin(t * 2)):
        with light_('black'):
            sky3(c, 'black', 420, t); Water('black', 420, amp=1.6, sharp=.5, speed=1.6, foam=.5).draw(c, t)
            rr(c, 1130, 300, 900, 900, 60); fsq(c, HULLC, 18); c.rectangle(1150, 318, 900, 60); c.set_source_rgb(*Q(MINT)); c.fill(); rr(c, 1290, 430, 380, 800, 24); fill_stroke(c, mix(Q('3A2030'), rgb('FFE9A0'), max(0, math.exp(-q * 4.5)) if q > 0 else 0), 18, inkk())
            for i in range(3): line(c, [(1310, 560 + i * 120), (1650, 560 + i * 120)], 26, inkk(), .8)
            if q > 0: glow(c, 1480, 640, 700, rgb('FFE9A0'), .8 * math.exp(-q * 4.5))
            bustv(c, 640, 520, 170, t, hands=((-1.3, 2.6), (1.5, 2.3)), mood='calm' if q < -.9 else ('scared' if q < 0 else 'shock'), look=(0, 0) if q < 0 else (1.3, .2), lit=.75, tilt=0 if q < 0 else .08, shiver=.5 if q > 0 else 0)
    rainy(c, t, .5, .5, 150, speed=3000)
    if q > 0:
        k = 1 + .9 * (1 - out_cubic(q / .12)); a = 1 - ease((q - .75) / .3)
        if a > .02: c.push_group(); c.save(); c.translate(1470, 330); c.rotate(-.10); c.scale(k, k); c.new_path(); [c.line_to(math.cos(i * math.pi / 11) * (380 if i % 2 == 0 else 245), math.sin(i * math.pi / 11) * (230 if i % 2 == 0 else 145)) for i in range(22)]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, SUN, 18); text(c, 'BANG!', 0, 62, 178, EMBER, stroke=18, stroke_col=PAPER); c.restore(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
        wash(c, (1, .97, .85), .7 * math.exp(-q * 16))
    vignette(c, .5)
def brim(c, y=1010):
    """The top of his own cap at the bottom of the picture: we look over his shoulder."""
    c.save(); c.translate(960, y); c.scale(1, .62); c.arc(0, 260, 420, math.pi, 2 * math.pi); c.close_path(); fsq(c, EMBER, 22); c.arc(0, -160, 34, 0, 2 * math.pi); fsq(c, 'D9431F', 14); [(c.new_path(), c.move_to(0, -158), c.curve_to(k * 130, -110, k * 220, 40, k * 236, 260), c.set_source_rgb(*Q('B8401A')), c.set_line_width(12), c.stroke()) for k in (-1, 1)]; c.restore()
def s_look(c, t, u, d):
    T0 = A('n1d', 6) - (t - u); k = ease((u - T0 + .35) / .5)
    with light_('black', .62): hatchdown(c, t, k, lerp(1.0, 1.42, ease((u - T0 + .4) / 1.6)), who=None); brim(c, lerp(1080, 960, ease(u / .5)) + 260 * ease((u - T0) / 1.2))
    rainy(c, t, .28, .1, 60, speed=2600); vignette(c, .55)
def s_think(c, t, u, d):
    T1 = A('n1e', 5) - (t - u); s = math.sin(max(0, u - .3) * 11) * (1 if u < T1 else 0) * math.exp(-max(0, u - .3) * .8)
    with light_('black'):
        with Look(c, CX + (6 * math.sin(t * 47) if u > T1 else 0), 540, 1.0 + .16 * ease(u / d)): sky3(c, 'black', 700, t); Water('black', 700, amp=2, sharp=.7, speed=2, foam=.6).draw(c, t); bustv(c, 960 + 26 * s, 520, 235, t, hands=((-.95, 1.2), (.95, 1.2)) if u > T1 else ((-1.0, 3.0), (1.0, 3.0)), mood='shock' if u < T1 else 'scared', look=(s * 1.2, .5 if u < .4 else 0), shiver=1.0 if u > T1 else .3, lit=.75)
    rainy(c, t, .5, .5, 150, speed=3000); vignette(c, .5)
def s_throw(c, t, u, d):
    """The can flies, opens, and there is a house."""
    T0 = .55; q = u - T0; k = out_back(q / .30, 2.2) if q > 0 else 0
    with light_('black'):
        w = Water('black', 420, amp=1.8, sharp=.5, speed=1.6, foam=.5); y = w.at(7, 1300, t)
        with Look(c, CX, 540, 1.0 + .03 * u + (.05 * math.exp(-q * 6) if q > 0 else 0)):
            sky3(c, 'black', 420, t)
            def obj(c):
                if q <= 0: v = u / T0; canister3(c, lerp(420, 1300, v), lerp(330, y - 30, v) - 420 * v * (1 - v), 190, v * 9)
                else: raft3(c, 1300, y + 26, 640 * max(.05, k), t, w.tilt(7, 1300, t) + .10 * math.sin(q * 16) * math.exp(-q * 4), None, painter=False, anchor=False, flat=max(0, 1 - q / .2))
            w.draw(c, t, [(7, obj)]); gush(c, 1300, y, 330, q, 22) if q > 0 else None
            c.save(); c.translate(-330, 1000); c.rotate(.02 * math.sin(t * 2)); penelope(c, 0, 0, 2300, t, 0, sails=0, beacon=False, ring=False, name=False); c.restore()
        if q > 0: stampk = pop(u, T0, .2, 2.4); (text(c, 'FWOOMP', 1330, 260, 130 * stampk, PAPER, stroke=20) if q < .5 else None)
    rainy(c, t, .5, .5, 130, speed=3000); vignette(c, .5)
def s_jump(c, t, u, d, flash=0.0):
    """It is a long way down."""
    T0, T1 = .12, 1.22; v = clamp((u - T0) / (T1 - T0)); yy = lerp(-1180, 640, v ** 1.75) if u > T0 else -1180; cam = lerp(-1040, 330, ease(clamp((u - .30) / (T1 - .22)))); q = u - T1; tt = t; w = Water('black', 470, amp=1.5, sharp=.45, speed=1.5, foam=.5, bottom=1500, rows=12)
    with light_('black', .56):
        c.save(); c.translate(0, 540 - cam - 0); c.translate(0, -0)
        g = cairo.LinearGradient(0, -1700, 0, 470); [g.add_color_stop_rgb(i / 3, *rgb(q_)) for i, q_ in enumerate(OC['black']['sky'])]; c.set_source(g); c.rectangle(-100, -1900, W + 200, 2500); c.fill()
        def raft_(c): y = 700 + (34 * math.exp(-q * 3.2) * math.cos(q * 15) if q > 0 else 0); raft3(c, 1230, y + 30, 760, tt, .02 * math.sin(t * 2) + (.05 * math.exp(-q * 3) * math.sin(q * 14) if q > 0 else 0), None, painter=True, anchor=False)
        w.draw(c, tt, [(6, raft_)])
        # her side: a wall with a rail on top, far above
        c.new_path(); c.move_to(-60, -1010); c.line_to(560, -1010); c.curve_to(600, -500, 610, 200, 520, 1500); c.line_to(-60, 1500); c.close_path(); fsq(c, HULLC, 20); c.save(); c.clip(); c.rectangle(-60, 520, 800, 1000); c.set_source_rgb(*Q(STRIPE)); c.fill(); grad(c, 0, 0, 620, 0, ((0, INK, 0), (1, INK, .30))); c.paint(); c.restore(); line(c, [(-60, -1010), (580, -1010)], 54, inkk()); line(c, [(-60, -1010), (576, -1010)], 30, Q(WOODC)); [(line(c, [(xx, -1010), (xx, -1230)], 26, inkk()), line(c, [(xx, -1010), (xx, -1230)], 12, Q('E6ECF8'))) for xx in (90, 330, 540)]; line(c, [(-60, -1230), (550, -1230)], 26, inkk()); line(c, [(-60, -1230), (548, -1230)], 12, Q('E6ECF8')); text(c, 'PENELOPE', 270, -760, 118, Q('3C4480'), track=6)
        rope(c, sagline((560, -1010), (1580, 620), 150), 17)
        # him
        hx = lerp(470, 1235, ease(clamp((u - .02) / (T1 - .1)))); legs = ((-.13, -.02 + .05 * math.sin(t * 22)), (.13, -.02 - .05 * math.sin(t * 22))) if 0 < v < 1 else ((-.10, 0), (.10, 0)); up = v if v < 1 else 0
        if q < .02: herov(c, hx, yy + 60, 430, feet=legs, hands=((-.26, -.16 * up + .05 + .04 * math.sin(t * 25)), (.26, -.16 * up + .05 - .04 * math.sin(t * 25))), lean=.10 + .15 * math.sin(v * 3), mood='shock', look=(.4, 1.2), lit=.75)
        else: sq = math.exp(-q * 5) * math.cos(q * 15); herov(c, 1235, 560 + 20 * sq, 400, crouch=max(0, .9 * math.exp(-q * 3)), feet=((-.12, 0), (.12, 0)), hands=((-.24, .02), (.24, .02)), mood='scared', look=(-.8, -1.2), lit=.75)
        if q > -.02: gush(c, 1235, 640, 420, q, 26)
        c.restore()
    if 0 < v < 1: [line(c, [(x_, y_), (x_, y_ - 170)], 7, (1, 1, 1), .35) for x_, y_ in ((700 + i * 160, (900 + i * 331 - t * 2600) % 1400 - 100) for i in range(8))]
    rainy(c, t, .4, .2, 110, speed=2600); vignette(c, .5)
def s_cut(c, t, u, d):
    """One rope, one knife."""
    T0 = A('n1f', 3) - (t - u) + .02; q = u - T0; saw_ = 34 * math.sin(u * 26) if q < 0 else 0
    with light_('black', .66):
        with Look(c, CX, 540, 1.05): sky3(c, 'black', 300, t); Water('black', 300, amp=1.8, sharp=.5, speed=1.5, foam=.5).draw(c, t); gap = 0 if q < 0 else min(900, 2600 * q * q + 200 * q); wob = .5 * math.sin(t * 14) * math.exp(-max(0, q) * 2)
        if q < 0: rope(c, sagline((-80, 250), (2000, 730), 26), 62)
        else: rope(c, [(-80 - gap * .4, 250 - gap * .4), (500 - gap * .8, 390 - gap * .3), (930 - gap * 1.1, 480 - gap * .35 + 40 * wob)], 62, cut=True); rope(c, [(2000, 730), (1500 + 40 * wob, 640 + gap * .16), (1090 + gap * .25, 520 + gap * .55 + 60 * wob)], 62, cut=True)
        kx, ky = 960 + saw_, 330 + (0 if q < 0 else 230 * out_cubic(q / .15)); knife3(c, kx + 150, ky + 40, 330, 1.95); sleeve(c, (1500, -120), (kx + 226, ky - 210), 190, -1, Q(TEAL, .75), Q(EMBER, .8))
        if 0 < q < .25: glow(c, 1000, 480, 500, (1, 1, 1), .5 * (1 - q / .25))
    rainy(c, t, .5, .5, 130, speed=3000); vignette(c, .5)
def s_nothing(c, t, u, d):
    """He turns round. There is only weather."""
    T0 = A('n1f', 8) - (t - u) - .25; front_ = u < T0; k = ease((u - T0) / 1.2); w = Water('black', 500, amp=2.0, sharp=.55, speed=1.5, foam=.6)
    with light_('black'):
        with Look(c, CX, 540, lerp(1.22, 1.0, k)):
            sky3(c, 'black', 500, t); w.draw(c, t, upto=9)
            if front_: bustv(c, 960, 600, 200, t, mood='scared', look=(-.5 if u < .4 else .9, 0), shiver=.7, lit=.75, tilt=.06 * math.sin(u * 5))
            else: backv(c, 960, 610 + 8 * math.sin(t * 1.6), 185, t, .75, .5, .05 * math.sin(max(0, u - T0) * 2.2))
            w.draw(c, t, start=10)
    rainy(c, t, .55, .5, 170, speed=3000); vignette(c, .6)

# ---------------- a tent on a doughnut ----------------
def doughnut(c, x, y, s, t=0.0, bite=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); lw = .014; rr(c, -.50, -.09, 1.0, .20, .10); fsq(c, 'E3A15C', lw); c.new_path(); c.move_to(-.49, -.01); c.curve_to(-.52, -.17, -.44, -.20, -.34, -.20); c.line_to(.34, -.20); c.curve_to(.44, -.20, .52, -.17, .49, -.01)
    for i in range(7): a = .49 - (i + 1) * .14; c.curve_to(a + .12, .03 + .05 * (i % 2), a + .03, .05 + .05 * (i % 2), a, -.01)
    c.close_path(); fsq(c, 'FF8FC0', lw); R = random.Random(5); [line(c, [(xx, yy), (xx + .028 * math.cos(a), yy + .028 * math.sin(a))], .014, Q(('FFFFFF', 'FFD23F', '7FD6C2', '8FB8FF')[i % 4])) for i, (xx, yy, a) in enumerate((R.uniform(-.42, .42), R.uniform(-.16, -.05), R.uniform(0, 3)) for _ in range(26))]; c.restore()
def s_home(c, t, u, d):
    """What it is, taken apart: a tent, and a doughnut."""
    T1, T2 = A('n1g', 7) - (t - u) - .15, A('n1g', 12) - (t - u) - .10; k = ease((u - T1) / .30) * (1 - ease((u - d + .30) / .28)); w = Water('star', 470); y = w.at(7, 960, t) + 30; a = w.tilt(7, 960, t) * .8
    with light_('star', .80):
        with Look(c, CX, 540, 1.02 + .04 * u / d):
            sky3(c, 'star', 470, t); w.draw(c, t, upto=8)
            if k < .02: who, fr = him_in(t, (0, 0), 'tired' if u < 1.6 else 'calm'); raft3(c, 960, y, 760, t, a, who, front=fr, anchor=False)
            else:
                lift = 150 * k; c.save(); c.translate(960, y - lift); c.rotate(a); c.scale(760, 760); c.translate(0, 0)
                TP = [(-.455, -.17), ((-.45, -.47), (-.24, -.665), (-.02, -.665)), ((.22, -.665), (.44, -.47), (.455, -.17))]; curved(c, TP); fsq(c, TENT, .0125); arctext(c, 'PENELOPE', .02, -.165, .405, -.96, .96, .068, Q(PAPER), .0085, 1.0, ink=inkk()); DP = [(-.215, -.165), ((-.225, -.40), (-.13, -.515), (.02, -.515)), ((.17, -.515), (.255, -.40), (.255, -.165))]; curved(c, DP); fsq(c, '5A2A3A', .03); curved(c, DP); c.set_source_rgb(*Q(TENT_L)); c.set_line_width(.017); c.stroke(); c.restore()
                doughnut(c, 960, y - 70, 760 * lerp(1, 1.04 + .02 * math.sin(t * 6), k), t) if u > T2 else raft3tubes(c, 960, y, 760, a)
            w.draw(c, t, start=8)
    tag3(c, 'TENT', 500, 330, 78, pop(u, T1 + .10, .2) * (k > .02), rot=-.06); tag3(c, 'DOUGHNUT', 1480, 640, 78, pop(u, T2 + .06, .2) * (k > .02), rot=.05); vignette(c, .42)
def raft3tubes(c, x, y, s, a):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); rr(c, -.497, -.085, .994, .125, .0625); fsq(c, RUB_D, .0125); rr(c, -.478, -.193, .956, .125, .0625); fsq(c, RUB, .0125); line(c, [(-.44, -.163), (.44, -.163)], .016, Q('9FAAE6'), .75); c.restore()
def ghostseat(c, x, y, s, a=1.0):
    """Somebody who is not there: a dotted outline."""
    if a < .02: return
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgba(1, 1, 1, .75 * a); c.set_line_width(.03); c.set_dash([.07, .06]); c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path(); c.arc(0, -.70, .22, 0, 2 * math.pi); c.stroke(); c.new_path(); c.move_to(-.30, 0); c.curve_to(-.34, -.30, -.24, -.46, 0, -.46); c.curve_to(.24, -.46, .34, -.30, .30, 0); c.stroke(); c.set_dash([]); c.restore()
def starview(tod='star', hz=560):
    def view(c, t=[0]): pass
    return view
def out3(t, tod, hz=560, extra=None, **k):
    """What one sees through the door of the tent."""
    def view(c): w = sea3(c, t, tod, hz, **k); (extra(c, w) if extra else None)
    return view
def s_window(c, t, u, d):
    T1 = A('n1g', 16) - (t - u) - .1; T2 = A('n1g', 20) - (t - u) - .15; k = ease((u - T2) / .5); X = (250, 470, 700, 1220, 1450, 1680)
    with light_('star', .80):
        def who(c):
            for i, xx in enumerate(X): ghostseat(c, xx, 1000, 400, pop(u, T1 + i * .07, .18) * (1 - .55 * k)) if i != 3 or k < .3 else None
            hx = lerp(1220, 1000, k); sitv(c, hx, 1010 + 6 * math.sin(t * 1.3), 520, t, mood='calm' if u < T2 + .3 else 'happy', look=(-.6, -.3) if u < T2 else (0, 0))
        tent3(c, t, 'star', out3(t, 'star', 560, glit=(960, .5, .4)), 960, 560, 1.04 + .05 * k, actors=who, cardon=False, pocket=False, letters=.25)
    vignette(c, .4)

# ---------------- the card ----------------
def tentcard(c, t, tod, z0, z1, k, done, hi=0, **kw): tent3(c, t, tod, kw.pop('view', None) or out3(t, tod), lerp(kw.pop('x0', 1300), 1640, k), lerp(kw.pop('y0', 540), 540, k), lerp(z0, z1, k), card=done, hi=hi, **kw)
def s_card(c, t, u, d):
    with light_('star', .84): tentcard(c, t, 'star', 1.05, 1.95, ease((u - .1) / 2.4), (0,) * 7, actors=lambda c: sitv(c, 1010, 1010, 520, t, mood='calm', look=(1.2, -.3)))
    vignette(c, .4)
def s_admit(c, t, u, d):
    """Step one."""
    T1 = A('n1h', 20) - (t - u); q = u - T1; k = ease((u - A('n1h', 15) + (t - u)) / .3)
    with light_('star', .84):
        with Look(c, CX, 540, 1.02 + .03 * u / d): c.set_source_rgb(*Q('E9742E')); c.paint(); glow(c, 960, 400, 1100, Q('FFC37A'), .4); [line(c, [(960, -300), (xx, 1200)], 9, inkk(), .4) for xx in (-300, 420, 1500, 2300)]
        nod = .10 * math.sin(max(0, u - T1 + .55) * 16) * (1 if T1 - .55 < u < T1 else 0); bustv(c, 430, 540 + 60 * nod * 3, 190, t, mood='calm' if u < T1 - 1.2 else ('sad' if u < T1 else 'calm'), look=(1.0, 0), blink=1 if T1 - .75 < u < T1 - .5 else 0, lit=.9); card7(c, 1330, 930, 1060, t, (clamp(q / .3), 0, 0, 0, 0, 0, 0), .02, 1 if u > .2 else 0)
    foot(c); vignette(c, .36)
def s_steptwo(c, t, u, d):
    with light_('star', .84):
        c.set_source_rgb(*Q('E9742E')); c.paint(); glow(c, 960, 400, 1100, Q('FFC37A'), .4); card7(c, 960, lerp(930, 800, ease(u / .4)), 1060, t, (1, 0, 0, 0, 0, 0, 0), .02, 2)
        g = ease((u - 1.35) / .4)
        if g > 0: c.save(); c.translate(0, (1 - g) * 700); bagopen(c, t, 960, 700); c.restore()
    foot(c); vignette(c, .36)
def bagopen(c, t, x, y):
    rr(c, x - 430, y - 170, 860, 620, 90); fsq(c, 'FFC93A', 20); oval(c, x, y - 160, 400, 90); fsq(c, '7A4A1E', 20); text(c, 'EMERGENCY', x, y + 130, 118, INK, track=4)
def floorflat(c, t):
    """The floor of the raft from above."""
    c.set_source_rgb(*Q('6C7AB8')); c.paint(); [line(c, [(xx, -50), (xx, 1150)], 6, inkk(), .18) for xx in range(-60, 2000, 240)]; [line(c, [(-50, yy), (2000, yy)], 6, inkk(), .18) for yy in range(-40, 1150, 240)]; glow(c, 960, 480, 1000, (1, 1, 1), .14)
def s_items(c, t, u, d):
    """Everything he owns, laid out."""
    f = lambda i: A('n1i', i) - (t - u) - .06; T_ = dict(fl=f(0), wh=f(3), pu=f(5), wa=f(6), pi=f(11)); wig = lambda a: .05 * math.sin((u - a) * 22) * math.exp(-max(0, u - a) * 5)
    with light_('star', .92):
        with Look(c, CX, 520, 1.0 + .02 * u / d):
            floorflat(c, t)
            for i in range(3): k = pop(u, T_['fl'] + i * .13, .2, 2); (c.save(), c.translate(330 + i * 120, 330), c.scale(k, k), flare_stick(c, 0, 0, 330, .10 * (i - 1) + wig(T_['fl'] + i * .13)), c.restore()) if k > .02 else None
            k = pop(u, T_['wh'], .2, 2); (whistle3(c, 900, 330, 190 * k, -.12 + wig(T_['wh']))) if k > .02 else None
            k = pop(u, T_['pu'], .2, 2); (pump3(c, 1350, 470, 330 * k, .5 + .5 * math.sin((u - T_['pu']) * 9) * (u < T_['pu'] + 1))) if k > .02 else None
            for i in range(6): k = pop(u, T_['wa'] + i * .09, .2, 2); (waterbag(c, 330 + i * 190, 740, 190 * k, .05 * (1 if i % 2 else -1) + wig(T_['wa'] + i * .09))) if k > .02 else None
            k = pop(u, T_['pi'], .2, 2); (pills3(c, 1620, 700, 300 * k, .12 + wig(T_['pi']))) if k > .02 else None
    for w_, x, y, a in (('3', 640, 170, T_['fl'] + .3), ('6', 1370, 830, T_['wa'] + .55)): tag3(c, w_, x, y, 80, pop(u, a, .2, 2), PAPER, 'E8445A')
    vignette(c, .36)
def s_pill(c, t, u, d):
    """Green in the face, a pill, and what throwing up would cost."""
    f = lambda i: A('n1i', i) - (t - u); T1, T2 = f(17), f(22); g = 1 - ease((u - T1 - 1.15) / .8); sw = math.sin(t * 2.2); k = ease((u - T1) / .45) * (1 - ease((u - T1 - .75) / .2)); q = ease((u - T2 + .15) / .3)
    with light_('star', .90):
        with Look(c, CX + 330 * q, 540, 1.0, .06 * sw * (.35 + .65 * g)):
            c.save(); c.translate(260, 0); c.set_source_rgb(*Q('E9742E')); c.rectangle(-1100, -400, 4000, 2000); c.fill(); glow(c, 760, 400, 1100, Q('FFC37A'), .4); [line(c, [(760, -300), (xx, 1300)], 9, inkk(), .4) for xx in (-800, -300, 420, 1100, 1900, 2700)]
            hy = 520; hx = 700 + 18 * sw; bustv(c, hx, hy, 200, t, hands=((-1.0, 2.9), (lerp(1.1, .22, k), lerp(2.9, .62, k))), mood='woozy' if g > .4 else 'happy', look=(.2 * sw, 0), lit=.95, tilt=.05 * sw * g); c.save(); c.arc(hx, hy, 194, 0, 2 * math.pi); c.clip(); c.rectangle(hx - 200, hy - 24, 400, 230); fillc(c, '7CCB5A', .42 * g); c.restore()
            if 0 < k < 1 and u < T1 + .7: c.arc(hx + lerp(1.1, .22, k) * 200 - 14, hy + lerp(2.9, .62, k) * 200 - 74, 22, 0, 2 * math.pi); fsq(c, 'FFFFFF', 8)
            c.restore()
        if q > .02:
            x = lerp(2200, 1420, out_back((u - T2 + .15) / .35, 1.2)); rr(c, x - 330, 170, 660, 640, 60); fill_stroke(c, PAPER, 18); text(c, 'THROWING UP', x, 268, 74, INK); v = ease((u - T2 - .35) / 1.0); wy = 500; waterbag(c, x, wy, 360, 0); c.save(); c.rectangle(x - 122, wy - 44, 244, lerp(0, 200, v)); c.clip(); c.rectangle(x - 118, wy - 60, 236, 240); fillc(c, 'BFE9FF'); c.restore(); rr(c, x - 86, wy + 7, 172, 97, 18); fillc(c, PAPER); text(c, 'WATER', x, wy + 72, 48, INK); [(oval(c, x + (-60, 10, 70)[i], wy + 200 + 90 * ((t * 1.6 + i * .33) % 1), 9, 14), fillc(c, '4DB4F0', 1 - ((t * 1.6 + i * .33) % 1))) for i in range(3)] if 0 < v < 1 else None; text(c, 'LESS WATER', x, 780, 62, EMBER)
    vignette(c, .36)
def s_three(c, t, u, d):
    """The one line on the card that he does not like."""
    f = lambda i: A('n1j', i) - (t - u); T1, T2 = f(2) - .1, f(16) - .15; k = ease((u - T1 + .2) / .5)
    with light_('star', .88):
        c.set_source_rgb(*Q('E9742E')); c.paint(); glow(c, 960, 400, 1100, Q('FFC37A'), .4); card7(c, 960, lerp(720, 640, k), lerp(1150, 1560, k), t, (1, 1, 0, 0, 0, 0, 0), .015, 3 if u < T2 + .4 else 0)
        z = pop(u, T1, .3, 1.2) * (1 - ease((u - T2 - .2) / .25))
        if z > .02:
            with Cam(c, z, 960, 620):
                rr(c, 240, 400, 1440, 480, 46); fill_stroke(c, PAPER, 18); c.arc(350, 510, 62, 0, 2 * math.pi); fillc(c, STEPC[2]); text(c, '3', 350, 544, 92, PAPER); text(c, 'SHELTER', 440, 545, 100, INK, align='l'); stepicon(c, 3, 1560, 510, 130, INK)
                for i, (s_, a, b) in enumerate((('YOUR BOAT IS THE BEST SHELTER.', 2, 7), ('STAY WITH IT AS LONG AS IT FLOATS.', 8, 15))): q = clamp((t - A('n1j', a)) / max(.1, Z('n1j', b) - A('n1j', a))); c.save(); c.rectangle(300, 580 + i * 110, 1330 * q, 120); c.clip(); text(c, s_, 310, 680 + i * 110, 76, INK, align='l'); c.restore()
        m = ease((u - T2) / .35) * (1 - ease((u - d + .12) / .1)); 
        if m > .02 and u > T2: hx = lerp(2300, 1500, m); hy = lerp(700, 560, m) + 250 * ease((u - T2 - .75) / .5); sleeve(c, (2300, 1250), (hx, hy), 220, 1, Q(TEAL, .9), Q(EMBER, .95))
    foot(c); vignette(c, .36)
def s_skipface(c, t, u, d):
    with light_('star', .88):
        c.set_source_rgb(*Q('E9742E')); c.paint(); glow(c, 960, 400, 1100, Q('FFC37A'), .4); [line(c, [(960, -300), (xx, 1300)], 9, inkk(), .4) for xx in (-300, 420, 1500, 2300)]; s = 1 if u < .55 else -1; bustv(c, 960, 520, 215, t, mood='calm' if u < .4 else 'smug', look=(1.2 * s, .1), lit=.95, blink=1 if .48 < u < .60 else 0, tilt=.03 * s)
    vignette(c, .36)

# ---------------- the sea anchor, the beacon ----------------
def s_chute(c, t, u, d):
    k = ease((u - .15) / .9); o = ease((u - .95) / .8)
    with light_('star', .86):
        with Look(c, CX, 560, 1.02 + .03 * u / d):
            sky3(c, 'star', 180, t); w = Water('star', 180, bottom=360, rows=7); w.draw(c, t); sy = deep(c, t, 'star', 285, amp=12, rays=.6); x = 1420; a = .03 * math.sin(t * 1.5); belly(c, x, sy(x), 620, t, a); wh, fr = him_in(t, (-1.2, .6), 'calm'); raft3(c, x, sy(x), 620, t, a, wh, front=fr, anchor=False)
            cx_, cy_ = lerp(1080, 640, k), lerp(250, 720, k); chute(c, cx_, cy_, 420, t, o, (x - 270, sy(x) - 20)); bub = u - 1.1
            for i in range(10): v = (bub * .8 + i * .1) % 1; (c.arc(cx_ - 330 + 60 * math.sin(i * 2.3), cy_ - 260 * v, 8 + 6 * (i % 3), 0, 2 * math.pi), c.set_source_rgba(1, 1, 1, .5 * (1 - v)), c.set_line_width(4), c.stroke()) if bub > 0 else None
    vignette(c, .42)
def s_drift(c, t, u, d):
    """The same raft without it: a hundred miles in one day."""
    k = ease((u - .5) / 2.3); P = bez([(420, 700), ((700, 760), (820, 420), (1080, 470)), ((1260, 500), (1340, 300), (1560, 330))], 30)
    with Chart(c, t, 960, 540, 1.0 + .03 * u / d): q = dotted(c, P, 12, 'E8445A', k); crossmark(c, 420, 700, 34); miniraft(c, q[0], q[1] - 6, 130); [line(c, [(q[0] - 110 - i * 50, q[1] + 20 + i * 14), (q[0] - 170 - i * 50, q[1] + 34 + i * 14)], 8, INK, .5 * (1 - i * .3)) for i in range(3)] if 0 < k < 1 else None
    mi = round(100 * k); tag3(c, f'{mi} MILES', 980, 800, 110, pop(u, .5, .2), PAPER, 'E8445A'); big_time(c, *fmt(480 + 1440 * k), 1560, 180, .78); vignette(c, .3)
def s_first(c, t, u, d):
    """And with it: near the place where everybody will begin to look."""
    k = ease(u / d); a = t * .7
    with Chart(c, t, lerp(960, 760, k), lerp(540, 600, k), lerp(1.0, 1.35, k)):
        crossmark(c, 560, 660, 44); miniraft(c, 700 + 14 * math.cos(a), 600 + 10 * math.sin(a), 120)
        for i in range(3): c.new_path(); c.arc(560, 660, 120 + i * 90 + 30 * math.sin(t * 2), 0, 2 * math.pi); c.set_source_rgba(*rgb('E8445A'), .5 - .13 * i); c.set_line_width(7); c.set_dash([24, 18]); c.stroke(); c.set_dash([])
        for i, (x0, y0) in enumerate(((1500, 60), (1700, 560), (1200, 1100))): q = ease((u - .25 - i * .15) / 1.7); x, y = lerp(x0, 560, q * .60), lerp(y0, 660, q * .60); an = math.atan2(660 - y0, 560 - x0); c.save(); c.translate(x, y); c.rotate(an); planetop(c, 90) if i != 1 else cuttertop(c, 95); c.restore()
    vignette(c, .3)
def planetop(c, s): c.save(); c.scale(s, s); poly(c, [(.62, 0), (.50, -.09), (.12, -.09), (-.02, -.72), (-.18, -.72), (-.10, -.09), (-.44, -.07), (-.52, -.26), (-.62, -.26), (-.58, 0), (-.62, .26), (-.52, .26), (-.44, .07), (-.10, .09), (-.18, .72), (-.02, .72), (.12, .09), (.50, .09)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, PAPER, .07); c.restore()
def cuttertop(c, s): c.save(); c.scale(s, s); c.new_path(); c.move_to(.75, 0); c.curve_to(.45, -.26, .1, -.28, -.62, -.24); c.line_to(-.62, .24); c.curve_to(.1, .28, .45, .26, .75, 0); c.close_path(); fill_stroke(c, PAPER, .07); rr(c, -.36, -.14, .52, .28, .06); fill_stroke(c, EMBER, .06); c.restore()
def memory(c, k=1.0):
    """A soft cream edge: something he remembers."""
    g = cairo.RadialGradient(960, 540, 420, 960, 540, 1130); g.add_color_stop_rgba(0, 1, .95, .84, 0); g.add_color_stop_rgba(.7, 1, .95, .84, .55 * k); g.add_color_stop_rgba(1, 1, .95, .84, .95 * k); c.set_source(g); c.paint()
def s_rail(c, t, u, d):
    with light_('gold'):
        with Look(c, CX, 540, 1.0 + .08 * ease(u / d)):
            w = Water('gold', 520); sky3(c, 'gold', 520, t, [(200, 330, 560, 60, 3, 6)]); w.draw(c, t, upto=8); a = .012 * math.sin(t * 1.1); c.save(); c.translate(960, 900); c.rotate(a); c.translate(-960, -900); [(line(c, [(xx, 560), (xx, 1150)], 40, inkk()), line(c, [(xx, 560), (xx, 1150)], 20, Q('E6ECF8'))) for xx in (300, 1500)]; line(c, [(-300, 560), (2300, 560)], 40, inkk()); line(c, [(-300, 560), (2300, 560)], 20, Q('E6ECF8')); line(c, [(-300, 840), (2300, 840)], 24, inkk()); line(c, [(-300, 840), (2300, 840)], 10, Q('E6ECF8')); beacon3(c, 900, 560, 460); c.restore()
    memory(c, .9); tag3(c, 'BEACON', 1330, 420, 84, pop(t, A('n1l', 6), .22), rot=.04)
def s_sinks(c, t, u, d):
    """How it works, as a builder's drawing: any boat goes down, the beacon lets go."""
    f = lambda i: A('n1l', i) - (t - u); T1, T2, T3, T4 = f(13), f(15) + .1, f(19), f(22); sketch(c); v = ease((u - T1 + .2) / 1.7); y0 = 420; bx, by = 720, lerp(380, 800, v); tl = lerp(0, .42, v); W_ = (.75, .88, 1)
    line(c, [(x_, y0 + 9 * math.sin(x_ / 90 + t * 2)) for x_ in range(-20, 1960, 20)], 8, W_); plainboat(c, bx, by, 620, tl, W_); q = u - T2; loose = q > 0; hx, hy = bx - 215, by - 115 - 90 * v; r = clamp((u - T3) / .55); 
    ex, ey = (hx, hy) if not loose else (hx - 60 * min(1, q * 2), lerp(hy, y0 - 16, ease((u - T2) / (T3 + .45 - T2)))); on = clamp((u - T4 + .1) / .2) * (.55 + .45 * math.sin(t * 14)); beacon3(c, ex, ey, 125, on, t, not loose)
    if u > T4 - .1:
        for i in range(4): z = ((t * .9 + i / 4) % 1); c.new_path(); c.arc(ex, ey - 60, 60 + 560 * z, -2.5, -.64); c.set_source_rgba(*rgb('FFD66A'), .9 * (1 - z)); c.set_line_width(12); c.stroke()
        k = pop(u, T4 + .1, .25); c.save(); c.translate(1500, 220); c.rotate(.35); c.scale(max(.01, k), max(.01, k)); [(rr(c, s_ * 150 - 95, -48, 190, 96, 8), fill_stroke(c, rgb('8FD0FF'), 10), [line(c, [(s_ * 150 - 95 + j * 48, -48), (s_ * 150 - 95 + j * 48, 48)], 5, INK) for j in (1, 2, 3)]) for s_ in (-1, 1)]; rr(c, -56, -66, 112, 132, 16); fill_stroke(c, PAPER, 11); line(c, [(0, 66), (0, 104)], 12, INK); c.arc(0, 112, 26, 0, math.pi); fill_stroke(c, PAPER, 9); c.restore()
    for w_, x, y, a in (('SINKS', 1180, 800, T1), ('LETS GO', 240, 690, T2), ('FLOATS UP', 215, 300, T3), ('CALLS FOR HELP', 1440, 400, T4)): tag3(c, w_, x, y, 60, pop(u, a, .2, 1.8), rot=-.03)
    vignette(c, .36)
def s_wait(c, t, u, d):
    k = ease(u / d)
    with Look(c, CX, 540, 1.10 - .06 * k): sea3(c, t, 'star', 520, [raft_on(8, 960, 900, t, look=(.5, -1.0), mood='happy' if u > 1.2 else 'calm', tk=.7)], glit=(500, .6, .5))
    vignette(c, .44)
def s_sorry(c, t, u, d):
    """He zips up the tent. Something answers."""
    T1 = A('n1m', 1) - (t - u); k = 1 - ease((u - T1) / .9); z = ease((u - 1.6) / 3.0); w0 = Water('star', 470)
    with Look(c, lerp(1080, 960, z), lerp(620, 540, z), lerp(1.9, 1.0, z), box=SBOX):
        sea3(c, t, 'star', 470, [raft_on(7, 1130, 430, t, look=(0, 0), mood='sad', door=k, glowin=.35, him=dict(arms=k > .45))]); soundrings(c, 330, 462, t, [b for b in BELL if b[2] == 'n1'], 20, 420, 2.4, rgb('FFE9B0'), 7, .85, .30, (math.pi, 2 * math.pi))
    vignette(c, .5)
def s_bell(c, t, u, d):
    """He lies in the dark with his eyes open."""
    T1 = A('n1n', 7) - (t - u); o = u > .5
    with light_('star', .46, .12):
        def who(c): sitv(c, 960, 1020, 600, t, mood='tired' if not o else 'scared', look=(-1.1, -.2) if u > .8 else (0, 0), blink=0 if o else 1)
        tent3(c, t, 'star', None, 960, 640, 1.18 + .10 * ease(u / d), door=0, actors=who, dark=.42, holes=((960, 640, 620, .9, .8),), letters=.15, cardon=False)
    vignette(c, .6); fade_out(c, u, d, .4)

f = lambda k, i, o=0.0: A(k, i) + o
SHOTS_A = [(0.0, s_raft0), (f('h1', 11, -.10), s_same), (S0('h2') - .08, s_nolights), (f('h2', 2, -.05), s_noengine), (f('h2', 4, -.05), s_nobody), (f('h2', 8, -.06), s_closer), (S0('h3') - .10, s_talk), (S0('title') - .28, s_title),
    (CS[1], card1), (f('n1a', 2, -.05), s_boat), (f('n1a', 8, -.05), s_fridge), (f('n1a', 18, -.08), s_name), (S0('n1b') - .10, s_days), (f('n1b', 5, -.08), s_shelf), (S0('n1c') - .10, s_windy), (f('n1c', 4, -.08), s_dark), (f('n1c', 8, -.30), s_bang), (S0('n1d') - .10, s_look), (S0('n1e') - .15, s_think), (f('n1e', 9, -.30), s_throw), (f('n1e', 14, -.05), s_jump), (S0('n1f') - .10, s_cut), (f('n1f', 4, -.12), s_nothing),
    (S0('n1g') - .35, s_home), (f('n1g', 13, -.10), s_window), (S0('n1h') - .12, s_card), (f('n1h', 13, -.10), s_admit), (f('n1h', 21, -.10), s_steptwo), (S0('n1i') - .08, s_items), (f('n1i', 12, -.06), s_pill), (S0('n1j') - .10, s_three), (f('n1j', 16, .55), s_skipface), (S0('n1k') - .12, s_chute), (f('n1k', 12, -.10), s_drift), (f('n1k', 24, -.10), s_first), (S0('n1l') - .10, s_rail), (f('n1l', 10, -.10), s_sinks), (f('n1l', 25, -.10), s_wait), (S0('n1m') - .15, s_sorry), (S0('n1n') - .15, s_bell)]
